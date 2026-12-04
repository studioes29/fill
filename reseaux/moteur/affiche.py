"""Démo · « On vous envoie une affiche. Et maintenant ? » (mardi 22 décembre 2026, 11 h).
Version 2 (retour d'Ewen du 4 déc.) : couverture et titre refaits (le mail reçu avec l'affiche en pièce jointe), page 2 en maquette de téléphone
(l'affiche publiée telle quelle, ce qu'elle perd), nouvelle page 3 qui dit que Fill s'en occupe et annonce les trois formats, pages suivantes numérotées. 9 pages.
Storytelling : couverture → contexte (une affiche A4 n'est pas faite pour un écran : coupée, trop petite, texte prisonnier de l'image)
→ la demande (le fichier tel quel, trois supports, 3 unités) → post carré → story → fiche agenda du site → décompte → fin.
Exemple fictif : concert solidaire d'une chorale, samedi 23 janvier 2027 (un samedi), reçu par une mairie ou une entreprise partenaire.
Famille lavande (pour tous), couverture lavande, 8 pages fixes. Rendu : python3 affiche.py ; render.py af-01..08."""
from kit_dec import *
from lgen import arrow

N = 9
NOM = 'Votre structure'
EV = 'Concert solidaire'
QUAND = f'Samedi 23 janvier · 20{NB}h{NB}30'
OU = 'Salle des fêtes · Entrée libre'


def affiche(w, dense=True):
    """Maquette d'affiche A4 (portrait), texte dans l'image."""
    h = round(w * 1.414)
    s = w / 380
    t = lambda px: round(px * s)
    pet = (f'<div style="margin-top:{t(10)}px;font-weight:550;font-size:{t(9)}px;line-height:1.35;color:rgba(26,26,26,.75)">'
           'Au profit de l’épicerie solidaire de la commune. Avec la participation de l’école de musique et de l’ensemble vocal du canton. '
           'Buvette et petite restauration sur place. Parking gratuit derrière la salle. Renseignements à l’accueil.</div>') if dense else ''
    return (f'<div style="width:{w}px;height:{h}px;border-radius:{t(8)}px;overflow:hidden;background:#FFF7EC;box-shadow:{OMBRE};position:relative">'
            f'<div style="height:{round(h*.42)}px;overflow:hidden"><img src="{HD}af-chorale.jpg" style="width:100%;height:100%;object-fit:cover;object-position:center 40%"></div>'
            f'<div style="padding:{t(16)}px {t(18)}px">'
            f'<div style="font-weight:700;font-size:{t(11)}px;letter-spacing:.12em;text-transform:uppercase;color:{C["cort"]}">La chorale vous invite</div>'
            f'<div class="D" style="margin-top:{t(4)}px;font-weight:780;font-size:{t(40)}px;line-height:.95;letter-spacing:-.04em;color:{C["encre"]}">Concert<br>solidaire</div>'
            f'<div style="margin-top:{t(10)}px;font-weight:700;font-size:{t(15)}px;color:{C["encre"]}">Samedi 23 janvier · 20{NB}h{NB}30</div>'
            f'<div style="font-weight:600;font-size:{t(12)}px;color:rgba(26,26,26,.7)">Salle des fêtes · Entrée libre</div>{pet}</div>'
            f'<div style="position:absolute;left:0;right:0;bottom:0;height:{t(46)}px;background:{C["cort"]};color:#FFF7EC;display:flex;align-items:center;justify-content:space-between;padding:0 {t(18)}px;font-weight:700;font-size:{t(11)}px;letter-spacing:.08em;text-transform:uppercase"><span>Ensemble vocal</span><span>Entrée libre</span></div></div>')


