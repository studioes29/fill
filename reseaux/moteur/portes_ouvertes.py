"""Outil · « Vos portes ouvertes en 6 semaines » (jeudi 14 janvier 2027, 11 h).
Storytelling : couverture (visiteurs dans un atelier ouvert) → contexte (le rétroplanning en un coup d'œil) → les cinq temps,
un par page, chacun mis en scène sur de vrais supports (site, fiche Google, publication, affiche, mail, agenda, story)
→ fin. Famille corail (commerces, artisans, associations), couverture sable, 8 pages fixes, aucun dégradé, texte sur aplat.
Rendu : python3 portes_ouvertes.py ; render.py po-01..08."""
from kit_dec import *

N = 8
T = C['cort']
F = C['corf']
SEM = ['J-6', 'J-5', 'J-4', 'J-3', 'J-2', 'J-1', 'J']
DATE = 'Samedi 10 avril'
HEURES = '10 h à 18 h'


def fond_(nom):
    return motif('#C3604D', 2300, 120, -420) if nom == 'corf' else motif(MOTIF[nom], 2300, 120, -420)


def frise(a, b, dark=False):
    """Repère de semaines au-dessus du titre : J-6 … J, semaines a à b allumées."""
    out = ''
    for i, s in enumerate(SEM):
        on = a <= i <= b
        if dark:
            bg, fg = (C['sable'], F) if on else ('rgba(248,245,242,.12)', 'rgba(248,245,242,.55)')
        else:
            bg, fg = (F, C['sable']) if on else ('rgba(26,26,26,.07)', 'rgba(26,26,26,.45)')
        out += (f'<span style="flex:1;height:52px;border-radius:16px;background:{bg};color:{fg};display:grid;place-items:center;'
                f'font-weight:700;font-size:22px">{s}</span>')
    return f'<div style="display:flex;gap:8px;margin-bottom:34px">{out}</div>'


PORTE = ('<svg viewBox="0 0 24 24" width="{s}" height="{s}" fill="none" stroke="{c}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
         '<path d="M3 21h18"/><path d="M6 21V4h12v17"/><path d="M6 4l7 2.5V21"/><circle cx="10.6" cy="13" r=".6" fill="{c}"/></svg>')


def affiche(w, h, rad=18):
    """Affiche de l'événement (aplat corail foncé, pictogramme de porte, date)."""
    k = w / 300
    return (f'<div style="position:relative;width:{w}px;height:{h}px;border-radius:{rad}px;overflow:hidden;background:{F};padding:{round(26*k)}px;'
            f'display:flex;flex-direction:column;justify-content:space-between">'
            f'<span style="width:{round(74*k)}px;height:{round(74*k)}px;border-radius:50%;background:{C["corc"]};display:grid;place-items:center">{PORTE.format(s=round(44*k), c=F)}</span>'
            f'<div><div class="D" style="font-weight:760;font-size:{round(44*k)}px;line-height:.92;letter-spacing:-.035em;color:{C["sable"]}">Portes<br>ouvertes</div>'
            f'<div style="margin-top:{round(12*k)}px;font-weight:650;font-size:{round(19*k)}px;line-height:1.3;color:{C["corc"]}">{DATE}<br>{HEURES}</div>'
            f'<div style="margin-top:{round(12*k)}px;font-weight:600;font-size:{round(14*k)}px;color:rgba(248,245,242,.75)">Votre entreprise · entrée libre</div></div></div>')


def epingle(t, bg=None, fg=None):
    return pill(t, bg or C['corc'], fg or T, 42, 19, icon=check(fg or T, 18))


