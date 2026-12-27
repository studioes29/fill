import sys,asyncio,os,cv2,numpy as np
os.environ['H']=sys.argv[3] if len(sys.argv)>3 else 's.html';FD=sys.argv[4] if len(sys.argv)>4 else 'f';src=open('/home/claude/m2/r.py').read().split('async def main')[0];exec(src)
FPS=30;P=int(sys.argv[1]);NP=int(sys.argv[2]);os.makedirs(FD,exist_ok=True)
async def go():
    async with async_playwright() as pw:
        b=await pw.chromium.launch();p=await page(b);D=await p.evaluate('DUR');n=int(D*FPS)
        async def g(t):
            await p.evaluate(f'R_({t:.5f})');return cv2.imdecode(np.frombuffer(await p.screenshot(type='jpeg',quality=96),np.uint8),1)
        for i in range(P,n,NP):
            f=FD+f'/{i:04d}.jpg'
            if os.path.exists(f):continue
            t=i/FPS;op=.5/FPS;a=await g(t);z=await g(t+op);s=lambda x:cv2.resize(x,(135,240),interpolation=cv2.INTER_AREA).astype(np.int16)
            d=np.abs(s(a)-s(z)).mean()
            if d<.25:o=a
            else:
                m=40 if d>22 else 24 if d>13 else 12 if d>6 else 7 if d>1.5 else 4;ac=a.astype(np.float32)+z
                for k in range(1,m-1):ac+=await g(t+op*k/(m-1))
                o=np.clip(ac/m+.5,0,255).astype(np.uint8)
            cv2.imwrite(f+'.t.jpg',o,[1,96]);os.rename(f+'.t.jpg',f)
        await b.close()
asyncio.run(go())
