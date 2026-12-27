# story a la une « la carte s'ouvre » : la carte du metier devient un theatre de papier, chaque page est une etape
import ctypes as C,numpy as np,cv2,math,sys,os,time
S0=open('/home/claude/r3/sc2.py').read();HD='/home/claude/r4/'
exec(S0.split('ID={}')[0].replace("./r2.so","/home/claude/r4/r2m.so"))
from texth import TX
L.set_mask.argtypes=[C.c_int,C.c_int,C.c_int,C.c_void_p]
ID={};RT={}
def st(n,im):
    i=ID.setdefault(n,len(ID));g=np.ascontiguousarray(im[...,2::-1]);L.set_tex(i,g.shape[1],g.shape[0],g.ctypes.data_as(C.c_void_p));RT[n]=im.shape[1]/im.shape[0]
    if im.shape[2]==4:
        m=np.ascontiguousarray(im[...,3]);L.set_mask(i,m.shape[1],m.shape[0],m.ctypes.data_as(C.c_void_p));MK.add(n)
    return i
MK=set()
exec(S0[S0.index("lin=lambda"):S0.index("class Vid")]);exec(S0[S0.index("def rot("):S0.index("# ---------- plateau")])
def charge(n,f,mx=1900):
    x=cv2.imread(f,-1);k=min(1,mx/max(x.shape[:2]))
    if x.ndim==3 and x.shape[2]==4:       # detourage : la couleur deborde sous le bord pour eviter le lisere
        a=x[...,3];c=x[...,:3].astype(np.float32);w=(a>200).astype(np.float32);cw=cv2.GaussianBlur(c*w[...,None],(0,0),5);ww=cv2.GaussianBlur(w,(0,0),5)[...,None];c=np.where((a>200)[...,None],c,cw/np.maximum(ww,1e-3));x=np.dstack([np.clip(c,0,255).astype(np.uint8),a])
    st(n,cv2.resize(x,None,fx=k,fy=k,interpolation=cv2.INTER_AREA) if k<1 else x)
charge('carte',HD+'t/sy_saisons.jpg',4000)
for n in ('b1','f1','b2','f2','b3','f3','b4','f4','b5','f5','b6','f6','t1','t2','t3','ph1','ph2','ph3','ph4'):charge(n,HD+f'th/{n}.png',2100)
PS='/home/claude/ps/'
for i in(0,5,6,9,10,15,16):charge(f'p{i}',PS+f's_bat/pp/{i:02d}.png')
charge('a1',HD+'dom/d05.png');charge('a2',HD+'dom/d07.png')
charge('ec',PS+'s_liv/out/ecran-09.jpg')
for n,f in dict(grande='s_bat/img/grande.png',petite='s_bat/img/petite.png',tel='s_bat/img/tel.png',phare='s_bat/img/phare.png',loup='s_liv/img/n4.png',canot='s_liv/img/n1.png',car='s_liv/img/n3b.png',mad='s_liv/img/n6.png').items():charge(n,PS+f)
# ---------- la carte-livre
CX=6.4;CY=10.;K=6;E=.055;HY=CY/2;OM=97.;OUV=.75;D=.74
TT=[OUV,3.05,5.15,7.75,10.15,12.45];FERME=14.9;DF_=.95;DUR=FERME+DF_+.65        # debut de chaque page
def phi(j,t):       # j = 0 couverture, 1.. planches
    a=OM*S5(ph(t,TT[j],D if j else .95)) if j<K else 0.
    a-=(2.2*abs(ressort(t,TT[j]+(D if j else .95)*.9,6.5,2.)) if j<K else 0)
    return a*(1-S5(ph(t,FERME,DF_)))
X_=np.array([1.,0,0])
def bte(c,R,w,h,e,f,v=None,r=.0,tr=BL,gl=.5,gr=.12,foil=0.,masq=None,dos='retourne'):
    b=np.zeros(40,np.float32);b[0:3]=R[:,0];b[3:6]=R[:,1];b[6:9]=R[:,2];b[9:12]=c;b[12:15]=(w/2,h/2,e/2);b[15]=ID[f] if f else -1;b[16]=ID[v] if v else (-1 if not masq else ID[f])
    b[17:21]=(.5,1/w,.5,-1/h);b[21:25]=(.5,1/w,.5,1/h) if dos=='planche' else (.5,1/w,.5,-1/h) if masq else (.5,-1/w,.5,-1/h)
    b[25]=r;b[26],b[27]=w/2,h/2;b[30:33]=tr;b[33]=gl;b[36]=foil;b[38]=gr;b[37]=ID[masq]+1 if masq else 0;return b
