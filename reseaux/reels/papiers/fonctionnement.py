"""Réel 3 : « Trois lignes suffisent ». Une notice de montage : trois lignes de texte deviennent une affiche, puis tous ses formats."""
from outils_reel import *
P=O.Presse().__enter__()
AF=SITE+'../../../';JO='#FFC83A';BLE='#1C3BD8';RGE='#F04E2E';ROS='#FFB3C7'
# ---------- l'affiche, dessinée en calques : elle se monte sous nos yeux (fiction, printemps)
F='<div class="x" style="left:{x}px;top:{y}px;font:800 {s}px/.84 Br;letter-spacing:-.065em;color:{c}">{t}</div>'
def soleil(c1,c2,r=250,n=18):
    return ''.join(f'<path d="M0 0L{900*math.cos((i-.27)*2*math.pi/n):.0f} {900*math.sin((i-.27)*2*math.pi/n):.0f}L{900*math.cos((i+.27)*2*math.pi/n):.0f} {900*math.sin((i+.27)*2*math.pi/n):.0f}z" fill="{c2}"/>' for i in range(n))+f'<circle r="{r}" fill="{c1}"/>'
NOTE='<g transform="translate(-118 -150) scale(3.0)"><path d="M26 78V14L78 2v60" stroke="{c}" stroke-width="11" fill="none" stroke-linejoin="round"/><path d="M26 30L78 18" stroke="{c}" stroke-width="13"/><ellipse cx="14" cy="80" rx="17" ry="13" fill="{c}"/><ellipse cx="66" cy="64" rx="17" ry="13" fill="{c}"/></g>'
def affiche(w,h,parts='fsthl',H1=0):
    k=w/900;o=''
    if 'f' in parts:o+=bloc(0,0,900,h/k,BLE)
    if 's' in parts:o+=SVG(f'<g transform="translate(450 470)">{soleil(RGE,ROS)}{NOTE.format(c="#FFF6E4")}</g>',900,int(h/k))
    return f'<div style="position:absolute;left:0;top:0;transform-origin:0 0;transform:scale({k});width:900px;height:{h/k}px;overflow:hidden">{o}</div>'
tx(P,'a_fond',bloc(0,0,900,1260,BLE),900,1260,z=1)
tx(P,'a_sol',SVG(f'<rect width="900" height="900" fill="{BLE}"/><g transform="translate(450 450)">{soleil(RGE,ROS)}{NOTE.format(c="#FFF6E4")}</g>',900,900),900,900)
tx(P,'a_tit',bloc(0,0,900,360,JO)+F.format(x=36,y=36,s=196,c=BLE,t='Concert<br>de mars'),900,360)
tx(P,'a_dat',F.format(x=30,y=30,s=118,c='#FFF6E4',t='Samedi 20')+F.format(x=650,y=30,s=118,c='#FFF6E4',t='18'+NB+'h'),900,160,fond=RGE)
tx(P,'a_da2',F.format(x=30,y=30,s=118,c='#FFF6E4',t='Samedi 20')+F.format(x=650,y=30,s=118,c='#FFF6E4',t='19'+NB+'h'),900,160,fond=RGE)
def declin(n,w,h,sy,ty,fs,sub):
    tx(P,n,bloc(0,0,w,h,BLE)+SVG(f'<g transform="translate({w/2} {sy}) scale({w/900})">{soleil(RGE,ROS)}{NOTE.format(c="#FFF6E4")}</g>',w,h)+bloc(0,ty,w,h-ty,JO)+F.format(x=w*.04,y=ty+w*.04,s=fs,c=BLE,t='Concert<br>de mars')+T(w*.045,ty+w*.04+fs*1.78,sub,fs*.27,BLE,'It',700),w,h)
