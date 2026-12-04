"""Temps fort · « Belles fêtes » (jeudi 24 décembre 2026, 11 h) : carte de vœux de Fill.
Version 2 (retour d'Ewen du 4 déc.) : un post chaleureux, hors charte, sans rien à vendre.
Idée graphique : dans « Belles », les deux « l » sont ceux du logo Fill (lavande et corail) : c'est Fill qui signe le vœu.
Couverture = carte de vœux qui se suffit à elle-même (nuit violette, neige, village aux fenêtres allumées, grain d'impression).
Page 2 : rassurer (nous restons là pendant les fêtes), sans détail de jours ouvrés ni de fériés. Page 3 : signature, aucun appel à l'action.
Aucun dégradé : aplats et grain. Rendu : python3 bonnes_fetes.py ; render.py bf-01..03."""
import random
import sys
sys.path.insert(0, '/home/claude/canvas')
from gen import L1, L2m
from kit_dec import *

N = 3
NUIT = '#1D1638'
V1, V2, V3, V4 = '#2B2152', '#3B2D6E', '#4F3C8F', '#6A51B0'   # collines, du fond vers l'avant
NEIGE = C['lavc']
FB = "font-family:'Bricolage Grotesque','Bricolage Grotesque X',sans-serif"

GRAIN = ("<div style=\"position:absolute;inset:0;pointer-events:none;mix-blend-mode:soft-light;opacity:.55;"
         "background-image:url(&quot;data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='400' height='400'>"
         "<filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/>"
         "<feColorMatrix values='0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 1.1 -.35'/></filter>"
         "<rect width='400' height='400' filter='url(%23n)'/></svg>&quot;)\"></div>")


def belles(h, c=C['sable']):
    """« Belles » : les deux l sont ceux du logo (h = hauteur du tracé, en px)."""
    s = h / 700
    fs = round(742 * s)
    ll = (f'<svg viewBox="512 0 588 700" width="{round(588 * s)}" height="{h}" style="flex:none;overflow:visible;margin:0 {round(-26 * s)}px 0 {round(-8 * s)}px">'
          f'<g fill="none" stroke-width="100" stroke-linecap="round" stroke-linejoin="round">'
          f'<path stroke="{C["lav"]}" d="{L1}"/><path stroke="{C["cor"]}" d="{L2m}"/></g></svg>')
    return (f'<div style="display:flex;align-items:baseline;justify-content:center;{FB};font-weight:800;font-size:{fs}px;line-height:1;'
            f'letter-spacing:-.045em;color:{c};white-space:nowrap"><span>Be</span>{ll}<span>es</span></div>')


def neige(seed, n=90, y0=0, y1=1350, evite=None):
    """Flocons : points de tailles variées (aplats), quelques étoiles à quatre branches."""
    r = random.Random(seed)
    out = ''
    for i in range(n):
        x, y = r.uniform(20, 1060), r.uniform(y0, y1)
        if evite and evite(x, y):
            continue
        d = r.choice([5, 6, 7, 8, 10, 12, 16, 22])
        col = r.choice([C['sable']] * 5 + [C['lav']] * 3)
        op = {5: .9, 6: .85, 7: .8, 8: .75, 10: .6, 12: .5, 16: .32, 22: .2}[d]
        out += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{d / 2}" fill="{col}" opacity="{op}"/>'
    for i in range(7):
        x, y = r.uniform(60, 1020), r.uniform(y0, min(y1, 560))
        if evite and evite(x, y):
            continue
        s = r.choice([14, 18, 24])
        col = r.choice([C['sable'], C['cor'], C['lav']])
        out += (f'<path transform="translate({x:.0f} {y:.0f})" fill="{col}" d="M0 {-s}C{s*.12} {-s*.3} {s*.3} {-s*.12} {s} 0C{s*.3} {s*.12} {s*.12} {s*.3} 0 {s}'
                f'C{-s*.12} {s*.3} {-s*.3} {s*.12} {-s} 0C{-s*.3} {-s*.12} {-s*.12} {-s*.3} 0 {-s}Z"/>')
    return f'<svg viewBox="0 0 1080 1350" width="1080" height="1350" style="position:absolute;left:0;top:0">{out}</svg>'


def sapin(x, y, h, col, neige_=True):
    w = h * .5
    out = f'<rect x="{x - h*.035:.1f}" y="{y - h*.12:.1f}" width="{h*.07:.1f}" height="{h*.14:.1f}" rx="3" fill="{NUIT}"/>'
    for k, (yy, ww) in enumerate([(.1, 1.0), (.36, .78), (.6, .54)]):
        top = y - h * (yy + .42)
        base = y - h * yy
        hw = w * ww / 2
        out += (f'<path d="M{x:.1f} {top:.1f}Q{x + hw*.5:.1f} {(top+base)/2:.1f} {x + hw:.1f} {base:.1f}Q{x:.1f} {base + h*.05:.1f} {x - hw:.1f} {base:.1f}'
                f'Q{x - hw*.5:.1f} {(top+base)/2:.1f} {x:.1f} {top:.1f}Z" fill="{col}"/>')
    if neige_:
        top = y - h * 1.02
        out += f'<path d="M{x:.1f} {top:.1f}Q{x + w*.09:.1f} {top + h*.1:.1f} {x + w*.13:.1f} {top + h*.17:.1f}Q{x:.1f} {top + h*.13:.1f} {x - w*.13:.1f} {top + h*.17:.1f}Q{x - w*.09:.1f} {top + h*.1:.1f} {x:.1f} {top:.1f}Z" fill="{NEIGE}"/>'
    return out


