import segno,io,json,sys
from playwright.sync_api import sync_playwright
A='file:///home/claude/site/accueil/';F='file:///home/claude/site/f/'
MG='<svg viewBox="100 56 100 188"><rect x="103.67" y="60" width="92.65" height="179.98" fill="none" stroke="currentColor" stroke-width="2.6"/><polygon fill="currentColor" points="179.42 76.92 179.42 158.43 136.95 158.43 136.95 174.56 179.42 174.56 179.42 223.32 120.58 223.32 120.58 207.07 163.05 207.07 163.05 190.93 120.58 190.93 120.58 142.05 163.05 142.05 163.05 125.92 120.7 125.92 120.58 109.55 163.05 109.55 163.05 93.3 120.58 93.3 120.58 76.92 179.42 76.92"/></svg>'
FL='<svg class="fl" viewBox="0 0 16 16"><path d="M1.5 8h12M9 3l5 5-5 5"/></svg>'
def qr(u,c):
    b=io.BytesIO();segno.make('https://'+u,error='m').save(b,kind='svg',border=0,dark=c,xmldecl=False,svgns=True,omitsize=True);return b.getvalue().decode()
def lettre(d):
    u=d['lien'];nb=lambda s:s.replace(' €','&nbsp;€').replace(' ?','&nbsp;?').replace(' :','&nbsp;:')
    corps=''.join(f'<p>{nb(x)}</p>' for x in d['corps'])
    H=f'''<!doctype html><html lang="fr"><meta charset=utf-8><style>
@font-face{{font-family:B;font-weight:200 800;src:url({F}br.woff2)}}@font-face{{font-family:I;font-weight:100 900;src:url({F}it.woff2)}}@font-face{{font-family:U;font-style:italic;font-weight:100 900;src:url({F}ur-i.woff2)}}
@page{{size:210mm 297mm;margin:0}}*{{box-sizing:border-box;margin:0}}html{{-webkit-print-color-adjust:exact}}body{{font:440 11.9pt/1.5 I;color:#141414}}
.p{{width:210mm;height:297mm;position:relative;overflow:hidden;page-break-after:always;background:#141414 url(pfp.jpg) 0 0/210mm 297mm}}
.f{{position:absolute;inset:6mm;border-radius:7mm;overflow:hidden}}.cl{{background:#F1EBDF url(pcp.jpg) 0 0/210mm 297mm}}.no{{background:#141414 url(pnp.jpg) 0 0/210mm 297mm;color:#F7F4EC}}
.d{{font-family:B;font-weight:800;letter-spacing:-.05em;line-height:.92}}.d em{{display:block;font:italic 300 .5em/1.1 U;letter-spacing:-.025em;margin-top:.22em}}
.mg{{position:absolute;left:14mm;top:13mm;width:7.6mm}}.mg svg{{display:block;width:100%}}
.nom{{position:absolute;left:14mm;top:13mm;font:800 14pt/1 B;letter-spacing:-.04em}}
.ad{{position:absolute;left:108mm;top:35mm;font-size:11pt;line-height:1.45}}
.t{{position:absolute;left:14mm;right:14mm;top:66mm}}.t h1{{font-size:46pt;margin-bottom:9.5mm}}.t p{{max-width:158mm;margin-bottom:3.8mm;text-wrap:pretty}}
.et{{display:grid;grid-template-columns:repeat(3,1fr);gap:0 8mm;margin:7mm 0 0;border-top:.3mm solid rgba(20,20,20,.35);padding-top:4mm}}.et b{{display:block;font:800 13pt/1.05 B;letter-spacing:-.035em;margin-bottom:1.6mm}}.et div{{font-size:10.2pt;line-height:1.42}}
.px{{margin-top:6.5mm!important}}
/* onglet du coin */
.on{{--r:4.6mm;position:absolute;right:-.25mm;bottom:-.25mm;z-index:5;padding:5.4mm 7mm 4.6mm 7.4mm;border-top-left-radius:var(--r);background:#141414 url(pfp.jpg) 0 0/210mm 297mm;color:#F7F4EC;display:flex;align-items:center;gap:5.4mm}}
.on::before,.on::after{{content:"";position:absolute;width:var(--r);height:var(--r);background:radial-gradient(circle at 0 0,transparent calc(var(--r) - .05mm),var(--of,#141414) var(--r))}}.on::before{{right:calc(100% - .06mm);bottom:0}}.on::after{{right:0;bottom:calc(100% - .06mm)}}
.on small{{display:block;font:440 9pt/1.3 I;opacity:.78;margin-bottom:1.2mm}}.on b{{font:800 14.5pt/1.05 B;letter-spacing:-.035em;display:block}}.qr{{width:25mm;height:25mm;flex:none;padding:2mm;border-radius:2.4mm;background:#F1EBDF}}.qr svg{{display:block;width:100%;height:100%}}
.fl{{width:4.4mm;height:4.4mm;stroke:currentColor;stroke-width:2.2;fill:none}}
.lg{{position:absolute;left:14mm;bottom:9mm;width:78mm;font-size:6.7pt;line-height:1.42;opacity:.72}}
/* dos */
.v h2{{position:absolute;left:14mm;top:38mm;font-size:50pt}}.gm{{position:absolute;left:-8mm;top:110mm;white-space:nowrap;font:800 176pt/.8 B;letter-spacing:-.07em;color:#F7F4EC;opacity:.13}}
.ti{{position:absolute;left:13mm;top:91mm;width:166mm;transform:rotate(-2.6deg);background:#fff;padding:2.2mm;border-radius:3.4mm;box-shadow:0 1mm 1mm rgba(0,0,0,.35),0 7mm 9mm -4mm rgba(0,0,0,.65)}}.ti img{{display:block;width:100%;border-radius:1.8mm}}
.ph{{position:absolute;left:136mm;top:141mm;width:50mm;transform:rotate(3.4deg);border-radius:7mm;padding:1.7mm;background:#0b0b0b;border:.3mm solid #4b4943;box-shadow:0 7mm 9mm -4mm rgba(0,0,0,.75)}}.ph img{{display:block;width:100%;border-radius:5.4mm}}
.dr{{position:absolute;left:14mm;bottom:33mm;width:112mm}}.dr p{{font-size:12pt;line-height:1.45;max-width:98mm;text-wrap:pretty}}
.v .on{{--of:#F1EBDF;padding:5.4mm 7mm 5mm 7.4mm;background:#F1EBDF url(pcp.jpg) 0 0/210mm 297mm;color:#141414}}
</style><body>
<section class=p><div class="f cl"><div class=mg>{MG}</div><div class=ad>{'<br>'.join(d['adresse'])}</div>
<div class=t><h1 class=d>{d['titre'][0]}<em>{d['titre'][1]}</em></h1>{corps}
<div class=et><div><b>Vous l’essayez</b>Sur téléphone ou sur ordinateur, à l’adresse ci-dessous.</div><div><b>Vous corrigez</b>Un texte, une photo, un horaire : écrivez-nous ce qu’il faut changer.</div><div><b>Vous le commandez</b>Sur la même page. Rien n’est publié sans votre accord.</div></div>
<p class=px>{nb(d['prix'])}</p><p>Bien cordialement,<br><b>Studio ES</b></p></div>
<div class=lg>Vos coordonnées viennent de l’annonce légale de la reprise, publiée au Bodacc. Pour les faire effacer : contact@studioes.fr. Studio ES, Soupault EI, SIRET 834 922 486 00016.</div>
<div class=on><div class=qr>{qr(u,'#141414')}</div><div><small>Votre site internet</small><b>{u.replace('?','<br>?')}</b></div></div></div></section>
<section class="p v"><div class="f no"><div class=gm>Studio ES</div><div class=mg>{MG}</div><h2 class=d>{d['nom']}<em>{d['sous']}</em></h2>
<div class=ti><img src="{d['bureau']}"></div><div class=ph><img src="{d['tel']}"></div>
<div class=dr><p>{nb(d['dos'])}</p></div><div class=on><div><small>L’ouvrir</small><b>{u}</b></div>{FL}</div>
</div></section>'''
    return H
D=json.load(open(sys.argv[1]))
open('l2.html','w').write(lettre(D))
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.goto('file:///home/claude/lettre/l2.html');g.wait_for_timeout(900);g.pdf(path=D['fichier'],prefer_css_page_size=True,print_background=True);b.close()
