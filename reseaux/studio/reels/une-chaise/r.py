import sys,os,subprocess
from playwright.sync_api import sync_playwright
from PIL import Image
import io
F=30
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files']);g=b.new_page(viewport={'width':1080,'height':1920});g.on('pageerror',lambda e:print(e));g.goto('file://'+os.path.abspath('scene.html')+'');fin=g.evaluate('pret()')
    def im(t): g.evaluate(f'rendu({t})');return Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=96)))
    if sys.argv[1]=='pl':
        L=[float(x) for x in sys.argv[2:]] or [i*fin/39.99 for i in range(40)];w=216 if len(L)>12 else 360;h=w*16//9;c=10 if len(L)>12 else 6;W=Image.new('RGB',(c*(w+6),((len(L)-1)//c+1)*(h+6)),'white')
        for i,t in enumerate(L): W.paste(im(t).resize((w,h),3),((i%c)*(w+6),(i//c)*(h+6)))
        W.save('/tmp/v.png')
    else:
        os.makedirs('k',exist_ok=True);n=int(fin*F)
        for i in range(n):
            f=f'k/{i:04d}.jpg'
            if not os.path.exists(f): im(i/F).save(f,quality=95)
        print(n)
    b.close()