# ---------- 1 · couverture (fixe, sable) ----------
def p1():
    b = f'<div style="position:absolute;left:{M}px;top:{M}px">{logo(56, C["encre"], C["lav"], C["cor"])}</div>'
    b += f'<div style="position:absolute;right:{M}px;top:92px">{pill("À enregistrer", C["encre"], C["sable"], 58, 24, icon=ico("save", 24, C["sable"]))}</div>'
    b += cadre('po-verrier', M, 196, 904, 560, 'center 45%', 40)
    b += (f'<div style="position:absolute;left:{M}px;right:{M}px;top:806px">'
          f'<div class="D" style="font-weight:700;font-size:100px;line-height:.92;letter-spacing:-.05em">Vos portes ouvertes</div>'
          f'<div class="I" style="font-size:88px;line-height:1.04;letter-spacing:-.02em;color:{T};margin-top:6px">en 6 semaines.</div></div>')
    b += (f'<div style="position:absolute;left:{M}px;width:640px;top:1062px;font-weight:550;font-size:32px;line-height:1.3;color:rgba(26,26,26,.78)">'
          f'Le rétroplanning de communication,<br>semaine par semaine.</div>')
    b += rond_fleche(1080 - M - 104, 1350 - M - 104, C['encre'], C['sable'])
    return b


# ---------- 2 · contexte : le rétroplanning en un coup d'œil ----------
ETAPES = [('Poser les bases', 0, 1), ('Annoncer', 2, 2), ('Faire venir la presse', 3, 4), ('Montrer les coulisses', 5, 5), ('Le jour J et après', 6, 6)]


def p2():
    b = fond_('corc') + hd(N, 1, 'corc')
    lw, cw, g = 310, 68, 8
    head_ = ''.join(f'<span style="width:{cw}px;text-align:center;font-weight:700;font-size:20px;color:{GRIS}">{s}</span>' for s in SEM)
    rows = (f'<div style="display:flex;align-items:center;padding-bottom:16px"><span style="width:{lw}px">{ent("Rétroplanning", T)}</span>'
            f'<div style="display:flex;gap:{g}px">{head_}</div></div>')
    for i, (t, a, z) in enumerate(ETAPES):
        col = [C['cor'], F, C['cor'], F, C['encre']][i]
        x = a * (cw + g); w = (z - a + 1) * cw + (z - a) * g
        rows += (f'<div style="display:flex;align-items:center;height:100px;border-top:2px solid rgba(26,26,26,.07)">'
                 f'<span style="width:{lw}px;font-weight:700;font-size:29px">{t}</span>'
                 f'<div style="position:relative;width:{7 * cw + 6 * g}px;height:48px">'
                 f'<span style="position:absolute;left:{x}px;top:0;width:{w}px;height:48px;border-radius:24px;background:{col}"></span></div></div>')
    v = carte(0, 0, 904, rows, pad='36px 40px 20px', rad=36)
    b += mise2(tete('Une porte ouverte', 'se prépare par l’annonce.',
                    'Le jour J dépend de ce que les gens ont vu dans<br>les six semaines qui précèdent. Voici l’ordre que nous suivons.',
                    84, C['encre'], T), v, 640)
    return b


