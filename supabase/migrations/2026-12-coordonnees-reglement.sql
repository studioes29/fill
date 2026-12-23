-- Coordonnées de règlement portées sur les factures (titulaire, adresse, IBAN, BIC) : une seule ligne, remplie par l'administrateur dans l'espace de production.
create table if not exists public.coordonnees_reglement (id boolean primary key default true check (id), titulaire text not null check (length(titulaire) between 2 and 120), adresse text not null check (length(adresse) between 5 and 200),
  iban text not null check (iban ~ '^[A-Z]{2}[0-9]{2}[A-Z0-9]{11,30}$'), bic text not null check (bic ~ '^[A-Z0-9]{8}([A-Z0-9]{3})?$'), maj timestamptz not null default now());
comment on table public.coordonnees_reglement is 'RIB affiché sur les factures des collectivités. Lecture : administrateur et référents ; écriture : administrateur seul. Jamais dans le code, qui est public.';
alter table public.coordonnees_reglement enable row level security;
revoke all on public.coordonnees_reglement from anon, authenticated;
grant select, insert, update on public.coordonnees_reglement to authenticated;
create policy lecture on public.coordonnees_reglement for select to authenticated using (est_admin() or mon_role() = 'referent');
create policy ajout on public.coordonnees_reglement for insert to authenticated with check (est_admin());
create policy modification on public.coordonnees_reglement for update to authenticated using (est_admin()) with check (est_admin());
