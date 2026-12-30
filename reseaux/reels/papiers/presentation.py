"""Réel 1 : « La communication, c'est cinq métiers ». Cinq feuilles de métier tombent, Fill les recouvre : un seul service pour les cinq, puis ce qui en sort. Remplace « Fill cherche un poste » (refusé : Fill n'est jamais candidat)."""
from outils_reel import *
W9,H11=9.0,11.6;PX=(900,1160)
P=O.Presse().__enter__()
# ---------- les papiers
tx(P,'annonce','<h1 class="x" style="left:56px;top:52px;font-size:122px;line-height:.92;letter-spacing:-.055em">La communication</h1><i class="x" style="left:62px;top:172px;font-size:116px;line-height:1.02">c’est cinq métiers</i>',1040,340,fond=CR)
MET=[('cv1','Rédaction','papier'),('cv2','Graphisme','affiche'),('cv3','Photographie','photo'),('cv4','Site<br>internet','site'),('cv5','Réseaux<br>sociaux','post')]
for i,(n,t,d) in enumerate(MET):
    k=2 if '<br>' in t else 1;L=''.join(bloc(60,(690 if k==1 else 760)+j*62,[720,760,540,740,420,690][(i+j)%6],20,'#CFC7B9',10) for j in range(6 if k==1 else 5))
    tx(P,n,f'<div class="x" style="left:62px;top:60px;font:600 40px/1 Mo">{i+1} SUR 5</div><h1 class="x" style="left:56px;top:126px;font-size:{(128 if len(t)>10 else 146) if k==1 else 138}px;line-height:.92;letter-spacing:-.05em">{t}</h1>'+SVG(ic(d,62,(330 if k==1 else 420),3.1,p=CR,c='#8F8A84',l='#BDB7AE'),900,1160)+L,*PX,z=1.6,fond=['#F6F1E6','#FBF8F1','#F1EBDF','#F8F3E8','#F4EEE2'][i])
def ligne(y,a,b,c=''):return filet(y,60,780,e=3)+T(60,y+22,a,38)+B(60,y+70,b,74)+(T(62,y+158,c,40) if c else '')
tx(P,'cvf',SVG(logo(40,20,.60,'#1A1A1A','#FBF6EC','#FF6F4B'),900,1160)+f'<h1 class="x" style="left:58px;top:540px;font-size:172px;line-height:.9;letter-spacing:-.05em">Un seul</h1><i class="x" style="left:64px;top:692px;font-size:160px;line-height:1">service</i>'+filet(918,60,780,e=3)+B(60,950,'Les cinq métiers réunis,',52)+B(60,1012,'à votre charte',52),*PX,fond=LA)
tx(P,'cvd',f'<div class="x" style="left:62px;top:60px;font:600 40px/1 Mo">EN PRATIQUE</div>'
  +ligne(130,'Démarrage',f'sous 24{NB}h','après votre accord')+ligne(390,'Premier mois','sans engagement','vous continuez si cela vous convient')+ligne(650,'Budget','un prix fixe','chaque mois, sans surprise')+filet(908,60,780,e=3),*PX,fond=LA)
def tag(n,t,w,c=NO,k='#FBF6EC'):tx(P,n,f'<div class="x" style="left:0;width:{w}px;top:22px;text-align:center;font:800 66px/1 Br;letter-spacing:-.04em;color:{k}">{t}</div>',w,112,fond=c);return w/100
TG={n:tag(n,*a) for n,a in dict(t1=('Vos affiches',470,LA,'#1D1A20'),t2=('Vos stories',430),t3=('Vos publications',590),t4=('Votre site',400),t5=('Vos vœux',370),t6=('Vos bulletins',500,CO,'#1D1A20')).items()}
tx(P,'fen',bloc(0,0,1100,74,'#1D1A20')+''.join(bloc(30+i*42,26,22,22,c,11) for i,c in enumerate((CO,'#FBF6EC',LA)))+img_(SITE+'x-actu.webp',0,74,1100),1100,983,z=1.5,gr=False)
tx(P,'verglas','<h1 class="x" style="left:44px;top:40px;font-size:196px;line-height:.86;letter-spacing:-.06em;color:#F4F8FF">Ça<br>glisse</h1><i class="x" style="left:54px;top:396px;font-size:92px;line-height:1.05;color:#F4F8FF">on ouvre à 14 h</i>'+SVG(''.join(f'<path d="M{-40+i*30} {620+i*62}C{180+i*10} {560+i*50} {420+i*30} {760+i*30} {900} {600+i*66}" {trait("#8FC7FF" if i%2 else "#F4F8FF",26)}/>' for i in range(5)),760,950),760,950,fond='#1C4ED8')
tx(P,'fin',SVG(logo(60,40,.86,'#FBF6EC'),1300,1600)+'<h1 class="x" style="left:92px;top:790px;font-size:150px;line-height:.95;letter-spacing:-.05em;color:#FBF6EC">Votre service</h1><i class="x" style="left:100px;top:934px;font-size:148px;line-height:1;color:#FBF6EC">communication</i>'+B(100,1230,'fill.studioes.fr',74,'#B8A4FF'),1300,1600,fond='#1D1B1E')
for a,b in (('kak','x-kakemono'),('sto','ro-dstory'),('pub','ro-recrute'),('vox','x-voeux'),('bul','x-bulletin'),('car','x-carte')):TX['r_'+a]=tximg(a,b)
P.__exit__()
# ---------- encre posée pendant le film : surligneurs et mot à la main
CVD=TX['cvd'].copy();CVF=TX['cvf'];ANN=TX['annonce'].copy()
TS=(17.95,18.95,19.95)                          # les trois lignes surlignées
def surligne(a,x,y,w,h,u,c):
    if u<=0:return
    z=2;x,y,h=int(x*z),int(y*z),int(h*z);x1=x+int(w*z*u);r=a[y:y+h,x:x1].astype('f4');bgr=np.float32([int(c[i:i+2],16) for i in(5,3,1)])/255;L_=np.float32([int(LA[i:i+2],16) for i in(5,3,1)])/255;m=np.clip(r/255/L_,0,1);a[y:y+h,x:x1]=(m*bgr*255).astype('u1')