# ---------- 1 · couverture (fixe) : l'affiche reçue, avec le mot qui l'accompagne ----------
def p1():
    b = fond('lav')
    b += f'<div style="position:absolute;left:{M}px;top:{M}px">{logo(56, C["encre"], C["lavf"], C["cor"])}</div>'
    b += (f'<div style="position:absolute;left:{M}px;right:{M}px;top:190px">'
          f'<div class="D" style="font-weight:700;font-size:104px;line-height:.92;letter-spacing:-.05em">On vous envoie<br>une affiche.</div>'
          f'<div class="I" style="font-size:96px;line-height:1.06;letter-spacing:-.02em;color:{C["lavt"]};margin-top:8px">Et maintenant{NB}?</div></div>')
    aw = 440
    b += f'<div style="position:absolute;left:{M + 150}px;top:596px;transform:rotate(-3deg);box-shadow:0 44px 80px -36px rgba(26,10,60,.65);border-radius:10px">{affiche(aw)}</div>'
    # le mot collé sur l'affiche
    b += (f'<div style="position:absolute;left:{M + 150 + aw - 96}px;top:660px;width:292px;box-sizing:border-box;padding:26px 26px 28px;background:{C["corc"]};transform:rotate(5deg);'
          f'box-shadow:0 26px 40px -22px rgba(26,10,60,.55)">'
          f'<div class="I" style="font-weight:400;font-size:40px;line-height:1.12;color:{C["encre"]}">Vous pouvez<br>la relayer{NB}?<br>Merci{NB}!</div>'
          f'<div style="margin-top:14px;font-weight:650;font-size:20px;color:{C["cort"]}">La chorale</div></div>')
    b += rond_fleche(1080 - M - 104, 1350 - M - 104, C['encre'], C['sable'])
    return b


# ---------- 2 · le problème : publiée telle quelle ----------
def note(x, y, t, s, w=330):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;padding:18px 22px;border-radius:22px;background:#fff;box-shadow:{OMBRE};box-sizing:border-box">'
            f'<div style="display:flex;gap:12px;align-items:center">{croix(34, 10, C["corc"], C["cort"])}<b style="font-size:23px;line-height:1.15">{t}</b></div>'
            f'<div style="margin:8px 0 0 46px;font-weight:550;font-size:19px;line-height:1.32;color:{GRIS}">{s}</div></div>')


def p2():
    b = fond('lavc') + hd(N, 1, 'lavc')
    pw, ph = 400, 680
    aw = pw - 24
    ah = round(aw * 1.414)
    # l'affiche A4 rognée au carré dans le fil
    crop = (f'<div style="position:relative;width:{aw}px;height:{aw}px;overflow:hidden"><div style="position:absolute;left:0;top:{-round((ah - aw) / 2)}px">{affiche(aw)}</div></div>')
    ecran = (f'<div style="height:44px"></div><div style="padding:0 16px">{entete_post(NOM, "Il y a 2 h", s=38)}</div>{crop}'
             f'<div style="padding:0 16px">{icones_post()}<div style="margin-top:8px;font-weight:550;font-size:18px;line-height:1.4"><b>{NOM}</b> À ne pas manquer !</div></div>')
    tel = (f'<div style="position:absolute;left:0;top:0;width:{pw}px;height:{ph}px;border-radius:52px;background:{C["encre"]};padding:12px;box-sizing:border-box;box-shadow:{OMBRE}">'
           f'<div style="position:relative;width:100%;height:100%;border-radius:42px;overflow:hidden;background:#fff">{ecran}'
           f'<div style="position:absolute;left:50%;top:12px;transform:translateX(-50%);width:110px;height:26px;border-radius:13px;background:{C["encre"]}"></div></div></div>')
    x = pw + 44
    w = 904 - x
    v = tel
    v += note(x, 96, 'Le haut et le bas coupés', 'Le fil recadre l’A4 : la photo<br>et l’organisateur disparaissent.', w)
    v += note(x, 286, 'Trop petit sur un téléphone', 'La date et le lieu<br>deviennent illisibles.', w)
    v += note(x, 462, 'Rien dans la légende', 'Le texte reste dans l’image : introuvable,<br>et muet pour un lecteur d’écran.', w)
    b += mise2(tete('Publiée telle quelle,', 'elle perd l’essentiel.',
                    'Une affiche est pensée pour être imprimée,<br>pas pour l’écran d’un téléphone.', 84, C['encre'], C['lavt']), v, ph)
    return b


