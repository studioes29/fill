"""Guide · « La com de janvier » (jeudi 31 décembre 2026, 11 h).
Version 2 (retour d'Ewen du 4 déc.) : même présentation que « La com de décembre » (guide2.py), le format qui revient chaque mois :
couverture avec le calendrier du mois et ses rendez-vous en tuiles, sommaire daté, une page par rendez-vous avec la semaine en tête
et deux exemples mis en scène (collectivité, entreprise), décompte en unités, fin « Parlons de votre mois de… ».
Publié au plus près du 1er (jeudi 31 déc.), inversé avec « Douze réglages » (mardi 29 déc.).
Dates : 4 janv. 2027 lundi ; soldes d'hiver le mercredi 6 (Code de commerce) ; recensement : collecte à partir du jeudi 21 janvier 2027 (Insee) ;
exemples fictifs : vœux le vendredi 15, galette le samedi 16. Aucune photo utilisée deux fois. Rendu : python3 com_janvier.py ; render.py cj-01..11."""
import lgen as G
from lgen import C, MOTIF, NB, PH, logo, motif, head, check, arrow, page
import guide2 as D
from guide2 import mot, tagc, img, ico, phone, post, avatar, F_D, JOURS_S, PY

N = 11
D.N = N
HDD = '/home/claude/photos_hd/'
for k in ['cj-rue', 'cj-accueil', 'cj-vitrine', 'cj-flutes', 'cj-porte', 'cj-table', 'cj-repas', 'cj-ruelle', 'cj-village']:
    PH[k] = f'file://{HDD}{k}.jpg'
T = C['lavt']
GRIS = 'rgba(26,26,26,.55)'
OMB = '0 22px 40px -24px rgba(20,10,50,.7)'


# ---------- briques reprises de guide2, avec le mois en paramètre ----------
def semaine(nums, hl, dark=False, hbg=None, hfg=None, off=()):
    hbg = hbg or C['lavf']; hfg = hfg or C['sable']
    base = C['sable'] if dark else C['encre']
    cw, g = 118, 13
    out = ''
    for i, n in enumerate(nums):
        x = 88 + i * (cw + g)
        if i == hl:
            out += (f'<div style="position:absolute;left:{x}px;top:176px;width:{cw}px;height:128px;border-radius:30px;background:{hbg};color:{hfg};'
                    f'display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 26px 50px -28px rgba(20,8,50,.75)">'
                    f'<span style="font-weight:650;font-size:20px;opacity:.85">{JOURS_S[i]}</span>'
                    f'<span style="{F_D};font-weight:800;font-size:60px;line-height:1;letter-spacing:-.05em">{n}</span>'
                    f'<span style="font-weight:650;font-size:18px;opacity:.85">janv.</span></div>')
        else:
            op = .22 if i in off else .5
            out += (f'<div style="position:absolute;left:{x}px;top:188px;width:{cw}px;height:104px;border-radius:26px;'
                    f'background:{"rgba(248,245,242,.06)" if dark else "rgba(255,255,255,.45)"};display:flex;flex-direction:column;align-items:center;justify-content:center;color:{base}">'
                    f'<span style="font-weight:600;font-size:18px;opacity:{op}">{JOURS_S[i]}</span>'
                    f'<span style="{F_D};font-weight:700;font-size:40px;line-height:1.05;letter-spacing:-.04em;opacity:{op}">{n}</span></div>')
    return out


def entete(n, t1, t2, nums, hl, dark=False, hbg=None, hfg=None, off=(), lg=None):
    tc, ic = (C['sable'], C['lav']) if dark else (C['encre'], C['lavt'])
    b = head(N, n, lg or logo(44, C['sable'] if dark else C['encre']), C['lav'] if dark else C['lavf'], 'rgba(248,245,242,.22)' if dark else 'rgba(26,26,26,.14)')
    b += semaine(nums, hl, dark, hbg, hfg, off)
    b += f'<div class="ttl" style="top:350px;color:{tc};font-size:64px">{t1}<span class="I" style="color:{ic}">{t2}</span></div>'
    return b


