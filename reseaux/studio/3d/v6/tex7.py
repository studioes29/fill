import os,sys;os.chdir('../v5');sys.path.insert(0,'.')
import cards,cv2,numpy as np
from playwright.sync_api import sync_playwright
O='../v6/t7';os.makedirs(O,exist_ok=True)
CO='.c.rare .in{background:#171413!important}.holo,.sheen{display:none!important}body{margin:0!important}'
MA=CO+'.w{background:#0f0!important}.w>*{visibility:hidden}.in,.lab,.tab{background:#000!important;color:#000!important}.tab *{visibility:hidden}.c{background:#000!important}.c.rare{background:#f00!important}'
only=sys.argv[1:]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=b.new_page(device_scale_factor=2)
    for n,(w,h) in cards.C.items():
        if only and n not in only: continue
        open('c.html','w').write(h);pg.set_viewport_size({'width':w,'height':round(w*489/313)});pg.goto('file:///home/claude/bilan/v5/c.html');pg.wait_for_selector('body[data-ok]');pg.wait_for_timeout(120)
        pg.add_style_tag(content=CO);pg.wait_for_timeout(60);c=cv2.imdecode(np.frombuffer(pg.screenshot(omit_background=True),np.uint8),-1).astype(np.float32)
        pg.add_style_tag(content=MA);pg.wait_for_timeout(60);m=cv2.imdecode(np.frombuffer(pg.screenshot(omit_background=True),np.uint8),-1).astype(np.float32)
        a=c[...,3:]/255;e=(245,165,185) if n[0]=='f' or n=='h6' else (19,20,23)
        cv2.imwrite(f'{O}/{n}.png',c[...,:3]*a+np.array(e)*(1-a));mm=m[...,:3]
        if n[0]=='h' and n!='h6': mm=mm*a+np.array([0,0,255.])*(1-a)
        cv2.imwrite(f'{O}/{n}_m.png',mm)
    # mesure de la phrase
    pg.set_viewport_size({'width':1080,'height':400});pg.set_content("<style>@font-face{font-family:I;font-weight:100 900;src:url(file:///home/claude/bilan/v5/it.woff2)}</style>")
    b.close()
