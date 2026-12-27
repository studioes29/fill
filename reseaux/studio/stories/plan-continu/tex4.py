from rec import *
from rec2 import rq,P,K
def net(x):return cv2.Laplacian(cv2.cvtColor(x,cv2.COLOR_BGR2GRAY),cv2.CV_32F)[150:1150,60:540].var()
o=[]
for n,a,b,q in(('pub1',18.3,19.5,P),('pub3',19.9,20.6,P),('st1',20.88,20.99,K),('st2',21.3,21.62,K),('st3',22.0,22.5,K)):
    L=[(net(warp(fr(t),rq(*q),600,1218)),t) for t in np.arange(a,b,1/30)];m=max(L);print(n,[ (round(t,2),int(v)) for v,t in L][::3],m)
    x=warp(fr(m[1]),rq(*q),600,1218)[20:1200,22:578];x=cv2.resize(x,(600,1298),interpolation=cv2.INTER_CUBIC);h,w=1298,600
    r=92;k=np.full((h,w),255,np.uint8);cv2.rectangle(k,(r,0),(w-r,h),0,-1);cv2.rectangle(k,(0,r),(w,h-r),0,-1)
    for c in((r,r),(w-r,r),(r,h-r),(w-r,h-r)):cv2.circle(k,c,r-3,0,-1)
    k=cv2.dilate(k,np.ones((9,9)));k[:7]=255;k[-22:]=255;k[:,:7]=255;k[:,-7:]=255;g=x[8:78,150:450].max(2);z=np.zeros_like(k);z[8:78,150:450]=(g<70)*255;z=cv2.morphologyEx(z,cv2.MORPH_OPEN,np.ones((21,21)));k|=cv2.dilate(z,np.ones((15,15)))
    if n[0]=='s':
        lg=x[76:80].mean()
    if n[0]=='s':
        y=70
        while x[y,40:560].mean()>x[y-1,40:560].mean()-6 and y<74:y+=1
        x[:69]=cv2.GaussianBlur(np.repeat(x[:69,455:545].mean(1,keepdims=True),600,1).astype(np.float32),(0,0),3).astype(np.uint8);k[:69]=0
    s=cv2.resize(x,(w//4,h//4),interpolation=cv2.INTER_AREA);y=cv2.resize(cv2.inpaint(s,(cv2.resize(k,(w//4,h//4),interpolation=cv2.INTER_AREA)>20).astype(np.uint8)*255,4,cv2.INPAINT_TELEA),(w,h),interpolation=cv2.INTER_CUBIC);A=cv2.GaussianBlur(k,(0,0),1.5)[...,None]/255.;x=(x*(1-A)+y*A).astype(np.uint8);cv2.imwrite(f't/e_{n}.png',x);o.append(x)
A=cv2.imread('m/m-accueil.webp')
for i,n in enumerate(('m-accueil','m-agenda','m-billetterie')):
    x=cv2.imread(f'm/{n}.webp')
    if i==2:x[:78]=A[:78]
    cv2.imwrite(f't/e_s{i}.png',x)
cv2.imwrite('b.jpg',np.hstack([cv2.resize(x,(480,1038)) for x in o]))
