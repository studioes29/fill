# Saisons (La Soute) : un seul mouvement de camera, de la table aux cartes a la table aux cartes
from base7 import *
D=D7+'t/';im=lambda n:cv2.imread(D+n+'.png')
PR='/home/claude/repos/site/projets/la-soute/'
for n in('af_saison','af_noemie','af_keza','doc1','doc2','noir','p_a','p_b','p_c','bd','ph1','ph2','ph3','ph1x','ph3x','b_keza','b_noemie','b_petit','g_an','g_carte','corail','c_na','c_co','c_lv','c_me','c_ja','nuit','jaune'):st(n,im(n))
for n in('an','carte','bi'):ma(n,cv2.imread(D+f'm_{n}.png',0))
for n in('l_g','l_d'):ma(n,(cv2.imread(D+n+'.png',0)>110).astype(np.uint8)*255)
CR=np.zeros((8,8,3),np.uint8);CR[:]=(0xDD,0xEC,0xF4);st('creme',CR)
NOIR=lin('#161416');NAL=lin('#1a1c4f');JAL=lin('#FBE15A');CRL=lin('#EFE6D6')
# ---------- minutage
T0=2.25      # entree dans la carte
DO,NO,ID_,BR,AF,TO,SI,PU,SO,CO,PO,P2,P3,FI=3.0,6.0,8.0,11.9,15.7,16.9,20.4,24.4,27.2,30.3,33.1,35.1,36.6,38.2
DUR=43.6
# ---------- mondes et passages : chaque passage = (echelle, dx, dy) du monde d'apres dans le monde d'avant
SAI=RARES['saisons'];KA=.532          # la scene 1 imprimee au dos de la carte
Y1=-1.45
W={'T':(1.,0.,0.)}
def dans(p,k,x,y):       # repere local place dans un monde deja connu
    K,X,Y=W[p];return (K*k,X+K*x,Y+K*y)
