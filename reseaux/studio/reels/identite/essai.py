# Essai : deux ecrans dans la lumiere et les matieres des stories. Carte seulement pour la photo ; les affiches restent des feuilles.
import os,sys,re;os.environ['MOT']='r10.so';sys.path[:0]=['/home/claude/v7',os.path.dirname(os.path.abspath(__file__)),os.path.dirname(os.path.abspath(__file__))+'/../photo-affiche']
import cv2,numpy as np
from base8 import *
from carte import carte,ICI
from PIL import Image,ImageDraw,ImageFont
P2=ICI+'../photo-affiche/'
os.environ.setdefault('PHOTOS','/home/claude/site/p/')
CW=6.2*8.3/5;KC=CW/313;CH=489*KC           # le lisere du moteur (.165) vaut exactement 5/313 de la carte
# ---------- la photo agrandie
def photo4():
    x=cv2.imread('/home/claude/site/p/pub-festidreuz-7.jpg');y=cv2.resize(x,None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC).astype(np.float32)
    for n,a in(('a1',0),('a2',400)):
        s=cv2.imread(f'/tmp/w/{n}.png').astype(np.float32);h,w=s.shape[:2];m=np.zeros((h,w),np.float32);m[:-24,(24 if a else 0):(-24 if not a else w)]=1;m=cv2.GaussianBlur(m,(0,0),8)[...,None]*.86;r=y[:h,a*4:a*4+w];r[:]=r*(1-m)+s*m
    return y
Y=photo4();H4,W4=Y.shape[:2];sx,sy=np.meshgrid(np.arange(W4)/4.,np.arange(H4)/4.)
# ---------- detourage physique : le fond de la photo est noir, donc opacite = lumiere du bord / lumiere de la peau juste a cote
lu=Y.max(2);X0=398.;LS=290.;Y0=122.;HS=LS*479/303
sel=np.zeros((H4,W4),np.uint8);cv2.fillPoly(sel,[np.int32(np.array([(425,60),(560,60),(605,85),(660,130),(664,340),(688,372),(688,420),(404,420),(412,330),(427,275),(436,252),(443,232)])*4)],255);sel=cv2.GaussianBlur(sel,(0,0),4)/255.          # les bras et la main baguee ; ni la lampe ni le telephone
net=cv2.GaussianBlur(lu,(0,0),1.2);coeur=((net>70)&(sel>.5)).astype(np.uint8);coeur=cv2.morphologyEx(coeur,cv2.MORPH_OPEN,np.ones((5,5)));coeur=cv2.erode(coeur,np.ones((7,7)))
def etend(im,m,s=9):         # couleur de la peau prolongee vers l'exterieur
    w=cv2.GaussianBlur(m.astype(np.float32),(0,0),s)+1e-4;return cv2.GaussianBlur(im*m[...,None],(0,0),s)/w[...,None],w
Fe,we=etend(Y,coeur);al=np.clip(net/np.maximum(Fe.max(2)*.80,40),0,1);al=np.where(coeur>0,1,al*np.clip(we*40-.4,0,1));tr_=cv2.morphologyEx((al>.5).astype(np.uint8),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(27,27)));al=np.maximum(al,cv2.GaussianBlur(cv2.erode(tr_,np.ones((5,5))).astype(np.float32),(0,0),1.5));al=al*sel
peau=np.where((al>.98)[...,None],Y,Y*al[...,None]+Fe*(1-al[...,None]))
lim=np.interp(sx[0],(0,372,380,470,500,560,640,675,700,825),(372,372,372,352,352,362,398,398,352,330))[None];om=np.clip((lim-sy)/38+.5,0,1);om=om*om*(3-2*om);fl=cv2.GaussianBlur(Y,(0,0),76)*(.20*np.clip((760-sy)/330,0,1))[...,None]
plaque=Y*om[...,None]+fl*(1-om[...,None]);dil=np.clip(cv2.GaussianBlur(cv2.dilate(al.astype(np.float32),np.ones((17,17))),(0,0),3)*1.2,0,1);lampe=((sx>408)&(sx<480)&(sy>225)&(sy<275)).astype(np.float32);plaque=plaque*(1-np.maximum(dil,cv2.GaussianBlur(lampe,(0,0),12))[...,None])+fl*dil[...,None]
al=(al*om).astype(np.float32)          # plus bas, la salle est dans l'ombre : les bras s'y fondent
# ---------- cadrage dans la fenetre (303 x 479)
fen=cv2.warpAffine(plaque,np.float32([[1,0,-X0*4],[0,1,-Y0*4]]),(int(LS*4),int(HS*4)),flags=cv2.INTER_LINEAR);cv2.imwrite(ICI+'_f.png',np.clip(fen,0,255).astype(np.uint8))
st('photo',carte('_f.png','Photographie','Concerts et festivals,<br>sur le vif.'));os.remove(ICI+'_f.png')
u=303*KC/LS                   # unites du monde par pixel de la photo d'origine
A0,B0,A1,B1=395,50,700,430;st('mains',np.clip(peau[B0*4:B1*4,A0*4:A1*4],0,255).astype(np.uint8));ma('mains',(al[B0*4:B1*4,A0*4:A1*4]*255).astype(np.uint8))
cv2.imwrite('/tmp/w/al.jpg',np.hstack([cv2.resize(x,None,fx=.6,fy=.6) for x in(np.repeat(al[B0*4:B1*4,A0*4:A1*4,None]*255,3,2),peau[B0*4:B1*4,A0*4:A1*4],plaque[B0*4:B1*4,A0*4:A1*4])]))
# ---------- le sol imprime
def fnt(n,z,w):f=ImageFont.truetype(P2+n+'.ttf',z);f.set_variation_by_axes([96,w] if n=='bricolage' else [w]);return f
def ligne(im,s,n,z,w,tr,x,y,c):
    f=fnt(n,z,w);X=x
    for a,b in zip(s,s[1:]+' '):
        g=Image.new('L',im.size,0);ImageDraw.Draw(g).text((X,y),a,font=f,fill=255,anchor='ls');im.paste(c,(0,0),g);X+=f.getlength(a+b)-f.getlength(b)+tr*z
    return X-tr*z-x
