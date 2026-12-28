# Outils : ce qui revient (notes), l'audit (fiche), l'outil (ecran), du temps en plus (semaine)
import asyncio,cv2,numpy as np
from playwright.async_api import async_playwright
A='file:///home/claude/m2/a/'
C=f"@font-face{{font-family:B;font-weight:200 800;src:url({A}br.woff2)}}@font-face{{font-family:I;font-weight:100 900;src:url({A}it.woff2)}}"+''.join(f"@font-face{{font-family:{n};src:url({A}{f}-latin-400-normal.woff2)}}" for n,f in(('H1','caveat'),('H2','nothing-you-could-do'),('H3','reenie-beanie'),('H4','covered-by-your-grace'),('H5','gochi-hand'),('H6','homemade-apple')))+"*{margin:0;box-sizing:border-box}body{background:#fff;-webkit-font-smoothing:antialiased}#x,#x div,svg{position:absolute;white-space:nowrap}"
BL,NO,RO='#2b3fae','#221f1c','#c9291f';JA,RS,BU,VE,OR='#F8DC55','#F4A9BE','#A9D8F0','#C5E8A9','#FBC08A'
ou=lambda p:max(0,min(1,p))
def h(x,y,s,f,c,t,r=0,p=1,ex=''):return f'<div style="left:{x}px;top:{y}px;font:{s}px/1.1 {f};color:{c};transform:rotate({r}deg);transform-origin:0 50%;clip-path:inset(-30% {100*(1-ou(p))-9*ou(p):.1f}% -30% -3%);{ex}">{t}</div>'
def tr(d,c,w,p=1,ex=''):return f'<svg style="left:0;top:0;overflow:visible" width=10 height=10 fill=none stroke="{c}" stroke-width={w} stroke-linecap=round><path pathLength=1 stroke-dasharray="{ou(p):.3f} 2" d="{d}"/></svg>' if p>0 else ''
P={}
def note(n,c,t,f,s,e,r,extra=''):P[n]=(700,700,f'<div style="inset:0;background:{c}"></div>'+h(52,268,s,f,e,t,r)+extra)
note('n_relancer',JA,'Relancer','H4',182,NO,-4);note('n_recopier',RS,'Recopier','H1',206,BL,-3);note('n_compter',BU,'Compter','H5',172,NO,2);note('n_chercher',VE,'Chercher','H3',204,NO,-3)
note('n_rappeler',OR,'Rappeler','H1',206,NO,-4);note('n_verifier','#FBFAF5','Vérifier','H1',206,BL,-3);note('n_trier','#FBFAF5','Trier','H4',210,NO,3);note('n_ressaisir',BU,'Ressaisir','H1',200,BL,-3)
P['n_relancer2']=(700,700,f'<div style="inset:0;background:{JA}"></div>'+h(52,210,182,'H4',NO,'Relancer',-4)+h(120,400,150,'H4',RO,'encore',-4)+tr('M130 590C260 566 400 562 520 574M170 628C290 608 390 606 480 612',RO,9))
P['n_recopier2']=(700,700,f'<div style="inset:0;background:{RS}"></div>'+h(52,190,206,'H1',BL,'Recopier',-3)+h(60,400,150,'H1',BL,'(3e fois)',-3))
# ---------- la fiche d'audit s'ecrit
R_=[('Relancer','6 h'),('Recopier','4 h'),('Compter','3 h'),('Chercher','2 h')]
def fiche(t):
    x='<div style="inset:0;background:#FDFBF6"></div><div style="left:76px;top:80px;font:800 92px/.95 B;letter-spacing:-.045em;color:#17130f">Fiche<br>de diagnostic</div><div style="left:80px;top:290px;font:500 36px/1 I;color:#6f6a62">Une demi-journée sur place</div><div style="left:80px;top:400px;font:600 32px/1 I;color:#17130f">Tâche</div><div style="right:80px;top:400px;font:600 32px/1 I;color:#17130f">Temps par mois</div>'
    for i,(a,b) in enumerate(R_):
        y=452+i*150;u=(t-i*.38)/.26;x+=f'<div style="left:80px;top:{y}px;width:840px;height:3px;background:#17130f"></div>'+h(84,y+20,112,'H1',BL,a,-1,u,'font-weight:700')+h(746,y+20,112,'H1',BL,b,-1,u*1.6-1.1,'font-weight:700')
    y=452+600;x+=f'<div style="left:80px;top:{y}px;width:840px;height:6px;background:#17130f"></div><div style="left:84px;top:{y+66}px;font:800 60px/1 B;letter-spacing:-.04em;color:#17130f">Total</div>'+h(660,y+34,140,'H4',RO,'15 h',-3,(t-1.6)/.22)+tr(f'M850 {y+34}C760 {y+4} 640 {y+26} 632 {y+110}C626 {y+190} 730 {y+208} 812 {y+198}C900 {y+186} 938 {y+140} 926 {y+92}C914 {y+40} 820 {y+16} 730 {y+34}',RO,9,(t-1.85)/.32)
    return x
