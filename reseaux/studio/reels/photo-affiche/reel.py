# « Votre prochaine affiche est deja dans vos photos » : python3 reel.py pl a b n cols out | im t… | film <dir> [i j]
import cv2,numpy as np,sys,os
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1);ICI=os.path.dirname(os.path.abspath(__file__))+'/'
W,H,FPS=1080,1920,30;DUREE=20.
NO=np.array([13,13,13.],np.float32);CR=(233,243,247);SOL=np.array([176,189,198.],np.float32)
def F(n,z,**k):f=ImageFont.truetype(ICI+n+'.ttf',z);f.set_variation_by_axes([96,800] if n=='bricolage' else [500]);return f
cl=lambda x:min(max(x,0.),1.)
ph=lambda t,a,d:cl((t-a)/d)
def io(u):return u*u*u*(u*(6*u-15)+10)
def out(u):return 1-(1-u)**4
# ---------- images du monde : l'affiche fait 1080 x 1440, son coin haut gauche est en (x,y)
A={}
for n in('main','ballon','eclair','spirale','etoile','brochure'):
    d=np.load(ICI+f't/{n}.npz');A[n]=dict(nu=d['nu'].astype(np.float32),pl=d['plein'].astype(np.float32),o=d['o'])
BAS=cv2.imread(ICI+'t/bas.png').astype(np.float32)
SANS=cv2.imread(ICI+'t/main_sans.png').astype(np.float32)
PX,PY=1184,1532
ORD=['main','ballon','spirale','eclair','etoile','brochure']                  # une rangee de soirees, puis le mur dessous
MUR=[ORD+['ballon'],['spirale','brochure','etoile','main','eclair','ballon','etoile'],['eclair','etoile','brochure','ballon','main','spirale','brochure'],['ballon','spirale','main','brochure','eclair','etoile','main']]
petit={n:dict(nu=cv2.resize(d['nu'],None,fx=.3,fy=.3,interpolation=cv2.INTER_AREA),pl=cv2.resize(d['pl'],None,fx=.3,fy=.3,interpolation=cv2.INTER_AREA),o=cv2.resize(d['o'],None,fx=.3,fy=.3,interpolation=cv2.INTER_NEAREST)) for n,d in A.items()}
PHOTO=cv2.imread(ICI+'t/photo.png').astype(np.float32)   # k=3.24 px par pixel d'origine
PXY=((0-270)*2.7,215*2.7);PK=2.7/3.24
BAS=np.vstack([SANS[-8:],BAS])                         # leger recouvrement : pas de couture sur les bras
BK=SANS[60:700,60:700].mean((0,1));_n=np.tile(np.vstack([SANS[60:700,60:760]-BK]*4),(1,2,1))[:H,:W]
def noir():return BK+_n
# ---------- temps : tout tombe sur la demi-seconde (120 battements par minute)
DUREE=24.;TC=3.5;TN=4.95;TE=6.0;DE=2.0;TR=8.0;TS=11.5;TF=16.;TL=19.
SOI=[('ballon',11.5),('spirale',13.),('eclair',14.),('etoile',15.)]
def vue(cx,cy,s):return np.array([cx,cy,np.log(s)])
def vif(u):return u**3/(u**3+(1-u)**2.2+1e-9)            # part net, se pose en douceur
OUV=vue(560,760,.68)
S1=.852;Y1=lambda s:(960-500)/s
K=[(3.5,0,vue(745,885,1.12)),(4.75,.6,vue(540,740,1.)),(TR,.75,vue(540,Y1(S1),S1))]+[(t-.12,.5,vue(PX*(n+1)+540,Y1(S1),S1)) for n,(_,t) in enumerate(SOI)]
FX,FY=PX*4+540,PY+720                                    # la photo, tiree et posee au milieu du mur
def cam(t):
    if t<2.:v=OUV.copy();v[2]+=.05*t/2
    elif t<2.5:v=vue(30-26*(t-2),1130,1.42);v[2]+=.08*(t-2)
    elif t<3.:v=vue(1222+14*(t-2.5),1225,2.08);v[2]+=.08*(t-2.5)
    elif t<3.5:v=vue(-452-14*(t-3),1195,2.08);v[2]+=.08*(t-3)
    elif t>=TF:
        u=vif(ph(t,TL-.05,.9));a=vue(FX,FY,1.40);a[2]-=.035*ph(t,TF,TL-TF);v=a*(1-u)+vue(FX,Y1(.268),.268)*u
        v[1]=(FY*(1-u)*np.exp(a[2])+Y1(.268)*u*.268)/((1-u)*np.exp(a[2])+u*.268);v[2]+=.03*ph(t,TL+.8,DUREE-TL-.8)
        if u>.999:v[1]=Y1(np.exp(v[2]))
    else:
        v=K[0][2].copy()
        for (a,d,b),p in zip(K[1:],K):v=v+(b-p[2])*vif(ph(t,a,d))
        v[2]+=.10*(1-out(ph(t,3.5,.5)))+.02*ph(t,3.5,1.2)-.02*vif(ph(t,4.75,.6))
    return v[0],v[1],np.exp(v[2])
