# captures pour les lettres : bureau (2880x1800) et téléphone (1170x2370)
from playwright.sync_api import sync_playwright
L0={'cabane':'','curio':'','kafein':"var t=document.getElementById('t');t.value=211;t.oninput()",'lys':"[1,2,3].forEach(i=>document.querySelectorAll('.fen')[i].click())",'fanch':"",'kilia':"[0,6,9,14,3,20,8].forEach(i=>document.querySelectorAll('[data-c]')[i].dispatchEvent(new MouseEvent('click',{bubbles:true,clientX:500,clientY:500})))"}
import sys
L={k:v for k,v in L0.items() if k in sys.argv[1:] or len(sys.argv)<2}
with sync_playwright() as p:
    b=p.chromium.launch()
    for s,j in L.items():
        for n,w,h,k in(('bureau',1440,900,2),('tel',390,790,3)):
            g=b.new_page(viewport={'width':w,'height':h},device_scale_factor=k);g.goto(f'file:///home/claude/sites/{s}/test.html');g.wait_for_timeout(3000)
            if s=='fanch':
                g.wait_for_timeout(2500);g.mouse.move(20,h-150);g.mouse.move(w*.7,h-160,steps=9)
            if j:g.evaluate(j if not(s=='lys' and n=='tel') else "document.querySelectorAll('.fen')[1].click()");g.wait_for_timeout(1600)
            g.screenshot(path=f'/home/claude/lettre/{s}-{n}.jpg',type='jpeg',quality=86);g.close()