# ---------- 3 · la transition : Fill s'en occupe, en trois formats ----------
def p3b():
    b = fond('lavf') + hd(N, 2, 'lavf')
    ph = f'<img src="{HD}af-chorale.jpg" style="width:100%;height:100%;object-fit:cover;object-position:center 40%">'
    # 1 · post carré
    post = (f'<div style="width:296px;border-radius:26px;background:#fff;box-shadow:{OMBRE};padding:16px;box-sizing:border-box">'
            f'<div style="display:flex;align-items:center;gap:10px;padding-bottom:12px">{av("VS", C["lavc"], s=34)}<b style="font-size:17px">{NOM}</b></div>'
            f'<div style="height:264px;border-radius:14px;overflow:hidden;background:{C["lavf"]}"><div style="height:142px">{ph}</div>'
            f'<div style="padding:14px 16px;color:{C["sable"]}"><div class="D" style="font-weight:760;font-size:28px;letter-spacing:-.035em;line-height:.95">Concert solidaire</div>'
            f'<div style="margin-top:8px;font-weight:650;font-size:15px;color:{C["lavc"]}">Sam. 23 janvier · 20{NB}h{NB}30</div></div></div>{icones_post()}</div>')
    # 2 · story
    bars = ''.join(f'<span style="flex:1;height:3px;border-radius:2px;background:{"#fff" if i == 0 else "rgba(255,255,255,.4)"}"></span>' for i in range(3))
    story = (f'<div style="width:214px;height:414px;border-radius:34px;background:{C["encre"]};padding:9px;box-sizing:border-box;box-shadow:{OMBRE}">'
             f'<div style="position:relative;width:100%;height:100%;border-radius:26px;overflow:hidden;background:{C["lavf"]}"><div style="height:190px">{ph}</div>'
             f'<div style="position:absolute;left:10px;right:10px;top:10px;display:flex;gap:4px">{bars}</div>'
             f'<div style="padding:14px 14px;color:{C["sable"]}">{pill("Demain soir", C["sable"], C["lavt"], 28, 13)}'
             f'<div class="D" style="margin-top:10px;font-weight:780;font-size:27px;line-height:.95;letter-spacing:-.04em">Concert<br>solidaire</div>'
             f'<div style="margin-top:12px;height:34px;border-radius:17px;background:#fff;color:{C["lavt"]};display:grid;place-items:center;font-weight:700;font-size:13px">Voir l’agenda</div></div></div></div>')
    # 3 · fiche agenda
    fiche = (f'<div style="width:314px;border-radius:26px;background:#fff;box-shadow:{OMBRE};padding:16px 18px 20px;box-sizing:border-box">'
             f'<div style="display:flex;gap:6px;align-items:center;padding-bottom:12px">' + ''.join(f'<span style="width:10px;height:10px;border-radius:50%;background:{c}"></span>' for c in ('#E9E1FF', '#DDD2FF', '#CDBEFF'))
             + f'<span style="flex:1;margin-left:8px;height:26px;border-radius:13px;background:rgba(26,26,26,.05);display:flex;align-items:center;padding:0 12px;font-weight:550;font-size:13px;color:{GRIS}">Agenda</span></div>'
             f'<div style="height:112px;border-radius:14px;overflow:hidden">{ph}</div>'
             f'<div class="D" style="margin-top:14px;font-weight:740;font-size:26px;line-height:1;letter-spacing:-.03em">Concert solidaire<br>de la chorale</div>'
             + ''.join(f'<div style="margin-top:9px;display:flex;gap:9px;align-items:center;font-weight:600;font-size:16px">{ico(i, 18, C["lavt"])}{t}</div>'
                       for i, t in (('clock', f'Samedi 23 janvier, 20{NB}h{NB}30'), ('pin', 'Salle des fêtes')))
             + f'<div style="margin-top:14px;height:40px;border-radius:12px;background:{C["lavf"]};color:{C["sable"]};display:grid;place-items:center;font-weight:700;font-size:15px">Ajouter à mon agenda</div></div>')
    cols = [(0, 296, post, 'Un post carré', 'Facebook et Instagram'), (336, 214, story, 'Une story', 'Le rappel de la veille'), (590, 314, fiche, 'Une fiche agenda', 'Votre site internet')]
    v = ''
    for i, (x, w, m, t, st) in enumerate(cols):
        v += f'<div style="position:absolute;left:{x}px;top:0;width:{w}px;height:414px;display:flex;align-items:center;justify-content:center">{m}</div>'
        v += (f'<div style="position:absolute;left:{x}px;top:446px;width:{w}px;display:flex;flex-direction:column;align-items:center;text-align:center">'
              f'<span class="D" style="width:56px;height:56px;border-radius:50%;background:{C["cor"]};color:{C["encre"]};display:grid;place-items:center;font-weight:780;font-size:28px">{i + 1}</span>'
              f'<div class="D" style="margin-top:14px;font-weight:730;font-size:31px;letter-spacing:-.025em;color:{C["sable"]};white-space:nowrap">{t}</div>'
              f'<div style="margin-top:4px;font-weight:550;font-size:21px;color:rgba(248,245,242,.78);white-space:nowrap">{st}</div></div>')
    b += mise2(tete('Fill s’en occupe,', 'en trois formats.',
                    'À partir de votre affiche, nous préparons trois publications.<br>Vous les validez avant qu’elles partent.',
                    88, C['sable'], C['lavc'], 'rgba(248,245,242,.88)'), v, 600)
    return b


