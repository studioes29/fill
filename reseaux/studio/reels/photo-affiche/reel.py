# « Votre prochaine affiche est deja dans vos photos » : python3 reel.py pl a b n cols out | im t… | film <dir> [i j]
import cv2,numpy as np,sys,os
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1);ICI=os.path.dirname(os.path.abspath(__file__))+'/'
W,H,FPS=1080,1920,30;DUREE=32.0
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
POS=dict(main=(0,0),ballon=(PX,0),spirale=(PX,PY),eclair=(0,PY),etoile=(0,2*PY),brochure=(PX,2*PY))
FINY=3*PY+10                                             # sous les affiches, tout devient noir
PHOTO=cv2.imread(ICI+'t/photo.png').astype(np.float32)   # k=3.24 px par pixel d'origine
PXY=((0-270)*2.7,215*2.7);PK=2.7/3.24
BAS=np.vstack([SANS[-8:],BAS])                         # leger recouvrement : pas de couture sur les bras
BK=SANS[60:700,60:700].mean((0,1));_n=np.tile(np.vstack([SANS[60:700,60:760]-BK]*4),(1,2,1))[:H,:W]
def noir():return BK+_n
# ---------- temps
TC=4.0;TN=6.9;TE=8.6;DE=3.6;TR=12.3
SOI=[('ballon',16.25),('spirale',17.9),('eclair',19.55),('etoile',21.2)]
TL=22.6;TF=26.6
# ---------- camera : (centre x, centre y, echelle)
def vue(cx,cy,s):return np.array([cx,cy,np.log(s)])
def sur(n,s=.93,y=930):x0,y0=POS[n];return vue(x0+540,y0+720+(960-y)/s,s)
K=[(0,0,vue(560,760,.68)),
   (3.0,1.5,vue(745,885,1.12)),(6.15,1.5,vue(540,740,1.)),(TR,1.35,vue(540,543,.852)),
   (15.7,1.05,sur('ballon')),(17.45,.95,sur('spirale')),(19.1,.95,sur('eclair')),(20.75,.95,sur('etoile')),
   (TL,1.35,vue(1132,1118,.41)),(25.25,1.5,vue(1132,2230,.41)),(TF-.45,1.5,vue(1132,FINY+2420,.41))]
def cam(t):
    v=K[0][2].copy()
    for (a,d,b),p in zip(K[1:],K):v+=(b-p[2])*io(ph(t,a,d))
    v[2]+=.055*ph(t,0,3.6)-.055*io(ph(t,3.0,1.5))+.02*ph(t,4.4,2.)-.02*io(ph(t,6.15,1.5))       # lente avancee, jamais de tremblement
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
def encre(n,p):
    d=A[n]
    if p<=0:return d['nu']
    if p>=1:return d['pl']
    a=np.clip((p*1.006-d['o'])*230+.5,0,1)[...,None];return d['nu']*(1-a)+d['pl']*a
def rythme(u):return float(np.interp(u,(0,.40,.45,.52,.93,1.),(0,.47,.50,.535,.955,1.)))
rg=np.random.default_rng(5);_g=cv2.resize(rg.normal(0,1,(960,1080)).astype(np.float32),(2160,1920),interpolation=cv2.INTER_CUBIC)
_a=np.linspace(-2.25,-2.25+2*np.pi*1.09,700);_u=np.linspace(0,1,700);CX,CY=(553-270)*2.7,(160+215)*2.7
CER=np.c_[CX+(362+20*_u)*np.cos(_a)+15*np.sin(3*_a),CY+(350+16*_u)*np.sin(_a)+6*np.cos(2*_a)]
def cercle(D,c,p,q):      # trace de q a p : il se dessine, puis repart par son debut
    i,j=int(q*699),int(p*699)
    if j-i<2:return
    P=np.array([ecran(x,y,c) for x,y in CER[i:j]]);m=np.zeros((H,W),np.float32);r=7.6*c[2]
    for a,(x,y) in enumerate(P):cv2.circle(m,(int(x*16),int(y*16)),int((r+1.6*c[2]*np.sin((i+a)*.013))*16),1.,-1,cv2.LINE_AA,4)
    m=cv2.GaussianBlur(m,(0,0),1.6);ox,oy=int(200),0;m=np.clip((m-.5+.10*_g[:H,ox:ox+W])*2.6+.5,0,1)[...,None];D[:]=D*(1-m)+np.array([48,86,255.],np.float32)*m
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
def plan(t):
    c=cam(t);s=c[2]
    if t<TR+1.45:
        D=noir()
        u=io(ph(t,TR,1.3))
        if u>0:                                  # le noir se resserre jusqu'au papier
            Q=np.zeros((H,W,3),np.float32)+SOL;ye=PY+520*(1-io(ph(t,TR+.25,1.15)));ombre(Q,0,ye,c);pose(Q,A['eclair']['nu'],0,ye,.9,c);ombre(Q,0,0,c,u);l=1900*(1-u);x0,y0=ecran(0,-l,c);x1,y1=ecran(1080,1440+l,c)
            x0,y0,x1,y1=[int(round(v)) for v in(max(x0,0),max(y0,0),min(x1,W),min(y1,H))];
        n=ph(t,TN,1.65)
        if n<1:D[:]=0;pose(D,PHOTO,PXY[0],PXY[1],PK,c)
        if n>0:                                  # le public s'eteint, de loin en proche ; les mains passent en noir et blanc
            X,Y=np.meshgrid((np.arange(W)-540)/s+c[0],(np.arange(H)-960)/s+c[1]);d=np.hypot((X-CX),(Y-CY)*.9)
            e=np.clip(n*2.1-(1-np.clip(d/1500,0,1))*.95-.02,0,1).astype(np.float32);e=(e*e*(3-2*e))[...,None]
            N=noir()
            if t<TE and n<1:
                pose(N,BAS,0,1432.8,.9,c);pose(N,SANS,0,0,.9,c);D=D*(1-e)+N*e
            else:
                p=rythme(ph(t,TE,DE));g=io(ph(t,TE+DE-.35,.6));im=encre('main',p)
                if g<1:im=im.copy();im[1420:1545,40:420]=im[1420:1545,40:420]*g+SANS[1420:1545,40:420]*(1-g)
                if u<1:pose(D,BAS,0,1432.8,.9,c)
                pose(D,im,0,0,.9,c)
        if u>0:Q[y0:y1,x0:x1]=D[y0:y1,x0:x1];D=Q         # le bas des bras disparait sous le bord du papier
        cercle(D,c,io(ph(t,TC,1.15)),io(ph(t,TN-.45,1.35)))
    else:
        D=np.zeros((H,W,3),np.float32)+SOL
        yb=ecran(0,FINY,c)[1]
        for n,(x,y) in POS.items():
            ex,ey=ecran(x,y,c)
            if ex>W or ey>H or ex+1080*s<0 or ey+1440*s<0:continue
            p=1.
            for m,a in SOI:
                if m==n:p=io(ph(t,a,1.15))**.9
            ombre(D,x,y,c);pose(D,encre(n,p),x,y,.9,c,cle=n if p>=1 else None)
        if yb<H:D[max(int(yb),0):]=noir()[max(int(yb),0):]
    return D