# ---------- 3 · J-6 : poser les bases ----------
def p3():
    b = fond_('cor') + hd(N, 2, 'cor')
    nav = barre_nav('votre-entreprise.fr/actualites', ('#FFD3C4', '#FFB8A3', '#FF8A6B'))
    site = (nav + f'<div style="display:flex;gap:22px;font-weight:650;font-size:17px;color:{GRIS};padding:0 4px 16px">'
            f'<b style="color:{C["encre"]}">Votre entreprise</b><span>Accueil</span><span style="color:{T}">Actualités</span><span>Contact</span></div>'
            f'<div style="border-radius:20px;background:{C["corc"]};padding:24px 26px">'
            f'<div style="font-weight:700;font-size:16px;letter-spacing:.08em;text-transform:uppercase;color:{T}">Actualité</div>'
            f'<div class="D" style="margin-top:8px;font-weight:720;font-size:38px;letter-spacing:-.03em">Portes ouvertes</div>'
            f'<div style="margin-top:6px;font-weight:600;font-size:21px">{DATE} · {HEURES}</div></div>'
            + ''.join(f'<div style="display:flex;gap:14px;align-items:center;padding:16px 4px 0">'
                      f'<span style="flex:none;width:40px;height:40px;border-radius:50%;background:{C["corc"]};display:grid;place-items:center">{ico(k, 22, T)}</span>'
                      f'<div><b style="font-size:20px">{t}</b><div style="font-weight:550;font-size:17px;color:{GRIS}">{s}</div></div></div>'
                      for k, t, s in [('pin', 'Adresse', '12 rue du Port, à côté de la mairie'), ('send', 'Accès', 'Parking gratuit, accès de plain-pied'),
                                      ('clock', 'Programme', 'Démonstrations toutes les heures')]))
    v = carte(0, 0, 560, site, pad='22px 26px 26px', rad=30)
    fiche = (f'<div style="font-weight:700;font-size:15px;letter-spacing:.08em;text-transform:uppercase;color:{GRIS}">Fiche Google · Événement</div>'
             f'<div style="display:flex;gap:16px;align-items:center;margin-top:14px">'
             f'<span style="flex:none;width:66px;border-radius:14px;overflow:hidden;text-align:center;box-shadow:inset 0 0 0 2px rgba(26,26,26,.08)">'
             f'<span style="display:block;background:{F};color:#fff;font-weight:700;font-size:14px;padding:3px 0">AVR.</span>'
             f'<span class="D" style="display:block;font-weight:760;font-size:30px;padding:4px 0">10</span></span>'
             f'<div><b style="font-size:23px">Portes ouvertes</b><div style="font-weight:550;font-size:18px;color:{GRIS}">{HEURES}</div></div></div>'
             f'<div style="margin-top:16px;display:flex;gap:10px"><span style="flex:1;height:46px;border-radius:23px;background:{F};color:#fff;display:grid;place-items:center;font-weight:650;font-size:18px">Itinéraire</span>'
             f'<span style="flex:1;height:46px;border-radius:23px;box-shadow:inset 0 0 0 2px rgba(26,26,26,.15);display:grid;place-items:center;font-weight:650;font-size:18px">Partager</span></div>')
    v += carte(560 - 40, 150, 424, fiche, pad='24px 26px', rad=30, rot=1.5)
    v += f'<div style="position:absolute;left:{560 - 10}px;top:400px;display:flex;flex-direction:column;gap:10px;align-items:flex-start">' \
         f'{epingle("La date et les horaires", "#fff")}{epingle("Sur Google et Facebook", "#fff")}</div>'
    b += mise2(tete('J-6 semaines :', 'poser les bases.',
                    'Fixer la date et les horaires, créer l’événement<br>sur votre fiche Google et sur Facebook,<br>préparer une page sur votre site.',
                    84, C['encre'], C['encre'], pre=frise(0, 1)), v, 560)
    return b


# ---------- 4 · J-4 : annoncer ----------
def p4():
    b = fond_('corc') + hd(N, 3, 'corc')
    post = (entete_post('Votre entreprise', 'Publication', 'VE', C['corc'], 40) + affiche(312, 312)
            + icones_post() + f'<div style="font-weight:550;font-size:18px;line-height:1.35;padding-top:6px"><b>Portes ouvertes</b> le {DATE.lower()}, de {HEURES}.</div>')
    v = carte(0, 20, 360, post, pad='20px 24px 22px', rad=30, rot=-2)
    # affiche A4 scotchée en vitrine
    v += (f'<div style="position:absolute;left:402px;top:0;transform:rotate(2deg)">'
          f'<div style="position:relative;padding:14px;background:#fff;border-radius:8px;box-shadow:{OMBRE}">{affiche(250, 354, 4)}'
          f'<span style="position:absolute;left:50%;top:-14px;margin-left:-40px;width:80px;height:28px;background:rgba(255,224,213,.92)"></span></div></div>')
    v += (f'<div style="position:absolute;left:428px;top:410px;display:flex;flex-direction:column;gap:10px;align-items:flex-start">'
          f'{epingle("En vitrine et à l’accueil", "#fff")}{epingle("Chez vos voisins commerçants", "#fff")}</div>')
    v += f'<div style="position:absolute;left:702px;top:40px;width:200px;transform:rotate(3deg)">' \
         f'<div style="padding:18px;border-radius:24px;background:#fff;box-shadow:{OMBRE}">' \
         f'<span style="display:grid;place-items:center;width:52px;height:52px;border-radius:50%;background:{F}">{ico("mail", 28, "#fff")}</span>' \
         f'<div style="margin-top:12px;font-weight:700;font-size:19px;line-height:1.2">Nous ouvrons nos portes</div>' \
         f'<div style="margin-top:6px;font-weight:550;font-size:16px;line-height:1.3;color:{GRIS}">À vos clients et contacts</div></div></div>'
    b += mise2(tete('J-4 semaines :', 'annoncer.',
                    'Une première publication avec la date, une affiche A4,<br>un mail à vos clients et à vos contacts.',
                    84, C['encre'], T, pre=frise(2, 2)), v, 540)
    return b


