# cartes de la grande table (reel bilan 2026)
import re,sys,cv2,numpy as np,os
from playwright.sync_api import sync_playwright
S='/home/claude/repos/site/';PH=S+'p/';PR=S+'projets/'
src=open('/home/claude/bilan/v5/cards.py').read()
CSS=re.search(r"CSS='''(.*?)'''",src,re.S).group(1);FIT=re.search(r"FIT='''(.*?)'''",src,re.S).group(1)
sv=open(S+'favicon.svg').read();MONO='<svg class="mono" viewBox="103 59 94 182" xmlns="http://www.w3.org/2000/svg"><rect x="105" y="61" width="90" height="177" fill="none" stroke="#F7F4EC" stroke-width="4"/>'+re.search(r'<polygon.*?/>',sv).group(0)+'</svg>'
def html(w,inner,title='',sub='',tab='',cls='',t=33):
    lab=f'<div class="lab" style="--t:{t}"><b>{title}</b>'+(f'<span>{sub}</span>' if sub else '')+'</div>' if title else ''
    tb=f'<div class="tab">{MONO if tab=="mono" else tab}</div>' if tab else ''
    return f'<!doctype html><meta charset=utf-8><style>{CSS}</style><div class="c {cls}" style="--w:{w}"><div class="in"><div class="w">{inner}</div>{tb}{lab}</div></div>{FIT}'
def img(f,pos='50% 50%',z=1): assert os.path.exists(f),f; return f'<img src="{f}" style="object-position:{pos};transform:scale({z});transform-origin:{pos}">'
C={}
def add(n,w,*a,**k): C[n]=(w,html(w,*a,**k))
add('h1',760,img(PH+'la-fouine-3.jpg','45% 30%'),'2026','l’année du studio','mono','rare',t=62)
add('h2',760,img(PH+'rimk-1.jpg','45% 20%'),'29 artistes','photographiés en 2026','Photographie','rare',t=40)
for i,(f,t,p) in enumerate([('gael-faye-1','Gaël Faye','50% 30%'),('danakil-4','Danakil','50% 50%'),('franglish-1','Franglish','50% 40%'),('fatal-bazooka-1','Fatal Bazooka','50% 30%'),('genezio-3','Genezio','50% 30%'),('matmatah-4','Matmatah','50% 40%'),('bekar-3','Bekar','50% 30%'),('axel-bauer-2','Axel Bauer','50% 30%'),('mentissa-4','Mentissa','50% 30%'),('starfish-3','Starfish','50% 40%'),('ramoneurs-2','Ramoneurs','50% 30%'),('aupinard-3','Aupinard','50% 40%')]):
    add(f'a{i+1}',480,img(PH+f+'.jpg',p),t,tab='Concert')
add('h4',760,img(PR+'atrium/img/bache-g.webp','50% 50%'),'3 saisons','culturelles, brochures<br>et déclinaisons','Culture','rare',t=40)
for n,f,t,s,p in [('k1','mjc-la-marelle/img/carte.webp','La Marelle','Brochure de saison','50% 40%'),('k2','la-soute/img/carte.webp','La Soute','Programme de saison','50% 30%'),('k3','la-soute/img/affiche.webp','Louve Majeure','Affiche','4% 30%'),('k4','la-soute/img/bracelets.webp','La Soute','Bracelets','40% 50%'),('k5','la-soute/img/hall.webp','La Soute','Hall','50% 30%'),('k6','atrium/img/carte.webp','Atrium','Brochure de saison','50% 40%'),('k7','la-petite-scene/img/carte.webp','La Petite Scène','Programme','50% 40%'),('k8','la-soute/img/hublot.webp','La Soute','Identité','50% 50%')]:
    add(n,480,img(PR+f,p),t,s,'Culture')
add('h3',760,'<div style="position:absolute;inset:0;background:#13153E"></div>','9 sites','de la page vitrine<br>au site de saison','Sites','rare',t=40)
for n,f,t,s,p in [('s1','la-soute/img/tel-reserver.webp','La Soute','Billetterie','0% 0'),('s2','gros-temps/img/carte.webp','Gros Temps','Auberge','50% 40%'),('s3','la-soute/img/tel-concert.webp','La Soute','Concert','3% 20%'),('s4','gros-temps/img/vitre.webp','Gros Temps','Chambres','50% 40%'),('s5','la-soute/img/site-cover.webp','La Soute','Site de saison','75% 50%'),('s6','fill/img/carte.webp','Fill','Site','50% 40%'),('s7','gros-temps/img/lire.webp','Gros Temps','Le soir','50% 50%')]:
    add(n,480,img(PR+f,p),t,s,'Sites')
add('h5',760,'<div style="position:absolute;inset:0;background:#F4F1EA"></div>','3 outils','gestion d’atelier, budget,<br>espace client','Outils','rare',t=40)
for n,f,t,s,p in [('o1','flouz/img/carte.webp','Flouz','Suivi de budget','50% 40%'),('o2','plateforme-interne/img/avec.webp','Pli','Relance','50% 30%'),('o3','kerlaouen/img/carte.webp','Kerlaouen','Prêt de combinaisons','50% 40%'),('o4','kerlaouen/img/avant.webp','Avant','Le cahier','50% 40%'),('o5','plateforme-interne/img/avant.webp','Avant','Les relances','50% 40%'),('o6','flouz/img/icone.webp','Flouz','Application','50% 50%'),('o7','kerlaouen/img/numero.webp','Kerlaouen','Numéro 42','50% 50%')]:
    add(n,480,img(PR+f,p),t,s,'Outils')
