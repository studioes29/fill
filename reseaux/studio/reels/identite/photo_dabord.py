# La photo d'abord : vraies photos plein ecran, sans agrandissement par calcul ; un mot pris dans la profondeur de l'image
import cv2,numpy as np,os
from PIL import Image,ImageDraw,ImageFont
ICI=os.path.dirname(os.path.abspath(__file__))+'/';P2=ICI+'../photo-affiche/';W,H=1080,1920;rg=np.random.default_rng(4)
CR=np.array([221,236,243.])
def fnt(n,z,w):f=ImageFont.truetype(P2+n+'.ttf',z);f.set_variation_by_axes([96,w] if n=='bricolage' else [w]);return f
def ligne(s,n,z,w,tr,x,y,k=2):
    im=Image.new('L',(W*k,H*k),0);d=ImageDraw.Draw(im);f=fnt(n,z*k,w);X=x*k;m=np.zeros((H*k,W*k),np.uint8)
    for a,b in zip(s,s[1:]+' '):
        g=Image.new('L',(W*k,H*k),0);ImageDraw.Draw(g).text((X,y*k),a,font=f,fill=255,anchor='ls');m=np.maximum(m,np.array(g));X+=f.getlength(a+b)-f.getlength(b)+tr*z*k
    return cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255,(X-tr*z*k)/k-x
def mot(s,larg,x,y,tr=-.045):
    # larg et x = encre reelle : le mot tombe exactement sur les deux marges
    e=np.where(ligne(s,'bricolage',200,800,tr,60,400)[0].max(0)>.5)[0];k=larg/(e[-1]-e[0]+1);return ligne(s,'bricolage',int(200*k),800,tr,x-(e[0]-60)*k,y)[0]
def grain(a):g=cv2.GaussianBlur(rg.normal(0,1,(H,W,1)).astype(np.float32),(0,0),.75)[...,None];return g/g.std()*a
def pose(D,m,c):m=m[...,None] if m.ndim==2 else m;return D*(1-m)+np.array(c)*m
def couverture():
    x=cv2.imread('/home/claude/site/p/pub-festidreuz-7.jpg').astype(np.float32);S=1.5;X0,Y0=105,-262
    D=cv2.warpAffine(x,np.float32([[S,0,-X0*S],[0,S,-Y0*S]]),(W,H),flags=cv2.INTER_LANCZOS4,borderValue=(0,0,0));D=np.clip(D+.35*(D-cv2.GaussianBlur(D,(0,0),1.6)),0,255)
    # ce qui est devant le mot : le fond de la photo est noir, l'opacite d'un bord est sa lumiere divisee par celle de la peau voisine
    l=cv2.GaussianBlur(D.max(2),(0,0),.8);co=(l>62).astype(np.uint8);co=cv2.erode(cv2.morphologyEx(co,cv2.MORPH_OPEN,np.ones((3,3))),np.ones((3,3))).astype(np.float32)
    w=cv2.GaussianBlur(co,(0,0),4)+1e-4;F=cv2.GaussianBlur(D*co[...,None],(0,0),4)/w[...,None];a=np.clip(l/np.maximum(F.max(2)*.82,36),0,1)*np.clip(w*30-.3,0,1);a=np.maximum(a,co)
    b=cv2.morphologyEx((a>.5).astype(np.uint8),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7))).astype(np.float32);a=np.maximum(a,cv2.GaussianBlur(cv2.erode(b,np.ones((3,3))),(0,0),.8))
    a=np.maximum(a,np.clip((np.arange(H)[:,None]-790)/40,0,1)).astype(np.float32)[...,None];Fe=np.where(a>.985,D,np.minimum(D+F*(1-a),255))
    m=mot('photos',964,58,690)[...,None];mp=m*(1-a);R=D*(1-mp)+CR*mp;bord=(m>.5)*((a>.02)&(a<.985));R=np.where(bord,F*a+CR*(1-a),R)
    ital=np.maximum(ligne('Votre prochaine affiche','urbanist-i',80,400,-.02,58,304)[0],ligne('est déjà dans vos','urbanist-i',80,400,-.02,58,388)[0]);R=pose(R,ital,CR)
    return R+grain(3.2)
