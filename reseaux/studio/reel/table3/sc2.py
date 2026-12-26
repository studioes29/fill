import ctypes as C,numpy as np,cv2,math,sys,os,time
L=C.CDLL('./r2.so');fp=np.ctypeslib.ndpointer(np.float32,flags='C');L.start()
L.passe.argtypes=[C.c_int]*3+[fp]*4+[C.c_int,C.c_int,C.c_uint32]+[fp]*4;L.lisse.argtypes=[C.c_int,C.c_int,fp,fp,fp,C.c_int,C.c_float]
P='/home/claude/repos/site/projets/';F=24;B=60/140;BAR=4*B;T=lambda b,q=0:b*BAR+q*B;DUR=19*BAR
ID={}
def st(n,im):
    i=ID.setdefault(n,len(ID));im=np.ascontiguousarray(im[...,::-1]);L.set_tex(i,im.shape[1],im.shape[0],im.ctypes.data_as(C.c_void_p));return i
for f in sorted(os.listdir('t')):st(f[:-4],cv2.imread('t/'+f))
lin=lambda h:[((int(h[i:i+2],16)/255+.055)/1.055)**2.4 for i in(1,3,5)]
class Vid:
    def __init__(s,n,f,d,v=1,crop=None):s.n,s.d,s.v,s.k=n,d,v,-1;s.c=cv2.VideoCapture(P+f);s.N=int(s.c.get(7));s.crop=crop;s.pos=-1;s.aller(0)
    def aller(s,t):
        k=int(min(s.N-2,max(0,s.d*30+max(0,t)*30*s.v)))
        if k==s.k:return
        if k<s.pos or k>s.pos+60:s.c.set(1,k);s.pos=k-1
        while s.pos<k:s.c.grab();s.pos+=1
        im=s.c.retrieve()[1]
        if s.crop:x0,y0,x1,y1=s.crop;im=im[y0:y1,x0:x1]
        st(s.n,im);s.k=k
def rot(rz=0,rx=0,ry=0):
    a,b,c=[math.radians(v) for v in(rx,ry,rz)];X=np.array([[1,0,0],[0,math.cos(a),-math.sin(a)],[0,math.sin(a),math.cos(a)]]);Y=np.array([[math.cos(b),0,math.sin(b)],[0,1,0],[-math.sin(b),0,math.cos(b)]]);Z=np.array([[math.cos(c),-math.sin(c),0],[math.sin(c),math.cos(c),0],[0,0,1]]);return Z@X@Y
NOIR=lin('#1b1a1c');BL=lin('#efe9df')
def box(c,w,h,e,f,v=None,R=None,r=.06,tr=BL,gl=.5,foil=0,uv=(0,0,1,1),gr=.5,bas=True,cb=(0,0)):
    """c = centre (x, y, z du dessous) ; f, v = textures recto, verso"""
    if R is None:R=np.eye(3)
    b=np.zeros(40,np.float32);b[0:3]=R[:,0];b[3:6]=R[:,1];b[6:9]=R[:,2];b[9:12]=c;b[11]+=e/2;b[12:15]=(w/2,h/2,e/2);b[15]=ID[f] if f else -1;b[16]=ID[v] if v else -1
    u0,v0,u1,v1=uv;b[17:21]=((u0+u1)/2,(u1-u0)/w,(v0+v1)/2,-(v1-v0)/h);b[21:25]=((u0+u1)/2,-(u1-u0)/w,(v0+v1)/2,-(v1-v0)/h);b[25]=r;b[26],b[27]=w/2,h/2;b[30:33]=tr;b[33]=gl;b[34],b[35]=cb;b[36]=foil;b[38]=gr;return b
