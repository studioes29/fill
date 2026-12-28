import ctypes as C,numpy as np,cv2
from corde import bez,pas,lin
LF=C.CDLL('/home/claude/v7/libfil.so');_f=np.ctypeslib.ndpointer(np.float32,flags='C')
LF.fil.argtypes=[C.c_int,C.c_int,C.c_float,C.c_float,C.c_float,C.c_int,_f,C.c_float,C.c_float,_f,_f,np.ctypeslib.ndpointer(np.uint8,flags='C'),_f,_f]
def tremble(P,amp=.05,seed=3):
    """un vrai fil n'est jamais parfaitement tendu"""
    r=np.random.default_rng(seed);n=len(P);s=P[:,2];o=np.zeros(n)
    for l,a in((9.,1.),(3.7,.45),(1.6,.16)):
        k=np.arange(0,s[-1]+2*l,l);o+=a*np.interp(s,k,cv2.GaussianBlur(r.normal(size=(1,len(k))),(3,1),.6)[0] if 0 else r.normal(size=len(k)))
    o=np.convolve(np.pad(o,20,mode='edge'),np.hanning(41)/np.hanning(41).sum(),'valid')*amp;t=np.gradient(P[:,:2],axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9
    return P[:,:2]+np.c_[-t[:,1],t[:,0]]*o[:,None]
def fil(P,x0,y1,W,H,px,R,coul='#EFE3CC',tors=6.6,L=(-.62,.60,.50),fond=(190,178,160),poils=True,seed=1):
    rgb=np.zeros((H,W,3),np.uint8);arc=np.zeros((H,W),np.float32);D=np.zeros((H,W),np.float32);LF.fil(W,H,x0,y1,px,len(P),np.ascontiguousarray(P.astype(np.float32)),R,tors,np.float32(lin(coul)+[0,0,0]+list(fond)),np.float32(L),rgb,arc,D)
    m=((arc>=0)*255).astype(np.uint8);m0=m.copy()
    if poils:      # fibres echappees, fines et courbes
        r=np.random.default_rng(seed);S=P[-1,2];N=int(S/R*4.6);t=np.gradient(P[:,:2],axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9;c=np.array([int(coul[i:i+2],16) for i in(1,3,5)],float)
        for k in range(N):
            i=int(r.integers(5,len(P)-5));sd=1 if r.random()<.5 else -1;nr=np.array([-t[i,1],t[i,0]])*sd;l=R*(.25+r.exponential(.38));l=min(l,R*1.35);an=r.normal(0,.75)+(.7 if r.random()<.5 else -.7);d=nr*np.cos(an)+t[i]*np.sin(an);cb=r.normal(0,1.1);b=P[i,:2]+nr*R*(.55+.38*r.random());q=[b]
            for j in range(9):th=cb*(j/9.)*.35;d=np.array([d[0]*np.cos(th)-d[1]*np.sin(th),d[0]*np.sin(th)+d[1]*np.cos(th)]);q.append(q[-1]+d*l/9)
            q=np.array(q);u=np.stack([(q[:,0]-x0)*px,(y1-q[:,1])*px],1);v=np.int32(u*16);f=.74+.30*r.random();ep=1 if r.random()<.8 or px<110 else 2
            cv2.polylines(rgb,[v],False,tuple(float(z) for z in c*f),ep,cv2.LINE_8,4);cv2.polylines(m,[v],False,255,ep,cv2.LINE_8,4)
    return rgb,arc,D,m,m0
