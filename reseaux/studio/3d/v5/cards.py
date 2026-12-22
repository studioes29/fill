import re,os,glob,unicodedata
from PIL import Image, ImageOps
from playwright.sync_api import sync_playwright
MONO=re.search(r"MONO = '(.*?)'\n",open('../gen.py').read()).group(1)
V='/home/claude/bilan/v3/';P='/tmp/site/projets/';A='/tmp/site/accueil/';I='/home/claude/bilan/img/'
U='/mnt/user-data/uploads/CLIENTS/'
os.makedirs('src',exist_ok=True)
fb=[f for f in glob.glob(U+'LES PETITES FOLIES 2026/Fatal*/*/*FB-5.jpg')][0]
im=ImageOps.exif_transpose(Image.open(fb)).convert('RGB');im.thumbnail((1500,1500));im.save('src/fatal.jpg',quality=92)
for n in ['a_axel','a_faye','a_bekar']:
    im=Image.open(V+n+'.jpg').convert('RGB');w,h=im.size;im.crop((0,0,w,int(h*.93))).save(f'src/{n}.jpg',quality=93)
CSS='''@font-face{font-family:B;font-weight:200 800;src:url(br.woff2)}@font-face{font-family:I;font-weight:100 900;src:url(it.woff2)}
*{box-sizing:border-box}body{margin:4px;background:transparent}
.c{position:relative;width:calc(var(--w)*1px);height:calc(var(--w)*489px/313);border-radius:calc(22*var(--k));overflow:hidden;--k:calc(var(--w)*1px/313);background:#171413;color:#f6ecdc}
.c.rare{--mx:34%;--my:24%;background:radial-gradient(60% 50% at calc(var(--mx) + 10%) calc(var(--my) - 6%),rgba(255,190,214,.95),transparent 70%),radial-gradient(55% 60% at calc(100% - var(--mx)) calc(var(--my) + 30%),rgba(214,190,255,.9),transparent 72%),radial-gradient(50% 45% at calc(var(--mx) - 14%) calc(100% - var(--my)),rgba(255,222,178,.95),transparent 70%),linear-gradient(108deg,#fbf6f1,#f3e8f1 40%,#fdf3e6 70%,#f1e6f6)}
.in{position:absolute;inset:calc(5*var(--k));border-radius:calc(17*var(--k));overflow:hidden;background:#171413}
.rare .in{background:radial-gradient(70% 55% at 20% 70%,rgba(255,190,150,.20),transparent 70%),radial-gradient(60% 60% at 70% 85%,rgba(170,130,255,.26),transparent 72%),linear-gradient(108deg,#171314,#241d22 40%,#151213)}
.lav,.lav .in{background:#B9A6F5!important;color:#141414}
.w{position:absolute;inset:0;overflow:hidden}
.w>img{width:100%;height:100%;object-fit:cover;display:block}
.lab{position:absolute;left:0;bottom:0;padding:calc(17*var(--k)) calc(24*var(--k)) calc(19*var(--k)) calc(20*var(--k));width:max-content;min-width:calc(150*var(--k))}
.lab b{display:block;font:800 calc(var(--t,33)*var(--k))/.98 B;letter-spacing:-.05em;white-space:nowrap}
.lab span{display:block;font:400 calc(13*var(--k))/1.35 I;margin-top:calc(6*var(--k));opacity:.9;white-space:nowrap}
.lab span em{display:block;font-style:normal;font-weight:700;margin-top:calc(5*var(--k))}
.tab{position:absolute;right:0;top:0;height:calc(39*var(--k));padding:calc(13*var(--k)) calc(18*var(--k)) 0 calc(17*var(--k));font:400 calc(12*var(--k))/calc(14*var(--k)) I;white-space:nowrap}
.tab .mono{height:calc(20*var(--k));display:block;margin-top:calc(-3*var(--k))}
.sheen{position:absolute;inset:0;pointer-events:none;mix-blend-mode:screen;opacity:.30;background:linear-gradient(118deg,transparent calc(var(--sx,30%) - 40%),rgba(255,255,255,.5) var(--sx,30%),transparent calc(var(--sx,30%) + 40%))}
.holo{position:absolute;inset:0;pointer-events:none;mix-blend-mode:soft-light;opacity:.55;background:linear-gradient(98deg,#ff6fb5,#ff9a7a 18%,#ffd27a 34%,#f3a6ff 52%,#c99bff 66%,#ff6fb5 84%,#ffd27a) var(--bx,40%) 40%/320% 320%;-webkit-mask:linear-gradient(118deg,rgba(0,0,0,.8),rgba(0,0,0,.15) 60%)}
'''
FIT='''<script>document.fonts.ready.then(()=>{const c=document.querySelector('.c'),k=c.offsetWidth/313,w=c.querySelector('.w'),W=w.offsetWidth,H=w.offsetHeight,t=c.querySelector('.tab'),l=c.querySelector('.lab'),r=13*k;
let p=`M0 0`;
if(t){const x=W-t.offsetWidth,h=t.offsetHeight;p+=`H${x-r}A${r} ${r} 0 0 1 ${x} ${r}V${h-r}A${r} ${r} 0 0 0 ${x+r} ${h}H${W-r}A${r} ${r} 0 0 1 ${W} ${h+r}V${H}`}else p+=`H${W}V${H}`;
if(l){const x=l.offsetWidth,y=H-l.offsetHeight;p+=`H${x+r}A${r} ${r} 0 0 1 ${x} ${H-r}V${y+r}A${r} ${r} 0 0 0 ${x-r} ${y}H${r}A${r} ${r} 0 0 1 0 ${y-r}`}else p+=`H0`;
w.style.clipPath=`path('${p}Z')`;document.body.dataset.ok=1})</script>'''
def html(w,inner,title='',sub='',tab='',cls='',t=33,extra=''):
    lab=f'<div class="lab" style="--t:{t}"><b>{title}</b>'+(f'<span>{sub}</span>' if sub else '')+'</div>' if title else ''
    tb=f'<div class="tab">{MONO if tab=="mono" else tab}</div>' if tab else ''
    fx='<i class="holo"></i><i class="sheen"></i>' if cls=='rare' else ''
    return f'<!doctype html><meta charset=utf-8><style>{CSS}</style><div class="c {cls}" style="--w:{w}"><div class="in"><div class="w">{inner}</div>{tb}{lab}{fx}</div></div>{extra}{FIT}'
