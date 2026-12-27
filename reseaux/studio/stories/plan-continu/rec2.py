from rec import *
def rq(cx,cy,w,h,a):
    r=np.radians(a);X=np.array([np.cos(r),np.sin(r)]);Y=np.array([-np.sin(r),np.cos(r)]);C=np.array([cx,cy]);return [C-X*w/2-Y*h/2,C+X*w/2-Y*h/2,C+X*w/2+Y*h/2,C-X*w/2+Y*h/2]
S=(536.6,769.6,600.8,1218.2,-3.47);P=(537.1,741.3,598.2,1217.6,3.75);K=(541,777.6,598.7,1218.2,-3.17);L=(540.2,753.7,599.2,1216.5,3.49)
for n,t,q in(('site1',16.1,S),('site2',17.2,S),('site3',18.38,S),('pub1',19.0,P),('pub2',19.8,P),('pub3',20.3,P),('st1',20.95,K),('st2',21.6,K),('st3',22.2,K),('let1',23.3,L),('let2',24.3,L)):cv2.imwrite(f't/{n}.png',warp(fr(t),rq(*q),600,1218))
# billets
def bil(n,t,q,w,h,f=1):cv2.imwrite(f't/{n}.png',warp(fr(t),q,w,h))
x=fr(26.4);
def quad(m):
    co=max(cv2.findContours(m,0,2)[0],key=cv2.contourArea);h=cv2.convexHull(co);e=.01*cv2.arcLength(h,True);a=cv2.approxPolyDP(h,e,True)[:,0];return a
k=2.9365*np.array([1,1])
YE=[(58,290),(340,311),(332,422),(48,402)];OR=[(1104-1104+0,0)]
print([tuple(np.round(np.array(p)*k,0)) for p in YE])
I=[cv2.imread(f't/{n}.png') for n in('af_saison','af_noemie','af_keza')];A=np.hstack([cv2.resize(i,(330,484)) for i in I])
J=np.hstack([cv2.resize(cv2.imread(f't/{n}.png'),(238,484)) for n in('site1','site2','site3','pub1','pub2','pub3','st1','st2','st3','let1','let2')])
w=max(A.shape[1],J.shape[1]);p=lambda z:np.pad(z,((0,0),(0,w-z.shape[1]),(0,0)));cv2.imwrite('a.jpg',np.vstack([p(A),p(J)]))
cv2.imwrite('b.jpg',np.hstack([fr(26.4)[180:1250],fr(25.6)[180:1250]]))