# ---------- 5 · J-3 à J-2 : la presse locale ----------
def p5():
    b = fond_('corf') + hd(N, 4, 'corf')
    mail = (f'<div style="display:flex;align-items:center;gap:14px;padding-bottom:14px;border-bottom:2px solid rgba(26,26,26,.07)">'
            f'<span style="display:grid;place-items:center;width:48px;height:48px;border-radius:50%;background:{C["corc"]}">{ico("mail", 26, T)}</span>'
            f'<div style="flex:1"><div style="font-weight:600;font-size:17px;color:{GRIS}">À : correspondant du quotidien local, radio locale</div>'
            f'<b style="font-size:22px">Portes ouvertes le 10 avril</b></div></div>'
            f'<div style="padding-top:14px;font-weight:550;font-size:19px;line-height:1.45;color:rgba(26,26,26,.78)">'
            f'Bonjour, nous ouvrons notre atelier au public le {DATE.lower()}, de {HEURES}. '
            f'Vous trouverez ci-joint deux photos et le programme.</div>'
            f'<div style="display:flex;gap:10px;padding-top:14px">{pill("2 photos", C["corc"], T, 38, 16)}{pill("Programme", C["corc"], T, 38, 16)}</div>')
    v = carte(0, 0, 560, mail, pad='24px 28px', rad=30, rot=-1.5)
    ev = [('Sam. 10 avril', 'Portes ouvertes · Votre entreprise', True), ('Sam. 10 avril', 'Marché de printemps', False), ('Dim. 11 avril', 'Concert à l’église', False)]
    ag = (ent('Agenda en ligne · office de tourisme', GRIS, 15)
          + ''.join(f'<div style="display:flex;gap:14px;align-items:center;margin-top:12px;padding:14px 16px;border-radius:18px;background:{C["corc"] if on else "rgba(26,26,26,.04)"}">'
                    f'<span style="flex:none;width:8px;height:44px;border-radius:4px;background:{F if on else "rgba(26,26,26,.15)"}"></span>'
                    f'<div><div style="font-weight:650;font-size:16px;color:{T if on else GRIS}">{d}</div><b style="font-size:20px;{"" if on else "color:rgba(26,26,26,.6)"}">{t}</b></div></div>'
                    for d, t, on in ev))
    v += carte(904 - 470, 250, 470, ag, pad='24px 26px', rad=30, rot=1.5)
    b += mise2(tete('J-3 à J-2 semaines :', 'faire venir la presse locale.',
                    'Une courte annonce au correspondant local et à la radio,<br>puis les agendas en ligne de l’office de tourisme<br>et de la commune.',
                    80, C['sable'], C['corc'], 'rgba(248,245,242,.88)', pre=frise(3, 4, True)), v, 590)
    return b


