import numpy as np,cv2
from playwright.sync_api import sync_playwright
P='file:///home/claude/site/projets/'
S={'p1':('file:///home/claude/bilan/v3/a_danakil.jpg','60% 50%',1.12,'#171413'),'p2':(P+'atrium/img/couv.webp','50% 45%',1.0,'#171413'),
'p3':(P+'la-soute/img/soute-7.webp','50% 50%',1.0,'#171413'),'p4':(P+'flouz/img/objectifs.webp','50% 45%',1.0,'#171413'),'p5':('file:///home/claude/fill/assets/fill.svg','50% 50%',.72,'#171413')}
O='/home/claude/bilan/v6/t7/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=b.new_page(viewport={'width':626,'height':978},device_scale_factor=2)
    for k,(f,pos,z,c) in S.items():
        fit='contain' if k=='p5' else 'cover'
        for m in (0,1):
            im='' if m else f'<img src="{f}" style="width:100%;height:100%;object-fit:{fit};object-position:{pos};transform:scale({z});transform-origin:{pos}">'
            bg='#0f0' if m else ('#E4DAFF' if k=='p5' else '#222')
            open('/home/claude/profil/c.html','w').write(f'<body style="margin:0;background:{"#000" if m else c}"><div style="position:absolute;inset:18px;border-radius:30px;overflow:hidden;background:{bg}">{im}</div>')
            pg.goto('file:///home/claude/profil/c.html');pg.wait_for_timeout(400);pg.screenshot(path=O+k+('_m' if m else '')+'.png')
    b.close()
cv2.imwrite('/tmp/p.jpg',np.hstack([cv2.resize(cv2.imread(O+k+'.png'),(313,489),interpolation=3) for k in S]))
# monogramme
import subprocess
W=1600
svg=lambda inner:f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{W}" viewBox="0 0 200 200"><rect width="200" height="200" fill="#000"/><g transform="translate(100 100) scale(.66) translate(-150 -150.1)">{inner}</g></svg>'
pol='<polygon fill="#fff" points="179.42 76.92 179.42 158.43 136.95 158.43 136.95 174.56 179.42 174.56 179.42 223.32 120.58 223.32 120.58 207.07 163.05 207.07 163.05 190.93 120.58 190.93 120.58 142.05 163.05 142.05 163.05 125.92 120.7 125.92 120.58 109.55 163.05 109.55 163.05 93.3 120.58 93.3 120.58 76.92 179.42 76.92"/>'
ct='<rect x="103.67" y="60" width="92.65" height="179.98" fill="none" stroke="#fff" stroke-width="2.6"/>'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=b.new_page(viewport={'width':W,'height':W})
    pg.set_content('<body style="margin:0">'+svg(pol+ct));pg.screenshot(path='/home/claude/profil/mono.png');b.close()
m=cv2.imread('/home/claude/profil/mono.png',0)
d=cv2.distanceTransform((m>127).astype(np.uint8),cv2.DIST_L2,5);h=np.minimum(d,16)/16;h=cv2.GaussianBlur(h.astype(np.float32),(0,0),1.6)
cv2.imwrite('/home/claude/profil/mono_h.png',(h*65535).astype(np.uint16))