def etape(t, sombre=False):
    return f'<div style="margin-bottom:22px">{pill(t, C["encre"], C["sable"], 52, 22)}</div>'


# ---------- 3 · la demande ----------
SUP = [('Publication', 'Facebook et Instagram', '1'), ('Story', 'Rappel la veille', '1'), ('Événement à l’agenda', 'Site internet', '1')]


def p3():
    b = fond('lav') + hd(N, 3, 'lav')
    pj = (f'<div style="display:flex;align-items:center;gap:16px;margin-top:12px;padding:16px 20px;border-radius:20px;background:rgba(26,26,26,.04)">'
          f'<span style="flex:none;width:54px;height:66px;border-radius:8px;background:{C["cor"]};display:grid;place-items:center;font-weight:800;font-size:15px;color:{C["encre"]}">PDF</span>'
          f'<div><b style="font-size:23px">affiche-concert.pdf</b><div style="font-weight:550;font-size:19px;color:{GRIS}">Reçue de la chorale, format A4</div></div></div>')
    sujet = (f'{ent("Le sujet")}<div class="D" style="margin-top:8px;font-weight:720;font-size:36px;letter-spacing:-.02em">Concert solidaire du 23 janvier</div>{pj}'
             f'<div style="margin-top:12px;font-weight:550;font-size:22px;line-height:1.4">« À relayer, c’est pour l’épicerie solidaire. »</div>')
    rows = ''.join(f'<div style="display:flex;align-items:center;gap:16px;height:72px;border-top:2px solid rgba(26,26,26,.07)">'
                   f'{coche(38)}<span style="flex:1"><b style="font-size:24px">{t}</b><span style="font-weight:550;font-size:19px;color:{GRIS}"> · {s}</span></span>'
                   f'<span style="font-weight:700;font-size:21px;color:{C["lavt"]}">{u}{NB}u.</span></div>' for t, s, u in SUP)
    sup = (f'<div style="margin-top:24px">{ent("Les supports")}</div><div style="margin-top:8px">{rows}</div>'
           f'<div style="margin-top:10px;display:flex;justify-content:space-between;align-items:center;padding:18px 22px;border-radius:20px;background:{C["lavc"]}">'
           f'<b style="font-size:24px">Total, affiché avant l’envoi</b><span class="D" style="font-weight:760;font-size:34px;color:{C["lavt"]}">3 unités</span></div>')
    v = carte(0, 0, 904, sujet + sup, pad='30px 38px 32px', rad=40)
    b += mise2(tete('Il suffit de nous', 'transmettre le fichier.',
                    'L’affiche reçue et une phrase de contexte suffisent.<br>Vous cochez les formats voulus.', 84, C['encre'], C['encre'], C['encre'], pre=etape('Votre part')), v, 700)
    return b


