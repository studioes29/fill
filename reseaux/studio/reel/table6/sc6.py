exec(open('/home/claude/r3/sc2.py').read().split('ID={}')[0].replace("./r2.so","/home/claude/r4/r.so"))
S0=open('/home/claude/r3/sc2.py').read()
DUR=23.5*BAR;ID={};HD='/home/claude/r4/'
def st(n,im):
    i=ID.setdefault(n,len(ID));im=np.ascontiguousarray(im[...,::-1]);L.set_tex(i,im.shape[1],im.shape[0],im.ctypes.data_as(C.c_void_p));return i
exec(S0[S0.index("lin=lambda"):S0.index("class Vid")]);exec(S0[S0.index("def rot("):S0.index("# ---------- plateau")])
for f in sorted(os.listdir(HD+'t')):
    if '_m.' not in f:st(f[:-4],cv2.imread(HD+'t/'+f))
FI='/home/claude/repos/fill/assets/n/i/';PO={}
for n in('mole','baignade','mardis','horaires','story','carre'):x=cv2.imread(FI+f'lz-{n}.webp');st('po_'+n,x);PO['po_'+n]=x.shape[0]/x.shape[1]
for n in('ro-affiche','x-carte','x-kakemono','ro-recrute','ro-tomates','ro-meres','x-voeux','x-bulletin','x-actu','lz-lettre','ro-story','ro-dstory','ro-lettre','ro-dcarre','ro-dbandeau'):x=cv2.imread(FI+n+'.webp');st('po_'+n,x);PO['po_'+n]=x.shape[0]/x.shape[1]
FO=np.array([28,24,23])
# ---------- cartes animees : le film est glisse dans la fenetre de la carte
class Film:
    def __init__(s,f,d,v,mode):
        s.d,s.v,s.k,s.mode=d,v,-1,mode;s.c=cv2.VideoCapture(P+f);s.N=int(s.c.get(7));s.pos=-1
        if mode=='livre':
            s.c.set(1,45);g=s.c.read()[1];s.pos=-9;s.map=s.prolonge(g)
    def pente(s,g,bas):
        a=cv2.GaussianBlur(g,(0,0),3).astype(np.float32).mean(2);r0=a[-1] if bas else a[0];b=(1e9,0);x=np.arange(1600)
        for k in np.linspace(-2.2,2.2,89):
            e=0
            for n in(15,30,45,60):
                l=a[-1-n] if bas else a[n];q=x+k*n if bas else x-k*n;m=(q>=0)&(q<1599);e+=np.abs(np.interp(q[m],x,r0)-l[m]).mean()
            if e<b[0]:b=(e,k)
        return b[1]
    def prolonge(s,g):
        kh,kb=s.pente(g,0),s.pente(g,1);w=1130;hh=round(w*479/303);t=int((hh-1000)*.42);Y,X=np.mgrid[0:hh,0:w].astype(np.float32);X=X+235;Y=Y-t;n=np.maximum(0,-Y);m=np.maximum(0,Y-999);X=X+kh*np.minimum(n,1e9)-kb*m*-1*-1;return np.clip(X,0,1599).astype(np.float32),np.clip(Y,0,999).astype(np.float32)
    def lire(s,t):
        k=int(min(s.N-2,max(0,s.d*30+max(0,t)*30*s.v)))
        if k==s.k:return None
        if k<s.pos or k>s.pos+60:s.c.set(1,k);s.pos=k-1
        while s.pos<k:s.c.grab();s.pos+=1
        s.k=k;g=s.c.retrieve()[1]
        if s.mode=='livre':return cv2.remap(g,*s.map,cv2.INTER_LINEAR)
        if isinstance(s.mode,int):return g[:,s.mode-316:s.mode+316]
        return ('large',s.mode,g)
class Suite:
    def __init__(s,d,n,fps):s.F=[cv2.imread(HD+f'{d}/{i+(2 if d=="v_d2" else 0):03d}.jpg') for i in range(n)];s.f=fps;s.k=-1
    def lire(s,t):
        k=int(min(len(s.F)-1,max(0,t)*s.f))
        if k==s.k:return None
        s.k=k;return s.F[k]
