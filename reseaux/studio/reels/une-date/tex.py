# Faces du film « Une date » : La Petite Scène, douze dates, cinq visuels chacune (offre publique : affiche, publication, story, bannière du site, visuel pour écran)
import cv2,sys,os
from playwright.sync_api import sync_playwright
A='file:///home/claude/film/a/'
V,B_,Y,K,R_='#062F2B','#A9D9F0','#F9BE3C','#F6EAD2','#E2322B';NO='#1f1b19'
CSS=f"@font-face{{font-family:T;src:url({A}sansita-latin-900-normal.woff2)}}@font-face{{font-family:B;font-weight:200 800;src:url(br.woff2)}}@font-face{{font-family:I;font-weight:100 900;src:url(it.woff2)}}@font-face{{font-family:S;font-weight:600;src:url({A}instrument-sans-latin-600-normal.woff2)}}*{{margin:0;box-sizing:border-box}}body{{background:#000}}.k{{position:relative;overflow:hidden}}.k>*{{position:absolute}}img{{display:block}}.t{{font-family:T;line-height:.9;letter-spacing:-.012em;white-space:nowrap}}"
C={}
def add(n,w,h,bg,body):C[n]=(w,h,f'<!doctype html><meta charset=utf-8><style>{CSS}</style><div class=k style="width:{w}px;height:{h}px;background:{bg}">{body}</div>')
im=lambda f,x,y,h,s='':f'<img src="{A}{f}.png" style="left:{x}px;top:{y}px;height:{h}px;{s}">'
t=lambda s,x,y,c,f:f'<div class=t style="left:{x}px;top:{y}px;color:{c};font-size:{f}px">{s}</div>'
s=lambda q,x,y,c,f:f'<div style="left:{x}px;top:{y}px;color:{c};font:600 {f}px/1.3 S;white-space:nowrap">{q}</div>'
# douze spectacles : l'objet (détouré) ou le haut de l'affiche (même fond), puis le texte
D=[('Les Marées<br>basses','Samedi<br>26 septembre 2026',1,('o','canot',900/859)),('Petit Phare','Mercredi<br>14 octobre 2026',0,('c','af2',860)),('Dernier car<br>pour Kerlaouen','Samedi<br>7 novembre 2026',1,('o','car',1000/766)),('Oust,<br>le loup !','Mercredi<br>25 novembre 2026',0,('o','loup',900/1831)),('Le Bal<br>des moufles','Samedi<br>19 décembre 2026',0,('c','af5',730)),('Madame<br>Personne','Samedi<br>23 janvier 2027',1,('o','mad',800/1190)),('Carton','Mercredi<br>10 février 2027',0,('c','af7',800)),('La Part<br>du sel','Samedi<br>27 février 2027',1,('p','b2',0)),('Vous<br>êtes ici','Samedi<br>20 mars 2027',1,('p','b1',0)),('Graine<br>de géant','Mercredi<br>7 avril 2027',0,('p','b3',0)),('Le Discours<br>du témoin','Samedi<br>24 avril 2027',1,('p','b4',0)),('Pluie d’été','Samedi<br>22 mai 2027',0,('o','petite',560/940))]
def heure(x,y,a,e=1.):
    c=K if a else V
    return t('20' if a else '15',x,y,c,150*e)+(im('grande',x+184*e,y-40*e,162*e)+t('30',x+206*e,y-28*e,c,58*e) if a else im('petite',x+168*e,y+40*e,98*e))
def visuel(i,x,y,w,h,ph=1.):  # l'image du spectacle, tenue dans un cadre
    k,f,r=D[i][3]
    if k=='o':
        hh=min(h,w/r);return im(f,x+(w-hh*r)/2,y+h-hh,hh)
    if k=='c':
        z=min(w/1000,h/r);return f'<div style="left:{x+(w-1000*z)/2}px;top:{y+h-r*z}px;width:{1000*z}px;height:{r*z}px;background:url({A}{f}.jpg) 0 0/{1000*z}px auto"></div>'
    return f'<div style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:url({A}{f}.jpg) 50% 45%/cover"></div>'
def tit(i,x,y,w,f):
    n,d,a,_=D[i];q=max(len(l) for l in n.split('<br>'));return t(n,x,y,K if a else V,min(f,w/(q*.50)))
