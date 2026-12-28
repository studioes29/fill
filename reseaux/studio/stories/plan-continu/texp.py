import asyncio,cv2,numpy as np,glob
from playwright.async_api import async_playwright
S='/home/claude/repos/site/';R='/home/claude/m2/a/ph/'
def g(n):return cv2.imread(R+n+'.jpg') if n[0]=='r' and n[1:3].isdigit() else cv2.imread(glob.glob(S+n+'.*')[0])
def cov(x,w,h,px=.5,py=.5):
    k=max(w/x.shape[1],h/x.shape[0]);x=cv2.resize(x,None,fx=k*1.0005,fy=k*1.0005,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC);X=int((x.shape[1]-w)*px);Y=int((x.shape[0]-h)*py);return x[Y:Y+h,X:X+w]
# tirages : (nom, fichier, paysage ?)
H={'h_fouine':'p/la-fouine-3','h_gael':'p/gael-faye-5','h_rimk':'p/rimk-1','h_danse':'h/ph/danse','h_genez':'p/genezio-3','h_ramo':'p/ramoneurs-2','h_main':'p/bekar-4','h_guit':'p/matmatah-4','h_kat':'h/ph/katerine','h_rang':'h/ph/premier-rang','h_drap':'h/ph/drapeau','h_arr':'h/ph/course','h_benev':'p/pub-eucalyptus-12'}
for n,f in H.items():
    x=g(f);pay=x.shape[1]>x.shape[0];w,h=(1240,900) if pay else (930,1240);cv2.imwrite(f'tp/{n}.jpg',cov(x,w,h),[1,94])
FI=['r17', 'r00', 'r02', 'r04', 'r11', 'r12', 'r13', 'r14', 'r15', 'r18', 'r19', 'r26', 'r28', 'r30', 'r31', 'r33', 'r36', 'r37', 'h/ph/helena', 'h/ph/mouvement', 'h/ph/lumiere', 'h/ph/silhouette', 'p/bushi-2', 'p/jahneration-4', 'p/philippe-katerine-1', 'h/ph/fatal', 'p/pub-eucalyptus-9', 'p/pub-petites-folies-17', 'p/dali-3', 'p/biga-ranx-1', 'p/franglish-1', 'p/bakermat-4', 'p/axel-bauer-1', 'p/aupinard-2', 'p/la-fouine-9', 'p/gael-faye-1', 'p/fatal-bazooka-11', 'p/helena-7']
for i,f in enumerate(FI):
    x=g(f);pay=x.shape[1]>x.shape[0];w,h=(720,540) if pay else (540,720);cv2.imwrite(f'tp/f{i:02d}.jpg',cov(x,w,h),[1,93])
# affiche de l'edition suivante : le chiffre passe derriere les bras
x=cov(g('h/ph/foule'),1200,1600,.5,.35).astype(np.float32);v=x.max(2);Y,X=np.mgrid[0:1600,0:1200];r,gg,b=x[...,2],x[...,1],x[...,0]
m=np.clip((v-118)/50,0,1)*1.0;m[:, :]=cv2.GaussianBlur(m,(0,0),1.2);k,l,s,_=cv2.connectedComponentsWithStats((m>.35).astype(np.uint8));ok=np.zeros_like(m)
for i in range(1,k):
    if s[i][4]>5000:ok[l==i]=1