def ecran(x,y,c):return (x-c[0])*c[2]+540,(y-c[1])*c[2]+960
_m={}
def mip(cle,im,s):       # reduit d'avance les images vues de loin
    q=1. if s>.72 else .5 if s>.36 else .3
    if q==1.:return im,1.
    if cle not in _m or _m[cle][0]!=q:_m[cle]=(q,cv2.resize(im,None,fx=q,fy=q,interpolation=cv2.INTER_AREA))
    return _m[cle][1],q
def pose(D,im,x,y,k,c,cle=None,masque=None):
    """pose une image du monde (k unites par pixel) avec des bords nets"""
    s=k*c[2];q=1.
    if cle:im,q=mip(cle,im,s*(1 if s else 1));s/=q
    h,w=im.shape[:2];ex,ey=ecran(x,y,c);x0,y0=max(int(np.floor(ex)),0),max(int(np.floor(ey)),0);x1,y1=min(int(np.ceil(ex+w*s)),W),min(int(np.ceil(ey+h*s)),H)
    if x1<=x0 or y1<=y0:return
    M=np.float32([[s,0,ex-x0+(s-1)/2],[0,s,ey-y0+(s-1)/2]]);z=cv2.warpAffine(im,M,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    X=np.arange(x0,x1)+.5;Y=np.arange(y0,y1)+.5;a=(np.clip(X-ex+.5,0,1)*np.clip(ex+w*s-X+.5,0,1))[None]*(np.clip(Y-ey+.5,0,1)*np.clip(ey+h*s-Y+.5,0,1))[:,None];a=a[...,None].astype(np.float32)
    if masque is not None:a=a*masque
    r=D[y0:y1,x0:x1];r[:]=r*(1-a)+z*a
def ombre(D,x,y,c,f=1.):
    s=c[2];ex,ey=ecran(x,y,c);b=max(26*s,3);X=np.arange(W)+.5;Y=np.arange(H)+.5
    g=lambda u,a,z:1/(1+np.exp(-np.clip((u-a)/(b*.42),-30,30)))*1/(1+np.exp(np.clip((u-z)/(b*.42),-30,30)))
    a=np.outer(g(Y,ey+16*s,ey+1452*s),g(X,ex+4*s,ex+1076*s)).astype(np.float32)[...,None]*.34*f;D*=1-a
# ---------- le trait qui avance
def encre(n,p,pt=False):
    d=(petit if pt else A)[n]
    if p<=0:return d['nu']
    if p>=1:return d['pl']
    a=np.clip((p*1.006-d['o'])*(90 if pt else 160)+.5,0,1)[...,None];return d['nu']*(1-a)+d['pl']*a
def rythme(u):return float(np.interp(u,(0,.40,.45,.52,.93,1.),(0,.47,.50,.535,.955,1.)))
rg=np.random.default_rng(5);_g=cv2.resize(rg.normal(0,1,(960,1080)).astype(np.float32),(2160,1920),interpolation=cv2.INTER_CUBIC)
_a=np.linspace(-2.25,-2.25+2*np.pi*1.09,700);_u=np.linspace(0,1,700);CX,CY=(553-270)*2.7,(160+215)*2.7
def rond(cx,cy,rx,ry,b=0.):return np.c_[cx+(rx+20*_u)*np.cos(_a+b)+.04*rx*np.sin(3*_a),cy+(ry+16*_u)*np.sin(_a+b)+6*np.cos(2*_a)]
_w=lambda x,y:((x-270)*2.7,(y+215)*2.7)
CER=rond(CX,CY,362,350)
PRX,PRY=190,120                                          # cadrage du tirage dans la photo
_p=np.zeros((1600,1200,3),np.float32);_k=PK*1200/1080;_M=np.float32([[_k,0,(PXY[0]-PRX)*1200/1080],[0,_k,(PXY[1]-PRY)*1200/1080]])
TIR=cv2.warpAffine(PHOTO,_M,(1200,1600),flags=cv2.INTER_CUBIC);TIR_P=cv2.resize(TIR,None,fx=.3,fy=.3,interpolation=cv2.INTER_AREA)
def cercle(D,C,c,p,q=0.,g=1.):
    i,j=int(q*699),int(p*699)
    if j-i<2:return
    P=np.array([ecran(x,y,c) for x,y in C[i:j]]);m=np.zeros((H,W),np.float32);r=7.6*max(c[2],.85)*g
    for a,(x,y) in enumerate(P):cv2.circle(m,(int(x*16),int(y*16)),int(r*(1+.2*np.sin((i+a)*.013))*16),1.,-1,cv2.LINE_AA,4)
    m=cv2.GaussianBlur(m,(0,0),1.6);m=np.clip((m-.5+.10*_g[:H,200:200+W])*2.6+.5,0,1)[...,None];D[:]=D*(1-m)+np.array([48,86,255.],np.float32)*m
# ---------- textes : chaque ligne monte derriere un bord net
_t={}
def ligne(s,f,z,c):
    k=(s,f,z,c)
    if k not in _t:
        ft=F(f,z);w=int(ft.getlength(s))+40;im=Image.new('L',(w,int(z*1.5)),0);ImageDraw.Draw(im).text((12,int(z*1.08)),s,font=ft,fill=255,anchor='ls');_t[k]=np.array(im).astype(np.float32)/255
    return _t[k]
B,I='bricolage','urbanist-i'
def texte(D,t,a,z,L,x=80,y=230,c=CR,pas=1.12,monte=.6,dec=.09):
    yy=y
    for n,(s,f,T) in enumerate(L):
        m=ligne(s,f,T,c);h=int(T*1.5);e=1-out(ph(t,a+n*dec,monte));q=io(ph(t,z+n*.05,.42)) if z else 0
        if a<0:e=0
        base=int(T*1.08);dy=(e*1.12*T) - q*1.12*T
        if abs(dy)<T*1.0:
            M=np.float32([[1,0,0],[0,1,dy]]);v=cv2.warpAffine(m,M,(m.shape[1],h))[...,None]
            if e>0:v[base+int(T*.30):]=0
            if q>0:v[:int(T*.10)]=0
            y0=int(yy-T*.30);w=min(v.shape[1],W-x+12);r=D[y0:y0+h,x-12:x-12+w];v=v[:r.shape[0],:w];r[:]=r*(1-v)+np.array(c,np.float32)*v
        yy+=T*pas
SOMBRE=(20,18,18)
def mur(D,t,c,saut=()):
    s=c[2];pt=s<.36
    for r,L in enumerate(MUR):
        for n_,n in enumerate(L):
            x,y=n_*PX,r*PY;ex,ey=ecran(x,y,c)
            if (r,n_) in saut or ex>W or ey>H or ex+1080*s<0 or ey+1440*s<0:continue
            p=1.
            if r==0 and 0<n_<5:p=vif(ph(t,SOI[n_-1][1]+.1,.72))
            if r:p=vif(ph(t,TL+.05+.05*(r*2+abs(n_-4)),.75))
            if r and t<TR+1.2:y+=520*(1-vif(ph(t,TR+.05,.8)))
            if t>=TF and (r,n_)==(1,4):ombre(D,x,y,c);pose(D,TIR_P if pt else TIR,x,y,.9/(.3 if pt else 1),c);continue
            ombre(D,x,y,c);pose(D,encre(n,p,pt),x,y,.9/(.3 if pt else 1),c)
def plan(t):
    c=cam(t);s=c[2]
    if t<3.5:D=np.zeros((H,W,3),np.float32);pose(D,PHOTO,PXY[0],PXY[1],PK,c);return D
    if t<TR+.9:
        D=noir();u=vif(ph(t,TR,.75))
        if u>0:
            Q=np.zeros((H,W,3),np.float32)+SOL;mur(Q,t,c,saut={(0,0)});ombre(Q,0,0,c,u);l=1900*(1-u);x0,y0=ecran(0,-l,c);x1,y1=ecran(1080,1440+l,c)
            x0,y0,x1,y1=[int(round(v)) for v in(max(x0,0),max(y0,0),min(x1,W),min(y1,H))]
        n=ph(t,TN,.75)
        if n<1:D[:]=0;pose(D,PHOTO,PXY[0],PXY[1],PK,c)
        if n>0:
            X,Y=np.meshgrid((np.arange(W)-540)/s+c[0],(np.arange(H)-960)/s+c[1]);d=np.hypot((X-CX),(Y-CY)*.9)
            e=np.clip(n*2.1-(1-np.clip(d/1500,0,1))*.95-.02,0,1).astype(np.float32);e=(e*e*(3-2*e))[...,None]
            if n<1:N=noir();pose(N,BAS,0,1432.8,.9,c);pose(N,SANS,0,0,.9,c);D=D*(1-e)+N*e
            else:
                p=rythme(ph(t,TE,DE));g=vif(ph(t,TE+DE-.2,.3));im=encre('main',p)
                if g<1:im=im.copy();im[1420:1545,40:420]=im[1420:1545,40:420]*g+SANS[1420:1545,40:420]*(1-g)
                if u<1:pose(D,BAS,0,1432.8,.9,c)
                pose(D,im,0,0,.9,c)
        if u>0:Q[y0:y1,x0:x1]=D[y0:y1,x0:x1];D=Q
        cercle(D,CER,c,vif(ph(t,TC+.05,.55)),vif(ph(t,TN-.1,.6)))
    else:
        D=np.zeros((H,W,3),np.float32)+SOL;mur(D,t,c)
        if t>TL+1.9:cercle(D,rond(FX,FY,660,850),c,vif(ph(t,TL+2.,.7)))      # tout part de cette photo
    return D
def rendu(t):
    a,b=cam(t),cam(t+.0165);v=max(np.hypot((b[0]-a[0]),(b[1]-a[1]))*b[2],abs(b[2]/a[2]-1)*900) if not any(t<x<=t+.0165 for x in(2.,2.5,3.,3.5,TF)) else 0;n=int(np.clip(np.ceil(v/4),1,30))
    D=sum(plan(t+i/n*.0165) for i in range(n))/n if n>1 else plan(t)
    m=dict(monte=.38,dec=.05)
    if t<3.5:texte(D,t,-1,0,[('Votre prochaine',B,122),('affiche est déjà',B,122),('dans vos photos.',I,122)],y=250,pas=1.06)
    elif t<5.2:texte(D,t,3.55,4.75,[('Juste là.',B,150)],y=250,**m)
    if TR<t<12:texte(D,t,TR+.5,11.38,[('La photo devient',B,95),('l’affiche de la saison,',I,95)],c=SOMBRE,**m)
    if 11<t<TF:texte(D,t,11.62,0,[('et le fil rouge',B,95),('de chaque soirée.',I,95)],c=SOMBRE,**m)
    if TF<=t<TL+.6:texte(D,t,TF+.05,TL-.15,[('Studio ES photographie',B,84),('vos événements,',I,95)],**m)
    if t>TL:texte(D,t,TL+.72,0,[('et en fait les affiches',B,95),('de votre saison.',I,95)],c=SOMBRE,**m)
    return np.clip(D+.5,0,255).astype(np.uint8)
if __name__=='__main__':
    o,*a=sys.argv[1:]
    if o=='pl':
        x,y,n,k=float(a[0]),float(a[1]) or DUREE,int(a[2]),int(a[3]);f=[cv2.resize(rendu(t),(270,480),interpolation=cv2.INTER_AREA) for t in np.linspace(x,y,n)]
        while len(f)%k:f.append(f[0]*0)
        cv2.imwrite(a[4],np.vstack([np.hstack(f[i:i+k]) for i in range(0,len(f),k)]))
    if o=='im':cv2.imwrite('/tmp/w/e.jpg',np.hstack([cv2.resize(rendu(float(t)),(640,1138),interpolation=cv2.INTER_AREA) for t in a]))
    if o=='film':
        os.makedirs(a[0],exist_ok=True);N=int(DUREE*FPS);i,j=(int(a[1]),int(a[2])) if len(a)>1 else (0,N)
        for n in range(i,min(j,N)):
            p=f'{a[0]}/{n:04d}.png'
            if not os.path.exists(p):cv2.imwrite(p,rendu(n/FPS),[cv2.IMWRITE_PNG_COMPRESSION,1])
