"""Réel : « Votre bulletin est plein de publications ». Une semaine vide, un bulletin déjà écrit : chaque article entouré se retourne et devient la publication d'un jour. Commune imaginaire (Lanvizec, l'exemple du site)."""
from outils_reel import *
import re
P=O.Presse().__enter__()
CREM='#FBF6EC';BL_,JN,RG,RS,CI='#1D2BCB','#FFD21A','#F23F2C','#FF9CC4','#AEDCF7'
IM=O.IMG
DGF=f"<style>@font-face{{font-family:DG;src:url(file://{RAC}/reseaux/papier/polices/dela.woff2)}}</style>"
def D(x,y,t,fs,k,lh=1.04,ex=''):return f'<div class="x" style="left:{x}px;top:{y}px;font:400 {fs}px/{lh} DG;letter-spacing:-.035em;color:{k};{ex}">{t}</div>'
def ph_(f,x,y,w,h,zw,dx=0,dy=0,ex=''):return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;overflow:hidden;{ex}"><img src="file://{f}" style="position:absolute;width:{zw}px;left:{dx}px;top:{dy}px"></div>'
# un violon détouré (photo sur fond blanc)
v=cv2.imread(IM+'rl-violon1.jpg');hv,wv=v.shape[:2];v=v[:,:int(wv*.53)];g=255-v.min(2);m=cv2.GaussianBlur((g>26).astype('u1')*255,(0,0),1.2);n_,lb,sst,_=cv2.connectedComponentsWithStats((m>127).astype('u1'));k_=1+np.argmax(sst[1:,4]);cc=(lb==k_).astype('u1')
ct,_=cv2.findContours(cc,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);mm=np.zeros_like(cc);cv2.drawContours(mm,ct,-1,255,-1);mm=cv2.GaussianBlur(cv2.erode(mm,np.ones((3,3),'u1')),(0,0),1);y,x=np.where(mm>127);VX=(x.min(),y.min(),x.max()+1,y.max()+1)
cv2.imwrite('/tmp/w/violon.png',np.dstack([v,mm])[VX[1]:VX[3],VX[0]:VX[2]])
# ---------- le bulletin : 1400 x 1980, une seule page
JW,JH=14.,19.8;Q=100
AR=[(60,320,610,690),(730,320,610,450),(730,830,610,650),(60,1070,610,400),(730,1540,610,380)]     # articles, dans l'ordre des jours
def par(x,y,L_,fs=31):return ''.join(T(x,y+i*fs*1.32,l,fs,'#23202A','It',480,-.02) for i,l in enumerate(L_))
def croises(x,y,c=46):
    G=['..#....#.','....#....','#..#..#..','...#....#','.#....#..','....#....'];return bloc(x-3,y-3,9*c+3,6*c+3,'#CFC4AE',5)+''.join(bloc(x+i*c,y+j*c,c-3,c-3,BL_ if q=='#' else '#FFFDF6',4) for j,l in enumerate(G) for i,q in enumerate(l))
