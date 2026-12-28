# moteur commun des stories : la table, les cartes, la camera. Rendu par r7.so
import ctypes as C,numpy as np,cv2,math,sys,os,time
from ctypes import c_void_p
D7='/home/claude/v7/';R4='/home/claude/r4/t/'
L=C.CDLL(D7+os.environ.get('MOT','r8.so'));fp=np.ctypeslib.ndpointer(np.float32,flags='C');L.start()
L.passe.argtypes=[C.c_int]*3+[fp]*4+[C.c_int,C.c_int,C.c_uint32]+[fp]*4;L.set_holo.argtypes=[C.c_float,C.c_float];L.lisse.argtypes=[C.c_int,C.c_int,fp,fp,fp,C.c_int,C.c_float]
F=30;ID={};MID={};S0=open('/home/claude/r3/sc2.py').read()
def st(n,im):
    i=ID.setdefault(n,len(ID));im=np.ascontiguousarray(im[...,2::-1]);L.set_tex(i,im.shape[1],im.shape[0],im.ctypes.data_as(c_void_p));return i
def ma(n,im):
    i=MID.setdefault(n,len(MID));im=np.ascontiguousarray(im);L.set_mask(i,im.shape[1],im.shape[0],im.ctypes.data_as(c_void_p))
exec(S0[S0.index("lin=lambda"):S0.index("class Vid")]);exec(S0[S0.index("def rot("):S0.index("# ---------- plateau")])
_box=box
def box(c,w,h,e,f,v=None,em=0,mk=None,ombre=True,**k):
    b=_box(c,w,h,e,f,v,**k);b[39]=em
    if mk:b[37]=MID[mk]+1
    if not ombre:b[16]=-2
    return b
def disque(x,y,z,r,f,e=.025,em=0,tr=None,**k):return box((x,y,z),2*r,2*r,e,f,r=r*.9995,em=em,tr=tr or BL,**k)
def pose(t,a,d=.42):return S5(ph(t,a,d))
def chute(t,a,d=.30):u=ph(t,a,d);return 1-u*u
FOC=1.62;ZC=[.1]
def camera(q,W,H):
    x,y,w,p,l,r=q;D=w*FOC;a,b,c=map(math.radians,(p,l,r));f=np.array([math.sin(b)*math.cos(a),math.sin(a),-math.cos(a)*math.cos(b)]);f/=np.linalg.norm(f);o=np.array([x,y,ZC[0]])-f*D
    up=np.array([math.sin(c),math.cos(c),0]);X=np.cross(f,up);X/=np.linalg.norm(X);Y=np.cross(X,f);return np.array([*o,*X,*Y,*f,FOC*W,.0036*D,D],np.float32)
LK=[1.,.40,1.,1.]      # hauteur de la lumiere, carreaux de fenetre, ambiance, chaleur
def lum(q):
    x,y,w,p,l,r=q;w=max(w,6.2);k=cl((w-8)/17);ex,ey=-13-3*k,17+3*k
    li=np.zeros(28,np.float32);li[0:3]=(x+ex,y+ey,20);li[3:6]=(2.6,1.9,0);li[6:9]=(-.9,1.6,1.6);li[9:12]=np.array([1.00,.95,.875])*1.52;li[12:15]=np.array([.80,.88,1.0])*.36;li[15:18]=(x-.08*w,y+.16*w,w*1.3);li[18]=.62+.2*k;li[19]=.40;li[20:22]=(1.5,-1.);li[22:25]=(x-.2*w+4,y+16+w*.4,7+w*.25);li[25]=1.3-.6*k
    li[2]*=LK[0];li[19]=LK[1];li[12:15]*=LK[2];li[9:12]*=np.array([1.,LK[3]**.4,LK[3]],np.float32)
    f=max(1.,w/26.)
    if f>1:      # tres loin : la lumiere recule d'autant, les carreaux de fenetre s'effacent
        for i in(0,1):li[i]=q[i]+(li[i]-q[i])*f
        h=1+1.3*min(1.,(f-1)/1.5);li[2]*=f*h;li[3:9]*=f;li[9:12]*=f*f*(1+(h*h-1)*.62);li[19]*=max(0.,1-(f-1)*1.2);li[22]=q[0]+(li[22]-q[0]);
    if f>1:
        d2=(li[0]-q[0])**2+(li[1]-q[1])**2+li[2]**2;E=900./d2*li[2]/math.sqrt(d2);kk=1.52*.735/(E*max(li[9],1e-6));u_=min(1.,(f-1)/.9);u_=u_*u_*(3-2*u_);li[9:12]*=1+(kk-1)*u_
    return li
