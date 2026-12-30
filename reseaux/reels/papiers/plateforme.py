"""Réel 2 : « Laquelle est la bonne ? ». Huit versions de la même affiche, puis une seule : l'espace client, sans un mot de jargon."""
from outils_reel import *
P=O.Presse().__enter__()
JA='#FFD98A';CREM='#FBF6EC';BLE='#1C2FD0';JAU='#FFD21F'
def pose_tx(n,a):a=np.ascontiguousarray(a);TX[n]=a;st(n,a);cv2.imwrite(os.environ.get('CACHE','/tmp/w/tx/')+n+'.png',a)
A0=cv2.resize(cv2.imread(SITE+'lz-affiche.webp'),None,fx=1.6,fy=1.6,interpolation=cv2.INTER_CUBIC);RA=1075/760
# les versions : mêmes formes, couleurs qui changent d'un essai à l'autre
BGR=lambda h:np.array([int(h[i:i+2],16) for i in(5,3,1)],'f4')
def teinte(a,c1,c2):
    """le bleu devient c1, le jaune devient c2 (None : inchangé)"""
    x=a.astype('f4');o=x.copy()
    for s,d in (('#1C2FD0',c1),('#FFD21F',c2)):
        if d is None:continue
        k=np.clip(1.45-np.linalg.norm(x-BGR(s),axis=2)/105,0,1)[...,None];o=o*(1-k)+(BGR(d)+(x-BGR(s))*.35)*k
    return np.clip(o,0,255).astype('u1')