pg=DGF+bloc(0,0,1400,262,BL_)+D(54,72,'Le bulletin',171,JN,1)+T(62,30,'Lanvizec, hiver 2027',36,CREM,'It',600)
a=AR[0];pg+=ph_(IM+'sa-chaises.jpg',a[0],a[1],610,300,760,-75,-560)+D(a[0],a[1]+318,'La salle rouvre',73,BL_)+par(a[0],a[1]+418,['Après les travaux, l’entrée est de','plain-pied et le chauffage est neuf.','On vous attend samedi 20 février','à 15'+NB+'h pour la visite. Le café est offert.'],33)
a=AR[1];pg+=D(a[0],a[1],'On répare<br>les vélos',88,RG)+par(a[0],a[1]+206,['Un frein qui grince, une roue voilée'+NB+'?','Samedi 13 février à 10'+NB+'h, venez avec','votre vélo'+NB+': on le remet en état ensemble.','Les outils sont sur place','et l’atelier est gratuit.'],33)
a=AR[2];pg+=ph_(IM+'x-carottes.jpg',a[0],a[1],610,300,700,-90,-90)+D(a[0],a[1]+318,'6 km du champ<br>à l’assiette',69,BL_)+par(a[0],a[1]+478,['Les légumes de la cantine poussent','à côté du bourg. En ce moment,','des carottes.'],33)
a=AR[3];pg+=D(a[0],a[1],'Nouveaux<br>horaires',84,RG)+par(a[0],a[1]+196,['À partir du 1er mars, la mairie vous','accueille de 8'+NB+'h'+NB+'30 à 12'+NB+'h et de 13'+NB+'h'+NB+'30','à 17'+NB+'h'+NB+'30, du lundi au vendredi.'],33)
a=AR[4];pg+=D(a[0],a[1],'Un violon<br>à la chapelle',76,BL_)+par(a[0],a[1]+180,['Vendredi 26 février à 20'+NB+'h'+NB+'30,','une heure de musique au chaud.','Entrée libre.'],33)
pg+=D(60,1540,'Mots croisés',46,BL_)+croises(60,1616,52)
JOUR_Z=1.7;JB=P.plat(bloc(0,0,1400,1980,'#FBF5E6')+pg,1400,1980,z=JOUR_Z)
JB=np.clip(JB.astype('f4')*(1+.012*PP.bruit(JB.shape[0],JB.shape[1],1.5,4)[...,None]),0,255).astype('u1')
# le trait de feutre autour de chaque article
MG=34
def boucle(x,y,w,h,g):
    r=np.random.default_rng(g);p=r.uniform(0,6,3);Q_=[];n=90;cx,cy=x+w/2,y+h/2;rx,ry=w/2+MG,h/2+MG
    for i in range(n+1):
        t=i/n*1.07;a_=-2.2+t*2*math.pi;c,s=math.cos(a_),math.sin(a_);e=2/5.;m_=1+.008*math.sin(2*a_+p[0])+.006*math.sin(3*a_+p[1])+.034*(t-.5);Q_.append((cx+rx*m_*math.copysign(abs(c)**e,c),cy+ry*m_*math.copysign(abs(s)**e,s)))
    return 'M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in Q_)
BOU=[]
for i,a in enumerate(AR):
    al=P.plat(SVG(f'<path d="{boucle(*a,i+3)}" {trait(CO,17)}/>',1400,1980),1400,1980,True,z=JOUR_Z)[...,3].astype('f4')/255;BOU.append(al)
Hj,Wj=JB.shape[:2];COb=np.array([0x6B,0x8A,0xFF],'f4')*.96
def cerne(base,i,u):
    """le feutre de l'article i, tracé jusqu'à u (0 à 1)"""
    if u<=0:return base
    al=BOU[i];a=AR[i];s=JOUR_Z;x0,y0,x1,y1=[int(q*s) for q in (max(0,a[0]-50),a[1]-50,min(1400,a[0]+a[2]+50),min(1980,a[1]+a[3]+50))];z=al[y0:y1,x0:x1]
    if u<1:
        Y,X=np.mgrid[y0:y1,x0:x1].astype('f4');w,h=a[2]/2+MG,a[3]/2+MG;an=np.arctan2((Y/s-a[1]-a[3]/2)/h,(X/s-a[0]-a[2]/2)/w);z=z*(((an+2.2)%(2*math.pi))/(2*math.pi)<u)
    o=base.copy();z=z[...,None];o[y0:y1,x0:x1]=(o[y0:y1,x0:x1]*(1-z)+COb*z).astype('u1');return o
JP=[JB]
for i in range(5):JP.append(cerne(JP[-1],i,1))
TX['jour']=JB;st('jour',JB)
for i,a in enumerate(AR):                                                   # la copie de l'article, prête à se retourner
    s=JOUR_Z;x0,y0,x1,y1=[int(q*s) for q in (a[0]-44,a[1]-44,a[0]+a[2]+44,a[1]+a[3]+44)];st(f'art{i}',JP[i+1][max(0,y0):y1,max(0,x0):x1])
