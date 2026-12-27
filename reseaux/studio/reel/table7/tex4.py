import re,cv2,numpy as np,os,json,sys
from playwright.sync_api import sync_playwright
src=open('/home/claude/bilan/v5/cards.py').read()
CSS=re.search(r"CSS='''(.*?)'''",src,re.S)[1];FIT=re.search(r"FIT='''(.*?)'''",src,re.S)[1]
CSS=CSS.replace('body{margin:4px;','body{margin:0;')+'.holo,.sheen{display:none!important}'
D='/home/claude/r4/';P='/home/claude/repos/site/projets/';SP='/home/claude/repos/site/p/';FI='/home/claude/repos/fill/assets/n/i/';UP='/mnt/user-data/uploads/CLIENTS/'
raw=open('/home/claude/reel/raw.txt').read().split('\n')
def rd(f):
    im=cv2.imdecode(np.fromfile(f,np.uint8),cv2.IMREAD_UNCHANGED)
    if im.ndim==3 and im.shape[2]==4:a=im[...,3:]/255.;im=(im[...,:3]*a+np.array([238,240,243])*(1-a)).astype(np.uint8)
    return im
os.makedirs('src',exist_ok=True)
def im(n,a,pos='50% 50%',m=1700):
    p=f'src/{n}.jpg'
    if not os.path.exists(p):
        x=rd(a);k=min(1,m/max(x.shape[:2]));x=cv2.resize(x,None,fx=k,fy=k,interpolation=cv2.INTER_AREA) if k<1 else x;cv2.imwrite(p,x,[1,95])
    return f'<img src="src/{n}.jpg" style="object-position:{pos}">'
def html(w,inner,title='',sub='',tab='',cls='',t=33):
    lab=f'<div class="lab" style="--t:{t}"><b>{title}</b>'+(f'<span>{sub}</span>' if sub else '')+'</div>' if title else ''
    tb=f'<div class="tab">{tab}</div>' if tab else ''
    return f'<!doctype html><meta charset=utf-8><style>{CSS}</style><div class="c {cls}" style="--w:{w}"><div class="in"><div class="w">{inner}</div>{tb}{lab}</div></div>{FIT}'
