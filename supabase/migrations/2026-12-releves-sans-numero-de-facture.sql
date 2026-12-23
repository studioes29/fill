-- 23 décembre 2026 : les factures se font dans Indy, avec leur propre numérotation. prive._facturer n'écrit plus qu'un
-- relevé de période (R-AAAAMM-NNN), pour les collectivités comme pour les entreprises, et ne le marque plus « deposee ».
-- Appliqué en base sous le nom « releves_de_periode_sans_numero_de_facture ».
do $m$
declare s text := pg_get_functiondef('prive._facturer(organisation, text)'::regprocedure);
begin
  s := replace(s, $a$  if o.type = 'collectivite' then st := 'deposee';
  elsif hf = 0$a$, $b$  if o.type <> 'collectivite' and hf = 0$b$);
  s := replace(s, $a$case when o.type = 'collectivite' then 'F-' else 'R-' end || replace$a$, $b$'R-' || replace$b$);
  execute s;
end $m$;
