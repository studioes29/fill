-- Paiement d'une mensualité : appelable par le serveur seulement (la fonction le vérifiait déjà).
revoke execute on function public.mensualite_payee(uuid, text, text, numeric) from authenticated;
