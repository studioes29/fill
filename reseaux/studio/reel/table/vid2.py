import cv2,numpy as np,subprocess,json,sys,glob,os,math
sys.path.insert(0,'/home/claude/bilan/v6')
B_='/home/claude/repos/fill/assets/reseaux/studio/2026-12-30-studio-bilan-2026/';W,H,F=1080,1920,24
B=60/140;BAR=4*B;T=lambda b,q=0:b*BAR+q*B;DUR=15*BAR
TW,TH=24.,42.667;V6='/home/claude/bilan/v6/'
def table():
    if os.environ.get('ESSAI'):
        im=cv2.imread('tp.jpg');return cv2.resize(im,(1920,3413),interpolation=cv2.INTER_CUBIC)
    if not os.path.exists('table.png'):
        from post import dev
        HH=6827//2*2;ov=.006;acc=None
        L=[dev(V6+f'tb{i}.exr',i) for i in range(4)]
        w=L[0].shape[1];o=np.zeros((HH,w,3),np.float32);p=np.zeros((HH,1,1),np.float32)
        for i,s in enumerate(L):   # bande i : du bas (0) vers le haut (3)
            y1=HH-int(round(max(0,i/4-ov)*HH));y0=y1-s.shape[0]
            if i==3:y0=0;y1=s.shape[0]
            r=np.ones(s.shape[0],np.float32);m=60;r[:m]=np.linspace(.01,1,m);r[-m:]=np.linspace(1,.01,m)
            if i==3:r[:m]=1
            if i==0:r[-m:]=1
            o[y0:y1]+=s*r[:,None,None];p[y0:y1]+=r[:,None,None]
        cv2.imwrite('table.png',np.clip(o/np.maximum(p,1e-6),0,255).astype(np.uint8))
    return cv2.imread('table.png')
TB=table();PX=TB.shape[1]/TW
def lire(p):
    c=cv2.VideoCapture(B_+p);o=[]
    while True:
        ok,f=c.read()
        if not ok:return o
        o.append(f)
VS,VO,VM=lire('p03c.mp4'),lire('p05c.mp4'),lire('p08c.mp4')
# cartes animees : on repose la carte filmee sur la carte du plateau
CS=dict(im=VS,box=(217,167,866,1181),c=(-5.9,-14.55),w=4.9,v=2.7,a=20);CO=dict(im=VO,box=(235,201,843,1156),c=(5.9,-14.55),w=4.9,v=2.2,a=4)
def tpx(x,y):return (x+TW/2)*PX,(TH/2-y)*PX
def poser(d,q):
    im=d['im'];f=im[min(len(im)-1,int(q))];x0,y0,x1,y1=d['box'];w=int(round(d['w']*PX*1.004));h=int(round(w*489/313));p=cv2.resize(f[y0:y1,x0:x1],(w,h),interpolation=cv2.INTER_CUBIC)
    if 'm' not in d:
        r=int(w*24/313);m=np.zeros((h,w),np.uint8);cv2.rectangle(m,(r,2),(w-r-1,h-3),255,-1);cv2.rectangle(m,(2,r),(w-3,h-r-1),255,-1)
        for a in((r,r),(w-r-1,r),(r,h-r-1),(w-r-1,h-r-1)):cv2.circle(m,a,r-2,255,-1)
        d['m']=cv2.GaussianBlur(m,(0,0),1.1)[...,None].astype(np.float32)/255
    cx,cy=tpx(*d['c']);X,Y=int(round(cx-w/2)),int(round(cy-h/2));z=TB[Y:Y+h,X:X+w];m=d['m'];TB[Y:Y+h,X:X+w]=(p*m+z*(1-m)).astype(np.uint8);return X,Y,w,h
ORD=[('mp',(-5.9,13.0),(-5.9,11.2)),('mc',(5.9,13.0),(5.9,11.2)),('mg',(5.9,.35),(7.1,-1.35)),('mf',(-5.9,.35),(-6.95,-1.1)),('ms',(-5.9,-13.0),(-5.9,-14.55)),('mo',(5.9,-13.0),(5.9,-14.55))]
ST=1.5*BAR
# reperes de camera : t, x, y, largeur vue, inclinaison, rotation, forme d'arrivee
K=[(0,0,-.75,4.75,0,0,'l'),(T(1),0,-.55,5.6,6,-1.5,'io'),(T(1,3.0),0,0,25.0,0,0,'l'),(T(2)-.26,0,.1,24.3,0,0,'x')]
for i,(n,c,h) in enumerate(ORD):
    t=T(2)+i*ST;s=1 if i%2 else -1;g=n in('mg','mf');w=12.9 if g else 12.7
    K+=[(t+.10,c[0]+.12*s,c[1]-(.2 if g else -.2),w,23,2.4*s,'l'),(t+2*B-.10,c[0]+.2*s,c[1]-(.4 if g else .3),w*.965,20,1.8*s,'x'),(t+2*B+.26,h[0],h[1]+.1,5.9 if not g else 5.3,9,-2.0*s,'l'),(t+ST-.24,h[0]-.1*s,h[1]-.12,5.35 if not g else 4.85,4,-1.0*s,'x')]
