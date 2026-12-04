"""Outil · « Douze réglages pour démarrer 2027 » (jeudi 31 décembre 2026, 11 h).
Storytelling : couverture (à enregistrer) → contexte (un réglage oublié, trois exemples) → les douze réglages en trois fiches
à cocher (accès, infos pratiques, organisation) → ce que l'abonnement règle déjà (cinq cases, d'après la page Fonctionnement :
espace de demande, calendrier, fichiers et gabarits, point mensuel) → fin. Famille lavande, couverture sable, 7 pages fixes.
Rendu : python3 douze_reglages.py ; render.py dr-01..07."""
from kit_dec import *

N = 7
T = C['lavt']

REG = [
    ('Les accès,', 'entre de bonnes mains.', 'Personne ne devrait être seul à pouvoir ouvrir un compte.', [
        ('Une adresse unique pour les demandes', 'Plus de demandes perdues entre trois boîtes.'),
        ('Deux personnes par compte', 'Réseaux, site, fiche Google : jamais un seul accès.'),
        ('Les mots de passe dans un coffre', 'Partagé, plutôt que dans un carnet ou un courriel.'),
        ('Le nom de domaine noté', 'Sa date de renouvellement dans l’agenda.')]),
    ('Les infos pratiques,', 'les mêmes partout.', 'Un horaire différent d’un support à l’autre,<br>et c’est le mauvais qu’on retient.', [
        ('Les mêmes horaires partout', 'Site, fiche Google, réseaux, porte d’entrée.'),
        ('Téléphone et adresse vérifiés', 'Sur chaque support, signature des courriels comprise.'),
        ('Les mentions légales à jour', 'Responsable de publication, hébergeur, contact.'),
        ('Des présentations claires', 'Chaque bio dit qui vous êtes et comment vous joindre.')]),
    ('L’organisation,', 'posée pour l’année.', 'Ce qui se range en janvier fait gagner<br>du temps tous les mois.', [
        ('Le calendrier de l’année', 'Les grands rendez-vous connus dès janvier.'),
        ('Une photothèque rangée', 'Par thème et par date, avec les autorisations.'),
        ('Logo et couleurs au même endroit', 'Un seul dossier, les bons fichiers.'),
        ('Un point chaque mois', 'Ce qui est paru, ce qui arrive.')]),
]
FILL = {1, 9, 10, 11, 12}
COURT = ['Adresse unique', 'Deux accès', 'Coffre', 'Domaine', 'Horaires', 'Coordonnées', 'Mentions', 'Bios',
         'Calendrier', 'Photothèque', 'Logo, couleurs', 'Point mensuel']


def case_vide(s=40):
    return f'<span style="flex:none;width:{s}px;height:{s}px;border-radius:11px;box-shadow:inset 0 0 0 3px {C["lavf"]};background:#fff"></span>'


