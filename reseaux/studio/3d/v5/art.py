import numpy as np,cv2
from playwright.sync_api import sync_playwright
W,H=1080,1350;K=2
MX=66;u=102;g=54
dw=(W-2*MX-g)/2;dh=(H-2*MX-g)/2
def rects(c):
    a,b=dw,dh;v=(b-3*u)/2
    return {'2':[(0,0,a,u),(a-u,0,u,2*u+v),(0,u+v,a,u),(0,u+v,u,2*u+v),(0,b-u,a,u)],'0':[(0,0,a,u),(0,0,u,b),(a-u,0,u,b),(0,b-u,a,u)],'7':[(0,0,a,u),(a-u,0,u,b)]}[c]
m=np.zeros((H*4,W*4),np.uint8)
for i,c in enumerate('2027'):
    x=MX+(i%2)*(dw+g);y=MX+(i//2)*(dh+g)
    for a,b,p,q in rects(c): cv2.rectangle(m,(round((x+a)*4),round((y+b)*4)),(round((x+a+p)*4)-1,round((y+b+q)*4)-1),255,-1)
d=cv2.distanceTransform(cv2.copyMakeBorder(m,4,4,4,4,cv2.BORDER_CONSTANT),cv2.DIST_C,3)[4:-4,4:-4]/4
P=u/2/5.   # 5 filets concentriques
f=(d/P)%1.;line=np.clip((np.abs(f-.0)*P-0)*4,0,1)
ln=np.minimum(f,1-f)*P
engr=((ln<1.15)&(d>P*.5)&(d<u/2-1)).astype(np.float32)
fm=(m/255.)*(1-engr)
sz=(W*K,H*K)
foil=cv2.resize(fm.astype(np.float32),sz,interpolation=cv2.INTER_AREA)
# orientation : gradient de la distance
ds=cv2.resize(d.astype(np.float32),sz,interpolation=cv2.INTER_AREA)
gx=cv2.Sobel(ds,cv2.CV_32F,1,0,ksize=3);gy=cv2.Sobel(ds,cv2.CV_32F,0,1,ksize=3)
hor=(np.abs(gy)>np.abs(gx)).astype(np.float32)
idx=np.floor(ds/P)
yy,xx=np.mgrid[0:H*K,0:W*K].astype(np.float32)/K
sgn=np.where(hor>0,np.sign(gy),np.sign(gx))
ph=(xx*.62+yy*.78)/1350*300+idx*7+np.where(hor>0,46,0)+sgn*9
np.save('phase.npy',np.mod(ph,256).astype(np.uint8));np.save('foil.npy',(foil*255).astype(np.uint8))
tx=MX+dw+g;ty=MX+dh+g+u+44
html=f'''<meta charset=utf-8><style>@font-face{{font-family:B;font-weight:200 800;src:url(br.woff2)}}@font-face{{font-family:I;font-weight:100 900;src:url(it.woff2)}}
body{{margin:0;background:#000;color:#fff;width:{W}px;height:{H}px;position:relative}}div{{position:absolute;left:{tx-3}px}}</style>
<div style="top:{ty}px;font:800 61px/.96 B;letter-spacing:-.05em">Meilleurs<br>vœux</div>
<div style="left:{tx}px;bottom:{MX-6}px;font:400 31.5px/1.32 I;letter-spacing:-.01em">Merci de votre<br>confiance</div>'''
open('t.html','w').write(html)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=K);pg.goto('file:///home/claude/bilan/v5/t.html');pg.wait_for_timeout(600);pg.screenshot(path='t.png');b.close()
