# La fusion, dans la lumiere des stories : la carte Photo et la carte Saison n'en font plus qu'une. python3 cartes.py im t… | film dir a b
import os,sys;os.environ['MOT']='r11.so'
ICI=os.path.dirname(os.path.abspath(__file__))+'/';sys.path[:0]=['/home/claude/v7',ICI,ICI+'../identite']
import cv2,numpy as np,ctypes as C
from base8 import *
from carte import carte,ICI as IC
import photo_dabord as Q
T0,T1=22.,28.                # dans le film
VW=19.85;U=VW/1080;CWc=430*U;CDuo=580*U;L.set_rim.argtypes=[C.c_float]
RW_=lambda w:w*5/313
G_,D_=96,984
# ---------- les faces
def face(im,titre,sous='',t=33,onglet=''):
    cv2.imwrite(IC+'_f.png',np.clip(im,0,255).astype(np.uint8));x=carte('_f.png',titre,sous,onglet,t=t);os.remove(IC+'_f.png');return x
def symbole(n):
    from PIL import Image
    x=np.array(Image.open(f'/home/claude/site/accueil/sy_{n}.webp').convert('RGB'))[...,::-1].astype(np.float32);h,w=x.shape[:2];x=cv2.resize(x,(1212,int(1212*h/w)),interpolation=cv2.INTER_CUBIC);fd=np.median(x[1500:1700],(0,1));x=np.maximum(x-fd-4,0)*1.06+np.array([0x13,0x14,0x17]);return x[:1916]
def prep():
    st('photo',face(symbole('photo'),'Photo',t=46));st('saison',face(symbole('culture'),'Saison',t=46))
    # la face commune : la photo d'Ewen, et le trait de l'affiche qui part du doigt (coordonnees du monde du film)
    import main as M_
    X0,Y0,WW=-250.,60.,1580.;HH=WW*479/303;s=1212/WW
    o=cv2.imread('/tmp/w/orig.jpg').astype(np.float32);k=o.shape[1]/825;f=2.7/k
    A=np.float32([[f*s,0,((0-270)*2.7-X0)*s],[0,f*s,(215*2.7-Y0)*s]]);B=cv2.warpAffine(cv2.GaussianBlur(o,(0,0),.5/(f*s)),A,(1212,1916),flags=cv2.INTER_LINEAR)
    kk=4.5/2.7;off=400;g=[[(x+off,y) for x,y in K] for K in M_.titre()];a,O=M_.trait(g,w=1800+2*off,h=2400)
    A=np.float32([[s/kk,0,(-off/kk-X0)*s],[0,s/kk,(0-Y0)*s]]);w=lambda i,b:cv2.warpAffine(cv2.GaussianBlur(i,(0,0),.5*kk/s) if b else i,A,(1212,1916),flags=cv2.INTER_LINEAR if b else 0,borderValue=0 if b else 9)
    np.savez('/tmp/w/duo.npz',B=B,a=w(a,1),O=w(O,0))
_d=None
def duo(p):
    global _d
    if _d is None:z=np.load('/tmp/w/duo.npz');_d=[z['B'],z['a'],z['O'],face(np.zeros((1916,1212,3))+128,'Saison + Photo','Studio ES',t=33)];m=np.abs(_d[3].astype(int)-128).max(2)<3;_d.append(cv2.GaussianBlur(m.astype(np.float32),(0,0),.8)[...,None])
    B,a,O,F,m=_d;al=a*np.clip((p*1.006-O)*160+.5,0,1) if p<1 else a;im=B*(1-al[...,None])+np.array([46,84,255.])*al[...,None]
    z=cv2.copyMakeBorder(im,20,20,20,20,cv2.BORDER_REPLICATE);z=cv2.resize(z,(F.shape[1],F.shape[0]));return np.clip(F*(1-m)+z*m,0,255).astype(np.uint8)
# ---------- le mur : deux hauteurs de texte, la camera descend de l'une a l'autre
E=1080/VW*1.6;DY=26.;SW,SH=30.,74.
def sol():
    x=cv2.rotate(cv2.imread(ICI+'../../../../img/ma-mur2.jpg').astype(np.float32),0);g=x.mean(2);g=g/cv2.GaussianBlur(g,(0,0),28);g=cv2.resize(g,None,fx=1920/x.shape[0]*1.6,fy=1920/x.shape[0]*1.6,interpolation=cv2.INTER_CUBIC)
    h,w=int(SH*E),int(SW*E);b=260                # le crepi se raccorde en fondu, sans miroir visible
    def suite(g,n):
        o=g
        while o.shape[0]<n:
            f=np.linspace(0,1,b,dtype=np.float32)[:,None];o=np.vstack([o[:-b],(o[-b:]-1)*np.sqrt(1-f)+(g[:b]-1)*np.sqrt(f)+1,g[b:]])
        return o[:n]
    g=suite(g,h);o=int(w/2-g.shape[1]/2);z=suite(g.T,g.shape[1]*3-2*b).T;c=(z.shape[1]-w)//2;return np.ascontiguousarray(z[:,c:c+w])

