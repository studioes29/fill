"""Réels Fill (1080 × 1920) : une question, l'outil en usage sur un exemple fictif, ce qu'on obtient, une action.
Sous-titres en tête (lisibles sans le son), captures réelles de l'outil dans un téléphone, aucun dégradé, texte sur aplat."""
import sys, os, json, base64, re
sys.path.insert(0, '/home/claude/fillp/reseaux/moteur'); sys.path.insert(0, '/home/claude/canvas')
from lgen import FONTS, logo, C
W, H, FPS = 1080, 1920, 30
ECH = 1.55; EW, EH = round(390 * ECH), round(844 * ECH); BZ = 16; PX = (W - EW - 2 * BZ) // 2; PY = 452
TH = {  # fond, texte, relance, accent, sous-titre
    'lavc': dict(bg=C['lavc'], tx=C['encre'], it=C['lavt'], ac=C['lavf'], l1=C['lav'], l2=C['cor']),
    'corc': dict(bg=C['corc'], tx=C['encre'], it=C['cort'], ac=C['corf'], l1=C['lav'], l2=C['cor']),
    'sable': dict(bg=C['sable'], tx=C['encre'], it=C['lavt'], ac=C['lavf'], l1=C['lav'], l2=C['cor']),
    'lav': dict(bg=C['lav'], tx=C['encre'], it='#3B2478', ac=C['encre'], l1=C['sable'], l2=C['cor']),
    'lavf': dict(bg=C['lavf'], tx=C['sable'], it=C['lavc'], ac=C['sable'], l1=C['lav'], l2=C['cor']),
    'papier': dict(bg='#F4F1EA', tx='#1E1E1E', it='#1E1E1E', ac='#1E1E1E', l1='#1E1E1E', l2='#1E1E1E'),
}
JS = """
const ez=p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2;
const EL=[...document.querySelectorAll('[data-k]')].map(e=>({e,k:JSON.parse(e.dataset.k)}));
window.END=parseFloat(document.body.dataset.end);
window.seek=function(t){EL.forEach(({e,k})=>{let a=k[0],b=k[k.length-1];if(t<=a[0])b=a;else if(t>=b[0])a=b;else for(let i=0;i<k.length-1;i++)if(t>=k[i][0]&&t<=k[i+1][0]){a=k[i];b=k[i+1];break}
 const p=b[0]>a[0]?ez((t-a[0])/(b[0]-a[0])):1,v=n=>{const x=a[1][n]===undefined?(n==='o'||n==='s'?1:0):a[1][n],y=b[1][n]===undefined?(n==='o'||n==='s'?1:0):b[1][n];return x+(y-x)*p};
 const o=v('o');e.style.opacity=o;e.style.visibility=o<.004?'hidden':'visible';e.style.transform=`translate(${v('x')}px,${v('y')}px) scale(${v('s')})`})};
window.seek(0);
"""
def K(*pts): return "data-k='%s'" % json.dumps([[round(t, 3), d] for t, d in pts])
def img64(f, larg=None):
    from PIL import Image; import io
    im = Image.open(f).convert('RGB')
    if larg: im = im.resize((larg, round(im.height * larg / im.width)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, 'JPEG', quality=90); return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
def durees(phrases, car=15.0, pause=.38): return [max(1.5, len(re.sub(r'<[^>]+>', '', p)) / car + pause) for p in phrases]

def reel(nom, theme, accroche, scenes, fin, temps=None, marque='fill', url='fill.studioes.fr'):
    """accroche : (ligne 1, relance, phrase dite). scenes : [(phrase, [(capture, tap ou None), ...])]. fin : (phrase, ligne 1, relance)."""
    t = TH[theme]; ph = [accroche[2]] + [s[0] for s in scenes] + [fin[0]]
    d = temps or durees(ph); T = [0]
    for x in d: T.append(T[-1] + x)
    end = T[-1] + .9; b = ''
    lg = logo(70, t['tx'], t['l1'], t['l2']) if marque == 'fill' else f'<span class="D" style="font-weight:700;font-size:44px;letter-spacing:-.03em;color:{t["tx"]}">Studio ES</span>'
    b += f'<div style="position:absolute;left:88px;top:120px">{lg}</div>'
    # accroche : la question, en très grand
    t1 = T[1]
    b += (f'<div {K((0, {"o": 0, "y": 40}), (.35, {"o": 1}), (t1 - .35, {"o": 1}), (t1, {"o": 0, "y": -60}))} style="position:absolute;left:88px;right:88px;top:520px">'
          f'<div class="D" style="font-weight:680;font-size:128px;line-height:.95;letter-spacing:-.045em;color:{t["tx"]}">{accroche[0]}</div>'
          f'<div class="I" style="font-size:104px;line-height:1.04;letter-spacing:-.02em;color:{t["it"]};margin-top:14px">{accroche[1]}</div></div>')
    # téléphone
    tf = T[-2]
    ecr = ''
    for i, (phrase, caps) in enumerate(scenes):
        a, z = T[i + 1], T[i + 2]; n = len(caps); pas = (z - a) / n
        for j, (cap, tap) in enumerate(caps):
            s0 = a + j * pas; s1 = s0 + pas; der = (i == len(scenes) - 1 and j == n - 1)
            pts = [(s0 - .22, {"o": 0, "y": 26}), (s0 + .12, {"o": 1})] + ([] if der else [(s1 - .1, {"o": 1}), (s1 + .25, {"o": 0})])
            if i == 0 and j == 0: pts = [(0, {"o": 1}), (s1 - .1, {"o": 1}), (s1 + .25, {"o": 0})]
            ecr += f'<img {K(*pts)} src="{img64(cap, EW * 2)}" style="position:absolute;left:0;top:0;width:{EW}px;height:{EH}px">'
            if tap:
                tx, ty = tap[0] * ECH, tap[1] * ECH; tt = s0 + pas * .52
                ecr += (f'<span {K((tt, {"o": 0, "s": .3}), (tt + .14, {"o": .95, "s": 1}), (tt + .5, {"o": 0, "s": 1.7}))} style="position:absolute;left:{tx - 46}px;top:{ty - 46}px;width:92px;height:92px;border-radius:50%;'
                        f'background:rgba(26,26,26,.16);box-shadow:inset 0 0 0 5px {C["encre"]}"></span>')
    b += (f'<div {K((0, {"y": 1150}), (t1 - .5, {"y": 1150}), (t1 + .25, {"y": 0}), (tf - .15, {"y": 0}), (tf + .55, {"y": 1700}))} style="position:absolute;left:{PX}px;top:{PY}px;width:{EW + 2 * BZ}px;height:{EH + 2 * BZ}px;'
          f'border-radius:74px;background:{C["encre"]};box-shadow:0 40px 70px -40px rgba(26,26,26,.55)">'
          f'<div style="position:absolute;left:{BZ}px;top:{BZ}px;width:{EW}px;height:{EH}px;border-radius:58px;overflow:hidden;background:#fff">{ecr}</div></div>')
    # sous-titres : la phrase dite, en tête
    for i, (phrase, caps) in enumerate(scenes):
        a, z = T[i + 1], T[i + 2]
        b += (f'<div {K((a - .05, {"o": 0, "y": 24}), (a + .25, {"o": 1}), (z - .22, {"o": 1}), (z, {"o": 0}))} class="D" style="position:absolute;left:88px;right:88px;top:232px;height:190px;display:flex;align-items:center;'
              f'font-weight:640;font-size:55px;line-height:1.08;letter-spacing:-.03em;color:{t["tx"]};text-wrap:balance">{phrase}</div>')
    # fin : ce qu'on obtient, l'adresse
    a = tf
    lgf = logo(150, t['tx'], t['l1'], t['l2']) if marque == 'fill' else f'<span class="D" style="font-weight:700;font-size:96px;letter-spacing:-.04em;color:{t["tx"]}">Studio ES</span>'
    b += (f'<div {K((a + .2, {"o": 0, "y": 50}), (a + .65, {"o": 1}))} style="position:absolute;left:88px;right:88px;top:470px">'
          f'<div class="D" style="font-weight:680;font-size:120px;line-height:.95;letter-spacing:-.045em;color:{t["tx"]}">{fin[1]}</div>'
          f'<div class="I" style="font-size:96px;line-height:1.04;letter-spacing:-.02em;color:{t["it"]};margin-top:14px">{fin[2]}</div></div>')
    b += (f'<div {K((a + .55, {"o": 0, "s": .8}), (a + .95, {"o": 1, "s": 1}))} style="position:absolute;left:88px;top:1060px;transform-origin:0 50%">'
          f'<span style="display:inline-flex;align-items:center;height:124px;padding:0 52px;border-radius:999px;background:#fff;box-shadow:0 0 0 10px {t["ac"]};font-weight:650;font-size:50px;color:{C["encre"]}">{url}</span></div>')
    b += f'<div {K((a + .8, {"o": 0}), (a + 1.2, {"o": 1}))} style="position:absolute;left:88px;top:1290px">{lgf}</div>'
    css = FONTS + f"""*{{box-sizing:border-box}}body{{margin:0;background:#000}}.pg{{position:relative;width:{W}px;height:{H}px;overflow:hidden;font-family:'Inter Tight','Inter Tight X',sans-serif;color:#1A1A1A}}
.D{{font-family:'Bricolage Grotesque','Bricolage Grotesque X',sans-serif}}.I{{font-family:'Urbanist','Urbanist X',sans-serif;font-style:italic;font-weight:300}}[data-k]{{will-change:transform,opacity}}"""
    html = f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><style>{css}</style></head><body data-end="{round(end, 2)}"><div class="pg" id="pg" style="background:{t["bg"]}">{b}</div><script>{JS}</script></body></html>'
    open(f'/home/claude/reels/html/{nom}.html', 'w').write(html)
    json.dump({'T': T, 'fin': end, 'phrases': ph}, open(f'/home/claude/reels/html/{nom}.json', 'w'), ensure_ascii=False)
    return T, end