_e=[None]
def encre(t):
    U=tuple(round(S5(ph(t,s,.42)),2) for s in TS)+(round(S5(ph(t,.35,.55)),2),)
    if U==_e[0]:return
    if _e[0] is None or U[:3]!=_e[0][:3]:
        a=CVD.copy()
        for u,(y,w) in zip(U,((196,390),(456,610),(716,410))):surligne(a,48,y,w,88,u,'#FBF6EC')
        st('cvd',a)
    if _e[0] is None or U[3]!=_e[0][3]:
        a=ANN.copy();n=int(60*U[3])
        if n>1:
            xs=np.linspace(130,1750,61)[:n+1];ys=588+10*np.sin(xs/190)+5*np.sin(xs/71);p=np.int32(np.c_[xs,ys]*16);b=a.copy();cv2.polylines(b,[p],False,(0x6B,0x8A,0xFF),24,cv2.LINE_AA,4);a=np.minimum(a,b)
        st('annonce',a)
    _e[0]=U
# ---------- le damier et ce qui s'y pose
D_=Damier({(-1,0):NO,(0,0):CO,(1,0):SA,(-1,1):SA,(0,1):CO,(1,1):NO,(-1,2):LA,(0,2):SA,(1,2):CO,(-1,3):CO,(0,3):NO,(1,3):SA})
TAB[:]=lin('#232022')
TC=[1.95,2.45,2.95,3.45,3.95];TF=4.95;TB=TF+.34       # les cinq métiers, Fill, l'impact
SENS=[200,-20,150,30,110];POS=[(-.7,.8,-7),(.9,-.5,6),(-.4,-1.0,-3.5),(.6,.7,9),(0,0,-2)]
PILE=[(-10.9,.4,-14),(-10.2,-1.2,8),(-11.2,1.0,-4),(-10.0,.7,15),(-10.7,-.3,-8)]
OB=[ # texture, case, w, h/w, angle, arrivée, sens, étiquette, position de l'étiquette
 ('kak',(1,1),6.3,TX['r_kak'],-3,8.05,20,'t1',(-1.3,-6.35,3)),
 ('tel:sto',(1,2),5.3,0,4,9.45,-30,'t2',(-.9,-5.2,-3)),
 ('pub',(0,2),7.6,TX['r_pub'],-4,10.85,-90,'t3',(.2,-5.2,2.5)),
 ('fen',(-1,2),9.0,983/1100,3,12.25,200,'t4',(-1.2,-4.9,-3)),
 ('vox',(-1,3),8.8,TX['r_vox'],-4,13.65,190,'t5',(1.0,-4.6,3)),
 ('bul',(0,3),9.3,TX['r_bul'],3,15.05,-90,'t6',(-1.0,-4.3,-3))]
