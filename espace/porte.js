/* Porte de l'Espace : sans session, ou avec un lien reçu par mail, on passe par les pages d'accès (entrer/). La démonstration n'est pas concernée. */
(function () {
  var q = new URLSearchParams(location.search), h = window.fillHash = location.hash.slice(1), demo = q.has('demo'), ses = false;
  try { demo = demo || sessionStorage.getItem('fill-demo') === '1'; ses = !!localStorage.getItem('sb-nfnbseonwgmtouxsaajd-auth-token'); } catch (e) {}
  var lien = q.has('token_hash') || q.has('code') || q.has('error') || q.has('error_code');
  if (!lien && (demo || (ses && h !== 'ouverture'))) return;
  window.fillPorte = true;
  document.documentElement.style.visibility = 'hidden';
  if (!lien && h && h !== 'ouverture' && /^[a-z][\w-]*(\?[\w%=&.:,+-]*)?$/i.test(h)) q.set('vers', h);
  var s = q.toString();
  location.replace('entrer/' + (s ? '?' + s : '') + (h === 'ouverture' && !lien ? '#ouvrir' : ''));
})();
