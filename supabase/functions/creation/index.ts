// Créations des clients : dépôt des versions préparées par la tâche « Créations des clients », puis livraison validée par Ewen.
// Appelée par la base seulement (jeton du pilote), fonction SQL creation_appel ; règles et tables : dossiers/outils/projet/sql/6-creations.sql.
//   jointes      copie les pièces jointes du client à portée de la tâche
//   photo        range une photo Unsplash à portée de la tâche, pour la création en cours seulement (accord d'Ewen, 23 déc. 2026)
//   importer     reprend les fichiers chiffrés déposés dans le dépôt des dossiers, les range dans l'espace privé du client, puis prévient Ewen
//   livrer       remet la version au client, après la validation d'Ewen dans Hors-champ
//   questionner  demande au client l'élément qui manque, après l'accord d'Ewen
//   alerte       prévient Ewen (question à poser, échec)
import { CLE_ENVOI, envoyerSmtp } from '../_partage/smtp.ts';
import { CLE_SECRETE } from '../_partage/cles.ts';
import { gabarit } from '../_partage/courriel.ts';
import { createClient } from 'npm:@supabase/supabase-js@2.49.4';

const HC = 'https://claude.ai/artifact/EQsrQBTmm8EYhZo1zhFCDT';
const DEPOT = /^https:\/\/raw\.githubusercontent\.com\/studioes29\/dossiers\/[0-9a-f]{40}\/c\/[a-z0-9-]{8,80}\/$/;
const echap = (t: unknown) => String(t ?? '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]!);
const sain = (n: string) => n.normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^A-Za-z0-9._-]+/g, '-').slice(0, 90) || 'fichier';
const MIME: Record<string, string> = { png: 'image/png', jpg: 'image/jpeg', jpeg: 'image/jpeg', webp: 'image/webp', pdf: 'application/pdf', mp4: 'video/mp4', html: 'text/html', docx: 'application/vnd.openxmlformats-officedocument.wordprocessingml.document', pptx: 'application/vnd.openxmlformats-officedocument.presentationml.presentation', zip: 'application/zip', svg: 'image/svg+xml', gif: 'image/gif' };
// le format se lit dans le fichier lui-même : un aperçu nommé « Affiche », sans extension, reste une image
const format = (o: Uint8Array, nom: string) => { const t = String.fromCharCode(...o.slice(0, 12)); return t.startsWith('\x89PNG') ? 'image/png' : o[0] === 0xff && o[1] === 0xd8 ? 'image/jpeg' : t.startsWith('RIFF') && t.endsWith('WEBP') ? 'image/webp' : t.startsWith('GIF8') ? 'image/gif' : t.startsWith('%PDF') ? 'application/pdf' : MIME[nom.split('.').pop()!.toLowerCase()] ?? 'application/octet-stream'; };
const hex = (b: Uint8Array) => { const t = '0123456789abcdef', o = new Uint8Array(b.length * 2 + 2); o[0] = 92; o[1] = 120; for (let i = 0; i < b.length; i++) { o[2 * i + 2] = t.charCodeAt(b[i] >> 4); o[2 * i + 3] = t.charCodeAt(b[i] & 15); } return new TextDecoder().decode(o); };

