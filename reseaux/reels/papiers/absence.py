"""Réel 2 : « Trois semaines de congé ». La personne chargée de la communication part ; le calendrier se remplit quand même. Commune et personnes imaginaires."""
from outils_reel import *
P=O.Presse().__enter__()
CREM='#FBF6EC';JA='#FFD98A'
# ---------- le calendrier : trois semaines, du lundi au vendredi
CW,RH,TE=4.7,10.5,6.2;CAL_W,CAL_H=CW*5,RH*3+TE;CY=-41.;K=58          # K : pixels par unité
def cel(c,l):return ((c-2)*CW,CY+CAL_H/2-TE-l*RH)                      # milieu et haut de la case
w,h=int(CAL_W*K),int(CAL_H*K)
g=f'<h1 class="x" style="left:46px;top:20px;font-size:220px;line-height:1;letter-spacing:-.055em">Juillet</h1>'
for i,j in enumerate(('lundi','mardi','mercredi','jeudi','vendredi')):g+=f'<i class="x" style="left:{int(i*CW*K)+26}px;top:{int(TE*K)-72}px;font-size:50px;line-height:1.1">{j}</i>'
for c in range(1,5):g+=bloc(int(c*CW*K)-2,int(TE*K),4,h,'#E2DACB')
for l in range(3):
    y=int((TE+l*RH)*K);g+=bloc(0,y,w,4,'#CFC7B9')
    for c in range(5):g+=f'<div class="x" style="left:{int(c*CW*K)+22}px;top:{y+14}px;font:800 88px/1 Br;letter-spacing:-.05em">{5+7*l+c}</div>'
    g+=bloc(16,y+116,w-32,56,CO,10)+T(36,y+122,'Nolwenn : congés',40,N,'It',640,-.03)
tx(P,'cal',g,w,h,z=1.7,fond=CREM)
# ---------- ce qui sort pendant l'absence : (visuel, colonne, semaine, largeur, angle, arrivée, sens, où on le voit)
S0=6.05
PZ=[('mole',0,0,4.3,-2,S0,150,'Sur le site',400),('mardis',1,0,3.2,2,S0+.95,40,'En affiche',390),('lettre',3,0,3.45,-1.5,S0+1.95,20,'Par courriel',450),
 ('affiche',0,1,4.4,2,S0+3.2,160,'Chez les commerçants',760),('carre',3,1,4.4,-2,S0+4.3,20,'En publication',520),('story',4,1,3.45,2.5,S0+5.3,-30,'En story',360),
 ('baignade',1,2,4.4,-2,S0+6.6,200,'À la plage',390),('horaires',4,2,4.4,2,S0+7.75,-20,'À la mairie',420)]