W['A']=dans('T',KA,SAI[0]-KA*0,HY*0+SAI[1]-KA*Y1)
AX_,AY_=(33.,-43.8);AH=9.6*1408/960            # l'affiche posee
TX0=200.;U=10.8/1080                          # la rue
QD=np.float32([(229.5,205.5),(869,139.5),(869,1135.5),(229.5,1138)]);qc=QD.mean(0);qw=639.5*U
tx=lambda p:(TX0+(p[0]-540)*U,(960-p[1])*U)
ks=9.6/qw;cx_,cy_=tx(qc);W['B']=dans('A',ks,AX_-ks*cx_,AY_-ks*cy_)
BX,BY=229.,-20.5                              # feuille corail
BW,BH=8.3,8.3*648/1640
BI={'b_keza':(BX-.8,BY-.75,4.),'b_noemie':(BX+.75,BY-2.95,-3.5),'b_petit':(BX-.4,BY-5.6,2.5)}
bx,by,ba=BI['b_petit'];r_=rot(ba)@np.array([(1434/1640-.5)*BW,(.5-222/648)*BH,0]);TRX,TRY=bx+r_[0],by+r_[1];RAN=132/1640*BW;RTR=RAN*.443
KP=RTR*2*.80/19.2;PX,PY=400.,0.;W['P']=dans('B',KP,TRX-KP*PX,TRY-KP*PY)
P2X,P3X=413.7,427.4;P2Y,P3Y=2.2,-1.
FX,FY=-.1,8.9;FK=4.0/1252;TRF=540*.443*FK;FCY=FY+(1956/2-800)*FK  # carte de fin, trou
KF=TRF*2*.86/19.2;s_=(W['P'][0]/KF);W['F']=(s_,W['P'][1]+W['P'][0]*P3X-s_*FX,W['P'][2]+W['P'][0]*P3Y-s_*FCY)
def g(p,x,y,w,a=0,b=0,c=0):K,X,Y=W[p];return (X+K*x,Y+K*y,K*w,a,b,c)
def v(p,x,y,w,a=0,b=0,c=0):K=W[p][0];return (K*x,K*y,w,a,b,c)      # w : derive relative par seconde
VB=.183      # le bandeau couvre le bas : le sujet remonte
def cadre(p,x,y,w,a=0,b=0,c=0):return g(p,x,y-VB*w,w,a,b,c)
LARGE=lambda p,w=23.6,y=-1.0:g(p,.0,y,w,0,0,0)
E=[(LARGE('T'),v('T',0,.10,-.012),0.),
 (.45,2.55,g('A',0,Y1,9.55,0,0,0),v('A',0,-.05,-.012,-.6,.5,0),0,.5),
 (NO-.75,1.25,cadre('A',.2,-19.5,8.6,2,-1),v('A',0,.05,-.022,0,.6),.10),
 (ID_-.75,1.2,cadre('A',17,-19.2,4.6,3,2),v('A',0,0,.05,0,-.6),.12),
 (ID_+1.15,1.35,cadre('A',17,-20.0,13.0,2,-1.5),v('A',0,.03,-.014,0,.6),0),
 (BR-.7,1.3,cadre('A',17.3,-44.5,11.6,5,-1),v('A',.03,0,-.02,-.6,.8),.05),
 (AF-.7,1.35,g('A',AX_-.3,AY_+1.2,6.6,2,2),v('A',.1,-.25,-.02,0,0),.18),
 (TO-.15,1.5,g('B',TX0,0,10.62,0,0,0),v('B',.02,.02,-.010,0,0,0),0,.4),
 (SI-.75,1.35,cadre('B',212,.1,8.3,4,-2),v('B',0,-.02,-.018,-.4,1.2),.06),
 (PU-.65,1.15,cadre('B',220.5,.1,8.3,3,2),v('B',0,.02,-.016,0,-1.2),.07),
 (SO-.65,1.15,cadre('B',229,.1,8.3,4,-2),v('B',0,-.02,-.016,-.4,1.2),.07),
 (CO-.65,1.3,cadre('B',BX,BY,10.7,4,1),v('B',0,-.04,-.014,-.5,-.4),.05),
 (PO-.9,1.75,g('P',PX,PY-.2,10.3,0,0,0),v('P',0,.08,-.016,0,.3),0,.3),
 (P2-.6,1.15,g('P',P2X,P2Y-.2,10.3,0,1),v('P',0,.08,-.016,0,-.3),.05),
 (P3-.6,1.15,g('P',P3X,P3Y,10.3,0,-1),v('P',0,.06,-.016,0,.3),.05),
 (FI-.6,2.9,LARGE('F',24.4,-3.6),v('F',0,.06,-.006),0,.4),
 (40.9,1.5,LARGE('F',23.6,-1.0),v('F',0,.10,-.012),0,.3)]
def etapes7(t):
    q=np.array(E[0][0],float);V=np.array(E[0][1],float);dt=t-E[0][2];lw=math.log(q[2])+V[2]*dt;q=q+V*dt;q[2]=lw
    for a,d,Q,V,*o in E[1:]:
        if t<=a:break
        s=S5(ph(t,a,d));V=np.array(V,float);dt=t-a-d*.62;B=np.array(Q,float);lb=math.log(B[2])+V[2]*dt;B=B+V*dt;B[2]=lb
        wA,wB=math.exp(q[2]),math.exp(lb);w=q[2]*(1-s)+lb*s;rp=max(wA,wB)/min(wA,wB);g_=(math.exp(w)-wA)/(wB-wA) if rp>1.6 else s
        mv=B[:2]-q[:2];n=q*(1-s)+B*s;n[:2]=q[:2]+mv*g_;n[2]=w+(o[0] if o else 0)*math.sin(math.pi*s)**2
        k=(o[1] if len(o)>1 else 1.)*math.sin(math.pi*s)**2;r=np.clip(mv/(1.1*max(wA,wB)),-1,1)
        n[4]+=k*6*r[0];n[3]+=k*6*r[1];n[5]+=k*1.5*r[0];q=n
    q[2]=math.exp(q[2]);return q
def loc(p,q):K,X,Y=W[p];return [(q[0]-X)/K,(q[1]-Y)/K,q[2]/K,q[3],q[4],q[5]]
# ---------- choix du monde affiche selon le temps
def premier(f,a,b):
    for i in range(int((b-a)*600)):
        if f(a+i/600):return a+i/600
    raise SystemExit('passage introuvable')