TABH=(0xE6,0xD3,0xB8);ENC=(24,22,21)
SW,SH=30.,46.;E=90             # sol : pixels par unite
def sol(n,vw,mot,petit,ybase,larg,yp):
    """vw : largeur vue ; textes places en pixels de l'ecran 1080 x 1920 (camera de face)"""
    k=vw/1080*E;im=Image.new('RGB',(int(SW*E),int(SH*E)),TABH);cx,cy=SW*E/2,SH*E/2;px=lambda x:cx+(x-540)*k;py=lambda y:cy+(y-960)*k
    t=Image.new('RGB',(8,8));z=400;w=ligne(t,mot,'bricolage',z,800,-.045,0,0,ENC);z=int(z*larg*k/w);ligne(im,mot,'bricolage',z,800,-.045,px(540-larg/2)-z*.045,py(ybase),ENC)
    for i,s in enumerate(petit):ligne(im,s,'urbanist-i',int(86*k),350,-.02,px(58),py(yp+i*88),ENC)
    st(n,np.array(im)[...,::-1])
def feuille(V,n,x,y,z,w,a,rx=0,ry=0):V.append(box((x,y,z),w,w*4/3,.03,n,R=rot(a,rx,ry),r=.0,tr=lin('#EFE8DA'),gl=.45,gr=.35,cb=(.012,.010)))
import base8 as b8_
_l=b8_.lum;b8_.lum=lambda q:_l([q[0],q[1],23.6,*q[3:]])            # la lumiere de la table, quelle que soit la distance de la camera
def rendre(V,q,n=26,wd=1080):
    ZC[0]=.1;LK[:]=[1.,.40,1.,1.];L.set_holo(-3.,.10);return dev(image(lambda t:V,lambda t:q,0.,wd,wd*16//9,n,0.,it=4))
if __name__=='__main__':
    n=int(sys.argv[1]) if len(sys.argv)>1 else 26
    vw=14.6;s=vw/1080;sol('sol1',vw,'photos',['Votre prochaine affiche','est déjà dans vos'],640,1000,232)
    a=-2.4;Rz=rot(a);C0=np.array([.12,-(1235-960)*s,.03]);V=[box((0,0,-.06),SW,SH,.08,'sol1',r=0,tr=lin('#E6D3B8'),gl=.2,gr=.5)]
    V.append(box(tuple(C0),CW,CH,.10,'photo',R=Rz,r=22*KC,gl=1.1,foil=20))
    # la feuille des mains : le bas touche la carte, le haut se souleve
    wx=lambda X:(X-X0-LS/2)*u;wy=lambda Y_:(Y0+HS/2-Y_)*u;mw,mh=(A1-A0)*u,(B1-B0)*u;th=6.5;Rm=Rz@rot(0,th);pivot=np.array([wx((A0+A1)/2),wy(B1),.125]);c=C0+Rz@pivot+Rm@np.array([0,mh/2,0]);V.append(box(tuple(c),mw,mh,.004,'mains',R=Rm,r=0,gl=.35,gr=0,mk='mains'))
    i1=rendre(V,[0,0,vw,0,0,0],n)
    for m in('eclair','averse','spirale'):st(m,cv2.imread(P2+f't/{m}.jpg'))
    vw=15.4;s=vw/1080;sol('sol2',vw,'soirée',['et le fil rouge','de chaque'],655,1000,232);V=[box((0,0,-.06),SW,SH,.08,'sol2',r=0,tr=lin('#E6D3B8'),gl=.2,gr=.5)]
    feuille(V,'eclair',-2.95,-(1010-960)*s,.03,8.3,3.2);feuille(V,'averse',2.35,-(1215-960)*s,.075,8.6,-2.6)
    i2=rendre(V,[0,0,vw,0,0,0],n)
    cv2.imwrite('/tmp/w/e1.png',i1);cv2.imwrite('/tmp/w/e2.png',i2);cv2.imwrite('/tmp/w/essai.jpg',cv2.resize(np.hstack([i1,np.full((1920,60,3),255,np.uint8),i2]),None,fx=.82,fy=.82,interpolation=3),[1,93])
