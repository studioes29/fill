import segno,io
from playwright.sync_api import sync_playwright
b=io.BytesIO();segno.make('https://studioes.fr/metiers/sites/',error='m').save(b,kind='svg',border=0,dark='#141414',xmldecl=False,svgns=True,scale=4);QR=b.getvalue().decode()
F='file:///home/claude/gen/f/'
LOGO='<svg viewBox="120.5 76.9 59 146.5"><polygon points="179.42 76.92 179.42 158.43 136.95 158.43 136.95 174.56 179.42 174.56 179.42 223.32 120.58 223.32 120.58 207.07 163.05 207.07 163.05 190.93 120.58 190.93 120.58 142.05 163.05 142.05 163.05 125.92 120.7 125.92 120.58 109.55 163.05 109.55 163.05 93.3 120.58 93.3 120.58 76.92 179.42 76.92" fill="#141414"/></svg>'
H=f'''<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:B;font-weight:200 800;src:url({F}br.woff2)}}@font-face{{font-family:I;font-weight:100 900;src:url({F}it.woff2)}}@font-face{{font-family:U;font-style:italic;font-weight:100 900;src:url({F}ur-i.woff2)}}@font-face{{font-family:S;src:url({F}Shrik.woff2)}}
@page{{size:210mm 297mm;margin:0}}*{{box-sizing:border-box;margin:0}}body{{font:450 11.4pt/1.52 I;color:#141414}}.p{{width:210mm;height:297mm;position:relative;overflow:hidden;page-break-after:always;padding:20mm 22mm}}
.logo{{width:7.6mm;position:absolute;left:22mm;top:20mm}}.logo svg{{display:block}}.ex{{position:absolute;left:36mm;top:20mm;font-size:9.4pt;line-height:1.45}}.ex b{{font:750 10.5pt/1.3 B;letter-spacing:-.02em}}
.ad{{position:absolute;left:112mm;top:46mm;font-size:11pt;line-height:1.45}}.t{{position:absolute;left:22mm;right:22mm;top:88mm}}.t p{{margin-bottom:4.1mm;max-width:150mm;text-wrap:pretty}}.t h1{{font:800 25pt/1 B;letter-spacing:-.05em;margin-bottom:8mm}}
.q{{display:flex;gap:7mm;align-items:center;margin:6mm 0 6.5mm;padding:5mm;border:.35mm solid #141414;border-radius:4mm;width:max-content}}.q svg{{width:25mm;height:25mm;display:block}}.q b{{font:750 13pt/1.15 B;letter-spacing:-.03em;display:block;margin-bottom:1mm}}
.b{{position:absolute;left:22mm;right:22mm;bottom:14mm;font-size:7.6pt;line-height:1.45;color:#5b5b5b}}
.v h2{{font:800 40pt/.92 B;letter-spacing:-.055em}}.v h2 em{{display:block;font:italic 300 24pt/1.1 U;letter-spacing:-.035em;margin-top:2mm}}
.ec{{position:absolute;left:22mm;top:76mm;width:166mm;border-radius:4mm;overflow:hidden;border:.4mm solid #141414;background:#F4EEDF}}.ba{{height:7mm;background:#141414;display:flex;align-items:center;gap:1.6mm;padding:0 3mm;color:#F1EBDF;font-size:7pt}}.ba i{{width:2mm;height:2mm;border-radius:50%;background:#6a665e}}.ba span{{margin-left:3mm;background:#33312d;border-radius:2mm;padding:.6mm 4mm}}
.he{{height:86mm;background:url(d.png) center/cover;position:relative}}.he div{{position:absolute;left:0;top:0;bottom:0;width:70mm;background:#D3302B;color:#F4EEDF;padding:9mm 8mm}}.he h3{{font:28pt/.98 S;margin-bottom:5mm}}.he p{{font-size:10pt;line-height:1.4}}.bt{{display:inline-block;margin-top:5mm;background:#F4B72F;color:#141414;border-radius:2.5mm;padding:2.4mm 5mm;font:700 10pt/1.2 I}}
.li{{display:grid;grid-template-columns:repeat(3,1fr);gap:6mm;padding:6mm 8mm 7mm;font-size:8.6pt;line-height:1.45}}.li b{{display:block;font:15pt/1.1 S;color:#D3302B;margin-bottom:2mm}}.li div div{{display:flex;justify-content:space-between}}
.te{{position:absolute;left:130mm;top:158mm;width:54mm;height:110mm;border-radius:8mm;border:1.6mm solid #141414;background:#F4EEDF;overflow:hidden}}.te .im{{height:46mm;background:url(m.png) center 60%/cover}}.te .co{{background:#D3302B;color:#F4EEDF;padding:4.6mm 4.6mm 5mm}}.te h3{{font:20pt/.98 S}}.te p{{font-size:7.6pt;line-height:1.4;margin-top:2mm}}.te .bt{{font-size:8.4pt;margin-top:3mm;padding:2mm 4mm}}.te .h{{padding:4mm 4.6mm;font-size:7.8pt;line-height:1.5}}.te .h b{{font:12pt/1.1 S;color:#D3302B;display:block;margin-bottom:1mm}}
.dr{{position:absolute;left:22mm;top:212mm;width:98mm}}.dr p{{margin-bottom:3mm;font-size:11.4pt;text-wrap:pretty}}.dr .q{{margin:0 0 5mm}}
</style>
<section class=p><div class=logo>{LOGO}</div><div class=ex><b>Ewen Soupault, Studio ES</b><br>Leuhan, Finistère<br>06 51 22 21 07<br>contact@studioes.fr</div>
<div class=ad>Madame Marion Le Goff<br>Crêperie du Lavoir<br>4 rue du Lavoir<br>29000 Kerlaouen</div>
<div class=t><h1>Votre site est au dos.</h1><p>Madame Le Goff,</p>
<p>Vous avez repris la Crêperie du Lavoir au début du mois de décembre. Quand on la cherche sur Google, on tombe encore sur les horaires de l’été, et sur aucun site.</p>
<p>J’en ai préparé un. Il annonce la reprise, vos horaires d’hiver et votre carte, telle qu’elle est affichée à l’entrée. Vous en voyez la première page en retournant cette feuille, et il s’ouvre en entier avec ce code :</p>
<div class=q>{QR}<div><b>Votre site, en entier</b>Avec l’appareil photo du téléphone.</div></div>
<p>Je réalise des sites à Leuhan, pour des commerces et des artisans du Finistère. Le vôtre vous plaît ? Il est à vous pour 490 €, payables en plusieurs fois, puis 9 € par mois pour l’hébergement, les sauvegardes et la sécurité. Vos photos prennent la place des dessins, et il passe en ligne à votre adresse.</p>
<p>S’il ne vous convient pas, vous n’avez rien à faire : je l’efface à la fin du mois.</p>
<p>Vos horaires d’hiver sont-ils les bons ? Un message suffit pour me répondre, au 06&nbsp;51&nbsp;22&nbsp;21&nbsp;07.</p><p style="margin-top:7mm">Bien cordialement,</p></div>
<div class=b>Votre nom et votre adresse viennent de l’annonce légale de la reprise, publiée au Bodacc. Pour qu’ils soient effacés, écrivez à contact@studioes.fr. Studio ES, Ewen Soupault, micro-entreprise, studioes.fr.</div></section>
<section class="p v"><h2>Crêperie<br>du Lavoir<em>votre site, déjà prêt</em></h2>
<div class=ec><div class=ba><i></i><i></i><i></i><span>creperie-du-lavoir.fr</span></div><div class=he><div><h3>Crêperie<br>du Lavoir</h3><p>Marion Le Goff reprend la maison.<br>Du blé noir, du beurre et du temps.</p><span class=bt>Réserver une table</span></div></div>
<div class=li><div><b>La carte</b><div><span>Complète</span><span>9,50 €</span></div><div><span>Andouille, moutarde</span><span>11 €</span></div><div><span>Beurre, sucre</span><span>4 €</span></div></div><div><b>En hiver</b>Du jeudi au dimanche<br>12 h à 14 h, 19 h à 21 h</div><div></div></div></div>
<div class=te><div class=im></div><div class=co><h3>Crêperie<br>du Lavoir</h3><p>Marion Le Goff reprend la maison.</p><span class=bt>Réserver une table</span></div><div class=h><b>Ouvert ce soir</b>19 h à 21 h, 4 rue du Lavoir<br>Kerlaouen</div></div>
<div class=dr><div class=q>{QR}<div><b>Ouvrir le site</b>Carte, horaires, réservation,<br>plan d’accès.</div></div><p>490 €, payables en plusieurs fois.<br>Puis 9 € par mois, sans durée minimale.</p></div>
<div class=b>Studio ES, studioes.fr</div></section>'''
open('l.html','w').write(H)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();pg.goto('file:///home/claude/lettre/l.html');pg.wait_for_timeout(600);pg.pdf(path='Lettre au repreneur.pdf',prefer_css_page_size=True,print_background=True);b.close()
