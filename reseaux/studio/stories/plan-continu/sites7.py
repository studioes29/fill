# Sites : la fenetre de la carte se remplit de vrais sites, et de ce qu'on y fait
from monde7 import *
S_='/home/claude/repos/site/projets/';A_='/home/claude/m2/a/'
im8=lambda n:cv2.imread(D7+'ts/'+n)
k=.0885;X=lambda x:(x-540)*k;Y=lambda y:(720-y)*k
st('fond',im8('fond.png'));CREM=lin('#EFE8DA');st('creme',np.full((8,8,3),(0xDC,0xE9,0xF0),np.uint8));st('gris',np.full((8,8,3),(0x3a,0x34,0x32),np.uint8))
for n,c in(('ro',(0x5f,0x6a,0xee)),('ja',(0x4f,0xbd,0xf5)),('ve',(0x54,0xc4,0x61))):st('p_'+n,np.full((8,8,3),c,np.uint8))
for i in range(13):st(f'ad{i:02d}',im8(f'ad{i:02d}.png'))
for n in('b_soute','b_ker','b_scene','b_fill','b_gros'):st(n,im8(n+'.png'))
def cov(x,w,h,px=.5,py=0.):
    q=max(w/x.shape[1],h/x.shape[0]);x=cv2.resize(x,None,fx=q*1.0005,fy=q*1.0005,interpolation=cv2.INTER_AREA if q<1 else cv2.INTER_CUBIC);a=int((x.shape[1]-w)*px);b=int((x.shape[0]-h)*py);return x[b:b+h,a:a+w]
P=lambda f:im8('ps/045.jpg') if f=='ps' else im8(f[1:]+'.png') if f[:3]=='pe_' else cv2.imread(S_+f)
# ---------- films
class Film7:
    def __init__(s,n,f,d,v,taille):
        s.n,s.d,s.v,s.t=n,d,v,taille;s.k=-1;s.pos=-1
        if os.path.isdir(f):s.L=[f+'/'+q for q in sorted(os.listdir(f))];s.N=len(s.L);s.c=None
        else:s.c=cv2.VideoCapture(f);s.N=int(s.c.get(7))
        s.aller(0)
    def aller(s,t):
        i=int(min(s.N-2,max(0,s.d*30+max(0,t)*30*s.v)))
        if i==s.k:return
        s.k=i
        if s.c is None:x=cv2.imread(s.L[i])
        else:
            if i<s.pos or i>s.pos+60:s.c.set(1,i);s.pos=i-1
            while s.pos<i:s.c.grab();s.pos+=1
            x=s.c.retrieve()[1]
        st(s.n,cov(x,*s.t,.5,.5))
class Suite:      # ecrans qui defilent dans le telephone
    def __init__(s,n,L_,TT):s.n,s.L,s.T,s.k=n,[cov(x,600,1298) for x in L_],TT,None;s.aller(0)
    def aller(s,t):
        p=sum(S5(ph(t,a,.5)) for a in s.T);p=round(p*600)/600.
        if p==s.k:return
        s.k=p;i=min(int(p),len(s.L)-1);q=int(round((p-i)*600));st(s.n,np.hstack([s.L[i],s.L[i+1]])[:,q:q+600] if q else s.L[i])