# ---------- 1 · couverture (fixe, sable) ----------
def p1():
    b = f'<div style="position:absolute;left:{M}px;top:{M}px">{logo(56, C["encre"], C["lav"], C["cor"])}</div>'
    b += f'<div style="position:absolute;right:{M}px;top:92px">{pill("À enregistrer", C["encre"], C["sable"], 58, 24, icon=ico("save", 24, C["sable"]))}</div>'
    b += (f'<div style="position:absolute;left:{M}px;right:{M}px;top:196px">'
          f'<div class="D" style="font-weight:700;font-size:104px;line-height:.92;letter-spacing:-.05em">Douze réglages</div>'
          f'<div class="I" style="font-size:86px;line-height:1.04;letter-spacing:-.02em;color:{T};margin-top:6px">pour démarrer 2027.</div>'
          f'<div style="margin-top:26px;font-weight:550;font-size:32px;line-height:1.3;color:rgba(26,26,26,.78)">Une liste à cocher en janvier,<br>pour être tranquille toute l’année.</div></div>')
    # panneau de réglages : douze interrupteurs, les premiers déjà activés
    tw, th, g = 208, 150, 24
    v = ''
    for i, t in enumerate(COURT):
        on = i < 5
        x = (i % 4) * (tw + g); y = (i // 4) * (th + g)
        sw = (f'<span style="display:block;width:76px;height:42px;border-radius:21px;background:{C["lavf"] if on else "rgba(26,26,26,.14)"};position:relative">'
              f'<span style="position:absolute;top:5px;left:{39 if on else 5}px;width:32px;height:32px;border-radius:50%;background:#fff;box-shadow:0 3px 8px rgba(26,26,26,.25)"></span></span>')
        v += (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{tw}px;height:{th}px;box-sizing:border-box;padding:20px 20px 0;border-radius:28px;background:#fff;box-shadow:{OMBRE}">'
              f'<div style="display:flex;justify-content:space-between;align-items:center"><span class="D" style="font-weight:780;font-size:34px;letter-spacing:-.03em;color:{T if on else "rgba(26,26,26,.35)"}">{i + 1}</span>{sw}</div>'
              f'<div style="margin-top:22px;font-weight:650;font-size:22px;letter-spacing:-.01em;white-space:nowrap">{t}</div></div>')
    b += f'<div style="position:absolute;left:{M}px;top:600px;width:904px;height:{3 * th + 2 * g}px">{v}</div>'
    b += rond_fleche(1080 - M - 104, 1350 - M - 104, C['encre'], C['sable'])
    return b


# ---------- 2 · contexte : un réglage oublié ----------
def p2():
    b = fond('lavc') + hd(N, 1, 'lavc')
    cas = [('Le mot de passe du compte', 'est parti avec un ancien collègue.', -1.5),
           ('Les horaires du site', 'ne sont pas ceux affichés sur la porte.', 1.2),
           ('La photo de l’événement', 'est restée sur un téléphone personnel.', -.8)]
    v = ''
    for i, (t, s, r) in enumerate(cas):
        inner = (f'<div style="display:flex;gap:20px;align-items:center">{croix(52, 14)}'
                 f'<div><b style="font-size:28px">{t}</b><div style="margin-top:4px;font-weight:550;font-size:23px;color:{GRIS}">{s}</div></div></div>')
        v += carte(i * 36, i * 150, 832, inner, pad='28px 32px', rad=30, rot=r)
    b += mise2(tete('Un réglage oublié,', 'et l’année démarre de travers.',
                    'Ce ne sont jamais de grands chantiers : un accès perdu,<br>un horaire pas à jour, une photo introuvable.', 84, C['encre'], T),
               v, 2 * 150 + 120)
    return b


# ---------- 3 à 5 · les fiches à cocher ----------
def pfiche(k):
    l1, l2, desc, items = REG[k]
    nom = ['lav', 'lavc', 'lav'][k]
    b = fond(nom) + hd(N, 2 + k, nom)
    rows = ''.join(f'<div style="display:flex;align-items:center;gap:22px;padding:24px 0;border-top:2px solid rgba(26,26,26,.07)">'
                   f'<span class="D" style="flex:none;width:44px;font-weight:760;font-size:30px;color:{T}">{4 * k + i + 1}</span>'
                   f'<div style="flex:1"><b style="font-size:27px">{t}</b><div style="margin-top:4px;font-weight:550;font-size:21px;color:{GRIS}">{s}</div></div>'
                   f'{case_vide()}</div>' for i, (t, s) in enumerate(items))
    titres = ['Les accès', 'Les infos pratiques', 'L’organisation']
    inner = (f'<div style="display:flex;justify-content:space-between;align-items:center">{ent("Liste à cocher · janvier 2027")}'
             f'{pill(f"{4 * k + 1} à {4 * k + 4} sur 12", C["lavc"], T, 42, 18)}</div>'
             f'<div class="D" style="margin:10px 0 12px;font-weight:720;font-size:38px;letter-spacing:-.02em">{titres[k]}</div>{rows}')
    v = carte(0, 0, 904, inner, pad='32px 40px 18px', rad=40)
    b += mise2(tete(l1, l2, desc, 88, C['encre'], T if nom == 'lavc' else C['encre'], 'rgba(26,26,26,.78)'), v, 640)
    return b


# ---------- 6 · ce que l'abonnement règle déjà ----------
def p6():
    b = fond('lavf') + hd(N, 5, 'lavf')
    cw, ch, g = 214, 132, 16
    v = ''
    for i in range(12):
        x, y = (i % 4) * (cw + g), (i // 4) * (ch + g)
        f = (i + 1) in FILL
        bg = C['lavc'] if f else 'rgba(248,245,242,.1)'
        fg = C['encre'] if f else C['sable']
        coin = coche(34, 10) if f else ''
        brd = '' if f else 'box-shadow:inset 0 0 0 2px rgba(248,245,242,.35);'
        v += (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{cw}px;height:{ch}px;box-sizing:border-box;padding:18px 20px;border-radius:24px;background:{bg};{brd}'
              f'display:flex;flex-direction:column;justify-content:space-between;color:{fg}">'
              f'<div style="display:flex;justify-content:space-between;align-items:center"><span class="D" style="font-weight:760;font-size:30px">{i + 1}</span>{coin}</div>'
              f'<b style="font-size:21px;line-height:1.15">{COURT[i]}</b></div>')
    y = 3 * (ch + g) + 14
    v += (f'<div style="position:absolute;left:0;top:{y}px;width:904px;display:flex;gap:28px;align-items:center;font-weight:600;font-size:22px;color:rgba(248,245,242,.88)">'
          f'<span style="display:flex;gap:10px;align-items:center">{coche(30, 9)}Pris en charge avec l’abonnement</span>'
          f'<span style="display:flex;gap:10px;align-items:center"><span style="width:30px;height:30px;border-radius:9px;box-shadow:inset 0 0 0 2px rgba(248,245,242,.5)"></span>À garder chez vous</span></div>')
    b += mise2(tete('Avec Fill,', 'cinq cases déjà cochées.',
                    'Une adresse pour vos demandes, un calendrier tenu, vos fichiers<br>rangés et un point chaque mois. Il vous reste les vôtres.',
                    84, C['sable'], C['lavc'], 'rgba(248,245,242,.88)'), v, y + 40)
    return b


def p7():
    return fin(N, 6, MOTIF['lavf'], 'Une année<br>qui démarre bien.', 'Parlons de votre communication.', C['lavc'])


PAGES = [(p1, C['sable']), (p2, C['lavc']), (lambda: pfiche(0), C['lav']), (lambda: pfiche(1), C['lavc']),
         (lambda: pfiche(2), C['lav']), (p6, C['lavf']), (p7, C['lavf'])]

TEXTE = """Un accès perdu, un horaire pas à jour, une photo introuvable : l'année commence souvent de travers à cause d'un petit réglage oublié.

Voici douze réglages à cocher en janvier, en trois fiches : les accès, les infos pratiques, l'organisation.

Une adresse unique pour les demandes, deux personnes par compte, les mêmes horaires partout, une photothèque rangée, un point chaque mois.

Avec un abonnement Fill, cinq cases sont déjà cochées. Il vous reste les vôtres, et on peut les regarder avec vous.

Enregistrez ce post pour le ressortir à la reprise.

Parlons de votre communication."""
TAGS = "\n\n#communication #collectivites #entreprises #organisation #reseauxsociaux"

if __name__ == '__main__':
    for i, (f, bg) in enumerate(PAGES):
        page(f'dr-{i + 1:02d}', bg, f(), end=1)
    print('ok')
