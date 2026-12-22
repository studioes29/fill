import numpy as np,cv2,math,sys,os
from sheet import AZ,EL,KD,SD,lin,srgb
cv2.setNumThreads(1)
W,H=1080,1350;CW,CH=216.,337.5;F=2600.
foil=np.load('foil.npy').astype(np.float32)/255;phase=np.load('phase.npy');txt=lin(cv2.imread('t.png',0).astype(np.float32)/255)
SX=[];
def hx(c): return lin(np.array([int(c[i:i+2],16) for i in (0,2,4)],np.float32)/255)
# feuille nacree : reflets doux + eclats, teintes du cadre des cartes rares
stops=[(0,'F6E3D2',.62),(26,'F7B9CC',.42),(52,'B79BE8',.26),(80,'6E5AA8',.13),(104,'C9A9F2',.42),(126,'FFD9E4',.95),(138,'FFFAF2',1.55),(150,'FFE2BC',1.0),(176,'F0A98E',.45),(204,'B98BB8',.2),(230,'EBC4DA',.4),(256,'F6E3D2',.62)]
xs=[s[0] for s in stops];cs=np.array([hx(s[1])*s[2] for s in stops])
LUT=np.stack([np.interp(np.arange(256),xs,cs[:,k]) for k in range(3)],1).astype(np.float32)
INK=np.array([.0072,.0062,.0058],np.float32);CREAM=hx('F6ECDC')*.93
rng=np.random.default_rng(29);JIT=rng.uniform(-1,1,20)
def back(i,shift,spec):
    r,c=divmod(i,5);s=(slice(int(r*675),int(r*675)+675),slice(c*432,c*432+432))
    p=phase[s]+np.uint8(int(shift)%256)
    fr=shift-math.floor(shift)
    col=LUT[p]*(1-fr)+LUT[p+np.uint8(1)]*fr
    a=foil[s][...,None];t=txt[s][...,None]
    o=INK+(spec-.12)*np.array([.05,.046,.046],np.float32)
    o=o*(1-a)+col*a;o=o*(1-t)+CREAM*t
    return o.astype(np.float32)
def fronts():
    out=[]
    for i in range(20):
        im=cv2.imread(f'c/r{i+1}.png',cv2.IMREAD_UNCHANGED);h,w=im.shape[:2]
        im=im[8:h-8,8:w-8,2::-1].astype(np.float32)/255
        out.append(cv2.resize(lin(im),(432,675),interpolation=cv2.INTER_AREA))
    return out
def loose():
    q=np.random.default_rng(5);L=[]
    for i in range(20):
        r,c=divmod(i,5);L.append((62+c*229+q.uniform(-9,9)+(5 if r%2 else -5),158+r*340+q.uniform(-10,10)+(16 if c%2 else -14),q.uniform(1.8,5)*(1 if (r+c)%2 else -1)))
    return L
LO=loose();LS=.905
sm=lambda x:x*x*x*(x*(6*x-15)+10)
T0,DUR=.8,1.35
def state(i,t):
    r,c=divmod(i,5);d=T0+c*.235+r*.10+JIT[i]*.05
    p=min(1,max(0,(t-d)/DUR));e=sm(p);x,y,a=LO[i]
    X=x+(c*CW+CW/2-x)*e;Y=y+(r*CH+CH/2-y)*e
    lk=min(1,max(0,(t-(T0+4*.235+3*.1+DUR+.12))/.45));lk=sm(lk)
    z=4+175*math.sin(math.pi*e)**.9*(1 if p<1 else 0) if p>0 else 4
    s=LS+(.988-LS)*e+.0125*lk
    # rotation : axe presque vertical, incline par carte ; petit depassement puis retour
    over=math.sin(min(1,max(0,(t-d-DUR*.86)/.6))*math.pi)*.0
    phi=math.pi*e+over
    return dict(p=p,e=e,X=X,Y=Y,z=z*(1-lk),s=s,a=math.radians(a)*(1-e),phi=phi,lk=lk,ax=math.radians(JIT[i]*9+12)*math.sin(math.pi*e))
def rot(st):
    a,ph,ax=st['a'],st['phi'],st['ax']
    Rz=np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]])
    k=np.array([math.sin(ax),math.cos(ax),0]);Kx=np.array([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]])
    return (np.eye(3)+math.sin(ph)*Kx+(1-math.cos(ph))*Kx@Kx)@Rz
def outline(rad):
    o=[]
    for cx,cy,a0 in ((CW/2-rad,CH/2-rad,0),(-CW/2+rad,CH/2-rad,90),(-CW/2+rad,-CH/2+rad,180),(CW/2-rad,-CH/2+rad,270)):
        for k in range(6): q=math.radians(a0+18*k);o.append((cx+rad*math.cos(q),cy+rad*math.sin(q),0))
    return np.array(o)