C={}
def add(n,*a,w=620,**k):C[n]=(w,html(w,*a,**k))
# --- photo
R=lambda i:UP+raw[i];S=lambda n:SP+n+'.jpg'
BIG=[('Rim’K',R(4),'50% 30%'),('Franglish',S('franglish-5'),'50% 40%'),('Matmatah',R(20),'50% 40%'),('Genezio',R(29),'50% 30%'),('Mentissa',R(2),'50% 25%'),('Bekar',R(14),'50% 25%'),('Danakil',R(16),'50% 40%'),('La Fouine',R(33),'50% 30%')]
for i,(t,f,p) in enumerate(BIG):add(f'pb{i}',im(f'pb{i}',f,p),t,tab='Concert')
RG=[('Gaël Faye',S('gael-faye-1')),('Helena',S('helena-1')),('Aupinard',R(12)),('Fatal Bazooka',S('fatal-bazooka-1')),('Axel Bauer',S('axel-bauer-2')),('Ramoneurs',R(24)),('Starfish',S('starfish-1')),('Perceval',S('perceval-1')),('Marcia',R(18)),('DJ Gems',R(26)),('Mune',R(36)),('Wazy',R(37)),('Atipycs',R(0)),('Matmatah',S('matmatah-3'))]
for i,(t,f) in enumerate(RG[:13]):add(f'pr{i}',im(f'pr{i}',f,'50% 30%' if t!='Helena' else '55% 50%'),t,tab='Concert',w=420)
add('fest',im('fest',S('pub-festidreuz-7'),'50% 40%'),'5 festivals','photographiés','Photo',t=46,w=620)
# --- saisons
V='<div style="position:absolute;inset:0;background:VID"></div>'
add('sa0',V,'La Soute','Saison 2026/2027','Saisons');add('sa1',V,'L’Ellipse','Saison 2026/2027','Saisons');add('sa2',V,'La Petite Scène','Saison 2026/2027','Saisons')
SA=[('atrium/img/carte','Atrium','Saison 2025/2026'),('mjc-la-marelle/img/carte','La Marelle','Saison 2025/2026'),('ellipse-saison-2025-2026/img/carte','L’Ellipse','Saison 2025/2026'),('la-petite-scene/img/objet','La Petite Scène','Affiche'),('la-soute/img/affiche','La Soute','Affiche'),('ellipse-saison-2025-2026/img/kakemono','L’Ellipse','Kakémono'),('la-soute/img/bracelets','La Soute','Bracelets'),('ellipse-saison-septembre-decembre-2026/img/carte','L’Ellipse','Brochure'),('la-petite-scene/img/carte','La Petite Scène','Brochure'),('la-soute/img/hall','La Soute','Hall'),('ellipse-saison-2025-2026/img/panneau','L’Ellipse','Affichage'),('la-soute/img/carte','La Soute','Brochure')]
SA+=[('la-petite-scene/img/compo','La Petite Scène','Double page'),('la-soute/img/billets','La Soute','Billets'),('mjc-la-marelle/img/couv','La Marelle','Couverture'),('atrium/img/couverture','Atrium','Couverture'),('la-petite-scene/img/affiches','La Petite Scène','Affiches'),('la-soute/img/tel-concert','La Soute','Site')]
for i,(f,t,s) in enumerate(SA):add(f'sr{i}',im(f'sr{i}',P+f+'.webp'),t,s,'Saisons',w=420 if i>2 else 520)
# --- sites
add('si0',V,'La Soute','Site de saison','Sites');add('si1',V,'Gros Temps','Site d’auberge','Sites');add('si2',V,'Fill','Site et espace en ligne','Sites');add('si3',V,'Studio ES','studioes.fr','Sites')
SI=[('la-soute/img/tel-concert','La Soute','Concert','50% 0'),('gros-temps/img/carte','Gros Temps','Auberge','50% 50%'),('fill/img/carte','Fill','Site','50% 50%'),('la-soute/img/affiches','La Soute','À l’affiche','50% 50%'),('gros-temps/img/vitre','Gros Temps','Chambre 3','50% 40%'),('la-soute/img/tel-reserver','La Soute','Billetterie','50% 0'),('gros-temps/img/chambre','Gros Temps','Chambre','50% 50%'),('fill/img/tel-accueil','Fill','Mobile','0 0'),('gros-temps/img/ecrire','Gros Temps','Le soir','50% 50%'),('la-soute/img/hublot','La Soute','Identité','50% 50%')]
for i,(f,t,s,p) in enumerate(SI):add(f'ir{i}',im(f'ir{i}',P+f+'.webp',p),t,s,'Sites',w=420)
# --- outils
add('ou0',V,'Pli','Gestion d’atelier','Outils');add('ou1',V,'Kerlaouen','Prêt de matériel','Outils');add('ou2',V,'flouz.','Suivi de budget','Outils');add('ou3',V,'Déclic','Jeu mobile','Outils')
add('ou4',im('ou4',P+'fill/img/tel-espace.webp','0 0'),'Espace Fill','Demandes et validations','Outils')
OU=[('plateforme-interne/img/carte','Pli','Le jour','50% 50%'),('kerlaouen/img/carte','Kerlaouen','Sorties','50% 50%'),('flouz/img/carte','flouz.','Budget','50% 50%'),('kerlaouen/img/avant','Avant','Le cahier','50% 50%'),('plateforme-interne/img/avant','Avant','Les relances','50% 50%'),('flouz/img/icone','flouz.','Application','50% 50%'),('kerlaouen/img/numero','Kerlaouen','Numéro 42','50% 50%'),('plateforme-interne/img/avec','Pli','Relance','50% 50%'),('fill/img/corde','Espace Fill','À valider','50% 50%'),('plateforme-interne/img/pictos','Pli','Pictogrammes','30% 50%')]
for i,(f,t,s,p) in enumerate(OU):add(f'or{i}',im(f'or{i}',P+f+'.webp',p),t,s,'Outils',w=420)
C['ordec']=(420,html(420,im('ordec',D+'v_dec/titre.jpg'),'Déclic','Accueil','Outils'))
# --- fill
add('fi0',im('fi0',FI+'lz-affiche.webp','50% 0'),'Fill','Affiche','Fill','lav');add('fi1',V,'Fill','Vous validez en ligne','Fill','lav')
# --- cartes a chiffre
SY={'photo':'263644c4','sites':'6a9e37f3','outils':'f8bec1e6','saisons':'23e1ec91'}
sy={k:rd(f'/mnt/user-data/uploads/{v}-image.jpg') for k,v in SY.items()}
for k,v in sy.items():
    v=v.astype(np.float32);bg=cv2.GaussianBlur(cv2.medianBlur(v.astype(np.uint8),5),(0,0),9).astype(np.float32);h=v.shape[0];yy,xx=np.mgrid[0:h,0:h]/h-.5;r=np.maximum(abs(xx),abs(yy));a=np.clip((.485-r)/.13,0,1)[...,None];a=a*a*(3-2*a);v=np.array([25,27,31],np.float32)*(1-a)+v*a;cv2.imwrite(f'src/sy_{k}.png',np.clip(v,0,255).astype(np.uint8))