def base(a):a=math.radians(a);u=np.array([0,-math.cos(a),math.sin(a)]);n=np.array([0,math.sin(a),math.cos(a)]);return u,n
def planche(V,j,a,top,bas):
    u,n=base(a);z=(K-j)*E;R=np.stack([X_,-u,n],1);c=np.array([0,HY,0])+u*CY/2+n*(z+E/2);V.append(bte(c,R,CX,CY,E,top,bas,r=CX*.066,tr=NOIR if j==0 else BL,gl=.9 if j==0 else .35,foil=.35 if j==0 else 0,dos='planche'))
def leve(V,j,t,a,tex,x,y,h,w=None,ret=0.,ang=88.,lac=0.,r=0.,e=.05,v=None,z=0.,suit=None):
    """element dresse sur la planche j ; y compte depuis la charniere"""
    w=w or h*RT[tex];t0=TT[j-1]+(.95 if j==1 else D)*.42+ret;q=ph(t,t0,.52);b=ang*S5(q)+9*ressort(t,t0+.44,7,2.6)
    f=S5(ph(t,(TT[j] if j<K else FERME)-.10,.40));b=b*(1-f)
    av=phi(j-1,t)
    if av<5 or f>=1:return
    b=min(max(b,.8),max(.5,av-3))
    u,n=base(a);c_,s_=math.cos(math.radians(b)),math.sin(math.radians(b));vv=c_*(-u)+s_*n;X=X_;N=np.cross(X,vv)
    if lac:cl_,sl=math.cos(math.radians(lac)),math.sin(math.radians(lac));X=cl_*X_+sl*(-u);N=np.cross(X,vv);N/=np.linalg.norm(N)
    p=np.array([0,HY,0])+u*y+n*((K-j)*E+E+z*s_)+X_*x;R=np.stack([X,vv,N],1);m=tex if tex in MK else None
    V.append(bte(p+vv*h/2,R,w,h,e,tex,v,r=r,tr=lin('#ece7dd') if tex[0]!='t' else NOIR,gl=.55 if tex[0]!='t' else 1.3,masq=m))
def scene(t):
    V=[]
    for j in range(K,-1,-1):
        a=phi(j,t) if j<K else 0.
        if j>0 and j<K and phi(j-1,t)<=0 and j>1:   # dessous de la pile
            planche(V,j,0,f'f{j}' if j else 'carte',f'b{j+1}');continue
        planche(V,j,a,f'f{j}' if j else 'carte',f'b{j+1}' if j<K else None)
    g=lambda j:phi(j,t) if j<K else 0.
    P=lambda j,*q,**k:leve(V,j,t,g(j),*q,**k)
    P(1,'ph4',-1.2,2.4,2.9,ret=.02,lac=-7);P(1,'ph1',1.55,3.3,3.7,ret=.09,lac=6);P(1,'ph2',-1.4,4.9,2.6,ret=.16,lac=-5);P(1,'ph3',1.75,6.1,2.9,ret=.23,lac=8)
    s_=S5(ph(t,TT[1]+1.22,.5));v_=ressort(t,TT[1]+1.70,8,3.);gx,gy,gh=-.55,3.2,8.2
    P(2,'grande',gx,gy,gh,ret=.0,e=.09);P(2,'petite',1.85+(gx+.62-1.85)*s_,5.6+(gy+.10-5.6)*s_,3.0,ret=.2,e=.07,z=gh*.487*s_+1.7*math.sin(math.pi*s_)+.12*abs(v_))
    # brochure ouverte en V, une page qui tourne
    if TT[2]<t<TT[3]+D or t>FERME:
        P(3,'phare',1.55,1.1,6.3,ret=.0,e=.08);P(3,'p0',-1.45,2.0,5.5,ret=.07,lac=-9)
        brochure(V,t,g(3))
    P(4,'a1',-1.78,1.3,5.4,ret=.0,lac=-5,r=.02,z=2.5);P(4,'a2',1.78,1.3,5.4,ret=.07,lac=5,r=.02,z=2.5);P(4,'p0',0.,3.2,5.3,ret=.15,r=.02)
    bx=-6.6+7.5*out(ph(t,TT[3]+D*.75,1.35),2.6)
    if bx>-4.6:P(4,'car',bx,5.9,2.9,w=2.9*RT['car'],ret=-.02,e=.07)
    P(5,'ec',0.,1.2,3.5,ret=.0,r=.06,z=4.6);P(5,'t2',0.,2.5,5.6,ret=.08,r=.33,e=.16);P(5,'t1',-1.98,4.1,4.7,ret=.15,lac=-14,r=.29,e=.15);P(5,'t3',1.98,4.6,4.5,ret=.22,lac=14,r=.28,e=.15)
    P(6,'phare',-1.6,1.1,5.4,ret=.0,e=.08);P(6,'mad',1.75,1.5,5.3,ret=.07,e=.08);P(6,'canot',-1.75,3.6,3.3,ret=.14,e=.07);P(6,'car',1.55,4.6,2.7,ret=.2,e=.07);P(6,'loup',-.55,6.0,3.5,ret=.27,e=.06);P(6,'petite',1.95,6.5,2.1,ret=.33,e=.06)
    return np.stack(V).astype(np.float32)