# ---------- 6 · J-1 : montrer les coulisses ----------
def p6():
    b = fond_('corc') + hd(N, 5, 'corc')

    def pp(k, pos, leg, rot, x, y):
        inner = (entete_post('Votre entreprise', '', 'VE', C['corc'], 36)
                 + f'<div style="position:relative;height:250px;border-radius:14px;overflow:hidden"><img src="{HD}{k}.jpg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{pos}"></div>'
                 + f'<div style="font-weight:550;font-size:17px;line-height:1.35;padding-top:12px">{leg}</div>')
        return carte(x, y, 300, inner, pad='18px 20px 20px', rad=28, rot=rot)
    v = pp('po-potier', 'center 55%', '<b>Le geste</b> que vous verrez samedi, au tour.', -2, 0, 10)
    v += pp('po-cuir', 'center 50%', '<b>L’outil</b> du jour : le maillet du sellier.', 1.5, 316, 60)
    story = (f'<div style="position:relative;width:250px;height:440px;border-radius:34px;background:{C["encre"]};padding:10px;box-shadow:{OMBRE}">'
             f'<div style="position:relative;height:100%;border-radius:26px;background:{F};padding:26px 22px;display:flex;flex-direction:column;justify-content:space-between">'
             f'<div style="display:flex;gap:6px"><span style="flex:1;height:4px;border-radius:2px;background:#fff"></span><span style="flex:1;height:4px;border-radius:2px;background:rgba(255,255,255,.4)"></span></div>'
             f'<div><div class="D" style="font-weight:760;font-size:46px;line-height:.95;letter-spacing:-.035em;color:{C["sable"]}">C’est<br>demain.</div>'
             f'<div style="margin-top:12px;font-weight:650;font-size:20px;line-height:1.3;color:{C["corc"]}">Portes ouvertes<br>{HEURES}</div></div>'
             f'<span style="align-self:flex-start;height:40px;padding:0 16px;border-radius:20px;background:#fff;display:inline-flex;align-items:center;font-weight:650;font-size:16px">Rappel la veille</span></div></div>')
    v += f'<div style="position:absolute;left:654px;top:0;transform:rotate(2deg)">{story}</div>'
    b += mise2(tete('J-1 semaine :', 'montrer les coulisses.',
                    'Deux publications sur ce que les visiteurs verront : un geste,<br>un outil, une personne de l’équipe. Puis un rappel en story.',
                    84, C['encre'], T, pre=frise(5, 5)), v, 470)
    return b


# ---------- 7 · le jour J et après ----------
def p7():
    b = fond_('cor') + hd(N, 6, 'cor')
    jour = (f'<div style="display:flex;justify-content:space-between;align-items:center;padding-bottom:14px">{ent("Pendant la journée", T, 15)}'
            f'{pill("Photos et courte vidéo", C["corc"], T, 36, 15, icon=ico("cam", 18, T))}</div>'
            f'<div style="position:relative;height:300px;border-radius:16px;overflow:hidden"><img src="{HD}po-atelier.jpg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:center 45%"></div>')
    v = carte(0, 0, 520, jour, pad='22px 24px 24px', rad=30, rot=-1.5)
    merci = (ent('Le lendemain', T, 15)
             + f'<div class="D" style="margin-top:10px;font-weight:720;font-size:34px;line-height:1;letter-spacing:-.03em">Merci d’être venus !</div>'
             + f'<div style="margin-top:10px;font-weight:550;font-size:18px;line-height:1.4;color:{GRIS}">Une publication de remerciement, avec les photos de la journée.</div>'
             + icones_post())
    v += carte(544, 30, 360, merci, pad='24px 26px 18px', rad=30, rot=1.5)
    v += notif(470, 400, 434, 'VE', C['corc'], 'Votre entreprise', 'Merci de votre visite samedi', 'Lundi', rot=-1)
    b += mise2(tete('Le jour J,', 'et le lendemain.',
                    'Des photos pendant la journée, un merci public le lendemain,<br>un mail aux visiteurs qui ont laissé leur adresse.',
                    84, C['encre'], C['encre'], pre=frise(6, 6)), v, 500)
    return b


def p8():
    return fin(N, 7, '#C3604D', 'Ce rétroplanning,<br>nous pouvons le tenir.', 'Parlons de votre communication.', C['corc'],
               sous='Annonces, affiche, presse et publications')


from v2 import notif

PAGES = [(p1, C['sable']), (p2, C['corc']), (p3, C['cor']), (p4, C['corc']), (p5, C['corf']), (p6, C['corc']), (p7, C['cor']), (p8, C['corf'])]

TEXTE = """Une porte ouverte réussie se joue dans les six semaines qui précèdent.

Voici le rétroplanning que nous suivons : poser les bases (date, fiche Google, page sur votre site), annoncer, faire venir la presse locale, montrer les coulisses, puis remercier le lendemain.

Journée portes ouvertes, inauguration, atelier ouvert : à enregistrer si vous ouvrez vos portes ce printemps.

Parlons de votre communication."""
TAGS = "\n\n#communication #portesouvertes #commerce #artisanat #TPE"

if __name__ == '__main__':
    for i, (f, bg) in enumerate(PAGES):
        page(f'po-{i + 1:02d}', bg, f(), end=1)
    print('ok')