Lv=np.array([math.cos(AZ)*math.cos(EL),math.sin(AZ)*math.cos(EL),math.sin(EL)])
def proj(P): return P[:,:2]*0+(P[:,:2]-[W/2,H/2])*(F/(F-P[:,2:]))+[W/2,H/2]
def polyacc(P,D,x0,y0,w,h,sc,step=1):
    acc=np.zeros((h,w),np.float32);D=D[::step]
    for dx,dy in D:
        q=np.stack([P[:,0]-P[:,2]*dx,P[:,1]-P[:,2]*dy],1)
        m=np.zeros((h,w),np.uint8);cv2.fillPoly(m,[np.round((q-[x0,y0])*sc*16).astype(np.int32)],255,cv2.LINE_AA,4);acc+=m
    return 1-acc/(255*len(D))
def frame(t,base,FR,light=None):
    img=base.copy();sts=[state(i,t) for i in range(20)]
    lt=light if light is not None else 0
    order=sorted(range(20),key=lambda i:(sts[i]['z'],-i))
    for i in order:
        st=sts[i];R=rot(st);rad=13*(1-st['lk'])+.01;O=outline(rad)*st['s'];P=O@R.T+[st['X'],st['Y'],st['z']]
        if st['lk']<1:
            Q=P.copy();Q[:,2]=np.maximum(Q[:,2]-1,0);zm=Q[:,2].max()
            m=zm*1.7+12;x0,x1=int(max(0,P[:,0].min()-m)),int(min(W,P[:,0].max()+m));y0,y1=int(max(0,P[:,1].min()-m)),int(min(H,P[:,1].max()+m))
            if x1-x0>2 and y1-y0>2:
                w,h=x1-x0,y1-y0
                ks=polyacc(Q,KD,x0,y0,w,h,1.);ss=cv2.resize(polyacc(Q,SD,x0,y0,(w+1)//2,(h+1)//2,.5),(w,h),interpolation=cv2.INTER_LINEAR)
                b=.6+zm*.012;ks=cv2.GaussianBlur(ks,(0,0),b);ss=cv2.GaussianBlur(ss,(0,0),1+zm*.04)
                img[y0:y1,x0:x1]*=(.57*ks+.43*ss)[...,None]
        n=R[:,2];front=n[2]>0;n=n if front else -n
        nl=max(0,float(n@Lv))/Lv[2];lum=.36+.64*min(1.12,nl)
        if front: tex=FR[i]*lum
        else:
            tilt=(n[0]*.75+n[1]*.6)
            spec=math.exp(-((n[0]*1.+n[1]*.6+.32)/.22)**2)*.9+.12
            tex=back(i,lt+tilt*210+JIT[i]*6*(1-st['lk']),spec)
        ih,iw=tex.shape[:2];hw,hh=CW/2*st['s'],CH/2*st['s'];sg=1 if front else -1
        C=np.array([[-hw*sg,-hh,0],[hw*sg,-hh,0],[hw*sg,hh,0],[-hw*sg,hh,0]])@R.T+[st['X'],st['Y'],st['z']];pr=proj(C)
        op=proj(P);x0,x1=max(0,int(op[:,0].min())-1),min(W,int(op[:,0].max())+3);y0,y1=max(0,int(op[:,1].min())-1),min(H,int(op[:,1].max())+3)
        if x1<=x0 or y1<=y0 or abs(R[2,2])<.012: continue
        M=cv2.getPerspectiveTransform(np.float32([[-.5,-.5],[iw-.5,-.5],[iw-.5,ih-.5],[-.5,ih-.5]]),np.float32(pr-[x0+.5,y0+.5]))
        o=cv2.warpPerspective(tex,M,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        al=np.zeros((y1-y0,x1-x0),np.uint8);cv2.fillPoly(al,[np.round((op-[x0+.5,y0+.5])*16).astype(np.int32)],255,cv2.LINE_AA,4)
        a=(al.astype(np.float32)/255)[...,None]
        img[y0:y1,x0:x1]=img[y0:y1,x0:x1]*(1-a)+o*a
    return img
def tone(img,seed=0):
    # halo leger des eclats
    s=cv2.resize(np.maximum(img-.92,0),(W//4,H//4),interpolation=cv2.INTER_AREA);s=cv2.resize(cv2.GaussianBlur(s,(0,0),7),(W,H))
    return srgb(img+s*.55)

def light(t): return 14*t+135*sm(min(1,max(0,(t-3.2)/2.6)))