# ---------- allures
cl=lambda x,a=0.,b=1.:a if x<a else b if x>b else x
def S5(x):x=cl(x);return x*x*x*(x*(6*x-15)+10)
def out(x,k=3.):x=cl(x);return 1-(1-x)**k
def ph(t,a,d):return cl((t-a)/d)
def ressort(t,a,k=9,f=5.):       # petit amorti apres un contact
    u=t-a;return math.exp(-k*u)*math.sin(2*math.pi*f*u) if u>0 else 0
# ---------- plateau
MX=[-8.1,0,8.1];YA,YB=-.27,-12.87;MW,MH=7.5,12.;NM=[('photo',MX[0],YA),('saisons',MX[1],YA),('sites',MX[2],YA),('outils',MX[0],YB),('graph',MX[1],YB),('fill',MX[2],YB)];PO={n:(x,y) for n,x,y in NM}
FD={'photo':'#171413','saisons':'#EE6A55','sites':'#1B1F63','outils':'#F5C945','graph':'#0E6E78','fill':'#B9A6F5'}
TH={'photo':2,'saisons':5,'sites':7,'outils':9,'graph':11,'fill':13};ME=.05
CW,CH_=5.6,9.
VD={'soute':Vid('v_soute','la-soute/mo/site.mp4',0.3,1.5),'gros':Vid('v_gros','gros-temps/mo/site.mp4',3.0,1.7),'esp':Vid('v_esp','fill/mo/espace.mp4',.4,2.2)}
for n,f,d,v in(('o0','plateforme-interne/mo/relance.mp4',2.2,1.5),('o1','kerlaouen/mo/pret.mp4',.5,1.6),('o2','flouz/mo/tableau.mp4',.5,1.6)):VD[n]=Vid('v_'+n,f,d,v,(615,0,1085,1000))
rg=np.random.default_rng(5)
# photos : pile puis etalement
NP=26;GX_,GY_=1.36,2.04;cases=[(c,r) for r in range(4) for c in range(6)]
PH=[]
def grille():
    # 26 cartes : rangs de 7, 6, 7, 6
    o=[];ys=[-6.55,-8.0,-9.45,-10.7]
    for r,n in enumerate((7,6,7,6)):
        for c in range(n):o.append((-2.72+5.44*(c+.5*(n==6)*1.0)/(6),ys[r],r,c))
    return o
GR=grille();ordre=rg.permutation(26);BIG={9:0,3:1,16:2,21:3,11:4}  # case -> grande photo
JT=rg.uniform(-1,1,(26,3))
def photos(t,V):
    x0,y0=PO['photo'];yt=y0+MH/2;t0=T(2);bat=[t0-.12+B*k for k in range(5)];te=t0+B*5.3
    cx,cy=x0,yt-8.6;petites=[i for i in range(26) if i not in BIG]
    autres=iter(range(21));q=0
    for i,(gx,gy,r,c) in enumerate(GR):
        fx,fy=x0+gx,yt+gy;a=JT[i,0]*4.5;zf=ME+.012+.017*(r*7+c)+.004
        if i in BIG:
            k=BIG[i];tb=bat[k]
            if t<tb-.17 and k>0:continue
            h=(1-ph(t,tb-.17,.17)**2)*.62 if k else 0;zp=ME+.012+.035*(k+21*.45);e=S5(ph(t,te+.03*k,.95));X=cx+(fx-cx)*e+(1-ph(t,tb-.17,.17))*.35*(1 if k%2 else -1)*(k>0);Y=cy+(fy-cy)*e
            z=zp+(zf-zp)*S5(ph(t,te+.45,.6))+h;R=rot(JT[i,1]*1.6*(1-e)+a*e+ressort(t,tb)*1.2*(k>0),rx=6*(1-ph(t,tb-.17,.17))*(k>0))
            V.append(box((X,Y,z),GX_,GY_,.03,f'g{k}',R=R,r=.075,tr=NOIR,gl=1.1))
        else:
            j=next(autres);e=S5(ph(t,te+.03*j,.72))
            if t<te:continue
            zp=ME+.012+.0158*j;X=cx+(fx-cx)*e;Y=cy+(fy-cy)*e;V.append(box((X,Y,zp+(zf-zp)*S5(ph(t,te+.45,.6))),GX_,GY_,.015,f'a{j}',R=rot(a*e),r=.075,tr=NOIR,gl=1.))
