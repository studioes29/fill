# Sites : base nautique de Kerlaouen (prise de rendez-vous) et La Petite Scene (achat de billets)
import asyncio,math,cv2,numpy as np
from playwright.async_api import async_playwright
A='file:///home/claude/m2/a/';I='file:///home/claude/ps/s_bat/img/'
F=f"@font-face{{font-family:AR;font-weight:100 900;font-stretch:62% 125%;src:url({A}archivo.woff2)}}@font-face{{font-family:SA;font-weight:900;src:url({A}sansita-latin-900-normal.woff2)}}@font-face{{font-family:IS;font-weight:500;src:url({A}instrument-sans-latin-500-normal.woff2)}}@font-face{{font-family:IS;font-weight:600;src:url({A}instrument-sans-latin-600-normal.woff2)}}@font-face{{font-family:I;font-weight:100 900;src:url({A}it.woff2)}}*{{margin:0;padding:0;box-sizing:border-box}}body{{-webkit-font-smoothing:antialiased}}"
# ---------- Kerlaouen
K=F+'''.t{position:relative;width:390px;height:844px;overflow:hidden;font-family:AR;color:#05262b;background:#E9EFED}.x{font-stretch:125%;font-weight:800;letter-spacing:-.045em}.st{position:absolute;left:0;right:0;top:0;height:54px;padding:19px 30px 0;display:flex;justify-content:space-between;font:600 15px/1 AR}
.n{position:absolute;left:24px;top:70px;font-size:22px}.b{position:absolute;left:16px;right:16px;bottom:26px;height:66px;border-radius:12px;background:#05262b;color:#fff;font-size:21px;display:flex;align-items:center;justify-content:space-between;padding:0 24px}
svg{fill:none;stroke:currentColor;stroke-width:3;stroke-linecap:square}'''
FL='<svg width=26 height=20 viewBox="0 0 26 20"><path d="M2 10h20M14 2l8 8-8 8"/></svg>'
ST='<div class=st><span>9:41</span><span></span></div>'
def acc():return f'''<div class=t style="background:#FF6B2C">{ST}<div class="n x">Kerlaouen</div><svg style="position:absolute;right:24px;top:73px" width=30 height=20 viewBox="0 0 30 20"><path d="M2 4h26M2 16h26"/></svg>
<div class=x style="position:absolute;left:21px;top:150px;font-size:59px;line-height:.92">Le vent<br>est bon.<br>Venez<br>samedi.</div>
<svg style="position:absolute;left:0;top:420px;stroke-width:3.4" width=390 height=170 viewBox="0 0 390 170">{"".join(f'<path d="M-20 {30+i*36}c32-22 64-22 96 0s64 22 96 0 64-22 96 0 64 22 96 0 64-22 96 0"/>' for i in range(4))}</svg>
<div style="position:absolute;left:24px;right:24px;bottom:122px;font:500 19px/1.35 AR">Paddle, kayak, planche.<br>À l’heure ou à la demi-journée.</div><div class="b x">Réserver{FL}</div></div>'''
def quoi(s):
    L=(('Paddle','18 libres'),('Kayak','6 libres'),('Planche','4 libres'));h=''
    for i,(a,b) in enumerate(L):
        c='background:#FF6B2C' if i==s else 'background:#fff';h+=f'<div style="position:absolute;left:16px;right:16px;top:{214+i*150}px;height:140px;border-radius:12px;{c};padding:22px 24px"><div class=x style="font-size:46px;line-height:1">{a}</div><div style="font:500 19px/1 AR;margin-top:18px">{b}</div>{"<svg style=position:absolute;right:26px;top:32px width=34 height=28 viewBox=\'0 0 34 28\'><path d=\'M3 14l10 10L31 4\'/></svg>" if i==s else ""}</div>'
    return f'<div class=t>{ST}<div class="n x">Kerlaouen</div><div class=x style="position:absolute;left:22px;top:128px;font-size:47px;line-height:1">On prend</div>{h}<div class="b x">Choisir le jour{FL}</div></div>'
def jour(d,he):
    g=''.join(f'<div class=x style="position:absolute;left:{16+((i+3)%7)*51.6:.1f}px;top:{246+((i+3)//7)*58}px;width:48px;height:54px;border-radius:9px;background:{"#FF6B2C" if i+1==d else "#fff" if (i+3)%7 in(2,5,6) else "transparent"};font-size:21px;line-height:54px;text-align:center;opacity:{1 if (i+3)%7 in(2,5,6) else .32}">{i+1}</div>' for i in range(30))
    j=''.join(f'<span style="position:absolute;left:{16+i*51.6:.1f}px;top:214px;width:48px;text-align:center;font:600 14px/1 AR;opacity:.6">{c}</span>' for i,c in enumerate('LMMJVSD'))
    hs=''.join(f'<div class=x style="position:absolute;left:{16+i*121}px;top:626px;width:116px;height:74px;border-radius:12px;background:{"#FF6B2C" if i==he else "#fff"};font-size:29px;line-height:74px;text-align:center">{h} h</div>' for i,h in enumerate((10,14,16)))
    return f'<div class=t>{ST}<div class="n x">Kerlaouen</div><div class=x style="position:absolute;left:22px;top:128px;font-size:47px;line-height:1">En avril</div>{j}{g}{hs}<div class="b x" style="opacity:{1 if he>=0 else .3}">Réserver{FL}</div></div>'
