"""Réel 2 : « Où en est l'affiche ? ». Un bureau couvert de notes, puis tout se range dans l'espace client."""
from outils_reel import *
P=O.Presse().__enter__()
JA='#FFD98A';RO='#FFB59E'
NT=[('n0','Où en est<br>l’affiche ?',CR,'#1D1A20',118,1),('n1','Rappeler<br>Hélène !!',JA,VIO,150,0),('n2','mot de passe<br>Facebook = ?',RO,VIO,122,0),('n3','logo : dans<br>un mail<br>de mars',JA,VIO,128,0),('n4','14 h ou<br>14 h 30 ?',LA,'#1D1A20',160,0),('n5','photo floue,<br>redemander',CR,VIO,126,0),('n6','qui valide ??',JA,VIO,140,0),('n7','bulletin :<br>J - 6',RO,VIO,170,0),('n8','flyer du loto<br>(encore)',LA,'#1D1A20',122,0),('n9','changer<br>l’horaire<br>du site',CR,VIO,128,0)]
for n,t,c,k,f,g in NT:
    if g:h=f'<h1 class="x" style="left:56px;top:190px;font-size:150px;line-height:.92;letter-spacing:-.055em">Où en est</h1><i class="x" style="left:62px;top:340px;font-size:130px;line-height:1">l’affiche{NB}?</i>'
    else:
        l=t.count('<br>')+1;f=f*1.16;h=M(40,300-l*f*.42,t,f,k,-3,.80,ex=f'-webkit-text-stroke:4.5px {k}')
    tx(P,n,h,700,700,z=1.5,fond=c)
def fic(n,a,b,corps,fond=CR,k=N,H_=1160):tx(P,n,f'<h1 class="x" style="left:56px;top:52px;font-size:128px;line-height:.92;letter-spacing:-.05em;color:{k}">{a}</h1><i class="x" style="left:62px;top:172px;font-size:82px;line-height:1.05;color:{k}">{b}</i>'+corps,900,H_,fond=fond)
def bulle(x,y,w,h,t,c,k,fs=44,g=0):return bloc(x,y,w,h,c,34,f'border-bottom-{"left" if g else "right"}-radius:8px;')+T(x+34,y+26,t,fs,k)
def ent(n,a,b,fond,H_=330,k=N):tx(P,n,f'<h1 class="x" style="left:50px;top:40px;font-size:136px;line-height:.92;letter-spacing:-.055em;color:{k}">{a}</h1><i class="x" style="left:58px;top:174px;font-size:90px;line-height:1.05;color:{k}">{b}</i>',900,H_,fond=fond)
ent('f1','Tout arrive','au même endroit',CR);ent('f2','Le prix','avant de commencer',CR);ent('f3','Votre équipe','jusqu’à 25 personnes',CR)
for n,i,a,b,c in (('l1','affiche','L’affiche','à relire',CO),('l2','site','L’horaire','publié',LA),('l3','papier','Le bulletin','en cours',JA),('l4','photo','Le logo','rangé',SA)):
    tx(P,n,SVG(ic(i,40,40,1.05,p='#FBF6EC'),860,176)+B(168,52,a,66)+f'<div style="position:absolute;right:36px;top:42px;height:92px;padding:0 34px;border-radius:46px;background:{c};font:800 48px/88px Br;letter-spacing:-.03em">{b}</div>',860,176,fond='#FBF6EC')