def brochure(V,t,a):
    t0=TT[2]+D*.42+.12;q=S5(ph(t,t0,.5));f=S5(ph(t,TT[3]-.1,.4));b=min(88*q*(1-f)+8*ressort(t,t0+.42,7,2.6)*(q>0),max(.5,phi(2,t)-3))
    if phi(2,t)<5 or f>=1:return
    b=max(b,.8)
    u,n=base(a);h=4.35;w=h*RT['p5'];c_,s_=math.cos(math.radians(b)),math.sin(math.radians(b));vv=c_*(-u)+s_*n;nr=np.cross(X_,vv);o=np.array([0,HY,0])+u*5.0+n*((K-3)*E+E)+X_*(-.1)
    def feuille(al,rec,ver,e=.035,dz=0.):     # al : 0 = page de droite, 180 = page de gauche ; charniere verticale
        al=math.radians(al);X=math.cos(al)*X_+math.sin(al)*nr;N=np.cross(X,vv);R=np.stack([X,vv,N],1);V.append(bte(o+X*w/2+vv*h/2+nr*dz,R,w,h,e,rec,ver,tr=BL,gl=.7))
    k=S5(ph(t,TT[2]+1.15,.62));k2=S5(ph(t,TT[2]+1.75,.62))
    feuille(162,None,'p5');feuille(18,'p16',None)
    feuille(18+144*k2+math.sin(math.pi*k2)*2,'p10','p15',e=.012,dz=.03);feuille(18+144*k+.8*(1-k),'p6','p9',e=.012,dz=.06)
def videos(t):teinte(t)
# ---------- camera
def cam(t):
    o=S5(ph(t,OUV-.05,1.25));f=S5(ph(t,FERME-.15,1.2));k=o*(1-f);u=cl((t-1.6)/(FERME-1.6))
    pas=sum(S5(ph(t,TT[j]+.05,.8)) for j in range(1,K));l=5.5*math.sin(.9*pas+.5)
    w=8.35-.18*cl(t/OUV)*(1-k);w=w*(1-k)+(8.35-.25*math.sin(2.1*pas))*k;p=6*(1-k)+60*k
    global ZC;ZC=(2.35)*k;return [0.,-.05*(1-k)+.95*k,w,p,-4*(1-k)+l*k,-1.2*(1-k)+.5*math.sin(1.3*pas+1)*k]
FOC=1.62;ZC=0;exec(S0[S0.index("def camera("):S0.index("if __name__")])
_c=camera
def camera(q,W,H):c=_c(q,W,H);c[2]+=ZC;return c
def lum(q):
    x,y,w,p,l,r=q;li=np.zeros(28,np.float32);li[0:3]=(-10,-16,24);li[3:6]=(2.6,-1.6,0);li[6:9]=(.6,1.6,1.8);li[9:12]=np.array([1.00,.95,.875])*1.24;li[12:15]=np.array([.80,.88,1.0])*.50;li[15:18]=(0,1.,20.);li[18]=.72;li[19]=.0;li[20:22]=(1.5,-1.);li[22:25]=(-2,20,10);li[25]=1.1;return li