def img(f,pos='50% 50%',z=1): return f'<img src="{f}" style="object-position:{pos};transform:scale({z});transform-origin:{pos}">'
C={}
def add(n,*a,**k): C[n]=(a[0],html(*a,**k))
# couverture
add('h1',640,img(A+'r_fouine.webp','50% 30%'),'Bilan 2026','l’année du studio, sur pièces','mono','rare',t=40)
add('c1',430,img(I+'da17.jpg','50% 45%'),'Danakil','Reportage de concert','Photographie')
add('c2',430,img(P+'la-soute/img/soute-6.webp','50% 20%'),'La Soute','Affiche','Culture')
add('c3',430,img(P+'flouz/img/tableau.webp','50% 40%'),'Flouz','Application','Outils')
# artistes
add('h2',540,img(V+'a_rimk.jpg','45% 20%'),'29 artistes','photographiés en 2026','Photographie','rare',t=40)
for n,f,t,p in [('a1',V+'a_fouine.jpg','La Fouine','50% 25%'),('a2',V+'a_helena.jpg','Helena','50% 30%'),('a3',V+'a_aupinard.jpg','Aupinard','50% 25%'),('a4','src/fatal.jpg','Fatal Bazooka','50% 30%'),('a5',V+'a_matmatah.jpg','Matmatah','50% 30%'),('a6','src/a_axel.jpg','Axel Bauer','50% 30%'),('a7',V+'a_mentissa.jpg','Mentissa','50% 20%'),('a8',V+'a_genezio.jpg','Genezio','50% 20%')]:
    add(n,340,img(f,p),t,tab='Concert')