TAB=np.array(lin('#E6D3B8'),np.float32)
def etapes(t,E,bosse=.0):
    """E : [(q0, v0)], puis (debut, duree, q, v[, soulevement, roulis])"""
    q=np.array(E[0][0],float)+np.array(E[0][1],float)*(t-E[0][2] if len(E[0])>2 else t);q[2]=math.log(max(q[2],1e-3))
    for a,d,Q,V,*o in E[1:]:
        if t<=a:break
        s=S5(ph(t,a,d));B=np.array(Q,float)+np.array(V,float)*(t-a-d*.5);wA,wB=math.exp(q[2]),B[2];B[2]=math.log(B[2]);w=q[2]*(1-s)+B[2]*s
        rp=max(wA,wB)/min(wA,wB);g=(math.exp(w)-wA)/(wB-wA) if rp>2.2 else s
        mv=B[:2]-q[:2];n=q*(1-s)+B*s;n[:2]=q[:2]+mv*g;n[2]=w+(o[0] if o else 0)*math.sin(math.pi*s)**2
        b=math.sin(math.pi*s)**2;k=o[1] if len(o)>1 else 1.
        n[4]+=k*b*5.5*np.sign(mv[0])*min(1,abs(mv[0])/6);n[3]+=k*b*5.5*np.sign(mv[1])*min(1,abs(mv[1])/6);n[5]+=k*b*1.6*np.sign(mv[0])*min(1,abs(mv[0])/6);q=n
    q[2]=math.exp(q[2]);return list(q)