def rendu(t):
    a,b=cam(t-.008),cam(t+.008);v=max(np.hypot((b[0]-a[0]),(b[1]-a[1]))*b[2],abs(b[2]/a[2]-1)*900);n=int(np.clip(np.ceil(v/3),1,26))
    D=sum(plan(t+(i+.5)/n*.016-.008) for i in range(n))/n if n>1 else plan(t)
    if t<4:texte(D,t,-1,2.9,[('Votre prochaine',B,122),('affiche est déjà',B,122),('dans vos photos.',I,122)],y=250,pas=1.06)
    if 3.3<t<6.8:texte(D,t,3.5,6.1,[('Un soir de concert,',B,95),('deux mains levées.',I,95)])
    if 6.4<t<9.2:texte(D,t,6.6,8.2,[('On garde les mains.',B,95),('Le reste s’éteint.',I,95)])
    if TR<t<17:texte(D,t,TR+1.1,15.5,[('La photo devient',B,95),('l’affiche de la saison.',I,95)],c=SOMBRE)
    if TL<t<26.3:texte(D,t,TL+1.1,25.1,[('Chaque soirée a',B,95),('sa main et son dessin.',I,95)],c=SOMBRE)
    if t>TF:
        g=io(ph(t,TF+1.15,1.))
        if g>0:
            N=np.zeros((H,W,3),np.float32);pose(N,PHOTO,PXY[0],PXY[1],PK,(560,615+(1-g)*60,.68+.010*(t-TF)));D=D*(1-g)+N*g if g>=1 else D*(1-g)+N*g
        texte(D,t,TF+.55,0,[('Vos photos d’hier',B,112),('font votre',I,112),('prochaine saison.',I,112)],y=250,pas=1.08)
        u=io(ph(t,28.3,.6))
        if u>0:
            x,y,k=80,735,1.5;R=(np.array([[103.67,60],[196.32,60],[196.32,239.98],[103.67,239.98]])-(103.67,60))*k+(x,y)
            S_=np.array([float(z) for z in "179.42 76.92 179.42 158.43 136.95 158.43 136.95 174.56 179.42 174.56 179.42 223.32 120.58 223.32 120.58 207.07 163.05 207.07 163.05 190.93 120.58 190.93 120.58 142.05 163.05 142.05 163.05 125.92 120.7 125.92 120.58 109.55 163.05 109.55 163.05 93.3 120.58 93.3 120.58 76.92".split()]).reshape(-1,2);S_=(S_-(103.67,60))*k+(x,y)
            m=np.zeros((H,W),np.float32);cv2.fillPoly(m,[np.round(S_*16).astype(np.int32)],1.,cv2.LINE_AA,4);cv2.polylines(m,[np.round(R*16).astype(np.int32)],True,1.,3,cv2.LINE_AA,4);m=(m*u)[...,None];D[:]=D*(1-m)+np.array(CR,np.float32)*m
            texte(D,t,28.4,0,[('Photographie, affiches',B,58),('et brochures de saison',B,58)],x=270,y=745,pas=1.16);texte(D,t,28.65,0,[('studioes.fr',I,76)],x=270,y=903)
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
