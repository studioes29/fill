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
