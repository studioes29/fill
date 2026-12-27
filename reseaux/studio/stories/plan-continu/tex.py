import cv2,numpy as np,asyncio,json
from rec import fr,warp
from playwright.async_api import async_playwright
M2='/home/claude/m2/';PR='/home/claude/repos/site/projets/la-soute/'
# --- corail et bracelets
a=fr(24.84);b=fr(25.0);co=a[:1524].copy()
m=np.zeros(co.shape[:2],np.uint8);d=np.abs(co.astype(int)-cv2.GaussianBlur(co,(0,0),1)).max(2)
hsv=cv2.cvtColor(co,cv2.COLOR_BGR2HSV);bad=((hsv[...,1]<120)|((hsv[...,0]>14)&(hsv[...,0]<174)))
m[70:640,740:]=(bad[70:640,740:]*255);y0=np.zeros_like(m);cv2.fillPoly(y0,[np.int32([(780,250),(1080,-20),(1080,215),(880,290),(815,320)])],255);m[y0>0]=0
m=cv2.dilate(m,np.ones((45,45)));m[y0>0]=0
s=cv2.resize(co,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA);ms=cv2.resize(m,(s.shape[1],s.shape[0]),interpolation=cv2.INTER_NEAREST);z=cv2.inpaint(s,ms,5,cv2.INPAINT_TELEA);z=cv2.GaussianBlur(z,(0,0),4);z=cv2.resize(z,(co.shape[1],co.shape[0]),interpolation=cv2.INTER_CUBIC);al=cv2.GaussianBlur(m,(0,0),7)[...,None]/255.
g=co.astype(np.float32)-cv2.GaussianBlur(co,(0,0),3).astype(np.float32);gr=np.roll(g[700:1300,100:700],0);gr=np.tile(gr,(3,2,1))[:1524,:1080]
co=np.clip(co*(1-al)+(z+gr*.8)*al,0,255).astype(np.uint8)
if co[2].mean()and True:co[:14]=co[14:28][::-1]
cv2.imwrite('t/corail.png',co)
# --- billets, dans le repere de l'image de reference
B={'bi_keza':(fr(25.4),[(347,222),(1133,446),(1037,732),(251,508)],817,302),'bi_orch':(fr(25.45),[(-7,667),(775,500),(849,798),(38,979)],800,307),'bi_petit':(fr(26.4),[(175,849),(1004,917),(984,1241),(138,1171)],832,324)}
for n,(x,q,w,h) in B.items():cv2.imwrite(f't/{n}.png',warp(x,q,w,h))
cv2.imwrite('a.jpg',np.vstack([np.hstack([cv2.resize(co,(540,762))]+[cv2.copyMakeBorder(cv2.resize(cv2.imread(f't/{n}.png'),(500,190)),0,572,0,0,cv2.BORDER_CONSTANT) for n in B])]))
# --- logo decoupe
l=cv2.imread(PR+'img/logo.webp',-1)[...,3];l=cv2.resize(l,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC)
json.dump(dict(W=l.shape[1],H=l.shape[0]),open('t/logo.json','w'))
cv2.imwrite('t/l_g.png',l[:,:2*494]);cv2.imwrite('t/l_d.png',l[:,2*773:])
# --- photos
r=lambda n:cv2.imread(M2+f'a/ph/{n}.jpg')
def cov(x,w,h,px=.5,py=.5):
    k=max(w/x.shape[1],h/x.shape[0]);x=cv2.resize(x,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC);X=int((x.shape[1]-w)*px);Y=int((x.shape[0]-h)*py);return x[Y:Y+h,X:X+w]
cv2.imwrite('t/ph1.png',cov(r('r16'),1240,2180));cv2.imwrite('t/ph3.png',cov(r('r08'),1240,2180))
x=fr(31.4);k=x[:1520];cv2.imwrite('ref/couple.png',k)
bd=cv2.imread(PR+'img/tel-concert.webp');cv2.imwrite('ref/bd.png',bd)
# totem : l'image de rue, deux fois plus fine
cv2.imwrite('t/totem.png',fr(13.2))
# livre
c=cv2.VideoCapture(PR+'mo/pages.mp4');c.set(1,45);cv2.imwrite('ref/livre.png',c.read()[1])
