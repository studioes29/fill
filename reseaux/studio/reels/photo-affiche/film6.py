# Version 6 : vraie photo d'origine, marges de 96, lumiere des stories sur les murs, puis la fusion des deux cartes (cartes.py) : python3 film6.py im t… | pl a b n cols out | film dir [k n]
import sys,os,cv2,numpy as np
ICI=os.path.dirname(os.path.abspath(__file__))+'/';sys.path[:0]=[ICI,ICI+'../identite']
import reel as R,photo_dabord as Q
from photo_dabord import mot,ligne,W,H,CR
cv2.setNumThreads(1);SITE=os.environ.get('PHOTOS','/home/claude/site/p/');NR=np.array([28,26,28.],np.float32);CR=CR.astype(np.float32)
ph,vif,out=R.ph,R.vif,R.out;DUREE,FPS=22.,30
TF,TL=16.,18.5
rg=np.random.default_rng(8);GR=[Q.grain(3.).astype(np.float32) for _ in range(6)]
it=lambda s,y,z=80,w=450,x=96:ligne(s,'urbanist-i',z,w,-.02,x,y)[0]
def pose(D,m,c):return D*(1-m[...,None])+c*m[...,None]
# ---------- la photo des mains : vrais pixels, k=3.24, les visages tombent dans le noir de la nuit
k=3.24;P=cv2.resize(cv2.imread('/tmp/w/orig.jpg').astype(np.float32),(2673,3564),interpolation=cv2.INTER_AREA)
def detour(D):
    l=cv2.GaussianBlur(D.max(2),(0,0),1.7);co=cv2.erode(cv2.morphologyEx((l>62).astype(np.uint8),2,np.ones((5,5))),np.ones((5,5))).astype(np.float32)
    w=cv2.GaussianBlur(co,(0,0),8)+1e-4;F=cv2.GaussianBlur(D*co[...,None],(0,0),8)/w[...,None];a=np.clip(l/np.maximum(F.max(2)*.82,36),0,1)*np.clip(w*30-.3,0,1);a=np.maximum(a,co)
    b=cv2.morphologyEx((a>.5).astype(np.uint8),3,cv2.getStructuringElement(2,(13,13))).astype(np.float32);a=np.maximum(a,cv2.GaussianBlur(cv2.erode(b,np.ones((5,5))),(0,0),1.6))
    for x0,y0,x1,y1 in((165,170,262,330),(292,200,362,325),(140,335,210,420)):      # rien ne transparait dans les telephones
        z=np.s_[int(y0*k):int(y1*k),int(x0*k):int(x1*k)];q=(a[z]>.5).astype(np.uint8);q=cv2.morphologyEx(q,3,np.ones((9,9)));c,_=cv2.findContours(q,cv2.RETR_EXTERNAL,2);u=np.zeros_like(q);cv2.drawContours(u,c,-1,1,-1);a[z]=np.maximum(a[z],cv2.GaussianBlur(cv2.erode(u,np.ones((7,7))).astype(np.float32),(0,0),1.6))
    return a.astype(np.float32),np.where((a>.985)[...,None],D,F).astype(np.float32)
AL,FO=detour(P);AL=np.maximum(AL,np.clip((np.arange(3564)[:,None]/k-340)/14,0,1)).astype(np.float32);R.PHOTO=P
R.TIR=cv2.warpAffine(P,R._M,(1200,1600),flags=cv2.INTER_CUBIC)
_c={}
def une(cle,f):
    if cle not in _c:_c[cle]=f()
    return _c[cle]
def mains(S,X0,Y0,m):
    M=np.float32([[S/k,0,-X0*S],[0,S/k,-Y0*S]]);w=lambda i:cv2.warpAffine(i,M,(W,H),flags=cv2.INTER_AREA if S<k*.6 else cv2.INTER_LINEAR)
    D=w(P)
    if m is None:return D
    a=w(AL)[...,None];m=m[...,None];return D*(1-m)+(CR*(1-a)+w(FO)*a)*m
