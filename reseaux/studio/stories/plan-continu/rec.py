import cv2,numpy as np
c=cv2.VideoCapture('/mnt/user-data/uploads/d072b20e-6-saisons.mp4')
def fr(t,n=1):
    c.set(1,round(t*30));return np.mean([c.read()[1].astype(np.float32) for _ in range(n)],0).astype(np.uint8)
def warp(x,q,w,h):return cv2.warpPerspective(x,cv2.getPerspectiveTransform(np.float32(q),np.float32([[0,0],[w,0],[w,h],[0,h]])),(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
# affiches du totem
Q=[(229.5,205.5),(869,139.5),(869,1135.5),(229.5,1138)]
for n,t in(('af_saison',13.2),('af_noemie',14.2),('af_keza',15.6)):cv2.imwrite(f't/{n}.png',warp(fr(t),Q,960,1408))
# telephones : le cadre noir donne le rectangle
def tel(n,t):
    x=fr(t);g=x[:1500].max(2);m=((g<46)*255).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((9,9)));k,l,s,ce=cv2.connectedComponentsWithStats(m)
    hsv=cv2.cvtColor(x[:1500],cv2.COLOR_BGR2HSV);ja=cv2.inRange(hsv,(18,90,60),(34,255,255));
    # fond jaune relie aux bords
    ff=np.zeros((1502,1082),np.uint8);jj=ja.copy();jj=cv2.morphologyEx(jj,cv2.MORPH_CLOSE,np.ones((5,5)))
    inv=255-jj;k,l,s,ce=cv2.connectedComponentsWithStats(inv);i=l[700,540];co=cv2.findContours(((l==i)*255).astype(np.uint8),0,2)[0];co=max(co,key=cv2.contourArea)
    return x,cv2.minAreaRect(co),cv2.contourArea(co)
if __name__=='__main__':
    for n,t in(('site1',16.1),('site2',17.2),('site3',18.45),('pub1',18.97),('pub2',19.8),('pub3',20.42),('st1',20.95),('st2',21.6),('st3',22.4),('let1',23.1),('let2',24.3)):
        x,r,a=tel(n,t);print(n,[tuple(round(v,1) for v in q) if isinstance(q,tuple) else round(q,2) for q in r],a)