def story(x, y, w, h, rot, kind, ph, pos, titre, lab, jour, sous, accent, z=1):
    user = 'Votre collectivité' if kind == 'c' else 'Votre entreprise'
    sc = (f'<div style="position:absolute;inset:0">{img(ph, pos)}<div style="position:absolute;inset:0;background:rgba(15,8,30,.42)"></div>'
          f'<div style="position:absolute;left:16px;right:16px;top:44px;display:flex;gap:5px">' + ''.join(f'<span style="flex:1;height:4px;border-radius:2px;background:rgba(255,255,255,{.95 if i == 0 else .4})"></span>' for i in range(3)) + '</div>'
          f'<div style="position:absolute;left:18px;top:62px;display:flex;align-items:center;gap:10px">{avatar(kind, 36)}<span style="font-weight:650;font-size:17px;color:#fff">{user}</span></div>'
          f'<div style="position:absolute;left:28px;right:28px;top:126px;{F_D};font-weight:750;font-size:46px;line-height:.95;letter-spacing:-.03em;color:#fff">{titre}</div>'
          f'<div style="position:absolute;left:28px;right:28px;bottom:64px;border-radius:26px;background:#fff;padding:22px 24px;box-shadow:0 20px 40px -20px rgba(0,0,0,.6)">'
          f'<div style="font-weight:700;font-size:17px;letter-spacing:.08em;text-transform:uppercase;color:{accent}">{lab}</div>'
          f'<div style="display:flex;align-items:baseline;gap:10px;margin-top:6px"><span style="{F_D};font-weight:800;font-size:76px;line-height:1;letter-spacing:-.05em;color:{C["encre"]}">{jour}</span>'
          f'<span style="font-weight:650;font-size:24px;color:{C["encre"]}">janv.</span></div>'
          f'<div style="margin-top:4px;font-weight:500;font-size:19px;color:rgba(26,26,26,.6)">{sous}</div>'
          f'<div style="margin-top:16px;height:52px;border-radius:14px;background:{accent};display:grid;place-items:center;font-weight:700;font-size:19px;color:#fff">Me le rappeler</div></div></div>')
    return phone(x, y, w, rot, sc, h=h, z=z)


def quand(x, y, t):
    """Pastille posée sur le coin d'une publication (une semaine avant, le lendemain)."""
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;display:flex;align-items:center;gap:10px;height:48px;padding:0 22px;border-radius:999px;background:{C["encre"]};color:{C["sable"]};'
            f'font-weight:650;font-size:21px;z-index:5">{ico("clock", 20, C["sable"])}{t}</div>')


# ---------- 1 · couverture : le calendrier de janvier ----------
JOURS = {4: ('Reprise', 'cj-village'), 6: ('Soldes', 'cj-vitrine'), 8: ('Vœux', 'cj-flutes'), 12: ('Bilan', None), 16: ('Galette', 'cj-table'),
         19: ('Emploi', None), 21: ('Recensement', 'cj-porte')}
TBG = {12: C['cor'], 19: C['lavf']}
POS = {'cj-village': 'center 60%', 'cj-vitrine': 'center 70%', 'cj-flutes': '40% center', 'cj-table': '45% center', 'cj-porte': 'center 35%'}