SC=lambda n:cv2.imread(D7+n)
F_GT=Film7('v_gt',A_+'gt/tb',.9,1.0,(600,1298));F_CA=Film7('v_ca',D7+'ts/ps',0.,1.0,(1600,1000))
T2,T3,T4,T5=7.05,11.95,17.0,21.3
F_SO=Suite('v_so',[SC('m/m-agenda.webp'),SC('t/e_s2.png')],[T2+2.15]);F_PT=Suite('v_pt',[im8(f'e_ke{i}.png') for i in(0,1,'2a',3)],[T3+.42,T3+1.42,T3+2.72])
st('carte',im8('billet.png'))
for n,f in(('w_soute','la-soute/img/d-accueil.webp'),('w_pt',None),('w_fill','fill/img/d-accueil.webp'),('w_gros','gros-temps/img/fenetre.webp')):st(n,cov(P(f) if f else im8('w_ker.png'),1600,1000))
# ---------- scene
bx0,bx1=X(210),X(869);BAR=((bx0+bx1)/2,(Y(444)+Y(590))/2,bx1-bx0,Y(444)-Y(590));BLO=((bx0+bx1)/2,(Y(615)+Y(1016))/2,bx1-bx0,Y(615)-Y(1016))
m=np.full((802,1318),255,np.uint8);cv2.rectangle(m,(242,232),(1086,570),0,-1);ma('bloc',m)
E2,E3,E4,E5=(-20.4,-5.6),(-7.2,-14.6),(6.6,-4.4),(20.6,-13.6)
OB=[]
def aj(g,n,x,y,w,a,t,z,**o):OB.append(dict(g=g,n=n,x=x,y=y,w=w,a=a,t=t,z=z+(0 if 'petit' in o else .28),sg=1 if len(OB)%2 else -1,**o))
aj('tel','v_gt',E2[0]-2.55,E2[1]+.35,4.75,-2.4,T2-.55,.40);aj('tel','v_so',E2[0]+2.75,E2[1]-.65,4.6,2.8,T2+1.35,.46)
aj('tel','v_pt',E3[0],E3[1],5.5,-1.6,T3-.55,.42)
aj('fen','v_ca',E4[0],E4[1]+2.9,9.7,-1.5,T4-.55,.40,b='b_scene');aj('pap','carte',E4[0]+.3,E4[1]-3.7,8.2,4.,T4+1.45,.62,r=.06)
for i,(n,b,dx,dy,a) in enumerate((('w_soute','b_soute',-.5,4.5,-3.),('w_pt','b_ker',.55,1.3,2.6),('w_fill','b_fill',-.35,-1.9,-2.),('w_gros','b_gros',.35,-4.9,1.8))):aj('fen',n,E5[0]+dx,E5[1]+dy,9.0,a,T5-.5+.62*i,.40+.07*i,b=b)
PET=[('tel',f) for f in('la-soute/img/tel-concert.webp','pe_ke1','fill/img/tel-accueil.webp','la-soute/img/tel-reserver.webp','fill/img/tel-espace.webp','pe_ke3')]+[('fen',f) for f in('fill/img/d-fonctionnement.webp','ps','gros-temps/img/lire.webp','la-soute/img/site.webp','gros-temps/img/toit.webp','fill/img/d-simulateur.webp','gros-temps/img/chambre.webp')]
rg=np.random.default_rng(11);pos=[];i=0
for r in range(5):
    for c in range(9):
        x=bx0+3.4+c*6.5+(r%2)*2.2+rg.uniform(-.4,.4);y=Y(615)-3.8-r*7.0+rg.uniform(-.4,.4)
        if x>bx1-3 or y<Y(1016)+2.5:continue
        g,f=PET[(i*5+r)%len(PET)];n='pp%d'%((i*5+r)%len(PET));i+=1
        if n not in ID:st(n,cov(P(f),600,1298) if g=='tel' else cov(P(f),1000,625))
        d,e=min((math.hypot(x-p[0],(y-p[1])*.8),e) for e,p in enumerate((E2,E3,E4,E5)));aj(g,n,x,y,3.1 if g=='tel' else 6.6,rg.uniform(-8,8),(T2,T3,T4,T5)[e]-1.35+rg.uniform(0,.9),.12+.05*(i%4),b={'l':'b_soute','g':'b_gros','p':'b_scene','f':'b_fill'}[f[0]],petit=1)