# ---------- 4 · le post carré ----------
def p4():
    b = fond('lavc') + hd(N, 4, 'lavc')
    img = (f'<div style="position:relative;height:422px;border-radius:18px;overflow:hidden;background:{C["lavf"]}">'
           f'<div style="position:absolute;left:0;right:0;top:0;height:228px"><img src="{HD}af-chorale.jpg" style="width:100%;height:100%;object-fit:cover;object-position:center 40%"></div>'
           f'<div style="position:absolute;left:0;right:0;top:228px;bottom:0;padding:20px 22px;color:{C["sable"]}">'
           f'<div class="D" style="font-weight:760;font-size:44px;letter-spacing:-.035em;line-height:.95">Concert solidaire</div>'
           f'<div style="margin-top:12px;font-weight:650;font-size:22px;color:{C["lavc"]}">Sam. 23 janvier · 20{NB}h{NB}30</div>'
           f'<div style="margin-top:2px;font-weight:600;font-size:20px;color:{C["lavc"]}">Salle des fêtes · Entrée libre</div></div></div>')
    post = entete_post(NOM) + img + icones_post()
    v = carte(0, 0, 470, post, pad='22px 24px 18px', rad=32, rot=-1.5)
    ment = ''.join(f'<div style="display:flex;align-items:center;gap:12px;height:50px">{coche(32, 9)}<b style="font-size:21px">{t}</b></div>'
                   for t in ('Infos lisibles en un coup d’œil', 'Texte de l’affiche en légende', 'Image décrite pour tous'))
    leg = (f'{ent("La légende")}<div style="margin-top:10px;font-weight:550;font-size:22px;line-height:1.42">'
           f'La chorale donne un concert solidaire le samedi 23 janvier à 20{NB}h{NB}30, salle des fêtes. '
           f'Entrée libre, au profit de l’épicerie solidaire.</div>'
           f'<div style="margin-top:18px;padding-top:12px;border-top:2px solid rgba(26,26,26,.07)">{ment}</div>')
    v += carte(494, 80, 410, leg, pad='26px 28px 20px', rad=30)
    b += mise2(tete('Un post carré,', 'lisible dans le fil.',
                    'La photo, le titre et la date en grand ;<br>le reste de l’affiche passe dans la légende.', 84, C['encre'], C['lavt'], pre=etape('Format 1 sur 3')), v, 640)
    return b