declin('d_post',900,900,300,470,170,'Samedi 20, à 19 h')
declin('d_story',600,1298,440,860,128,'Samedi 20 mars, à 19 h')
tx(P,'d_site',bloc(0,0,1100,74,'#1D1A20')+''.join(bloc(30+i*42,26,22,22,c,11) for i,c in enumerate((CO,'#FBF6EC',LA)))+bloc(0,74,1100,446,JO)+f'<div style="position:absolute;left:640px;top:74px;width:460px;height:446px;overflow:hidden;background:{BLE}">'+SVG(f'<g transform="translate(230 223) scale(.62)">{soleil(RGE,ROS)}{NOTE.format(c="#FFF6E4")}</g>',460,446)+'</div>'+F.format(x=48,y=130,s=136,c=BLE,t='Concert<br>de mars')+T(54,390,'Samedi 20, à 19 h',44,BLE,'It',700)+''.join(bloc(48+i*350,570,300,190,'#EDE8DF',18)+bloc(48+i*350,784,240-i*30,22,'#CFC7B9',11)+bloc(48+i*350,822,180+i*20,22,'#E0D9CC',11) for i in range(3)),1100,890,z=1.5,fond='#FFFFFF')
# ---------- la notice
def ent(n,a,b,fond=CR,k=N,w=900,H_=330,s=136,s2=90):tx(P,n,f'<h1 class="x" style="left:50px;top:40px;font-size:{s}px;line-height:.92;letter-spacing:-.055em;color:{k}">{a}</h1><i class="x" style="left:58px;top:{40+s*.985:.0f}px;font-size:{s2}px;line-height:1.05;color:{k}">{b}</i>',w,H_,fond=fond)
tx(P,'hook','<div class="x" style="left:58px;top:56px;font:600 34px/1 Mo">NOTICE DE MONTAGE</div><h1 class="x" style="left:52px;top:126px;font-size:158px;line-height:.9;letter-spacing:-.055em">Une affiche</h1><i class="x" style="left:62px;top:274px;font-size:120px;line-height:1.05">en trois lignes</i>',900,460,fond=CR)
ent('e1','Vous écrivez','trois lignes');ent('e2','Fill compose','l’idée, le texte, l’image',s2=82);ent('e3','Vous relisez','deux corrections comprises',s2=71);ent('e4','Fill publie','partout où il faut')
tx(P,'mail',bloc(0,0,900,96,'#1D1A20')+T(48,24,'Nouveau message',42,'#FBF6EC','It',600)+T(48,120,'À : Fill',42,'#8C857A'),900,620,fond='#FBF6EC')
LG=['Concert de l’harmonie,','samedi 20 mars à 18 h,','entrée libre. Merci !'];MW=[]
tx(P,'env','<div class="x" style="left:0;width:420px;top:32px;text-align:center;font:800 78px/1 Br;letter-spacing:-.045em;color:#1D1A20">Envoyer</div>',420,146,fond=CO)
tx(P,'dl','<div class="x" style="left:0;width:700px;top:28px;text-align:center;font:800 70px/1 Br;letter-spacing:-.045em;color:#FBF6EC">sous 5 jours ouvrés</div>',700,130,fond=NO)
for n,t,w,c,k in (('g1','En publication',520,CR,N),('g2','En story',360,NO,'#FBF6EC'),('g3','Sur le site',400,NO,'#FBF6EC'),('g4','En affiche',390,CO,N)):tx(P,n,f'<div class="x" style="left:0;width:{w}px;top:22px;text-align:center;font:800 66px/1 Br;letter-spacing:-.04em;color:{k}">{t}</div>',w,112,fond=c)
tx(P,'un','<div style="position:absolute;width:300px;top:22px;text-align:center;font:800 170px/1 Br;letter-spacing:-.06em;color:#1D1A20">4</div><div style="position:absolute;width:300px;top:186px;text-align:center;font:800 52px/1 Br;letter-spacing:-.03em;color:#1D1A20">unités</div>',300,300,fond=LA)
tx(P,'ok',f'<div class="x" style="left:0;width:560px;top:34px;text-align:center;font:800 96px/1 Br;letter-spacing:-.05em;color:#1D1A20">D’accord{NB}!</div>',560,170,fond=LA)
tx(P,'fin',SVG(logo(60,40,.86,'#FBF6EC'),1300,1600)+'<h1 class="x" style="left:92px;top:790px;font-size:150px;line-height:.95;letter-spacing:-.05em;color:#FBF6EC">Écrivez</h1><i class="x" style="left:100px;top:934px;font-size:140px;line-height:1;color:#FBF6EC">Fill s’occupe du reste</i>'+B(100,1180,f'Dès 490{NB}€ par mois',74,'#FF8A6B')+B(100,1276,'Premier mois sans engagement',74,'#FBF6EC')+B(100,1410,'fill.studioes.fr',74,'#B8A4FF'),1300,1600,fond='#1D1B1E')
# le message, frappé lettre à lettre
MS=[TX['mail'].copy()];TOT=''.join(LG);ETA=[0]
for i in range(1,len(TOT)+1):
    r=i;h=''
    for l in LG:h+=l[:max(0,r)]+'<br>';r-=len(l)
    if i%2==0 or i==len(TOT):
        a=P.plat(bloc(0,0,900,96,'#1D1A20')+T(48,24,'Nouveau message',42,'#FBF6EC','It',600)+T(48,120,'À : Fill',42,'#8C857A')+filet(196,48,804)+T(48,226,h,72,N,'It',600,-.035,1.36)+bloc(0,0,900,620,'transparent'),900,620,z=1.4);MS.append(a);ETA.append(i)
