import sys;sys.path.insert(0,'../v5')
import os,numpy as np,cv2
os.chdir('../v5');import re
s=open('art.py').read();s=s[:s.index("# orientation")]
exec(s);os.chdir('../v6');os.makedirs('t',exist_ok=True)
ds=cv2.resize(d.astype(np.float32),sz,interpolation=cv2.INTER_AREA)
dd=cv2.GaussianBlur(ds,(0,0),1.)
gx=cv2.Sobel(dd,cv2.CV_32F,1,0,ksize=3);gy=cv2.Sobel(dd,cv2.CV_32F,0,1,ksize=3)
hor=np.abs(gy)>np.abs(gx);ux=np.where(hor,0,np.sign(gx));uy=np.where(hor,np.sign(gy),0)
i=np.floor(ds/P);f=ds/P-i;e=np.minimum(f,1-f)*P
til=np.radians(2.4+.38*i)*np.where(hor,1,-1.0)
edge=np.clip(1-(e-1.1)/1.3,0,1)*np.where(f<.5,-1,1)*np.radians(16)
a=til+edge;a=np.where(ds>.3,a,0)
nx=-ux*np.sin(a);ny=-uy*np.sin(a);nx=cv2.GaussianBlur(nx.astype(np.float32),(0,0),.7);ny=cv2.GaussianBlur(ny.astype(np.float32),(0,0),.7);nz=np.sqrt(1-nx*nx-ny*ny)
N=np.dstack([nx,-ny,nz])*.5+.5   # y vers le haut
cv2.imwrite('t/n.png',(N[...,::-1]*65535).astype(np.uint16));cv2.imwrite('t/foil.png',(foil*255).astype(np.uint8))
t=cv2.imread('../v5/t.png',0);cv2.imwrite('t/txt.png',t)
for k in [f'r{i+1}' for i in range(20)]+['g8','g7','h7']:
    im=cv2.imread(f'c/{k}.png',-1).astype(np.float32);im=im[8:-8,8:-8];a=im[...,3:]/255;o=im[...,:3]*a+np.array([19,20,23])*(1-a)
    if k[0]=='h': o=im[...,:3]*a+np.array([240,235,245])*(1-a)
    cv2.imwrite(f't/{k}.png',o.astype(np.uint8))