R_=None
def mur(p1,p2,p3):
    global R_,_t
    if R_ is None:
        R_=sol();h,w=R_.shape
        def m(fn,dy):
            z=fn();z=cv2.resize(z,None,fx=1.6,fy=1.6,interpolation=cv2.INTER_CUBIC);o=np.zeros((h,w),np.float32);x0=(w-z.shape[1])//2;y0=int(h/2+(dy*E)-z.shape[0]/2);o[y0:y0+z.shape[0],x0:x0+z.shape[1]]=z;return o
        c=-DY/2;_t=[m(lambda:Q.mot('métiers,',888,G_,560),c),m(lambda:Q.ligne('la même','urbanist-i',84,480,-.02,G_,304)[0],c+DY),m(lambda:Q.mot('main.',888,G_,640),c+DY)]
        rg=np.random.default_rng(8);_t.append(cv2.GaussianBlur(cv2.resize(rg.random((h//11,5)).astype(np.float32),(w,h),interpolation=2),(0,0),2));_t.append(m(lambda:Q.ligne('Deux','urbanist-i',84,480,-.02,G_,304)[0],c))
    h,w=R_.shape;X=((np.arange(w)-w/2)/(1080*1.6)+.5)[None];ro=lambda m,p:m if p>=1 else m*np.clip((p*1.3-X-.2*_t[3])*22,0,1) if p>0 else 0*m
    fin=np.maximum(ro(_t[1],p2),ro(_t[4],p1));a=np.maximum.reduce([ro(_t[0],p1),ro(_t[1],p2),ro(_t[2],p3)]);a=np.clip(a-.55*np.clip((R_-1.075)*9,0,1)*(a>.5),0,1)[...,None];a=np.maximum(a,fin[...,None]*.96);r=R_[...,None]
    return np.clip(np.array([176,196,214.])*1.04*r*(1-a)+(np.array([28,26,28.])+(r-1)*42)*a,0,255).astype(np.uint8)
wx=lambda x:(x-540)*U;wy=lambda y,z=0:(960-y)*U+(DY/2 if z==0 else -DY/2)          # pixels d'ecran vers le monde, dans la vue haute (0) ou basse (1)
A_,B_,F_=24.0,24.85,25.2                 # les cartes se rejoignent, se retournent ensemble, le trait repart
TT=[0.]
def scene(t):
    V=[box((0,0,-.06),SW,SH,.08,'sol',r=0,tr=lin('#D6C4AC'),gl=.12,gr=.6)]
    u=S5(ph(t,A_,.75));v=S5(ph(t,A_+.06,.72));e=ph(t,A_,1.4);ar=math.sin(math.pi*e)
    CX_,CY_=wx(540),wy(1130,1);W1=CWc+(CDuo-CWc)*S5(ph(t,A_+.3,1.0));CHf=489/313
    d0=ph(t,T0,.42);d1=ph(t,T0+.5,.42);k0,k1=1-(1-d0)**3,1-(1-d1)**3
    ya=wy(1130,0)
    fl=S5(ph(t,A_+.55,.85))*180           # retournement commun
    for n,(x,dt,kk_,rz) in enumerate([(311,u,k0,-1.6),(769,v,k1,1.4)]):
        X=wx(x)*(1-dt)+CX_*dt;gy=S5(ph(t,A_+.05,1.05));Y=ya*(1-gy)+CY_*gy;z=.03+6.*(1-kk_)+3.4*ar;a=rz*(1-dt)+(-1.2)*dt+(7 if n else -7)*(1-kk_)
        f='saison' if n else 'photo'
        R=rot(a,8*ar,fl) if t>A_ else rot(a,(1-kk_)*14,(1-kk_)*(16 if n else -16))
        if TT[0]<T0+.5*n-1e-6:continue          # une carte est la, entiere, ou n'y est pas
        vis=fl>90
        if vis and n==1:continue           # une seule carte ressort
        dz=R@np.array([0,0,(.22 if n else 0)*S5(ph(t,A_,.3))]);X+=dz[0];Y+=dz[1];z+=dz[2]
        zz=z if fl<=90 else .03+3.4*ar
        L.set_rim(float(RW_(W1)))
        V.append(box((X,Y,zz),W1,W1*CHf,.10,'duo' if vis else f,R=(R@rot(0,0,180)) if vis else R,r=22*W1/313,gl=1.1,foil=20 if vis else 10,tr=lin('#171413')))
    return V
def cam(t):
    u=S5(ph(t,A_+.05,1.05));y=(DY/2)*(1-u)-(DY/2)*u;w=VW*(1.03-.03*ph(t,T0,1.)-.018*ph(t,25.4,2.6)+.05*math.sin(math.pi*ph(t,A_,1.3)));return [0,y,w,2.2*math.sin(math.pi*u),0,0]
_f=[None,None]
def rendu(t,n=14,wd=1080,grain=1.):
    TT[0]=t;a=(round(min(1,ph(t,T0+.12,.4)),3),round(ph(t,B_,.25),3),round(ph(t,B_+.12,.42),3))
    if a!=_f[0]:st('sol',mur(*a));_f[0]=a
    p=round(S5(ph(t,F_,1.0)),4)
    if p!=_f[1]:st('duo',duo(p));_f[1]=p
    LK[:]=[1.,.40,1.,1.];b=-99
    for s,d in((T0+1.0,1.),(25.7,1.2)):
        if s<=t<=s+d:b=-24+46*(t-s)/d
    L.set_holo(b,.10+.10*math.sin(t));return dev(image(scene,cam,t,wd,wd*16//9,n,.5,it=4,bornes=(T0,T1)),int(t*30+.5),grain)
def charge():
    if not os.path.exists('/tmp/w/duo.npz') or '-n' in sys.argv:pass
    prep()
if __name__=='__main__':
    o,*a=sys.argv[1:];charge()
    if o=='im':
        s=time.time();cv2.imwrite('/tmp/w/e.jpg',np.hstack([rendu(float(t),10,720) for t in a]));print((time.time()-s)/len(a))
    if o=='film':
        for n in range(int(a[1]),int(a[2])):
            p=f'{a[0]}/{n:04d}.png'
            if not os.path.exists(p):cv2.imwrite(p,rendu(n/30),[cv2.IMWRITE_PNG_COMPRESSION,1])