class Carte:
    def __init__(s,n,src,ft=0):s.n,s.s=n,src;s.A=cv2.imread(HD+f't/{n}.png');s.m=cv2.imread(HD+f't/{n}_m.png',0);y,x=np.nonzero(s.m>8);s.b=(x.min(),y.min(),x.max()+1,y.max()+1);s.mm=(s.m[s.b[1]:s.b[3],s.b[0]:s.b[2],None]/255.).astype(np.float32);s.aller(0)
    def aller(s,t):
        g=s.s.lire(t)
        if g is None:return
        x0,y0,x1,y1=s.b;w,h=x1-x0,y1-y0
        if isinstance(g,tuple):
            _,(coul,yy),v=g;v=v[:int(v.shape[0]*.93)] if coul is None else v;coul=v[6,6].tolist() if coul is None else coul;hv=round(w*v.shape[0]/v.shape[1]);q=np.full((h,w,3),coul,np.uint8);y=int(h*yy-hv/2);q[y:y+hv]=cv2.resize(v,(w,hv),interpolation=cv2.INTER_AREA)
        else:
            k=max(w/g.shape[1],h/g.shape[0]);g=cv2.resize(g,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC);X=(g.shape[1]-w)//2;q=g[:h,X:X+w]
        o=s.A.copy();o[y0:y1,x0:x1]=np.clip(s.A[y0:y1,x0:x1]+q*s.mm,0,255).astype(np.uint8);st(s.n,o)
VC={'sa0':Carte('sa0',Film('la-soute/mo/pages.mp4',1.2,1.1,'livre')),'sa1':Carte('sa1',Film('ellipse-saison-septembre-decembre-2026/mo/pages.mp4',2.2,1.15,'livre')),'sa2':Carte('sa2',Film('la-petite-scene/mo/pages.mp4',2.2,1.15,'livre')),
 'si0':Carte('si0',Film('la-soute/mo/site.mp4',.2,1.5,((62,21,19),.44))),'si1':Carte('si1',Film('gros-temps/mo/temps.mp4',.5,2.2,800)),'si2':Carte('si2',Suite('v_fill',60,22)),'si3':Carte('si3',Suite('v_ses',60,20)),
 'ou0':Carte('ou0',Film('plateforme-interne/mo/relance.mp4',2.0,1.7,850)),'ou1':Carte('ou1',Film('kerlaouen/mo/pret.mp4',.5,1.7,850)),'ou2':Carte('ou2',Film('flouz/mo/tableau.mp4',.5,1.6,850)),'ou3':Carte('ou3',Suite('v_d2',12,7)),
 'fi1':Carte('fi1',Film('fill/mo/espace.mp4',.4,2.2,(None,.42)))}
# ---------- plateau : un metier tous les 44, le mur du bilan au bout ; l'ouverture a part
CX=6.4;CY=CX*489/313;SX=4.2;SY=SX*489/313;PAS=44.
A0=(300.,0.);CH=[('photo',3,3),('saisons',6,3),('sites',9,3),('outils',12,3),('graph',15,1.5),('fill',16.5,2.5)];YC={n:-PAS*i for i,(n,_,_) in enumerate(CH)};YM=-PAS*6
q=SY+.65;xs=CX/2+.6+SX/2;yt=CY/2+.65+SY/2
AN=[(-xs,1.6),(xs,-1.6),(0,yt),(0,-yt),(-xs,1.6+q),(xs,-1.6-q),(-xs,1.6-q),(xs,-1.6+q),(-xs,1.6+2*q),(xs,-1.6-2*q),(-xs,1.6-2*q),(xs,-1.6+2*q),(0,yt+q),(0,-yt-q)]
rg=np.random.default_rng(11);JI=rg.uniform(-1,1,(6,14,3))
AUT={'photo':[f'pr{i}' for i in(0,1,3,5,4,2,6,7,8,9,10,11,12)]+['pb1'],
 'saisons':['sa2','sa0','sr0','sr1','sr2','sr6','sr4','sr3','sr5','sr10','sr8','sr9','sr7','sr11'],
 'sites':['si1','si2','si3','ir0','ir1','ir5','ir4','ir3','ir2','ir8','ir7','ir9','ir6','ir0'],
 'outils':['ou1','ou2','ou4','ou3','or2','or8','or3','or0','or5','or1','or7','or4','or9','or6'],
 'graph':['gr0','gr2','po_x-voeux','po_x-actu','po_ro-story','po_x-bulletin','po_lz-lettre','po_ro-dstory','po_ro-lettre','gr1','sr3','sr6','gr3','fi0'],
 'fill':['po_mole','po_ro-affiche','po_x-carte','po_horaires','po_baignade','po_x-kakemono','po_ro-recrute','po_mardis','po_ro-meres','po_ro-tomates','po_story','po_ro-dcarre','po_carre','po_ro-dbandeau']}