# brochures
def page(V,x,y,z,w,h,a,f,v,n=14,ep=.012):
    """page tournee autour de la reliure (bord gauche x) ; a = 0 a plat a droite, 1 a plat a gauche"""
    th=math.pi*a;fl=math.sin(math.pi*a);px,pz=x,z;s=w/n
    for i in range(n):
        u=(i+.5)/n;an=th-fl*(.95*(1-u)**1.0-.10)*(1.15 if a<.5 else .9)+fl*.55*(u-.5);an=cl(an,0,math.pi);dx,dz=math.cos(an)*s,math.sin(an)*s
        b=box((px+dx/2,y,pz+dz/2-ep/2),s*1.03,h,ep,f,v,R=rot(ry=-math.degrees(an)),r=0,gl=.55,uv=(i/n,0,(i+1)/n,1));b[21:23]=((i+.5)/n,-(1/n)/s);b[21]=1-(i+.5)/n;b[22]=(-1/n)/s*-1*-1
        V.append(b);px+=dx;pz+=dz
def saisons(t,V):
    x0,y0=PO['saisons'];yt=y0+MH/2;t0=T(5);w,h=2.22,3.13
    for k,(f,dx,dy,a,tb) in enumerate((('b_atrium',-1.75,-7.0,3,t0+B*1),('b_marelle',1.75,-7.0,-3,t0+B*2))):
        if t<tb-.24:continue
        u=ph(t,tb-.24,.24);hh=(1-u*u)*1.6;V.append(box((x0+dx,yt+dy,ME+.01+hh),w*1.02,h*1.02,.13,f,R=rot(a+ressort(t,tb)*1.5,rx=9*(1-u),ry=5*(1-u)*(1 if k else -1)),r=.02,gl=1.))
    tb=t0+B*3
    if t<tb-.24:return
    u=ph(t,tb-.24,.24);hh=(1-u*u)*1.6;o=S5(ph(t,tb+.30,.62));xs=x0-w/2*(1-o);ys=yt-10.3;z=ME+.01+hh
    PG=[('b_c0','b_p0'),('b_p1','b_p2'),('b_p3','b_p4')];TT=[tb+.30,tb+B*2,tb+B*3.2];D=.62
    V.append(box((xs+w/2,ys,z),w,h,.10,'b_p5',r=0,gl=.8))
    for i,(f,v) in enumerate(PG):
        a=S5(ph(t,TT[i],D));ep=.022;n=len(PG)
        if a<=0:V.append(box((xs+w/2,ys,z+.10+ep*(n-1-i)),w,h,ep,f,v,r=0,gl=.9))
        elif a>=1:V.append(box((xs-w/2,ys,z+.10+ep*i),w,h,ep,f,v,R=rot(ry=180),r=0,gl=.9))
        else:page(V,xs,ys,z+.10+ep*(n-1-i)*(1-a)+ep*i*a+ep/2,w,h,a,f,v)
    if o>.5:V.append(box((xs-w/2,ys,z),w,h,.098*cl((o-.5)*2),None,r=0))
def ecran(V,x,y,z,w,h,f,R=None):
    V.append(box((x,y,z),w,h,.14,None,R=R,r=.16,tr=lin('#26262b'),gl=1.));q=np.array([0,0,.14]);q=(R@q if R is not None else q);V.append(box((x+q[0],y+q[1],z+q[2]),w-.2,h-.2,.006,f,R=R,r=.09,tr=NOIR,gl=1.5,gr=0))
