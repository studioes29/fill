# Essai : trois plans (mot, carte, sujet), cartes du site (encoches, lisere), matieres mat / nacre. Rien d'autre.
import essai_titre as et
from essai_titre import *
S_='/home/claude/site/accueil/'
rgn=np.random.default_rng(8)
def tex(f,w,h):x=cv2.imread(S_+f).astype(np.float32);x=x/x.mean((0,1));return np.tile(x,(h//x.shape[0]+1,w//x.shape[1]+1,1))[:h,:w]
def lisse(n,w,h,s):x=rgn.normal(0,1,(h//s+3,w//s+3)).astype(np.float32);x=cv2.GaussianBlur(x,(0,0),1.1);x=cv2.resize(x,(w,h),interpolation=cv2.INTER_CUBIC);return x/x.std()
def nacre(w,h,ph=0.):
    """metal nacre : rose, lavande, perle, avec un reflet large ; calme, sans arc-en-ciel"""
    yy,xx=np.mgrid[:h,:w].astype(np.float32);u=(xx*.55+yy)/h*5.2+ph+.5*lisse(0,w,h,160)
    a=.5+.5*np.sin(u*1.7);b=.5+.5*np.sin(u*2.9+1.3);ros=np.array([196,178,226.]);lav=np.array([226,168,176.]);per=np.array([232,236,240.]);som=np.array([120,92,104.])
    c=lav*(1-a[...,None])+ros*a[...,None];c=c*(1-.55*b[...,None])+per*.55*b[...,None];o=np.clip(np.sin(u*1.15+2.2)-.45,0,1)[...,None]*1.3;c=c*(1-o*.75)+som*o*.75
    return np.clip(c*(1+.022*lisse(0,w,h,3)[...,None]),0,255).astype(np.float32)
def arrondi(m,r):
    k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1));q=2*r+4;m=cv2.copyMakeBorder(m,q,q,q,q,cv2.BORDER_CONSTANT,value=0);m=cv2.morphologyEx(cv2.morphologyEx(m,cv2.MORPH_CLOSE,k),cv2.MORPH_OPEN,k);return m[q:-q,q:-q]
def rr(w,h,r):m=np.full((h,w),255,np.uint8);return arrondi(cv2.copyMakeBorder(m[1:-1,1:-1],1,1,1,1,cv2.BORDER_CONSTANT,value=0),r)
def carte(img,w,h,mat,enc=(),f=14,r=44,ri=32):
    """rend la carte (BGR) et son masque, au double de la taille ; enc : (cote, largeur, hauteur) des encoches"""
    k=2;W2,H2=w*k,h*k;M=rr(W2,H2,r*k)
    fen=np.zeros((H2,W2),np.uint8);fen[f*k:-f*k,f*k:-f*k]=255
    for c,ew,eh in enc:
        if c=='bg':fen[H2-eh*k:,:ew*k]=0
        if c=='hd':fen[:eh*k,W2-ew*k:]=0
    fen=arrondi(fen,ri*k);fe=cv2.GaussianBlur(fen,(0,0),1.)/255.
    if mat=='nacre':
        B=np.array([24,24,24.],np.float32)*tex('mat-noir.webp',W2,H2);bd=np.zeros((H2,W2),np.uint8);bd[:]=M
        inn=cv2.erode(cv2.copyMakeBorder(M,2,2,2,2,cv2.BORDER_CONSTANT),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*(f-4)*k+1,)*2))[2:-2,2:-2];ri_=np.clip((M.astype(np.float32)-cv2.GaussianBlur(inn,(0,0),1.))/255,0,1)[...,None];B=B*(1-ri_)+nacre(W2,H2)*ri_
    else:B=np.array(dict(creme=(223,235,241),noir=(24,24,24))[mat],np.float32)*tex('mat-creme.webp' if mat=='creme' else 'mat-noir.webp',W2,H2)
    im=cv2.resize(img,(W2,H2),interpolation=cv2.INTER_CUBIC) if img.shape[:2]!=(H2,W2) else img
    C=B*(1-fe[...,None])+im*fe[...,None]
    d=cv2.GaussianBlur(fe.astype(np.float32),(0,0),2.);gx=cv2.Sobel(d,cv2.CV_32F,0,1)*(1-fe);C+=np.clip(gx,-1,1)[...,None]*-16      # arete du carton coupe
    e=cv2.GaussianBlur(M,(0,0),1.4).astype(np.float32)/255;C+=np.clip(cv2.Sobel(e,cv2.CV_32F,0,1),0,1)[...,None]*34            # filet de lumiere en haut
    return C,cv2.GaussianBlur(M,(0,0),.8).astype(np.float32)/255
def ecrit(C,s,n,z,w,tr,x,y,c,o=1.):
    a,b=mot(s,n,z,w,tr);h,l=a.shape;x-=20;y-=b;r=C[y:y+h,x:x+l];a=a[:r.shape[0],:r.shape[1],None]*o;r[:]=r*(1-a)+np.array(c,np.float32)*a
