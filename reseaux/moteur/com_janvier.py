"""Guide · « La com de janvier » (mardi 29 décembre 2026, 11 h).
Série mensuelle « La com de <mois> » : couverture d'hiver → contexte (tout repart en même temps, le lundi de la reprise)
→ janvier en sept rendez-vous (frise par semaine) → une page par rendez-vous, chacune avec sa maquette (vœux en quatre formats,
galette ou repas avant / après, soldes d'hiver, recensement, bilan de l'année, site à jour : horaires, agenda, recrutement)
→ décompte en unités (Essentiel) → fin. Famille lavande, couverture lavande claire, 11 pages fixes.
Dates : 4 janv. 2027 lundi ; soldes d'hiver à partir du mercredi 6 janvier (règle du Code de commerce, déjà vérifiée pour cal27) ;
recensement laissé à « fin janvier » (communes concernées) ; exemple fictif : vœux le vendredi 15, galette le samedi 16.
Rendu : python3 com_janvier.py ; render.py cj-01..11."""
from kit_dec import *
from v2 import notif

N = 11
NOM = 'Votre structure'
T = C['lavt']


def tile(x, y, w, h, inner, pad='22px 24px', rad=30, bg='#fff'):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;box-sizing:border-box;padding:{pad};border-radius:{rad}px;'
            f'background:{bg};box-shadow:{OMBRE};overflow:hidden">{inner}</div>')


def leg(t, s):
    return (f'<div style="margin-top:14px"><b style="font-size:22px">{t}</b>'
            f'<div style="margin-top:3px;font-weight:550;font-size:18px;line-height:1.32;color:{GRIS}">{s}</div></div>')


# ---------- 1 · couverture (fixe) ----------
def p1():
    b = f'<div style="position:absolute;left:{M}px;top:{M}px">{logo(56, C["encre"], C["lav"], C["cor"])}</div>'
    b += f'<div style="position:absolute;right:{M}px;top:92px">{pill("À enregistrer", C["lavf"], C["sable"], 58, 24, icon=ico("save", 24, C["sable"]))}</div>'
    b += (f'<div style="position:absolute;left:{M}px;right:{M}px;top:196px">'
          f'<div class="D" style="font-weight:700;font-size:112px;line-height:.92;letter-spacing:-.05em">La com</div>'
          f'<div class="I" style="font-size:94px;line-height:1.04;letter-spacing:-.02em;color:{T};margin-top:6px">de janvier.</div>'
          f'<div style="margin-top:26px;font-weight:550;font-size:32px;line-height:1.3;color:rgba(26,26,26,.78)">Les sept rendez-vous du mois,<br>et ce qu’on publie pour chacun.</div></div>')
    b += cadre('cj-village', M, 590, 904, 520, 'center 55%', 40)
    cal = (f'<div style="width:176px;border-radius:28px;overflow:hidden;background:#fff;box-shadow:0 22px 40px -22px rgba(26,26,26,.45);text-align:center">'
           f'<div style="height:52px;background:{C["lavf"]};color:{C["sable"]};display:grid;place-items:center;font-weight:750;font-size:22px;letter-spacing:.12em">JANVIER</div>'
           f'<div class="D" style="padding:14px 0 16px;font-weight:760;font-size:58px;letter-spacing:-.04em;line-height:1">2027</div></div>')
    b += f'<div style="position:absolute;left:{M + 36}px;top:1000px">{cal}</div>'
    b += rond_fleche(1080 - M - 104, 1350 - M - 104, C['encre'], C['sable'])
    return b