def sites(t,V):
    x0,y0=PO['sites'];yt=y0+MH/2;t0=T(7);w=5.5;h=(w-.2)/1.6+.2
    for k,(f,dx,dy,tb) in enumerate((('v_soute',-.7,-7.15,t0),('v_gros',.0,-8.55,t0+BAR*.75),('fa',.7,-9.95,t0+BAR*1.35))):
        if t<tb-.42 and k:continue
        e=out(ph(t,tb-.42,.55),3.4) if k else 1;ecran(V,x0+dx+(1-e)*8.5,yt+dy,ME+.01+.16*k+.12*(1-e),w,h,f,rot(-1.6*(k-1)*0+(1-e)*-7))
def outils(t,V):
    x0,y0=PO['outils'];yt=y0+MH/2;t0=T(9);w,h=2.16,4.6
    for k in range(3):
        tb=t0+B*(1+k)
        if t<tb-.26:continue
        u=ph(t,tb-.26,.26);V.append(box((x0-2.36+2.36*k,yt-8.55,ME+.01+(1-u*u)*1.9),w,h,.07,f'v_o{k}',R=rot(ressort(t,tb)*1.6,rx=10*(1-u)),r=.13,tr=NOIR,gl=1.2,gr=.2))
def graph(t,V):
    x0,y0=PO['graph'];yt=y0+MH/2;t0=T(11);w,h=1.27,4.9;px,py=x0,yt-11.35
    tb=t0+B*.9
    if t<tb-.3:return
    e=out(ph(t,tb-.3,.34),2.5);o=S5(ph(t,tb+.30,1.0));o=o+.035*ressort(t,tb+1.15,6,2.2)
    for i in range(8):
        a=(3.5-i)*12.4*o*1.0+(1-o)*-2;ra=math.radians(a);d=h/2-.32;cx,cy=px-math.sin(ra)*d,py+math.cos(ra)*d-(1-e)*6
        V.append(box((cx,cy,ME+.012+.032*i),w,h,.028,f'nu{i}',R=rot(a),r=.10,gl=.9,gr=.35))
    # axe du nuancier
    V.append(box((px,py-(1-e)*6,ME+.275),.26,.26,.05,None,r=.129,tr=lin('#c9c4bb'),gl=3.))
def fill(t,V):
    x0,y0=PO['fill'];yt=y0+MH/2;t0=T(13);w=6.7;h=(w-.2)/1.6+.2;tb=t0+B*.5
    if t<tb-.45:return
    e=out(ph(t,tb-.45,.6),3.4);ecran(V,x0+(1-e)*8.5,yt-8.75,ME+.01+.1*(1-e),w,h,'v_esp',rot((1-e)*-6))
OP=[(-3.05,20.33),(3.05,20.33),(-3.05,10.83),(3.05,10.83)];FI=[(-9.15,10.83),(-3.05,10.83),(3.05,10.83),(9.15,10.83)]
def titre(t,V):
    for k,c in enumerate('2026'):
        tf=T(0,.25+k*.5);a=S5(ph(t,tf,.46));ry=-180*(1-a);s=S5(ph(t,T(0,3.05)+(.26-.05*k if k<2 else .05*(3-k)),.95));z=ME+math.sin(math.pi*a)*CW*.5+.35*math.sin(math.pi*s)*(1 if k<2 else .6)
        x=OP[k][0]+(FI[k][0]-OP[k][0])*s;y=OP[k][1]+(FI[k][1]-OP[k][1])*s
        if k==3:
            b=S5(ph(t,T(16),.62));ry+=180*b;z+=math.sin(math.pi*b)*CW*.55;ver='n7' if t>T(3) else 'dos'
        else:ver='dos'
        V.append(box((x,y,z),CW,CH_,.09,'n'+c,ver,R=rot(ry=ry,rz=ressort(t,tf+.46)*.5),r=.30,tr=NOIR,gl=1.3,foil=.85,gr=.55))
    s=S5(ph(t,T(0,3.05)+.26,.95));b=S5(ph(t,T(16,.5),.62));V.append(box((0,26.75+(17.37-26.75)*s,ME+math.sin(math.pi*b)*1.7),11.7,3.07,.09,'bilan','voeux2',R=rot(rx=180*b),r=.30,tr=NOIR,gl=1.1,gr=.55))
