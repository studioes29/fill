import sys;sys.path.insert(0,'/home/claude/bilan/v6')
from post import *
L=[]
for k in ('photo','saisons','sites','outils','fill'):
    im=dev(f'/home/claude/profil/b_{k}.exr',3);cv2.imwrite(f'/home/claude/profil/b_{k}.jpg',im,[1,94])
    m=np.zeros(im.shape[:2],np.uint8);cv2.circle(m,(540,540),540,255,-1);im[m==0]=255;L.append(cv2.resize(im,(400,400),interpolation=3))
s=np.hstack([cv2.copyMakeBorder(cv2.resize(x,(120,120),interpolation=3),15,15,10,10,cv2.BORDER_CONSTANT,value=(255,)*3) for x in L]);s=cv2.copyMakeBorder(s,0,0,0,2000-s.shape[1],cv2.BORDER_CONSTANT,value=(255,)*3)
cv2.imwrite('/tmp/b.jpg',np.vstack([np.hstack(L),s]))