# ---------- l'outil : les memes taches, dans les memes couleurs, deja faites
OK_=[('Relancer','Envoyé à 8 h',JA),('Recopier','Une seule saisie',RS),('Compter','Toujours à jour',BU),('Chercher','Tout au même endroit',VE)]
def outil(t):
    x='<div style="inset:0;background:#F4ECDD"></div><div style="left:46px;top:34px;font:700 27px/1 I;color:#17130f">8:04</div><div style="left:38px;top:128px;font:800 104px/.9 B;letter-spacing:-.055em;color:#17130f">Lundi</div>'
    for i,(a,b,c) in enumerate(OK_):
        y=268+i*204;u=(t-.32*i)/.24;e=ou(u);e=1-(1-e)**3;x+=f'<div style="left:26px;top:{y}px;width:548px;height:190px;border-radius:38px;background:{c}"></div><div style="left:58px;top:{y+34}px;font:800 66px/1 B;letter-spacing:-.045em;color:#17130f">{a}</div><div style="left:60px;top:{y+122}px;font:500 28px/1 I;color:#17130f;opacity:{ou(u-.3):.2f}">{b}</div><div style="left:468px;top:{y+30}px;width:74px;height:74px;border-radius:37px;border:5px solid #17130f"></div>'
        if u>0:x+=f'<div style="left:468px;top:{y+30}px;width:74px;height:74px;border-radius:37px;background:#17130f;transform:scale({e:.3f})"></div>'+tr(f'M{488} {y+68}l12 13 24-27',c,8,(u-.5)/.6)
    v=ou((t-1.42)/.3);v=1-(1-v)**3;x+=f'<div style="left:26px;top:{1100+240*(1-v):.1f}px;width:548px;height:168px;border-radius:38px;background:#17130f;color:#F4ECDD;font:800 56px/168px B;letter-spacing:-.045em;text-align:center">Tout est à jour</div>'
    return x
# ---------- la semaine
def semaine(t):
    x='<div style="inset:0;background:#FDFBF6"></div><div style="left:60px;top:58px;font:800 92px/1 B;letter-spacing:-.05em;color:#17130f">Cette semaine</div>'
    for i,j in enumerate(('Lun.','Mar.','Mer.','Jeu.','Ven.')):x+=f'<div style="left:{60+i*196}px;top:206px;font:600 34px/1 I;color:#17130f">{j}</div><div style="left:{60+i*196}px;top:262px;width:176px;height:4px;background:#17130f"></div>'
    for r in range(6):x+=f'<div style="left:60px;top:{262+(r+1)*150}px;width:960px;height:2px;background:#d9d3c7"></div>'
    return x+h(84,470,176,'H1',BL,'Nouveau',-4,(t)/.34,'font-weight:700')+h(84,650,176,'H1',BL,'projet',-4,(t-.36)/.3,'font-weight:700')+tr('M96 872C240 838 400 830 560 838',BL,11,(t-.85)/.2)
for i in range(72):P[f'fi{i:02d}']=(1000,1300,fiche(i/30))
for i in range(60):P[f'ou{i:02d}']=(600,1298,outil(i/30))
for i in range(36):P[f'se{i:02d}']=(1080,1240,semaine(i/30))
async def go():
    async with async_playwright() as pw:
        b=await pw.chromium.launch();p=await b.new_page();await p.goto('file:///home/claude/v7/tc/vide.html');await p.set_content(f'<style>{C}</style><div id=x></div>');d=None
        for n,(w,hh,x) in P.items():
            if (w,hh)!=d:await p.set_viewport_size({'width':w,'height':hh});d=(w,hh)
            await p.evaluate('([h,w,k])=>{const e=document.getElementById("x");e.style.cssText=`left:0;top:0;width:${w}px;height:${k}px;overflow:hidden`;e.innerHTML=h;return document.fonts.ready}',[x,w,hh]);await p.screenshot(path=f'tq/{n}.png')
        await b.close()
asyncio.run(go())
r=lambda n,H=420:(lambda x:cv2.resize(x,None,fx=H/x.shape[0],fy=H/x.shape[0],interpolation=cv2.INTER_AREA))(cv2.imread(f'tq/{n}.png'))
a=np.hstack([r(n,300) for n in P if n[:2]=='n_']);b=np.hstack([r(n,620) for n in('fi20','fi71','ou20','ou59','se00','se35')]);W=max(a.shape[1],b.shape[1]);f=lambda z:cv2.copyMakeBorder(z,0,0,0,W-z.shape[1],0);cv2.imwrite('a.jpg',np.vstack([f(a),f(b)]))