# ---------- 5 · la story ----------
def p5():
    b = fond('lav') + hd(N, 5, 'lav')
    pw, ph = 330, 640
    bars = ''.join(f'<span style="flex:1;height:4px;border-radius:2px;background:{"#fff" if i == 0 else "rgba(255,255,255,.4)"}"></span>' for i in range(3))
    story = (f'<div style="position:absolute;left:0;top:0;width:{pw}px;height:{ph}px;border-radius:44px;background:{C["encre"]};padding:12px;box-sizing:border-box;box-shadow:{OMBRE}">'
             f'<div style="position:relative;width:100%;height:100%;border-radius:34px;overflow:hidden;background:{C["lavf"]}">'
             f'<div style="position:absolute;left:0;right:0;top:0;height:300px"><img src="{HD}af-chorale.jpg" style="width:100%;height:100%;object-fit:cover;object-position:35% 40%"></div>'
             f'<div style="position:absolute;left:14px;right:14px;top:14px;display:flex;gap:5px">{bars}</div>'
             f'<div style="position:absolute;left:22px;right:22px;top:322px;color:{C["sable"]}">'
             f'{pill("Demain soir", C["sable"], C["lavt"], 36, 16)}'
             f'<div class="D" style="margin-top:14px;font-weight:780;font-size:40px;line-height:.95;letter-spacing:-.04em">Concert<br>solidaire</div>'
             f'<div style="margin-top:12px;font-weight:650;font-size:19px;color:{C["lavc"]}">Samedi · 20{NB}h{NB}30<br>Salle des fêtes</div>'
             f'<div style="margin-top:18px;height:44px;border-radius:22px;background:#fff;color:{C["lavt"]};display:grid;place-items:center;font-weight:700;font-size:17px">Voir l’agenda</div>'
             f'</div></div></div>')
    why = [('Format vertical', 'Plein écran sur téléphone'), ('Un rappel, pas une redite', 'La veille, quand on décide de sortir'),
           ('Un lien vers l’agenda', 'Pour retrouver l’adresse et l’heure')]
    rows = ''.join(f'<div style="padding:20px 0;border-top:{"none" if i == 0 else "2px solid rgba(26,26,26,.07)"}"><div style="display:flex;gap:12px;align-items:center">{coche(32, 9)}'
                   f'<b style="font-size:24px">{t}</b></div><div style="margin:6px 0 0 44px;font-weight:550;font-size:20px;color:{GRIS}">{s}</div></div>' for i, (t, s) in enumerate(why))
    v = story + carte(pw + 40, 110, 904 - pw - 40, rows, pad='16px 30px 12px', rad=32)
    b += mise2(tete('Une story,', 'pour le rappel de la veille.',
                    'Elle part à la date et à l’heure que vous choisissez.', 84, C['encre'], C['encre'], C['encre'], pre=etape('Format 2 sur 3')), v, ph)
    return b


# ---------- 6 · la fiche agenda du site ----------
def p6():
    b = fond('lavc') + hd(N, 6, 'lavc')
    menu = (f'<div style="display:flex;align-items:center;gap:26px;padding-bottom:18px;border-bottom:2px solid rgba(26,26,26,.06)">'
            f'<b class="D" style="font-size:24px;letter-spacing:-.02em">{NOM}</b>'
            + ''.join(f'<span style="font-weight:{700 if m == "Agenda" else 550};font-size:19px;color:{C["lavt"] if m == "Agenda" else GRIS}">{m}</span>' for m in ('Actualités', 'Agenda', 'Contact'))
            + '</div>')
    fiche = (f'<div style="display:flex;gap:24px;margin-top:24px">'
             f'<div style="flex:none;width:300px;height:300px;border-radius:20px;overflow:hidden"><img src="{HD}af-chorale.jpg" style="width:100%;height:100%;object-fit:cover;object-position:center 40%"></div>'
             f'<div style="flex:1">{pill("Concert", C["lavc"], C["lavt"], 38, 17)}'
             f'<div class="D" style="margin-top:12px;font-weight:740;font-size:38px;line-height:1;letter-spacing:-.03em">Concert solidaire<br>de la chorale</div>'
             + ''.join(f'<div style="margin-top:14px;display:flex;gap:12px;align-items:center;font-weight:600;font-size:21px">{ico(i, 24, C["lavt"])}{t}</div>'
                       for i, t in (('clock', f'Samedi 23 janvier, 20{NB}h{NB}30'), ('pin', 'Salle des fêtes'), ('heart', 'Entrée libre')))
             + '</div></div>')
    txt = (f'<div style="margin-top:22px;font-weight:550;font-size:21px;line-height:1.45;color:rgba(26,26,26,.78)">Au profit de l’épicerie solidaire, avec l’école de musique et l’ensemble vocal du canton. '
           f'Buvette sur place, parking derrière la salle.</div>'
           f'<div style="margin-top:20px;display:flex;gap:12px">'
           f'<span style="display:flex;align-items:center;gap:10px;height:56px;padding:0 24px;border-radius:16px;background:{C["lavf"]};color:{C["sable"]};font-weight:700;font-size:20px">Ajouter à mon agenda</span>'
           f'<span style="display:flex;align-items:center;height:56px;padding:0 24px;border-radius:16px;box-shadow:inset 0 0 0 3px {C["lavf"]};color:{C["lavf"]};font-weight:700;font-size:20px">Affiche en PDF</span></div>')
    v = carte(0, 0, 904, barre_nav(f'{NOM} · Agenda') + menu + fiche + txt, pad='26px 34px 32px', rad=38)
    b += mise2(tete('Une fiche agenda,', 'sur votre site.',
                    'Tout le texte de l’affiche, cette fois en vrai texte :<br>on le trouve en cherchant « concert » ou « 23 janvier ».', 84, C['encre'], C['lavt'], pre=etape('Format 3 sur 3')), v, 700)
    return b


