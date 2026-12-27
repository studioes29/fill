# bandeau et textes par-dessus les images nues
import sys,os,cv2,numpy as np
src=sys.argv[1];sys.argv=['x','rien']
import re
s=open('st7.py').read();ns={};exec([l for l in s.split('\n') if l.startswith('DO,NO,ID_')][0],ns);DUR=43.6;F=30
T_=[2.85,ns['NO']-.35,ns['ID_']-.35,ns['BR']-.30,ns['AF']-.25,ns['SI']-.35,ns['PU']-.25,ns['SO']-.25,ns['CO']-.20,ns['PO']+.05,ns['FI']+.55,40.95]
cl=lambda x:min(1,max(0,x));S5=lambda x:x*x*x*(x*(6*x-15)+10);out=lambda x,k=3.2:1-(1-cl(x))**k
W=cv2.imread(src+'/n/0001.jpg').shape[1];k=W/1080;h=round(480*k);rs=lambda n:cv2.resize(cv2.imread(n,-1),(W,h),interpolation=cv2.INTER_AREA).astype(np.float32)
def pre(x):x[...,:3]*=x[...,3:]/255.;return x
BA=pre(rs('t/bande.png'));TX=[pre(rs(f't/tx{i}.png')) for i in range(11)];yt=round(252*k)
def bloc(x,u):       # deux lignes qui montent derriere un cache, l'une apres l'autre
    o=np.zeros_like(x)
    for a,b,d in((round(100*k),yt,0.),(yt,round(440*k),.12)):
        v=cl((u-d)/(1-.12));e=(b-a)*(1-out(v)) if v<1 else 0;M=np.float32([[1,0,0],[0,1,e]]);z=cv2.warpAffine(x[a:b],M,(x.shape[1],b-a));o[a:b]=z
    return o
def comp(b,x):return x[...,:3]+b*(1-x[...,3:]/255.)
os.makedirs(src+'/f',exist_ok=True);N=len(os.listdir(src+'/n'))
for i in range(N):
    f=cv2.imread(f'{src}/n/{i+1:04d}.jpg');t=i/F;H=f.shape[0]
    if T_[0]-.3<t<T_[-1]+.7:
        e=1-out((t-T_[0]+.3)/.6) if t<T_[0]+1 else S5(cl((t-T_[-1])/.6));dy=round(480*k*e);z=f[H-h:].astype(np.float32);b=BA.copy()
        j=max([q for q in range(11) if T_[q]<=t],default=-1)
        c=BA
        if dy:M=np.float32([[1,0,0],[0,1,dy]]);c=cv2.warpAffine(BA,M,(W,h))
        z=comp(z,c)
        if j>=0:
            x=TX[j];u=(t-T_[j])/.62;x=bloc(x,u) if u<1 else x
            q=T_[j+1]-t
            if q<.16:x=x*(q/.16) if q>0 else x*0
            if dy:x=cv2.warpAffine(x,np.float32([[1,0,0],[0,1,dy]]),(W,h))
            z=comp(z,x)
        f[H-h:]=np.clip(z+.5,0,255).astype(np.uint8)
    cv2.imwrite(f'{src}/f/{i+1:04d}.jpg',f,[1,96])
