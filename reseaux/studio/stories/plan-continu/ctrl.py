import cv2,numpy as np,sys,os
d,n0,c=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);N=len(os.listdir(d+'/n'));p=None;D=[]
for i in range(1,N+1):
    x=cv2.imread(f'{d}/n/{i:04d}.jpg',cv2.IMREAD_REDUCED_COLOR_8).astype(np.float32);D.append(0 if p is None else np.abs(x-p).mean());p=x
D=np.array(D);m=np.array([np.median(D[max(0,i-3):i+4]) for i in range(N)]);print(N,[(round(i/30,2),round(float(D[i]),1),round(float(m[i]),1)) for i in np.where(D>m*1.5+1.5)[0]])
o=[]
for k in range(n0):
    t=int(k*(N-1)/(n0-1));x=cv2.resize(cv2.imread(f'{d}/f/{t+1:04d}.jpg'),(230,409),interpolation=cv2.INTER_AREA);cv2.putText(x,f'{t/30:.1f}',(180,20),0,.5,(0,0,255),2);o.append(x)
while len(o)%c:o.append(o[0]*0)
cv2.imwrite('a.jpg',np.vstack([np.hstack(o[r:r+c]) for r in range(0,len(o),c)]),[1,90])