C1=premier(lambda t:loc('A',etapes7(t))[2]<9.88,1.6,3.4)
C2=premier(lambda t:t>TO-.12,TO-.5,TO+1)
C3=premier(lambda t:loc('B',etapes7(t))[2]*1.90<RTR*2*.98,PO-.9,PO+1.5)
C4=premier(lambda t:loc('F',etapes7(t))[2]*1.98>TRF*2*.80,FI-.6,FI+3)
MO=[('T',0,C1),('A',C1,C2),('B',C2,C3),('P',C3,C4),('F',C4,99)]
def monde(t):
    for m,a,b in MO:
        if a<=t<b:return m,a,b
    return MO[-1]
def zc(m,q):
    if m=='B':k=S5(cl((math.log(3.)-math.log(q[2]))/math.log(5.)));return .05*(1-k)+.218*k
    if m=='T':return .30
    if m=='F':return .27
    return .07 if m=='P' else .06
def cam(t):
    m=monde(t)[0] if FORCE is None else FORCE;q=loc(m,etapes7(t));ZC[0]=zc(m,q);return q
FORCE=None
# ---------- la table
PL=table_prete();PLf=[p for p in PL if not(abs(p[0]-FX)<1.2 and abs(p[1]-FY)<3.0)];NV={}
def tablecartes(V,t,fin):
    P=PLf
    if fin not in NV:NV[fin]=niveaux(P)
    for (x,y,a,f,w,h),z in zip(P,NV[fin]):V.append(box((x,y,.012+.05*z),w,h,.045,f,R=rot(a),r=.2,tr=BL,gl=.8))
    zr=.22
    for n,(x,y,a) in RARES.items():
        if n=='saisons' and not fin:
            u=ph(t,1.05,1.42);th=180*S5(u);l=math.sin(math.radians(th));k=S5(ph(t,1.05,1.3))
            V.append(box((x,y,zr+.03+l*3.3),RW,RH,.06,'R_saisons','dos',R=rot(a*(1-k),ry=th),r=.28,gl=1.,foil=.0,em=0. if th<90 else S5((th-90)/85.)));continue
        V.append(box((x,y,zr),RW,RH,.06,'R_'+n,R=rot(a),r=.28,gl=1.1,foil=.25))
# ---------- scenes
def tombe(t,a,d=.42,h=2.2):u=ph(t,a,d);return h*(1-S5(u)) if u<1 else 0.
def glisse(V,t,a,c,w,h,e,f,ang,de,d=.62,tourne=9,**k):
    if t<=a:return
    u=out(ph(t,a,d),3.2);l=(1-u);V.append(box((c[0]+de[0]*l,c[1]+de[1]*l,c[2]+.5*l),w,h,e,f,R=rot(ang+tourne*l,rx=-4*l),**k))
def scA(t,V,q):
    x,y=q[0],q[1]
    if y>-22 and x<14:
        V.append(box((1.1,-.6,.0),6.6,9.24,.03,'doc2',R=rot(-5.5),r=.02));V.append(box((-1.0,.35,.035),6.6,9.24,.03,'doc1',R=rot(2.6),r=.02))
        glisse(V,t,DO+.25,(3.0,3.3,.09),3.9,2.83,.035,'p_a',7,(9,2),r=.03,tr=CRL,gl=1.2)
        glisse(V,t,DO+.60,(-3.2,-3.0,.09),3.7,2.31,.035,'p_b',-6,(-9,-1),r=.03,tr=CRL,gl=1.2)
        glisse(V,t,DO+.95,(3.1,-3.6,.12),3.1,3.1,.035,'bd',-4,(8,-4),tourne=-10,r=.03,tr=CRL,gl=1.2)
        V.append(box((.2,-20.6,.0),15.4,19.9,.10,'noir',r=.05,tr=NOIR,gl=.08,gr=.25))
    if x>5 and y>-62:hublot(t,V)
    if y<-20:brochure(t,V)
    if x>17.6:affiche(V)