st('dos',np.full((64,64,3),(24,22,22),np.uint8));st('voeux2',cv2.rotate(cv2.imread('t/voeux.png'),cv2.ROTATE_180))
def scene(t):
    V=[]
    for n,x,y in NM:V.append(box((x,y,.0),MW,MH,ME,'m_'+n,r=.22,tr=lin(FD[n]),gl=.55,gr=.8))
    titre(t,V)
    # chaque contenu existe des qu'il arrive, et reste
    for n,f in(('photo',photos),('saisons',saisons),('sites',sites),('outils',outils),('graph',graph),('fill',fill)):
        if t>T(TH[n])-.9:f(t,V)
    return np.stack(V).astype(np.float32)
def videos(t):
    if T(7)-.9<t:VD['soute'].aller(min(t,T(9))-T(7)+.2);VD['gros'].aller(min(t,T(9)+.4)-T(7,2.6))
    if T(9)-.9<t:
        for k in range(3):VD[f'o{k}'].aller(min(t,T(11)+.4)-T(9,1+k))
    if T(13)-.9<t:VD['esp'].aller(min(t,T(14,2.6))-T(13,.6))
# ---------- camera : cible x, y, largeur vue, inclinaison (haut), derive laterale, rotation
def mat(n,dx=0,dy=0,w=7.75,p=0,l=0,r=0):x,y=PO[n];return(x+dx,y+dy,w,p,l,r)
yp=YA+6-8.6
K=[(0,(0,17.2,15.0,8,-6,-1.0)),(T(0,2.95),(0,17.25,15.8,6,2,0)),(T(1,1.7),(0,.1,25.9,0,0,0)),(T(1,2.7),(0,.05,25.5,0,0,0)),
   (T(2)-.03,(PO['photo'][0],yp+.05,1.16,0,0,-3)),(T(2,4.75),(PO['photo'][0],yp-.02,1.04,0,0,2)),(T(3,3.),mat('photo',0,-.2,8.0,13,-5,-.8)),(T(5)-.62,mat('photo',0,-.1,7.6,5,3,.4))]
for n,b in(('saisons',5),('sites',7),('outils',9),('graph',11),('fill',13)):
    s=1 if b in(5,9,13) else -1;K+=[(T(b)+.34,mat(n,.05*s,-.25,8.05,14,6*s,.9*s)),(T(b+2)-.62 if n!='fill' else T(14,2.2),mat(n,0,-.1,7.6,5,-3*s,-.4*s))]
K+=[(T(15,.4),(0,-.1,26.3,3,0,0)),(T(16),(0,-.05,25.7,0,0,0)),(T(19),(0,.0,24.7,0,0,0))]
LI={0,2,3,5,7,9,11,13,15,17,18}          # segments a derive lente
def cam(t):
    i=max(j for j in range(len(K)) if K[j][0]<=t);i=min(i,len(K)-2);a,b=K[i],K[i+1];x=cl((t-a[0])/(b[0]-a[0]));A,Bb=a[1],b[1]
    lent=abs(math.log(Bb[2]/A[2]))<.13 and math.hypot(A[0]-Bb[0],A[1]-Bb[1])<1.2
    e=x+0*x if lent else S5(x)*.86+x*.14 if False else S5(x)
    if lent:e=.5*x+.5*(x*x*(3-2*x))
    w=math.exp(math.log(A[2])*(1-e)+math.log(Bb[2])*e);d=math.hypot(A[0]-Bb[0],A[1]-Bb[1])
    if not lent and d>4 and min(A[2],Bb[2])>5 and max(A[2],Bb[2])<12:w*=1+.22*math.sin(math.pi*e)     # grue : on monte, on glisse, on redescend
    if max(A[2],Bb[2])/min(A[2],Bb[2])>4:      # grands ecarts : on centre a l'ecran pendant le trajet
        g=(w-A[2])/(Bb[2]-A[2]);q=[A[j]+(Bb[j]-A[j])*(g if j<2 else e) for j in range(6)]
    else:q=[A[j]+(Bb[j]-A[j])*e for j in range(6)]
    q[2]=w;return q
