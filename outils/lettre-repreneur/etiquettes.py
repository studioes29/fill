# étiquettes d'envoi : 14 par feuille A4 (99,1 x 38,1 mm, format Avery L7163 et équivalents). python3 etiquettes.py adresses.json [première case libre, 1 à 14]
import json,sys
from playwright.sync_api import sync_playwright
from lettre2_c import MG,F
L=json.load(open(sys.argv[1]));k0=int(sys.argv[2])-1 if len(sys.argv)>2 else 0;h=''
for i,a in enumerate(L):
    c=(i+k0)%14;p=(i+k0)//14;h+=f'<div class=e style="left:{4.65+(c%2)*101.6}mm;top:{15.15+(c//2)*38.1+p*297}mm"><i>{MG}</i><div><b>{a[0]}</b><br>{"<br>".join(a[1:])}</div></div>'
n=(len(L)+k0-1)//14+1
H=f'''<!doctype html><meta charset=utf-8><style>@font-face{{font-family:B;font-weight:200 800;src:url({F}br.woff2)}}@font-face{{font-family:I;font-weight:100 900;src:url({F}it.woff2)}}@page{{size:210mm 297mm;margin:0}}*{{box-sizing:border-box;margin:0}}body{{height:{297*n}mm;position:relative;color:#141414}}
.e{{position:absolute;width:99.1mm;height:38.1mm;padding:0 7mm 0 8mm;display:flex;align-items:center;gap:7mm;font:450 11.5pt/1.42 I}}.e i{{width:7mm;flex:none}}.e svg{{display:block;width:100%}}.e b{{font:800 13pt/1.3 B;letter-spacing:-.03em}}</style>{h}'''
open('e.html','w').write(H)
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.goto('file:///home/claude/lettre/e.html');g.wait_for_timeout(500);g.pdf(path='Etiquettes.pdf',prefer_css_page_size=True,print_background=True);b.close()
