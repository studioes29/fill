# lettre au repreneur à la charte, imprimée et postée par La Poste. python3 lettre4.py tengoku.json
# Tout est dessiné en un seul tracé par feuille. Le cadre noir s'arrête à 5 mm du bord : si l'imprimante laisse une marge blanche, rien n'est coupé.
import json,sys
from playwright.sync_api import sync_playwright
from lettre2_c import MG,F
from lettre3 import qr
FL='<svg class="fl" viewBox="0 0 16 16"><path d="M1.5 8h12M9 3l5 5-5 5"/></svg>'
def rr(x,y,w,h,r):return f'M{x+r} {y}h{w-2*r}a{r} {r} 0 0 1 {r} {r}v{h-2*r}a{r} {r} 0 0 1 {-r} {r}h{-(w-2*r)}a{r} {r} 0 0 1 {-r} {-r}v{-(h-2*r)}a{r} {r} 0 0 1 {r} {-r}z'
def feuille(fond,cadre,w,h,m=9,r=6):
    X,Y=210-m,297-m;a=f'a{r} {r} 0 0 1';c=f'a{r} {r} 0 0 0'
    d=f'M{m+r} {m}H{X-r}{a} {r} {r}V{Y-h-r}{a} {-r} {r}H{X-w+r}{c} {-r} {r}V{Y-r}{a} {-r} {r}H{m+r}{a} {-r} {-r}V{m+r}{a} {r} {-r}z'
    return f'<svg class=cd viewBox="0 0 210 297"><path d="{rr(5,5,200,287,8)}" fill="{cadre}"/><path d="{d}" fill="{fond}"/></svg>'
def lettre(d):
    u=d['lien'];nb=lambda s:s.replace(' €','&nbsp;€').replace(' ?','&nbsp;?').replace(' :','&nbsp;:')
    corps=''.join(f'<p>{nb(x)}</p>' for x in d['corps'])
    et=''.join(f'<li><i class=d>{i+1}</i><b>{nb(a)}</b><p>{nb(b)}</p></li>' for i,(a,b) in enumerate(d['etapes']))
    N,C,S='#141414','#F1EBDF','#2A2823'
    return f'''<!doctype html><html lang="fr"><meta charset=utf-8><style>
@font-face{{font-family:B;font-weight:200 800;src:url({F}br.woff2)}}@font-face{{font-family:I;font-weight:100 900;src:url({F}it.woff2)}}@font-face{{font-family:U;font-style:italic;font-weight:100 900;src:url({F}ur-i.woff2)}}
@page{{size:210mm 297mm;margin:0}}*{{box-sizing:border-box;margin:0}}html{{-webkit-print-color-adjust:exact}}body{{font:440 11.4pt/1.47 I;color:{N}}}
.p{{width:210mm;height:297mm;position:relative;overflow:hidden;page-break-after:always;background:#fff}}.p:last-child{{page-break-after:auto}}.cd{{position:absolute;inset:0;width:100%;height:100%}}
.d{{font-family:B;font-weight:800;letter-spacing:-.05em;line-height:.92}}.d em{{display:block;font:italic 300 .5em/1.1 U;letter-spacing:-.025em;margin-top:.2em}}
.mg{{position:absolute;left:21mm;top:20mm;width:8mm}}.mg svg{{display:block;width:100%}}
.ad{{position:absolute;left:112mm;top:36mm;font-size:11pt;line-height:1.45}}
.t{{position:absolute;left:21mm;right:21mm;top:65mm}}.t h1{{font-size:45pt;margin-bottom:8mm}}.t>p{{max-width:162mm;margin-bottom:3.2mm;text-wrap:pretty}}
ol{{list-style:none;padding:0;margin:6mm 0;display:grid;grid-template-columns:repeat(3,1fr);gap:2.6mm}}li{{background:{N};color:{C};border-radius:5mm;padding:4.4mm 4.4mm 4.8mm}}li i{{display:block;font-size:25pt;font-style:normal;margin-bottom:5mm}}li b{{display:block;font:800 13.4pt/1.06 B;letter-spacing:-.04em;margin-bottom:2mm;min-height:2.12em}}li p{{font-size:9.4pt;line-height:1.42;text-wrap:pretty}}
.co{{position:absolute;display:flex;align-items:center;gap:5mm;color:{C}}}.co small{{display:block;font:440 9pt/1.35 I;opacity:.8;margin-bottom:1mm}}.co b{{font:800 14.5pt/1.08 B;letter-spacing:-.035em;display:block}}.qr{{width:29mm;height:29mm;flex:none;background:{C};border-radius:3mm;padding:2.4mm}}.qr svg{{display:block;width:100%;height:100%}}
.fl{{width:4.6mm;height:4.6mm;stroke:currentColor;stroke-width:2.1;fill:none}}
.lg{{position:absolute;left:21mm;bottom:16mm;width:72mm;font-size:6.9pt;line-height:1.45;color:#4a463e}}
.v{{color:{C}}}.v h2{{position:absolute;left:21mm;top:42mm;font-size:48pt}}
.ti{{position:absolute;left:21mm;top:88mm;width:148mm;border-radius:3.4mm;overflow:hidden}}.ti img{{display:block;width:100%}}
.ph{{position:absolute;right:19mm;top:132mm;width:47mm;border-radius:6.8mm;padding:1.8mm;background:{N}}}.ph img{{display:block;width:100%;border-radius:5mm}}
.dr{{position:absolute;left:21mm;top:203mm;width:106mm}}.dr p{{font-size:12pt;line-height:1.48;text-wrap:pretty}}
</style><body>
<section class=p>{feuille(C,N,101,41)}<div class=mg>{MG}</div><div class=ad>{'<br>'.join(d['adresse'])}</div>
<div class=t><h1 class=d>{d['titre'][0]}<em>{d['titre'][1]}</em></h1>{corps}<ol>{et}</ol><p>{nb(d['prix'])}</p><p>Bien cordialement,<br><b>Studio ES</b></p></div>
<div class=lg>{d.get('source','Votre adresse vient de l’annonce légale de la reprise, publiée au Bodacc.')} Pour la faire effacer, écrivez à contact@studioes.fr. Studio&nbsp;ES, Soupault&nbsp;EI.</div>
<div class=co style="right:12mm;bottom:12.5mm;width:90mm"><div class=qr>{qr(u)}</div><div><small>Votre site internet</small><b>{u.replace('?','<br>?')}</b></div></div></section>
<section class="p v">{feuille(S,N,101,22)}<div class=mg>{MG}</div><h2 class=d>{d['nom']}<em>{d['sous']}</em></h2>
<div class=ti><img src="{d['bureau']}"></div><div class=ph><img src="{d['tel']}"></div><div class=dr><p>{nb(d['dos'])}</p></div>
<div class=co style="right:15mm;bottom:12mm;width:83mm;justify-content:space-between"><b style="font-size:13pt">{u}</b>{FL}</div></section>'''
if __name__=='__main__':
    D=json.load(open(sys.argv[1]));open('l4.html','w').write(lettre(D))
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page();g.goto('file:///home/claude/lettre/l4.html');g.wait_for_timeout(900);g.pdf(path=D['fichier'],prefer_css_page_size=True,print_background=True);b.close()
