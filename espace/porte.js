/* Porte de l'Espace : sans session, ou avec un lien reçu par mail, on passe par les pages d'accès (entrer/). La démonstration n'est pas concernée. */
(function () {
  var q = new URLSearchParams(location.search), h = window.fillHash = location.hash.slice(1), demo = q.has('demo'), ses = false;
  try { demo = demo || sessionStorage.getItem('fill-demo') === '1'; ses = !!localStorage.getItem('sb-nfnbseonwgmtouxsaajd-auth-token'); } catch (e) {}
  var perso = /^c\.[A-Za-z0-9]{16,40}(\.[a-z][\w-]*)?$/.test(h); // le lien personnel des mails, même avec une session ou une démonstration ouverte
  if (perso) { demo = false; q.delete('demo'); try { sessionStorage.removeItem('fill-demo'); } catch (e) {} }
  var lien = q.has('token_hash') || q.has('code') || q.has('error') || q.has('error_code');
  if (!lien && !perso && (demo || (ses && h !== 'ouverture'))) return;
  window.fillPorte = true;
  document.documentElement.style.visibility = 'hidden';
  if (!lien && !perso && h && h !== 'ouverture' && /^[a-z][\w-]*(\?[\w%=&.:,+-]*)?$/i.test(h)) q.set('vers', h);
  var s = q.toString();
  location.replace('entrer/' + (s ? '?' + s : '') + (perso ? '#' + h : h === 'ouverture' && !lien ? '#ouvrir' : ''));
})();