P.__exit__()
D_=Damier({(-1,-1):SA,(0,-1):NO,(1,-1):LA,(-1,0):NO,(0,0):LA,(1,0):CO,(-1,1):CO,(0,1):SA,(1,1):NO,(-1,2):SA,(0,2):CO,(1,2):LA,(-1,3):LA,(0,3):NO,(1,3):SA,(-1,4):NO,(0,4):SA,(1,4):CO,(-2,0):SA,(2,0):NO,(-2,1):LA,(2,1):SA,(-2,2):NO,(2,2):CO,(-2,3):CO,(2,3):LA})
TAB[:]=lin('#232022')
T1=2.0;TW=2.65;DW=2.0;TE=TW+DW+.28                # écrire, envoyer
T2=6.0;PZ=(T2+.55,T2+1.05,T2+1.6,T2+2.15);TD=T2+2.85     # l'affiche se monte
T3=10.0;TR=T3+.75;TS3=T3+1.55;TOK=T3+2.45           # on entoure l'heure, elle change, d'accord
T4=13.7;FI=18.75;DUR=23.2
_e=[None]
def avant(t):
    i=0
    if t>TW:u=min(1,(t-TW)/DW);n=u*len(TOT);i=max(j for j,e in enumerate(ETA) if e<=n)
    if i!=_e[0]:st('mail',MS[i]);_e[0]=i
    k=round(S5(ph(t,TR,.5)),2)
    if k!=_r[0]:
        _r[0]=k;m=np.zeros((400,640),np.uint8)
        if k>0:
            r=np.linspace(-2.3,-2.3+6.9*k,90);p=np.int32(np.c_[320+(270+14*np.sin(r*2))*np.cos(r),200+(150+10*np.sin(r*3))*np.sin(r)]*16);cv2.polylines(m,[p],False,255,34,cv2.LINE_AA,4)
        ma('rond',m)
_r=[None];st('jaune',np.full((8,8,3),(0xEC,0xF6,0xFB),np.uint8));avant(-1)
AW=7.0;PS=[('a_fond',0,0,AW,AW*1.4),('a_sol',0,.95,AW,AW),('a_tit',0,-2.35,AW,AW*.4),('a_dat',0,-4.28,AW,AW*160/900)]
def poster(V,x,y,t,z=.05,a=0,complet=False,date='a_dat',e=1.):
    """les quatre pièces de l'affiche ; chacune arrive de haut"""
    Rz=rot(a)
    for i,(n,ox,oy,w,h) in enumerate(PS):
        t0=PZ[i]
        if not complet and t<t0:continue
        g=0 if complet else (1-ph(t,t0,.34))**2.2;s=0 if complet else abs(ressort(t,t0+.32,10,6))*.10
        p=Rz@np.array([ox*e,oy*e,0]);n=date if n=='a_dat' else n
        feuille(V,x+p[0]+[0,-13,14,-9][i]*g,y+p[1]+[-14,12,-9,-13][i]*g,w*e,h*e,n,a+[8,-26,18,-14][i]*g,z=z+.03*i+(9*g+s),ep=.03,cb=(0,0),r=.01,gl=.6)