add('h6',760,img(PR+'fill/img/supports.webp','50% 45%'),'Fill est lancé','la communication des communes<br>et des entreprises, au mois','Fill','lav',t=40)
for n,f,t,p in [('f1','fill/img/tel-espace.webp','Fill','0% 60%'),('f2','fill/img/corde.webp','Fill','50% 40%'),('f3','fill/img/tel-accueil.webp','Fill','0% 0')]: add(n,480,img(PR+f,p),t,'',{'f1':'À valider','f2':'Affiche','f3':'Accueil'}[n],'lav')
for i,c in enumerate(['#101B4D','#15358C','#1455A8','#0F78B8','#1597BD','#2FB3BE','#7CCBC6']): add(f'g{i+1}',480,f'<div style="position:absolute;inset:0;background:{c}"></div>',tab=str(i+1))
# 8 projets : recto repris de la page validee du carrousel
SOUS={'mp':('Photo','#171413','#F3E9DA'),'mc':('Saisons','#EE6A55','#171413'),'ms':('Sites','#1B1F63','#F3E9DA'),'mo':('Outils','#F5C945','#171413'),'mf':('Fill','#B9A6F5','#171413'),'mg':('Graphisme','#0E6E78','#F3E9DA')}
TAIL={'mp':(11.5,15.9),'mc':(11.5,15.9),'ms':(11.5,15.9),'mo':(11.5,15.9),'mf':(11.5,9.3),'mg':(11.5,9.3)}
if __name__=='__main__':
    O='/home/claude/bilan/v6/t7';os.makedirs(O,exist_ok=True);only=sys.argv[1:]
    CO='.c.rare .in{background:#171413!important}body{margin:0!important}'
    MA=CO+'.w{background:#0f0!important}.w>*{visibility:hidden}.in,.lab,.tab{background:#000!important;color:#000!important}.tab *{visibility:hidden}.c{background:#000!important}.c.rare{background:#f00!important}'
    os.chdir('/home/claude/bilan/v5')
    with sync_playwright() as p:
        b=p.chromium.launch();pg=b.new_page(device_scale_factor=1.25)
        for n,(w,h) in C.items():
            if only and n not in only: continue
            open('c.html','w').write(h);pg.set_viewport_size({'width':w,'height':round(w*489/313)});pg.goto('file:///home/claude/bilan/v5/c.html');pg.wait_for_selector('body[data-ok]');pg.wait_for_load_state('load');pg.wait_for_timeout(150)
            shot=lambda:cv2.imdecode(np.frombuffer(pg.screenshot(omit_background=True),np.uint8),-1).astype(np.float32)
            pg.add_style_tag(content=CO);pg.wait_for_timeout(50);c=shot();pg.add_style_tag(content=MA);pg.wait_for_timeout(50);m=shot()
            a=c[...,3:]/255;e=(245,165,185) if n[0]=='f' or n=='h6' else (19,20,23)
            cv2.imwrite(f'{O}/{n}.png',c[...,:3]*a+np.array(e)*(1-a));mm=m[...,:3]
            if n[0]=='h' and n!='h6': mm=mm*a+np.array([0,0,255.])*(1-a)
            cv2.imwrite(f'{O}/{n}_m.png',mm)
        for n,(t,bg,fg) in SOUS.items():
            W,H=TAIL[n];k=100;pg.set_viewport_size({'width':int(W*k),'height':int(H*k)})
            pg.set_content(f"<style>@font-face{{font-family:B;font-weight:200 800;src:url(file:///home/claude/bilan/v5/br.woff2)}}body{{margin:0;background:{bg};color:{fg}}}b{{position:absolute;left:{.55*k}px;top:{.30*k}px;font:800 {2.05*k}px/1 B;letter-spacing:-.055em}}</style><b>{t}</b>")
            open('m.html','w').write(pg.content());pg.goto('file:///home/claude/bilan/v5/m.html');pg.wait_for_timeout(250);pg.screenshot(path=f'{O}/{n}.png');cv2.imwrite(f'{O}/{n}_m.png',np.zeros((8,8,3),np.uint8))
        b.close()
    v=cv2.imread('/home/claude/repos/fill/assets/reseaux/studio/2026-12-30-studio-bilan-2026/p07b.jpg');s=1080/600
    x0,y0,x1,y1=int((1325-1200)*s),int(189*s),int((1653-1200)*s),int(703*s);h7=cv2.resize(v[y0:y1,x0:x1],(950,1484),interpolation=cv2.INTER_CUBIC);cv2.imwrite(f'{O}/h7.png',h7)
    m=cv2.imread(f'{O}/h2_m.png');cv2.imwrite(f'{O}/h7_m.png',cv2.resize(m,(950,1484)))