def pose_carte(D,C,M,cx,cy,w,rot,omb=.42,devant=None):
    s=w/C.shape[1];h,l=M.shape;A_=cv2.getRotationMatrix2D((l/2,h/2),rot,s);A_[0,2]+=cx-l/2;A_[1,2]+=cy-h/2
    if s<.7:k=cv2.GaussianBlur;C=k(C,(0,0),.42/s);M=k(M,(0,0),.42/s)
    z=cv2.warpAffine(C,A_,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);m=cv2.warpAffine(M,A_,(W,H),flags=cv2.INTER_LINEAR)
    g=lambda dx,dy,b:cv2.GaussianBlur(cv2.warpAffine(m,np.float32([[1,0,dx],[0,1,dy]]),(W,H)),(0,0),b)
    D*=(1-omb*.75*g(4,22,24)[...,None])*(1-omb*.55*g(1,4,4)[...,None]);D[:]=D*(1-m[...,None])+z*m[...,None];return A_
def lumiere(D,a=.10):
    yy,xx=np.mgrid[:H,:W].astype(np.float32);D*=(1+a-2*a*np.clip((xx/W*.45+yy/H*.75),0,1))[...,None]
def ouverture():
    D=np.array([27,27,27.],np.float32)*tex('mat-noir.webp',W,H);lumiere(D,.10)
    z=geant('photos',1010);met(D,'photos','bricolage',z,800,-.032,34,672,CR)
    italique(D,['Votre prochaine affiche','est déjà dans vos'],84,56,236,CR)
    w,h=820,1130;cx,cy=560,1225;rot=-2.2;k=2
    c=(0,0,0);ph=np.zeros((h*k,w*k,3),np.float32);s=1.13*k;ox,oy=755,1110                      # la photo dans la fenetre, puis les mains par-dessus le lisere
    T=np.float32([[PK*s,0,(PXY[0]-ox)*s+w*k*.60],[0,PK*s,(PXY[1]-oy)*s+h*k*.22]]);ph=cv2.warpAffine(PHOTO,T,(w*k,h*k),flags=cv2.INTER_CUBIC)
    C,M=carte(ph,w,h,'nacre',[('bg',430,150)]);ecrit(C,'Photographie','bricolage',100,800,-.04,56,h*k-150,CR);ecrit(C,'Concerts et festivals','urbanist-i',58,450,-.01,58,h*k-72,CR,.8)
    A_=pose_carte(D,C,M,cx,cy,w,rot)
    A3=np.vstack([A_,[0,0,1]])@np.vstack([T,[0,0,1]]);F_=cv2.warpAffine(PHOTO,np.float32(A3[:2]),(W,H),flags=cv2.INTER_CUBIC)
    g=cv2.GaussianBlur(F_.max(2),(0,0),1.6);m=(np.clip((g-26)/26,0,1)*255).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(21,21)));m=cv2.GaussianBlur(m,(0,0),1.2).astype(np.float32)/255
    m[770:]=0;m[:,:400]=0;m=m[...,None];o=cv2.GaussianBlur(cv2.warpAffine(m[...,0],np.float32([[1,0,8],[0,1,16]]),(W,H)),(0,0),12)[...,None]
    q=np.ones((H,W,1),np.float32);q[700:]=0;D*=1-.40*o*q;D[:]=D*(1-m)+F_*m
    return D
def affiche(n,sans=None):return A[n]['pl']
def saison():
    D=np.array([214,226,233.],np.float32)*tex('mat-creme.webp',W,H);lumiere(D,.025)
    z=geant('soirée',1010);met(D,'soirée','bricolage',z,800,-.032,34,655,SOMBRE);italique(D,['et le fil rouge','de chaque'],84,56,236,SOMBRE)
    k=2
    def aff(n,mat,cx,cy,w,rot):
        im=A[n]['pl'];h=int(w*4/3);f=14 if mat!='nacre' else 14;C,M=carte(cv2.resize(im,(w*k,h*k),interpolation=cv2.INTER_CUBIC),w,h,mat,f=f,r=34,ri=24);pose_carte(D,C,M,cx,cy,w,rot,.36)
    aff('eclair','creme',300,1010,560,-6.5);aff('averse','creme',800,1080,560,5.)
    w,h=600,800;s=.80*k;T=np.float32([[PK*s,0,(PXY[0]-745)*s+w*k*.5],[0,PK*s,(PXY[1]-1000)*s+h*k*.45]]);ph=cv2.warpAffine(PHOTO,T,(w*k,h*k),flags=cv2.INTER_CUBIC)
    C,M=carte(ph,w,h,'nacre',[('bg',330,118)],r=34,ri=24);ecrit(C,'Photographie','bricolage',76,800,-.04,48,h*k-116,CR);ecrit(C,'Concerts et festivals','urbanist-i',44,450,-.01,50,h*k-56,CR,.8)
    pose_carte(D,C,M,545,1360,w,-1.4,.45);return D
if __name__=='__main__':
    L=[np.clip(x,0,255).astype(np.uint8) for x in (ouverture(),saison())];b=np.full((H,60,3),255,np.uint8);cv2.imwrite('/tmp/w/essai.png',np.hstack([L[0],b,L[1]]));cv2.imwrite('/tmp/w/zo.png',L[0][300:1000,300:1080])