K+=[(T(11)+.62,0,0,25.6,0,0,'l'),(T(12)-.42,0,-.1,24.4,0,1.5,'in'),(T(12),0,-.75,1.5,0,7,'l')]
def ez(x,m):
    if m=='l':return x
    if m=='io':return x*x*x*(x*(6*x-15)+10)
    if m=='in':return x**3.2
    return 1-(1-x)**3.2 if x>.5 and False else (4*x**3 if x<.5 else 1-(-2*x+2)**3/2)
def cam(t):
    t=max(0,min(t,K[-1][0]-1e-6));i=max(j for j in range(len(K)) if K[j][0]<=t);a,b=K[i],K[min(i+1,len(K)-1)]
    e=ez((t-a[0])/max(1e-6,b[0]-a[0]),a[6]);w=math.exp(math.log(a[3])+(math.log(b[3])-math.log(a[3]))*e)
    # grands deplacements : on prend un peu de recul au milieu du trajet
    d=math.hypot(b[1]-a[1],b[2]-a[2])
    if a[6]=='x' and d>5:w*=1+.30*math.sin(math.pi*e)
    q=[a[j]+(b[j]-a[j])*e for j in(1,2,4,5)];return q[0],q[1],w,q[2],q[3]
FO=1.75
def homo(x,y,w,p,r):
    f=FO*W;D=w*FO;p,r=math.radians(p),math.radians(r);Rz=np.array([[math.cos(r),-math.sin(r),0],[math.sin(r),math.cos(r),0],[0,0,1]]);Rx=np.array([[1,0,0],[0,math.cos(p),-math.sin(p)],[0,math.sin(p),math.cos(p)]])
    R=Rx@Rz;K_=np.array([[f,0,W/2],[0,f,H/2],[0,0,1.]])
    A=np.array([[1/PX,0,-TW/2-x],[0,1/PX,-(TH/2-y)],[0,0,1]])   # pixels table vers plan (y vers le bas)
    return K_@np.column_stack([R[:,0],R[:,1],np.array([0,0,D])])@A
