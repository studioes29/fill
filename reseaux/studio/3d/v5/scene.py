from sheet import *
import math,sys
W,HH=1080,1350;N=8;PW=W*N;PAD=160
S=[
[('c1',96,250,400,-7),('c2',70,1040,400,5),('c3',948,320,400,6),('h1',540,675,640,-1.5)],
[('a1',112,190,330,-3),('a2',88,712,330,2),('a3',124,1216,330,-4),('a4',950,172,330,3),('a5',962,690,330,-2.5),('a6',946,1206,330,4),('a7',540,1240,330,1.5),('h2',540,530,540,1)],
[('s1',214,290,350,-5),('s4',220,1090,350,4),('s2',1000,1050,410,-5),('s3',985,270,410,6),('h3',540,675,640,0)],
[('k1',216,530,500,-8),('k2',850,600,540,9),('h4',548,760,600,0)],
[('o1',190,400,480,-7),('o2',866,900,470,6),('h5',540,675,600,0)],
[('f1',196,270,380,-6),('f3',204,1090,380,5),('f4',1000,1060,410,-6),('f2',996,290,410,6),('h6',540,675,640,1.2)],
None,
[]]
import flip
S[7]=[(f'r{i+1}',x,y,216*flip.LS,a) for i,(x,y,a) in enumerate(flip.LO)]
fan=[]
for i in range(8):
    t=-46+13.1*i;r=math.radians(t);fan.append((f'g{i+1}',520+600*math.sin(r)*.86,1010-600*math.cos(r),350,t*.8))
S[6]=fan+[('h7',520,800,580,0)]
def grain(seed=3,w=PW,h=HH):
    rng=np.random.default_rng(seed)
    def nz(sx,sy,a):
        n=cv2.GaussianBlur(rng.standard_normal((h,w)).astype(np.float32),(0,0),sigmaX=sx,sigmaY=sy);return a*n/n.std()
    b=(nz(.7,.7,.5)+nz(2.6,.8,.45)+nz(.8,2.4,.4)+nz(5,5,.35))*.055
    gx=cv2.Sobel(b,cv2.CV_32F,1,0,ksize=3)/8;gy=cv2.Sobel(b,cv2.CV_32F,0,1,ksize=3)/8
    return 1+(-gx*np.cos(AZ)-gy*np.sin(AZ))*1.0
TABLE=lin(np.array([.945,.926,.892],np.float32));LAV=lin(np.array([.83,.775,1.],np.float32))
def build(skip=()):
    T=PW+2*PAD;TH=HH+2*PAD
    col=np.ones((TH,T,3),np.float32)*TABLE
    K=np.ones((TH,T),np.float32);A=np.ones((TH,T),np.float32);H=np.zeros((TH,T),np.float32)
    g=np.pad(grain(),PAD,mode='reflect')
    # feuille lavande
    lv=np.zeros((TH,T),np.float32);cv2.rectangle(lv,(PAD+5*W,-9),(PAD+6*W-1,TH+9),1.,-1);lv=cv2.GaussianBlur(lv,(0,0),.5)
    col=col*(1-lv[...,None])+LAV*lv[...,None]
    order=[(k,c) for k,sl in enumerate(S) for c in sl];order.sort(key=lambda q:q[1][0][0]=='h')
    yy,xx=np.mgrid[0:TH,0:T].astype(np.float32);rng=np.random.default_rng(11);reg={}
    for k,(n,x,y,w,r) in order:
        tilt=rng.uniform(-1,1,2);bend=rng.uniform(.6,1.4)
        if n in skip or n[0] in skip: continue
        X=x+k*W+PAD;Y=y+PAD;hh=w*489/313
        R=int(math.hypot(w,hh)/2)+150;x0,x1=max(0,int(X-R)),min(T,int(X+R));y0,y1=max(0,int(Y-R)),min(TH,int(Y+R));sl=(slice(y0,y1),slice(x0,x1))
        im=load(f'c/{n}.png',1.);ih,iw=im.shape[:2];s=(w+8*w/((iw/2)-8))/iw
        if s<.45: im=cv2.resize(im,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA);ih,iw=im.shape[:2];s*=2
        a=math.radians(r);c,sn=math.cos(a)*s,math.sin(a)*s
        M=np.float32([[c,-sn,X-x0-c*iw/2+sn*ih/2],[sn,c,Y-y0-sn*iw/2-c*ih/2],[0,0,1]])
        o=warp2(im,M,x1-x0,y1-y0);al=o[...,3]
        u=((xx[sl]-X)*math.cos(a)+(yy[sl]-Y)*math.sin(a))/(w/2);v=(-(xx[sl]-X)*math.sin(a)+(yy[sl]-Y)*math.cos(a))/(hh/2)
        und=H[sl];hero=n[0]=='h'
        zb=float(np.percentile(und[al>.5],98)) if (al>.5).any() else 0
        u_=np.clip(u,-1.1,1.1);v_=np.clip(v,-1.1,1.1)
        if hero: z=zb+40+4*u_*tilt[0]+5*v_*tilt[1]
        else: z=zb+3.2+bend*(3.2*u_**2+4.2*v_**2)+1.6*(u_*tilt[0]+v_*tilt[1])
        ks,ss=cast(al,z-und)
        K[sl]=np.minimum(K[sl],ks)*.75+K[sl]*ks*.25;A[sl]*=ss
        q=al[...,None]
        # tranche claire de la carte cote lumiere
        col[sl]=o[...,:3]+col[sl]*(1-q);K[sl]=K[sl]*(1-al)+al;A[sl]=A[sl]*(1-al)+al;g[sl]=g[sl]*(1-al)+al;H[sl]=und*(1-al)+z*al
        if hero: reg[n]=(X-PAD,Y-PAD,w,r)
    return col,K,A,g,H
def lum(K,A,g): return ((K*g)[...,None]*SUN+A[...,None]*SKY)*GAIN
crop=lambda a:a[PAD:PAD+HH,PAD:PAD+PW]
if __name__=='__main__':
    col,K,A,g,H=build();L=lum(K,A,g);o=crop(col*L)
    b=build(skip=('r',));np.save('base8.npy',crop(b[0]*lum(*b[1:4]))[:,7*W:].astype(np.float16))
    np.save('col.npy',crop(col).astype(np.float16));np.save('L.npy',crop(L).astype(np.float16))
    cv2.imwrite('pan.png',(srgb(o)[...,::-1]*255+.5).astype(np.uint8))
