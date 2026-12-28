import asyncio,cv2,numpy as np,glob
from playwright.async_api import async_playwright
S='/home/claude/repos/site/projets/';A='/home/claude/m2/a/'
for i in range(4):
    x=cv2.imread(f'ts/pt{i}.png')[:, 13:611];cv2.imwrite(f'ts/e_pt{i}.png',cv2.resize(x,(600,1298*x.shape[0]//1350 if 0 else round(x.shape[0]*600/598)),interpolation=cv2.INTER_CUBIC)[:1298])
C='@font-face{font-family:B;font-weight:200 800;src:url(file:///home/claude/m2/a/br.woff2)}@font-face{font-family:I;font-weight:100 900;src:url(file:///home/claude/m2/a/it.woff2)}*{margin:0;box-sizing:border-box}body{background:transparent}div,svg,img{position:absolute;white-space:nowrap}'
P={'barre':(1600,96,'<div style="inset:0;background:#EDE9E1"></div><svg width=200 height=96 style="left:0;top:0"><circle cx=48 cy=48 r=13 fill="#ee6a5f"/><circle cx=90 cy=48 r=13 fill="#f5bd4f"/><circle cx=132 cy=48 r=13 fill="#61c454"/></svg><div style="left:430px;top:20px;width:740px;height:56px;border-radius:28px;background:#fff"></div>')}
for n,u in(('b_soute','lasoute.fr'),('b_pierceval','piercevaltattoo.fr'),('b_fill','fill.studioes.fr'),('b_gros','grostemps.bzh')):P[n]=(1600,96,P['barre'][2]+f'<div style="left:430px;top:20px;width:740px;text-align:center;font:500 27px/56px I;letter-spacing:-.01em;color:#3a3733">{u}</div>')
async def go():
    async with async_playwright() as pw:
        b=await pw.chromium.launch();p=await b.new_page()
        for n,(w,h,x) in P.items():
            open('c.html','w').write(f'<!doctype html><meta charset=utf-8><style>{C}</style>{x}');await p.set_viewport_size({'width':w,'height':h});await p.goto('file:///home/claude/v7/c.html');await p.wait_for_timeout(150);await p.screenshot(path=f'ts/{n}.png')
        # adresse : une image par lettre
        T='votre-nom.fr'
        for i in range(len(T)+1):
            await p.set_viewport_size({'width':2200,'height':330});open('c.html','w').write(f'<!doctype html><meta charset=utf-8><style>{C}</style><div style="inset:0;background:#fff;border-radius:165px"></div><svg style="left:112px;top:113px" width=104 height=104 fill="none" stroke="#15120f" stroke-width=11 stroke-linecap=round><circle cx=44 cy=44 r=34 /><path d="M70 70L96 96"/></svg><div style="left:284px;top:0;font:700 176px/318px B;letter-spacing:-.045em;color:#15120f">{T[:i]}<span style="display:inline-block;width:9px;height:178px;background:#ee6a5f;margin-left:14px;vertical-align:-30px"></span></div>');await p.goto('file:///home/claude/v7/c.html');await p.wait_for_timeout(60);await p.screenshot(path=f'ts/ad{i:02d}.png')
        await b.close()
asyncio.run(go())
x=cv2.imread('/home/claude/r4/t/sy_sites.jpg');k=np.zeros(x.shape[:2],np.uint8);k[380:1080,150:930]=255;z=cv2.resize(cv2.inpaint(cv2.resize(x,(270,422)),cv2.resize(k,(270,422),interpolation=cv2.INTER_NEAREST),3,cv2.INPAINT_TELEA),(1080,1687),interpolation=cv2.INTER_CUBIC);a=cv2.GaussianBlur(k,(0,0),12)[...,None]/255.;cv2.imwrite('ts/fond.png',(x*(1-a)+z*a).astype(np.uint8))
x=cv2.imread('/home/claude/r4/t/sy_outils.jpg');k[:]=0;k[350:1110,160:920]=255;z=cv2.resize(cv2.inpaint(cv2.resize(x,(270,422)),cv2.resize(k,(270,422),interpolation=cv2.INTER_NEAREST),3,cv2.INPAINT_TELEA),(1080,1687),interpolation=cv2.INTER_CUBIC);a=cv2.GaussianBlur(k,(0,0),12)[...,None]/255.;cv2.imwrite('to/fond.png',(x*(1-a)+z*a).astype(np.uint8))
o=[cv2.resize(cv2.imread(f'ts/e_pt{i}.png'),(277,600)) for i in range(4)]+[cv2.resize(cv2.imread('ts/ad07.png'),(1100,165)),cv2.resize(cv2.imread('ts/b_fill.png'),(1100,66))];q=np.vstack([o[4],o[5],np.zeros((600-231,1100,3),np.uint8)]);cv2.imwrite('a.jpg',np.hstack(o[:4]+[q]))