# ---------- 2 · contexte : le lundi de la reprise ----------
def p2():
    b = fond('lav') + hd(N, 1, 'lav')
    msgs = [('AC', C['lavc'], 'Accueil', 'Les nouveaux horaires s’appliquent dès aujourd’hui', '9:02'),
            ('DI', C['sable'], 'Direction', 'La cérémonie des vœux, on l’annonce quand ?', '9:14'),
            ('CO', C['corc'], 'Commerce du centre', 'Nos soldes commencent mercredi', '9:31'),
            ('RH', C['lavc'], 'Ressources humaines', 'Une offre d’emploi à diffuser cette semaine', '9:47')]
    v = f'<div style="position:absolute;left:0;top:0">{pill("Lundi 4 janvier, 9 h 50", C["encre"], C["sable"], 52, 22, icon=ico("clock", 22, C["sable"]))}</div>'
    for i, (a, bg, nom, m, h_) in enumerate(msgs):
        v += notif(i % 2 * 40, 84 + i * 124, 864, a, bg, nom, m, h_, fs=1.05)
    b += mise2(tete('Janvier,', 'tout repart en même temps.',
                    'Après deux semaines calmes, les demandes arrivent<br>d’un coup. Mieux vaut savoir ce qui vient.', 88, C['encre'], C['encre'], C['encre']),
               v, 84 + 4 * 124)
    return b


# ---------- 3 · janvier en sept rendez-vous (frise par semaine) ----------
RDV = [('Horaires et agenda', '', (0, 1)), ('Vœux', '', (0, 4)), ('Soldes d’hiver', 'e', (0.3, 4)), ('Galette ou repas', '', (0.6, 4)),
       ('Bilan de l’année', '', (0, 2)), ('Recrutements', '', (0, 2)), ('Recensement', 'c', (3, 4))]
SEM = ['4 au 10', '11 au 17', '18 au 24', '25 au 31']


def p3():
    b = fond('lavc') + hd(N, 2, 'lavc')
    lw, cw = 300, 151
    x0 = lw
    head_ = ''.join(f'<div style="position:absolute;left:{x0 + i * cw}px;top:0;width:{cw}px;text-align:center;font-weight:700;font-size:19px;color:{T}">{s}</div>'
                    for i, s in enumerate(SEM))
    grid = ''.join(f'<div style="position:absolute;left:{x0 + i * cw}px;top:40px;width:{cw - 6}px;height:{len(RDV) * 76}px;border-radius:18px;background:rgba(26,26,26,.04)"></div>'
                   for i in range(4))
    rows = ''
    for k, (t, tag, (a, z)) in enumerate(RDV):
        y = 40 + k * 76
        col = {'': C['lavf'], 'e': C['cor'], 'c': C['lavt']}[tag]
        fg = C['encre'] if tag == 'e' else C['sable']
        lab = {'': '', 'e': 'Commerces', 'c': 'Communes'}[tag]
        rows += (f'<div style="position:absolute;left:0;top:{y}px;width:{lw - 20}px;height:76px;display:flex;flex-direction:column;justify-content:center">'
                 f'<b style="font-size:25px">{k + 1}. {t}</b>'
                 + (f'<span style="font-weight:600;font-size:17px;color:{GRIS}">{lab}</span>' if lab else '') + '</div>')
        rows += (f'<div style="position:absolute;left:{x0 + round(a * cw) + 6}px;top:{y + 18}px;width:{round((z - a) * cw) - 18}px;height:40px;border-radius:20px;background:{col};'
                 f'box-shadow:{OMBRE}"></div>')
    mark = (f'<div style="position:absolute;left:{x0 + round(.3 * cw) + 6}px;top:{40 + 2 * 76 + 18}px;height:40px;display:flex;align-items:center;padding-left:16px;'
            f'font-weight:700;font-size:17px;color:{C["encre"]}">Mer. 6</div>')
    inner = f'<div style="position:relative;height:{40 + len(RDV) * 76}px">{head_}{grid}{rows}{mark}</div>'
    v = carte(0, 0, 904, inner, pad='30px 26px 30px', rad=38)
    note = (f'<div style="position:absolute;left:0;top:{40 + len(RDV) * 76 + 76}px;width:904px;font-weight:600;font-size:21px;color:{GRIS}">'
            f'Le 1er janvier est férié, le 2 et le 3 tombent un week-end : tout commence le lundi 4.</div>')
    b += mise2(tete('Janvier', 'en sept rendez-vous.',
                    'Certains reviennent chaque année, d’autres dépendent<br>de vous. Voici quand ils tombent, semaine par semaine.', 88, C['encre'], T),
               v + note, 40 + len(RDV) * 76 + 120)
    return b