# sites
add('h3',640,'<div style="position:absolute;inset:0;background:#13153E"></div>','9 sites','de la page vitrine<br>au site de saison','Sites','rare',t=40)
add('s1',430,img('src/s_agenda.jpg','50% 0'),'La Soute','Agenda','Sites')
add('s2',430,img(I+'pierce.webp','50% 50%'),'Pierceval','Tatoueur','Sites')
add('s3',430,img('src/s_aff.jpg','50% 0'),'La Soute','À l’affiche','Sites')
add('s4',430,img(P+'la-soute/img/m-billetterie.webp','50% 0'),'La Soute','Billetterie','Sites')
# saisons
add('h4',600,img(A+'r_atrium.webp','50% 50%'),'3 saisons','culturelles, brochures<br>et déclinaisons','Culture','rare',t=40)
add('k1',520,img(I+'marelle.webp','22% 50%'),'La Marelle','Brochure de saison','Culture')
add('k2',520,img(P+'la-soute/img/brochure.webp','50% 50%'),'La Soute','Programme de saison','Culture')
# outils
add('h5',600,'<div style="position:absolute;inset:0;background:#DDE5E1"></div>','3 outils','gestion d’un cabinet, budget,<br>espace client','Outils','rare',t=40)
add('o1',480,img(P+'flouz/img/main.webp','55% 50%'),'Flouz','Suivi de budget','Outils')
add('o2',480,img(P+'plateforme-interne/img/clients.webp','50% 50%'),'Pilote','Gestion de cabinet','Outils')
# fill
add('h6',640,img(P+'fill/img/carte.webp','50% 45%'),'Fill est lancé','la communication des communes<br>et des PME, au mois<br><em>3 clients déjà accompagnés</em>','Fill','lav',t=40)
add('f1',430,img(P+'fill/img/m-collectivites.webp','50% 0'),'Fill','Communes','Fill','lav')
add('f2',430,img(P+'fill/img/m-formules.webp','50% 0'),'Fill','Formules','Fill','lav')
add('f3',430,img(P+'fill/img/m-fonctionnement.webp','50% 0'),'Fill','Circuit','Fill','lav')
add('f4',430,img(P+'fill/img/m-simulateur.webp','50% 0'),'Fill','Simulateur','Fill','lav')
# graphisme
add('h7',580,img(V+'unsplash_cmyk.jpg','35% 30%'),'8 projets','identités, signalétique<br>et cartes cadeaux','Graphisme','rare',t=40)
for i,c in enumerate(['#101B4D','#15358C','#1455A8','#0F78B8','#1597BD','#2FB3BE','#7CCBC6','#BFE0D6']):
    add(f'g{i+1}',430,f'<div style="position:absolute;inset:0;background:{c}"></div>',tab=str(i+1))
add('dos',430,f'<div style="position:absolute;inset:0;display:grid;place-items:center;color:#f6ecdc"><div style="height:44%">{MONO.replace("<svg ","<svg style=height:100% ")}</div></div>')

# recto des cartes de la page de voeux : visuels non utilises ailleurs
F=[
('r1','src/a_faye.jpg','50% 25%','Gaël Faye'),('r2',P+'la-soute/img/affiche.webp','40% 40%','La Soute'),('r3',V+'a_starfish.jpg','50% 40%','Starfish'),('r4',P+'flouz/img/budget.webp','35% 45%','Flouz'),('r5',V+'a_danakil.jpg','60% 50%','Danakil'),
('r6',P+'la-soute/img/soute-7.webp','50% 50%','La Soute'),('r7',V+'a_rdm.jpg','50% 25%','Ramoneurs'),('r8',P+'plateforme-interne/img/argent.webp','50% 45%','Pilote'),('r9',V+'f_pf.jpg','50% 40%','Petites Folies'),('r10',P+'atrium/img/page.webp','40% 40%','Atrium'),
('r11',P+'flouz/img/objectifs.webp','60% 40%','Flouz'),('r12','src/a_bekar.jpg','50% 25%','Bekar'),('r13',P+'fill/img/m-calendrier.webp','50% 0','Fill'),('r14',A+'r_franglish.webp','50% 30%','Franglish'),('r15',P+'la-soute/img/soute-1.webp','10% 50%','La Soute'),
('r16',P+'atrium/img/couv.webp','50% 50%','Atrium'),('r17',P+'plateforme-interne/img/message.webp','50% 45%','Pilote'),('r18',V+'f_ns.jpg','50% 40%','No Skip'),('r19',A+'m_culture.webp','50% 45%','La Soute'),('r20',V+'a_genezio.jpg','50% 25%','Genezio')]
del C['a8'],C['dos']
for n,f,p,t in F: add(n,185,img(f,p),t,t=30)
if __name__=='__main__':
    import sys
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=b.new_page(device_scale_factor=2)
        for n,(w,h) in C.items():
            if len(sys.argv)>1 and n not in sys.argv[1:]: continue
            open('c.html','w').write(h);pg.set_viewport_size({'width':w+8,'height':round(w*489/313)+8})
            pg.goto('file:///home/claude/bilan/v5/c.html');pg.wait_for_selector('body[data-ok]');pg.wait_for_load_state('load');pg.wait_for_timeout(80)
            pg.screenshot(path=f'c/{n}.png',omit_background=True)
        b.close()
