"""Temps fort · « Bonnes fêtes » (jeudi 24 décembre 2026, 11 h).
Post court : couverture encre (photo d'hiver sobre, bouleau sous la neige) → ce qui continue pendant les congés
(deux semaines en calendrier : jours ouvrés où les demandes sont traitées, publications programmées qui partent,
25 déc. et 1er janv. fériés, tous deux un vendredi) → fin. Famille lavande, 3 pages fixes.
« Confirmation sous 24 h ouvrées » : formulation publique de la page Fonctionnement. Rendu : python3 bonnes_fetes.py ; render.py bf-01..03."""
from kit_dec import *

N = 3


# ---------- 1 · couverture (fixe, encre) ----------
def p1():
    b = f'<div style="position:absolute;left:{M}px;top:{M}px">{logo(56, C["sable"], C["lav"], C["cor"])}</div>'
    b += (f'<div style="position:absolute;left:{M}px;right:{M}px;top:196px">'
          f'<div class="D" style="font-weight:700;font-size:112px;line-height:.92;letter-spacing:-.05em;color:{C["sable"]}">Bonnes fêtes.</div>'
          f'<div class="I" style="font-size:80px;line-height:1.04;letter-spacing:-.02em;color:{C["lav"]};margin-top:8px">Votre com, elle, continue.</div>'
          f'<div style="margin-top:28px;font-weight:550;font-size:32px;line-height:1.3;color:rgba(248,245,242,.8)">Ce qui se passe chez nous entre Noël<br>et le jour de l’an.</div></div>')
    b += cadre('bf-bouleau', M, 570, 904, 540, 'center 40%', 40)
    b += rond_fleche(1080 - M - 104, 1350 - M - 104, C['lav'], C['encre'])
    return b


# ---------- 2 · ce qui continue : deux semaines en calendrier ----------
PUB = {22, 24, 29, 31}
FER = {25, 1}


def p2():
    b = fond('lavc') + hd(N, 1, 'lavc')
    jours = [21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 1, 2, 3]
    cw, gap = 116, 15
    v = ''.join(f'<span style="position:absolute;left:{i * (cw + gap)}px;top:0;width:{cw}px;text-align:center;font-weight:700;font-size:19px;letter-spacing:.06em;color:{C["lavt"]}">{d}</span>'
                for i, d in enumerate(['LUN', 'MAR', 'MER', 'JEU', 'VEN', 'SAM', 'DIM']))
    for k, d in enumerate(jours):
        col, row = k % 7, k // 7
        x, y = col * (cw + gap), 40 + row * (cw + 22 + gap)
        we = col >= 5
        fer = d in FER
        bg = 'rgba(26,26,26,.06)' if (we or fer) else '#fff'
        sh = '' if (we or fer) else f'box-shadow:{OMBRE};'
        mois = 'janv.' if k >= 11 else 'déc.'
        bas = ''
        if fer:
            bas = f'<div style="margin-top:6px;font-weight:650;font-size:16px;color:{GRIS}">Férié</div>'
        elif d in PUB:
            bas = f'<div style="margin-top:8px;display:flex;justify-content:center">{pill("11 h", C["lavf"], C["sable"], 30, 15)}</div>'
        elif not we:
            bas = f'<div style="margin-top:10px;display:flex;justify-content:center">{coche(28, 8, C["lavc"], C["lavt"])}</div>'
        v += (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{cw}px;height:{cw + 22}px;box-sizing:border-box;padding-top:16px;border-radius:24px;background:{bg};{sh}text-align:center">'
              f'<div class="D" style="font-weight:740;font-size:38px;letter-spacing:-.03em;color:{GRIS if (we or fer) else C["encre"]}">{d}</div>'
              f'<div style="font-weight:600;font-size:15px;color:{GRIS}">{mois}</div>{bas}</div>')
    yl = 40 + 2 * (cw + 22 + gap) + 10
    leg = [(coche(36, 10, C['lavc'], C['lavt']), 'Jour ouvré', 'Vos demandes sont traitées, avec une confirmation sous 24 h ouvrées.'),
           (pill('11 h', C['lavf'], C['sable'], 36, 17), 'Publication programmée', 'Validée avant votre départ, elle part le jour prévu, à l’heure prévue.')]
    rows = ''.join(f'<div style="flex:1;display:flex;gap:16px;align-items:flex-start;padding:24px 26px;border-radius:28px;background:#fff;box-shadow:{OMBRE}">'
                   f'<span style="flex:none;margin-top:2px">{ic}</span><div><b style="font-size:24px">{t}</b>'
                   f'<div style="margin-top:6px;font-weight:550;font-size:20px;line-height:1.35;color:{GRIS}">{s}</div></div></div>' for ic, t, s in leg)
    v += f'<div style="position:absolute;left:0;top:{yl}px;width:904px;display:flex;gap:16px">{rows}</div>'
    b += mise2(tete('Pendant les congés,', 'rien ne s’arrête.',
                    'Du 21 décembre au 3 janvier, vos demandes sont traitées<br>et vos publications partent à la date prévue.', 84, C['encre'], C['lavt']),
               v, yl + 190)
    return b


def p3():
    return fin(N, 2, MOTIF['lavf'], 'Belles fêtes<br>de fin d’année.', 'Écrivez-nous, on regarde ça ensemble.', C['lavc'])


PAGES = [(p1, C['encre']), (p2, C['lavc']), (p3, C['lavf'])]

TEXTE = """Toute l'équipe de Fill vous souhaite de belles fêtes de fin d'année.

Pendant les congés, votre com ne s'arrête pas.

Les jours ouvrés, vos demandes sont traitées, avec une confirmation sous 24 h ouvrées, comme le reste de l'année.

Les publications validées avant votre départ partent le jour prévu, à l'heure prévue.

Seuls le 25 décembre et le 1er janvier sont fériés.

Écrivez-nous, on regarde ça ensemble."""
TAGS = "\n\n#communication #collectivites #entreprises #fetesdefindannee #reseauxsociaux"

if __name__ == '__main__':
    for i, (f, bg) in enumerate(PAGES):
        page(f'bf-{i + 1:02d}', bg, f(), end=1)
    print('ok')