VAR=[('#E2412A','#F4B8BE'),('#12382C',None),('#1D1A20','#FF8A6B'),(None,'#FBF6EC'),'g',('#4B35B8','#C9BBFF'),('#C2412E','#EFE3CC')]
pose_tx('a0',A0)
for i,v in enumerate(VAR):pose_tx(f'a{i+1}',cv2.cvtColor(cv2.cvtColor(A0,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR) if v=='g' else teinte(A0,*v))
TG={}
def tag(n,t,fond=CREM,k=N,fs=64,f='It',w=600):
    open('/tmp/_t.html','w').write(f'<meta charset="utf-8"><style>{PP.CSS}</style><span id=a style="font:{w} {fs}px/1 {f};letter-spacing:-.03em;white-space:nowrap">{t}</span>');g=P.b.new_page();g.goto('file:///tmp/_t.html');g.evaluate(f"document.fonts.load('{w} {fs}px {f}').then(()=>1)");g.wait_for_timeout(150);L_=g.evaluate("document.getElementById('a').getBoundingClientRect().width");g.close()
    W=int(L_+64);tx(P,n,f'<div class="x" style="left:32px;top:{26 if f=="It" else 24}px;font:{w} {fs}px/1 {f};letter-spacing:-.03em;color:{k}">{t}</div>',W,int(fs*1.75),fond=fond);TG[n]=(W/104,fs*1.75/104)
NOM=['affiche_v2.pdf','affiche.pdf','affiche_finale.pdf','affiche_finale_2.pdf','affiche_OK.pdf','affiche_finale_OK.pdf','affiche_VRAIE_finale.pdf','affiche_OK_bis.pdf']
for i,n in enumerate(NOM):tag(f't{i}',n)
def ent(n,a,b,fond=CR,k=N,s=136,s2=90):tx(P,n,f'<h1 class="x" style="left:50px;top:34px;font-size:{s}px;line-height:.92;letter-spacing:-.055em;color:{k}">{a}</h1><i class="x" style="left:58px;top:{34+s*.985:.0f}px;font-size:{s2}px;line-height:1.05;color:{k}">{b}</i>',900,310,fond=fond)
tx(P,'hook',f'<h1 class="x" style="left:52px;top:48px;font-size:176px;line-height:.9;letter-spacing:-.055em">Laquelle</h1><i class="x" style="left:62px;top:212px;font-size:134px;line-height:1.05">est la bonne{NB}?</i>',900,410,fond=CR)
ent('e1','Avec Fill','une seule version');ent('e2','Vous voyez','où ça en est');ent('e3','Vous retrouvez','tous vos fichiers',s=126);ent('e4','Votre équipe','y a accès aussi')
tx(P,'bon',SVG(coche(48,96,1.3,'#1D1A20',17),620,180)+'<div class="x" style="left:172px;top:42px;font:800 92px/1 Br;letter-spacing:-.05em;color:#1D1A20">La bonne</div>',600,180,fond=CO)
# ---------- le téléphone : trois demandes, l'état de la première change
DM=[('lz-affiche','Affiche','Fête du port'),('lz-horaires','Publication','Horaires d’été'),('lz-lettre','Lettre','Juillet')]
ET=[[('On la dessine',JA),('C’est publié',LA),('On l’écrit',JA)],[('À relire',CO),('C’est publié',LA),('On l’écrit',JA)],[('C’est publié',LA),('C’est publié',LA),('On l’écrit',JA)]]
def ecran(n,E):
    h=SVG(logo(40,118,.17,N),600,1298)+T(40,236,'Vos demandes',62,N,'Br',800,-.045)
    for i,((f,a,b),(e,c)) in enumerate(zip(DM,E)):
        y=342+i*300;h+=bloc(28,y,544,276,'#FFFFFF',30)+f'<div style="position:absolute;left:52px;top:{y+24}px;width:164px;height:228px;border-radius:12px;overflow:hidden"><img src="file://{SITE}{f}.webp" style="width:164px;height:228px;object-fit:cover;object-position:50% 0"></div>'+T(240,y+26,a,38,'#7A746B','It',500)+T(240,y+74,b,46,N,'Br',800,-.04)+f'<div class="x" style="left:236px;top:{y+162}px;height:80px;padding:0 24px;border-radius:40px;background:{c};font:800 40px/76px Br;letter-spacing:-.03em;color:#1D1A20">{e}</div>'
    a=P.plat(bloc(0,0,600,1298,'#EFE9DE')+h,600,1298,z=2);return a
EC_=[ecran(i,e) for i,e in enumerate(ET)];pose_tx('ecran',EC_[0])
for n,(t,c) in (('p1',('À relire',CO)),('p2',('C’est publié',LA))):tag(n,t,c,N,74,'Br',800)
# ---------- les fichiers : six cases bien rangées
def case_f(n,lab,fond,img=None,pos='50% 0',extra=''):
    tx(P,n,(f'<img src="file://{img}" style="position:absolute;left:0;top:0;width:480px;height:420px;object-fit:cover;object-position:{pos}">' if img else bloc(0,0,480,420,fond))+extra+bloc(0,420,480,110,CREM)+B(28,438,lab,68),480,530,z=2.2,fond=fond)
case_f('k0','Logo',BLE,extra=f'<img src="file://{SITE}c-nom.webp" style="position:absolute;left:60px;top:180px;width:360px">')
case_f('k1','Affiches',JAU,SITE+'lz-affiche.webp','50% 40%')
case_f('k2','Lettres','#FFF',SITE+'lz-lettre.webp','50% 0');case_f('k3','Photos','#FFF',SITE+'lz-mardis.webp','50% 60%')
case_f('k4','Stories','#FFF',SITE+'lz-story.webp','50% 22%');case_f('k5','Site','#FFF',SITE+'lz-bandeau.webp','88% 50%')
# ---------- l'équipe : des badges
def badge(n,p,r,c,k=N):tx(P,n,bloc(0,0,640,300,CREM)+bloc(0,0,190,300,c)+f'<div class="x" style="left:0;width:190px;top:78px;text-align:center;font:800 150px/1 Br;letter-spacing:-.05em;color:{k}">{p[0]}</div>'+B(222,82,p,84)+T(226,176,r,46,'#5E5850','It',500),640,300,z=2)
badge('q0','Marion','direction',CO);badge('q1','Yannick','culture',LA);badge('q2','Hélène','animation',NO,CREM);badge('q3','Gaëlle','élue',JA)
tag('q25','Jusqu’à 25 personnes',CO,N,72,'Br',800)
tx(P,'fin',SVG(logo(60,40,.86,CREM),1300,1600)+f'<h1 class="x" style="left:92px;top:790px;font-size:150px;line-height:.95;letter-spacing:-.05em;color:{CREM}">Tout est là</h1><i class="x" style="left:100px;top:934px;font-size:140px;line-height:1;color:{CREM}">et tout est à jour</i>'+B(100,1180,f'Dès 490{NB}€ par mois',74,'#FF8A6B')+B(100,1276,'Premier mois sans engagement',74,CREM)+B(100,1410,'fill.studioes.fr',74,'#B8A4FF'),1300,1600,fond='#1D1B1E')
AUT=[('lz-lettre',(-1,1),5.4,4,-.2),('lz-mardis',(-1,2),7.2,-4,0),('lz-horaires',(-1,3),7.2,5,0),('lz-baignade',(0,3),6.4,-3,-2.7),('lz-mole',(1,3),6.4,4,-2.7),('lz-story',(-2,2),6.,3,0)]
TARD=[('lz-carre',(-1,0),7.0,-4,0),('lz-bandeau',(1,0),9.2,3,0)]
for a,*_ in AUT+TARD:
    if a not in TX:TX[a]=tximg(a,a)
P.__exit__()
D_=Damier({(-1,-1):CO,(0,-1):LA,(1,-1):NO,(-2,0):LA,(2,0):LA,(-2,1):SA,(2,1):SA,(-2,2):LA,(2,2):LA,(-2,3):NO,(2,3):NO,(-2,4):CO,(-1,4):LA,(0,4):NO,(1,4):SA,(2,4):LA,(-1,0):NO,(0,0):SA,(1,0):CO,(-1,1):LA,(0,1):CO,(1,1):NO,(-1,2):SA,(0,2):LA,(1,2):SA,(-1,3):CO,(0,3):NO,(1,3):LA})
TAB[:]=lin('#232022')
# ---------- les temps
PO_=[(-3.9,4.9,-9,.32),(3.7,6.3,7,.56),(3.9,-4.6,-6,.80),(-3.9,-6.0,7,1.02),(-1.2,9.6,-4,1.24),(1.6,-9.9,4,1.44),(-4.6,-.3,10,1.62)]
TGP=[(.3,1.5),(-.5,1.2),(-.2,-2.1),(.3,-1.6),(.3,1.6),(-.3,-1.2),(.9,-1.2)]
T1=3.05;TBN=T1+1.05;T2=5.35;E1=T2+1.50;E2=E1+1.05;T3=9.05;T4=12.35;FI=15.75;DUR=FI+4.4
KT=[T3+.38+.15*i for i in range(6)];QT=[T4+.36+.20*i for i in range(4)];Q25=T4+1.45
_e=[None]
def avant(t):
    i=0 if t<E1 else 1 if t<E2 else 2
    if i!=_e[0]:st('ecran',EC_[i]);_e[0]=i
def colle(V,n,x,y,z,a,g=0,**k):
    w,h=TG[n];feuille(V,x,y,w,h,n,a,z=z,ep=.035,cb=(0,0),r=.04,**k)
def scene(t):
    V=[];D_(V)
    for n,c,w,a,dy in AUT+(TARD if t>T4+.8 else []):x,y=case(*c);feuille(V,x,y+dy,w,w*TX[n],n,a,cb=(.01,.01))
    # les versions s'empilent, puis s'envolent
    for i,(px,py,a,t0) in enumerate(PO_):
        if t<t0:continue
        dx,dy,dz,r,b=arrive(t,t0,[150,30,-20,200,90,-90,180][i],.36,15,4);s=T1+.035*i;u=ph(t,s,.55);q=u*u*(1.6-.6*u);m=math.hypot(px,py)
        if q>=1:continue
        X=px+dx+px/m*30*q;Y=py+dy+py/m*30*q;A=a+r+[70,-60,-80,60,50,-50,80][i]*q;Z=.05+.045*i+dz+5*math.sin(math.pi*min(1,q*1.3))*(q<.77);R=rot(A);w=4.9
        feuille(V,X,Y,w,w*RA,f'a{i+1}',A,z=Z,ep=.02,rx=b*.6-30*q,cb=(.004*(-1)**i,.03),gl=.45);p=R@np.array([*TGP[i],0]);colle(V,f't{i+1}',X+p[0],Y+p[1],Z+.03,A+3*(-1)**i,rx=b*.6-30*q)
    # la bonne reste, se redresse et grandit
    q=S5(ph(t,T1+.10,.70));w=5.6+1.7*q;x=.35*(1-q);y=-3.3*(1-q)-1.75*q;a=6*(1-q)-1.2*q+(ressort(t,.05,6,3)*0);z=.40*(1-q)+.05*q+2.2*math.sin(math.pi*q);feuille(V,x,y,w,w*RA,'a0',a,z=z,ep=.035,cb=(.006,.006),gl=.5)
    v=ph(t,T1,.45)
    if v<1:p=rot(a)@np.array([.1,-2.55,0]);colle(V,'t0',x+p[0]+16*v*v,y+p[1]-5*v*v,z+.04+3*v,a-4-40*v)
    # la question, toujours au-dessus
    if t<T1+.7:
        u=ph(t,T1+.02,.55);feuille(V,-.1-4*u*u,2.85+24*u*u,8.6,8.6*410/900,'hook',-2.4+16*u,z=.62+4*u,ep=.05,cb=(.006,.01),rx=-25*u)
    if t>=T1+.42:dx,dy,dz,r,b=arrive(t,T1+.42,80,.42,17,4);feuille(V,dx,5.15+dy,9.0,3.1,'e1',-1.4+r*.5,z=.09+dz,ep=.05,rx=b*.5)
    if t>=TBN:
        g=(1-ph(t,TBN,.26))**2;s=ressort(t,TBN+.25,11,6);feuille(V,1.75,-6.3,5.9,1.77,'bon',-5-14*g,z=.20+7*g+.08*abs(s),ep=.08,r=.42,cb=(0,0),tr=lin(CO))
    # le téléphone
    x,y=case(1,1)
    if t>=T2:dx,dy,dz,r,b=arrive(t,T2,80,.42,15,4);feuille(V,x+dx,y+6.6+dy,9.0,3.1,'e2',-1.4+r*.5,z=.05+dz,ep=.05,rx=b*.5)
    if t>=T2+.12:
        dx,dy,dz,r,b=arrive(t,T2+.12,-60,.48,18,4);tel(V,x+dx,y-.95+dy,'ecran',2+r*.4,5.4,z=.05+dz)
        k=5.4/600;R=rot(2)
        for n,t0 in (('p1',E1),('p2',E2)):
            if t>=t0-.24 and not (n=='p1' and t>E2+.02):
                g=(1-ph(t,t0-.24,.24))**2;s=ressort(t,t0,10,6);w_,h_=TG[n];p=R@np.array([(236-300)*k+w_/2,(649-342-202)*k,0]);feuille(V,x+p[0]+.1,y-.95+p[1],w_,h_,n,-3-14*g,z=.80+6*g+.10*abs(s),ep=.07,r=h_/2*.99,cb=(0,0),tr=lin(CO if n=='p1' else LA))
    # les fichiers
    x,y=case(1,2)
    if t>=T3:dx,dy,dz,r,b=arrive(t,T3,80,.42,15,4);feuille(V,x+dx,y+4.9+dy,9.0,3.1,'e3',-1.4+r*.5,z=.05+dz,ep=.05,rx=b*.5)
    for i,t0 in enumerate(KT):
        if t<t0:continue
        cx,cy=i%2,i//2;dx,dy,dz,r,b=arrive(t,t0,[160,20,190,-10,210,-40][i],.42,17,5);w_=3.6;h_=w_*530/480;feuille(V,x+(cx-.5)*3.95+dx,y+1.15-cy*(h_+.32)+dy+.0,w_,h_,f'k{i}',r*1.6,z=.05+dz,ep=.05,rx=b*.6,cb=(.004,.004),r=.08)
    # l'équipe
    x,y=case(0,2)
    if t>=T4:dx,dy,dz,r,b=arrive(t,T4,80,.42,15,4);feuille(V,x+dx,y+4.9+dy,9.0,3.1,'e4',-1.4+r*.5,z=.05+dz,ep=.05,rx=b*.5)
    for i,t0 in enumerate(QT):
        if t<t0:continue
        dx,dy,dz,r,b=arrive(t,t0,[170,10,190,-10][i],.42,16,5);feuille(V,x+[-.7,.75,-.55,.6][i]+dx,y+1.35-2.45*i+dy,6.3,6.3*300/640,f'q{i}',[-3,2.5,-2,3][i]+r,z=.05+.05*i+dz,ep=.06,rx=b*.6,cb=(.004,.004),r=.22)
    if t>=Q25:g=(1-ph(t,Q25,.28))**2;s=ressort(t,Q25+.27,11,6);w_,h_=TG['q25'];feuille(V,x+.3,y-8.15,w_*1.12,h_*1.12,'q25',-3-12*g,z=.34+7*g+.07*abs(s),ep=.06,r=.1,cb=(0,0),tr=lin(CO))
    if t>=FI+.55:
        u=ph(t,FI+.55,.42);l=(1-u)**1.8;s=ressort(t,FI+.97,10,5);feuille(V,0,-CH*1.5-44*l,17.2,17.2*16/13,'fin',-1.6-7*l,z=.90+22*l+.12*abs(s),ep=.12,cb=(.004,.004),tr=lin('#1D1B1E'),gl=.6,r=.5)
    return V
def vue(c,w,dx=0,dy=0,p=0,l=0,r=0):x,y=case(*c);return (x+dx,y+dy-.045*w,w,p,l,r)
CAM=[(vue((0,0),9.8,0,.1,-4,5,2),(0,0,.05,1,-2,-.8),0.),
 (.30,1.9,vue((0,0),15.2,0,.2,13,-8,-3.2),(0,0,.02,-2,3,1.4),0.),
 (T1-.05,1.0,vue((0,0),11.0,0,.35,-9,7,1.8),(0,0,-.16,3,-3,-.7),0.),
 (T2-.28,.95,vue((1,1),11.5,0,.35,13,10,2.4),(0,0,-.06,-1.8,-2,-.5),.12),
 (E1-.45,.80,vue((1,1),8.4,-.1,2.9,-8,-6,-1.4),(0,0,-.05,2,2,.4),0.),
 (T3-.25,.95,vue((1,2),12.0,0,-.7,-12,9,-2.2),(0,0,-.12,2,-2.4,.6),.10),
 (T4-.25,.95,vue((0,2),12.0,0,-.7,12,-10,-2.4),(0,0,-.12,-2.4,2.4,.7),.10),
 (FI-.75,1.25,(0,-CH*1.5-.4,30.0,10,4,2),(0,0,-.05,-2,-1,-1),0.,.4),
 (FI+.30,1.2,(0,-CH*1.5-.4,31.4,0,0,0),(0,0,-.012,0,0,0),0.,.3),
 (FI+1.60,1.5,(0,-CH*1.5-1.0,22.5,0,0,0),(0,0,-.02,0,0,0),0.,0.)]
def cam(t):
    q=etapes(t,CAM);b=ressort(t,TBN+.25,9,7)*.12+ressort(t,E1,10,7)*.09+ressort(t,E2,10,7)*.09+ressort(t,Q25+.27,10,7)*.08+(ressort(t,FI+.97,8,6)*.25 if t>FI else 0)
    for p in PO_:b+=ressort(t,p[3]+.33,11,7)*.07
    q[1]+=b;q[5]+=b*1.4;ZC[0]=.1;LK[:]=[1.,.32,1.,1.];return q
if __name__=='__main__':film(scene,cam,DUR,moments=[p[3] for p in PO_]+[T1,T1+.42,TBN,T2,T2+.12,E1-.24,E2-.24,T3]+KT+[T4]+QT+[Q25,FI+.55],avant=avant)