# ---------- 4 · les vœux : une info, quatre formats ----------
def p4():
    b = fond('lav') + hd(N, 3, 'lav')
    w, h, g = 444, 404, 16
    # publication
    post = (f'{entete_post(NOM, "Sponsorisé non, juste partagé" if False else "", s=36)}'
            f'<div style="height:170px;border-radius:16px;background:{C["lavf"]};color:{C["sable"]};padding:18px 20px;box-sizing:border-box">'
            f'<div class="D" style="font-weight:760;font-size:34px;letter-spacing:-.03em;line-height:.95">Les vœux 2027</div>'
            f'<div style="margin-top:12px;font-weight:650;font-size:18px;color:{C["lavc"]}">Vendredi 15 janvier · 18{NB}h{NB}30</div>'
            f'<div style="font-weight:600;font-size:17px;color:{C["lavc"]}">Salle des fêtes · Ouvert à tous</div></div>')
    t1 = f'{ent("Publication")}<div style="margin-top:12px">{post}</div>{leg("Date, heure, lieu en grand", "Lisible en une seconde dans le fil.")}'
    # story
    sto = (f'<div style="flex:none;width:132px;height:236px;border-radius:22px;background:{C["encre"]};padding:6px;box-sizing:border-box">'
           f'<div style="height:100%;border-radius:17px;background:{C["lavf"]};padding:14px 10px;box-sizing:border-box;color:{C["sable"]}">'
           f'<div style="display:flex;gap:3px">' + ''.join(f'<span style="flex:1;height:3px;border-radius:2px;background:{"#fff" if i == 0 else "rgba(255,255,255,.4)"}"></span>' for i in range(3)) + '</div>'
           f'<div style="margin-top:44px">{pill("Demain", C["sable"], T, 26, 12)}</div>'
           f'<div class="D" style="margin-top:10px;font-weight:760;font-size:22px;line-height:.95;letter-spacing:-.03em">Les vœux<br>2027</div>'
           f'<div style="margin-top:8px;font-weight:650;font-size:12px;color:{C["lavc"]}">18{NB}h{NB}30</div>'
           f'<div style="margin-top:14px;height:26px;border-radius:13px;background:#fff;color:{T};display:grid;place-items:center;font-weight:700;font-size:11px">Voir l’agenda</div></div></div>')
    t2 = (f'{ent("Story")}<div style="margin-top:12px;display:flex;gap:20px;align-items:flex-start">{sto}'
          f'<div style="padding-top:6px">{leg("Un rappel la veille", "Avec un lien vers l’agenda du site.")}{leg("Plein écran", "Pensée pour le téléphone.")}</div></div>')
    # page du site
    site = (barre_nav('Agenda · Les vœux 2027') +
            f'<div class="D" style="font-weight:740;font-size:26px;letter-spacing:-.02em">Les vœux 2027</div>'
            + ''.join(f'<div style="margin-top:9px;display:flex;gap:10px;align-items:center;font-weight:600;font-size:17px">{ico(i, 20, T)}{t}</div>'
                      for i, t in (('clock', f'Vendredi 15 janvier, 18{NB}h{NB}30'), ('pin', 'Salle des fêtes, parking derrière'), ('heart', 'Accès de plain-pied'))))
    t3 = f'{ent("Page du site")}<div style="margin-top:12px;padding:16px 18px;border-radius:18px;background:rgba(26,26,26,.035)">{site}</div>{leg("Tous les détails pratiques", "Accès, stationnement, accessibilité.")}'
    # newsletter
    mail = (f'<div style="display:flex;align-items:center;gap:10px;padding-bottom:12px;border-bottom:2px solid rgba(26,26,26,.06)">{ico("mail", 24, T)}'
            f'<b style="font-size:18px">La lettre de janvier</b></div>'
            f'<div style="margin-top:12px;font-weight:550;font-size:17px;line-height:1.4">Vous êtes invités aux vœux 2027, le vendredi 15 janvier à 18{NB}h{NB}30, salle des fêtes.</div>'
            f'<div style="margin-top:12px;display:inline-flex;height:40px;padding:0 18px;border-radius:12px;background:{C["lavf"]};color:{C["sable"]};align-items:center;font-weight:700;font-size:15px">Tous les détails</div>')
    t4 = f'{ent("Lettre d’information")}<div style="margin-top:12px;padding:16px 18px;border-radius:18px;background:rgba(26,26,26,.035)">{mail}</div>{leg("Deux lignes et un lien", "Le détail reste sur le site.")}'
    v = tile(0, 0, w, h, t1) + tile(w + g, 0, w, h, t2) + tile(0, h + g, w, h, t3) + tile(w + g, h + g, w, h, t4)
    b += mise2(tete('Les vœux,', 'une info, quatre formats.',
                    'La même invitation ne s’écrit pas de la même façon<br>dans le fil, en story, sur le site et dans une lettre.', 84, C['encre'], C['encre'], C['encre']),
               v, 2 * h + g, gmin=44)
    return b