DE=[('d_post',(0,2),7.6,7.6,T4+.30,-90,-4,'g1',5.2,(-1.0,-5.9)),('tel:d_story',(-1,2),5.3,0,T4+1.50,200,4,'g2',3.6,(1.0,-5.4)),('d_site',(-1,3),9.3,9.3*890/1100,T4+2.65,190,-3,'g3',4.0,(-1.6,-4.9)),('AFF',(0,3),0,0,T4+3.8,-60,3,'g4',3.9,(1.4,-5.7))]
def scene(t):
    V=[];D_(V)
    x,y=case(0,0);feuille(V,x,y+3.0,9.0,4.6,'hook',-1.6,cb=(.012,.01));poster(V,x+.1,y-2.6,0,z=.05,a=3,complet=True,date='a_da2',e=.62)
    x,y=case(0,1)
    def tete(n,t0,dy=4.55):
        if t>=t0:dx,dy_,dz,r,b=arrive(t,t0,80,.42,15,4);feuille(V,x+dx,y+dy+dy_,9.0,3.3,n,-1.4+r*.5,z=.05+dz,ep=.05,rx=b*.5)
    tete('e1',T1)
    if t>=T1+.2:
        dx,dy,dz,r,b=arrive(t,T1+.2,-80,.45,16,4);u=S5(ph(t,TE+.30,.5));feuille(V,x+dx+13*u+16*S5(ph(t,PZ[0]-.25,.45)),y-.75+dy+2*u,8.8,6.06,'mail',1.4+r*.4-14*u,z=.05+dz+2.5*math.sin(math.pi*u),ep=.05,cb=(0,.008),r=.35)
    if TW+DW-.35<=t<TE+.85:
        g=(1-ph(t,TW+DW-.35,.28))**2;p=math.exp(-((t-TE)/.07)**2);u=S5(ph(t,TE+.30,.5));feuille(V,x+1.9+13*u,y-4.6+2*u,4.2*(1-.06*p),1.46*(1-.06*p),'env',-2-14*u,z=.14+5*g+2.5*math.sin(math.pi*u),ep=.10*(1-.6*p),r=.42,cb=(0,0),tr=lin(CO))
    x,y=case(1,1);tete('e2',T2)
    if t>=PZ[0]:poster(V,x-.4,y-2.05,t,a=-2)
    if t>=TD:
        g=(1-ph(t,TD,.24))**2;feuille(V,x+3.6,y-3.4,2.7,2.7,'un',12+40*g,z=.30+7*g,ep=.06,r=1.349,cb=(0,0),tr=lin(LA))
    if t>=TD+.32:
        g=(1-ph(t,TD+.32,.26))**2;feuille(V,x-1.3,y+2.35,6.2,1.15,'dl',-3-12*g,z=.36+6*g,ep=.05,cb=(0,0),tr=lin(CO),r=.08)
    x,y=case(1,2);tete('e3',T3,4.9)
    if t>=T3+.12:
        dx,dy,dz,r,b=arrive(t,T3+.12,-60,.45,17,4);poster(V,x-.2+dx,y-1.9+dy,t,z=.05+dz,a=2+r*.4,complet=True,e=1.12)
        R=rot(2);p=R@np.array([2.40,-4.28*1.12+.0,0])
        if TR<t<TS3+.12:V.append(box((x-.2+p[0]+.05,y-1.9+p[1],.30),3.3,2.1,.004,'jaune',mk='rond',R=R,r=0,tr=lin(JO),gl=.3,gr=0,ombre=False))
        if t>=TS3:
            g=(1-ph(t,TS3,.30))**2;q=R@np.array([0,-4.28*1.12,0]);feuille(V,x-.2+q[0],y-1.9+q[1]-12*g,AW*1.12,AW*1.12*160/900,'a_da2',2-16*g,z=.19+6*g,ep=.03,cb=(0,0),r=.01,gl=.6)
    if t>=TOK:
        g=(1-ph(t,TOK,.26))**2;s=ressort(t,TOK+.25,11,6);feuille(V,x+1.4,y+1.6,6.4,1.94,'ok',-5-12*g,z=.36+7*g+.08*abs(s),ep=.08,r=.45,cb=(0,0),tr=lin(LA))
    x,y=case(0,2)
    if t>=T4:dx,dy,dz,r,b=arrive(t,T4,80,.42,15,4);feuille(V,x+dx,y+4.75+dy,9.0,3.3,'e4',-1.4+r*.5,z=.05+dz,ep=.05,rx=b*.5)
    for i,(n,c,w,h,t0,sn,a,g_,gw,(ex,ey)) in enumerate(DE):
        if t<t0:continue
        x,y=case(*c);y+=-1.3 if i==0 else .5;dx,dy,dz,r,b=arrive(t,t0,sn,.48,17,5)
        if n[:4]=='tel:':tel(V,x+dx,y+dy,n[4:],a+r,w,z=.05+dz)
        elif n=='AFF':poster(V,x+dx,y+dy,0,z=.05+dz,a=a+r,complet=True,date='a_da2',e=1.12)
        else:feuille(V,x+dx,y+dy,w,h,n,a+r,z=.05+dz,ep=.045,rx=b*.5,cb=(.012,.012))
        if t>=t0+.40:
            g=1-S5(ph(t,t0+.40,.28));feuille(V,x+ex+2.4*g*(-1)**i,y+ey+(1.0 if i==0 else 0),gw,1.12,g_,3*(-1)**i+14*g,z=(.78 if n[:4]=='tel:' else .30)+1.6*g,ep=.05,cb=(0,0),r=.05,tr=lin({'g1':'#FBF6EC','g4':CO}.get(g_,NO)))
    if t>=FI+.55:
        u=ph(t,FI+.55,.42);l=(1-u)**1.8;s=ressort(t,FI+.97,10,5);feuille(V,0,-CH*1.5-44*l,17.2,17.2*16/13,'fin',-1.6-7*l,z=.75+22*l+.12*abs(s),ep=.12,cb=(.004,.004),tr=lin('#1D1B1E'),gl=.6,r=.5)
    return V