print('petits',i,flush=True)
FIN=25.15;VUE=Etapes([(-10.8,BAR[1]-.3,20.),(-5.0,BAR[1]-.3,30.5),(*E2,11.4),(*E3,9.9),(E4[0],E4[1]-.2,11.3),(E5[0],E5[1]-.3,11.2)],[(3.5,2.0),(T2-1.25,1.45),(T3-1.3,1.35),(T4-1.3,1.35),(T5-1.3,1.35)])
def objet(V,o,t,w):
    if t<o['t']:return
    sg=o['sg'];l,ex,ey,ez,er=entree(t,o['t'],sg);R=rot(o['a']+er,rx=-5*l,ry=4*l*sg);x,y,z=o['x']+ex,o['y']+ey,o['z']+ez
    if o['g']=='tel':
        h=o['w']*1298/600;q=o['w']/4.55;V.append(box((x,y,z),o['w']+.42*q,h+.42*q,(.20 if 'petit' in o else .36)*q,None,R=R,r=.78*q,tr=lin('#2a2a2e'),gl=2.2));V.append(box((x,y,z+(.20 if 'petit' in o else .36)*q),o['w'],h,.014,o['n'],R=R,r=.60*q,tr=NOIR,gl=1.4,em=.82))
        if o['n'] in('v_gt','v_so','v_pt'):i_=R@np.array([0,h/2-.30*q,0]);V.append(box((x+i_[0],y+i_[1],z+i_[2]+.376*q+.012),1.36*q,.38*q,.006,None,R=R,r=.1899*q,tr=lin('#050506'),gl=.8))
    elif o['g']=='fen':
        W_=o['w'];h=W_*.625;b=W_*.06;V.append(box((x,y,z),W_+.16,h+b+.16,.10,None,R=R,r=.26,tr=lin('#F6F3EC'),gl=1.));d=R@np.array([0,-b/2,0]);V.append(box((x+d[0],y+d[1],z+d[2]+.10),W_,h,.012,o['n'],R=R,r=.0,tr=CREM,gl=1.2,em=.7));d=R@np.array([0,h/2,0]);V.append(box((x+d[0],y+d[1],z+d[2]+.10),W_,b,.012,o['b'],R=R,r=0,tr=CREM,gl=.8,em=.3))
    else:
        h=o['w']*im_carte;V.append(box((x,y,z),o['w'],h,.05,o['n'],R=R,r=o['r'],tr=CREM,gl=1.6))
im_carte=(lambda x:x.shape[0]/x.shape[1])(im8('billet.png'))
def scn(t,V,q):
    w=q[2];V.append(box((0,Y(843.5),-.02),1080*k,1687*k,.10,'fond',r=4.4,tr=lin('#1a1715'),gl=.2))
    V.append(box((BAR[0],BAR[1],.085),BAR[2],BAR[3],.05,'creme',r=1.2,tr=CREM,gl=.5));V.append(box((BLO[0],BLO[1],.085),BLO[2],BLO[3],.03,'creme',mk='bloc',r=0,tr=CREM,gl=.5))
    for i,n in enumerate(('ro','ja','ve')):V.append(disque(BAR[0]-BAR[2]/2+2.6+2.35*i,BAR[1],.135,.82,'p_'+n,e=.06,tr=lin('#888888'),gl=.8))
    c=int(cl((t-3.15)/1.75)*12+.001);V.append(box((3.6,BAR[1],.135),46.,46*330/2200,.10,f'ad{c:02d}',r=46*330/4400*.999,tr=lin('#ffffff'),gl=.6))
    for o in OB:
        if max(abs(o['x']-q[0]),abs(o['y']-q[1])/1.8)>w*.5+8+w*.06:continue
        objet(V,o,t,w)
EK=[0];JO=[cov(im8(f'e_ke{i}.png'),600,1298) for i in('2a','2b','2')]
def prep(t):
    if T2-1<t<T3+.5:F_GT.aller(t-T2+.2);F_SO.aller(t)
    if T3-1<t<T4+.5:
        e_=2 if t>T3+2.42 else 1 if t>T3+2.10 else 0
        if e_!=EK[0]:EK[0]=e_;F_PT.L[2]=JO[e_];F_PT.k=None
        F_PT.aller(t)
    if T4-1<t<T5+.5:F_CA.aller(t-T4-.05)
H_=[None];_old=Chemin.__init__
def _ini(s):_old(s);H_[0]=s
Chemin.__init__=_ini
H=Histoire('sites',1080*k,0.,Y(843.5),scn,lambda t:VUE(H_[0],t),FIN,prep=prep,zs=.35,bouge=lambda t:any(o['t']-.02<=t<o['t']+.30 for o in OB if 'petit' not in o))
for f in(F_GT,F_SO,F_PT,F_CA):f.k=None;f.aller(0)
DUR=H.DUR;rendu=H.rendu
if __name__=='__main__':H.outil(sys.argv)