# ---------- 5 · galette ou repas : avant / après ----------
COUR = ('<svg viewBox="0 0 64 48" width="96" height="72" fill="none" stroke="{c}" stroke-width="3.4" stroke-linejoin="round">'
        '<path d="M6 40 4 12l15 13L32 6l13 19 15-13-2 28z"/><path d="M8 44h48"/></svg>')


def p5():
    b = fond('lavc') + hd(N, 4, 'lavc')
    w = 444
    av_ = (f'<div style="height:380px;border-radius:18px;background:{C["lavf"]};color:{C["sable"]};padding:24px;box-sizing:border-box;display:flex;flex-direction:column;justify-content:space-between">'
           f'{COUR.format(c=C["sable"])}<div><div class="D" style="font-weight:760;font-size:40px;letter-spacing:-.035em;line-height:.95">Galette<br>des rois</div>'
           f'<div style="margin-top:12px;font-weight:650;font-size:19px;color:{C["lavc"]}">Samedi 16 janvier · 15{NB}h</div>'
           f'<div style="font-weight:600;font-size:18px;color:{C["lavc"]}">Inscription à l’accueil</div></div></div>')
    ap = (f'<div style="height:380px;border-radius:18px;background:{C["lav"]};padding:24px;box-sizing:border-box;display:flex;flex-direction:column;justify-content:space-between">'
          f'<div style="display:flex;justify-content:space-between;align-items:center">{ico("cam", 54, C["encre"])}{pill("8 photos", C["sable"], T, 38, 17)}</div>'
          f'<div><div class="D" style="font-weight:760;font-size:40px;letter-spacing:-.035em;line-height:.95">Merci d’être<br>venus !</div>'
          f'<div style="margin-top:12px;font-weight:650;font-size:19px;color:rgba(26,26,26,.7)">Retour sur samedi en images</div></div></div>')
    c1 = f'{pill("Une semaine avant", C["lavc"], T, 40, 18)}<div style="margin-top:14px">{entete_post(NOM, s=36)}{av_}{icones_post()}</div>'
    c2 = f'{pill("Le lendemain", C["lavc"], T, 40, 18)}<div style="margin-top:14px">{entete_post(NOM, s=36)}{ap}{icones_post()}</div>'
    v = carte(0, 0, w, c1, pad='22px 24px 16px', rad=32) + carte(w + 16, 0, w, c2, pad='22px 24px 16px', rad=32)
    b += mise2(tete('La galette,', 'avant et après.',
                    'Repas des aînés, galette de l’association ou de l’équipe :<br>une invitation avant, un merci en photos après.', 88, C['encre'], T),
               v, 540)
    return b


