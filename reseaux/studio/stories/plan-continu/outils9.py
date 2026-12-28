# Outils : quatre cases du symbole, quatre temps. Ce qui revient, l'audit, l'outil, et le plus : du temps.
from monde7 import *
im8=lambda n:cv2.imread(D7+('tm/' if n[0]=='m' or n=='entete' else 'tq/' if n!='fond' else 'to/')+n+'.png')
k=.0885;X=lambda x:(x-540)*k;Y=lambda y:(720-y)*k
CREM=lin('#EFE8DA');st('fond',im8('fond'))
for n,c in(('sar','#1F5F5B'),('rou','#B43B2B'),('vio','#5B37C6'),('creme','#F0E9DC')):
    h=[int(c[i:i+2],16) for i in(5,3,1)];st('c_'+n,np.full((8,8,3),h,np.uint8))
C1_,C2_,C3_,C4_=(X(369.5),Y(560)),(X(369.5),Y(900.5)),(X(709),Y(900.5)),(X(713),Y(563));CO=300*k
m=np.zeros((1200,1200),np.uint8);e=int(1200*61/147);cv2.rectangle(m,(600-e//2-10,0),(600+e//2+10,1200),255,-1);cv2.rectangle(m,(0,600-e//2-10),(1200,600+e//2+10),255,-1);ma('plus',m)
T1,T2,T3=3.35,6.9,10.65
TM=[round(T3+2.45*i,2) for i in range(4)];TR_=round(TM[3]+1.6,2);T4=round(TR_+3.7,2)
st('c_ecran',np.full((8,8,3),(221,236,244),np.uint8))
NN=('n_relancer','n_recopier','n_compter','n_chercher','n_rappeler','n_verifier','n_trier','n_ressaisir','n_relancer2','n_recopier2')
for n in NN:st(n,im8(n))
AN={'fi':[im8(f'fi{i:02d}') for i in range(72)],**{f'm{k_}':[im8(f'm{k_}_{i:02d}') for i in range(48)] for k_ in(1,2,3,4)},'se':[im8(f'se{i:02d}') for i in range(36)]};DA={'fi':T2-.02,**{f'm{i+1}':TM[i]+.02 for i in range(4)},'se':T4+1.12};_n={}
AS={n:1. for n in NN};AS.update(fi=1.3,se=1240/1080)
OB=[]
def aj(g,n,c,x,y,w,a,t,z,**o):OB.append(dict(g=g,n=n,c=c,x=c[0]+x,y=c[1]+y-1.35,w=w,a=a,t=t,z=z,sg=1 if len(OB)%2 else -1,**o))
# 1. les memes taches, sur tous les bureaux
for i,(n,x,y,a) in enumerate((('n_trier',-6.4,3.7,7),('n_ressaisir',6.5,.4,-8),('n_relancer',-2.45,6.1,-4),('n_recopier',2.35,5.7,3.5),('n_compter',-2.6,1.75,3),('n_chercher',2.5,1.5,-3),('n_rappeler',-2.2,-2.6,-3),('n_verifier',2.45,-2.7,4),('n_ressaisir',-6.6,-1.8,-6),('n_trier',6.6,5.2,5))):aj('pap',n,C1_,x,y,4.5,a,T1-.55+.15*i,.16+.035*i)
aj('pap','n_relancer2',C1_,-1.7,4.3,4.9,5.,T1+1.42,.56);aj('pap','n_recopier2',C1_,1.75,.0,4.9,-5.,T1+1.78,.62)
# 2. la fiche se remplit
aj('pap','n_chercher',C2_,-5.6,-3.2,4.3,9,T2-.75,.16);aj('pap','n_relancer',C2_,5.3,6.6,4.3,-8,T2-.65,.19);aj('pap','fi',C2_,0,1.15,8.7,-2.2,T2-.48,.30)
# 3. l'outil : un panneau, quatre modules. Chaque note se retourne et devient la fonction
PW,PH=21.9,25.2;st('entete',im8('entete'));MC=[(C3_[0]-5.27,C3_[1]+4.25),(C3_[0]+5.27,C3_[1]+4.25),(C3_[0]+5.27,C3_[1]-6.75),(C3_[0]-5.27,C3_[1]-6.75)]
MN=('n_relancer','n_recopier','n_compter','n_chercher');MA=(-4,5,-6,4)
def panneau(V,t):
    if t<T1+1.2:return      # le symbole s'ouvre vide
    x,y=C3_;V.append(box((x,y,.155),PW+.5,PH+.5,.20,None,r=1.15,tr=lin('#2a2a2e'),gl=1.6));V.append(box((x,y,.36),PW,PH,.012,'c_ecran',r=.95,tr=CREM,gl=.5));V.append(box((x,y+PH/2-1.25,.374),20.6,1.99,.004,'entete',r=0,tr=CREM,gl=.4))
    for i,(c,n) in enumerate(zip(MC,MN)):
        u=S5(ph(t,TM[i]-.45,.68));si=abs(math.sin(math.pi*u)) if 0<u<1 else 0.
        if u<.5:f=1+1.0*u*2*.6;V.append(box((c[0],c[1],.38+2.55*f*si),4.9*f,4.9*f,.03,n,R=rot(MA[i]*(1-u),ry=-180*u),r=0,tr=CREM,gl=.65))
        else:f=.80+.20*(u-.5)*2;V.append(box((c[0],c[1],.38+5.15*f*si),10.1*f,10.9*f,.10,f'm{i+1}',R=rot(MA[i]*(1-u),ry=180-180*u),r=.62*f,tr=CREM,gl=.6))
# 4. la semaine se vide
aj('pap','se',C4_,0,1.6,9.0,-1.6,T4-.50,.20)
SE=[('n_relancer',0,0),('n_recopier',1,0),('n_compter',2,1),('n_chercher',3,0),('n_rappeler',4,1),('n_ressaisir',0,2),('n_verifier',1,3),('n_relancer',2,3),('n_recopier',3,2),('n_trier',4,3),('n_compter',1,1.5),('n_chercher',3,4),('n_relancer',4,4.3),('n_rappeler',0,4.2),('n_recopier',2,4.6)]
rg=np.random.default_rng(3);R0=rot(-1.6)[:2,:2]
for i,(n,c,r) in enumerate(SE):
    p=R0@np.array([(60+c*196+88-540)/120.,(620-(345+r*150))/120.]);aj('pap',n,C4_,p[0],1.6+p[1],1.62,rg.uniform(-6,6),T4-.42+.012*i,.27+.012*(i%5),part=T4+.42+.055*((i*7)%15),petit=1)
FIN=round(T4+2.85,2);VUE=Etapes([(C1_[0],C1_[1],10.4),(C2_[0],C2_[1],10.4),*[(c[0],c[1],10.9) for c in MC],(C3_[0],C3_[1]-.2,25.5),(C4_[0],C4_[1],10.8)],[(T2-1.3,1.35),(T3-1.3,1.35),*[(q-1.0,1.05) for q in TM[1:]],(TR_-.1,1.25),(T4-1.3,1.35)])
def scn(t,V,q):
    w=q[2];V.append(box((0,Y(843.5),-.02),1080*k,1687*k,.10,'fond',r=4.4,tr=lin('#1a1715'),gl=.2))
    for c,n in((C1_,'c_sar'),(C2_,'c_rou'),(C3_,'c_vio')):V.append(box((c[0],c[1],.085),CO,CO,.07,n,r=1.1,tr=CREM,gl=.45))
    V.append(box((C4_[0],C4_[1],.085),CO,CO,.07,'c_creme',mk='plus',r=0,tr=CREM,gl=.45))
    panneau(V,t)
    for o in OB:
        if t<o['t'] or max(abs(o['x']-q[0]),abs(o['y']-q[1])/1.8)>w*.5+8+w*.06:continue
        sg=o['sg'];x,y,z,W_=o['x'],o['y'],o['z'],o['w'];l,ex,ey,ez,er=entree(t,o['t'],sg);a=o['a']+er
        if 'part' in o:
            u=ph(t,o['part'],.55)
            if u>=1:continue
            v=u**2.4;x+=14*v*sg;y+=(3.5 if y>o['c'][1]+.2 else -3.)*v;z+=1.1*min(1.,u*3)*u+.8*v;a+=26*v*sg
        x+=ex;y+=ey;z+=ez
        if o['g']=='tel':
            h=W_*1298/600;p=W_/4.55;R=rot(a,rx=-5*l,ry=4*l*sg);V.append(box((x,y,z),W_+.42*p,h+.42*p,.34*p,None,R=R,r=.78*p,tr=lin('#2a2a2e'),gl=2.2));V.append(box((x,y,z+.34*p),W_,h,.014,o['n'],R=R,r=.60*p,tr=NOIR,gl=1.4,em=.82))
            i_=R@np.array([0,h/2-.33*p,0]);V.append(box((x+i_[0],y+i_[1],z+i_[2]+.34*p+.012),1.36*p,.38*p,.006,None,R=R,r=.1899*p,tr=lin('#050506'),gl=.8));continue
        V.append(box((x,y,z),W_,W_*AS[o['n']],.03,o['n'],R=rot(a,rx=-5*l,ry=4*l*sg),r=0,tr=CREM,gl=.65,cb=(.034*sg,.030) if o['n'][:2]=='n_' else (.016*sg,.014)))
def prep(t):
    for n,L_ in AN.items():
        i=int(min(len(L_)-1,max(0,(t-DA[n])*30)))
        if _n.get(n)!=i:_n[n]=i;st(n,L_[i])
H_=[None];_old=Chemin.__init__
def _ini(s):_old(s);H_[0]=s
Chemin.__init__=_ini
prep(0)
print('temps',T1,T2,TM,TR_,T4,FIN,round(FIN+8.3,2),flush=True)
H=Histoire('outils',1080*k,0.,Y(843.5),scn,lambda t:VUE(H_[0],t),FIN,prep=prep,zs=.35,bouge=lambda t:any(o['t']-.02<=t<o['t']+.35 for o in OB) or any(q-.5<t<q+.28 for q in TM) or T4+.4<t<T4+1.8)
DUR=H.DUR;rendu=H.rendu
if __name__=='__main__':H.outil(sys.argv)