FOC=1.62
def camera(q,W,H):
    x,y,w,p,l,r=q;D=w*FOC;a,b,c=map(math.radians,(p,l,r));f=np.array([math.sin(b)*math.cos(a),math.sin(a),-math.cos(a)*math.cos(b)]);f/=np.linalg.norm(f);o=np.array([x,y,.1])-f*D
    up=np.array([math.sin(c),math.cos(c),0]);X=np.cross(f,up);X/=np.linalg.norm(X);Y=np.cross(X,f);return np.array([*o,*X,*Y,*f,FOC*W,.0045*D if w>3 else .0022*D,D],np.float32)
def lum(q):
    x,y,w,p,l,r=q;w=max(w,6.2);k=cl((w-8)/17);ex,ey=-13-3*k,17+3*k
    li=np.zeros(28,np.float32);li[0:3]=(x+ex,y+ey,20);li[3:6]=(2.6,1.9,0);li[6:9]=(-.9,1.6,1.6);li[9:12]=np.array([1.00,.95,.875])*1.62;li[12:15]=np.array([.80,.88,1.0])*.27;li[15:18]=(x-.12*w,y+.22*w,w*1.05);li[18]=.42+.26*k;li[19]=.5;li[20:22]=(1.5,-1.);li[22:25]=(x-.2*w+4,y+16+w*.4,7+w*.25);li[25]=1.5-.7*k;return li
TAB=np.array(lin('#E6D3B8'),np.float32)
def rendu(t,W,H,n=16,ob=.5,it=4):
    videos(t);N=W*H;alb,irr,spe,tmp=[np.zeros(N*3,np.float32) for _ in range(4)];g=np.zeros(N*2,np.float32)
    for k in range(n):
        tt=t+((k*7%n+.5)/n-.5)*ob/F;q=cam(max(0,min(tt,DUR)));V=scene(tt);L.passe(W,H,len(V),V,camera(q,W,H),lum(q),TAB,k,n,int(t*F)+1,alb,irr,spe,g)
    irr/=n;spe/=n;alb/=n
    if it:L.lisse(W,H,irr,tmp,g,it,.5);L.lisse(W,H,spe,tmp,g,2,.8)
    return (alb*irr+spe).reshape(H,W,3)
def dev(x,i=0,grain=1.):
    H,W=x.shape[:2];s=cv2.resize(x,(W//8,H//8),interpolation=cv2.INTER_AREA);h=cv2.GaussianBlur(np.maximum(s-.75,0),(0,0),W/8*.03);x=x+cv2.resize(h,(W,H))*.10
    x=np.maximum(x,0)*.86;x=np.where(x>.62,.62+.38*(1-np.exp(-(x-.62)/.38)),x)
    y=np.where(x<.0031308,12.92*x,1.055*x**(1/2.4)-.055).astype(np.float32);y=y+.035*(y-.5)*(1-np.abs(2*y-1));g=np.random.default_rng(i).standard_normal((H,W),np.float32)*.007*grain;return (np.clip(y+g[...,None],0,1)*255+.5).astype(np.uint8)[...,::-1]
if __name__=='__main__':
    W=int(sys.argv[1]);H=W*16//9;ts=[float(eval(a,{'T':T})) for a in sys.argv[3:]];n=int(sys.argv[2]);o=[]
    for t in ts:
        a=time.time();im=dev(rendu(t,W,H,n));print(round(t,2),round(time.time()-a,2),'s',flush=True);o.append(im)
    cv2.imwrite('e.jpg',np.hstack(o),[1,92])