# ---------- 6 · les soldes ----------
def p6():
    b = fond('lav') + hd(N, 5, 'lav')
    w = 430
    img = (f'<div style="position:relative;height:250px;border-radius:16px;overflow:hidden"><img src="{HD}cj-vitrine.jpg" style="position:absolute;left:0;top:-737px;width:982px;height:auto"></div>'
           f'<div style="margin-top:14px;padding:16px 18px;border-radius:16px;background:{C["corc"]}">'
           f'<div class="D" style="font-weight:760;font-size:32px;letter-spacing:-.03em">Soldes d’hiver</div>'
           f'<div style="margin-top:4px;font-weight:650;font-size:18px">Dès le mercredi 6 janvier</div></div>')
    post = entete_post('Votre boutique', s=36, ini='VB', bg=C['corc']) + img + icones_post()
    v = carte(0, 0, w, post, pad='22px 24px 16px', rad=32, rot=-1.2)
    et = [('Mar. 5', 'L’annonce', 'Date, horaires, ce qui est soldé.'), ('Mer. 6', 'Le jour J', 'Une story à l’ouverture.'),
          ('Fin janvier', 'La relance', 'Les derniers jours, les dernières tailles.')]
    rows = ''.join(f'<div style="display:flex;gap:16px;padding:20px 0;border-top:{"none" if i == 0 else "2px solid rgba(26,26,26,.07)"}">'
                   f'<span style="flex:none;width:110px;font-weight:750;font-size:19px;color:{T};padding-top:3px">{d}</span>'
                   f'<div><b style="font-size:24px">{t}</b><div style="margin-top:3px;font-weight:550;font-size:19px;line-height:1.35;color:{GRIS}">{s}</div></div></div>'
                   for i, (d, t, s) in enumerate(et))
    side = (f'{ent("Trois publications")}<div style="margin-top:6px">{rows}</div>'
            f'<div style="margin-top:8px;padding:16px 18px;border-radius:18px;background:{C["lavc"]};font-weight:600;font-size:19px;line-height:1.35">'
            f'Une commune peut relayer les soldes de ses commerces du centre.</div>')
    v += carte(w + 24, 40, 904 - w - 24, side, pad='26px 26px 24px', rad=32)
    b += mise2(tete('Les soldes,', 'dès le mercredi 6 janvier.',
                    'Annoncer la date, marquer le premier jour,<br>puis relancer avant la fin.', 84, C['encre'], C['encre'], C['encre']),
               v, 640)
    return b


# ---------- 7 · le recensement ----------
def p7():
    b = fond('lavc') + hd(N, 6, 'lavc')
    menu = (f'<div style="display:flex;align-items:center;gap:26px;padding-bottom:16px;border-bottom:2px solid rgba(26,26,26,.06)">'
            f'<b class="D" style="font-size:24px;letter-spacing:-.02em">Votre commune</b>'
            + ''.join(f'<span style="font-weight:{700 if m == "Actualités" else 550};font-size:19px;color:{T if m == "Actualités" else GRIS}">{m}</span>' for m in ('Démarches', 'Actualités', 'Agenda'))
            + '</div>')
    ag = [('CM', 'Claire M.', 'Secteur bourg'), ('JP', 'Julien P.', 'Secteur hameaux'), ('SL', 'Sophie L.', 'Secteur zone nord')]
    cartes = ''.join(f'<div style="flex:1;padding:18px 16px;border-radius:20px;background:rgba(26,26,26,.04);text-align:center">'
                     f'<div style="display:flex;justify-content:center">{av(a, C["lav"], s=72)}</div>'
                     f'<b style="display:block;margin-top:10px;font-size:22px">{n}</b><span style="font-weight:550;font-size:17px;color:{GRIS}">{s}</span></div>' for a, n, s in ag)
    art = (f'<div style="margin-top:22px">{pill("Recensement 2027", C["lavc"], T, 38, 17)}</div>'
           f'<div class="D" style="margin-top:12px;font-weight:740;font-size:36px;line-height:1.02;letter-spacing:-.03em">Voici les agents recenseurs<br>qui passeront chez vous</div>'
           f'<div style="margin-top:20px;display:flex;gap:14px">{cartes}</div>'
           + ''.join(f'<div style="margin-top:16px;display:flex;gap:12px;align-items:center;font-weight:600;font-size:20px">{coche(30, 9)}{t}</div>'
                     for t in ('Chaque agent porte une carte officielle avec sa photo.', 'Vous pouvez répondre en ligne avec les codes remis.')))
    v = carte(0, 0, 904, barre_nav('Votre commune · Actualités') + menu + art, pad='26px 34px 30px', rad=38)
    b += mise2(tete('Le recensement,', 'présenté avant qu’on sonne.',
                    'Dans les communes concernées, la collecte commence<br>fin janvier. Présenter les agents rassure les habitants.', 84, C['encre'], T),
               v, 700)
    return b