RT={a[0]:tximg(a[0],'lz-'+a[0],1000) for a in PZ}
for a in PZ:tx(P,'g_'+a[0],f'<div class="x" style="left:0;width:{a[8]}px;top:22px;text-align:center;font:800 66px/1 Br;letter-spacing:-.04em;color:{CREM}">{a[7]}</div>',a[8],112,fond=NO)
# ---------- les papiers du début et de la fin
tx(P,'hook','<h1 class="x" style="left:52px;top:46px;font-size:176px;line-height:.9;letter-spacing:-.055em">Trois semaines<br>de congé</h1><i class="x" style="left:62px;top:386px;font-size:112px;line-height:1.05">et la communication'+NB+'?</i>',1200,560,fond=CO)
def bulle(n,tete,l,w,h,fond,k,kt,s=72):tx(P,n,T(52,38,tete,42,kt,'It',600)+''.join(T(52,112+i*s*1.28,a,s,k,'It',620,-.035) for i,a in enumerate(l)),w,h,fond=fond)
bulle('auto','Réponse automatique',['Bonjour, je suis','en congé jusqu’au','23 juillet. Nolwenn'],820,440,'#1D1B1E',CREM,'#B8A4FF')
bulle('q','Nolwenn, lundi 26 juillet',['J’ai raté','quelque chose'+NB+'?'],760,350,'#1D1B1E',CREM,'#FF8A6B',84)
bulle('r1','Fill',['Rien. Tout est parti','à l’heure.'],860,350,LA,'#1D1A20','#1D1A20',84)
tx(P,'relais',f'<h1 class="x" style="left:50px;top:36px;font-size:150px;line-height:.92;letter-spacing:-.055em">Fill prend</h1><i class="x" style="left:58px;top:180px;font-size:136px;line-height:1.02">le relais</i>',820,360,fond=LA)
tx(P,'tout',f'<h1 class="x" style="left:56px;top:40px;font-size:178px;line-height:.92;letter-spacing:-.055em">Rien n’a</h1><i class="x" style="left:66px;top:212px;font-size:164px;line-height:1.02">attendu</i>',860,430,fond=LA)
# le point remis au retour : les huit visuels, chacun avec sa date
pt_='<h1 class="x" style="left:50px;top:40px;font-size:112px;line-height:.95;letter-spacing:-.055em">Pour votre retour</h1><i class="x" style="left:56px;top:152px;font-size:66px;line-height:1.1">ce qui est sorti, jour par jour</i>'
for i,a in enumerate(PZ):
    x,y=52+(i%4)*224,276+(i//4)*400;pt_+=f'<div class="x" style="left:{x}px;top:{y}px;width:200px;height:300px;overflow:hidden;border-radius:6px"><img src="file://{SITE}lz-{a[0]}.webp" style="width:200px;display:block"></div>'+T(x,y+312,f'{5+7*a[2]+a[1]} juillet',36,N,'It',640,-.03)
tx(P,'point',pt_,960,1090,fond='#F6F1E6')
tx(P,'fin',SVG(logo(60,40,.86,CREM),1300,1600)+f'<h1 class="x" style="left:92px;top:790px;font-size:150px;line-height:.95;letter-spacing:-.05em;color:{CREM}">Partez tranquille</h1><i class="x" style="left:100px;top:940px;font-size:104px;line-height:1;color:{CREM}">la communication continue</i>'+B(100,1230,'fill.studioes.fr',74,'#B8A4FF'),1300,1600,fond='#1D1B1E')
P.__exit__()
COUL=[SA,NO,LA,CO];D_=Damier({(c,l):(SA if (c,l)==(0,0) else NO if (c,l)==(0,1) else CO if (c,l) in((-1,1),) else SA if (c,l)==(1,1) else COUL[(c*1+l*2+(l//2))%4]) for c in range(-3,4) for l in range(-1,8)})
TAB[:]=lin('#232022')
# ---------- les temps
T1=1.5;T2=3.25;T3=15.4;YR=-69.;TQ=17.75;TR=19.0;TP=19.9;FI=22.0;DUR=25.8
def pose(V,t,t0,sens,x,y,w,h,f,a,z=.05,D=60,d=.44,haut=4.,**k):
    if t<t0:return
    dx,dy,dz,r,b=arrive(t,t0,sens,d,D,haut);feuille(V,x+dx,y+dy,w,h,f,a+r*.6,z=z+dz,ep=.05,rx=b*.5,**k)
def lieu(a):
    x,y=cel(a[1],a[2]);h=a[3]*RT[a[0]];return x,y-3.15-h/2,a[3],h
def scene(t):
    V=[];D_(V)
    feuille(V,0,2.7,9.4,9.4*560/1200,'hook',-1.8,cb=(.012,.01))
    pose(V,t,T1,-80,.1,-4.0,8.0,8.0*440/820,'auto',1.6,D=16,r=.38,tr=lin('#1D1B1E'))
    pose(V,t,T2,20,.2,-9.6,7.6,7.6*360/820,'relais',-2.4,z=.12,D=16)
    feuille(V,0,CY,CAL_W,CAL_H,'cal',0,z=.06,ep=.05,cb=(.004,.004),r=.03)
    for i,a in enumerate(PZ):
        x,y,w,h=lieu(a);t0=a[5]
        pose(V,t,t0,a[6],x,y,w,h,a[0],a[4],z=.13,D=15,cb=(.012,.012))
        if t>=t0+.36:
            q=1-S5(ph(t,t0+.36,.28));gw=a[8]/104;gx=x+(.55 if a[1]<2 else -.55)+7.5*q*(1 if a[1]<2 else -1)
            if a[0]=='affiche':gx=x+1.7+7.5*q
            feuille(V,gx,y-h/2-.36,gw,1.08,'g_'+a[0],2.5*(-1)**i+12*q,z=.34+1.5*q,ep=.05,cb=(0,0),r=.05,tr=lin(NO))
    if t>=T3:
        g=(1-ph(t,T3,.36))**2;feuille(V,5.9,CY+CAL_H/2-1.6,11.2,11.2*430/860,'tout',3+8*g,z=.5+14*g,ep=.08,cb=(0,0),r=.1,tr=lin(LA))
    pose(V,t,TQ,-160,-.7,YR+5.0,7.2,7.2*350/760,'q',-1.8,D=16,r=.38,tr=lin('#1D1B1E'))
    pose(V,t,TR,-20,.7,YR+1.35,7.6,7.6*350/860,'r1',1.6,z=.10,D=16,r=.38,tr=lin(LA))
    pose(V,t,TP,-90,0,YR-5.5,8.4,8.4*1090/960,'point',-1.4,z=.05,D=18)
    if t>=FI+.40:
        u=ph(t,FI+.40,.42);l=(1-u)**1.8;feuille(V,0,YR-1.0-44*l,16.4,16.4*16/13,'fin',-1.4-7*l,z=.85+20*l,ep=.12,cb=(.004,.004),tr=lin('#1D1B1E'),gl=.6,r=.5)
    return V
def pt(x,y,w,p=0,l=0,r=0):return (x,y,w,p,l,r)
def surp(i,w,p,l,r,dy=0):x,y,_,_=lieu(PZ[i]);return pt(x*.93,y+.5+dy,w,p,l,r)
CAM=[(pt(0,1.0,10.0,0,0,-1.),(0,-.10,-.06,0,0,.3),0.),
 (T1-.15,.95,pt(0,-2.4,10.8,8,-6,1.2),(0,-.05,-.10,-2,2,-.4),0.),
 (T2-.35,.85,pt(0,-6.4,10.6,-8,6,-1.2),(0,-.05,-.10,2,-2,.3),0.),
 (4.65,1.05,pt(-3.6,CY+CAL_H/2-6.2,13.6,10,8,1.4),(0,-.1,-.2,-2,-2,-.3),.06)]
ANG=[(8,7,1.2),(-7,6,-1),(9,-7,1.2),(-8,8,-1),(8,-7,1),(-8,-8,-1.2),(9,7,1.2),(-7,-7,-1)]
for i,a in enumerate(PZ):CAM.append((a[5]-.42,.72 if i not in(3,6) else .82,surp(i,8.6 if a[0] not in('mardis','lettre','story') else 9.4,*ANG[i]),(0,-.05,-.12,-1.5*np.sign(ANG[i][0]),-1.2*np.sign(ANG[i][1]),0),.06))
CAM+=[(T3-.95,1.15,pt(0,CY-1.0,28.5,5,0,0),(0,0,-.5,-1.5,0,0),0.),
 (TQ-.70,1.05,pt(0,YR+1.6,10.8,8,-6,1.2),(0,-.05,-.08,-2,2,-.3),.06),
 (TP-.25,.85,pt(0,YR-3.2,12.0,-7,5,-1),(0,-.05,-.12,2,-1.5,.2),0.),
 (FI-.05,1.15,pt(0,YR-1.4,29.0,0,0,0),(0,0,-.05,0,0,0),0.,.3),
 (FI+1.25,1.4,pt(0,YR-2.0,21.4,0,0,0),(0,0,-.02,0,0,0),0.,0.)]
def cam(t):
    q=etapes(t,CAM);ZC[0]=.1;LK[:]=[1.,.32,1.,1.];return q
if __name__=='__main__':film(scene,cam,DUR,moments=[T1,T2,T3,TQ,TR,TP,FI+.40]+[a[5] for a in PZ])