def mur():
    x=cv2.imread('/home/claude/fill/img/ma-mur2.jpg').astype(np.float32);x=cv2.rotate(x,cv2.ROTATE_90_CLOCKWISE);s=H/x.shape[0];x=cv2.resize(x,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);o=(x.shape[1]-W)//2;D=x[:,o:o+W] if o>=0 else cv2.resize(x,(W,H))
    g=D.mean(2);t=g/cv2.GaussianBlur(g,(0,0),30);t=t[...,None];lum=(cv2.GaussianBlur(g,(0,0),30)/g.mean())[...,None];D=np.array([176,190,199.])*lum**1.4*t
    yy,xx=np.mgrid[:H,:W].astype(np.float32)
    m=np.maximum.reduce([mot('soirée',964,58,690),ligne('et le fil rouge','urbanist-i',80,400,-.02,58,304)[0],ligne('de chaque','urbanist-i',80,400,-.02,58,388)[0]]);m=np.clip(m-.55*np.clip((t[...,0]-1.075)*9,0,1)*(m>.5),0,1)      # peinture : les pointes du crepi restent a nu
    D=pose(D,m,np.array([28,26,28.]))+m[...,None]*(t-1)*42
    def colle(D,n,cx,cy,w,a):
        im=cv2.imread(P2+f't/{n}.jpg').astype(np.float32);h=w*4/3;A=cv2.getRotationMatrix2D((600,800),a,w/1200);A[0,2]+=cx-600;A[1,2]+=cy-800
        im=cv2.GaussianBlur(im,(0,0),.42*1200/w);z=cv2.warpAffine(im,A,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);k=cv2.warpAffine(np.ones((1600,1200),np.float32),A,(W,H),flags=cv2.INTER_LINEAR)
        pl=cv2.GaussianBlur(rg.normal(0,1,(H,W)).astype(np.float32),(0,0),26);pl/=pl.std();pl=np.exp(-(pl/.10)**2);pl=cv2.GaussianBlur(pl,(0,0),2)*cv2.GaussianBlur((rg.random((H,W))>.5).astype(np.float32),(0,0),60)      # quelques plis de colle
        rel=1+(cv2.GaussianBlur(t[...,0],(0,0),1.6)-1)*.95+.05*(np.roll(pl,2,0)-np.roll(pl,-2,0));z=(z*.90+15)*lum**1.1*rel[...,None]
        o=cv2.GaussianBlur(cv2.warpAffine(k,np.float32([[1,0,3],[0,1,5]]),(W,H)),(0,0),3.2)[...,None];D=D*(1-.42*o);return D*(1-k[...,None])+z*k[...,None]
    D=colle(D,'eclair',344,1080,560,1.2);D=colle(D,'averse',736,1300,560,-1.);return D+grain(2.2)
if __name__=='__main__':
    L=[np.clip(f(),0,255).astype(np.uint8) for f in(couverture,mur)];cv2.imwrite('/tmp/w/c1.png',L[0]);cv2.imwrite('/tmp/w/c2.png',L[1]);b=np.full((H,60,3),255,np.uint8);cv2.imwrite('/tmp/w/essai.jpg',cv2.resize(np.hstack([L[0],b,L[1]]),None,fx=.85,fy=.85,interpolation=3),[1,93]);cv2.imwrite('/tmp/w/zo.png',np.hstack([L[0][330:950,60:1080],L[0][900:1520,60:1080]]));cv2.imwrite('/tmp/w/grille.jpg',np.hstack([L[0][240:1680],L[1][240:1680]])[::3,::3])