# ---------- 8 · le bilan de l'année ----------
MOIS = ['Janv.', 'Févr.', 'Mars', 'Avril', 'Mai', 'Juin', 'Juil.', 'Août', 'Sept.', 'Oct.', 'Nov.', 'Déc.']


def p8():
    b = fond('lav') + hd(N, 7, 'lav')
    cols = [C['lavf'], C['lavc'], C['sable'], C['lav']]
    grid = '<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:8px">' + ''.join(
        f'<div style="aspect-ratio:1;border-radius:12px;background:{cols[(i + i // 4) % 4]};display:flex;align-items:flex-end;padding:10px;box-sizing:border-box;'
        f'font-weight:700;font-size:17px;color:{C["sable"] if cols[(i + i // 4) % 4] == C["lavf"] else C["encre"]}">{m}</div>' for i, m in enumerate(MOIS)) + '</div>'
    post = (entete_post(NOM, s=36) + f'<div style="padding:14px;border-radius:16px;background:rgba(26,26,26,.04)">{grid}</div>' + icones_post()
            + f'<div style="margin-top:6px;font-weight:550;font-size:18px;line-height:1.4"><b>{NOM}</b> 2026 en douze images : un mois, un moment, une phrase.</div>')
    v = carte(0, 0, 470, post, pad='22px 24px 22px', rad=32, rot=-1.2)
    pts = [('Un mois, une image', 'Les photos de l’année, déjà prises.'), ('Une phrase par image', 'Ce qui s’est passé, en peu de mots.'),
           ('Publié début janvier', 'Pendant qu’on parle encore de l’année.')]
    rows = ''.join(f'<div style="padding:20px 0;border-top:{"none" if i == 0 else "2px solid rgba(26,26,26,.07)"}"><div style="display:flex;gap:12px;align-items:center">{coche(32, 9)}'
                   f'<b style="font-size:23px">{t}</b></div><div style="margin:6px 0 0 44px;font-weight:550;font-size:19px;color:{GRIS}">{s}</div></div>' for i, (t, s) in enumerate(pts))
    v += carte(494, 90, 410, rows, pad='14px 26px 12px', rad=32)
    b += mise2(tete('Le bilan,', 'l’année en douze images.',
                    'Une rétrospective simple à lire et à partager,<br>pour une mairie comme pour une entreprise.', 84, C['encre'], C['encre'], C['encre']),
               v, 640)
    return b


# ---------- 9 · le site à jour : horaires, agenda, recrutement ----------
def p9():
    b = fond('lavc') + hd(N, 8, 'lavc')
    arts = [('clock', '4 janvier', 'Nouveaux horaires d’accueil à partir de lundi'),
            ('pin', '5 janvier', 'L’agenda du premier trimestre est en ligne'),
            ('mail', '7 janvier', 'Nous recrutons : un ou une chargée d’accueil')]
    rows = ''.join(f'<div style="display:flex;gap:22px;align-items:center;padding:30px 0;border-top:2px solid rgba(26,26,26,.07)">'
                   f'<span style="flex:none;width:132px;height:112px;border-radius:18px;background:{[C["lavf"], C["lav"], C["lavc"]][k]};display:grid;place-items:center">'
                   f'{ico(i, 44, C["sable"] if k == 0 else C["encre"])}</span>'
                   f'<div><div style="font-weight:700;font-size:18px;color:{T}">{d}</div><div class="D" style="margin-top:4px;font-weight:720;font-size:28px;line-height:1.1;letter-spacing:-.02em">{t}</div></div></div>'
                   for k, (i, d, t) in enumerate(arts))
    menu = (f'<div style="display:flex;align-items:center;gap:26px;padding-bottom:16px">'
            f'<b class="D" style="font-size:24px;letter-spacing:-.02em">{NOM}</b>'
            + ''.join(f'<span style="font-weight:{700 if m == "Actualités" else 550};font-size:19px;color:{T if m == "Actualités" else GRIS}">{m}</span>' for m in ('Horaires', 'Actualités', 'Contact'))
            + '</div>')
    v = carte(0, 0, 904, barre_nav(f'{NOM} · Actualités') + menu + rows, pad='26px 34px 14px', rad=38)
    b += mise2(tete('Le site,', 'à jour dès la reprise.',
                    'Horaires, agenda du trimestre, offres d’emploi :<br>les pages qu’on vient consulter en janvier.', 88, C['encre'], T),
               v, 600)
    return b