H1={'saisons':'sa1','sites':'si0','outils':'ou0','fill':'nb_lance','graph':'nb_graph'}
BP=[0,1,2,3,3.5,4,4.5,5]                # temps des photos plein cadre
TQ={'saisons':(1.0,4.0,7.0),'sites':(1.0,4.0,7.0),'outils':(1.0,4.0,7.0),'fill':(1.0,None,5.0),'graph':(.7,None,.7),'photo':(0,None,6.4)}   # retourne 1, seconde carte, chiffre
def carte(V,x,y,z,w,h,f,v=None,R=None,noir=True,gl=1.,foil=0,r=None,e=.05,**k):V.append(box((x,y,z),w,h,e,f,v,R=R,r=w*.066 if r is None else r,tr=NOIR if noir else BL,gl=gl,foil=foil,gr=.16,**k))
DF=.52
def chapitre(n,b,t,V):
    i=[c[0] for c in CH].index(n);yc=YC[n];f1,f2,f3=TQ[n];t0=T(b);sy='dos_graph' if n=='graph' else 'sy_'+n;nb='nb_fill3' if n=='fill' else 'nb_'+n;lav=n=='fill'
    # carte centrale : symbole, puis projet, puis chiffre
    if n=='photo':
        ta=t0-.34;a=S5(ph(t,ta,DF));tc=t0+B*f3;c=S5(ph(t,tc,DF));z=.02+math.sin(math.pi*a)*CX*.5
        if a<1:carte(V,0,yc,z,CX,CY,sy,'pb0',R=rot(ry=180*a),foil=.35)
        else:
            for j in range(8):
                tb=round((t0+B*BP[j]-.15)*F)/F+.15
                if j and t<tb-.15:continue
                u=ph(t,tb-.15,.15) if j else 1.;h=(1-u*u)*.5;last=j==7;zz=.02+.05*j+h+(math.sin(math.pi*c)*CX*.5 if last else 0);rz=(JI[0,j,0]*1.6*(j>0)+(ressort(t,tb)*1. if j else 0))*(1-c if last else 1)
                carte(V,(1-u)*.18*(1 if j%2 else -1),yc,zz,CX,CY,f'pb{j}',nb if last else None,R=rot(rz,rx=5*(1-u),ry=180*c if last else 0),e=.045,foil=0)
    else:
        a=S5(ph(t,t0+B*f1,DF));c=S5(ph(t,t0+B*f3,DF)) if n!='graph' else 0.;ry=180*a+180*c;z=.02+(math.sin(math.pi*a)+math.sin(math.pi*c))*CX*.5
        carte(V,0,yc,z,CX,CY,sy if a<1 else nb,H1[n],R=rot(ry=ry),noir=not lav,foil=.35 if a<.5 and not lav and n!='graph' else 0,gl=1.1)
    # autour : dos a symbole, decouverts quand la camera recule
    for j,(ax,ay) in enumerate(AN):
        tx=AUT[n][j]
        if n=='photo' and j==13:tx='pb1'
        ds=math.hypot(ax,ay);tb=t0+B*f3-.12+.035*ds*.55 if not(j==0 and f2) else t0+B*f2
        a=S5(ph(t,tb,DF));po=tx in PO;w=SX*(.97 if po else 1);h=min(SY*1.02,w*PO[tx]) if po else SY;w=h/PO[tx] if po else w
        # la carte est posee face cachee : symbole visible
        R=rot(JI[i,j,0]*2.1,ry=180*(1-a));z=.02+math.sin(math.pi*a)*SX*.5
        if po:
            if a<.5:carte(V,ax,yc+ay,z,SX,SY,tx,sy,R=R,noir=False)
            else:carte(V,ax,yc+ay,z,w,h,tx,sy,R=R,noir=False,r=.02,e=.03,gl=.8)
        else:carte(V,ax,yc+ay,z,SX,SY,tx,sy,R=R,noir=not lav,foil=0)