def hublot(t,V):
    ox,oy=17.,-19.2;V.append(box((17,-22.05,.0),16.6,24.3,.06,'nuit',r=.05,tr=NAL,gl=.10,gr=.25))
    s=10.6/1189;R=131*s;hx,hy=ox+(633-594.5)*s,oy+.25
    def d(a,x,y,z,r,f,tr,h=1.6):
        if t<=a:return
        u=ph(t,a,.40);l=1-S5(u);V.append(disque(x+l*.9,y+l*.5,z+h*l,r,f,e=.07,tr=tr,gl=.8))
    a=ID_-.15;d(a,hx,hy,.06,R,'c_ja',JAL);d(a+.16,hx,hy,.13,R*.74,'c_na',NAL)
    for i in range(8):th=math.radians(112.5-45*i);d(a+.42+.045*i,hx+R*.61*math.cos(th),hy+R*.61*math.sin(th),.20,R*.075,'c_ja',JAL,.7)
    d(a+.72,hx,hy,.20,R*.443,'c_ja',JAL,.9)
    a=ID_+1.45
    for f,x0,x1,sg,dt in(('l_g',0,494,-1,0),('l_d',773,1189,1,.10)):
        if t>a+dt:
            u=out(ph(t,a+dt,.72),3.4);V.append(box((ox+((x0+x1)/2-594.5)*s+sg*(1-u)*6.4,hy,.06+.0),(x1-x0)*s,268*s,.07,'creme',mk=f,r=0,tr=CRL,gl=.6))
    if t>a+.3:
        for i,(f,c) in enumerate((('c_ja','#FBE15A'),('c_co','#FA6A50'),('c_me','#C6ECD6'),('c_lv','#C9BFF2'),('creme','#F4ECDD'))):
            b=a+.42+.10*i;u=ph(t,b,.42)
            if u<=0:continue
            l=1-S5(u);V.append(box((ox-4.24+2.12*i,hy-3.45-1.1*l,.06+1.5*l),1.9,2.5,.05,f,R=rot((i-2)*-.8+7*l),r=.14,tr=lin(c),gl=.7))
class Livre:
    def __init__(s):
        c=cv2.VideoCapture(PR+'mo/pages.mp4');s.f=[]
        while 1:
            ok,f=c.read()
            if not ok:break
            s.f.append(f)
        md=im('pages_vide');s.h=420;e_=lambda z:z.astype(np.float32);hh=e_(md[1:s.h+1][::-1]);bb=e_(md[-s.h-1:-1][::-1]);p_=np.clip(np.linspace(0,s.h/150,s.h),0,1)[:,None,None];fl=lambda z:cv2.GaussianBlur(cv2.GaussianBlur(z,(0,0),45),(0,0),30);hh=hh*p_[::-1]*0+fl(hh)*p_[::-1]+hh*(1-p_[::-1]);bb=fl(bb)*p_+bb*(1-p_);s.b=np.vstack([hh.astype(np.uint8),md,bb.astype(np.uint8)]);s.k=-1;s.v=md;x_=np.linspace(0,1,110)[:,None,None];s.r=x_*x_*(3-2*x_)
    def aller(s,t):
        k=int(min(len(s.f)-1,max(0,(t)*30)))
        if k==s.k:return
        s.k=k;b=s.b.copy();a=s.f[k];b[s.h:s.h+1000]=a;n=110;q=s.r;b[s.h:s.h+n]=(a[:n]*q+b[s.h-1:s.h]*(1-q)*0+s.v[:n]*(1-q)).astype(np.uint8);b[s.h+1000-n:s.h+1000]=(a[-n:]*q[::-1]+s.v[-n:]*(1-q[::-1])).astype(np.uint8);st('livre',b)
