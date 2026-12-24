import cv2,numpy as np,sys
P=float(sys.argv[1]);mode=sys.argv[2]
a=cv2.imread('cadre.png').astype(np.float32)/255;l=a@np.array([.114,.45,.436],np.float32)
l=np.clip((l-.07)/.80,0,1);S=2;H,W=l.shape
L=np.clip(cv2.resize(cv2.GaussianBlur(l,(0,0),2),(W*S//1,H*S//1),interpolation=cv2.INTER_CUBIC),0,1)
y,x=np.mgrid[0:H*S,0:W*S].astype(np.float32);p=P*2*S
if mode=='p':
    u=(x+y)/2**.5/p;v=(x-y)/2**.5/p;t=(np.cos(2*np.pi*u)+np.cos(2*np.pi*v))/4+.5; t=1-t
    aire=np.clip(L**1.05*.62,0,.8)
    # seuil : la surface du point suit la lumiere
    q=np.sort(t[:1200,:1200].ravel());th=np.interp(aire,np.linspace(0,1,2001),q[np.linspace(0,len(q)-1,2001).astype(int)])
    o=np.clip((th-t)*p*.9+.5,0,1);o[aire<.012]=0
else:
    u=y/p;t=np.abs((u%1)-.5)*2;ep=np.clip(L**1.05*.66,0,.8);o=np.clip((ep-t)*p*.5+.5,0,1);o[ep<.03]=0
cv2.imwrite('impr.png',(cv2.resize(o,(W,H),interpolation=cv2.INTER_AREA)*255).astype(np.uint8))
