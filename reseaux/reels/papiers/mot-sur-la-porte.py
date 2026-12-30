"""Réel « Le mot scotché sur la porte » (4 février 2027). La feuille écrite à la main quitte la porte, part chez Fill, et se retourne : au dos, le message prêt pour chaque support. Cycles Kerjean : atelier imaginaire du site."""
from outils_reel import *
P=O.Presse().__enter__()
CREM='#FBF6EC';VT_='#C9F55B';NK='#121212'
POL=RAC+'/reseaux/papier/polices/';IM=RAC+'/img/'
FC=f"<style>@font-face{{font-family:BS;src:url(file://{POL}bigshoulders-900.woff2)}}@font-face{{font-family:IS;src:url(file://{POL}instrument-600.woff2)}}</style>"
# ---------- la charte de l'atelier : un vert vif, un caractère étroit, un vélo
_g=P.b.new_page();open('/tmp/_f.html','w').write(FC+'<span id="a" style="white-space:nowrap;letter-spacing:-.012em"></span>');_g.goto('file:///tmp/_f.html')
def corps(t,w,f='BS'):
    """taille de caractère pour que le texte occupe exactement la largeur w"""
    return w/_g.evaluate("async([t,f])=>{const a=document.getElementById('a');a.style.font='900 400px '+f;await document.fonts.load('900 400px '+f);await document.fonts.ready;a.textContent=t;return a.getBoundingClientRect().width/400}",[t,f])