# ---------- 7 · le décompte ----------
def p7():
    b = fond('lavf') + hd(N, 7, 'lavf')
    fmts = [('Post carré', 'Facebook et Instagram'), ('Story', 'La veille'), ('Fiche agenda', 'Site internet')]
    tiles = ''.join(f'<div style="flex:1;padding:26px 24px;border-radius:28px;background:{C["lavc"]}">'
                    f'{pill("1 unité", C["lavf"], C["sable"], 46, 21)}'
                    f'<div class="D" style="margin-top:16px;font-weight:730;font-size:30px;letter-spacing:-.02em">{t}</div>'
                    f'<div style="margin-top:4px;font-weight:550;font-size:20px;color:{GRIS}">{s}</div></div>' for t, s in fmts)
    cases = ''.join(f'<span style="width:44px;height:44px;border-radius:12px;background:{C["lavf"] if i < 3 else "rgba(26,26,26,.07)"}"></span>' for i in range(15))
    inner = (f'{ent("Une affiche reçue")}<div class="D" style="margin:8px 0 20px;font-weight:720;font-size:36px;letter-spacing:-.02em">Trois formats, trois unités</div>'
             f'<div style="display:flex;gap:14px">{tiles}</div>'
             f'<div style="margin-top:28px;padding-top:22px;border-top:2px solid rgba(26,26,26,.07)">{ent("Sur une formule Essentiel (15 unités par mois)")}'
             f'<div style="margin-top:14px;display:flex;flex-wrap:wrap;gap:10px">{cases}</div>'
             f'<div style="margin-top:14px;font-weight:600;font-size:22px;color:{GRIS}">Il en reste 12 pour le reste du mois.</div></div>')
    v = carte(0, 0, 904, inner, pad='32px 38px 34px', rad=40)
    b += mise2(tete('Vous validez,', 'tout part à la date prévue.',
                    'Un lien pour valider les trois formats d’un coup.<br>Le coût est connu avant l’envoi.', 84, C['sable'], C['lavc'], 'rgba(248,245,242,.88)'), v, 640)
    return b


def p8():
    return fin(N, 8, MOTIF['lavf'], 'Une affiche reçue,<br>trois formats publiés.', 'Parlons de votre communication.', C['lavc'])


PAGES = [(p1, C['lav']), (p2, C['lavc']), (p3b, C['lavf']), (p3, C['lav']), (p4, C['lavc']), (p5, C['lav']), (p6, C['lavc']), (p7, C['lavf']), (p8, C['lavf'])]

TEXTE = """Une association, un club ou un partenaire vous envoie son affiche et vous demande de la relayer. Elle est en A4, pensée pour un panneau.

Publiée telle quelle, elle est coupée par le fil, trop petite sur un téléphone, et son texte reste prisonnier de l'image.

Fill s'en occupe : vous transmettez le fichier et vous cochez les formats. Il en ressort un post carré recomposé, avec le texte de l'affiche en légende ; une story de rappel la veille ; une fiche agenda complète sur votre site.

Trois formats, trois unités, et une seule validation par lien. Pour une commune comme pour une entreprise.

Parlons de votre communication."""
TAGS = "\n\n#communication #collectivites #entreprises #associations #reseauxsociaux"

if __name__ == '__main__':
    for i, (f, bg) in enumerate(PAGES):
        page(f'af-{i + 1:02d}', bg, f(), end=1)
    print('ok')
