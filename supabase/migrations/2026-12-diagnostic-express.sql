-- Diagnostic express (fill.studioes.fr/diagnostic-express/) : chaque lecture de site demandée par un visiteur.
-- Écrite et lue seulement par la fonction serveur « diagnostic » (clé secrète) : RLS active, aucune règle d'accès.
create table if not exists public.diagnostic (
  id text primary key,
  cree timestamptz not null default now(),
  ip text,
  site text not null,
  url_lue text,
  profil text not null,
  habitants integer,
  objectif text,
  vacant boolean not null default false,
  titre text,
  faits jsonb,
  constats jsonb,
  formule text,
  vid text,
  erreur text,
  vues integer not null default 0,
  vu_le timestamptz
);
create index if not exists diagnostic_ip_cree on public.diagnostic (ip, cree);
create index if not exists diagnostic_cree on public.diagnostic (cree desc);
alter table public.diagnostic enable row level security;
revoke all on public.diagnostic from anon, authenticated;
comment on table public.diagnostic is 'Diagnostic express du site Fill : lectures de sites demandées par les visiteurs (fonction diagnostic).';

-- 7 décembre 2026, deuxième temps : réponses déclarées (réseaux, lettre), priorités, envoi du bilan par mail,
-- et passage des demandes de bilan dans Hors-champ (fiches « à contacter », marque Fill).
alter table public.diagnostic
  add column if not exists reponses jsonb,
  add column if not exists priorites jsonb,
  add column if not exists email text,
  add column if not exists envoye_le timestamptz,
  add column if not exists mail_envoye boolean,
  add column if not exists importe_hc boolean not null default false,
  add column if not exists fiche_hc text;

create or replace function public.diagnostic_a_importer() returns jsonb
language sql security definer set search_path = public as $$
  select coalesce(jsonb_agg(jsonb_build_object('id', d.id, 'cree', d.cree, 'email', d.email, 'site', d.site, 'profil', d.profil, 'habitants', d.habitants,
    'nom', coalesce(d.faits->>'_nom', v.nom, d.titre), 'ville', v.ville, 'vid', d.vid, 'formule', d.formule, 'vacant', d.vacant,
    'constats', (select jsonb_agg(jsonb_build_object('titre', c->>'titre', 'etat', c->>'etat')) from jsonb_array_elements(d.constats) c),
    'priorites', (select jsonb_agg(p->>'titre') from jsonb_array_elements(coalesce(d.priorites, '[]'::jsonb)) p),
    'url', 'https://fill.studioes.fr/diagnostic-express/?d=' || d.id) order by d.cree), '[]'::jsonb)
  from public.diagnostic d left join public.vivier v on v.id = d.vid
  where d.email is not null and not d.importe_hc;
$$;

create or replace function public.diagnostic_importe(ids text[], fiches text[]) returns integer
language plpgsql security definer set search_path = public as $$
declare n int;
begin
  update public.diagnostic d set importe_hc = true, fiche_hc = f.fiche from unnest(ids, fiches) as f(id, fiche) where d.id = f.id;
  get diagnostics n = row_count; return n;
end $$;

revoke all on function public.diagnostic_a_importer() from public, anon, authenticated;
revoke all on function public.diagnostic_importe(text[], text[]) from public, anon, authenticated;