CREME=tuple(int(v) for v in np.median(TB[4:14,300:900].reshape(-1,3),0))
PY=[TB,None,None]
def niveaux():PY[1]=cv2.resize(PY[0],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA);PY[2]=cv2.resize(PY[1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
poser(CS,CS['a']);poser(CO,CO['a']);niveaux()
def maj(r):
    X,Y,w,h=r;X-=X%4;Y-=Y%4;w+=8;h+=8;w-=w%4;h-=h%4;a=cv2.resize(TB[Y:Y+h,X:X+w],(w//2,h//2),interpolation=cv2.INTER_AREA);PY[1][Y//2:Y//2+h//2,X//2:X//2+w//2]=a;PY[2][Y//4:Y//4+h//4,X//4:X//4+w//4]=cv2.resize(a,(w//4,h//4),interpolation=cv2.INTER_AREA)
def pris(M,w):
    s=W/(w*PX);l=0 if s>.62 else 1 if s>.31 else 2;S=np.diag([2.**l,2.**l,1]);return cv2.warpPerspective(PY[l],M@S,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=CREME)
def lum(t):   # ambiance, force du faisceau
    pts=[(0,.16),(T(1),.16),(T(1,2.2),.96),(T(2)-.3,.92),(T(2)+.12,.20),(T(11)-.1,.20),(T(11)+.6,1.),(T(12),1.)]
    return float(np.interp(t,[p[0] for p in pts],[p[1] for p in pts]))
YY,XX=np.mgrid[0:H//8,0:W//8].astype(np.float32);
def lumiere(t,M,x,y,w):
    a=lum(t);IM=np.linalg.inv(M);u,v=XX*8+4,YY*8+4;d=IM[2,0]*u+IM[2,1]*v+IM[2,2];X=(IM[0,0]*u+IM[0,1]*v+IM[0,2])/d/PX-TW/2;Y=TH/2-(IM[1,0]*u+IM[1,1]*v+IM[1,2])/d/PX
    fx,fy=x,y+.03*w;r=np.sqrt(((X-fx)/(w*.62))**2+((Y-fy)/(w*.98))**2);s=1/(1+np.maximum(0,r-.42)**2*9);k=.8*max(0,math.sin((t/BAR)*2*math.pi))*.03
    L=(a+(1.08+k-a)*s)*(1-.20*((XX/(W/8)-.5)**2+(YY/(H/8)-.5)**2)*2);L=cv2.resize(L.astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC);return np.clip(L*200,0,255).astype(np.uint8)
NOIR=tuple(int(q) for q in np.median(VM[-1][2:14,60:1020].reshape(-1,3),0));T8=T(12,2)-1.42
def mur(t,s0=1.):
    u=t-T8;f=VM[max(0,min(len(VM)-1,int(u*24)))];FU=H/1350;z=ez(min(1,max(0,(u-1.95)/.62)),'io');s=(FU+(1.-FU)*z)*s0*(1+.012*min(1,max(0,(u-2.2)/3.4)));y=H/2-50*z
    g=cv2.warpAffine(f,np.float32([[s,0,W/2-540*s],[0,s,y-675*s]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=NOIR);h=int(round(y-675*s)),int(round(y+675*s))
    for e,sg in((h[0],1),(h[1],-1)):
        for q in range(26):
            r=e+sg*q
            if 0<=r<H:g[r]=(g[r]*(q/26)+np.array(NOIR)*(1-q/26)).astype(np.uint8)
    return g
GR=[np.random.default_rng(i).normal(0,1,(H,W)).astype(np.float32)*2.2 for i in range(4)]
def image(t,n=9):
    if t>=T(12)-1e-6:
        u=t-T(12);k=8 if u<.45 else 1;ac=np.zeros((H,W,3),np.uint16)
        for j in range(k):
            v=u+(j/k)*.6/F if k>1 else u;s=1+.75*(1-min(1,v/.42))**3.2;ac=cv2.add(ac,mur(t,s),dtype=cv2.CV_16U)
        g=(ac//k).astype(np.uint8)
        if u<.12:g=cv2.addWeighted(g,1,np.full_like(g,255),.28*(1-u/.12),0)
        return g
    for d,i in((CS,4),(CO,5)):
        t0=T(2)+i*ST
        if t0-.4<t<t0+ST+.4 or i==5 and t>T(11):maj(poser(d,d['a']+max(0,t-t0-.5)*24*d['v']))
    a,b=cam(t),cam(t+.6/F);mv=abs(a[0]-b[0])/a[2]*W+abs(a[1]-b[1])/a[2]*W+abs(math.log(a[2]/b[2]))*900;k=1 if mv<1.5 else min(24,3+int(mv/9))
    ac=np.zeros((H,W,3),np.uint16)
    for j in range(k):
        c=cam(t+.6/F*j/k);M=homo(*c);ac=cv2.add(ac,pris(M,c[2]),dtype=cv2.CV_16U)
    g=(ac//k).astype(np.uint8);c=cam(t);L=lumiere(t,homo(*c),c[0],c[1],c[2]);g=cv2.multiply(g,cv2.merge([L,L,L]),scale=1/200.)
    return g
def fin(g,i):
    n=GR[i%4];n=n if i%8<4 else n[:,::-1];return cv2.add(g,cv2.merge([n,n,n]),dtype=cv2.CV_8U)
if __name__=='__main__':
    if len(sys.argv)>1:
        q=[eval(x) for x in sys.argv[1].split(';')];L=[cv2.resize(image(t),(240,427),interpolation=cv2.INTER_AREA) for t in q];n=8;L+=[np.zeros_like(L[0])]*(-len(L)%n);cv2.imwrite('pl2.jpg',np.vstack([np.hstack(L[i:i+n]) for i in range(0,len(L),n)]))
    else:
        O='/home/claude/reel-bilan-2026-essai.mp4';p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(F),'-i','-','-i','mus2.wav','-map','0:v','-map','1:a','-vf','format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','20','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',O],stdin=subprocess.PIPE)
        for i in range(int(round(DUR*F))):p.stdin.write(cv2.cvtColor(fin(image(i/F),i),cv2.COLOR_BGR2RGB).tobytes())
        p.stdin.close();print(p.wait())