def grille(top, cw=116, ch=108, gy=15):
    gx = (904 - 7 * cw) / 6
    out = ''
    # les quatre premières cases (lundi à jeudi, encore en décembre) portent le nom du mois
    w4 = 4 * cw + 3 * gx
    out += (f'<div style="position:absolute;left:88px;top:{top}px;width:{w4:.1f}px;height:{ch}px;border-radius:24px;background:{C["lavf"]};color:{C["sable"]};'
            f'box-shadow:{OMB};display:flex;align-items:center;justify-content:space-between;padding:0 26px;box-sizing:border-box">'
            f'<span style="{F_D};font-weight:760;font-size:44px;letter-spacing:-.04em">Janvier</span>'
            f'<span class="I" style="font-size:44px;color:{C["lavc"]}">2027</span></div>')
    for d in range(1, 32):
        k = d + 3  # le 1er janvier 2027 est un vendredi
        x = 88 + (k % 7) * (cw + gx); y = top + (k // 7) * (ch + gy)
        if d in JOURS:
            lab, ph = JOURS[d]
            bg = TBG.get(d, C['encre'])
            inner = (img(ph, POS.get(ph, 'center')) + '<div style="position:absolute;inset:0;background:rgba(20,10,40,.46)"></div>') if ph else ''
            fg = C['encre'] if bg == C['cor'] and not ph else C['sable']
            out += (f'<div style="position:absolute;left:{x:.1f}px;top:{y}px;width:{cw}px;height:{ch}px;border-radius:24px;overflow:hidden;background:{bg};box-shadow:{OMB}">{inner}'
                    f'<span style="position:absolute;left:14px;top:10px;{F_D};font-weight:800;font-size:42px;letter-spacing:-.04em;line-height:1;color:{fg}">{d}</span>'
                    f'<span style="position:absolute;left:12px;bottom:12px;font-weight:650;font-size:15px;letter-spacing:-.01em;color:{fg}">{lab}</span></div>')
        else:
            we = k % 7 >= 5 or d == 1
            out += (f'<div style="position:absolute;left:{x:.1f}px;top:{y}px;width:{cw}px;height:{ch}px;border-radius:24px;background:rgba(255,255,255,{.3 if we else .5});'
                    f'box-shadow:inset 0 0 0 2px rgba(255,255,255,{.55 if we else .85})">'
                    f'<span style="position:absolute;left:14px;top:10px;{F_D};font-weight:700;font-size:36px;letter-spacing:-.04em;line-height:1;color:rgba(91,63,156,{.2 if we else .32})">{d}</span></div>')
    return out


def p1():
    b = mot(MOTIF['lavc'])
    b += (f'<div style="position:absolute;left:88px;top:88px">{logo(56)}</div>'
          f'<div style="position:absolute;right:88px;top:90px">{tagc("Guide du mois", C["lavf"], C["sable"], 52, 24)}</div>')
    b += (f'<div style="position:absolute;left:88px;right:88px;top:196px"><div class="D" style="font-weight:650;font-size:136px;line-height:.9;letter-spacing:-.05em">La com</div>'
          f'<div class="I" style="font-size:112px;line-height:1.02;letter-spacing:-.02em;color:{C["lavt"]};margin-top:4px">de janvier.</div></div>')
    b += grille(500)
    b += (f'<div style="position:absolute;left:88px;right:88px;bottom:88px;height:104px;display:flex;align-items:center;justify-content:space-between">'
          f'<span style="font-weight:600;font-size:27px;line-height:1.35;color:rgba(26,26,26,.7)">Les rendez-vous à ne pas manquer<br>pour une collectivité ou une entreprise</span>'
          f'<span style="display:flex;align-items:center;justify-content:center;width:104px;height:104px;border-radius:50%;background:{C["encre"]}">{arrow(C["sable"], 42)}</span></div>')
    return b


# ---------- 2 · sommaire ----------
def p2():
    b = mot(MOTIF['lavf'])
    b += head(N, 1, logo(44, C['sable']), C['lav'], 'rgba(248,245,242,.24)')
    b += f'<div class="ttl" style="color:{C["sable"]};font-size:92px">Janvier en<span class="I" style="color:{C["lavc"]}">7 rendez-vous.</span></div>'
    items = [('4', 'La reprise : horaires et agenda', C['sable']), ('6', 'Les soldes d’hiver', C['cor']), ('8', 'Les vœux', C['encre']),
             ('12', 'Le bilan de l’année', C['lav']), ('16', 'La galette ou le repas', C['sable']), ('19', 'Les offres d’emploi', C['cor']),
             ('21', 'Le recensement', C['lav'])]
    for i, (d, t, bg) in enumerate(items):
        if i == 0:
            x, y, w = 88, 470, 904
        else:
            x = 88 + ((i - 1) % 2) * 460; y = 470 + (1 + (i - 1) // 2) * 202; w = 444
        fg = C['sable'] if bg == C['encre'] else C['encre']
        b += (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:186px;border-radius:30px;overflow:hidden;background:{bg};box-shadow:0 30px 60px -36px rgba(20,8,50,.7)">'
              f'<div style="position:absolute;left:28px;top:20px;display:flex;align-items:baseline;gap:8px;color:{fg}"><span style="{F_D};font-weight:800;font-size:84px;letter-spacing:-.05em;line-height:1">{d}</span><span style="font-weight:650;font-size:24px">janv.</span></div>'
              f'<div style="position:absolute;left:28px;right:24px;bottom:22px;{F_D};font-weight:650;font-size:30px;letter-spacing:-.02em;color:{fg}">{t}</div></div>')
    return b


W1 = list(range(4, 11)); W2 = list(range(11, 18)); W3 = list(range(18, 25))


# ---------- 3 · la reprise ----------
def p3():
    b = mot(MOTIF['lavc'])
    b += entete(2, 'Annoncer', 'la reprise.', W1, 0)
    b += post(88, PY, 440, -1.5, 'c', 'cj-rue', 'center 70%', 'Réouverture<br>lundi 4 janvier', 'La mairie rouvre lundi. Nouveaux horaires d’accueil et agenda du trimestre sont en ligne.')
    b += post(552, PY, 440, 1.5, 'e', 'cj-accueil', '30% center', 'De retour<br>le 4 janvier', 'Bonne année ! Nous reprenons lundi, aux horaires habituels. Les rendez-vous sont ouverts.')
    return b


# ---------- 4 · les soldes ----------
def p4():
    b = mot(MOTIF['lavc'])
    b += entete(3, 'Lancer', 'les soldes d’hiver.', W1, 2, hbg=C['cor'], hfg=C['encre'])
    b += story(108, PY, 370, 717, -2, 'c', 'cj-ruelle', 'center', 'Vos commerces<br>en soldes', 'Centre-ville', '6', 'Chez vos commerçants', C['lavf'])
    b += story_e(602, PY, 370, 717, 2)
    return b


def story_e(x, y, w, h, rot):
    """Story d'une boutique : aplat corail, grand chiffre, sans photo (la vitrine est déjà en couverture)."""
    sc = (f'<div style="position:absolute;inset:0;background:{C["cor"]}"></div>'
          f'<div style="position:absolute;left:16px;right:16px;top:44px;display:flex;gap:5px">' + ''.join(f'<span style="flex:1;height:4px;border-radius:2px;background:rgba(26,26,26,{.8 if i == 0 else .25})"></span>' for i in range(3)) + '</div>'
          f'<div style="position:absolute;left:18px;top:62px;display:flex;align-items:center;gap:10px">{avatar("e", 36)}<span style="font-weight:650;font-size:17px;color:{C["encre"]}">Votre entreprise</span></div>'
          f'<div style="position:absolute;left:28px;right:28px;top:136px;{F_D};font-weight:800;font-size:64px;line-height:.9;letter-spacing:-.04em;color:{C["encre"]}">Soldes<br>d’hiver</div>'
          f'<div style="position:absolute;left:28px;top:258px;{F_D};font-weight:800;font-size:124px;line-height:.9;letter-spacing:-.06em;color:{C["sable"]}">-30<span style="font-size:64px">{NB}%</span></div>'
          f'<div style="position:absolute;left:28px;right:28px;top:376px;font-weight:650;font-size:22px;line-height:1.3;color:{C["encre"]}">sur la collection d’hiver</div>'
          f'<div style="position:absolute;left:28px;right:28px;bottom:64px;border-radius:26px;background:#fff;padding:20px 24px">'
          f'<div style="font-weight:700;font-size:17px;letter-spacing:.08em;text-transform:uppercase;color:{C["corf"]}">Ça commence</div>'
          f'<div style="margin-top:4px;{F_D};font-weight:760;font-size:28px;letter-spacing:-.03em;white-space:nowrap">mercredi 6 janvier</div>'
          f'<div style="margin-top:14px;height:52px;border-radius:14px;background:{C["corf"]};display:grid;place-items:center;font-weight:700;font-size:19px;color:#fff">Me le rappeler</div></div>')
    return phone(x, y, w, rot, sc, h=h)


# ---------- 5 · les vœux : une info, quatre formats ----------
COLS = [88 + 105 + i * 231 for i in range(4)]


def p5():
    b = mot('rgba(184,164,255,.08)')
    b += entete(4, 'Les vœux,', 'une info, quatre formats.', W1, 4, dark=True, hbg=C['lav'], hfg=C['encre'])
    c0, c1, c2, c3 = COLS
    sh = 'box-shadow:0 50px 80px -30px rgba(0,0,0,.8)'
    # publication
    b += (f'<div style="position:absolute;left:{c0 - 100}px;top:610px;width:200px;transform:rotate(-3deg);border-radius:16px;background:#fff;padding:12px;box-sizing:border-box;{sh}">'
          f'<div style="display:flex;align-items:center;gap:8px;padding-bottom:10px">{avatar("c", 26)}<span style="font-weight:700;font-size:13px">Votre collectivité</span></div>'
          f'<div style="height:176px;border-radius:10px;background:{C["lavf"]};color:{C["sable"]};padding:16px 14px;box-sizing:border-box">'
          f'<div style="{F_D};font-weight:780;font-size:32px;line-height:.92;letter-spacing:-.04em">Les vœux<br>2027</div>'
          f'<div style="margin-top:14px;font-weight:700;font-size:14px;color:{C["lavc"]}">Vendredi 15 janvier<br>18{NB}h{NB}30 · Salle des fêtes</div></div>'
          f'<div style="display:flex;gap:10px;padding:10px 2px 2px">{ico("heart", 18)}{ico("com", 18)}{ico("send", 18)}</div></div>')
    # story
    sc = (f'<div style="position:absolute;inset:0;background:{C["lav"]}"></div>'
          f'<div style="position:absolute;left:12px;right:12px;top:38px;display:flex;gap:4px">' + ''.join(f'<span style="flex:1;height:3px;border-radius:2px;background:rgba(26,26,26,{.8 if i == 0 else .25})"></span>' for i in range(3)) + '</div>'
          f'<div style="position:absolute;left:16px;right:12px;top:74px;{F_D};font-weight:780;font-size:30px;line-height:.92;letter-spacing:-.04em;color:{C["encre"]}">Les vœux,<br>c’est<br>demain</div>'
          f'<div style="position:absolute;left:14px;right:14px;bottom:22px;padding:12px;border-radius:14px;background:#fff;{F_D};font-weight:700;font-size:18px;line-height:1;text-align:center">18{NB}h{NB}30</div>')
    b += phone(c1 - 90, 580, 180, 2, sc, h=360)
    # page du site
    b += (f'<div style="position:absolute;left:{c2 - 100}px;top:620px;width:200px;transform:rotate(-2deg);border-radius:16px;background:#fff;padding:12px 14px 16px;box-sizing:border-box;{sh}">'
          f'<div style="display:flex;gap:5px;padding-bottom:10px">' + ''.join(f'<span style="width:9px;height:9px;border-radius:50%;background:{c}"></span>' for c in ('#E9E1FF', '#DDD2FF', '#CDBEFF')) + '</div>'
          f'<div style="font-weight:700;font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:{T}">Agenda</div>'
          f'<div style="margin-top:4px;{F_D};font-weight:760;font-size:23px;letter-spacing:-.03em;line-height:1">Cérémonie<br>des vœux</div>'
          + ''.join(f'<div style="margin-top:9px;display:flex;gap:7px;align-items:center;font-weight:600;font-size:13px">{ico(i, 15, T)}{t}</div>'
                    for i, t in (('clock', f'Ven. 15 janv., 18{NB}h{NB}30'), ('pin', 'Salle des fêtes'), ('heart', 'Accès de plain-pied')))
          + f'<div style="margin-top:12px;height:32px;border-radius:9px;background:{C["lavf"]};color:{C["sable"]};display:grid;place-items:center;font-weight:700;font-size:13px">Ajouter à mon agenda</div></div>')
    # lettre d'information
    b += (f'<div style="position:absolute;left:{c3 - 100}px;top:630px;width:200px;transform:rotate(3deg);border-radius:16px;background:{C["sable"]};padding:14px 14px 18px;box-sizing:border-box;{sh}">'
          f'<div style="display:flex;align-items:center;gap:8px;padding-bottom:10px;border-bottom:2px solid rgba(26,26,26,.08)">{ico("mail", 18, T)}<b style="font-size:13px">La lettre de janvier</b></div>'
          f'<div style="margin-top:12px;{F_D};font-weight:760;font-size:22px;letter-spacing:-.03em;line-height:1">Vous êtes<br>invités</div>'
          f'<div style="margin-top:8px;font-weight:550;font-size:13px;line-height:1.4;color:rgba(26,26,26,.72)">Les vœux 2027 ont lieu le vendredi 15 janvier à 18{NB}h{NB}30.</div>'
          f'<div style="margin-top:12px;display:inline-flex;height:30px;padding:0 14px;border-radius:9px;background:{C["cor"]};align-items:center;font-weight:700;font-size:13px">Tous les détails</div></div>')
    # frise
    b += f'<div style="position:absolute;left:{c0}px;right:{1080 - c3}px;top:1048px;height:4px;border-radius:2px;background:rgba(248,245,242,.2)"></div>'
    for (lab, txt), x in zip([('Publication', 'Date et lieu en grand'), ('Story', 'Le rappel de la veille'), ('Site', 'Les détails pratiques'), ('Lettre', 'Deux lignes et un lien')], COLS):
        b += (f'<div style="position:absolute;left:{x - 105}px;top:1030px;width:210px;display:flex;flex-direction:column;align-items:center;gap:14px">'
              f'<span style="width:40px;height:40px;border-radius:50%;background:{C["lav"]};box-shadow:0 0 0 8px rgba(184,164,255,.25)"></span>'
              f'<span style="{F_D};font-weight:750;font-size:34px;color:{C["sable"]}">{lab}</span>'
              f'<span style="text-align:center;font-weight:500;font-size:23px;line-height:1.3;color:rgba(248,245,242,.7)">{txt}</span></div>')
    return b


# ---------- 6 · le bilan de l'année ----------
def chiffres(bg, fg, acc, lignes):
    rows = ''.join(f'<div style="display:flex;align-items:baseline;gap:12px;{"margin-top:10px" if i else ""}"><span style="{F_D};font-weight:800;font-size:{60 if i == 0 else 46}px;letter-spacing:-.05em;line-height:1;color:{acc}">{n}</span>'
                   f'<span style="font-weight:650;font-size:20px;color:{fg}">{t}</span></div>' for i, (n, t) in enumerate(lignes))
    return (f'<div style="position:absolute;inset:0;background:{bg};padding:26px 26px;box-sizing:border-box;display:flex;flex-direction:column;justify-content:space-between">'
            f'<div style="{F_D};font-weight:760;font-size:34px;letter-spacing:-.03em;line-height:.95;color:{fg}">2026<br>en chiffres</div><div>{rows}</div></div>')


def p6():
    b = mot(MOTIF['lavc'])
    b += entete(5, 'Faire le bilan', 'de l’année en chiffres.', W2, 1, hbg=C['cor'], hfg=C['encre'])
    b += post(88, PY, 440, -1.5, 'c', None, None, '', 'Une année à vos côtés. Merci à toutes celles et ceux qui font vivre la commune.',
              vis=chiffres(C['lavf'], C['sable'], C['lavc'], [('38', 'naissances'), ('12', 'chantiers menés'), ('64', 'événements')]), dots=5)
    b += post(552, PY, 440, 1.5, 'e', None, None, '', 'Merci pour votre confiance cette année. Voici 2026 en quelques chiffres.',
              vis=chiffres(C['encre'], C['sable'], C['cor'], [('1 240', 'commandes'), ('3', 'recrutements'), ('1', 'nouvel atelier')]), dots=5)
    return b


# ---------- 7 · la galette : avant et après ----------
COUR = ('<svg viewBox="0 0 64 48" width="92" height="69" fill="none" stroke="{c}" stroke-width="3.6" stroke-linejoin="round" stroke-linecap="round">'
        '<path d="M6 40 4 12l15 13L32 6l13 19 15-13-2 28z"/><path d="M8 45h48"/></svg>')


def p7():
    b = mot(MOTIF['lav'])
    b += entete(6, 'La galette,', 'avant et après.', W2, 5, hbg=C['encre'], hfg=C['sable'], lg=logo(44, C['encre'], C['lavf']))
    inv = (f'<div style="position:absolute;inset:0;background:{C["lavf"]};padding:28px;box-sizing:border-box;display:flex;flex-direction:column;justify-content:space-between">'
           f'{COUR.format(c=C["sable"])}<div><div style="{F_D};font-weight:780;font-size:52px;letter-spacing:-.04em;line-height:.92;color:{C["sable"]}">Galette<br>des rois</div>'
           f'<div style="margin-top:14px;font-weight:650;font-size:21px;color:{C["lavc"]}">Samedi 16 janvier · 15{NB}h</div></div></div>')
    b += post(88, PY + 46, 440, -1.5, 'c', None, None, '', 'Salle des fêtes. Inscription à l’accueil jusqu’au samedi 9.', vis=inv)
    b += post(552, PY + 46, 440, 1.5, 'e', 'cj-repas', 'center', 'Merci d’être<br>venus', 'Retour en images sur la galette de l’équipe.', dots=4)
    b += quand(88, PY - 26, 'Une semaine avant') + quand(552, PY - 26, 'Le lendemain')
    return b


# ---------- 8 · l'offre d'emploi ----------
def offre(bg, fg, acc, sur, poste, det):
    return (f'<div style="position:absolute;inset:0;background:{bg};padding:28px;box-sizing:border-box;display:flex;flex-direction:column;justify-content:space-between">'
            f'<div><span style="display:inline-flex;height:44px;padding:0 18px;border-radius:999px;background:{acc};color:{C["encre"]};align-items:center;font-weight:700;font-size:19px">{sur}</span></div>'
            f'<div><div style="{F_D};font-weight:780;font-size:50px;letter-spacing:-.04em;line-height:.94;color:{fg}">{poste}</div>'
            f'<div style="margin-top:14px;font-weight:650;font-size:20px;line-height:1.35;color:{fg};opacity:.8">{det}</div></div></div>')


def p8():
    b = mot(MOTIF['lavc'])
    b += entete(7, 'Diffuser', 'une offre d’emploi.', W3, 1)
    b += post(88, PY, 440, -1.5, 'c', None, None, '', 'La commune recrute. Fiche de poste et candidature en ligne, rubrique Offres d’emploi.',
              vis=offre(C['sable'], C['encre'], C['lav'], 'La commune recrute', 'Agent<br>d’accueil', f'Temps complet · Dès mars<br>Candidatures jusqu’au 5 février'))
    b += post(552, PY, 440, 1.5, 'e', None, None, '', 'L’équipe s’agrandit ! Envoyez-nous votre candidature, on vous répond sous huit jours.',
              vis=offre(C['encre'], C['sable'], C['cor'], 'Nous recrutons', 'Vendeur ou<br>vendeuse', f'CDI · 35{NB}h · Dès février<br>Débutants acceptés'))
    return b


# ---------- 9 · le recensement ----------
def p9():
    b = mot(MOTIF['lavc'])
    b += entete(8, 'Présenter', 'le recensement.', W3, 3)
    menu = (f'<div style="display:flex;align-items:center;gap:26px;padding-bottom:16px;border-bottom:2px solid rgba(26,26,26,.06)">'
            f'<b class="D" style="font-size:24px;letter-spacing:-.02em">Votre commune</b>'
            + ''.join(f'<span style="font-weight:{700 if m == "Actualités" else 550};font-size:19px;color:{T if m == "Actualités" else GRIS}">{m}</span>' for m in ('Démarches', 'Actualités', 'Agenda'))
            + '</div>')
    nav = (f'<div style="display:flex;align-items:center;gap:10px;padding:0 0 20px">'
           + ''.join(f'<span style="width:14px;height:14px;border-radius:50%;background:{c}"></span>' for c in ('#E9E1FF', '#DDD2FF', '#CDBEFF'))
           + f'<span style="flex:1;margin-left:12px;height:38px;border-radius:19px;background:rgba(26,26,26,.05);display:flex;align-items:center;padding:0 18px;font-weight:550;font-size:18px;color:{GRIS}">Votre commune · Actualités</span></div>')
    ag = [('CM', 'Claire M.', 'Secteur bourg'), ('JP', 'Julien P.', 'Secteur hameaux'), ('SL', 'Sophie L.', 'Secteur nord')]
    cartes = ''.join(f'<div style="flex:1;padding:18px 16px;border-radius:20px;background:rgba(26,26,26,.04);text-align:center">'
                     f'<div style="display:flex;justify-content:center"><span style="width:72px;height:72px;border-radius:50%;background:{C["lav"]};display:grid;place-items:center;font-weight:750;font-size:26px">{a}</span></div>'
                     f'<b style="display:block;margin-top:10px;font-size:22px">{n}</b><span style="font-weight:550;font-size:17px;color:{GRIS}">{s}</span></div>' for a, n, s in ag)
    coche = lambda: f'<span style="flex:none;width:30px;height:30px;border-radius:9px;background:{C["lavf"]};display:grid;place-items:center">{check(C["sable"], 17)}</span>'
    art = (f'<div style="margin-top:22px"><span class="tag" style="background:{C["lavc"]};color:{T}">Recensement 2027 · à partir du jeudi 21 janvier</span></div>'
           f'<div class="D" style="margin-top:14px;font-weight:740;font-size:38px;line-height:1.02;letter-spacing:-.03em">Voici les agents recenseurs<br>qui passeront chez vous</div>'
           f'<div style="margin-top:22px;display:flex;gap:14px">{cartes}</div>'
           + ''.join(f'<div style="margin-top:18px;display:flex;gap:12px;align-items:center;font-weight:600;font-size:21px">{coche()}{t}</div>'
                     for t in ('Chaque agent porte une carte officielle avec sa photo.', 'Vous pouvez répondre en ligne avec les codes remis.')))
    b += (f'<div class="card" style="left:88px;right:88px;top:{PY + 20}px;box-sizing:border-box;padding:26px 34px 32px;border-radius:38px">{nav}{menu}{art}</div>')
    b += f'<div style="position:absolute;right:112px;top:{PY - 6}px;display:flex;align-items:center;height:48px;padding:0 22px;border-radius:999px;background:{C["lavf"]};color:{C["sable"]};font-weight:650;font-size:21px;z-index:5">Communes concernées</div>'
    return b


# ---------- 10 · on peut s'en occuper ----------
DET = [('4 janv.', 'La reprise', 'Horaires et agenda sur le site', 2), ('6 janv.', 'Les soldes', 'Annonce et relance', 2),
       ('8 janv.', 'Les vœux', 'Publication, story, page, lettre', 4), ('12 janv.', 'Le bilan', 'Carrousel', 1),
       ('16 janv.', 'La galette', 'Invitation, puis merci en photos', 2), ('19 janv.', 'L’offre d’emploi', 'Publication', 1),
       ('21 janv.', 'Le recensement', 'Page du site, publication', 2)]


def p10():
    b = mot(MOTIF['lavc'])
    b += head(N, 9, logo(44), C['lavf'], 'rgba(26,26,26,.14)')
    b += f'<div class="ttl" style="color:{C["encre"]};font-size:84px">Tout ce mois,<span class="I" style="color:{C["lavt"]}">on peut s’en occuper.</span></div>'
    rows = ''.join(f'<div style="display:flex;align-items:center;gap:20px;height:66px;{"border-top:2px solid rgba(26,26,26,.07)" if i else ""}">'
                   f'<span style="flex:none;width:118px;font-weight:700;font-size:22px;color:{C["lavt"]}">{d}</span>'
                   f'<span style="flex:1;font-weight:600;font-size:25px">{t}<span style="font-weight:500;font-size:20px;color:rgba(26,26,26,.5)"> · {x}</span></span>'
                   f'<span class="tag" style="height:42px;font-size:21px;background:{C["lavc"]};color:{C["lavt"]}">{u}{NB}u.</span></div>' for i, (d, t, x, u) in enumerate(DET))
    tot = sum(u for *_, u in DET)
    b += f'<div class="card" style="left:88px;right:88px;top:470px;padding:14px 36px;border-radius:36px">{rows}</div>'
    b += (f'<div style="position:absolute;left:88px;right:88px;top:1016px;height:246px;border-radius:40px;background:{C["lavf"]};padding:0 44px;display:flex;align-items:center;gap:40px">'
          f'<div style="flex:none;{F_D};font-weight:800;font-size:120px;line-height:.9;letter-spacing:-.05em;color:{C["sable"]}">{tot}<span style="font-size:40px;font-weight:650;letter-spacing:0"> unités</span></div>'
          f'<div style="font-weight:550;font-size:28px;line-height:1.38;color:{C["sable"]}">Tout tient dans la formule <b>Essentiel</b> :<br>15 unités, <b>490{NB}€ par mois</b>.</div></div>')
    return b


# ---------- 11 · fin ----------
def p11():
    b = motif(MOTIF['lavf'], 1700, 300, -220)
    b += f'<div style="position:absolute;right:88px;top:96px">{G.dashes(N, 10, C["lavc"], "rgba(248,245,242,.24)")}</div>'
    b += f'<div style="position:absolute;left:0;right:0;top:250px;display:flex;justify-content:center">{logo(210, C["sable"])}</div>'
    b += (f'<div style="position:absolute;left:88px;right:88px;top:560px;text-align:center">'
          f'<div class="D" style="font-weight:650;font-size:84px;line-height:.98;letter-spacing:-.035em;color:{C["sable"]}">Parlons de votre<br>mois de janvier.</div>'
          f'<div class="I" style="font-size:46px;color:{C["lavc"]};margin-top:22px">Premier mois sans engagement.</div></div>')
    b += (f'<div style="position:absolute;left:0;right:0;top:960px;display:flex;flex-direction:column;align-items:center;gap:30px">'
          f'<span style="display:inline-flex;align-items:center;gap:16px;height:100px;padding:0 46px 0 38px;border-radius:999px;background:{C["blanc"]};box-shadow:0 0 0 10px {C["lav"]};font-weight:650;font-size:40px">fill.studioes.fr</span>'
          f'<span style="font-weight:500;font-size:28px;color:rgba(248,245,242,.75)">Collectivités et entreprises, partout en France</span></div>')
    return b


PAGES = [(p1, C['lavc']), (p2, C['lavf']), (p3, C['lavc']), (p4, C['lavc']), (p5, C['encre']), (p6, C['lavc']), (p7, C['lav']),
         (p8, C['lavc']), (p9, C['lavc']), (p10, C['lavc']), (p11, C['lavf'])]

TEXTE = """Janvier, tout repart en même temps. Voici les sept rendez-vous du mois, date par date, et ce qu'on publie pour chacun.

Le 4, la reprise : horaires et agenda à jour. Le 6, les soldes d'hiver. Le 8, l'invitation aux vœux, en quatre formats. Le 12, le bilan de l'année en chiffres. Le 16, la galette, avant et après. Le 19, l'offre d'emploi. Le 21, le recensement dans les communes concernées, présenté avant que les agents sonnent.

Pour une commune comme pour une entreprise, tout tient dans une formule Essentiel : 15 unités par mois, 490 €.

Enregistrez ce post pour l'avoir sous la main à la reprise.

Parlons de votre mois de janvier."""
TAGS = "\n\n#communication #collectivites #entreprises #janvier2027 #reseauxsociaux"

if __name__ == '__main__':
    for i, (f, bg) in enumerate(PAGES):
        page(f'cj-{i + 1:02d}', bg, f(), end=1)
    print('ok')
