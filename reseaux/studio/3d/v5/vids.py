import os,sys,re
from playwright.sync_api import sync_playwright
src=open('../v4/vids.py').read().replace('/v4/','/v5/')
from sheet import *
from cards import html,P,V,A,img
dec=lambda b:cv2.imdecode(np.frombuffer(b,np.uint8),cv2.IMREAD_UNCHANGED).astype(np.float32)/255
_h=html
def html(*a,**k): return _h(*a,**k).replace('body{margin:4px','body{margin:0')
ez='const ez=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;'
what=sys.argv[1]
def hero_video(slide,w,cy,h,N,d):
    os.makedirs(d,exist_ok=True);sx=slice(slide*1080,(slide+1)*1080)
    col=np.load('col.npy',mmap_mode='r')[:,sx].astype(np.float32);L=np.load('L.npy',mmap_mode='r')[:,sx].astype(np.float32)
    H=round(w*489/313);x0=540-w//2;y0=int(round(cy-H/2));base=(srgb(col*L)*255+.5).astype(np.uint8);sl=(slice(y0,y0+H),slice(x0,x0+w));under=lin(base[sl].astype(np.float32)/255)
    open(f'{d}.html','w').write(h)
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=b.new_page(viewport={'width':w,'height':H});pg.goto(f'file:///home/claude/bilan/v5/{d}.html');pg.wait_for_selector('body[data-ok]');pg.wait_for_timeout(700)
        for i in range(N):
            pg.evaluate(f'set({i/30})');c=dec(pg.screenshot(omit_background=True));a=c[...,3:]
            o=base.copy();o[sl]=(srgb(lin(c[...,2::-1])*a*L[sl]+under*(1-a))*255+.5).astype(np.uint8);cv2.imwrite(f'{d}/{i:04d}.jpg',o[...,::-1],[1,95])
        b.close()
i=src.index("if what=='sites'");j=src.index("if what=='couv'");exec(src[i:j])
if what=='couv':
    import scene,flip
    from math import *
    os.makedirs('f1',exist_ok=True)
    b=scene.build(skip=('h1',));base=scene.crop(b[0]*scene.lum(*b[1:4]))[:,:1080];hm=cv2.GaussianBlur(scene.crop(b[4])[:,:1080],(0,0),1)
    w=640;CH=round(w*489/313);N=240
    open('f1.html','w').write(html(w,img(A+'r_fouine.webp','50% 30%'),'Bilan 2026','l’année du studio, sur pièces','mono','rare',t=40))
    flip.CW,flip.CH=w,CH;O=flip.outline(45)
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=b.new_page(viewport={'width':w,'height':CH},device_scale_factor=1.25);pg.goto('file:///home/claude/bilan/v5/f1.html');pg.wait_for_selector('body[data-ok]');pg.wait_for_timeout(500)
        for i in range(N):
            q=2*np.pi*i/N;a=np.sin(q)*.9+np.sin(2*q+1.3)*.16;v=np.cos(q+.6)*.8
            pg.evaluate(f"""()=>{{const s=document.querySelector('.c').style;s.setProperty('--sx','{50+a*95:.2f}%');s.setProperty('--mx','{50+a*42:.2f}%');s.setProperty('--my','{38+v*30:.2f}%');s.setProperty('--bx','{50+a*46:.2f}%')}}""")
            c=dec(pg.screenshot(omit_background=True));al=c[...,3:];im=np.dstack([lin(c[...,2::-1])*al,al])
            ty,tx,rz=np.radians(9*a),np.radians(-5.5*v),np.radians(-1.6+1.1*np.sin(q+.5))
            Rz=np.array([[cos(rz),-sin(rz),0],[sin(rz),cos(rz),0],[0,0,1]]);Ry=np.array([[cos(ty),0,sin(ty)],[0,1,0],[-sin(ty),0,cos(ty)]]);Rx=np.array([[1,0,0],[0,cos(tx),-sin(tx)],[0,sin(tx),cos(tx)]]);R=Rx@Ry@Rz
            z0=88;D=np.array([540,675,z0]);Pt=O@R.T+D;Pt[:,2]=np.maximum(Pt[:,2]-7,2)
            ks=cv2.GaussianBlur(flip.polyacc(Pt,KD,0,0,1080,1350,1.),(0,0),1.6);ss=cv2.resize(cv2.GaussianBlur(flip.polyacc(Pt,SD,0,0,270,338,.25),(0,0),2),(1080,1350),interpolation=cv2.INTER_CUBIC)
            r=base*(.57*ks+.43*ss)[...,None]
            cor=np.array([[-w/2,-CH/2,0],[w/2,-CH/2,0],[w/2,CH/2,0],[-w/2,CH/2,0]])@R.T;pr=cor[:,:2]*(2600/(2600-cor[:,2:]))+[540,675];ih,iw=im.shape[:2]
            o=cv2.warpPerspective(im,cv2.getPerspectiveTransform(np.float32([[0,0],[iw,0],[iw,ih],[0,ih]]),np.float32(pr)),(1080,1350),flags=cv2.INTER_LINEAR)
            nl=.45+.55*float(R[:,2]@flip.Lv)/flip.Lv[2]
            r=o[...,:3]*nl+r*(1-o[...,3:]);cv2.imwrite(f'f1/{i:04d}.jpg',(srgb(r)*255+.5).astype(np.uint8)[...,::-1],[1,95])
        b.close()