def bs(x,y,t,fs,k=NK,ex=''):return f'<div class="x" style="left:{x}px;top:{y}px;font:900 {fs:.1f}px/1 BS;letter-spacing:-.012em;color:{k};{ex}">{t}</div>'
def is_(x,y,t,fs,k=NK,ex='',lh=1.22):return f'<div class="x" style="left:{x}px;top:{y}px;font:600 {fs}px/{lh} IS;letter-spacing:-.025em;color:{k};{ex}">{t}</div>'
def ph_(f,x,y,w,h,pos='50% 50%',r=0,sc=100):return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:{r}px;overflow:hidden;background:url(file://{IM}{f}) {pos}/{"cover" if sc==100 else str(sc)+"%"} no-repeat"></div>'
def bloc_titre(x,y,w,k=NK):
    """FERMÉ puis VENDREDI, même largeur : renvoie (html, bas)"""
    a,b=corps('FERMÉ',w),corps('VENDREDI',w);h=bs(x,y-a*.02,'FERMÉ',a,k)+bs(x,y+a*.86,'VENDREDI',b,k);return h,y+a*.86+b*.92
def camp(w,h,m,top,yp,fs,pos,bas=True):
    t,b=bloc_titre(m,top+fs*1.7,w-2*m);return bs(m,top,'CYCLES KERJEAN',fs*1.12)+t+is_(m+2,b+fs*.35,'On vous retrouve<br>samedi à 9'+NB+'h',fs*1.25)+ph_('x-velo2.jpg',0,yp,w,h-yp,pos),b+fs*3.4
def vis(n,h,w,H,z=2,fond=VT_):tx(P,n,FC+h,w,H,z=z,fond=fond)
# la story, l'affiche de la porte, la publication
h,b=camp(600,1298,44,140,760,44,'42% 78%');print('story',b);vis('story',h,600,1298)
def affiche(w,H,m,fs,yp,pos):
    t,b=bloc_titre(m,m+fs*1.45,w-2*m-130);print('affiche',b,yp)
    return bs(m,m,'CYCLES KERJEAN',fs*1.1)+t+is_(m+2,b+fs*.38,'On vous retrouve samedi à 9'+NB+'h',fs)+ph_('x-velo2.jpg',0,yp,w,H-yp,pos)
h=affiche(900,1273,48,50,662,'50% 68%');vis('affiche',h,900,1273)
a,b_=corps('FERMÉ',560),corps('VENDREDI',560)
vis('publi',ph_('x-velo2.jpg',0,0,1080,1350,'50% 100%')+bloc(48,48,664,660,VT_,34)+bs(100,92,'CYCLES KERJEAN',50)+bs(100,160,'FERMÉ',a)+bs(100,160+a*.86,'VENDREDI',b_)+is_(102,160+a*.86+b_*1.02,'Retour samedi à 9'+NB+'h',50),1080,1350,z=1.4)
# la fiche d'horaires
J=[('Mercredi 10','9'+NB+'h à 18'+NB+'h'),('Jeudi 11','9'+NB+'h à 18'+NB+'h'),('Vendredi 12','Fermé'),('Samedi 13','9'+NB+'h à 18'+NB+'h')]
h=ph_('x-velo.jpg',0,0,900,330,'50% 88%')+B(48,362,'Cycles Kerjean',78)+T(50,456,'Atelier de vélos',42,'#6A6470')
for i,(d,q) in enumerate(J):
    y=546+i*118
    if i==2:h+=bloc(30,y-10,840,118,VT_,22)+B(56,y+16,d,60)+f'<div class="x" style="right:56px;top:{y+16}px;font:800 60px/1.12 Br;letter-spacing:-.03em">{q}</div>'
    else:h+=T(56,y+20,d,50,'#4A4550')+f'<div class="x" style="right:56px;top:{y+20}px;font:500 50px/1.22 It;letter-spacing:-.02em;color:#4A4550">{q}</div>'
vis('fiche',h,900,1050,fond=CREM)
# le site, avec son bandeau
a=corps('FERMÉ VENDREDI',1012)
vis('site',bloc(0,0,1100,70,'#1D1A20')+''.join(bloc(30+i*40,25,20,20,c,10) for i,c in enumerate((CO,CREM,LA)))+bloc(0,70,1100,290,NK)+bs(44,84,'FERMÉ VENDREDI',a,VT_)+is_(47,274,'On vous retrouve samedi à 9'+NB+'h',50,CREM)+f'<img src="file://{SITE}x-actu.webp" style="position:absolute;left:0;top:360px;width:1100px">',1100,1100,z=1.7)
# les autres supports, qui se retournent tous ensemble à la fin
vis('courriel',bloc(0,0,900,120,'#1D1A20')+T(48,34,'Cycles Kerjean',46,CREM,'It',620)+T(48,166,'Objet',36,'#7A7480')+T(48,212,'Fermé vendredi, retour samedi',54,N,'It',660,-.035)+bloc(48,320,804,430,VT_,26)+bs(96,372,'FERMÉ',corps('FERMÉ',430))+bs(96,372+corps('FERMÉ',430)*.86,'VENDREDI',corps('VENDREDI',430))+T(48,800,'Bonjour,<br>l’atelier sera fermé ce vendredi.<br>On vous retrouve samedi à 9'+NB+'h.',46,'#3A3540'),900,1040,fond=CREM)
vis('sms',bloc(0,0,900,900,'#1D1B1E')+T(56,54,'Cycles Kerjean',48,'#B8A4FF','It',620)+bloc(48,150,760,420,'#37333B',46)+T(92,190,'Votre vélo est prêt.<br>Attention, nous sommes<br>fermés vendredi. Passez<br>jeudi ou samedi'+NB+'!',62,CREM,'It',600,-.03,1.42)+bloc(400,620,452,150,LA,46)+T(446,656,'Merci, à jeudi'+NB+'!',58,'#1D1A20','It',620,-.03),900,840,fond='#1D1B1E')
h=B(56,56,'Vous êtes bien',84)+B(56,146,'chez Cycles Kerjean',84);r=np.random.default_rng(4)
for i in range(29):
    v=40+210*abs(math.sin(i*.55)*math.sin(i*.23+.6))+r.uniform(0,30);h+=bloc(58+i*27.3,440-v/2,14,v,N if i<17 else '#8B7BC9',7)
h+=T(56,610,'«'+NB+'Nous sommes fermés vendredi.<br>On vous retrouve samedi à 9'+NB+'h.'+NB+'»',50,N,'It',560,-.03)
vis('repondeur',h,900,860,fond=CO)
vis('ecran',ph_('x-velo.jpg',760,0,840,900,'56% 100%',sc=190)+bs(64,60,'CYCLES KERJEAN',66)+bs(64,190,'FERMÉ',corps('FERMÉ',620))+bs(64,190+corps('FERMÉ',620)*.86,'VENDREDI',corps('VENDREDI',620))+is_(66,770,'Retour samedi à 9'+NB+'h',58),1600,900,z=1.3)
vis('comptoir',bs(60,60,'CYCLES KERJEAN',60)+bs(60,190,'ROUE',corps('ROUE',780),VT_)+bs(60,190+corps('ROUE',780)*.86,'LIBRE',corps('LIBRE',780),VT_)+is_(62,1090,'Fermé vendredi,<br>retour samedi à 9'+NB+'h',62,CREM),900,1290,fond='#1C3FD6')
_g.close()
# ---------- le mot, la porte, les messages
h=''
for y,t,s in ((110,'Fermé',370),(440,'vendredi',296),(800,'Désolé'+NB+'!',270)):h+=f'<div class="x" style="left:96px;top:{y}px;font:400 {s}px/1 Ma;color:#1E2A5A;transform:rotate(-3deg);-webkit-text-stroke:{s*.028:.1f}px #1E2A5A;letter-spacing:-.01em">{t}</div>'
tx(P,'mot',h,900,1273,fond='#FFFDF6')
GW,GH=6.2,10.2;h=f'<svg width="620" height="1020" viewBox="0 0 620 1020"><path d="M0 330L330 0H470L0 470zM0 540L540 0H580L0 580z" fill="#DDD6F8"/><path d="M620 640V800L400 1020H240z" fill="#DDD6F8"/></svg>'
h+=f'<div class="x" style="left:0;width:620px;top:775px;text-align:center;font:900 92px/1 BS;color:#FFFDF6">CYCLES KERJEAN</div><div class="x" style="left:0;width:620px;top:872px;text-align:center;font:600 44px/1.2 IS;color:#FFFDF6">9{NB}h à 18{NB}h</div>'
tx(P,'vitre',FC+h,620,1020,fond='#B9AEE6',gr=False)
tx(P,'hook','<h1 class="x" style="left:52px;top:42px;font-size:160px;line-height:.92;letter-spacing:-.055em">Le mot scotché</h1><i class="x" style="left:62px;top:196px;font-size:144px;line-height:1.05">sur la porte</i>',1150,390,fond=CR)
tx(P,'lundi','<h1 class="x" style="left:50px;top:34px;font-size:142px;line-height:.92;letter-spacing:-.055em">Et si on le disait</h1><i class="x" style="left:58px;top:174px;font-size:124px;line-height:1.05">dès lundi'+NB+'?</i>',1080,340,fond=CR)
def bulle(n,tete,l,w,h,fond,k,kt,s=84):tx(P,n,T(52,36,tete,44,kt,'It',620)+''.join(T(52,106+i*s*1.24,a,s,k,'It',640,-.035) for i,a in enumerate(l)),w,h,fond=fond)
bulle('trop','Vendredi, 9'+NB+'h'+NB+'05',['Je suis devant.','C’est fermé'+NB+'!'],760,350,CREM,'#1D1A20','#C2482A',92)
bulle('ok','Fill',['On prévient','tout le monde.'],720,340,LA,'#1D1A20','#1D1A20',90)
bulle('vu','Mardi',['Vu, merci'+NB+'!','Je passerai samedi.'],880,350,CREM,'#1D1A20','#4B35B8',92)
tx(P,'mail',bloc(0,0,900,112,'#1D1A20')+T(48,30,'Nouveau message',46,CREM,'It',600)+f'<div class="x" style="right:48px;top:30px;font:600 46px/1.22 It;letter-spacing:-.02em;color:#B8A4FF">à Fill</div>'+T(48,146,'Retour samedi à 9'+NB+'h. Merci'+NB+'!',58,N,'It',620,-.035),900,870,fond='#DDD3FB')
TG={}
def tag(n,t,w,c=NO,k=CREM):TG[n]=w;tx(P,n,f'<div class="x" style="left:0;width:{w}px;top:22px;text-align:center;font:800 66px/1 Br;letter-spacing:-.04em;color:{k}">{t}</div>',w,112,fond=c)
for a in (('g1','En story',360),('g2','Sur Google',430,CO,N),('g3','Sur le site',400),('g4','Sur la porte',450),('h1','En publication',540,CO,N),('h2','Par courriel',450),('h3','Par message',470),('h4','Au répondeur',490),('h5','À l’écran',360),('h6','Au comptoir',460)):tag(*a)
tx(P,'fin',SVG(logo(60,40,.86,CREM),1300,1600)+f'<h1 class="x" style="left:92px;top:790px;font-size:150px;line-height:.95;letter-spacing:-.05em;color:{CREM}">Un mot suffit</h1><i class="x" style="left:100px;top:938px;font-size:134px;line-height:1;color:{CREM}">Fill le dit partout</i>'+B(100,1230,'fill.studioes.fr',74,'#B8A4FF'),1300,1600,fond='#1D1B1E')
P.__exit__()
COL={(-1,-2):CO,(0,-2):SA,(1,-2):NO,(-1,-1):NO,(0,-1):CO,(1,-1):LA,(-1,0):LA,(0,0):CO,(1,0):SA,(-1,1):CO,(0,1):NO,(1,1):LA,(-1,2):SA,(0,2):LA,(1,2):CO,(-1,3):NO,(0,3):CO,(1,3):SA}
for l in range(-2,5):
    for c in (-3,-2,2,3):COL[(c,l)]=[SA,NO,CO,LA][(c+3+l*2+(l//2))%4]
for c in (-1,0,1):COL[(c,4)]=[LA,SA,NO][c+1]
D_=Damier(COL);TAB[:]=lin('#232022')
# ---------- les lieux
Y0=-CH/2;DW,DH=8.0,15.2;YD=Y0+DH/2;YV=Y0+DH-.9-GH/2;NW,NH=4.2,4.2*1273/900;NX,NY=-.05,Y0+DH-.9-.75-NH/2       # porte, vitre, mot
def cn(c,l,dx=0,dy=0):x,y=case(c,l);return x+dx,y+dy
MX_,MY_=cn(1,0,0,-1.75);MWu=8.6;MHu=MWu*870/900;PW=3.75;PH=PW*1273/900
MP=(MX_,MY_-MHu/2+.28+PH/2)                                              # la photo dans le message
SP=cn(1,1,0,.35);SW=5.0;FP=cn(0,1,0,.55);FW=7.7;WP=cn(-1,1,0,.75);WW=8.8
# ---------- les temps
T1=1.85;L0=3.75;VOL=1.0;A0=L0+VOL;TK=A0+.45
L1=6.75;L2=9.15;L3=11.5;L4=13.8;TV=L4+VOL+1.0;TL=17.75;FI=20.55;DUR=24.5
FL=.62;AV=.16                                                               # durée du retournement ; il commence un peu avant de toucher
def pose(V,t,t0,sens,x,y,w,h,f,a,z=.05,D=16,d=.46,haut=4.,**k):
    if t<t0:return
    dx,dy,dz,r,b=arrive(t,t0,sens,d,D,haut);feuille(V,x+dx,y+dy,w,h,f,a+r*.5,z=z+dz,ep=.05,rx=b*.5,**k)
def mot(V,x,y,w,a=0,z=.06,**k):feuille(V,x,y,w,w*1273/900,'mot',a,z=z,ep=.02,cb=(.012,.010),r=.02,tr=lin('#FFFDF6'),**k)
def retourne(V,t,t0,x,y,w0,f,w1,h1,a0,a1,z,ep=.03,r=.03,haut=0,em=0,h0=None):
    """la feuille écrite à la main se retourne : au dos, le visuel f"""
    q=S5(ph(t,t0,FL));A=180*q;h0=h0 or w0*1273/900;s=S5(cl((q-.15)/.7));w=w0+(w1-w0)*s;h=h0+(h1-h0)*s;zz=z+haut+(w/2+.05)*abs(math.sin(math.radians(A)))+.5*math.sin(math.pi*q)
    if q>=1:feuille(V,x,y,w1,h1,f,a1,z=z,ep=ep,r=r,cb=(.008,.008),em=em);return
    V.append(box((x,y,zz),w,h,.03,'mot',v=f,R=rot(a0+(a1-a0)*q,ry=-A),r=.02+(r-.02)*q,tr=lin('#FFFDF6'),gl=.5,gr=.3,em=em*q))
def vol(V,t,t0,p,q_,w0,w1,a0,a1,z0,z1,clair=0.,haut=3.2,sens=1):
    """la feuille voyage d'un support au suivant ; clair : part du trajet faite sous le visuel qu'elle quitte"""
    u=S5(ph(t,t0,VOL));k=cl((u-clair)/(1-clair));l=math.sin(math.pi*k)**2 if k<1 else 0;zz=(z0 if u<clair else z0+(z1-z0)*S5(k*1.6))+haut*l
    mot(V,p[0]+(q_[0]-p[0])*u,p[1]+(q_[1]-p[1])*u+sens*.8*l,w0+(w1-w0)*u,a0+(a1-a0)*u+7*sens*l,z=zz,rx=-9*l,ry=8*l*sens)
def etq(V,t,t0,x,y,n,a,sg=1,k=1.,z=.32,c=NO):
    if t<t0:return
    q=1-S5(ph(t,t0,.34));gw=TG[n]/104*k;feuille(V,x+9*q*sg,y,gw,1.08*k,n,a+10*q*sg,z=z+1.4*q,ep=.05,cb=(0,0),r=.05,tr=lin(c))
def scotch(V):
    for x,y,a in((-NW/2+.25,NH/2-.1,38),(NW/2-.25,NH/2-.1,-36)):feuille(V,NX+x,NY+y,1.7,.52,None,a,z=.275,ep=.008,r=.0,cb=(0,0),tr=lin('#E8D9A8'),gl=1.2)
RP=[('publi',(-1,-1),7.0,1350/1080,-3,'h1'),('courriel',(1,-1),7.6,1040/900,3,'h2'),('sms',(-1,0),8.0,840/900,2.5,'h3'),('repondeur',(-1,2),8.2,860/900,-3,'h4'),('ecran',(0,2),9.6,900/1600,1.5,'h5'),('comptoir',(1,2),6.6,1290/900,3,'h6')]
def scene(t):
    V=[];D_(V)
    # la porte
    V.append(box((0,CH/2,-.01),CC,CH*2,.068,None,r=.02,tr=lin(CO),gl=.42,gr=1.))
    feuille(V,0,YD,DW,DH,None,0,z=.05,ep=.16,r=.12,cb=(0,0),tr=lin(NO),gl=.7)
    V.append(box((0,YV,.212),GW,GH,.012,'vitre',r=.05,tr=lin('#B9AEE6'),gl=1.5,gr=0))
    V.append(box((0,Y0+1.75,.212),GW,1.9,.02,None,r=.08,tr=lin('#37333B'),gl=1.2,gr=.2))
    V.append(box((DW/2-.45,YV-1.6,.21),.34,4.2,.42,None,r=.16,tr=lin('#E9DFC9'),gl=1.6,gr=.1))
    feuille(V,-.1,Y0+DH+2.15,9.2,9.2*390/1150,'hook',-1.6,cb=(.012,.01))
    if t<L0:mot(V,NX,NY,NW,-1.5,z=.235)
    if t<L4+VOL-AV:scotch(V)
    if t<L2:pose(V,t,T1,-60,-.35,NY-NH/2-1.0,6.3,6.3*350/760,'trop',2,z=.42,r=.36,tr=lin(CREM),cb=(0,0))
    # le message à Fill
    x,y=case(1,0);feuille(V,x,y+4.65,9.1,9.1*340/1080,'lundi',-1.4,cb=(.012,.01));feuille(V,MX_,MY_,MWu,MHu,'mail',0,z=.06,ep=.05,r=.32,cb=(0,.004))
    if L0<=t<A0:vol(V,t,L0,(NX,NY),MP,NW,PW,-1.5,2,.235,.125,sens=1)
    if t>=A0:mot(V,*MP,PW,2,z=.125)
    pose(V,t,TK,-35,MX_+1.5,MY_-MHu/2-.15,5.9,5.9*340/720,'ok',-3,z=.34,r=.36,tr=lin(LA),cb=(0,0))
    # la story
    sx,sy=SP;zt=.05+.44*SW/4.55*2
    tel(V,sx,sy,'story' if t>=L1+VOL-AV+FL else 'noir',3,SW)
    if L1<=t<L1+VOL-AV:vol(V,t,L1,MP,SP,PW,4.3,2,3,.15,1.0,sens=1)
    elif L1<=t<L1+VOL-AV+FL:
        a=vol_fin(t,L1,MP,SP,PW,4.3);retourne(V,t,L1+VOL-AV,a[0],a[1],a[2],'story',SW*.985,SW*.985*1298/600,3,3,.93,r=.6,em=.75)
    etq(V,t,L1+VOL+.36,sx+1.3,sy-6.15,'g1',-3,1,z=1.15)
    # la fiche d'horaires
    if L2<=t<L2+VOL-AV:vol(V,t,L2,SP,FP,4.2,NW,3,-2,.055,.10,clair=.46,sens=-1)
    elif t>=L2+VOL-AV:
        a=vol_fin(t,L2,SP,FP,4.2,NW);retourne(V,t,L2+VOL-AV,a[0],a[1],a[2],'fiche',FW,FW*1050/900,-2,-2,.10)
    etq(V,t,L2+VOL+.36,FP[0]-1.6,FP[1]-FW*1050/1800-.35,'g2',2.5,-1,c=CO)
    # le site
    if L3<=t<L3+VOL-AV:vol(V,t,L3,FP,WP,NW,NW,-2,2,.055,.10,clair=.58,sens=-1)
    elif t>=L3+VOL-AV:
        a=vol_fin(t,L3,FP,WP,NW,NW);retourne(V,t,L3+VOL-AV,a[0],a[1],a[2],'site',WW,WW*1.0,2,2,.10)
    etq(V,t,L3+VOL+.36,WP[0]+1.4,WP[1]-WW*.5-.35,'g3',-3,1)
    # la porte, refaite
    if L4<=t<L4+VOL-AV:vol(V,t,L4,WP,(NX,NY),NW,NW,2,0,.055,.24,clair=.55,sens=1)
    elif t>=L4+VOL-AV:
        a=vol_fin(t,L4,WP,(NX,NY),NW,NW);retourne(V,t,L4+VOL-AV,a[0],a[1]+.0,a[2],'affiche',NW*1.18,NW*1.18*1273/900,0,0,.24)
    pose(V,t,TV,-60,-.35,NY-NH/2-1.75,6.3,6.3*350/880,'vu',-2,z=.42,r=.36,tr=lin(CREM),cb=(0,0))
    # partout à la fois
    for i,(n,c,w,k,a,g) in enumerate(RP):
        x,y=case(*c);y+=.6;t0=TL+.55+.13*i
        if t<t0:mot(V,x,y,5.2,a,z=.06)
        else:retourne(V,t,t0,x,y,5.2,n,w,w*k,a,a,.06)
        etq(V,t,t0+.5,x+(-1)**i*1.,y-w*k/2-.45,g,(-1)**i*2.5,-1 if c[0]<0 else 1,k=1.35,c=CO if n=='publi' else NO)
    if t>=FI:
        u=ph(t,FI,.50);l=(1-u)**1.8;feuille(V,0,YF-46*l,17.0,17.0*16/13,'fin',-1.5-7*l,z=1.5+20*l,ep=.12,cb=(.004,.004),tr=lin('#1D1B1E'),gl=.6,r=.5)
    return V
def vol_fin(t,t0,p,q,w0,w1):u=S5(ph(t,t0,VOL));return p[0]+(q[0]-p[0])*u,p[1]+(q[1]-p[1])*u,w0+(w1-w0)*u
st('noir',np.full((130,60,3),(28,24,26),'u1'))
YF=-CH*.5
def pt(x,y,w,p=0,l=0,r=0):return (x,y,w,p,l,r)
YH=Y0+DH-1.3
CAM=[(pt(0,YH-1.5,10.5,-3,5,-.8),(0,-.10,-.10,.8,-.8,.3),0.),
 (T1-.20,.95,pt(.1,NY-1.6,9.6,8,-6,1.2),(0,-.04,-.10,-2,1.6,-.3),0.),
 (L0-.02,1.08,pt(MX_,1.05-.6,11.0,-7,7,-1.2),(0,-.05,-.12,2,-2,.3),.10),
 (L1-.02,1.08,pt(SP[0],SP[1]-.35,11.0,9,-7,1.4),(0,0,-.12,-2.4,2,-.3),.10),
 (L2-.02,1.08,pt(FP[0],FP[1]-.7,10.2,-8,-7,-1.2),(0,0,-.12,2,2,.3),.10),
 (L3-.02,1.08,pt(WP[0],WP[1]-.8,10.8,8,7,1.4),(0,0,-.12,-2,-2,-.3),.10),
 (L4-.02,1.10,pt(.1,NY-1.2,10.6,-7,-6,-1.),(0,-.03,-.12,2,2,.3),.12),
 (TL-.10,1.50,pt(0,YF+.6,33.0,6,3,1.2),(0,0,-.5,-1.5,-1,-.4),0.),
 (FI+.55,1.7,pt(0,YF-.9,22.6,0,0,0),(0,0,-.03,0,0,0),0.,0.)]
def cam(t):
    q=etapes(t,CAM);ZC[0]=.1;LK[:]=[1.,.32,1.,1.];return q
avant=None
MOM=[T1,L0,TK,TV,FI]+[l+VOL-AV for l in(L1,L2,L3,L4)]+[l+VOL+.36 for l in(L1,L2,L3)]
if __name__=='__main__':film(scene,cam,DUR,moments=MOM)
