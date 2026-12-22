from fin7 import *
for p in (3,5):
    comp(p,640 if p==3 else 600,.4845+.0225 if p==3 else .4505+.0225,288 if p==3 else 240,p)
os.makedirs('v1',exist_ok=True)
seq=list(range(73))+list(range(71,0,-1))
for i,f in enumerate(seq): cv2.imwrite(f'v1/{i:04d}.jpg',dev(f'e1/{f:04d}.exr',i),[1,95])
enc('v1','out/n1.mp4')
n=[cv2.imread('v1/0036.jpg'),dev('p7/2.exr'),cv2.imread('v3/0000.jpg'),dev('p7/4.exr'),cv2.imread('v5/0000.jpg'),dev('p7/6.exr'),dev('p7/7.exr'),cv2.imread('v8/0150.jpg')]
for i,x in enumerate(n): cv2.imwrite(f'out/n{i+1}.jpg',x,[1,94]);cv2.imwrite(f'out/vig/{i+1}.jpg',cv2.resize(x,(432,540),interpolation=cv2.INTER_AREA),[1,88])
r=np.hstack(n[:7]+[cv2.imread('v8/0000.jpg')]);l=np.hstack([cv2.imread(f'v8/{k:04d}.jpg') for k in (0,32,40,46,54,62,84,150)])
cv2.imwrite('bilan-2026-final.jpg',cv2.resize(np.vstack([r,np.full((60,r.shape[1],3),255,np.uint8),l]),None,fx=.42,fy=.42,interpolation=cv2.INTER_AREA),[1,90])