# ---------- 10 · on peut s'en occuper ----------
DEC = [('Vœux en quatre formats', 'Publication, story, page, lettre', 4), ('Galette ou repas', 'Invitation, puis merci en photos', 2),
       ('Soldes ou relais des commerces', 'Annonce et relance', 2), ('Recensement', 'Page du site et publication', 2),
       ('Bilan de l’année', 'Une publication en carrousel', 1), ('Horaires, agenda, recrutement', 'Trois actualités du site', 3)]


def p10():
    b = fond('lavf') + hd(N, 9, 'lavf')
    rows = ''.join(f'<div style="display:flex;align-items:center;gap:18px;height:78px;border-top:2px solid rgba(26,26,26,.07)">'
                   f'{coche(36)}<span style="flex:1"><b style="font-size:23px">{t}</b><span style="font-weight:550;font-size:18px;color:{GRIS}"> · {s}</span></span>'
                   f'<span class="D" style="font-weight:760;font-size:27px;color:{T}">{u}{NB}u.</span></div>' for t, s, u in DEC)
    tot = sum(u for *_, u in DEC)
    cases = ''.join(f'<span style="flex:1;height:30px;border-radius:9px;background:{C["lavf"] if i < tot else "rgba(26,26,26,.08)"}"></span>' for i in range(15))
    inner = (f'<div style="display:flex;justify-content:space-between;align-items:center">{ent("Janvier, tout compris")}{pill("Essentiel", C["lavc"], T, 42, 18)}</div>'
             f'<div style="margin-top:12px">{rows}</div>'
             f'<div style="margin-top:6px;display:flex;justify-content:space-between;align-items:center;padding:20px 24px;border-radius:22px;background:{C["lavc"]}">'
             f'<b style="font-size:24px">Total du mois</b><span class="D" style="font-weight:780;font-size:36px;color:{T}">{tot} unités</span></div>'
             f'<div style="margin-top:18px;display:flex;gap:6px">{cases}</div>'
             f'<div style="margin-top:14px;font-weight:600;font-size:20px;color:{GRIS}">Essentiel : 15 unités par mois, 490{NB}€. Premier mois sans engagement.</div>')
    v = carte(0, 0, 904, inner, pad='30px 36px 30px', rad=40)
    b += mise2(tete('On peut', 's’en occuper.',
                    'Vous choisissez les rendez-vous, nous préparons tout.<br>Vous validez, et ça part à la date prévue.', 88, C['sable'], C['lavc'], 'rgba(248,245,242,.88)'),
               v, 760)
    return b


def p11():
    return fin(N, 10, MOTIF['lavf'], 'Un mois de janvier<br>bien préparé.', 'Écrivez-nous, on regarde ça ensemble.', C['lavc'])


PAGES = [(p1, C['lavc']), (p2, C['lav']), (p3, C['lavc']), (p4, C['lav']), (p5, C['lavc']), (p6, C['lav']),
         (p7, C['lavc']), (p8, C['lav']), (p9, C['lavc']), (p10, C['lavf']), (p11, C['lavf'])]

TEXTE = """Janvier, tout repart en même temps : horaires de reprise, vœux, soldes, recensement, recrutements.

Voici les sept rendez-vous du mois, semaine par semaine, et ce qu'on publie pour chacun.

Les vœux en quatre formats. La galette ou le repas des aînés, avant et après. Les soldes dès le mercredi 6 janvier. Le recensement, présenté avant que les agents sonnent. Le bilan de l'année en douze images. Et un site à jour dès la reprise.

Pour une commune comme pour une entreprise, tout tient dans une formule Essentiel : 15 unités par mois, 490 €.

Enregistrez ce post pour l'avoir sous la main à la reprise.

Écrivez-nous, on regarde ça ensemble."""
TAGS = "\n\n#communication #collectivites #entreprises #janvier2027 #reseauxsociaux"

if __name__ == '__main__':
    for i, (f, bg) in enumerate(PAGES):
        page(f'cj-{i + 1:02d}', bg, f(), end=1)
    print('ok')