def ok():return f'''<div class=t style="background:#92D4C0">{ST}<div class="n x">Kerlaouen</div><div class=x style="position:absolute;left:21px;top:150px;font-size:59px;line-height:.92">C’est<br>noté.</div>
<div style="position:absolute;left:16px;right:16px;top:330px;height:330px;border-radius:12px;background:#05262b;color:#fff"></div><div class=x style="position:absolute;left:34px;top:352px;font-size:150px;line-height:1;color:#FF6B2C;letter-spacing:-.07em">17</div><div class=x style="position:absolute;left:40px;top:516px;font-size:30px;line-height:1.12;color:#fff">Samedi, 14 h<br>Paddle, 2 heures</div><div style="position:absolute;left:40px;top:610px;font:500 18px/1 AR;color:#fff;opacity:.75">Combinaison comprise</div>
<div style="position:absolute;left:24px;bottom:122px;font:500 19px/1.35 AR">On vous attend à la cale,<br>dix minutes avant.</div><div class="b x">Voir le chemin{FL}</div></div>'''
def bureau():return f'''<div style="position:relative;width:1600px;height:1000px;background:#FF6B2C;overflow:hidden;font-family:AR;color:#05262b"><div class=x style="position:absolute;left:60px;top:44px;font-size:40px">Kerlaouen</div><div class=x style="position:absolute;right:60px;top:32px;height:70px;border-radius:14px;background:#05262b;color:#fff;font-size:28px;line-height:70px;padding:0 34px">Réserver</div><div style="position:absolute;right:300px;top:52px;font:600 27px/1.1 AR;word-spacing:32px">Location Cours Marées</div>
<div class=x style="position:absolute;left:52px;top:180px;font-size:158px;line-height:.92;white-space:nowrap">Le vent est bon.<br>Venez samedi.</div><svg style="position:absolute;left:0;top:560px;stroke-width:8" width=1600 height=440 viewBox="0 0 1600 440">{"".join(f'<path d="M{-60-i*40} {60+i*92}'+''.join('c80-56 160-56 240 0s160 56 240 0' for _ in range(5))+'"/>' for i in range(5))}</svg></div>'''
# ---------- La Petite Scene
V,J,CR,RO,BL='#052E2A','#F9BE3C','#FDEFD8','#D9301F','#A9D9ED'
pop=lambda u:0 if u<=0 else 1 if u>=1 else 1-math.exp(-6*u)*math.cos(9*u)
def scene(t):
    ch='';sel={8:.42,9:.86};n=sum(t>=v for v in sel.values());tot=14*n
    for i in range(24):
        r,c=divmod(i,6);x=40+c*128;y=196+r*142;u=pop((t-sel[i])/.5) if i in sel else 0;pris=i in(2,3,7,15,20,21)
        if i in sel and u:ch+=f'<div style="position:absolute;left:{x-12}px;top:{y-14}px;width:124px;height:142px;border-radius:22px;background:{CR};transform:scale({min(1.06,u):.3f})"></div>'
        ch+=f'<img src="{I}petite-s.png" style="position:absolute;left:{x+20}px;top:{y}px;height:112px;opacity:{.22 if pris else 1};transform:translateY({-10*u:.1f}px) rotate({-6*math.sin(min(1,max(0,(t-sel[i])/.5))*9)*(1-u) if i in sel and u<1 else 0:.2f}deg)">'
    act=n==2;pr=1.45<=t<1.62;b=f'background:{RO if act else V};color:{CR};opacity:{1 if act else .35};transform:scale({.95 if pr else 1})'
    return f'''<div style="position:relative;width:1600px;height:1000px;overflow:hidden;font-family:IS;font-weight:600;background:{V};color:{CR}"><div style="position:absolute;left:52px;top:40px;font:900 38px/1 SA;letter-spacing:-.01em">La Petite Scène</div>
<img src="{I}grande.png" style="position:absolute;left:330px;top:56px;height:850px"><img src="{I}tel.png" style="position:absolute;left:372px;top:306px;width:400px">
<div style="position:absolute;left:52px;bottom:56px;font:900 118px/.86 SA;letter-spacing:-.02em">Madame<br>Personne</div>
<div style="position:absolute;left:790px;top:0;width:810px;height:1000px;background:{J};color:{V}"><div style="position:absolute;left:52px;top:52px;font:900 58px/1 SA;letter-spacing:-.015em">Prenez une chaise</div><div style="position:absolute;left:54px;top:122px;font-size:27px;line-height:1">Samedi 23 janvier, 20 h 30</div>{ch}
<div style="position:absolute;left:52px;bottom:56px;font:900 86px/.9 SA">{tot}&nbsp;€</div><div style="position:absolute;right:48px;bottom:48px;height:98px;border-radius:49px;padding:0 52px;font:600 33px/98px IS;{b}">{"Réserver 2 chaises" if act else "Réserver"}</div></div></div>'''
def billet():return f'''<div style="position:relative;width:1500px;height:640px;font-family:IS;font-weight:600;background:{J};color:{V};overflow:hidden"><div style="position:absolute;left:0;top:0;width:1080px;height:640px;background:{V};color:{CR}"><img src="{I}grande.png" style="position:absolute;right:-20px;top:26px;height:760px"><img src="{I}tel.png" style="position:absolute;right:62px;top:236px;width:360px"><div style="position:absolute;left:56px;top:50px;font:900 40px/1 SA">La Petite Scène</div><div style="position:absolute;left:52px;top:180px;font:900 124px/.86 SA;letter-spacing:-.02em">Madame<br>Personne</div><div style="position:absolute;left:56px;bottom:56px;font-size:37px;line-height:1.3">Samedi 23 janvier<br>20 h 30</div></div>
<div style="position:absolute;left:1080px;top:0;bottom:0;border-left:5px dashed {V};opacity:.35"></div><div style="position:absolute;left:1128px;top:56px;font-size:36px;line-height:1">Chaises</div><div style="position:absolute;left:1120px;top:112px;font:900 190px/.9 SA;letter-spacing:-.03em">9<br>10</div><img src="{I}petite.png" style="position:absolute;right:26px;bottom:30px;height:176px"></div>'''
def barre(u):return f'<div style="position:relative;width:1600px;height:96px;background:#EDE9E1"><svg width=200 height=96 style="position:absolute;left:0;top:0;stroke:none"><circle cx=48 cy=48 r=13 fill="#ee6a5f"/><circle cx=90 cy=48 r=13 fill="#f5bd4f"/><circle cx=132 cy=48 r=13 fill="#61c454"/></svg><div style="position:absolute;left:430px;top:20px;width:740px;height:56px;border-radius:28px;background:#fff;text-align:center;font:500 27px/56px I;letter-spacing:-.01em;color:#3a3733">{u}</div></div>'
async def go():
    async with async_playwright() as pw:
        b=await pw.chromium.launch()
        async def lot(w,h,k,L,typ='png'):
            p=await b.new_page(viewport={'width':w,'height':h},device_scale_factor=k);await p.goto('file:///home/claude/v7/tc/vide.html');await p.set_content(f'<style>{K}</style><div id=x></div>')
            for i,(n,c) in enumerate(L):
                await p.evaluate('h=>{document.getElementById("x").innerHTML=h;return Promise.all([document.fonts.ready,...[...document.images].map(i=>i.decode())])}',c)
                if i==0:await p.wait_for_timeout(500)
                await p.screenshot(path=f'ts/{n}.{typ}',**({'quality':94,'type':'jpeg'} if typ=='jpg' else {}))
            await p.close()
        await lot(390,844,600/390,[('e_ke0',acc()),('e_ke1',quoi(0)),('e_ke2',jour(17,1)),('e_ke3',ok()),('e_ke2a',jour(-1,-1)),('e_ke2b',jour(17,-1))])
        await lot(1600,1000,1,[('w_ker',bureau())]);await lot(1500,640,1,[('billet',billet())])
        for n,u in(('b_ker','kerlaouen.bzh'),('b_scene','lapetitescene.bzh')):await lot(1600,96,1,[(n,barre(u))])
        await lot(1600,1000,1,[(f'ps/{i:03d}',scene(i/30)) for i in range(54)],'jpg');await b.close()
asyncio.run(go())
L=[cv2.imread(f'ts/e_ke{i}.png') for i in(0,1,'2a',2,3)];print([x.shape for x in L]);a=np.hstack([cv2.resize(x,(323,700),interpolation=cv2.INTER_AREA) for x in L])
r=lambda x,h:cv2.resize(x,(int(x.shape[1]*h/x.shape[0]),h),interpolation=cv2.INTER_AREA)
c=np.hstack([r(cv2.imread('ts/ps/008.jpg'),400),r(cv2.imread('ts/ps/040.jpg'),400)]);d=np.hstack([r(cv2.imread('ts/w_ker.png'),400),r(cv2.imread('ts/billet.png'),400)]);W=max(a.shape[1],c.shape[1],d.shape[1]);p=lambda x:np.hstack([x,np.full((x.shape[0],W-x.shape[1],3),120,np.uint8)]);cv2.imwrite('a.jpg',np.vstack([p(a),p(c),p(d)]))