NB={'photo':('29','artistes<br>photographiés'),'saisons':('5','saisons culturelles<br>conçues'),'sites':('9','sites internet<br>livrés'),'outils':('5','outils<br>sur mesure')}
FF="@font-face{font-family:B;font-weight:200 800;src:url(br.woff2)}@font-face{font-family:I;font-weight:100 900;src:url(it.woff2)}*{box-sizing:border-box}body{margin:0;background:#1f1b19}"
def carte(n,body,css,bg='#1f1b19',w=1080):C[n]=(w,f"<!doctype html><meta charset=utf-8><style>{FF}.k{{position:relative;width:{w}px;height:{round(w*489/313)}px;background:{bg};color:#F3E9DA;overflow:hidden}}{css}</style><div class=k>{body}</div><script>document.fonts.ready.then(()=>document.body.dataset.ok=1)</script>")
for k,(a,l) in NB.items():carte('nb_'+k,f"<img src='src/sy_{k}.png'><b>{a}</b><p>{l}</p>","img{position:absolute;right:-40px;top:-40px;width:600px;mix-blend-mode:lighten}b{position:absolute;left:50px;bottom:340px;font:800 %dpx/.74 B;letter-spacing:-.075em}p{position:absolute;margin:0;left:74px;bottom:84px;font:700 104px/1 B;letter-spacing:-.045em}"%(900 if len(a)==1 else 800))
NOM={'photo':'Photo','saisons':'Saisons','sites':'Sites','outils':'Outils'}
for k,n in NOM.items():carte('sy_'+k,f"<img src='src/sy_{k}.png'><b>{n}</b>","img{position:absolute;left:-130px;top:60px;width:1340px}b{position:absolute;left:78px;bottom:84px;font:800 150px/1 B;letter-spacing:-.05em}")
carte('sy_fill',"<img src='src/corde.png'><i></i><b>Fill</b>","img{position:absolute;inset:0;width:1080px;height:1687px}i{position:absolute;left:0;bottom:0;width:575px;height:345px;background:#B9A6F5;border-radius:0 46px 0 0}b{position:absolute;left:84px;bottom:92px;font:800 150px/1 B;letter-spacing:-.045em;color:#171413}",'#B9A6F5')
carte('nb_fill',"<b>Fill</b><p>notre service<br>de communication<br>est lancé</p>","b{position:absolute;left:58px;bottom:560px;font:800 660px/.74 B;letter-spacing:-.05em}p{position:absolute;margin:0;left:74px;bottom:84px;font:700 104px/1.02 B;letter-spacing:-.045em}.k{color:#171413!important}",'#B9A6F5')
NU=['#EE6A55','#F5C945','#B9A6F5','#F3E9DA','#3454D1','#F29AB2','#3FA796','#FF8A3D']
carte('nb_graph',"<div class=n>"+''.join(f'<i style="background:{c}"></i>' for c in NU)+"</div><b>8</b><p>projets<br>graphiques</p>",".n{position:absolute;right:104px;top:110px;display:grid;grid-template-columns:repeat(4,64px);gap:14px}.n i{height:104px;border-radius:10px}b{position:absolute;left:50px;bottom:340px;font:800 900px/.74 B;letter-spacing:-.075em}p{position:absolute;margin:0;left:74px;bottom:84px;font:700 104px/1 B;letter-spacing:-.045em}")
carte('dos_graph',"<div class=n>"+''.join(f'<i style="background:{c}"></i>' for c in NU)+"</div>",".n{position:absolute;left:176px;top:430px;display:grid;grid-template-columns:repeat(4,164px);gap:24px}.n i{height:300px;border-radius:24px}")
FC=".k{color:#171413!important}b{position:absolute;left:58px;bottom:%dpx;font:800 %dpx/.74 B;letter-spacing:-.05em}p{position:absolute;margin:0;left:74px;bottom:84px;font:700 104px/1.02 B;letter-spacing:-.045em}"
carte('nb_lance',"<b>Fill</b><p>notre service<br>de communication<br>lancé en 2026</p>",FC%(560,660),'#B9A6F5')
carte('nb_fill3',"<b style='letter-spacing:-.075em'>3</b><p>premières<br>collaborations</p><em>Fill</em>",FC%(340,900)+"em{position:absolute;right:84px;top:88px;font:800 210px/.74 B;letter-spacing:-.05em}",'#B9A6F5')
carte('nb_fill',"<b>Fill</b><p>lancé en 2026<br>3 premières<br>collaborations</p>",FC%(560,660),'#B9A6F5')
G=[('gr0',FI+'s-affiche-m.webp','50% 45%','Affiche','Fête du port'),('gr1',FI+'x-voeux.webp','50% 50%','Carte','Vœux'),('gr2',P+'la-petite-scene/img/salle.webp','50% 50%','Motif','La Petite Scène'),('gr3',FI+'x-actu.webp','30% 50%','Visuel','Cycles')]
for n,f,p_,t,s_ in G:add(n,im(n,f,p_),t,'',"Graphisme",w=420)
only=sys.argv[1:]
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(device_scale_factor=2)
    for n,(w,h) in C.items():
        if only and not any(n.startswith(o) for o in only):continue
        H=round(w*489/313);pg.set_viewport_size({'width':w,'height':H});s=1 if w==1080 else 2
        def snap(hh,q):
            open('c.html','w').write(hh);pg.goto('file:///home/claude/r4/c.html');pg.wait_for_selector('body[data-ok]');pg.wait_for_timeout(60);return cv2.imdecode(np.frombuffer(pg.screenshot(omit_background=True),np.uint8),-1)
        lav=' lav"' in h;e=np.array((245,165,185) if lav else (19,20,23))
        def plat(x):
            if x.shape[2]==3:x=np.dstack([x,np.full(x.shape[:2],255,np.uint8)])
            a=x[...,3:]/255.;x=x[...,:3]*a+e*(1-a);return cv2.resize(x.astype(np.float32),(round(w*s),round(H*s)),interpolation=cv2.INTER_AREA) if s==1 else x
        if 'VID' in h:
            A=plat(snap(h.replace('VID','#000'),1));Bb=plat(snap(h.replace('VID','#fff'),1));m=np.clip((Bb-A).mean(2)/255,0,1);cv2.imwrite(f't/{n}.png',A);cv2.imwrite(f't/{n}_m.png',m*255)
        else:cv2.imwrite(f't/{n}.jpg',plat(snap(h,1)),[1,95])
    b.close()
# corde Fill et carte Fill