def maison(x, y, w, h, mur, toit, fen=(1, 1), porte=True, chem=False):
    """Maison à pignon : toit enneigé, fenêtres allumées en corail."""
    th = w * .46
    out = ''
    if chem:
        out += f'<rect x="{x + w*.66:.1f}" y="{y - h - th*.82:.1f}" width="{w*.13:.1f}" height="{th*.6:.1f}" rx="3" fill="{mur}"/>'
        out += f'<rect x="{x + w*.63:.1f}" y="{y - h - th*.9:.1f}" width="{w*.19:.1f}" height="{w*.06:.1f}" rx="{w*.03:.1f}" fill="{NEIGE}"/>'
    out += f'<rect x="{x:.1f}" y="{y - h:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{mur}"/>'
    out += f'<path d="M{x - w*.08:.1f} {y - h + 2:.1f}L{x + w/2:.1f} {y - h - th:.1f}L{x + w*1.08:.1f} {y - h + 2:.1f}Z" fill="{toit}"/>'
    # neige sur le toit : bande épaisse qui suit les deux pentes
    out += (f'<path d="M{x - w*.1:.1f} {y - h + 4:.1f}L{x + w/2:.1f} {y - h - th - 6:.1f}L{x + w*1.1:.1f} {y - h + 4:.1f}" fill="none" stroke="{NEIGE}" '
            f'stroke-width="{max(7, w*.075):.1f}" stroke-linecap="round" stroke-linejoin="round"/>')
    cols, rows = fen
    fw, fh = w * .2, h * .3
    for i in range(cols):
        for j in range(rows):
            fx = x + w * (i + 1) / (cols + 1) - fw / 2 + (w * .14 if porte and cols == 1 else 0)
            fy = y - h + h * .18 + j * (fh + h * .12)
            out += f'<rect x="{fx:.1f}" y="{fy:.1f}" width="{fw:.1f}" height="{fh:.1f}" rx="{fw*.18:.1f}" fill="{C["cor"]}"/>'
            out += f'<path d="M{fx + fw/2:.1f} {fy:.1f}v{fh:.1f}M{fx:.1f} {fy + fh/2:.1f}h{fw:.1f}" stroke="{mur}" stroke-width="{max(2, fw*.09):.1f}"/>'
    if porte:
        pw, ph = w * .2, h * .46
        px = x + w * .16
        out += f'<path d="M{px:.1f} {y:.1f}v{-ph + pw/2:.1f}a{pw/2:.1f} {pw/2:.1f} 0 0 1 {pw:.1f} 0v{ph - pw/2:.1f}Z" fill="{NUIT}"/>'
    return out


def guirlande(x0, y0, x1, y1, n=9, creux=26):
    """Guirlande lumineuse tendue entre deux points (fil fin, ampoules corail et sable)."""
    o = f'<path d="M{x0} {y0}Q{(x0+x1)/2} {(y0+y1)/2 + creux*2} {x1} {y1}" fill="none" stroke="{V4}" stroke-width="2.5"/>'
    for i in range(1, n):
        t = i / n
        x = (1-t)**2*x0 + 2*(1-t)*t*(x0+x1)/2 + t*t*x1
        y = (1-t)**2*y0 + 2*(1-t)*t*((y0+y1)/2 + creux*2) + t*t*y1
        o += f'<circle cx="{x:.1f}" cy="{y + 7:.1f}" r="6.5" fill="{C["cor"] if i % 2 else C["sable"]}"/>'
    return o


