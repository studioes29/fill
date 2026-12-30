# Essai de composition : un mot geant derriere l'objet, le reste en petit italique (reglages repris de studioes.fr)
from reel import *
from reel import _w
def fnt(n,z,w):
    f=ImageFont.truetype(ICI+n+'.ttf',z);f.set_variation_by_axes([96,w] if n=='bricolage' else [w]);return f
def mot(s,n,z,w,tr):
    """texte serre, avec crenage ; rend un masque et la position de la ligne de base"""
    f=fnt(n,z,w);x=0;X=[]
    for a,b in zip(s,s[1:]+' '):X.append(x);x+=f.getlength(a+b)-f.getlength(b)+tr*z
    im=Image.new('L',(int(x-tr*z)+60,int(z*1.6)),0);d=ImageDraw.Draw(im)
    for a,q in zip(s,X):
        g=Image.new('L',im.size,0);ImageDraw.Draw(g).text((20+q,int(z*1.15)),a,font=f,fill=255,anchor='ls');im=Image.fromarray(np.maximum(np.array(im),np.array(g)))
    return np.array(im).astype(np.float32)/255,int(z*1.15)
def met(D,s,n,z,w,tr,x,y,c,m=None):
    a,b=mot(s,n,z,w,tr);h,l=a.shape;x-=20;y-=b;x0,y0=max(x,0),max(y,0);x1,y1=min(x+l,W),min(y+h,H);a=a[y0-y:y1-y,x0-x:x1-x,None]
    if m is not None:a=a*(1-m[y0:y1,x0:x1])
    r=D[y0:y1,x0:x1];r[:]=r*(1-a)+np.array(c,np.float32)*a;return l-60
def geant(s,L):
    z=200;l=mot(s,'bricolage',z,800,-.032)[0].shape[1]-60;return int(z*L/l)
def italique(D,L,z,x,y,c,m=None):
    for i,s in enumerate(L):met(D,s,'urbanist-i',z,350,-.025,x,int(y+i*z*1.02),c,m)
def ouverture():
    D=np.zeros((H,W,3),np.float32);c=(560,1105,1.17);pose(D,PHOTO,PXY[0],PXY[1],PK,c)
    g=cv2.GaussianBlur(D.max(2),(0,0),2);m=np.clip((g-26)/30,0,1).astype(np.uint8);m=(np.clip((g-24)/26,0,1)*255).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25)));m=(cv2.GaussianBlur(m,(0,0),1.2)/255.)[...,None].astype(np.float32)
    z=geant('photos',992);met(D,'photos','bricolage',z,800,-.032,42,720,CR,m)
    italique(D,['Votre prochaine affiche','est déjà dans vos'],92,56,272,CR);return D
def saison(n,L,g,base):
    D=np.zeros((H,W,3),np.float32)+SOL;z=geant(g,992);met(D,g,'bricolage',z,800,-.032,42,base,SOMBRE)
    italique(D,L,92,56,272,SOMBRE);s=.80;c=(540,(960-(base-.085*z))/s,s);ombre(D,0,0,c);pose(D,A[n]['pl'],0,0,.9,c)
    return D
if __name__=='__main__':
    for d in A.values():                                 # un filet de papier autour des affiches : elles se detachent du mot noir
        for k in('pl','nu'):P=d[k];P[:16]=P[-16:]=(226,236,241);P[:,:16]=P[:,-16:]=(226,236,241)
    a=rendu(.6).astype(np.float32);L=[a,ouverture(),saison('averse',['et le fil rouge','de chaque'],'soirée',720)]
    L=[np.clip(x,0,255).astype(np.uint8) for x in L];b=np.full((H,60,3),255,np.uint8);cv2.imwrite('/tmp/w/essai.png',np.hstack([L[0],b,L[1],b,L[2]]))
    for i,x in enumerate(L):cv2.imwrite(f'/tmp/w/es{i}.png',x)