def scene(t):
    V=[];D_(V)
    x,y=case(0,0);feuille(V,x,y-.3,9.1,9.1*340/1040,'annonce',-2.2,cb=(.014,.012))
    # coins du damier, déjà là
    for n,c,w,h,a in(('car',(-1,0),7.2,TX['r_car'],4),('verglas',(1,0),7.4,950/760,-5)):
        x,y=case(*c);feuille(V,x,y,w,w*h,n,a)
    X0,Y0=case(0,1);p=S5(ph(t,TB-.10,.62))
    for i,(n,_,_) in enumerate(MET):
        if t<TC[i]:continue
        dx,dy,dz,r,b=arrive(t,TC[i],SENS[i],.40,16,4.2);q=S5(ph(t,TB-.10+.03*(4-i),.60));px,py,a=POS[i];ex,ey,ea=PILE[i]
        feuille(V,X0+(px+dx)*(1-q)+ex*q,Y0+(py+dy)*(1-q)+ey*q,W9*.93,H11*.93,n,a*(1-q)+ea*q+r,z=.05+.05*i+dz,cb=(.012*(-1)**i,.010),rx=b*.6)
    if t>=TF:
        u=(t-TF)/.34;l=(1-min(1,u))**1.7;s=ressort(t,TB,11,6)
        feuille(V,X0,Y0+20*l,W9,H11,'cvf',1.2-9*l,z=.36*(1-S5(ph(t,TB+.35,.4)))+.05+9*l+.10*abs(s),ep=.06,cb=(.010,.010),gl=.6,rx=-14*l)
    for i,(n,c,w,k,a,t0,sn,tg,(ex,ey,ea)) in enumerate(OB):
        if t<t0:continue
        x,y=case(*c);y+=.5;dx,dy,dz,r,b=arrive(t,t0,sn)
        if n[:4]=='tel:':
            R=a+r;tel(V,x+dx,y+dy,n[4:],R,w,z=.05+dz)
        else:feuille(V,x+dx,y+dy,w,w*k,n,a+r,z=.05+dz,ep=.045,rx=b*.5,cb=(.012*(-1)**i,.012))
        if t>=t0+.40:
            g=(1-S5(ph(t,t0+.40,.30)))
            feuille(V,x+ex+2.4*g*(-1)**i,y+ey,TG[tg],1.12,tg,ea+14*g,z=(.75 if n[:4]=='tel:' else .16)+1.6*g,ep=.05,tr=lin({'t6':CO,'t1':LA}.get(tg,NO)),cb=(0,0),r=.05)
    x,y=case(1,3);feuille(V,x,y,W9,H11,'cvd',-1.4,cb=(.012,.010))
    if t>=FI+.55:
        u=ph(t,FI+.55,.42);l=(1-u)**1.8;s=ressort(t,FI+.97,10,5);feuille(V,0,-CH*1.5-44*l,17.2,17.2*16/13,'fin',-1.6-7*l,z=.75+22*l+.12*abs(s),ep=.12,cb=(.004,.004),tr=lin('#1D1B1E'),gl=.6,r=.5)
    return V
# ---------- la caméra
FI=21.4;DUR=25.8
def vue(c,w,dx=0,dy=0,p=0,l=0,r=0):x,y=case(*c);return (x+dx,y+dy-.045*w,w,p,l,r)
CAM=[(vue((0,0),9.6,0,-.3,0,-3,-1.5),(0,.0,-.12,0,1.2,.5),0.),
 (1.35,.95,vue((0,1),12.2,0,.6,24,-9,4),(0,0,-.2,-5,4,-1.6),1.0),
 (TF-.25,.55,vue((0,1),13.6,0,.2,3,0,0),(0,0,-.1,0,0,0),0.),
 (TB+.10,.75,vue((0,1),9.9,0,.5,0,3,1),(0,-.12,-.10,0,-1.5,-.5),0.,.4),
 (6.65,.70,vue((0,1),9.0,0,-2.2,-13,5,1.4),(0,-.1,-.2,2,-3,-.8),0.,.6),
 (7.85,.85,vue((1,1),10.6,0,.2,13,-12,-3),(0,.0,-.22,-2.5,3,.8),.12),
 (9.25,.85,vue((1,2),10.2,0,.1,-14,11,3),(0,0,-.22,3,-2.5,-.8),.12),
 (10.65,.85,vue((0,2),10.6,0,.1,12,12,3),(0,0,-.22,-2.2,-3,-.8),.12),
 (12.05,.85,vue((-1,2),10.8,0,.2,-12,-12,-3),(0,0,-.22,2.4,2.6,.8),.12),
 (13.45,.85,vue((-1,3),10.8,0,.1,15,9,2.4),(0,0,-.22,-3,-2,-.6),.12),
 (14.85,.85,vue((0,3),11.0,0,.2,-12,-11,-3),(0,0,-.22,2.4,2.4,.8),.12),
 (16.45,.90,vue((1,3),9.6,0,2.6,0,-4,-1),(0,0,-.04,0,1,.3),.10),
 (TS[1]-.40,.60,vue((1,3),9.0,0,.6,0,3,.8),(0,0,-.05,0,-1,-.3),0.),
 (TS[2]-.40,.60,vue((1,3),8.8,0,-1.8,0,-3,-.8),(0,0,-.05,0,1,.3),0.),
 (FI,1.35,(0,-CH*1.5-.4,31.4,0,0,0),(0,0,-.012,0,0,0),0.,.3),
 (FI+1.65,1.5,(0,-CH*1.5-1.0,22.5,0,0,0),(0,0,-.02,0,0,0),0.,0.)]
def cam(t):
    q=etapes(t,CAM);ZC[0]=.1;LK[:]=[1.,.30,1.,1.];return q
if __name__=='__main__':film(scene,cam,DUR,moments=TC+[TF]+[o[5] for o in OB]+[FI+.55],avant=encre)
