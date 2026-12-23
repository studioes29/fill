create table if not exists public.acces_essai (id bigint generated always as identity primary key, action text not null, email text not null, ip text, cree timestamptz not null default now());
comment on table public.acces_essai is 'Fonction acces : demandes de confirmation d''inscription et de mot de passe oublié, pour limiter les envois. Effacées après un jour.';
create index if not exists acces_essai_cree on public.acces_essai (cree);
alter table public.acces_essai enable row level security;
revoke all on public.acces_essai from anon, authenticated;