def past(n,a,b,c,k):tx(P,n,f'<div style="position:absolute;width:300px;top:22px;text-align:center;font:800 170px/1 Br;letter-spacing:-.06em;color:{k}">{a}</div><div style="position:absolute;width:300px;top:186px;text-align:center;font:800 52px/1 Br;letter-spacing:-.03em;color:{k}">{b}</div>',300,300,fond=c)
past('u4','4','unités',NO,'#FBF6EC');past('u1','1','unité',LA,'#1D1A20')
for n,q,c,k in (('e1','M',CO,N),('e2','Y',NO,'#FBF6EC'),('e3','G',LA,N),('e4','J','#FBF6EC',N),('e5','A',JA,N)):tx(P,n,f'<div style="position:absolute;width:300px;top:62px;text-align:center;font:800 170px/1 Br;letter-spacing:-.04em;color:{k}">{q}</div>',300,300,fond=c)
tx(P,'dec','<div class="x" style="left:0;width:860px;top:32px;text-align:center;font:800 68px/1 Br;letter-spacing:-.045em;color:#FBF6EC">Une seule personne décide</div>',860,136,fond=NO)
tx(P,'f4',f'<h1 class="x" style="left:56px;top:52px;font-size:128px;line-height:.92;letter-spacing:-.05em;color:#FBF6EC">Un mot suffit</h1><i class="x" style="left:62px;top:172px;font-size:82px;line-height:1.05;color:#FBF6EC">pour publier</i>'+bulle(60,350,640,190,'Votre affiche est prête.<br>On publie{0}?'.format(NB),'#3A3739','#FBF6EC',52,1),900,1160,fond='#1D1B1E')
tx(P,'ok',f'<div class="x" style="left:0;width:560px;top:34px;text-align:center;font:800 96px/1 Br;letter-spacing:-.05em;color:#1D1A20">D’accord{NB}!</div>',560,170,fond=LA)
tx(P,'pu',SVG(coche(54,92,1.25,'#1D1A20',16),560,170)+f'<div class="x" style="left:170px;top:40px;font:800 84px/1 Br;letter-spacing:-.05em;color:#1D1A20">Publié</div>',500,170,fond=CO)
tx(P,'fin',SVG(logo(60,40,.86,'#FBF6EC'),1300,1600)+'<h1 class="x" style="left:92px;top:790px;font-size:150px;line-height:.95;letter-spacing:-.05em;color:#FBF6EC">Un espace client</h1><i class="x" style="left:100px;top:934px;font-size:140px;line-height:1;color:#FBF6EC">compris pour tous</i>'+B(100,1180,f'Dès 490{NB}€ par mois',74,'#FF8A6B')+B(100,1276,'Premier mois sans engagement',74,'#FBF6EC')+B(100,1410,'fill.studioes.fr',74,'#B8A4FF'),1300,1600,fond='#1D1B1E')
for a,b in (('kak','x-kakemono'),('sto','ro-dstory'),('pub','ro-recrute'),('bul','x-bulletin'),('car','x-carte'),('vox','x-voeux')):TX['r_'+a]=tximg(a,b)
P.__exit__()
D_=Damier({(-1,-1):CO,(0,-1):LA,(1,-1):SA,(-2,0):LA,(2,0):CO,(-2,1):SA,(2,1):LA,(-2,2):LA,(2,2):NO,(-2,3):NO,(2,3):CO,(-2,4):CO,(-1,4):LA,(0,4):NO,(1,4):SA,(2,4):LA,(-1,0):CO,(0,0):SA,(1,0):NO,(-1,1):NO,(0,1):LA,(1,1):CO,(-1,2):CO,(0,2):NO,(1,2):SA,(-1,3):SA,(0,3):CO,(1,3):LA})
TAB[:]=lin('#232022')
Z0=case(0,0)
# les notes : position au départ, arrivée, puis la case où chacune se range
NO_=[('n0',(0,0,-2),5.9,-9),('n1',(-2.9,4.6,-9),4.1,.55),('n2',(2.9,4.3,7),4.1,.80),('n3',(-3.2,-4.4,6),4.1,1.05),('n4',(3.0,-4.2,-8),4.1,1.28),('n5',(.1,6.2,4),4.0,1.50),('n6',(-.2,-6.3,-5),4.0,1.70),('n7',(-4.3,.3,12),3.9,1.88),('n8',(4.4,.2,-11),3.9,2.04),('n9',(1.4,-3.0,14),3.9,2.20)]
TR=3.0                                # tout se range
DOS=(0,1)                              # la pile se glisse sous la première fiche
F1,F2,F3,F4=4.1,7.0,9.75,12.6
FC=[('f1',(0,1),F1,90),('f2',(1,1),F2,0),('f3',(1,2),F3,-60),('f4',(0,2),F4,180)]
TO,TPU=F4+1.45,F4+2.45
FI=17.0;DUR=21.6
RV=[('kak',(-1,2),5.6,TPU+.30,150,-3),('tel:sto',(-1,3),4.9,TPU+.50,200,4),('pub',(0,3),7.0,TPU+.70,-90,-4),('bul',(1,3),8.9,TPU+.9,-30,3)]
def scene(t):
    V=[];D_(V)
    for n,c,w,a in (('car',(-1,0),7.2,5),('vox',(1,0),8.6,-4)):x,y=case(*c);feuille(V,x,y,w,w*TX['r_'+n],n,a)
    xd,yd=case(*DOS)
    for i,(n,(px,py,a),w,t0) in enumerate(NO_):
        if t<t0:continue
        if n=='n0':dx=dy=dz=r=b=0
        else:dx,dy,dz,r,b=arrive(t,t0,[40,150,-30,200,100,-100,170,10,-60][i-1],.34,15,3.4)
        s=TR+.045*(9-i);q=S5(ph(t,s,.62));X=(Z0[0]+px+dx)*(1-q)+(xd+.05*i)*q+17*S5(ph(t,F1-.12,.5));Y=(Z0[1]+py+dy)*(1-q)+(yd+.06*i)*q
        if q>=1 and t>F1+.6:continue
        lv=t0 if n!='n0' else -9;tr=.10*math.sin(t*3+i)*(1-q)
        feuille(V,X,Y,w,w,n,a*(1-q)+(i*7%11-5)*q+r+tr,z=(.05+.028*i if n!='n0' else .34)+dz+2.2*math.sin(math.pi*q),ep=.02,cb=(.006*(-1)**i,.05),rx=b*.6-22*math.sin(math.pi*q),gl=.4)
    for i,(n,c,t0,sn) in enumerate(FC):
        if t<t0:continue
        x,y=case(*c);dx,dy,dz,r,b=arrive(t,t0,sn,.46,16,5);feuille(V,x+dx,y+dy+(0 if n=='f4' else 4.2),9.0,11.6 if n=='f4' else 3.3,n,[-1.5,2,-2,1.4][i]+r,z=(.42 if n=='f1' else .05)+dz,ep=.05,rx=b*.6,cb=(.010*(-1)**i,.010),tr=lin('#1D1B1E') if n=='f4' else None)
    x,y=case(0,1)
    for i in range(4):
        t0=F1+.42+.24*i
        if t>=t0:dx,dy,dz,r,b=arrive(t,t0,[180,0][i%2],.42,15,2.5);feuille(V,x+dx,y+dy+1.1-2.0*i,8.6,1.76,f'l{i+1}',[1.2,-1.4,.8,-1][i]+r*.4,z=(.42 if i==0 else .40)+dz,ep=.05,r=.3,rx=b*.4,cb=(0,.01))
    x,y=case(1,1)
    for k,(n,ox,oy,w,a,t0,u,ux,uy) in enumerate((('r_kak',-2.2,-1.9,4.3,-4,F2+.35,'u4',-.2,-5.7),('r_pub',2.4,-1.5,4.3,5,F2+.65,'u1',3.7,-4.1))):
        if t>=t0:dx,dy,dz,r,b=arrive(t,t0,[-150,-20][k],.45,15,4);feuille(V,x+ox+dx,y+oy+dy,w,w*TX[n],n[2:],a+r,z=.05+dz,rx=b*.5)
        if t>=t0+.62:
            g=(1-ph(t,t0+.62,.22))**2;feuille(V,x+ux,y+uy,2.5,2.5,u,-10+30*g+20*k,z=.12+6*g,ep=.05,r=1.249,cb=(0,0),tr=lin(NO if u=='u4' else LA))
    x,y=case(1,2)
    for k,(ox,oy,s_) in enumerate(((-2.7,.4,3.5),(1.3,.9,3.1),(-.5,-2.6,3.1),(3.2,-1.9,2.8),(-3.6,-3.4,2.5))):
        t0=F3+.36+.15*k
        if t>=t0:
            g=(1-ph(t,t0,.30))**2;q=ressort(t,t0+.28,10,6)*.12;feuille(V,x+ox,y+oy,s_,s_,f'e{k+1}',[-6,8,4,-9,12][k]+40*g,z=.05+.03*k+7*g+abs(q),ep=.10,r=s_/2*.999,cb=(0,0),tr=lin([CO,NO,LA,'#FBF6EC',JA][k]))
    if t>=F3+1.5:g=(1-ph(t,F3+1.5,.26))**2;feuille(V,x+.1,y-5.6,8.2,1.30,'dec',-3-12*g,z=.36+6*g,ep=.05,tr=lin(NO),r=.1,cb=(0,0))
    x,y=case(0,2)
    if t>=TO:
        u=ph(t,TO,.30);g=(1-u)**2;s=ressort(t,TO+.28,11,6);feuille(V,x+1.0+15*g,y-.75,6.1,1.85,'ok',-3-10*g,z=.12+5*g+.08*abs(s),ep=.07,tr=lin(LA),r=.42,cb=(0,0))
    if t>=TPU:
        u=ph(t,TPU,.26);g=(1-u)**2;feuille(V,x-1.3-15*g,y-3.6,5.2,1.77,'pu',4+14*g,z=.12+7*g,ep=.07,tr=lin(CO),r=.42,cb=(0,0))
    for i,(n,c,w,t0,sn,a) in enumerate(RV):
        if t<t0:continue
        x,y=case(*c);dx,dy,dz,r,b=arrive(t,t0,sn,.5,17,5)
        if n[:4]=='tel:':tel(V,x+dx,y+dy,n[4:],a+r,w,z=.05+dz)
        else:feuille(V,x+dx,y+dy,w,w*TX['r_'+n],n,a+r,z=.05+dz,ep=.045,rx=b*.5,cb=(.012,.012))
    if t>=FI+.55:
        u=ph(t,FI+.55,.42);l=(1-u)**1.8;s=ressort(t,FI+.97,10,5);feuille(V,0,-CH*1.5-44*l,17.2,17.2*16/13,'fin',-1.6-7*l,z=.75+22*l+.12*abs(s),ep=.12,cb=(.004,.004),tr=lin('#1D1B1E'),gl=.6,r=.5)
    return V