# ---------- murs de cartes : 2026 au dos des projets, 2027 au dos du bilan
MWX=2.7;MWY=4.0
PET=['pr1','pb2','sr0','ir0','pr3','or2','pb1','fi0','pr0','sr8','pb7','ir1','pr5','sr4','or1','sr1','pb3','ordec','pr6','sr2','pb5','or0','sr6','pr2','ir4','pb6','sr3','pr4','sr7','pb4']
TF=T(0,2.3)
def mur(V,x0,y0,L_,fond,t,ts,sens):
    """L_ : (colonne, rangee, largeur, hauteur, texture)"""
    for(c,r,lc,lr,f) in L_:
        d=.085*(c+lc/2-.5)+.035*(r+lr/2-.5);a=S5(ph(t,ts+d,.62));b=a if sens>0 else 1-a      # b = 1 : projet visible
        w,h=lc*MWX,lr*MWY;g=.13*S5(b*1.2) if lc==1 else .15*S5(b*1.2);x=x0+(c+lc/2-2.5)*MWX;y=y0-(r+lr/2-3)*MWY
        bx=box((x,y,.02+math.sin(math.pi*a)*w*.5),w-g,h-g,.05,f,fond,R=rot(ry=180*(a+1) if sens>0 else 180*a),r=.0 if b<.04 else w*.06*b,tr=NOIR,gl=.55,gr=.3)
        k=(h-g)/(w-g)/(489/313);v0=.0 if k>=1 else (1-k)*.45;v1=v0+min(1,k);bx[19:21]=((v0+v1)/2,-(v1-v0)/(h-g))
        u0=(c)/5;u1=(c+lc)/5;p0=r/6;p1=(r+lr)/6;bx[21:25]=((u0+u1)/2,-(u1-u0)/(w-g),(p0+p1)/2,-(p1-p0)/(h-g));V.append(bx)