LI=Livre();LI.aller(0)
def brochure(t,V):V.append(box((17,-44.5,.02),17.6,17.6*1840/1600,.05,'livre',r=.05,tr=NAL,em=1.))
def affiche(V):V.append(box((AX_,AY_,.02),9.6,AH,.03,'af_saison',R=rot(-2.6),r=.02,tr=CRL,gl=1.))
class Rue:
    def __init__(s):
        x=im('totem');z_=cv2.GaussianBlur(x[1430-490:1430][::-1],(0,0),16);r_=np.clip(np.linspace(0,1,490)*12,0,1)[:,None,None];x[1430:]=(np.repeat(x[1429:1430],490,0)*(1-r_)*0+z_)[:490].astype(np.uint8);s.b=cv2.resize(x,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC);M=np.full((3840,2160),0,np.uint8);cv2.fillConvexPoly(M,np.int32(QD*2*16),255,cv2.LINE_AA,4);s.m=M[...,None]
        s.y0,s.y1,s.x0,s.x1=270,2290,450,1746;s.mm=(s.m[s.y0:s.y1,s.x0:s.x1]/255.).astype(np.float32);s.a=[im(n) for n in('af_saison','af_keza','af_noemie')];s.k=None
        # lumiere de la rue sur l'affiche, relevee sur l'image d'origine
        s.g=np.linspace(1.04,.90,1408)[:,None,None].astype(np.float32)
    def aller(s,p):
        p=round(p*704)/704.
        if p==s.k:return
        s.k=p;i=int(p)%3;f=int(round((p-int(p))*1408));A=s.a[i]
        if f:A=np.vstack([A[f:],np.full((1,960,3),20,np.uint8),s.a[(i+1)%3][:f]])[:1408]
        A=np.clip(A*s.g,0,255).astype(np.uint8);H=cv2.getPerspectiveTransform(np.float32([(0,0),(960,0),(960,1408),(0,1408)]),QD*2-np.float32([s.x0,s.y0]))
        w=cv2.warpPerspective(A,H,(s.x1-s.x0,s.y1-s.y0),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);o=s.b.copy();z=o[s.y0:s.y1,s.x0:s.x1];o[s.y0:s.y1,s.x0:s.x1]=(z*(1-s.mm)+w*s.mm).astype(np.uint8);st('rue',o)
RU=Rue();RU.aller(0)
def defile(t):return S5(ph(t,TO+1.55,.75))+S5(ph(t,TO+2.45,.75))
SC={n:cv2.resize(cv2.imread(f),(600,1298),interpolation=cv2.INTER_AREA) for n,f in {**{f's{i}':f't/e_s{i}.png' for i in range(3)},**{n:f't/e_{n}.png' for n in('pub1','pub3','st1','st2','st3')}}.items()}
class Ecran:
    def __init__(s,n,L_,TT,sens,d=.55):s.n,s.L,s.T,s.s,s.d,s.k=n,[SC[x] for x in L_],TT,sens,d,None;s.aller(0)
    def aller(s,t):
        p=sum(S5(ph(t,a,s.d)) for a in s.T);p=round(p*600)/600.
        if p==s.k:return
        s.k=p;i=min(int(p),len(s.L)-1);f=p-i;A=s.L[i]
        if f>0:
            B=s.L[i+1];h=92 if s.n=='e_pub' else 0;k=int(round(f*(1298-h if s.s=='v' else 600)))
            if s.s=='v':h=132;c_=1167;k=int(round(f*(c_-h)));A=np.vstack([A[:h],np.vstack([A[h:c_],B[h:]])[k:k+1298-h]]) if k else A
            elif k:A=np.hstack([A,B])[:,k:k+600]
        st(s.n,A)
EC=[Ecran('e_site',['s0','s1','s2'],[SI+1.1,SI+2.3],'h'),Ecran('e_pub',['pub1','pub3'],[PU+1.2],'v',.7),Ecran('e_st',['st1','st2','st3'],[SO+1.0,SO+1.95],'h',.38)]
def tel(V,x,y,f,ang=0):
    w,h=4.55,4.55*1298/600;R=rot(ang);V.append(box((x,y,.03),w+.44,h+.44,.44,None,R=R,r=.80,tr=lin('#2a2a2e'),gl=2.2));V.append(box((x,y,.47),w+.32,h+.32,.02,None,R=R,r=.74,tr=lin('#060607'),gl=1.2));V.append(box((x,y,.49),w,h,.012,f,R=R,r=.60,tr=NOIR,gl=1.6,em=.80));i_=R@np.array([0,h/2-.31,0]);V.append(box((x+i_[0],y+i_[1],.502),1.42,.40,.006,None,R=R,r=.1999,tr=lin('#050506'),gl=.8))