SOL=[np.array(lin(c),np.float32) for c in('#E6D3B8','#DDD8CE','#E8A62B','#93C6E0','#0A3530','#C4211A','#E8A62B')];TAB=SOL[0].copy()
def teinte(t):
    c=SOL[0]
    for j in range(6):c=c+(SOL[j+1]-c)*S5(ph(t,TT[j]+(.35 if j==0 else .12),.6))
    TAB[:]=c+(SOL[0]-c)*S5(ph(t,FERME+.1,.7))
# ---------- bandeau
BD=cv2.imread(HD+'th/bandeau.png',-1);XT=[[cv2.imread(HD+f'th/x{i}{q}.png',-1) for q in 'td'] for i in range(6)];HB=360
def bandeau(im,t):
    H,W=im.shape[:2];s=W/1080;a=S5(ph(t,OUV+.55,.5))*(1-S5(ph(t,FERME-.05,.4)))
    if a<=0:return im
    y0=round(H-a*HB*s);B_=cv2.resize(BD,None,fx=s,fy=s,interpolation=cv2.INTER_AREA) if s!=1 else BD;im=im.copy()
    def pose(c,y,h0,h1):       # c RGBA, visible entre h0 et h1
        ya,yb=max(y,h0,0),min(y+c.shape[0],h1,H)
        if yb<=ya:return
        q=c[ya-y:yb-y];al=q[...,3:].astype(np.float32)/255;im[ya:yb,:q.shape[1]]=(im[ya:yb,:q.shape[1]]*(1-al)+q[...,:3]*al+.5).astype(np.uint8)
    pose(B_,y0,0,H)
    for i in range(6):
        ta=TT[i]+(.75 if i==0 else .28);tb=(TT[i+1]+.10) if i<5 else 99
        if not ta-.1<t<tb+.4:continue
        for m,(c,d) in enumerate(zip(XT[i],(0,.07))):
            c=cv2.resize(c,None,fx=s,fy=s,interpolation=cv2.INTER_AREA) if s!=1 else c;e=out(ph(t,ta+d,.5),3.6);z=S5(ph(t,tb+d*.4,.3))
            fen=(y0+round((40 if m==0 else 168)*s),y0+round((168 if m==0 else 330)*s));dy=round(((1-e)*130-z*130)*s);pose(c,y0+dy,*fen)
    return im
if __name__=='__main__':
    A=sys.argv
    if A[1]=='pl':
        n,c=int(A[2]),int(A[3]);o=[];a,b=(float(A[5]),float(A[6])) if len(A)>5 else (0,DUR)
        for i in range(n):
            t=a+(b-a)*(i+.5)/n;im=np.ascontiguousarray(bandeau(dev(rendu(t,270,480,6),i,0),t));cv2.putText(im,f'{t:.2f}',(6,20),0,.55,(0,0,255),2);o.append(im)
        while len(o)%c:o.append(o[0]*0)
        S=np.vstack([np.hstack(o[r:r+c]) for r in range(0,len(o),c)]);k=min(1,2400/S.shape[1]);cv2.imwrite(A[4],cv2.resize(S,None,fx=k,fy=k,interpolation=cv2.INTER_AREA));print(DUR)
    elif A[1]=='im':cv2.imwrite('e.jpg',np.hstack([bandeau(dev(rendu(float(x),1080,1920,12)),float(x)) for x in A[2:]]),[1,92])
    else:
        W,H=1080,1920;os.makedirs('s_th',exist_ok=True)
        for i in range(int(DUR*F)):
            p=f's_th/{i:04d}.jpg'
            if os.path.exists(p):continue
            t=(i+.5)/F;mv=any(TT[j]-.1<t<TT[j]+1.35 for j in range(K)) or t>FERME-.15;cv2.imwrite('/tmp/st3.jpg',bandeau(dev(rendu(t,W,H,22 if mv else 12),i),t),[1,97]);__import__('shutil').move('/tmp/st3.jpg',p)
