# la table commune : les cartes en vrac, les cinq cartes rares, la carte La Soute percee
from base8 import *
def im7(n):return cv2.imread(D7+'t/'+n+'.png')
FX,FY=-.1,8.9;FK=4.0/1252;TRF=540*.443*FK;FCY=FY+(1956/2-800)*FK;KF=TRF*2*.86/19.2
LW,LY=23.6,-1.0       # plan large commun
class Table:
    def __init__(s):
        for n in('g_carte','ph3x'):st(n,im7(n))
        ma('carte',cv2.imread(D7+'t/m_carte.png',0));P=table_prete();s.P=[p for p in P if not(abs(p[0]-FX)<1.2 and abs(p[1]-FY)<3.0)];s.z=niveaux(s.P)
    def __call__(s,V,tour=None,dos='dos'):
        """tour = (nom, angle de 0 a 180, redressement 0 a 1) : la carte rare qui se retourne"""
        for (x,y,a,f,w,h),z in zip(s.P,s.z):V.append(box((x,y,.012+.05*z),w,h,.045,f,R=rot(a),r=.2,tr=BL,gl=.8))
        for n,(x,y,a) in RARES.items():
            fo=20 if n=='fill' else 10
            if tour and n==tour[0]:
                th=tour[1];l=abs(math.sin(math.radians(th)));V.append(box((x,y,.25+l*3.3),RW,RH,.06,'R_'+n,dos,R=rot(a*(1-tour[2]),ry=th),r=.28,gl=1.,foil=fo,em=0. if th<90 else S5((th-90)/85.)));continue
            V.append(box((x,y,.22),RW,RH,.06,'R_'+n,R=rot(a),r=.28,gl=1.1,foil=fo))
        V.append(box((FX,FY,.30),4.0,4.0*1956/1252,.06,'g_carte',R=rot(0),r=.2,tr=BL,gl=1.,mk='carte'));V.append(box((FX,FCY,.26),27.993*KF,27.993*KF,.01,'ph3x',r=0,em=1.,ombre=False))
def dos_carte(nom,img):
    """image de la premiere scene -> dos de la carte, bord nacre compris"""
    o,m=nacre();x=cv2.resize(img,(1080,1687),interpolation=cv2.INTER_AREA).astype(np.float32);st(nom,np.clip(x*(1-m)+o*m,0,255).astype(np.uint8))
class Chemin:
    """camera continue a travers plusieurs mondes emboites ; tout est ramene au monde T"""
    def __init__(s):s.W={'T':(1.,0.,0.)};s.E=[]
    def monde(s,n,dans,k,x,y,ox=0,oy=0):      # le point (ox,oy) du monde n est pose en (x,y) du monde 'dans', a l'echelle k
        K,X,Y=s.W[dans];s.W[n]=(K*k,X+K*(x-k*ox),Y+K*(y-k*oy))
    def g(s,p,x,y,w,a=0,b=0,c=0):K,X,Y=s.W[p];return (X+K*x,Y+K*y,K*w,a,b,c)
    def c(s,p,x,y,w,a=0,b=0,c=0):return s.g(p,x,y-.183*w,w,a,b,c)
    def v(s,p,x,y,w,a=0,b=0,c=0):K=s.W[p][0];return (K*x,K*y,w,a,b,c)
    def loc(s,p,q):K,X,Y=s.W[p];return [(q[0]-X)/K,(q[1]-Y)/K,q[2]/K,q[3],q[4],q[5]]
    def pos(s,t):
        E=s.E;q=np.array(E[0][0],float);V=np.array(E[0][1],float);dt=t-E[0][2];lw=math.log(q[2])+V[2]*dt;q=q+V*dt;q[2]=lw
        for a,d,Q,V,*o in E[1:]:
            if t<=a:break
            u=S5(ph(t,a,d));dt=t-a-d*.62
            if callable(Q):B=np.array(Q(t),float);lb=math.log(B[2])
            else:V=np.array(V,float);B=np.array(Q,float);lb=math.log(B[2])+V[2]*dt;B=B+V*dt
            B[2]=lb;wA,wB=math.exp(q[2]),math.exp(lb);w=q[2]*(1-u)+lb*u;rp=max(wA,wB)/min(wA,wB);g_=(math.exp(w)-wA)/(wB-wA) if rp>1.6 else u
            mv=B[:2]-q[:2];n=q*(1-u)+B*u;n[:2]=q[:2]+mv*g_;n[2]=w+(o[0] if o else 0)*math.sin(math.pi*u)**2
            k=(o[1] if len(o)>1 else 1.)*math.sin(math.pi*u)**2;r=np.clip(mv/(1.1*max(wA,wB)),-1,1);n[4]+=k*6*r[0];n[3]+=k*6*r[1];n[5]+=k*1.5*r[0];q=n
        q[2]=math.exp(q[2]);return q
def entree(t,t0,sg,d=.68,D=13.,k=3.3):
    """un objet arrive toujours de hors champ, en glissant : (reste, dx, dy, dz, rotation)"""
    u=(t-t0)/d
    if u>=1:return 0.,0.,0.,0.,0.
    l=(1-max(0.,u))**k;return l,D*l*sg,-.30*D*l,.75*min(1.,l*3)+.6*l,17*l*sg
def premier(f,a,b):
    for i in range(int((b-a)*600)):
        if f(a+i/600):return a+i/600
    raise SystemExit('passage introuvable')