def vue(c,w,dx=0,dy=0,p=0,l=0,r=0):x,y=case(*c);return (x+dx,y+dy-.045*w,w,p,l,r)
CAM=[(vue((0,0),7.2,0,0,0,4,2),(0,0,.02,0,-2,-1),0.),
 (.40,2.0,vue((0,0),13.3,0,0,16,-8,-4),(0,0,.0,-2,3,2),0.),
 (TR-.10,.95,vue((0,1),12.4,0,.6,-6,4,1),(0,0,-.3,0,-3,-1),.10),
 (F1+.10,.70,vue((0,1),9.8,0,.6,8,-6,-1.6),(0,0,-.05,-3,2.5,.8),0.),
 (F1+1.45,.9,vue((0,1),10.4,0,-.2,-12,9,2),(0,0,-.2,3,-3,-.6),0.),
 (F2-.15,.85,vue((1,1),10.8,0,.3,13,11,2.4),(0,0,-.2,-3,-4,-.9),.12),
 (F3-.15,.85,vue((1,2),10.6,0,.4,-13,9,-2.2),(0,0,-.2,3.6,-3,.9),.12),
 (F4-.15,.85,vue((0,2),10.2,0,.5,11,-9,-2.2),(0,0,-.2,-3,3,.8),.12),
 (TPU+.25,.95,vue((-.5,2.5),24.,0,0,16,5,3),(0,0,-.10,-3,-2,-1),.0),
 (FI,1.25,(0,-CH*1.5-.4,31.4,0,0,0),(0,0,-.012,0,0,0),0.,.3),
 (FI+1.60,1.5,(0,-CH*1.5-1.0,22.5,0,0,0),(0,0,-.02,0,0,0),0.,0.)]
def cam(t):
    q=etapes(t,CAM);b=ressort(t,TO+.28,9,7)*.10+(ressort(t,FI+.97,8,6)*.25 if t>FI else 0);q[1]+=b;q[5]+=b*1.5;ZC[0]=.1;LK[:]=[1.,.30,1.,1.];return q
if __name__=='__main__':film(scene,cam,DUR,moments=[n[3] for n in NO_[1:]]+[F1+.42,F1+.9,F2+.4,F2+.98,F2+1.27,F3+.36,F3+.8,F3+1.5]+[TR,TR+.4]+[f[2] for f in FC]+[TO,TPU]+[r[3] for r in RV]+[FI+.55])