def scB(t,V,q):
    x,y=q[0],q[1]
    if x<213:V.append(box((TX0,0,.02),10.8,19.2,.03,'rue',r=0,tr=CRL,em=1.,gl=.3))
    if x>196:
        for i,(X,f,c) in enumerate(((211.1,'c_ja','#FBE15A'),(220.5,'c_lv','#C9BFF2'),(230.2,'c_me','#C6ECD6'))):V.append(box((X,-1.2,.0+.0*i),9.6 if i!=2 else 10.2,24.6,.03+.012*(i==1),f,r=.03,tr=lin(c),gl=.5))
        for X,f,a in((212,'e_site',-1.2),(220.5,'e_pub',1.),(229,'e_st',-1.)):tel(V,X,.1,f,a)
    if y<-3:
        V.append(box((BX,-22.3,.05),12.3,12.3*1900/1180,.03,'corail',r=.03,tr=lin('#FA6A50'),em=1.))
        z=.09
        for i,(n,de,a) in enumerate((('b_keza',(13,3),CO+.15),('b_noemie',(-13,-2),CO+.45),('b_petit',(12,-6),CO+.75))):
            X,Y,A=BI[n]
            if t<=a:continue
            u=out(ph(t,a,.80),3.4);l=1-u;V.append(box((X+de[0]*l,Y+de[1]*l,z+.06*i+.6*l),BW,BH,.035,n,R=rot(A+14*l*(1 if i%2 else -1)),r=.05,tr=CRL,gl=.7,mk='bi' if n=='b_petit' else None))
            if n=='b_petit':
                rr=rot(A+14*l*(1 if i%2 else -1))@np.array([(1434/1640-.5)*BW,(.5-222/648)*BH,0]);V.append(box((X+de[0]*l+rr[0],Y+de[1]*l+rr[1],z+.06*i+.6*l+.035),2*RAN,2*RAN,.004,'g_an',R=rot(A),r=RAN*.9995,tr=NAL,gl=.7,mk='an',ombre=False))
                if u>.999:V.append(box((TRX,TRY,z+.06*i+.004),27.993*KP,27.993*KP,.004,'ph1x',r=0,em=1.,ombre=False))
def scP(t,V,q):
    for n,X,Y,a in(('ph1',PX,PY,0),('ph2',P2X,P2Y,0),('ph3',P3X,P3Y,0)):
        if abs(q[0]-X)<17:V.append(box((X,Y,.02),11.2 if n=='ph2' else 16.2,20.4 if n=='ph2' else 25.,.05,n if n=='ph2' else n+'x',uv=(0,0,1,1) if n=='ph2' else (.5-8.1/27.993,.5-12.5/27.993,.5+8.1/27.993,.5+12.5/27.993),r=.03,tr=CRL,em=1.,gl=.6))
def scF(t,V,q):tablecartes(V,t,True);carteS(V)
def carteS(V):
    z=.30
    V.append(box((FX,FY,z),4.0,4.0*1956/1252,.06,'g_carte',R=rot(0),r=.2,tr=CRL,gl=1.,mk='carte'))
    V.append(box((FX,FCY,z-.04),27.993*KF,27.993*KF,.01,'ph3x',r=0,em=1.,ombre=False))
FN={'A':scA,'B':scB,'P':scP,'F':scF}
def scene(t):
    V=[];m=monde(t)[0] if FORCE is None else FORCE;q=loc(m,etapes7(t))
    if m=='T':tablecartes(V,t,False);carteS(V)
    else:FN[m](t,V,q)
    return V or [box((q[0],q[1],-5),.1,.1,.01,None)]
def videos(t):
    if BR-1<t<AF+1:LI.aller((t-BR+.55)*1.0)
    if TO-1<t<SI+1:RU.aller(defile(t))
    for e in EC:e.aller(t)
def dos():
    """la premiere scene, imprimee au dos de la carte Saisons"""
    global FORCE
    f=D+'dos.png';ZC[0]=.06
    H=1920;Wd=int(H*RW/RH);w=RW/KA;ca=lambda t:[0,Y1,w,0,0,0];FORCE='A';v_=image(lambda t:scA(0,[],[0,0]) or 0,ca,0,Wd,H,8) if 0 else None
    def s(t):
        V=[];scA(0.,V,[0,0]);return V
    x=dev(image(s,ca,0.,Wd,H,12),1,0);FORCE=None;cv2.imwrite(f,x);return x
