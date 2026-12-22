import numpy as np,cv2
lin=lambda c:np.power(c,2.2,dtype=np.float32)
srgb=lambda c:np.power(np.clip(c,0,1),1/2.2)
AZ,EL,RAD=np.radians(-125),np.radians(50),.17
SUN=np.array([1.,.965,.91],np.float32)*.56;SKY=np.array([.985,.98,1.],np.float32)*.42
GAIN=1.03
def dirs():
    k=[];n=36
    for i in range(n):
        r=np.sqrt((i+.5)/n)*RAD;t=i*2.39996323
        a=AZ+r*np.cos(t)/np.cos(EL);e=EL+r*np.sin(t);k.append((np.cos(a)/np.tan(e),np.sin(a)/np.tan(e)))
    s=[];n=44
    for i in range(n):
        c=np.sqrt((i+.5)/n);el=np.pi/2-np.arcsin(min(c,.985));t=i*2.39996323+.4
        s.append((np.cos(t)/np.tan(el),np.sin(t)/np.tan(el)))
    return np.float32(k),np.float32(s)
KD,SD=dirs()
def cast(alpha,gap):
    """alpha: couverture de la feuille ; gap: distance feuille/recepteur en chaque pixel -> visibilite cle, ciel"""
    h,w=alpha.shape;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);g=np.maximum(gap,0).astype(np.float32)
    def acc(D):
        o=np.zeros_like(alpha)
        for dx,dy in D: o+=cv2.remap(alpha,xx+g*dx,yy+g*dy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
        return 1-o/len(D)
    f=2
    a2=cv2.resize(alpha,(w//f,h//f),interpolation=cv2.INTER_AREA);g2=cv2.resize(g,(w//f,h//f),interpolation=cv2.INTER_AREA)
    k=acc(KD)
    yy2,xx2=np.mgrid[0:h//f,0:w//f].astype(np.float32);o=np.zeros_like(a2)
    for dx,dy in SD: o+=cv2.remap(a2,xx2+g2/f*dx,yy2+g2/f*dy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
    s=cv2.resize(1-o/len(SD),(w,h),interpolation=cv2.INTER_LINEAR)
    m=float(g.max());b=max(.5,m*.012)
    return cv2.GaussianBlur(k,(0,0),b),cv2.GaussianBlur(s,(0,0),max(.8,m*.05))
def warp2(im,M,w,h):
    """warp surechantillonne x2, im premultipliee lineaire RGBA"""
    S=np.array([[2,0,.5],[0,2,.5],[0,0,1]],np.float32)
    A=S@M
    o=cv2.warpPerspective(im,A,(w*2,h*2),flags=cv2.INTER_LINEAR)
    return cv2.resize(o,(w,h),interpolation=cv2.INTER_AREA)
def load(p,scale):
    im=cv2.imread(p,cv2.IMREAD_UNCHANGED).astype(np.float32)/255
    im=np.dstack([lin(im[...,2::-1])*im[...,3:],im[...,3]])
    if scale<.9: im=cv2.resize(im,None,fx=scale,fy=scale,interpolation=cv2.INTER_AREA)
    return im
