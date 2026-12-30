# couverture du reel 2026 : memes chiffres, reduits et centres dans la zone 3:4 de la grille
import cv2,numpy as np
S=cv2.imread('/home/claude/r4/v_o/001.jpg').astype(np.float32)
l=S.mean(2);m=l[:1660]>75
ys=np.where(m.sum(1)>250)[0];xs=np.where(m.sum(0)>250)[0];x0,x1,y0,y1=xs[0],xs[-1]+1,ys[0],ys[-1]+1
print('chiffres',x0,x1,y0,y1)
W,H=1080,1920;Z0,Z1=240,1680                       # zone visible dans la grille
w,h=x1-x0,y1-y0;k=((Z1-Z0)-W)/(h-w);M=(W-w*k)/2;print('echelle',round(k,3),'marge',round(M,1))
# source utile : sans la signature du bas, prolongee par un halo qui s'eteint
bas=y1+26;A=S[:bas];P=420
bg=np.median(S[60:180,300:800].reshape(-1,3),0);print('fond',bg)
G=cv2.GaussianBlur(A,(0,0),5)
def halo(b,n,sig):                                  # b : bord (L,3)
    b=cv2.GaussianBlur(b[:,None],(1,0),0,sigmaX=.1,sigmaY=14)[:,0] if False else cv2.GaussianBlur(b[:,None],(1,121),18)[:,0]
    d=np.arange(1,n+1,dtype=np.float32);e=np.exp(-d/sig)
    return bg+(b-bg)[:,None]*e[None,:,None]
g=halo(G[:,3],P,75)[:,::-1];d=halo(G[:,-4],P,75);B=np.hstack([g,A,d])
b=halo(cv2.GaussianBlur(B,(0,0),5)[-4],700,75).transpose(1,0,2);t=halo(cv2.GaussianBlur(B,(0,0),5)[3],P,200).transpose(1,0,2)[::-1]
B=np.vstack([t,B,b])
# grain du fond d'origine, remis sur les parties prolongees
r=np.random.default_rng(4).normal(0,1,B.shape[:2]).astype(np.float32);sg=(S[60:180,300:800]-cv2.GaussianBlur(S,(0,0),2)[60:180,300:800]).std();mk=np.ones(B.shape[:2],np.float32);mk[P:P+bas,P:P+1080]=0
B+=r[...,None]*sg*mk[...,None]
# raccord fondu sur 24 px a l'interieur du bord
cx=P+(x0+x1)/2;cy=P+(y0+y1)/2
T=np.float32([[k,0,W/2-cx*k],[0,k,(Z0+Z1)/2-cy*k]])
s=cv2.GaussianBlur(B,(0,0),.35);O=cv2.warpAffine(s,T,(W,H),flags=cv2.INTER_AREA if False else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
O=np.clip(O,0,255).astype(np.uint8);cv2.imwrite('couverture-reel-2026.jpg',O,[1,96])
# apercu dans sa grille
c=cv2.imread('/mnt/user-data/uploads/5df69548-image.png');f=c.shape[1]/1185
X0,Y0,X1,Y1=0,round(1692*f),round(393*f),round(2215*f)
pin=c[Y0:Y1,X0:X1].copy();q=cv2.resize(O[Z0:Z1],(X1-X0,Y1-Y0),interpolation=cv2.INTER_AREA)
px,py=round(310*f),round(1705*f)-Y0;p=pin[py:py+round(65*f),px:px+round(70*f)];mm=(p.min(2)>232).astype(np.float32);mm=cv2.GaussianBlur(cv2.morphologyEx(mm,cv2.MORPH_OPEN,np.ones((3,3))),(0,0),.8)[...,None]
z=q[py:py+p.shape[0],px:px+p.shape[1]];z[:]=(z*(1-mm)+255*mm).astype(np.uint8)
av=c[round(1540*f):].copy();ap=c.copy();ap[Y0:Y1,X0:X1]=q;ap=ap[round(1540*f):]
cv2.imwrite('/tmp/cv/grille2.jpg',np.hstack([av,np.full((av.shape[0],40,3),255,np.uint8),ap]),[1,93]);cv2.imwrite('apercu-grille.jpg',ap,[1,94])
# controle : fond eclairci pour voir un raccord eventuel
cv2.imwrite('/tmp/cv/ctl.jpg',np.hstack([O,np.clip((O.astype(np.float32)-10)*4,0,255).astype(np.uint8)]))
