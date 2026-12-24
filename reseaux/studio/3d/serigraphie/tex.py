import re,cv2,numpy as np,sys
from PIL import Image,ImageOps,ImageCms
import io
from playwright.sync_api import sync_playwright
src=open('/home/claude/bilan/v5/cards.py').read()
CSS=re.search(r"CSS='''(.*?)'''",src,re.S).group(1);FIT=re.search(r"FIT='''(.*?)'''",src,re.S).group(1)
CO='.lab b{letter-spacing:-.036em!important}.c.rare .in{background:#171413!important}body{margin:0!important}'
MA=CO+'.w{background:#0f0!important}.w>*{visibility:hidden}.in,.lab,.tab{background:#000!important;color:#000!important}.c{background:#000!important}.c.rare{background:#f00!important}'
# grand cadre 4:5 (2160 x 2700) decoupe dans la photo 11
im=Image.open('/mnt/user-data/uploads/Danakil/©Ewen Soupault-DA-11.jpg');p=im.info.get('icc_profile');im=ImageOps.exif_transpose(im).convert('RGB')
if p: im=ImageCms.profileToProfile(im,ImageCms.ImageCmsProfile(io.BytesIO(p)),ImageCms.createProfile('sRGB'))
W,H=im.size;OY=int(sys.argv[1]) if len(sys.argv)>1 else 60;h=W*5//4
fr=im.crop((0,OY,W,OY+h)).resize((2160,2700),Image.LANCZOS);fr.save('cadre.png')
CWp,CX,CY=640,540,675;CHp=CWp*489/313
def card(k,title,sub,tab):
    f=(CX-CWp/2,CY-CHp/2);i=5*CWp/313
    html=f'<!doctype html><meta charset=utf-8><style>{CSS}</style><div class="c rare" style="--w:{CWp}"><div class="in"><div class="w"><img src="cadre.png" style="position:absolute;width:1080px;height:1350px;max-width:none;left:{-(f[0]+i)}px;top:{-(f[1]+i)}px;object-fit:fill"></div><div class="tab">{tab}</div><div class="lab" style="--t:46"><b>{title}</b><span>{sub}</span></div></div></div>{FIT}'
    open('c.html','w').write(html)
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page(device_scale_factor=2,viewport={'width':CWp,'height':round(CHp)});g.goto('file:///home/claude/dk/c.html');g.wait_for_selector('body[data-ok]');g.wait_for_timeout(500)
        r=lambda:cv2.imdecode(np.frombuffer(g.screenshot(omit_background=True),np.uint8),-1).astype(np.float32)
        g.add_style_tag(content=CO);g.wait_for_timeout(80);c=r();g.add_style_tag(content=MA);g.wait_for_timeout(80);m=r();b.close()
    a=c[...,3:]/255;cv2.imwrite(f't7/{k}.png',c[...,:3]*a+np.array((19,20,23))*(1-a));cv2.imwrite(f't7/{k}_m.png',m[...,:3]*a+np.array([0,0,255.])*(1-a))
import os;os.makedirs('t7',exist_ok=True)
card('h10','Danakil','23&nbsp;h&nbsp;50, aux Petites Folies','Concert')