if not os.path.exists(D+'dos.png') or os.environ.get('DOS'):dos()
_o,_m=nacre();_o=(_o-60)/.8;x=cv2.resize(cv2.imread(D+'dos.png'),(1080,1687),interpolation=cv2.INTER_AREA).astype(np.float32);st('dos',np.clip(x*(1-_m)+np.clip(_o*.8+60,0,255)*_m,0,255).astype(np.uint8))
def vitesse(t):
    m,a,b=monde(t);lo=lambda u:loc(m,etapes7(min(max(u,a),b-1e-4)));p,q=lo(t-.25/F),lo(t+.25/F);w=(p[2]+q[2])/2;return math.hypot(p[0]-q[0],p[1]-q[1])/w*1080+abs(math.log(q[2]/p[2]))*700
def proj(q,P_,z,Wd,H):
    ZC[0]=z;c=camera(q,Wd,H);r=np.c_[P_,np.full(4,z)]-c[:3];Z=r@c[9:12];return np.float32(np.c_[Wd/2+c[12]*(r@c[3:6])/Z,H/2-c[12]*(r@c[6:9])/Z])
def glissement(t,Wd,H,n,ob):      # l'affiche posee prend, en une demi-seconde, l'angle exact de celle de la rue
    global FORCE
    s=S5(ph(t,C2-.62,.62));FORCE='A';M=1.12;W2,H2=int(Wd*M),int(H*M);f=lambda u:(lambda q:[q[0],q[1],q[2]*M,*q[3:]])(cam(u))
    x=image(scene,f,t,W2,H2,n,ob,it=4 if n>=12 else 3);r=np.array([(-4.8,AH/2),(4.8,AH/2),(4.8,-AH/2),(-4.8,-AH/2)])@rot(-2.6)[:2,:2].T+(AX_,AY_)
    q=loc('A',etapes7(t));a2=proj([q[0],q[1],q[2]*M,*q[3:]],r,.05,W2,H2);a=proj(q,r,.05,Wd,H);b=proj(loc('B',etapes7(t)),np.array([tx(p) for p in QD]),.05,Wd,H);FORCE=None
    x=cv2.warpPerspective(x,cv2.getPerspectiveTransform(a2,np.float32(a*(1-s)+b*s)),(Wd,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    if t>C2-.2:
        k=S5((t-C2+.2)/.2);FORCE='B';y=image(scene,cam,t,Wd,H,n,ob,it=4 if n>=12 else 3);FORCE=None;x=x*(1-k)+y*k
    return x
def rendu(t,Wd,H,n=16,ob=.5):
    if n==0:n=int(min(20,max(8,6+vitesse(t)/4.)))
    videos(t);m,a,b=monde(t)
    global FORCE
    if C2-.62<t<C2:return glissement(t,Wd,H,n,ob)
    x=image(scene,cam,t,Wd,H,n,ob,it=4 if n>=12 else 3,bornes=(a,b-1e-4))
    for c,g_,d_ in((C1,'T','A'),(C3,'B','P'),(C4,'P','F')):      # fondu tres court au passage d'un monde a l'autre
        if c-.12<t<c+.12:
            s=S5((t-c+.12)/.24);FORCE=g_ if t>=c else d_;y=image(scene,cam,t,Wd,H,n,ob,it=4 if n>=12 else 3);FORCE=None;x=x*s+y*(1-s) if t>=c else y*s+x*(1-s)
    return x
if __name__=='__main__':
    A=sys.argv
    print('passages',[round(c,2) for c in(C1,C2,C3,C4)],flush=True)
    if A[1]=='pl':
        a,b,n,c=float(A[2]),float(A[3]),int(A[4]),int(A[5]);o=[]
        for i in range(n):
            t=a+(b-a)*i/max(1,n-1);z=np.ascontiguousarray(dev(rendu(t,270,480,6),i,0));z[381:]=(15,18,21);cv2.putText(z,f'{t:.2f}',(8,465),0,.8,(90,200,255),2);o.append(z)
        while len(o)%c:o.append(o[0]*0)
        cv2.imwrite(A[6],np.vstack([np.hstack(o[r:r+c]) for r in range(0,len(o),c)]),[1,88])
    elif A[1]=='im':
        Wd=int(A[2]);o=[]
        for t in A[4:]:z0=time.time();o.append(dev(rendu(float(t),Wd,Wd*16//9,int(A[3]))));print(t,round(time.time()-z0,1),flush=True)
        cv2.imwrite('e.jpg',np.hstack(o),[1,92])