# ---------- les cinq publications, à la charte de la commune
LAN=lambda x,y,k,fs=40:D(x,y,'Lanvizec',fs,k)
tx(P,'v0',DGF+LAN(64,56,CREM)+D(60,140,'La salle<br>rouvre',196,JN,.98)+ph_(IM+'sa-chaises.jpg',0,570,1080,560,1300,-110,-900)+bloc(0,1130,1080,220,JN)+D(64,1166,'Samedi 20 février, 15'+NB+'h',56,RG)+T(66,1248,'Entrée de plain-pied, chauffage neuf',42,BL_,'It',640),1080,1350,z=1.3,fond=BL_)
tx(P,'v1',DGF+LAN(64,70,BL_,44)+D(60,180,'Samedi,<br>on répare<br>les vélos',172,BL_,1.0)+ph_(IM+'x-velo2.jpg',0,760,1080,900,1080,0,-420)+bloc(0,1660,1080,260,RG)+D(64,1700,'10'+NB+'h',120,CREM,1)+T(420,1706,'Atelier gratuit,',52,CREM,'It',640)+T(420,1772,'venez avec le vôtre',52,CREM,'It',640),1080,1920,z=1.1,fond=RS)
tx(P,'v2',DGF+bloc(0,0,1200,78,'#1D1A20')+''.join(bloc(32+i*42,28,22,22,c,11) for i,c in enumerate((CO,CREM,LA)))+bloc(0,78,1200,110,CREM)+LAN(52,108,BL_,42)+''.join(T(x,112,t,32,BL_,'It',620) for x,t in ((560,'Agenda'),(740,'Démarches'),(972,'Actualités')))
 +ph_(IM+'x-carottes.jpg',0,188,1200,700,1200,0,-60)+D(52,240,'6 km',178,BL_,1)+D(56,452,'du champ<br>à l’assiette',62,BL_)+bloc(56,640,330,88,BL_,20)+T(92,660,'Lire l’article',40,CREM,'It',640),1200,888,z=1.3,fond=JN)
