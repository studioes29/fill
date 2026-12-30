# lettre au repreneur, version sur papier blanc : contour seul, presque pas d'encre. python3 lettre3.py tengoku.json
import segno,io,json,sys
from playwright.sync_api import sync_playwright
from lettre2_c import MG,F
FL='<svg class="fl" viewBox="0 0 16 16"><path d="M1.5 8h12M9 3l5 5-5 5"/></svg>'
def qr(u):
    b=io.BytesIO();segno.make('https://'+u,error='m').save(b,kind='svg',border=0,dark='#141414',xmldecl=False,svgns=True,omitsize=True);return b.getvalue().decode()
def cadre(w,h,m=8,r=6):
    """le contour de la feuille et son encoche, d'un seul trait"""
    X,Y=210-m,297-m;a=f'a{r} {r} 0 0 1';c=f'a{r} {r} 0 0 0'
    d=f'M{m+r} {m}H{X-r}{a} {r} {r}V{Y-h-r}{a} {-r} {r}H{X-w+r}{c} {-r} {r}V{Y-r}{a} {-r} {r}H{m+r}{a} {-r} {-r}V{m+r}{a} {r} {-r}z'
    return f'<svg class=cd viewBox="0 0 210 297"><path d="{d}" fill="none" stroke="#141414" stroke-width=".35"/></svg>'
def lettre(d):
    u=d['lien'];nb=lambda s:s.replace(' €','&nbsp;€').replace(' ?','&nbsp;?').replace(' :','&nbsp;:')
    corps=''.join(f'<p>{nb(x)}</p>' for x in d['corps'])
    et=''.join(f'<li><i class=d>{i+1}</i><div><b>{nb(a)}</b><p>{nb(b)}</p></div></li>' for i,(a,b) in enumerate(d['etapes']))
    return f'''<!doctype html><html lang="fr"><meta charset=utf-8><style>
@font-face{{font-family:B;font-weight:200 800;src:url({F}br.woff2)}}@font-face{{font-family:I;font-weight:100 900;src:url({F}it.woff2)}}@font-face{{font-family:U;font-style:italic;font-weight:100 900;src:url({F}ur-i.woff2)}}
@page{{size:210mm 297mm;margin:0}}*{{box-sizing:border-box;margin:0}}html{{-webkit-print-color-adjust:exact}}body{{font:440 11.6pt/1.48 I;color:#141414;background:#fff}}
.p{{width:210mm;height:297mm;position:relative;overflow:hidden;page-break-after:always}}.p:last-child{{page-break-after:auto}}.cd{{position:absolute;inset:0;width:100%;height:100%}}
.d{{font-family:B;font-weight:800;letter-spacing:-.05em;line-height:.92}}.d em{{display:block;font:italic 300 .5em/1.1 U;letter-spacing:-.025em;margin-top:.2em}}
.mg{{position:absolute;left:21mm;top:20mm;width:7.6mm}}.mg svg{{display:block;width:100%}}
.ad{{position:absolute;left:112mm;top:36mm;font-size:11pt;line-height:1.45}}
.t{{position:absolute;left:21mm;right:21mm;top:67mm}}.t h1{{font-size:43pt;margin-bottom:8.5mm}}.t>p{{max-width:160mm;margin-bottom:3.4mm;text-wrap:pretty}}
ol{{list-style:none;padding:0;margin:6.5mm 0 6mm}}li{{display:grid;grid-template-columns:13mm 1fr;border-top:.25mm solid #141414;padding:3.1mm 0 3.3mm}}li:last-child{{border-bottom:.25mm solid #141414}}li i{{font-size:21pt;font-style:normal;line-height:1}}li div{{display:grid;grid-template-columns:47mm 1fr;gap:4mm}}li b{{font:800 13pt/1.12 B;letter-spacing:-.035em;padding-top:.5mm}}li p{{font-size:10.7pt;line-height:1.42;text-wrap:pretty}}
.co{{position:absolute;display:flex;align-items:center;gap:5mm}}.co small{{display:block;font:440 9pt/1.35 I;margin-bottom:1mm}}.co b{{font:800 14.5pt/1.08 B;letter-spacing:-.035em;display:block}}.qr{{width:28mm;height:28mm;flex:none}}.qr svg{{display:block;width:100%;height:100%}}
.fl{{width:4.6mm;height:4.6mm;stroke:currentColor;stroke-width:2.1;fill:none}}
.lg{{position:absolute;left:21mm;bottom:15mm;width:74mm;font-size:6.9pt;line-height:1.45;color:#333}}
.v h2{{position:absolute;left:21mm;top:42mm;font-size:46pt}}
.ti{{position:absolute;left:21mm;top:86mm;width:146mm;border:.3mm solid #141414;border-radius:3mm;overflow:hidden}}.ti img{{display:block;width:100%}}
.ph{{position:absolute;right:21mm;top:128mm;width:47mm;border:.3mm solid #141414;border-radius:6.6mm;padding:1.7mm;background:#fff}}.ph img{{display:block;width:100%;border-radius:5mm}}
.dr{{position:absolute;left:21mm;top:203mm;width:108mm}}.dr p{{font-size:12pt;line-height:1.48;text-wrap:pretty}}
</style><body>
<section class=p>{cadre(100,40)}<div class=mg>{MG}</div><div class=ad>{'<br>'.join(d['adresse'])}</div>
<div class=t><h1 class=d>{d['titre'][0]}<em>{d['titre'][1]}</em></h1>{corps}<ol>{et}</ol><p>{nb(d['prix'])}</p><p>Bien cordialement,<br><b>Studio ES</b></p></div>
<div class=lg>Votre adresse vient de l’annonce légale de la reprise, publiée au Bodacc. Pour la faire effacer, écrivez à contact@studioes.fr. Studio&nbsp;ES, Soupault&nbsp;EI.</div>
<div class=co style="right:11mm;bottom:14mm;width:91mm"><div class=qr>{qr(u)}</div><div><small>Votre site internet</small><b>{u.replace('?','<br>?')}</b></div></div></section>
<section class="p v">{cadre(100,22)}<div class=mg>{MG}</div><h2 class=d>{d['nom']}<em>{d['sous']}</em></h2>
<div class=ti><img src="{d['bureau']}"></div><div class=ph><img src="{d['tel']}"></div><div class=dr><p>{nb(d['dos'])}</p></div>
<div class=co style="right:14mm;bottom:12mm;width:82mm;justify-content:space-between"><b style="font-size:13pt">{u}</b>{FL}</div></section>'''
if __name__=='__main__':
    D=json.load(open(sys.argv[1]));open('l3.html','w').write(lettre(D))
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page();g.goto('file:///home/claude/lettre/l3.html');g.wait_for_timeout(900);g.pdf(path=D['fichier'],prefer_css_page_size=True,print_background=True);b.close()