def vue(c,w,dx=0,dy=0,p=0,l=0,r=0):x,y=case(*c);return (x+dx,y+dy-.045*w,w,p,l,r)
CAM=[(vue((0,0),9.8,0,.3,-4,6,2),(0,-.1,-.05,2,-4,-1.4),0.),
 (T1-.45,.95,vue((0,1),10.4,0,.9,14,-9,-2.4),(0,0,-.10,-3,3,.8),0.),
 (TW+.1,1.0,vue((0,1),9.4,0,-.4,-8,5,1.2),(0,0,-.04,1.5,-1.5,-.4),0.),
 (T2-.35,.95,vue((1,1),12.4,0,-.2,16,10,3),(0,0,-.14,-4,-3.4,-1.),.10),
 (T3-.30,.95,vue((1,2),12.6,0,-.2,-13,-10,-2.6),(0,0,-.05,2,2,.6),.10),
 (TR-.30,.70,vue((1,2),8.6,.7,-4.6,12,-8,-2),(0,0,-.05,-2,2,.5),0.),
 (TOK-.25,.70,vue((1,2),12.2,0,-.2,6,7,2),(0,0,-.10,-2,-2,-.5),0.),
 (T4-.25,.95,vue((0,2),12.0,0,-.1,13,9,2.6),(0,0,-.16,-4,-3,-.9),.10),
 (T4+1.30,.85,vue((-1,2),10.4,0,.1,-13,11,2.6),(0,0,-.2,4,-3,-.8),.12),
 (T4+2.45,.85,vue((-1,3),10.8,0,.1,13,-11,-2.6),(0,0,-.2,-4,3,.8),.12),
 (T4+3.60,.85,vue((0,3),11.0,0,.1,-12,-9,-2.4),(0,0,-.2,4,3,.8),.12),
 (FI,1.25,(0,-CH*1.5-.4,31.4,0,0,0),(0,0,-.012,0,0,0),0.,.3),
 (FI+1.60,1.5,(0,-CH*1.5-1.0,22.5,0,0,0),(0,0,-.02,0,0,0),0.,0.)]
def cam(t):
    q=etapes(t,CAM);b=ressort(t,TOK+.25,9,7)*.10+(ressort(t,FI+.97,8,6)*.25 if t>FI else 0)
    for z in PZ[1:]:b+=ressort(t,z+.32,11,7)*.07
    q[1]+=b;q[5]+=b*1.5;ZC[0]=.1;LK[:]=[1.,.30,1.,1.];return q
if __name__=='__main__':film(scene,cam,DUR,moments=[T1,T1+.2,TW+DW-.35,TE,TE+.3,T2]+list(PZ)+[TD,TD+.32,T3,T3+.12,TS3,TOK,T4]+[d[4] for d in DE]+[d[4]+.4 for d in DE]+[FI+.55],avant=avant)