tx(P,'v3',DGF+LAN(64,58,CREM)+D(60,140,'Nouveaux<br>horaires',146,CREM,1)+bloc(48,470,984,640,CREM,34)+T(100,506,'Le matin',46,RG,'It',640)+D(96,566,'8 h 30 à 12 h',98,BL_,1)+T(100,760,'L’après-midi',46,RG,'It',640)+D(96,820,'13 h 30 à 17 h 30',80,BL_,1)+T(100,992,'du lundi au vendredi, dès le 1er mars',44,'#23202A','It',560)+bloc(48,1150,430,120,BL_,26)+T(104,1180,'À garder',46,CREM,'It',640),1080,1320,z=1.3,fond=RG)
tx(P,'v4',DGF+LAN(60,52,BL_)+D(56,136,'Un violon<br>à la chapelle',113,BL_,1.04)+f'<img src="file:///tmp/w/violon.png" style="position:absolute;height:1010px;left:330px;top:250px;transform:rotate(62deg)">'+bloc(0,1180,1000,234,RG)+D(60,1212,'Vendredi 26 février',62,CREM)+T(62,1304,'20'+NB+'h'+NB+'30, entrée libre',50,CREM,'It',640),1000,1414,z=1.3,fond=CI)
RT=[TX[f'v{i}'].shape[0]/TX[f'v{i}'].shape[1] for i in range(5)]
JRS=['Lundi','Mardi','Mercredi','Jeudi','Vendredi'];OU=['en publication','en story','sur le site','par courriel','en affiche']
def eti(n,t,s=66):
    """étiquette noire, à la largeur du texte"""
    g=P.b.new_page();open('/tmp/_e.html','w').write(f'<meta charset="utf-8"><style>{PP.CSS}</style><span id="a" style="font:800 {s}px/1 Br;letter-spacing:-.04em;white-space:nowrap">{re.sub("<[^>]+>","",t)}</span>');g.goto('file:///tmp/_e.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(120);w=int(g.evaluate("document.getElementById('a').getBoundingClientRect().width"))+84;g.close()
    tx(P,n,f'<div class="x" style="left:42px;top:{s*.36:.0f}px;font:800 {s}px/1 Br;letter-spacing:-.04em;color:{CREM}">{t}</div>',w,int(s*1.72),z=2,fond=NO);return w/104,s*1.72/104

ET=[eti(f't{i}',f'<span style="color:{LA}">{j},</span> {o}') for i,(j,o) in enumerate(zip(JRS,OU))]
EB=[eti(f'b{i}',o[0].upper()+o[1:],84) for i,o in enumerate(OU)]
# ---------- la semaine : cinq cases du damier
CS=[((1,0),SA,N,'#D9CEBC'),((0,1),NO,CREM,'#302C30'),((1,1),CO,N,'#F27B5B'),((0,2),SA,N,'#D9CEBC'),((1,2),LA,N,'#A893F2')]
for i,(c,f,k,b) in enumerate(CS):tx(P,f'c{i}',bloc(240,330,580,800,b,14)+f'<h1 class="x" style="left:70px;top:58px;font-size:176px;line-height:1;letter-spacing:-.055em;color:{k}">{JRS[i]}</h1>',1060,1360,z=1.3,fond=f)
# ---------- les titres
def carte(n,a,b,w,h,s,s2,fond=CREM,k=N,k2=None):tx(P,n,f'<h1 class="x" style="left:54px;top:46px;font-size:{s}px;line-height:.92;letter-spacing:-.055em;color:{k}">{a}</h1><i class="x" style="left:62px;top:{50+s*.985*(1+a.count("<br>")*.93):.0f}px;font-size:{s2}px;line-height:1.05;color:{k2 or k}">{b}</i>',w,h,fond=fond)
carte('hook','On publie quoi','cette semaine'+NB+'?',1000,396,146,124,'#1D1B1E',CREM,'#B8A4FF')
tx(P,'idees',O.I_(56,44,'Idées pour la semaine',62)+''.join(B(56,150+k*96,str(k+1),50,CO)+bloc(112,196+k*96,632,4,'#DDD2BF',2) for k in range(5)),800,680,fond='#FFFBF1')
carte('deja','C’est déjà écrit','dans votre bulletin',1100,370,150,116,LA)
carte('plein','Cinq publications','un seul bulletin',1000,360,121,112,CO)
tx(P,'fin',SVG(logo(60,40,.86,CREM),1300,1600)+f'<h1 class="x" style="left:92px;top:800px;font-size:114px;line-height:.95;letter-spacing:-.05em;color:{CREM}">Envoyez votre bulletin</h1><i class="x" style="left:98px;top:922px;font-size:97px;line-height:1.05;color:{CREM}">Fill en fait des publications</i>'+B(100,1230,'fill.studioes.fr',74,'#B8A4FF'),1300,1600,fond='#1D1B1E')
P.__exit__()
COUL=[SA,NO,LA,CO];C_={(c,l):COUL[(c+l*2+(l//2))%4] for c in range(-3,5) for l in range(-2,8)}
C_.update({(0,0):LA,(-1,0):CO,(2,0):NO,(-1,1):SA,(2,1):SA,(-1,2):CO,(2,2):NO,(0,-1):NO,(1,-1):CO,(0,3):CO,(1,3):NO,(-1,3):LA,(2,3):SA,(0,4):NO,(1,4):LA,(-1,4):SA,(2,4):CO})
for q in CS:C_[q[0]]=q[1]
D_=Damier(C_);TAB[:]=lin('#232022')
# ---------- les temps
XB=CC/2;YJ=-51.2;TJ=3.55;TD=4.05;S0=5.45;PA=[2.5,2.35,2.3,2.3,2.35]            # pas de chaque arrêt
TA=[S0+sum(PA[:i]) for i in range(5)];TB=TA[4]+PA[4];TL=[TB+.62+.27*i for i in range(5)];TP=TL[4]+.52;FI=TP+1.45;DUR=FI+4.1
DC=.50;DUC=.40;DV=.86;DUV=.74;DE=1.52                                          # trait, retournement, étiquette
def art(i):x,y,w,h=AR[i];m=44;return XB-JW/2+(x+w/2)/Q,YJ+JH/2-(y+h/2)/Q,(w+2*m)/Q,(h+2*m)/Q
VW=[5.7,4.35,7.4,5.75,5.3]                                                      # largeur des publications à l'arrêt
BW=[6.8,5.0,8.6,6.7,6.3]                                                        # et dans la semaine
def pose_v(i):
    x,y,w,h=art(i);H=VW[i]*RT[i];return x+[.25,-.3,-.1,.3,-.25][i],HT(i)-13.8+H/2,VW[i],H
def HT(i):x,y,w,h=art(i);return y+h/2                                           # haut de l'article
_e=[None]
def avant(t):
    k=(0,0)
    for i in range(5):
        u=ph(t,TA[i]+DC,DUC)
        if u>0:k=(i,round(S5(u)*24)/24)
    if k!=_e[0]:st('jour',cerne(JP[k[0]],k[0],k[1]) if k[1]<1 else JP[k[0]+1]);_e[0]=k
avant(-1)
AN=[-2.2,2.4,-1.6,2.0,-2.2]
def pub(V,i,t):
    """l'article se soulève, se retourne et devient la publication, puis file vers la semaine"""
    t0=TA[i]+DV
    if t<t0:return
    u=ph(t,t0,DUV);q=S5(u);x0,y0,w0,h0=art(i);x1,y1,w1,h1=pose_v(i);sn=(-1)**i
    x=x0+(x1-x0)*q;y=y0+(y1-y0)*q;z=.10+4.2*math.sin(math.pi*u)**1.2;f=S5(cl(u*1.04));te=t0+PA[i]-DV+.02;e=ph(t,te,.62)
    if e>=1:return
    if e>0:g=e*e*(1.6-.6*e);y+=30*g;z+=5*g;x+=sn*3*g
    if f<.5:b=180*f;k=f*2;w,h=w0+(w1-w0)*k*.5,h0+(h1-h0)*k*.5;feuille(V,x,y,w,h,f'art{i}',AN[i]*q,z=z,ep=.03,ry=sn*b,rx=-10*math.sin(math.pi*u),cb=(.004,.004))
    else:b=180*(f-1);k=.5+(f-.5);w,h=w0+(w1-w0)*k,h0+(h1-h0)*k;feuille(V,x,y,w,h,f'v{i}',AN[i]*q-6*sn*e,z=z,ep=.04,ry=sn*b,rx=-10*math.sin(math.pi*u),cb=(.010,.008))
    if t>=TA[i]+DE:
        g=1-S5(ph(t,TA[i]+DE,.30));w,h=ET[i];feuille(V,x+sn*.5+sn*9*g,y-h1/2-.28,w,h,f't{i}',1.8*sn+10*g,z=z+.22+1.5*g,ep=.05,cb=(0,0),r=.05,tr=lin(NO))
def tombe(V,t,t0,sens,x,y,w,h,f,a,z=.05,D=18,d=.46,haut=4.5,**k):
    if t<t0:return
    dx,dy,dz,r,b=arrive(t,t0,sens,d,D,haut);feuille(V,x+dx,y+dy,w,h,f,a+r*.6,z=z+dz,ep=.05,rx=b*.5,**k)
def scene(t):
    V=[];D_(V)
    if t<TJ+2.2 or t>TB-.1:
        for i,(c,*_) in enumerate(CS):x,y=case(*c);V.append(box((x,y,.040),CC,CH,.012,f'c{i}',r=0,gl=.42,gr=1.))
    if t<TJ+2:feuille(V,.35,-2.9,7.8,7.8*.85,'idees',1.6,z=.05,cb=(.012,.01))
    feuille(V,0,3.35,9.2,9.2*.396,'hook',-1.6,z=.05,cb=(.012,.01),tr=lin('#1D1B1E'))
    if t>=TJ and t<TB+1.6:
        g=(1-ph(t,TJ,.62))**2.4;feuille(V,XB+3*g,YJ-36*g,JW,JH,'jour',.0-7*g,z=.05+4*g,ep=.05,cb=(.004,.003),r=.02)
        tombe(V,t,TD,20,XB-1.2,YJ+JH/2+2.6,10.6,10.6*370/1100,'deja',-1.6,z=.10,D=18)
    for i in range(5):pub(V,i,t)
    for i,(c,*_) in enumerate(CS):
        if t>=TL[i]:
            x,y=case(*c);w=BW[i];h=w*RT[i];y+=-.15;dx,dy,dz,r,b=arrive(t,TL[i],[-20,200,-30,210,-40][i],.50,22,6);a=[1.6,-2,1.4,-1.6,2][i]
            feuille(V,x+dx,y+dy,w,h,f'v{i}',a+r*.6,z=.06+dz,ep=.045,rx=b*.5,cb=(.012,.012));wt,ht=EB[i];feuille(V,x+dx+.5*(-1)**i,y+dy-h/2-.48,wt,ht,f'b{i}',a+2*(-1)**i+r*.6,z=.30+dz,ep=.05,rx=b*.5,cb=(0,0),r=.05,tr=lin(NO))
    tombe(V,t,TP,160,0,-1.6,9.6,9.6*.36,'plein',1.4,z=.12,D=24)
    if t>=FI+.35:
        u=ph(t,FI+.35,.46);l=(1-u)**1.8;feuille(V,XB,-CH-.2-52*l,18.4,18.4*16/13,'fin',-1.4-7*l,z=.9+22*l,ep=.12,cb=(.004,.004),tr=lin('#1D1B1E'),gl=.6,r=.5)
    return V
def pt(x,y,w,p=0,l=0,r=0):return (x,y,w,p,l,r)
CAM=[(pt(0,-.75,10.4,0,0,-1.),(0,-.08,.05,0,0,.3),0.),
 (1.55,1.15,pt(XB,-CH-1.0,24.6,5,0,0),(0,0,-.35,-1,0,0),0.,.3),
 (TJ-.10,1.10,pt(XB,YJ+1.6,17.4,9,-6,1.2),(0,0,-.35,-2,2,-.4),.0,.5)]
AG=[(7,7,-1.2),(-7,-7,1.2),(8,-6,-1),(-7,7,1.2),(8,-7,-1.2)]
for i in range(5):
    x,y,w,h=art(i);W=10.1;CAM.append((TA[i]-.08,.82,pt(x*.94+XB*.06,HT(i)+1.35-W*8/9,W,*AG[i]),(0,-.06,-.13,-1.8*np.sign(AG[i][0]),-1.6*np.sign(AG[i][1]),0),.05))
CAM+=[(TB-.06,1.25,pt(XB,-CH-1.0,24.6,5,0,0),(0,0,-.30,-1,0,0),0.,.3),
 (FI+1.0,1.5,pt(XB,-CH-1.2,23.6,0,0,0),(0,0,-.02,0,0,0),0.,0.)]
def cam(t):
    q=etapes(t,CAM);ZC[0]=.1;LK[:]=[1.,.32,1.,1.];return q
if __name__=='__main__':print('durée',round(DUR,2),[round(v,2) for v in TA],TB,TP,FI);film(scene,cam,DUR,moments=[TJ,TD,TP,FI+.35]+TL+[a+d for a in TA for d in (DV,DV+.35,DE)],avant=avant)
