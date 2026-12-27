import sys,asyncio,os,cv2,numpy as np
from playwright.async_api import async_playwright
W,H=1080,1920
HTML=os.environ.get('H','s.html')
async def page(b,s=1):
    p=await b.new_page(viewport={'width':W,'height':H},device_scale_factor=s);p.on('pageerror',lambda e:print('ERR',e));p.on('console',lambda m:print('LOG',m.text) if m.type=='error' else None);await p.goto('file:///home/claude/m2/'+HTML);await p.evaluate('Promise.all([document.fonts.ready,...[...document.images].map(i=>i.decode().catch(()=>0)),...BI.map(i=>i.decode().catch(()=>0)),...(window.sc?[]:CI.map(i=>i.decode().catch(()=>0)))])');await p.wait_for_timeout(300);return p
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch()
        if sys.argv[1]=='pl':
            n,c=int(sys.argv[2]),int(sys.argv[3]);p=await page(b,.25);D=await p.evaluate('DUR');a,z=(float(sys.argv[5]),float(sys.argv[6])) if len(sys.argv)>5 else (0,D);o=[]
            for i in range(n):
                t=a+(z-a)*(i+.5)/n;await p.evaluate(f'R_({t})');g=cv2.imdecode(np.frombuffer(await p.screenshot(type='jpeg',quality=90),np.uint8),1);cv2.putText(g,f'{t:.2f}',(5,18),0,.5,(0,0,255),2);o.append(g)
            while len(o)%c:o.append(o[0]*0)
            cv2.imwrite(sys.argv[4],np.vstack([np.hstack(o[r:r+c]) for r in range(0,len(o),c)]));print(D)
        elif sys.argv[1]=='im':
            p=await page(b);o=[]
            for t in sys.argv[2:]:await p.evaluate(f'R_({t})');o.append(cv2.imdecode(np.frombuffer(await p.screenshot(type='jpeg',quality=95),np.uint8),1))
            cv2.imwrite('e.jpg',np.hstack(o))
        await b.close()
asyncio.run(main())
