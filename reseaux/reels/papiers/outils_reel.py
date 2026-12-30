"""Moteur des réels Fill « plan continu » (30 décembre 2026). La caméra traverse un grand damier de papiers aux couleurs de Fill.
Rendu par r8.so (lancer de rayons, reseaux/studio/stories/plan-continu/r8.c). Voir LISEZMOI.md."""
import os,sys,math
ICI=os.path.dirname(os.path.abspath(__file__));RAC=os.path.abspath(ICI+'/../../..')
sys.path[:0]=[ICI,RAC+'/reseaux/papier/posts',RAC+'/reseaux/papier','/home/claude/v7']
_a=sys.argv[1:];sys.argv=['x']
import outils as O,papier as PP,base8 as B8
sys.argv=['x']+_a
from outils import titre,T,B,M,filet,bloc,image as img_,SVG,SV,ic,logo,LOGO,N,CR,NB,S as trait,cercle,coche
from base8 import *
from base8 import image as rendre_image
SITE=O.SITE
CO,LA,SA,NO='#FF8A6B','#B8A4FF','#E4DBCC','#232022';VIO='#4B35B8'
CC=10.6;CH=13.6                       # une case du damier
def case(c,l):return (c*CC,-l*CH)
TX={}
def tx(P,n,h,w,H_,z=2,fond=None,gr=True):
    """une planche dessinée -> texture n"""
    f=os.environ.get('CACHE','/tmp/w/tx/')+n+'.png';os.makedirs(os.path.dirname(f),exist_ok=True)
    a=P.plat((bloc(0,0,w,H_,fond) if fond else '')+h,w,H_,z=z)
    if gr:a=a.astype('f4')*(1+.010*PP.bruit(a.shape[0],a.shape[1],1.5,len(n))[...,None]);a=np.clip(a,0,255).astype('u1')
    TX[n]=a;st(n,a);cv2.imwrite(f,a);return a
def tximg(n,f,l=1000):
    a=cv2.imread(SITE+f+'.webp');TX[n]=a;st(n,a);return a.shape[0]/a.shape[1]
def arrive(t,t0,sens=0,d=.52,D=15.,haut=5.):
    """un papier tombe d'en haut et se pose : (dx, dy, dz, rotation, bascule)"""
    u=(t-t0)/d
    if u>=1:return 0,0,0,0,0
    l=(1-max(0,u))**2.6;a=math.radians(sens);return D*l*math.cos(a),D*l*math.sin(a),haut*l,16*l*(1 if math.cos(a)>0 else -1),18*l
class Damier:
    """les cases de couleur : de grandes feuilles posées bord à bord"""
    def __init__(s,C):s.C=C
    def __call__(s,V):
        for (c,l),h in s.C.items():x,y=case(c,l);V.append(box((x,y,-.02),CC-.0,CH-.0,.05+.006*((c*3+l*5)%4),None,r=.02,tr=lin(h),gl=.42,gr=1.,cb=(.0,.0)))
def feuille(V,x,y,w,h,f,a=0,z=.05,ep=.035,r=.03,cb=(.010,.008),rx=0,ry=0,gl=.55,tr=None,**k):
    V.append(box((x,y,z),w,h,ep,f,R=rot(a,rx=rx,ry=ry),r=r,tr=tr or lin('#EFE9DD'),gl=gl,gr=.3,cb=cb,**k))
# la lumière vit : le soleil glisse lentement, l'ombre de la fenêtre traverse les papiers
TT=[0.];_lum=B8.lum
def _vive(q):
    li=_lum(q);t=TT[0];li[0]+=2.6*math.sin(.27*t-.6);li[1]+=1.4*math.sin(.19*t);li[20]+=.62*t;li[21]+=.18*t;return li
B8.lum=_vive
def piece(n,f,w=None):
    """un élément détouré du site (webp avec transparence) -> texture et masque du même nom ; renvoie hauteur/largeur"""
    a=cv2.imread(f,-1);k=max(1,round(900/a.shape[1]));a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC) if k>1 else a
    al=a[...,3];c=a[...,:3].copy();v=(al<250).astype('u1');c=cv2.inpaint(c,v,3,cv2.INPAINT_TELEA) if c.shape[0]*c.shape[1]<4e5 else c
    TX[n]=c;MQ[n]=al.copy();st(n,c);ma(n,al);return a.shape[0]/a.shape[1]
MQ={}
def devoile(n,u):
    """découvre un élément de gauche à droite (u de 0 à 1), à appeler dans avant(t)"""
    m=MQ[n].copy();m[:,int(m.shape[1]*max(0,min(1,u))):]=0;ma(n,m)
def vitesse(cam,t):
    p,q=cam(t-.25/F),cam(t+.25/F);w=(p[2]+q[2])/2;return math.hypot(p[0]-q[0],p[1]-q[1])/w*1080+abs(math.log(q[2]/p[2]))*700+(abs(p[3]-q[3])+abs(p[4]-q[4])+abs(p[5]-q[5]))*14
def film(scene,cam,duree,moments=(),avant=None):
    """python3 <reel>.py pl <debut> <fin> <n> <colonnes> <sortie> | im <largeur> <n> t… | film <largeur> <dossier> [debut fin]"""
    A=sys.argv;_s=scene
    def scene(t):TT[0]=t;return _s(t)
    def r(t,Wd,n=0):
        if avant:avant(t)
        if n==0:n=int(min(22,max(13 if any(m-.02<=t<m+.50 for m in moments) else 7,5.5+vitesse(cam,t)/3.8)))
        balai(t,[(0,.01)]);return dev(rendre_image(scene,cam,t,Wd,Wd*16//9,n,.5,it=4 if n>=12 else 3),int(t*F))
    if A[1]=='pl':
        a,b,n,c=float(A[2]),float(A[3]),int(A[4]),int(A[5]);o=[]
        for i in range(n):
            t=a+(b-a)*i/max(1,n-1);z=np.ascontiguousarray(r(t,270,6));cv2.putText(z,f'{t:.2f}',(8,470),0,.6,(0,0,255),2);o.append(z)
        while len(o)%c:o.append(o[0]*0)
        cv2.imwrite(A[6],np.vstack([np.hstack(o[q:q+c]) for q in range(0,len(o),c)]),[1,88])
    elif A[1]=='im':
        o=[]
        for t in A[4:]:z0=time.time();o.append(r(float(t),int(A[2]),int(A[3])));print(t,round(time.time()-z0,1),flush=True)
        cv2.imwrite('/tmp/w/e.jpg',np.hstack(o),[1,92])
    else:
        Wd=int(A[2]);D=A[3];os.makedirs(D,exist_ok=True);a=float(A[4]) if len(A)>4 else 0;b=float(A[5]) if len(A)>5 else 1e9;z0=time.time()
        for i in range(int(a*F),min(int(duree*F),int(b*F))):
            f=f'{D}/{i+1:04d}.jpg'
            if os.path.exists(f):continue
            cv2.imwrite(f+'.tmp.jpg',r(i/F,Wd),[1,95]);os.replace(f+'.tmp.jpg',f)
            if i%60==0:print(i,round(time.time()-z0),flush=True)
        print('fini',round(time.time()-z0),flush=True)