def dev(x,i=0,grain=1.):
    H,W=x.shape[:2];s=cv2.resize(x,(W//8,H//8),interpolation=cv2.INTER_AREA);h=cv2.GaussianBlur(np.maximum(s-.75,0),(0,0),W/8*.03);x=x+cv2.resize(h,(W,H))*.10
    x=np.maximum(x,0)*.86;x=np.where(x>.62,.62+.38*(1-np.exp(-(x-.62)/.38)),x)
    y=np.where(x<.0031308,12.92*x,1.055*x**(1/2.4)-.055).astype(np.float32);y=y+.035*(y-.5)*(1-np.abs(2*y-1));g=np.random.default_rng(i).standard_normal((H,W),np.float32)*.007*grain;return (np.clip(y+g[...,None],0,1)*255+.5).astype(np.uint8)[...,::-1]
def balai(t,passes):
    """reflet qui traverse la table en diagonale : [(debut, duree)]"""
    p=-99.
    for a,d in passes:
        if a<=t<=a+d:p=-24+46*((t-a)/d)
    L.set_holo(p,.14*math.sin(2*math.pi*t/max(passes[-1][0]+passes[-1][1],1)))
def image(scene,cam,t,W,H,n=16,ob=.5,it=4,bornes=None):
    N=W*H;alb,irr,spe,tmp=[np.zeros(N*3,np.float32) for _ in range(4)];g=np.zeros(N*2,np.float32)
    for k in range(n):
        tt=t+((k*(7 if n%7 else 5)%n+.5)/n-.5)*ob/F
        if bornes:tt=min(max(tt,bornes[0]),bornes[1])
        q=cam(tt);V=np.stack(scene(tt)).astype(np.float32);L.passe(W,H,len(V),V,camera(q,W,H),lum(q),TAB,k,n,int(t*F)+1,alb,irr,spe,g)
    irr/=n;spe/=n;alb/=n
    if it:L.lisse(W,H,irr,tmp,g,it,.5);L.lisse(W,H,spe,tmp,g,2,.8)
    return (alb*irr+spe).reshape(H,W,3)
def tel(V,x,y,f,ang=0,w=4.55,z=.03,ilot=True):
    h=w*1298/600;R=rot(ang);k=w/4.55;V.append(box((x,y,z),w+.44*k,h+.44*k,.44*k,None,R=R,r=.80*k,tr=lin('#2a2a2e'),gl=2.2));z+=.44*k;V.append(box((x,y,z),w+.32*k,h+.32*k,.02,None,R=R,r=.74*k,tr=lin('#060607'),gl=1.2));V.append(box((x,y,z+.02),w,h,.012,f,R=R,r=.60*k,tr=lin('#161416'),gl=1.6,em=.80))
    if ilot:i_=R@np.array([0,h/2-.31*k,0]);V.append(box((x+i_[0],y+i_[1],z+i_[2]+.032),1.42*k,.40*k,.006,None,R=R,r=.1999*k,tr=lin('#050506'),gl=.8))
# ---------- la table aux cartes, commune aux cinq stories
HX,HY=0.,300.;RW,RH=6.2,6.2*489/313;CW,CHh=4.0,4.0*489/313
RARES={'photo':(-6.0,10.6,2.4),'saisons':(5.7,9.0,-2.2),'sites':(-.2,-1.9,1.6),'outils':(-6.3,-12.6,-2.8),'fill':(6.1,-11.6,2.6)}
def nacre():
    h,w=1687,1080;Y,X=np.mgrid[0:h,0:w].astype(np.float32);p=(X*.9+Y*1.3)/620.+.35*np.sin(X/170.)+.3*np.sin(Y/230.)
    c=np.float32([(246,226,236),(232,214,250),(214,230,250),(222,246,236),(250,240,220),(250,222,226)])[:,::-1];i=np.floor(p).astype(int);f=(p-np.floor(p))[...,None];f=f*f*(3-2*f);o=c[i%6]*(1-f)+c[(i+1)%6]*f
    m=np.zeros((h,w),np.uint8);cv2.rectangle(m,(0,0),(w,h),255,-1);b=26;r=54
    i=np.zeros_like(m);cv2.rectangle(i,(b+r,b),(w-b-r,h-b),255,-1);cv2.rectangle(i,(b,b+r),(w-b,h-b-r),255,-1)
    for x,y in((b+r,b+r),(w-b-r,b+r),(b+r,h-b-r),(w-b-r,h-b-r)):cv2.circle(i,(x,y),r,255,-1,cv2.LINE_AA)
    return o,(255-i)[...,None]/255.
def table_prete(cx=None,sauf=()):
    o,m=nacre()
    for n in RARES:
        x=cv2.imread(R4+f'sy_{n}.jpg').astype(np.float32);st('R_'+n,np.clip(x*(1-m)+o*m,0,255).astype(np.uint8))
    L_=[f[:-4] for f in sorted(os.listdir(R4)) if f[:2] in('sr','ir','or','pr','pb','gr') and f.endswith('.jpg') and f[:-4] not in('sr10','sr2','sr5','sr7','fest','or3','or4')]
    for f in L_:st(f,cv2.imread(R4+f+'.jpg'))
    rg=np.random.default_rng(23);rg.shuffle(L_);P=[];k=0
    for j in range(-4,5):
        for i in range(-4,5):
            x=i*4.75+(j%2)*2.3+rg.uniform(-.75,.75);y=j*7.0+rg.uniform(-.9,.9);a=rg.uniform(-13,13)
            if abs(x)>17.5:continue
            if any(abs(x-X)<3.3 and abs(y-Y)<5.4 for X,Y,_ in RARES.values()):continue
            P.append([x,y,a,L_[k%len(L_)],CW,CHh]);k+=1
    return P
def niveaux(P):
    z=[]
    for i,(x,y,a,*_ ,w,h) in enumerate(P):
        n=0
        for j in range(i):
            X,Y,A=P[j][:3];W_,H_=P[j][4:6]
            if abs(x-X)<(w+W_)/2+1.0 and abs(y-Y)<(h+H_)/2+.7:n=max(n,z[j]+1)
        z.append(n)
    return z