# ---------- le mur : un crepi photographie, la peinture en suit les pointes
def mur(z=1):
    x=cv2.rotate(cv2.imread(ICI+'../../../../img/ma-mur2.jpg').astype(np.float32),0);x=cv2.resize(x,(int(x.shape[1]*H*z/x.shape[0]),H*z),interpolation=2);o=(x.shape[1]-W*z)//2;g=x[:,o:o+W*z].mean(2)
    b=cv2.GaussianBlur(g,(0,0),30*z);t=(g/b)[...,None];l=(b/g.mean())[...,None]**1.4;return np.array([176,190,199.],np.float32)*l*t,t.astype(np.float32),l.astype(np.float32)
MU,TT,LU=mur()
_l=np.load('/tmp/w/lumiere.npy').astype(np.float32);LU=LU**.4*_l;MU=np.array([176,190,199.],np.float32)*1.02*LU*TT          # le soleil des stories, le meme que sur les cartes
def peint(D,m,t=TT):
    m=np.clip(m-.55*np.clip((t[...,0]-1.075)*9,0,1)*(m>.5),0,1);return pose(D,m,NR)+m[...,None]*(t-1)*42
_n=cv2.GaussianBlur(cv2.resize(rg.random((H//7,5)).astype(np.float32),(W,H),interpolation=2),(0,0),1.5)
def rouleau(m,p):        # le mot se peint de gauche a droite
    if p>=1:return m
    X=np.arange(W)[None]/W;return m*np.clip((p*1.3-X-.2*_n)*22,0,1)
_r=1+(cv2.GaussianBlur(TT[...,0],(0,0),1.6)-1)*.95
def colle(D,im,cx,cy,w,ang,q=1.,rel=_r,lu=LU):
    """q : 0 en l'air, 1 colle"""
    HH,WW=D.shape[:2];h0,w0=im.shape[:2];e=1+.16*(1-q);A=cv2.getRotationMatrix2D((w0/2,h0/2),ang+3*(1-q),w*e/w0);A[0,2]+=cx-w0/2;A[1,2]+=cy-h0/2
    f=w0/w
    if f>1.3:im=cv2.GaussianBlur(im,(0,0),.42*f)
    z=cv2.warpAffine(im.astype(np.float32),A,(WW,HH),flags=1,borderMode=cv2.BORDER_REPLICATE);K=cv2.warpAffine(np.ones((h0,w0),np.float32),A,(WW,HH),flags=1)
    r=1+(rel-1)*q;z=(z*.90+15)*np.minimum(lu,1.13)*r[...,None];d=1-q;s=W/1080*(3.2+26*d);o=cv2.GaussianBlur(cv2.warpAffine(K,np.float32([[1,0,3+22*d],[0,1,5+40*d]]),(WW,HH)),(0,0),s)[...,None]
    al=min(1,q*4+.0) if q<1 else 1;D=D*(1-(.42-.12*d)*o*al);K=K[...,None]*al;return D*(1-K)+z*K
def pousse(D,z):return cv2.warpAffine(D.astype(np.float32),np.float32([[z,0,540*(1-z)],[0,z,960*(1-z)]]),(W,H),flags=1,borderMode=cv2.BORDER_REFLECT)
# ---------- 1. couverture, puis trois coupes : le mot ne bouge pas, les mains passent devant
YM=690
def v(S,sx,sy,ex,ey,m):return mains(S,sx-ex/S,sy-ey/S,m)          # le point (sx,sy) de la photo tombe en (ex,ey)
def base0(t,m):S=1.5*(1+.025*t/2);return v(S,360*1.+105,262,540,786,m)
def couv(t):
    m=une('photos',lambda:mot('photos',888,96,YM))
    if t<2.:D=base0(t,m)
    elif t<2.5:D=v(2.35+.2*(t-2),212,178,330,YM-165,m)
    elif t<3.:D=v(2.4+.2*(t-2.5),577,100,470,YM-190,m)
    else:D=v(2.55+.2*(t-3),0,216,0,YM-60,m)
    return pose(D,une('i1',lambda:np.maximum(it('Votre prochaine affiche',304),it('est déjà dans vos',388))),CR)
# ---------- 2. juste la, puis l'affiche s'ecrit et recule sur le mur
TR=8.;AS=780/1080;AY=690
def cam2(t):
    if t<TR:return R.vue(745,895,.85)*(1-(u:=vif(ph(t,4.75,.6))))+R.vue(540,740,1.)*u+np.array([0,0,.10*(1-out(ph(t,3.5,.5)))+.02*ph(t,3.5,1.2)*(1-u)])
    u=vif(ph(t,TR,.8));a,b=R.vue(540,740,1.),R.vue(540,(960-AY)/AS,AS);v=a*(1-u)+b*u;s=np.exp(v[2]);y=((0-740)+960)*(1-u)+AY*u;v[1]=(960-y)/s;return v
def noire(t):
    v=cam2(t);c=(v[0],v[1],np.exp(v[2]));s=c[2];n=ph(t,R.TN,.75);D=np.zeros((H,W,3),np.float32)
    if n<1:R.pose(D,P,R.PXY[0],R.PXY[1],R.PK,c)
    if n>0:
        X,Y=np.meshgrid((np.arange(W)-540)/s+c[0],(np.arange(H)-960)/s+c[1]);d=np.hypot(X-R.CX,(Y-R.CY)*.9);e=np.clip(n*2.1-(1-np.clip(d/1500,0,1))*.95-.02,0,1).astype(np.float32);e=(e*e*(3-2*e))[...,None]
        N=R.noir()
        if n<1:R.pose(N,R.BAS,0,1432.8,.9,c);R.pose(N,R.SANS,0,0,.9,c);D=D*(1-e)+N*e
        else:
            D=N;g=vif(ph(t,R.TE+R.DE-.2,.3));im=R.encre('main',R.rythme(ph(t,R.TE,R.DE)))
            if g<1:im=im.copy();im[1420:1545,40:420]=im[1420:1545,40:420]*g+R.SANS[1420:1545,40:420]*(1-g)
            if t<TR+.8:R.pose(D,R.BAS,0,1432.8,.9,c)
            R.pose(D,im,0,0,.9,c)
    R.cercle(D,R.CER,c,vif(ph(t,3.55,.55)),vif(ph(t,R.TN-.1,.6)));return D,c
def mur1(t):
    D=MU
    a=une('i2',lambda:it('La photo devient',250));b=une('w2',lambda:mot('l’affiche',888,96,520,-.028));d=une('i3',lambda:it('de la saison,',618))
    D=peint(D,np.maximum.reduce([a*(ph(t,8.3,.2)),rouleau(b,ph(t,8.35,.45)),d*ph(t,8.7,.25)]));return D
def sc2(t):
    if t>=9.:
        B=une('mur1',lambda:colle(mur1(11.),R.A['main']['pl'],540,AY+520,780,0));return pousse(B,1+.012*(t-9))
    D,c=noire(t)
    if t<5.2:
        j=une('jl',lambda:mot('Juste là.',888,96,560));o=ph(t,4.75,.3);D=pose(D,rouleau(j,ph(t,3.5,.22))*(1-o),CR)
    if t<=TR:return D
    u=vif(ph(t,TR,.8));l=1900*(1-u);x0,y0=R.ecran(0,-l,c);x1,y1=R.ecran(1080,1440+l,c);D=(D*(1-.10*u)+15*u)*(1+(LU**1.1*_r[...,None]-1)*u)
    X=np.arange(W)+.5;Y=np.arange(H)+.5;K=lambda a,b,z,t:(np.clip(Y-b+.5,0,1)*np.clip(t-Y+.5,0,1))[:,None]*(np.clip(X-a+.5,0,1)*np.clip(z-X+.5,0,1))[None]
    m=K(x0,y0,x1,y1).astype(np.float32);d=1-u;o=cv2.GaussianBlur(K(x0+3+22*d,y0+5+40*d,x1+3+22*d,y1+5+40*d).astype(np.float32),(0,0),3.2+26*d)[...,None]
    B=mur1(t)*(1-.42*o);return B*(1-m[...,None])+D*m[...,None]
# ---------- 3. les soirees se collent l'une sur l'autre
SOI=[('ballon',11.5,368,1062,-1.6),('spirale',13.,712,1282,1.4),('eclair',14.,376,1084,1.2),('averse',15.,706,1300,-1.)]
def sc3(t):
    def f(i):
        if i==0:
            return MU
        n,_,x,y,a=SOI[i-1];return colle(une(('s',i-1),lambda:f(i-1)),R.A[n]['pl'],x,y,530,a)
    i=[j for j,s in enumerate(SOI) if t>=s[1]-1e-6][-1];n,a,x,y,g=SOI[i];m=une('w3',lambda:np.maximum.reduce([it('et le fil rouge',304),it('de chaque',388),mot('soirée',888,96,690)]))
    p=ph(t,11.5,.4)
    def fond(i):
        if i==0:return peint(MU,m if p>=1 else rouleau(m,.35+.65*p))
        nn,_,xx,yy,gg=SOI[i-1];return colle(une(('f',i-1,p>=1),lambda:fond(i-1)) if p>=1 else fond(i-1),R.A[nn]['pl'],xx,yy,530,gg)
    B=une(('f',i,1),lambda:fond(i)) if p>=1 else fond(i);q=out(ph(t,a-.034,.2));e=vif(ph(t,a+.16,.7))
    D=colle(B,R.encre(n,e),x,y,530,g,q) if e<1 else une(('g',i),lambda:colle(B,R.A[n]['pl'],x,y,530,g))
    return pousse(D,1+.018*(t-11.5)/4.5+.006*np.exp(-(t-a)*9)*(t>a+.06))
# ---------- 4. « toute une saison, » : le mur se remplit, la photo au milieu
CEL=[['ballon','main','eclair'],['spirale',0,'brochure'],['averse','ballon','spirale']];ORD=[(0,0),(0,2),(2,1),(1,0),(0,1),(2,2),(1,2),(2,0),(1,1)]
TP=[TF+.0+.15*i for i in range(8)]+[17.2];ANG=[-.5,.4,-.3,.5,0,-.4,.3,-.5,.4]
FX0,FY0=465-540/1.5,262-786/1.5                               # cadrage de la couverture
TI=cv2.warpAffine(P,np.float32([[1.5/k*1200/1080,0,-FX0*1.5*1200/1080],[0,1.5/k*1200/1080,-(FY0*1.5+240)*1200/1080]]),(1200,1600),flags=cv2.INTER_AREA)
GW=277.
def pos(r,c):return 96+GW/2+(GW+28.5)*c,700+GW*2/3+(GW*4/3+28.5)*r
def txt(p):
    m=une('w5',lambda:mot('saison,',888,96,560));i=une('i5',lambda:it('Toute une',262));return np.maximum(rouleau(m,p),i*min(1,p*2))
def mur5(Z,t):
    if Z==2:
        D,T_,L_=une('mu2',lambda:mur(2));L_=une('lu2',lambda:cv2.resize(LU,(W*2,H*2)));D=une('md2',lambda:np.array([176,190,199.],np.float32)*1.02*L_*T_)
    else:D,T_,L_=MU,TT,LU
    re=une(('re',Z),lambda:1+(cv2.GaussianBlur(T_[...,0],(0,0),1.6*Z)-1)*.95);p=.25+.75*ph(t,TF,.4);cle=sum(t>=a+.2 for a in TP)
    def fixe(n):
        if n==0:
            m=txt(p);m=cv2.resize(m,None,fx=Z,fy=Z,interpolation=2) if Z>1 else m;return peint(D,m,T_)
        return un(une(('m5',Z,n-1,p>=1),lambda:fixe(n-1)) if p>=1 else fixe(n-1),n-1,1)
    def un(B,i,q):
        r,c=ORD[i];n=CEL[r][c];x,y=pos(r,c);return colle(B,TI if not n else R.A[n]['pl'],x*Z,y*Z,GW*Z,ANG[r*3+c],q,re,L_)
    B=une(('m5',Z,cle,1),lambda:fixe(cle)) if p>=1 else fixe(cle)
    for i in range(cle,9):
        if t>=TP[i]-1e-6:B=un(B,i,out(ph(t,TP[i]-.034,.2)))
    return B
# ---------- 5. « partie d'une seule photo. » : on entre dans la photo, retour au cadrage du debut
def sc4(t):
    px,py=pos(1,1);u=vif(ph(t,TL,.95));z=np.exp(np.log(1080/GW)*u);cx,cy=540*(1-u)+px*u,960*(1-u)+py*u
    if u>0:cx,cy=px+(540-px)*(1-u)/z,py+(960-py)*(1-u)/z
    c=(cx,cy,z)
    if t<TL+.95:
        if u<=0:D=pousse(mur5(1,t),1.) if t<18.5 else mur5(1,t)
        else:B=une('gd',lambda:mur5(2,99));D=cv2.warpAffine(B if z>1.7 else cv2.GaussianBlur(B,(0,0),.7),np.float32([[z/2,0,540-cx*z],[0,z/2,960-cy*z]]),(W,H),flags=1,borderMode=cv2.BORDER_REFLECT)
        D=D.copy()
        C=R.rond(px,py,184,226)
        if u<=.0:R.cercle(D,C,(540,960,1.),vif(ph(t,17.6,.6)))
        elif t<TL+.6:R.cercle(D,C,c,1.,vif(ph(t,TL,.45)))
        if u>.35:        # la vraie photo prend la place du tirage et deborde
            g=np.clip((u-.35)/.45,0,1);S=1.5*z*GW/1080;D2=v(S,465,262,(px-cx)*z+540,(py-cy)*z+960-174*z*GW/1080,None);l=240*vif(np.clip((u-.5)/.5,0,1));ex,ey=(px-GW/2-cx)*z+540,(py-GW*2/3-cy)*z+960-l;hx,hy=GW*z,GW*4/3*z+2*l
            X=np.arange(W)+.5;Y=np.arange(H)+.5;m=(np.clip(Y-ey+.5,0,1)*np.clip(ey+hy-Y+.5,0,1))[:,None]*(np.clip(X-ex+.5,0,1)*np.clip(ex+hx-X+.5,0,1))[None];D=pose(D,(m*g).astype(np.float32),D2)
        return D
    tt=2*(DUREE-t)/(DUREE-TL-.95)                                 # le cadrage revient exactement sur la premiere image : le film boucle
    def m0():
        e=np.where(ligne('photos','bricolage',200,800,-.045,60,400)[0].max(0)>.5)[0];q=888/(e[-1]-e[0]+1);return ligne('photo.','bricolage',int(200*q),800,-.045,96-(e[0]-60)*q,YM)[0]
    m=une('photo',m0);p=out(ph(t,TL+.95,.4))
    if p<1:m=cv2.warpAffine(m,np.float32([[1,0,0],[0,1,330*(1-p)]]),(W,H))
    D=base0(0,m*ph(t,TL+.93,.08));D=pose(D,une('i6',lambda:it('partie d’une seule',388))*ph(t,TL+.95,.25),CR)
    return D
sc5=sc4
def plan(t):return couv(t) if t<3.5 else sc2(t) if t<11.5 else sc3(t) if t<TF else sc4(t) if t<TL else sc5(t)
def rendu(t):
    n=1
    if 4.7<t<5.5 or TR<t<TR+.8:a,b=cam2(t),cam2(min(t+.0165,8.9));v=max(np.hypot(b[0]-a[0],b[1]-a[1])*np.exp(b[2]),abs(np.exp(b[2]-a[2])-1)*900);n=int(np.clip(np.ceil(v/5),1,14))
    if TL+.05<t<TL+.95:n=6
    D=sum(plan(t+i/n*.0165) for i in range(n))/n if n>1 else plan(t)
    if t<4.95 or t>=8:D=D+GR[int(t*FPS+.5)%6]*(.55 if 8<=t<TL+.9 else 1)
    return np.clip(D+.5,0,255).astype(np.uint8)
if __name__=='__main__':
    o,*a=sys.argv[1:]
    if o=='im':cv2.imwrite('/tmp/w/e.jpg',np.hstack([cv2.resize(rendu(float(t)),(720,1280),interpolation=3) for t in a]))
    if o=='un':cv2.imwrite(a[1],rendu(float(a[0])))
    if o=='pl':
        f=[cv2.resize(rendu(t),(270,480),interpolation=3) for t in np.linspace(float(a[0]),float(a[1]),int(a[2]))];K=int(a[3])
        while len(f)%K:f.append(f[0]*0)
        cv2.imwrite(a[4],np.vstack([np.hstack(f[i:i+K]) for i in range(0,len(f),K)]))
    if o=='film':
        os.makedirs(a[0],exist_ok=True);i,j=(int(a[1]),int(a[2])) if len(a)>1 else (0,660)
        for n in range(i,j):
            p=f'{a[0]}/{n:04d}.png'
            if not os.path.exists(p):cv2.imwrite(p,rendu(n/FPS),[cv2.IMWRITE_PNG_COMPRESSION,1])