Deno.serve(async (req) => {
  const url = Deno.env.get('SUPABASE_URL')!, sb = createClient(url, CLE_SECRETE, { auth: { persistSession: false } });
  const jeton = (req.headers.get('Authorization') ?? '').replace(/^Bearer /, '');
  if (!(jeton.length >= 32 && (jeton === CLE_SECRETE || (await sb.rpc('verifier_jeton_pilote', { p: jeton })).data === true))) return new Response('Réservé au serveur', { status: 401 });
  const b = await req.json().catch(() => ({}));
  // un geste fait dans Hors-champ : le client reçoit le même mail que depuis l'Espace
  if (b.action === 'notifier') { const { action: _, ...corps } = b; const r = await fetch(`${url}/functions/v1/notifier`, { method: 'POST', headers: { Authorization: `Bearer ${CLE_SECRETE}`, 'Content-Type': 'application/json' }, body: JSON.stringify(corps) }); return new Response(await r.text(), { status: r.status }); }
  // les fichiers d'un espace d'essai, jamais d'un vrai client
  if (b.action === 'vider_essai') {
    const { data: o } = await sb.from(b.projet ? 'projet' : 'organisation').select('id, essai').eq('id', b.projet ?? b.organisation).maybeSingle(); if (o?.essai !== true) return new Response('Pas un essai', { status: 403 });
    const chemins: string[] = [], lire = async (d: string) => { for (let i = 0; ; i += 100) { const { data, error } = await sb.storage.from('fichiers').list(d, { limit: 100, offset: i }); if (error) throw new Error(error.message); for (const f of data) { if (f.id) chemins.push(`${d}/${f.name}`); else await lire(`${d}/${f.name}`); } if (data.length < 100) return; } };
    try { await lire(o.id); for (let i = 0; i < chemins.length; i += 100) { const { error } = await sb.storage.from('fichiers').remove(chemins.slice(i, i + 100)); if (error) throw new Error(error.message); } return new Response(`${chemins.length} fichiers`); } catch (e) { return new Response((e as Error).message, { status: 500 }); }
  }
  // trois mois après la fin : fichiers, comptes, puis données. La base dit seule si c'est permis ; une coupure se reprend la nuit suivante.
  if (b.action === 'effacer_espace') {
    const { data: v } = await sb.rpc('espace_effacable', { p_org: b.organisation }); if (v?.ok !== true) return new Response(v?.raison ?? 'Refusé', { status: 409 });
    const garder = new Set<string>(v.garder ?? []), chemins: string[] = [], lire = async (d: string) => { for (let i = 0; ; i += 100) { const { data, error } = await sb.storage.from('fichiers').list(d, { limit: 100, offset: i }); if (error) throw new Error(error.message); for (const f of data) { if (!f.id) await lire(`${d}/${f.name}`); else if (!garder.has(`${d}/${f.name}`)) chemins.push(`${d}/${f.name}`); } if (data.length < 100) return; } };
    try { await lire(b.organisation); for (let i = 0; i < chemins.length; i += 100) { const { error } = await sb.storage.from('fichiers').remove(chemins.slice(i, i + 100)); if (error) throw new Error(error.message); }
      for (const c of v.comptes ?? []) { const { error } = await sb.auth.admin.deleteUser(c); if (error && (error as { status?: number }).status !== 404) throw new Error(error.message); }
      const { data: r, error } = await sb.rpc('espace_effacer', { p_org: b.organisation, p_fichiers: chemins.length }); if (error) throw new Error(error.message); return new Response(JSON.stringify(r)); } catch (e) { console.error('effacement', b.organisation, e); return new Response((e as Error).message, { status: 500 }); }
  }
  // Studio ES : les fichiers d'un projet arrivé à échéance, et ceux que plus aucun projet ne réclame. Là aussi, la base dit seule si c'est permis.
  if (b.action === 'effacer_projet' || b.action === 'vider_orphelins') {
    const P = b.action === 'effacer_projet', { data: v } = P ? await sb.rpc('projet_effacable', { p_id: b.projet }) : { data: { ok: true } }; if (v?.ok !== true) return new Response(v?.raison ?? 'Refusé', { status: 409 });
    const garder = new Set<string>(v.garder ?? []), vider = async (racine: string) => { const L: string[] = [], lire = async (d: string) => { for (let i = 0; ; i += 100) { const { data, error } = await sb.storage.from('fichiers').list(d, { limit: 100, offset: i }); if (error) throw new Error(error.message); for (const f of data) { if (!f.id) await lire(`${d}/${f.name}`); else if (!garder.has(`${d}/${f.name}`)) L.push(`${d}/${f.name}`); } if (data.length < 100) return; } };
      await lire(racine); for (let i = 0; i < L.length; i += 100) { const { error } = await sb.storage.from('fichiers').remove(L.slice(i, i + 100)); if (error) throw new Error(error.message); } return L.length; };
    try { if (P) { const n = await vider(b.projet), { data: r, error } = await sb.rpc('projet_effacer', { p_id: b.projet, p_fichiers: n }); if (error) throw new Error(error.message); return new Response(JSON.stringify(r)); }
      const { data: O, error } = await sb.rpc('stockage_orphelins'); if (error) throw new Error(error.message); let n = 0; for (const o of O ?? []) n += await vider(o); return new Response(`${n} fichiers sans projet`); } catch (e) { console.error(b.action, b.projet, e); return new Response((e as Error).message, { status: 500 }); }
  }
  // un bon de commande à lire dans Hors-champ
  if (b.action === 'bon') {
    const t = b.commande ? 'commande' : 'organisation', id = b.commande ?? b.organisation, { data: x } = await sb.from(t).select('bon_commande').eq('id', id).maybeSingle();
    if (!x?.bon_commande) return new Response('Aucun bon déposé', { status: 404 });
    const { data: f } = await sb.storage.from('fichiers').download(x.bon_commande); if (!f || f.size > 12e6) return new Response('Bon illisible', { status: 422 });
    const o = new Uint8Array(await f.arrayBuffer()), nom = `bon-${id}`; await sb.from('hc_piece').delete().eq('genre', 'bon').eq('nom', nom);
    const { error } = await sb.from('hc_piece').insert({ genre: 'bon', nom, mime: format(o, x.bon_commande), octets: hex(o) }); return new Response(error?.message ?? 'ok', { status: error ? 500 : 200 });
  }
  const { data: c } = await sb.from('creation').select('*, demande(id, titre, organisation_id, livraison, organisation(nom, essai)), projet(structure, essai)').eq('id', b.id).maybeSingle();
  if (!c) return new Response('Création introuvable', { status: 404 });
  const nom = c.demande?.organisation?.nom ?? c.projet?.structure ?? 'Client', essai = c.demande?.organisation?.essai || c.projet?.essai;
  const prevenir = async (sujet: string, titre: string, texte: string[]) => { if (CLE_ENVOI) await envoyerSmtp({ method: 'POST', headers: { 'api-key': CLE_ENVOI, 'content-type': 'application/json' }, body: JSON.stringify({ sender: { name: 'Hors-champ', email: 'contact@studioes.fr' }, to: [{ email: Deno.env.get('ALERTE_EMAIL') ?? 'contact@studioes.fr' }], subject: `${essai ? '[Test] ' : ''}${sujet}`,
    htmlContent: gabarit({ titre, texte, bouton: { libelle: 'Ouvrir Hors-champ', lien: HC }, interne: true, bonjour: null } as never) }) } as never).catch(() => null); };
  const notifier = (demande: string) => fetch(`${url}/functions/v1/notifier`, { method: 'POST', headers: { Authorization: `Bearer ${CLE_SECRETE}`, 'Content-Type': 'application/json' }, body: JSON.stringify({ evenement: 'statut', demande }) }).catch(() => null);

  if (b.action === 'jointes') {
    const { data: P } = await sb.from('piece_jointe').select('nom, chemin').eq('demande_id', c.demande_id).order('creee').limit(20);
    await sb.from('hc_piece').delete().eq('creation_id', c.id).eq('genre', 'jointe'); let n = 0;
    for (const p of P ?? []) { const { data: f } = await sb.storage.from('fichiers').download(p.chemin); if (!f || f.size > 25e6) continue; await sb.from('hc_piece').insert({ creation_id: c.id, demande_id: c.demande_id, genre: 'jointe', nom: p.nom, mime: f.type || 'application/octet-stream', octets: hex(new Uint8Array(await f.arrayBuffer())), ordre: n++ }); }
    return new Response(`${n} pièces`);
  }
  if (b.action === 'photo') {
    const refus = async (m: string) => { await sb.from('creation').update({ erreur: `Photo : ${m}`.slice(0, 400) }).eq('id', c.id); return new Response(m, { status: 422 }); };
    let u: URL; try { u = new URL(String(b.url)); } catch { return refus('adresse illisible'); }
    if (u.protocol !== 'https:' || u.hostname !== 'images.unsplash.com' || u.port || u.username) return refus('seules les photos de images.unsplash.com sont acceptées');
    if (c.statut !== 'en_cours') return refus('la création n’est pas en cours');
    const { count } = await sb.from('hc_piece').select('id', { count: 'exact', head: true }).eq('creation_id', c.id).eq('genre', 'photo');
    if ((count ?? 0) >= 30) return refus('trente photos au plus par création');
    const r = await fetch(u, { redirect: 'error' }).catch(() => null), type = r?.headers.get('content-type')?.split(';')[0] ?? '';
    if (!r?.ok || !['image/jpeg', 'image/png', 'image/webp'].includes(type)) return refus(`photo non reçue (${r?.status ?? 'réseau'} ${type})`);
    const o = new Uint8Array(await r.arrayBuffer()); if (o.length > 6e6) return refus('photo de plus de 6 Mo : demander w=2400&q=80');
    const { error } = await sb.from('hc_piece').insert({ creation_id: c.id, demande_id: c.demande_id, genre: 'photo', nom: sain(String(b.nom ?? 'photo')), mime: type, octets: hex(o), ordre: count ?? 0 });
    return error ? refus(error.message) : new Response('ok');
  }
  if (b.action === 'importer') {
    try {
      if (!DEPOT.test(b.base ?? '') || !Array.isArray(b.fichiers) || !b.fichiers.length) throw new Error('dépôt ou liste de fichiers incorrects');
      const cle = await crypto.subtle.importKey('raw', Uint8Array.from(atob(b.cle), (x) => x.charCodeAt(0)), 'AES-GCM', false, ['decrypt']);
      const lire = async (src: string) => { if (!/^[a-z0-9._-]+\.bin$/.test(src)) throw new Error(`nom de fichier refusé : ${src}`); const r = await fetch(b.base + src); if (!r.ok) throw new Error(`${src} introuvable (${r.status})`); const o = new Uint8Array(await r.arrayBuffer()); return new Uint8Array(await crypto.subtle.decrypt({ name: 'AES-GCM', iv: o.slice(0, 12) }, cle, o.slice(12))); };
      const pieces: unknown[] = [], fichiers: Record<string, unknown>[] = [], tour = b.tour ?? c.tour + 1; let n = 0;
      for (const f of b.fichiers) {
        // le PDF ou le .zip d'un projet : trop lourd pour la base, il va dans l'espace privé ; la page du client l'ouvre par une adresse qui expire
        if (c.projet_id && f.role === 'livrable' && f.src && !b.tour && !/\.(png|jpe?g|webp|gif)$/i.test(String(f.nom ?? ''))) {
          const o = await lire(f.src), type = format(o, String(f.nom ?? '')), chemin = `${c.projet_id}/projet/${c.id.slice(0, 8)}-v${tour}-${String(n).padStart(2, "0")}/${sain(String(f.nom ?? 'fichier'))}`;
          const { error } = await sb.storage.from('fichiers').upload(chemin, o, { contentType: type, upsert: true }); if (error) throw new Error(`${f.nom} : ${error.message}`);
          pieces.push({ creation_id: c.id, projet_id: c.projet_id, genre: 'apercu', nom: f.libelle ?? f.nom, livrable: f.livrable ?? null, mime: type, tour, octets: '\\x', chemin, taille: o.length, ordre: n++ }); continue;
        }
        if (f.role === 'apercu' || (c.projet_id && f.role === 'livrable' && f.src)) { const o = await lire(f.src); pieces.push({ creation_id: c.id, projet_id: c.projet_id, demande_id: c.demande_id, genre: 'apercu', nom: f.libelle ?? f.nom, livrable: f.livrable ?? null, mime: format(o, String(f.nom ?? '')), tour, octets: hex(o), mini: f.mini ? await lire(f.mini).then(hex, () => null) : null, ordre: n++ }); continue; }
        if (f.role === 'source') continue;
        // le site d'un client : une page autonome, rangée à son adresse privée
        if (f.role === 'site') { if (!c.projet_id) throw new Error('un site se dépose pour un projet'); const { error } = await sb.rpc('site_client', { p_creation: c.id, p_html: new TextDecoder().decode(await lire(f.src)) }); if (error) throw new Error(`site : ${error.message}`); continue; }
        const e: Record<string, unknown> = { nom: f.nom ?? f.libelle, type: f.type, livrable: f.livrable, libelle: f.libelle, legende: f.legende || undefined, contenu: f.contenu || undefined };
        if (f.src && !b.tour) { const o = await lire(f.src), chemin = `${c.demande.organisation_id}/${c.demande_id}/v${c.tour + 1}-${c.id.slice(0, 8)}-${sain(f.nom)}`; const { error } = await sb.storage.from('fichiers').upload(chemin, o, { contentType: format(o, String(f.nom ?? '')), upsert: true }); if (error) throw new Error(`${f.nom} : ${error.message}`); e.chemin = chemin; }
        fichiers.push(e);
      }
      // « tour » : remet dans l'historique les images d'une version passée, sans rien changer d'autre
      if (b.tour) { if (b.tour >= c.tour) throw new Error('seule une version passée se range dans l’historique'); await sb.from('hc_piece').delete().eq('creation_id', c.id).eq('genre', 'archive').eq('tour', b.tour); for (const p of pieces) await sb.from('hc_piece').insert({ ...(p as Record<string, unknown>), genre: 'archive' }); return new Response('ok'); }
      if (c.projet_id && c.etape === 'livraison' && !pieces.some((p) => !String((p as { mime: string }).mime).startsWith('image/'))) throw new Error('aucun .zip déposé : la livraison en attend un par événement, et un pour le kit');
      if (!pieces.length && !fichiers.some((f) => f.legende || f.contenu)) throw new Error('aucun aperçu déposé');
      // la version d'avant reste consultable dans l'historique ; les restes d'un dépôt manqué et les photos de travail s'effacent
      await sb.from('hc_piece').delete().eq('creation_id', c.id).eq('genre', 'photo');
      await sb.from('hc_piece').delete().eq('creation_id', c.id).eq('genre', 'apercu').eq('tour', c.tour + 1);
      if (c.tour) await sb.from('hc_piece').update({ genre: 'archive' }).eq('creation_id', c.id).eq('genre', 'apercu').eq('tour', c.tour);
      await sb.from('hc_piece').delete().eq('creation_id', c.id).eq('genre', 'apercu');
      for (const p of pieces) { const { error } = await sb.from('hc_piece').insert(p); if (error) throw new Error(error.message); }
      const { error } = await sb.from('creation').update({ statut: 'a_valider', fichiers, tour: c.tour + 1, erreur: null, maj: new Date().toISOString() }).eq('id', c.id); if (error) throw new Error(error.message);
      // le relevé d'un brief rejoint la fiche tout seul : rien à valider
      if (c.etape !== 'brief') await prevenir(`À valider : ${c.titre} (${nom})`, `${c.tour ? 'Reprise prête' : 'Première version prête'} : « ${echap(c.titre)} »`, [`Pour <b>${echap(nom)}</b>${c.demande?.livraison ? `, à livrer le ${new Date(c.demande.livraison + 'T12:00:00').toLocaleDateString('fr-FR', { weekday: 'long', day: 'numeric', month: 'long' })}` : ''}.`, echap(b.idee ?? ''), 'Rien n’est envoyé au client avant ta validation dans Hors-champ.'].filter(Boolean));
      return new Response('ok');
    } catch (e) { await sb.from('creation').update({ erreur: `Dépôt : ${(e as Error).message}`.slice(0, 400), maj: new Date().toISOString() }).eq('id', c.id); return new Response(String(e), { status: 422 }); }
  }
  // les pièces qu'Ewen a faites lui-même : rangées dans l'espace du client, puis présentées sur la même carte à valider
  if (b.action === 'main') {
    try {
      if (!['a_toi', 'echec', 'question', 'a_valider'].includes(c.statut)) throw new Error('la création n’attend pas de fichier');
      const { data: P } = await sb.from('hc_piece').select('id, nom, mime, livrable, ordre').eq('creation_id', c.id).eq('genre', 'main').order('ordre'), neufs: Record<string, unknown>[] = [];
      if (!P?.length) throw new Error('aucun fichier reçu');
      const ajout = c.statut === 'a_valider', tour = ajout ? c.tour : c.tour + 1;
      for (const p of P) {
        const { data: x } = await sb.from('hc_piece').select('octets').eq('id', p.id).single(), h = String(x!.octets).slice(2), o = new Uint8Array(h.length / 2); for (let i = 0; i < o.length; i++) o[i] = parseInt(h.substr(i * 2, 2), 16);
        const [livrable, type, libelle] = String(p.livrable ?? '').split('|'), chemin = `${c.demande.organisation_id}/${c.demande_id}/v${tour}-${c.id.slice(0, 8)}-m${p.ordre}-${sain(p.nom)}`;
        const { error } = await sb.storage.from('fichiers').upload(chemin, o, { contentType: format(o, p.nom), upsert: true }); if (error) throw new Error(`${p.nom} : ${error.message}`);
        neufs.push({ nom: p.nom, type: type || 'visuel', livrable: livrable || undefined, libelle: libelle || p.nom, chemin });
      }
      const cles = new Set(neufs.map((f) => f.livrable)), garde = (c.fichiers ?? []).filter((f: Record<string, unknown>) => ajout && !cles.has(f.livrable));
      if (!ajout) { if (c.tour) await sb.from('hc_piece').update({ genre: 'archive' }).eq('creation_id', c.id).eq('genre', 'apercu').eq('tour', c.tour); await sb.from('hc_piece').delete().eq('creation_id', c.id).eq('genre', 'apercu'); }
      const { count } = await sb.from('hc_piece').select('id', { count: 'exact', head: true }).eq('creation_id', c.id).eq('genre', 'apercu');
      const { data: V } = await sb.from('hc_piece').select('id, ordre').eq('creation_id', c.id).eq('genre', 'photo').order('ordre');
      for (const v of V ?? []) await sb.from('hc_piece').update({ genre: 'apercu', tour, ordre: (count ?? 0) + v.ordre }).eq('id', v.id);
      await sb.from('hc_piece').delete().eq('creation_id', c.id).eq('genre', 'main');
      const { error } = await sb.from('creation').update({ statut: 'a_valider', fichiers: [...garde, ...neufs], tour, manuel: ajout ? (c.manuel ?? []).filter((m: string) => ![...cles].some((k) => String(k).startsWith(m + '-'))) : [], erreur: null, maj: new Date().toISOString() }).eq('id', c.id); if (error) throw new Error(error.message);
      return new Response('ok');
    } catch (e) { return new Response((e as Error).message, { status: 422 }); }
  }
  if (b.action === 'livrer' || b.action === 'questionner') {
    const { data: demande, error } = await sb.rpc(b.action === 'livrer' ? 'creation_livrer' : 'creation_attendre', { p_id: c.id });
    if (error) { await sb.from('creation').update({ statut: b.action === 'livrer' ? 'a_valider' : 'question', erreur: error.message }).eq('id', c.id); return new Response(error.message, { status: 409 }); }
    // un PDF sans image à côté (flyer, dépliant…) part avec ses pages en image : le client les lit et pose ses remarques dessus
    if (demande && b.action === 'livrer') try {
      const image = (n: unknown) => /\.(png|jpe?g|webp|gif)$/i.test(String(n ?? '')), F: Record<string, unknown>[] = c.fichiers ?? [];
      const seuls = F.filter((f) => /\.pdf$/i.test(String(f.chemin ?? '')) && !F.some((g) => g !== f && g.livrable === f.livrable && image(g.chemin)));
      if (seuls.length) {
        const { data: P } = await sb.from('hc_piece').select('id, livrable, ordre').eq('creation_id', c.id).eq('genre', 'apercu').like('mime', 'image/%').order('ordre');
        for (const f of seuls) {
          const vues: string[] = [];
          for (const p of (P ?? []).filter((p) => p.livrable === f.livrable).slice(0, 24)) {
            const { data: x } = await sb.from('hc_piece').select('octets').eq('id', p.id).single(), h = String(x!.octets).slice(2), o = new Uint8Array(h.length / 2); for (let i = 0; i < o.length; i++) o[i] = parseInt(h.substr(i * 2, 2), 16);
            const type = format(o, ''), chemin = `${c.demande.organisation_id}/${c.demande_id}/vue-${p.id}.${type.split('/')[1]}`, { error } = await sb.storage.from('fichiers').upload(chemin, o, { contentType: type, upsert: true }); if (!error) vues.push(chemin);
          }
          if (vues.length) f.vues = vues;
        }
        const { data: v } = await sb.from('version_livrable').select('id').eq('demande_id', c.demande_id).order('numero', { ascending: false }).limit(1).single();
        if (v) await sb.from('version_livrable').update({ fichiers: F }).eq('id', v.id);
      }
    } catch (e) { console.error('vues', e); }
    if (demande) { const r = await notifier(demande); if (!r?.ok) await sb.from('creation').update({ erreur: 'Le client est servi, mais le mail qui le prévient n’est pas parti.' }).eq('id', c.id); }
    return new Response('ok');
  }
  if (b.action === 'alerte') {
    if (c.statut === 'question') await prevenir(`Il manque une information : ${c.titre} (${nom})`, `Avant de créer « ${echap(c.titre)} »`, [`<b>${echap(nom)}</b> : la question à lui poser est prête.`, `<i>${echap(c.question)}</i>`]);
    else if (c.statut === 'a_valider' && c.erreur) await prevenir(`Une remarque à préciser : ${c.titre} (${nom})`, `« ${echap(c.titre)} » attend une précision`, [echap(c.erreur), 'Tes remarques sont gardées : complète-les dans Hors-champ, puis redemande la reprise.']);
    else if (c.statut === 'echec') await prevenir(`Création à reprendre : ${c.titre} (${nom})`, `« ${echap(c.titre)} » n’a pas abouti`, [echap(c.erreur), 'Relance-la ou prends la main dans Hors-champ.']);
    return new Response('ok');
  }
  return new Response('Action inconnue', { status: 400 });
});
