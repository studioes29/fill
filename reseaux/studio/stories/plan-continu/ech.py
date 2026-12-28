# echange de tirages dans la video validee : seuls les pixels des tirages remplaces (et leur reflet) changent
import sys,os;os.environ['MOT']='r9.so';ARGS=sys.argv[1:];sys.argv=['x','rien']
import photo7 as M,monde7,base8,cv2,numpy as np,time,glob,ctypes as C
from photo7 import *
L=base8.L;L.set_alt.argtypes=[C.c_int,C.c_int];L.set_al2.argtypes=[C.c_void_p]
def image2(scene,cam,t,W,H,n=16,ob=.5,it=4,bornes=None):
    N=W*H;alb,irr,spe,tmp=[np.zeros(N*3,np.float32) for _ in range(4)];g=np.zeros(N*2,np.float32);a2=np.zeros(N*4,np.float32);L.set_al2(a2.ctypes.data_as(C.c_void_p))
    for k in range(n):
        tt=t+((k*(7 if n%7 else 5)%n+.5)/n-.5)*ob/F
        if bornes:tt=min(max(tt,bornes[0]),bornes[1])
        q=cam(tt);V=np.stack(scene(tt)).astype(np.float32);L.passe(W,H,len(V),V,base8.camera(q,W,H),base8.lum(q),base8.TAB,k,n,int(t*F)+1,alb,irr,spe,g)
    L.set_al2(None);irr/=n;spe/=n;alb/=n;a2/=n
    if it:L.lisse(W,H,irr,tmp,g,it,.5);L.lisse(W,H,spe,tmp,g,2,.8)
    a2=a2.reshape(H,W,4);irr=irr.reshape(H,W,3);spe=spe.reshape(H,W,3);return np.concatenate([alb.reshape(H,W,3)*irr+spe,a2[...,:3]*irr+spe,a2[...,3:]],2)
monde7.image=image2
for f in glob.glob('tn/*.jpg'):
    n=f[3:-4];i=ID[n];j=base8.st('N_'+n,cv2.imread(f));L.set_alt(i,j)
# dos de la carte, rempli : ancienne et nouvelle version
h=M.H;t=h.F2+1.;q=[*h.C,h.WS,0,0,0];base8.ZC[0]=h.zs;base8.LK[:]=h.lk
def f_(u):V=[];h.scn(t,V,q);return V
x=image2(f_,lambda u:q,0.,1080,1687,10);table7=sys.modules['table7'];table7.dos_carte('dos2',dev(x[...,:3],1,0));table7.dos_carte('N_dos2',dev(x[...,3:6],1,0));L.set_alt(ID['dos2'],ID['N_dos2'])
# bandeau de texte : il reste celui de la video
import json;T_=json.load(open('txt_photo.json'))['T'];BA=cv2.imread('t/bande.png',-1)[...,3].astype(np.float32)/255;out_=lambda x,k=3.2:1-(1-min(1,max(0,x)))**k
def bande(t):
    m=np.zeros((1920,1080),np.float32)
    if T_[0]-.3<t<T_[-1]+.7:
        e=1-out_((t-T_[0]+.3)/.6) if t<T_[0]+1 else S5(cl((t-T_[-1])/.6));dy=round(480*e);z=BA
        if dy:z=cv2.warpAffine(z,np.float32([[1,0,0],[0,1,dy]]),(1080,480))
        m[1440:]=z
    return m
def fais(i,b,NE=0):
    t=i/F
    if not(2.45<t<31.6):return b,0
    p=M.H.rendu(t,216,384,2)
    if p[...,6].max()<=0 and i not in():return b,0
    x=M.H.rendu(t,1080,1920,NE);o=dev(x[...,:3],i).astype(np.float32);n=dev(x[...,3:6],i).astype(np.float32);c=x[...,6]
    m=cv2.GaussianBlur(cv2.dilate(np.clip(c*3,0,1),np.ones((3,3))),(0,0),.8)[...,None];w=1-bande(t)[...,None];b=b.astype(np.float32);d=n-o;s=b+d*w;y=s*(1-m*w)+(m*w)*n
    return np.clip(y+.5,0,255).astype(np.uint8),1
if __name__=='__main__':
    cap=cv2.VideoCapture('orig.mp4')
    if ARGS[0]=='t':
        o=[]
        for i in map(int,ARGS[1:]):
            cap.set(1,i);b=cap.read()[1];z=time.time();y,k=fais(i,b,8);print(i,k,round(time.time()-z,1),flush=True);o.append(np.hstack([cv2.resize(b,(270,480),interpolation=cv2.INTER_AREA),cv2.resize(y,(270,480),interpolation=cv2.INTER_AREA)]))
        while len(o)%4:o.append(o[0]*0)
        cv2.imwrite('e.jpg',np.vstack([np.hstack(o[r:r+4]) for r in range(0,len(o),4)]),[1,92])
    else:
        os.makedirs('ech',exist_ok=True);i=0;z=time.time()
        while 1:
            ok,b=cap.read()
            if not ok:break
            f=f'ech/{i+1:04d}.png'
            if not os.path.exists(f):y,k=fais(i,b);cv2.imwrite('ech/_.png',y,[cv2.IMWRITE_PNG_COMPRESSION,1]);os.replace('ech/_.png',f)
            if i%40==0:print(i,round(time.time()-z),flush=True)
            i+=1
        print('fini',i,round(time.time()-z),flush=True)