for i,(n,d,a,ob) in enumerate(D):
    bg=V if a else B_;c=K if a else V;pl=ob[0]=='p';two='<br>' in n
    # bannière du site, visuel pour écran
    add(f'ba{i}',1600,560,bg,(visuel(i,0,0,600,560) if pl else visuel(i,50,20,520,540 if ob[1] in('loup','mad','petite') or ob[0]=='c' else 500))+tit(i,690,70,820,132)+heure(690,372,a,.92)+s(d+'<br>La Petite Scène',1000,382,c,34))
    add(f'ec{i}',1600,900,bg,(visuel(i,0,0,700,900) if pl else visuel(i,40,60,640,840 if ob[1] in('loup','mad','petite') or ob[0]=='c' else 720))+tit(i,790,110,740,170)+heure(790,560,a,1.35)+s(d,1200,590,c,44))
    # affiche, publication, story : celles qui existent servent telles quelles
    if i in(7,9,10,11):
        add(f'af{i+20}',1000,1414,bg,(visuel(i,0,0,1000,760) if pl else visuel(i,250,60,500,720))+tit(i,54,800,880,170)+heure(540,1130,a,1.15)+s(d+('<br>Théâtre, dès 14 ans' if a else '<br>Jeune public, dès 5 ans'),58,1130,c,34)+s('La Petite Scène',58,1310,c,30))
    if i>5:
        add(f'pu{i+20}',720,900,bg,tit(i,40,44,640,130)+heure(40,326,a,.72)+s(d,330,338,c,28)+(visuel(i,0,480,720,420) if pl else visuel(i,120,440,480,460)))
        add(f'st{i+20}',720,1280,bg,(visuel(i,0,0,720,600) if pl else visuel(i,110,120,500,480))+tit(i,44,640,632,124)+heure(44,930,a,.95)+s(d,380,950,c,30)+s('La Petite Scène',46,1120,c,26))
# cartes du studio
AS=489/313
def carte(n,body,w=1080):add(n,w,round(w*AS),NO,body)
b=lambda q,x,y,f,ls='-.05em',lh='.9',c='#F3E9DA':f'<div style="left:{x}px;top:{y}px;font:800 {f}px/{lh} B;letter-spacing:{ls};color:{c};white-space:nowrap">{q}</div>'
bas=lambda q,x,y,f,c='#F3E9DA':f'<div style="left:{x}px;bottom:{y}px;font:700 {f}px/1.02 B;letter-spacing:-.045em;color:{c};white-space:nowrap">{q}</div>'
carte('ouv',b('Une<br>date.',76,92,392,'-.06em','.86')+bas('Mercredi 25 novembre,<br>15 heures',84,92,84))
carte('n5',f'<div style="left:46px;bottom:330px;font:800 900px/.74 B;letter-spacing:-.075em;color:#F3E9DA">5</div>'+bas('visuels pour<br>une seule date',78,88,104))
carte('n60',f'<div style="left:50px;bottom:330px;font:800 780px/.74 B;letter-spacing:-.075em;color:#F3E9DA">60</div>'+bas('pour douze dates,<br>avant l’ouverture',78,88,104))
carte('qui',b('Qui<br>les fait,<br>chez<br>vous ?',76,84,250,'-.055em','1'))
MO=['26<br>sept.','14<br>oct.','7<br>nov.','25<br>nov.','19<br>déc.','23<br>janv.','10<br>févr.','27<br>févr.','20<br>mars','7<br>avril','24<br>avril','22<br>mai']
for i,m in enumerate(MO):
    j,q=m.split('<br>');carte(f'da{i}',b(j,70,110,520,'-.07em','.8')+bas(q,80,92,200))
carte('fin',b('On conçoit<br>la saison,<br>et chacune<br>de ses dates.',76,96,164,'-.05em','.98')+bas('Studio ES',80,176,150)+f'<div style="left:84px;bottom:92px;font:500 56px/1 I;color:#B9A6F5">studioes.fr</div>')
for n,l in(('l_aff','Affiche'),('l_pub','Publication'),('l_sto','Story'),('l_ban','Bannière du site'),('l_ecr','Écran du hall')):pass
only=sys.argv[1:]
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page()
    for n,(w,h,x) in C.items():
        if only and n not in only:continue
        open('dom/_.html','w').write(x);pg.set_viewport_size({'width':w,'height':h});pg.goto('file:///home/claude/film/dom/_.html');pg.evaluate('document.fonts.ready');pg.wait_for_timeout(200);pg.screenshot(path=f't/{n}.png')
print(len(C))
