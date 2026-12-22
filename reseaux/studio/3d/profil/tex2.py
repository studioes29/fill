import cv2,numpy as np
from playwright.sync_api import sync_playwright
S='/home/claude/site/';O='/home/claude/bilan/v6/t7/';F='file://'
def rect(p,q,w,h,o):
    i=cv2.imread(p);M=cv2.getPerspectiveTransform(np.float32(q),np.float32([[0,0],[w,0],[w,h],[0,h]]));cv2.imwrite(o,cv2.warpPerspective(i,M,(w,h),flags=cv2.INTER_CUBIC))
rect(S+'p/atrium-5.jpg',[[203,500],[907,312],[922,1166],[190,1306]],1100,1450,'/home/claude/profil/atrium.png')
rect(S+'projets/flouz/img/tableau.webp',[[290,208],[909,172],[975,1482],[402,1526]],900,1950,'/home/claude/profil/flouz.png')
ag=cv2.imread(S+'projets/la-soute/img/d-agenda.webp');y0,x0=430,100
row=ag[y0+6:y0+90].copy();jn=ag[y0+50,x0+110].copy();row[:,x0+184:x0+278]=jn;row[:,x0+192:1500]=row[:,x0+279:1500+87].copy();row[:,1500:]=jn;ag[y0+6:y0+90]=row;ag[392:437,x0+175:x0+300]=jn
pass
P={}
P['hb1']=(626,978,'<div class=w style="inset:15px;border-radius:32px"><img src="%s" style="object-position:58%% 50%%;transform:scale(1.18);transform-origin:58%% 52%%"></div>'%(F+'/home/claude/bilan/v3/a_danakil.jpg'),'nacre')
P['b2']=(700,923,'<div class=w style="inset:0"><img src="%s"></div>'%(F+'/home/claude/profil/atrium.png'),'gloss')
P['b3']=(1000,800,'<div style="position:absolute;inset:0;background:#171413"><i style="left:34px"></i><i style="left:72px"></i><i style="left:110px"></i></div><div class=w style="inset:84px 12px 12px 12px;border-radius:0 0 34px 34px;background:#FFE45E"><img src="%s" style="object-position:0 0;transform:scale(1.42);transform-origin:0 0"></div>'%(F+'/home/claude/profil/agenda.png'),'gloss')
P['b4']=(620,1290,'<div class=w style="inset:20px;border-radius:78px"><img src="%s" style="object-position:0 0"></div>'%(F+'/home/claude/profil/flouz.png'),'gloss')
css='<style>body{margin:0;background:%s}.w{position:absolute;overflow:hidden}img{display:block;width:100%%;height:100%%;object-fit:cover}i{position:absolute;top:30px;width:24px;height:24px;border-radius:50%%;background:#F0EEE9}</style>'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=b.new_page(device_scale_factor=2)
    for k,(w,h,body,m) in P.items():
        pg.set_viewport_size({'width':w,'height':h})
        for mask in (0,1):
            bg='#171413' if not mask else ('#f00' if m=='nacre' else '#000')
            x=css%bg+body
            if mask: x+='<style>.w{background:#0f0!important}.w img,i{display:none}div:not(.w){background:#000!important}</style>'
            open('/home/claude/profil/c.html','w').write(x);pg.goto(F+'/home/claude/profil/c.html');pg.wait_for_timeout(400);pg.screenshot(path=O+k+('_m' if mask else '')+'.png')
    b.close()
cv2.imwrite('/tmp/p.jpg',np.hstack([cv2.resize(cv2.imread(O+k+'.png'),None,fx=520/(2*P[k][1]),fy=520/(2*P[k][1]),interpolation=3) for k in P]))