OUV=[(i%5,i//5,1,1,PET[i]) for i in range(30)]
BIL=[(0,0,1,1,'pb7'),(0,1,1,1,'sr8'),(1,0,2,2,'nb_photo'),(3,0,2,2,'nb_graph'),(0,2,2,2,'nb_saisons'),(2,2,2,2,'nb_sites'),(4,2,1,1,'ir1'),(4,3,1,1,'or1'),(0,4,1,1,'or2'),(0,5,1,1,'fi0'),(1,4,2,2,'nb_outils'),(3,4,2,2,'nb_fill')]
T27=T(20,2.3)
def scene(t):
    V=[]
    if t<TELE:
        mur(V,*A0,OUV,'g26',t,TF,1)
        for k,(n,x,y) in enumerate(SYM):carte(V,A0[0]+x,y,.02,6.,6*489/313,'sy_'+n,R=rot(JI[4,k,1]*2.2*(1 if k else 0)),foil=.35,noir=n!='fill')
        return np.stack(V).astype(np.float32)
    q=cam(t)
    for n,b,l in CH:
        if abs(YC[n]-q[1])<PAS*1.05 and t>T(b)-1.9:chapitre(n,b,t,V)
    if abs(YM-q[1])<PAS*1.05:mur(V,0,YM,BIL,'g27',t,T27,-1)
    return np.stack(V).astype(np.float32)
sh=6*489/313;ys1=-12-1.3-sh/2;ys2=ys1-.8-sh;SYM=[('photo',-6.8,ys1),('saisons',0,ys1),('sites',6.8,ys1),('outils',-3.4,ys2),('fill',3.4,ys2)]
G26=[cv2.imread(HD+f'v_o/{i:03d}.jpg') for i in range(1,52)];G27=[None]*0;K26=[-1,-1]
def videos(t):
    if t<T(1,2):
        k=min(50,int(t*30))
        if k!=K26[0]:st('g26',G26[k]);K26[0]=k
    if t>T(18):
        k=int(min(270,max(134,134+(t-T27-.5)*30)))
        if k!=K26[1]:st('g27',cv2.imread(HD+f'v_v/{k:03d}.jpg'));K26[1]=k
    for n,b,l in CH:
        if T(b)-1<t<T(b+l)+1:
            for c,dt in dict(saisons=(('sa1',1),('sa2',4),('sa0',6.6)),sites=(('si0',1),('si1',4),('si2',6.6),('si3',6.6)),outils=(('ou0',1),('ou1',4),('ou2',6.6),('ou3',6.6)),fill=(),graph=(),photo=()).get(n):VC[c].aller(t-T(b,dt))
st('g26',G26[0]);st('g27',cv2.imread(HD+'v_v/134.jpg'))
# ---------- camera
AX=A0[0];Kc=[(0,(AX,0,13.34,0,0,0)),(TF+.3,(AX,0,13.0,0,0,0)),(T(1,.2),(AX,0,12.9,0,0,0)),(T(1,2.4),(AX,-10.4,30.4,6,-4,0)),(T(2,1.7),(AX,-10.2,29.4,3,2,0)),(T(3)-.62,(AX-6.8,ys1+.2,4.3,0,0,0))]
TELE=T(3)-.62;e_=CX/6.
Kc+=[(TELE+1e-4,(0,.2*e_,4.3*e_,0,0,0)),(T(3)+.02,(0,-.1,7.95,5,-2,-.8)),(T(3,6.1),(.06,-.05,7.85,2,1,.5)),(T(3,7.6),(0,.1,18.1,8,3,0)),(T(6)-.62,(0,.0,17.6,3,-2,0))]
for n,b,l in CH[1:]:
    y=YC[n]
    if n=='graph':Kc+=[(T(b)+.32,(0,y+.1,18.4,7,-3,0)),(T(b+l)-.62,(0,y,17.6,3,2,0))];continue
    s=1 if b in(6,12) else -1;Kc+=[(T(b)+.18,(0,y,8.55,7,3*s,.7*s)),(T(b,3.5 if l==3 else 4.7),(0,y-.05,7.6,4,-3*s,-.4*s))]
    if l==3:Kc+=[(T(b,4.7),(-xs,y+1.6,5.4,7,-5,-1.)),(T(b,6.7),(-xs,y+1.55,5.05,3,3,.5))]
    Kc+=[(T(b,8.1 if l==3 else 6.1),(0,y+.1,18.1,8,-3*s,0)),(T(b+l)-.62,(0,y,17.6,3,2*s,0))]
Kc+=[(T(19)+.30,(0,YM,15.7,5,-2,0)),(T27-.05,(0,YM,15.1,0,0,0)),(T(21)+.2,(0,YM,13.42,0,0,0)),(DUR,(0,YM,13.0,0,0,0))]
def cam(t):
    i=max(j for j in range(len(Kc)) if Kc[j][0]<=max(t,0));i=min(i,len(Kc)-2);a,b=Kc[i],Kc[i+1];x=cl((t-a[0])/(b[0]-a[0]));A,Bb=a[1],b[1];d=math.hypot(A[0]-Bb[0],A[1]-Bb[1]);rp=max(A[2],Bb[2])/min(A[2],Bb[2]);lent=rp<1.12 and d<1
    e=.5*x+.5*(x*x*(3-2*x)) if lent else S5(x);w=math.exp(math.log(A[2])*(1-e)+math.log(Bb[2])*e)
    if d>30 and rp<3:w*=1+.45*math.sin(math.pi*e)
    if 5<d<8:w*=1+.12*math.sin(math.pi*e)
    if rp>4:g=(w-A[2])/(Bb[2]-A[2]);q=[A[j]+(Bb[j]-A[j])*(g if j<2 else e) for j in range(6)]
    else:q=[A[j]+(Bb[j]-A[j])*e for j in range(6)]
    q[2]=w;return q
FOC=1.62;exec(S0[S0.index("def camera("):S0.index("if __name__")])
def lum(q):
    x,y,w,p,l,r=q;w=max(w,6.2);k=cl((w-8)/17);ex,ey=-13-3*k,17+3*k
    li=np.zeros(28,np.float32);li[0:3]=(x+ex,y+ey,20);li[3:6]=(2.6,1.9,0);li[6:9]=(-.9,1.6,1.6);li[9:12]=np.array([1.00,.95,.875])*1.58;li[12:15]=np.array([.80,.88,1.0])*.30;li[15:18]=(x-.08*w,y+.16*w,w*1.15);li[18]=.55+.2*k;li[19]=.42;li[20:22]=(1.5,-1.);li[22:25]=(x-.2*w+4,y+16+w*.4,7+w*.25);li[25]=1.3-.6*k;return li
if __name__=='__main__':
    A=sys.argv
    if A[1]=='pl':
        a,b,n,c=float(A[2]),float(A[3]),int(A[4]),int(A[5]);o=[]
        for i in range(n):
            m=a+(b-a)*i/n;im=np.ascontiguousarray(dev(rendu(m*BAR,270,480,6),i,0));cv2.putText(im,f'{m:.2f}',(6,470),0,.6,(0,0,255),2);o.append(im)
        while len(o)%c:o.append(o[0]*0)
        S=np.vstack([np.hstack(o[r:r+c]) for r in range(0,len(o),c)]);k=min(1,2000/S.shape[1]);cv2.imwrite(A[6],cv2.resize(S,None,fx=k,fy=k,interpolation=cv2.INTER_AREA))
    else:
        W=int(A[1]);H=W*16//9;o=[]
        for q_ in A[3:]:a=time.time();o.append(dev(rendu(float(eval(q_,{'T':T})),W,H,int(A[2]))));print(q_,round(time.time()-a,2),flush=True)
        cv2.imwrite('e.jpg',np.hstack(o),[1,92])