m*=cv2.dilate(ok,np.ones((9,9)));bas=(Y>=548).astype(np.float32);m=np.maximum(m,bas)
lum=cv2.cvtColor(x.astype(np.uint8),cv2.COLOR_BGR2GRAY).astype(np.float32)/255;lum=np.clip((lum-.03)*1.35,0,1)
a,bb,c=[np.float32([int(h[i:i+2],16) for i in(5,3,1)]) for h in('#1d0f4a','#ff4b2e','#ffe9c9')];t=lum[...,None];duo=np.where(t<.45,a+(bb-a)*(t/.45),bb+(c-bb)*((t-.45)/.55))
cv2.imwrite('tp/_duo.png',np.dstack([duo,m*255]).astype(np.uint8));cv2.imwrite('tp/_bil.jpg',cov(g('r22'),1000,860,.5,.3));cv2.imwrite('tp/_post.jpg',cov(g('p/pub-eucalyptus-10'),1080,1240,.42,.5))
N='/home/claude/v7/f/node_modules/@fontsource-variable/'
F=f"@font-face{{font-family:BS;font-weight:100 900;src:url({N}big-shoulders-display/files/big-shoulders-display-latin-wght-normal.woff2)}}@font-face{{font-family:B;font-weight:200 800;src:url(file:///home/claude/m2/a/br.woff2)}}*{{margin:0;box-sizing:border-box}}body{{background:transparent}}div,img,svg{{position:absolute;white-space:nowrap}}"
T='file:///home/claude/v7/tp/'
P={'affiche':(1200,1600,f'''<div style="inset:0;background:#ffc400"></div><div style="left:-14px;top:-86px;font:900 890px/1 BS;letter-spacing:-26px;color:#1d0f4a">27</div><img src="{T}_duo.png" style="left:0;top:0"><div style="left:0;bottom:0;width:1200px;height:330px;background:#1d0f4a"></div><div style="left:60px;bottom:128px;font:800 158px/.86 B;letter-spacing:-.055em;color:#ffe9c9">Les Nuits du large</div><div style="left:66px;bottom:56px;font:600 48px/1 B;letter-spacing:-.02em;color:#ffc400">9, 10 et 11 juillet 2027</div>'''),
'bilan':(1000,1400,f'''<div style="inset:0;background:#F4ECDD"></div><img src="{T}_bil.jpg" style="left:0;top:0"><div style="left:64px;top:930px;font:800 150px/.9 B;letter-spacing:-.055em;color:#1a1210">Bilan<br>2026</div><div style="left:68px;bottom:70px;font:500 40px/1.25 B;letter-spacing:-.02em;color:#1a1210">Les Nuits du large<br>Dossier des partenaires</div><div style="right:64px;bottom:74px;width:92px;height:92px;border-radius:46px;background:#e8321f"></div>'''),
'post':(600,1298,f'''<div style="inset:0;background:#fff"></div><div style="left:44px;top:26px;font:700 26px/1 B;color:#111">9:41</div><svg style="right:40px;top:24px" width=96 height=28><rect x=0 y=14 width=6 height=10 rx=2 /><rect x=9 y=10 width=6 height=14 rx=2 /><rect x=18 y=6 width=6 height=18 rx=2 /><rect x=54 y=6 width=36 height=18 rx=6 /></svg><div style="left:24px;top:112px;width:64px;height:64px;border-radius:32px;background:#1d0f4a;color:#ffc400;font:900 40px/64px BS;text-align:center">NL</div><div style="left:104px;top:118px;font:700 26px/1.1 B;letter-spacing:-.02em;color:#111">lesnuitsdularge</div><div style="left:104px;top:148px;font:400 21px/1.1 B;color:#666">La plage, samedi</div><img src="{T}_post.jpg" style="left:0;top:200px;width:600px"><svg style="left:24px;top:912px" width=200 height=50 fill="none" stroke="#111" stroke-width=4 stroke-linejoin=round><path d="M22 42C8 32 3 24 3 16C3 8 9 4 14 4C18 4 21 7 22 9C23 7 26 4 30 4C35 4 41 8 41 16C41 24 36 32 22 42Z"/><circle cx=82 cy=22 r=18 /><path d="M124 6L166 10L140 40L136 24Z"/></svg><div style="left:24px;top:986px;font:700 25px/1 B;color:#111">1 248 J’aime</div><div style="left:24px;top:1026px;font:400 25px/34px B;letter-spacing:-.01em;color:#111"><b>lesnuitsdularge</b> Vous étiez là.<br>Les photos de samedi sont en ligne.</div><div style="left:262px;top:926px;width:76px;height:12px"><svg width=76 height=12><circle cx=8 cy=6 r=6 fill="#2a6bf0"/><circle cx=28 cy=6 r=5 fill="#bbb"/><circle cx=47 cy=6 r=5 fill="#bbb"/><circle cx=66 cy=6 r=5 fill="#bbb"/></svg></div>''')}
import os
for f in glob.glob('tp/f[0-9]*.jpg')[len(FI):]:pass
async def go():
    async with async_playwright() as pw:
        b=await pw.chromium.launch();p=await b.new_page()
        for n,(w,h,x) in P.items():
            open('c.html','w').write(f'<!doctype html><meta charset=utf-8><style>{F}</style>{x}');await p.set_viewport_size({'width':w,'height':h});await p.goto('file:///home/claude/v7/c.html');await p.evaluate('document.fonts.ready.then(()=>1)');await p.wait_for_timeout(250);await p.screenshot(path=f'tp/{n}.png')
        await b.close()
asyncio.run(go())
# fond noir de la carte, sans le symbole
x=cv2.imread('/home/claude/r4/t/sy_photo.jpg');k=np.zeros(x.shape[:2],np.uint8);k[300:1150,200:880]=255;z=cv2.resize(cv2.inpaint(cv2.resize(x,(270,422)),cv2.resize(k,(270,422),interpolation=cv2.INTER_NEAREST),3,cv2.INPAINT_TELEA),(1080,1687),interpolation=cv2.INTER_CUBIC);a=cv2.GaussianBlur(k,(0,0),12)[...,None]/255.;cv2.imwrite('tp/fond.png',(x*(1-a)+z*a).astype(np.uint8))
o=[cv2.resize(cv2.imread(f'tp/{n}.png'),None,fx=700/cv2.imread(f'tp/{n}.png').shape[0],fy=700/cv2.imread(f'tp/{n}.png').shape[0],interpolation=cv2.INTER_AREA) for n in('affiche','bilan','post','fond')];cv2.imwrite('a.jpg',np.hstack(o))