def village(y, sol=230):
    """Paysage du bas de carte : collines ton sur ton, sapins, trois maisons aux fenêtres allumées, sol de neige."""
    o = ''
    o += f'<path d="M0 {y}C180 {y-110} 330 {y-140} 520 {y-70}C700 {y-10} 860 {y-140} 1080 {y-100}V1350H0Z" fill="{V1}"/>'
    for sx, sy, sh in [(96, -52, 92), (150, -70, 68), (888, -46, 80), (944, -84, 112), (1004, -66, 74)]:
        o += sapin(sx, y + sy, sh, '#241B47', False)
    o += f'<path d="M0 {y+62}C200 {y-14} 420 {y+82} 620 {y+34}C800 {y-8} 940 {y+56} 1080 {y+8}V1350H0Z" fill="{V2}"/>'
    o += sapin(236, y + 96, 128, V1) + sapin(742, y + 70, 150, V1) + sapin(820, y + 78, 96, '#241B47')
    o += maison(318, y + 104, 112, 86, '#241B47', V1, (1, 1))
    o += maison(452, y + 116, 156, 118, '#2B2152', V1, (2, 1), porte=False)
    o += maison(630, y + 100, 100, 78, '#241B47', V1, (1, 1))
    # lumières le long du toit de la maison du milieu
    px, py, bw = 530, y + 116 - 118 - 156 * .46, 156
    for k in range(1, 6):
        t = k / 6
        for sgn in (-1, 1):
            o += f'<circle cx="{px + sgn * t * bw * .58:.1f}" cy="{py + t * (156 * .46 + 2) + 20:.1f}" r="6.5" fill="{C["cor"] if (k + (sgn > 0)) % 2 else C["sable"]}"/>'
    o += f'<path d="M0 {y+178}C160 {y+104} 380 {y+142} 560 {y+160}C760 {y+182} 900 {y+104} 1080 {y+140}V1350H0Z" fill="{V3}"/>'
    o += sapin(84, y + 196, 184, V2) + sapin(186, y + 178, 122, '#33265F') + sapin(1002, y + 172, 168, V2) + sapin(908, y + 160, 108, '#33265F')
    o += f'<path d="M0 {y+sol+34}C220 {y+sol-30} 420 {y+sol+22} 620 {y+sol+4}C800 {y+sol-14} 940 {y+sol+22} 1080 {y+sol-10}V1350H0Z" fill="{NEIGE}"/>'
    return f'<svg viewBox="0 0 1080 1350" width="1080" height="1350" style="position:absolute;left:0;top:0">{o}</svg>'


# ---------- 1 · couverture : la carte de vœux ----------
def signature(h=64):
    return f'<div style="position:absolute;left:0;right:0;bottom:{M}px;display:flex;justify-content:center">{logo(h, C["encre"], C["lavf"], C["cor"])}</div>'


def p1():
    b = neige(7, 120, 30, 900, evite=lambda x, y: 96 < x < 984 and 150 < y < 770)
    b += village(920)
    b += f'<div style="position:absolute;left:0;right:0;top:176px">{belles(300)}</div>'
    b += (f'<div class="I" style="position:absolute;left:0;right:0;top:462px;text-align:center;font-size:232px;line-height:1;letter-spacing:-.03em;color:{C["lavc"]}">fêtes</div>'
          f'<div style="position:absolute;left:0;right:0;top:716px;text-align:center;font-weight:600;font-size:32px;letter-spacing:.22em;text-transform:uppercase;color:{C["sable"]}">de fin d’année</div>')
    b += signature() + GRAIN
    return b


# ---------- 2 · rassurer : nous restons là ----------
def p2():
    b = neige(21, 80, 30, 880, evite=lambda x, y: 60 < x < 1020 and 130 < y < 770)
    b += village(920)
    b += (f'<div style="position:absolute;left:{M}px;right:{M}px;top:150px;text-align:center">'
          f'<div class="D" style="font-weight:700;font-size:104px;line-height:.94;letter-spacing:-.05em;color:{C["sable"]}">Pendant les fêtes,</div>'
          f'<div class="I" style="font-size:96px;line-height:1.06;letter-spacing:-.02em;color:{C["lav"]};margin-top:8px">nous restons là.</div></div>')
    lignes = ['Vos demandes sont traitées,<br>comme le reste de l’année.', 'Vos publications validées<br>partent à la date prévue.']
    rows = ''.join(f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:22px;text-align:center">'
                   f'<span style="width:68px;height:68px;border-radius:50%;background:{C["cor"]};display:grid;place-items:center">{check(NUIT, 36)}</span>'
                   f'<span style="font-weight:550;font-size:32px;line-height:1.32;color:{C["sable"]}">{t}</span></div>' for t in lignes)
    b += f'<div style="position:absolute;left:{M}px;right:{M}px;top:468px;display:flex;gap:40px">{rows}</div>'
    b += signature() + GRAIN
    return b


# ---------- 3 · signature, sans appel à l'action ----------
def p3():
    b = neige(33, 100, 30, 900, evite=lambda x, y: 200 < x < 880 and 150 < y < 770)
    b += village(920)
    b += f'<div style="position:absolute;left:0;right:0;top:176px;display:flex;justify-content:center">{logo(250, C["sable"], C["lav"], C["cor"])}</div>'
    b += (f'<div style="position:absolute;left:{M}px;right:{M}px;top:486px;text-align:center">'
          f'<div class="D" style="font-weight:700;font-size:92px;line-height:.98;letter-spacing:-.04em;color:{C["sable"]}">À très vite</div>'
          f'<div class="I" style="font-size:88px;line-height:1.08;color:{C["lav"]};margin-top:6px">en 2027.</div></div>')
    b += GRAIN
    return b


PAGES = [(p1, NUIT), (p2, NUIT), (p3, NUIT)]

TEXTE = """Fill vous souhaite de belles fêtes de fin d'année.

Pendant les congés, nous restons là : vos demandes sont traitées comme le reste de l'année, et les publications validées avant votre départ partent à la date prévue.

À très vite en 2027."""
TAGS = "\n\n#bellesfetes #communication #collectivites #entreprises #reseauxsociaux"

if __name__ == '__main__':
    for i, (f, bg) in enumerate(PAGES):
        page(f'bf-{i + 1:02d}', bg, f(), end=1)
    print('ok')
