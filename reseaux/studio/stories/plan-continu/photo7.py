# Photo : l'eclair de la carte se remplit de tirages, un par un, au rythme du flash
from monde7 import *
im8=lambda n:cv2.imread(D7+'tp/'+n)
k=.0885;X=lambda x:(x-540)*k;Y=lambda y:(720-y)*k
POL=[(607,362),(703,366),(586,652),(807,661),(424,1085),(499,792),(272,790)];PO=np.float32([(X(x),Y(y)) for x,y in POL])
st('fond',im8('fond.png'));CREM=lin('#EFE8DA')
EX,EY,EW,EH=262,352,555,743;m=np.zeros((EH*8,EW*8),np.uint8);cv2.fillPoly(m,[np.int32((np.float32(POL)-(EX,EY))*8)],255);m=((cv2.boxFilter(m,-1,(61,61))>127)*255).astype(np.uint8);ma('eclair',m);st('creme',np.full((8,8,3),(0xDC,0xE9,0xF0),np.uint8))
# ---------- etapes le long de l'eclair
ET=[(638,452),(508,622),(372,752),(655,716),(560,868),(462,1000)];P0=[(X(x),Y(y)) for x,y in ET]
PASE=[1.15,1.12,1.12,.84,.85]
TT=[3.5]            # premier tirage de chaque etape
QT=[]
for e_,n_ in enumerate((3,3,3,4)):QT.append(round(TT[-1]+n_*PASE[e_]-.02,2));TT.append(round(QT[-1]+1.02,2))
HE=[['h_fouine','h_gael','h_rimk'],['h_danse','h_genez','h_ramo'],['h_main','h_guit','h_kat'],['h_rang','h_drap','h_arr','h_benev'],['affiche','post','bilan']]
OBJ=[];FL=[]
rg=np.random.default_rng(4);PAS_=.92
for e,(L_,t0) in enumerate(zip(HE,TT)):
    x0,y0=P0[e]
    for j,n in enumerate(L_):
        x=im8(n+('.png' if e==4 else '.jpg'));st(n,x);pay=x.shape[1]>x.shape[0]
        if e<4:w=8.2 if pay else 6.9;a=(-3.2,3.6,-1.6,2.4)[j]*(1 if e%2==0 else -1);dx,dy=((-.35,.35),(.45,-.25),(0.,.1),(.2,-.3))[j]
        else:w=(6.8,4.0,4.6)[j];a=(-2.2,3.5,3.)[j];dx,dy=((-1.75,2.0),(3.45,-1.35),(-1.9,-5.75))[j]
        t=t0+j*PASE[e];OBJ.append(dict(n=n,x=x0+dx,y=y0+dy,w=w,h=w*x.shape[0]/x.shape[1],a=a,t=t,z=.38+.07*j,tel=n=='post',gros=1,sg=1 if j%2 else -1));FL.append(t+.30)
# ---------- les autres tirages remplissent le reste
T_ET=[(q,1.3) for q in QT];FIN=round(TT[4]+3.35,2);print('etapes',TT,QT,FIN,flush=True)
VUE=Etapes([(P0[0][0],P0[0][1],8.3),(P0[1][0],P0[1][1],8.3),(P0[2][0],P0[2][1],8.9),(P0[3][0],P0[3][1],8.6),(P0[4][0]+.25,P0[4][1]-1.1,11.6)],T_ET)
fi=[];n=0
def dedans(x,y,d):return cv2.pointPolygonTest(PO,(float(x),float(y)),True)>d
C_=[]
for r in range(-1,12):
    for c in range(-1,9):
        x=X(280)+c*5.0+(r%2)*2.5+rg.uniform(-.5,.5);y=Y(372)-r*6.1+rg.uniform(-.5,.5)
        if dedans(x,y,.35):C_.append((x,y))
fich=sorted(os.listdir(D7+'tp'));fich=[f for f in fich if f[0]=='f' and f[1].isdigit()];rg.shuffle(fich)
fich.append(fich.pop(fich.index('f37.jpg')));i_,j_=fich.index('f36.jpg'),fich.index('f20.jpg');fich[i_],fich[j_]=fich[j_],fich[i_]      # un buste coupe par le bandeau : releguee en fin de liste
for f in fich:st(f[:-4],im8(f))
print('petits',len(C_),len(fich),flush=True)
for i,(x,y) in enumerate(C_):
    f=fich[i%len(fich)][:-4];z=im8(f+'.jpg');pay=z.shape[1]>z.shape[0];w=5.6 if pay else 4.4
    d=min((math.hypot(x-p[0],y-p[1]),e) for e,p in enumerate(P0[:5]))
    te=TT[d[1]]-1.2+rg.uniform(0,.95)+(.25 if d[1]==0 else 0);OBJ.append(dict(n=f,x=x,y=y,w=w,h=w*z.shape[0]/z.shape[1],a=rg.uniform(-9,9),t=te,z=.13+.045*(i%5),tel=False,gros=0,sg=1 if i%2 else -1))
def scn(t,V,q):
    w=q[2];V.append(box((0,Y(843.5),-.02),1080*k,1687*k,.10,'fond',r=4.4,tr=lin('#1a1715'),gl=.20,gr=.5))
    V.append(box((X(EX+EW/2),Y(EY+EH/2),.085),EW*k,EH*k,.03,'creme',mk='eclair',r=0,tr=CREM,gl=.5))
    for i,o in enumerate(OBJ):
        if t<o['t']:continue
        if max(abs(o['x']-q[0]),abs(o['y']-q[1])/1.8)>w*.5+8+w*.06:continue
        sg=o['sg'];l,ex,ey,ez,er=entree(t,o['t'],sg,.62 if o['gros'] else .68);R=rot(o['a']+er,rx=-5*l,ry=4*l*sg)
        x,y,z=o['x']+ex,o['y']+ey,o['z']+ez
        if o['tel']:
            kk=o['w']/4.55;V.append(box((x,y,z),o['w']+.40*kk,o['h']+.40*kk,.36*kk,None,R=R,r=.74*kk,tr=lin('#2a2a2e'),gl=2.2));V.append(box((x,y,z+.36*kk),o['w'],o['h'],.014,o['n'],R=R,r=.56*kk,tr=NOIR,gl=1.5,em=.8));continue
        b=.0
        if o['n'] not in('affiche','bilan'):V.append(box((x,y,z),o['w']+.36,o['h']+.36,.035,'creme',R=R,r=.05,tr=CREM,gl=.8));b=.036
        V.append(box((x,y,z+b),o['w'],o['h'],.006 if b else .045,o['n'],R=R,r=.0 if b else .02,tr=CREM,gl=.75,gr=.12,cb=(.012*sg,.012),ombre=not b))
def eclat(t):
    e=0.
    for a in FL[:9]:
        if t>=a:e=max(e,math.exp(-(t-a)*11.))
    return 1+.42*e
H=Histoire('photo',1080*k,0.,Y(843.5),scn,lambda t:VUE(H_[0],t),FIN,eclat=eclat,zs=.25) if 0 else None
class _P:pass
H_=[None]
def suivi(t):return VUE(H_[0],t)
_old=Chemin.__init__
def _ini(s):_old(s);H_[0]=s
Chemin.__init__=_ini
H=Histoire('photo',1080*k,0.,Y(843.5),scn,suivi,FIN,eclat=eclat,zs=.25,bouge=lambda t:any(o['t']-.02<=t<o['t']+.30 for o in OBJ if o['gros']))
DUR=H.DUR;rendu=H.rendu
if __name__=='__main__':H.outil(sys.argv)
