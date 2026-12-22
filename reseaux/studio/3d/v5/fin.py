import scene,flip,cv2,numpy as np
from sheet import srgb
b=scene.build(skip=('r',));full=scene.crop(b[0]*scene.lum(*b[1:4]))
base=full[:,6*1080:7*1080].astype(np.float32);np.save('base8.npy',full[:,7*1080:])
flip.LO=[(x+1080,y,a) for x,y,a in flip.LO]
s=(srgb(flip.frame(0,base,flip.fronts()))[...,::-1]*255+.5).astype(np.uint8)
p=cv2.imread('pan.png');p[:,6*1080:7*1080]=s
f=lambda d,i:cv2.imread(f'{d}/{i:04d}.jpg')
n=[f('f1',0),p[:,1080:2160],f('f3',0),p[:,3240:4320],f('f5',0),p[:,5400:6480],s,f('f8',170)]
import os;os.makedirs('vig',exist_ok=True)
for i,x in enumerate(n): cv2.imwrite(f'n{i+1}.jpg',x,[1,94]);cv2.imwrite(f'vig/{i+1}.jpg',cv2.resize(x,(432,540),interpolation=cv2.INTER_AREA),[1,88])
cv2.imwrite('/tmp/j.jpg',np.hstack([s[250:1000,-300:],f('f8',0)[250:1000,:300]]))
r=np.hstack(n[:7]+[f('f8',0)]);l=np.hstack([f('f8',k) for k in (0,45,58,72,90,115,170,299)])
o=np.vstack([r,np.full((60,r.shape[1],3),255,np.uint8),l]);cv2.imwrite('bilan-2026-v5.jpg',cv2.resize(o,None,fx=.42,fy=.42,interpolation=cv2.INTER_AREA),[1,90])
