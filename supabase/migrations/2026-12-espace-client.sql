-- Nouvel espace client : confier la validation pendant une absence, conversation « Une question ». L'espace fonctionne sans : ces deux entrées n'apparaissent qu'une fois la migration passée.
alter table public.profil add column if not exists suppleant_des date;

create or replace function public.peut_valider(org uuid) returns boolean language sql stable security definer set search_path to 'public' as $$
  select exists(select 1 from profil where id = auth.uid() and actif and organisation_id = org
    and (role = 'referent' or (suppleant_jusqu_au is not null and suppleant_jusqu_au >= current_date and coalesce(suppleant_des, current_date) <= current_date))) $$;

-- le référent confie la validation à un contributeur (un lecteur ne peut pas demander de correction), entre deux dates ; p_profil nul : il la reprend
create or replace function public.confier_validation(p_profil uuid, p_des date default null, p_jusqu_au date default null) returns void language plpgsql security definer set search_path to 'public' as $$
begin
  if mon_role() is distinct from 'referent' then raise exception 'Réservé au référent'; end if;
  update profil set suppleant_des = null, suppleant_jusqu_au = null where organisation_id = mon_organisation() and suppleant_jusqu_au is not null;
  if p_profil is null then return; end if;
  if p_des is null or p_jusqu_au is null or p_jusqu_au < p_des or p_jusqu_au < current_date or p_jusqu_au > current_date + 366 then raise exception 'Dates à vérifier'; end if;
  update profil set suppleant_des = p_des, suppleant_jusqu_au = p_jusqu_au where id = p_profil and organisation_id = mon_organisation() and role = 'contributeur' and actif;
  if not found then raise exception 'Personne introuvable'; end if;
end $$;

create table if not exists public.question (id uuid primary key default gen_random_uuid(), organisation_id uuid not null references public.organisation(id) on delete cascade,
  auteur_id uuid references public.profil(id) on delete set null, texte text not null check (length(texte) between 1 and 8000), creee timestamptz not null default now());
comment on table public.question is 'Conversation « Une question » de l''espace client, hors de toute demande. Une réponse de Fill a pour auteur un profil de l''équipe, ou personne.';
create index if not exists question_organisation on public.question (organisation_id, creee);
create index if not exists question_auteur on public.question (auteur_id);
alter table public.question enable row level security;
revoke all on public.question from anon, authenticated;
grant select, insert on public.question to authenticated;
drop policy if exists lecture on public.question;
create policy lecture on public.question for select to authenticated using (est_equipe() or organisation_id = mon_organisation());
drop policy if exists ecriture on public.question;
create policy ecriture on public.question for insert to authenticated with check (auteur_id = (select auth.uid()) and (est_equipe() or (organisation_id = mon_organisation() and mon_role() in ('referent','contributeur'))));

revoke execute on function public.confier_validation(uuid, date, date) from public, anon;
grant execute on function public.confier_validation(uuid, date, date) to authenticated;
