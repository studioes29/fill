# L'outil au travail : quatre modules, une tache chacun
import asyncio,cv2,numpy as np
from playwright.async_api import async_playwright
exec(open('texq.py').read().split("P={}\n")[0].split("import asyncio,cv2,numpy as np")[1].split("\n",2)[2])
W,H=1010,1090;K='#17130f';BC='#FFFDF8'
oo=lambda u:1-(1-ou(u))**3
def b(x,y,w,h_,c,r=34,ex=''):return f'<div style="left:{x}px;top:{y}px;width:{w}px;height:{h_}px;background:{c};border-radius:{r}px;{ex}"></div>'
def tx(x,y,s,t,f='B',w=800,c=K,ex=''):return f'<div style="left:{x}px;top:{y}px;font:{w} {s}px/1 {f};letter-spacing:{-.045 if f=="B" else -.015}em;color:{c};{ex}">{t}</div>'
def ok(x,y,d,u,c,bg=K):
    return f'<div style="left:{x}px;top:{y}px;width:{d}px;height:{d}px;border-radius:{d/2}px;background:{bg};transform:scale({oo(u):.3f})"></div>'+(tr(f'M{x+d*.28} {y+d*.52}l{d*.16} {d*.17} {d*.30}-{d*.35}',c,d*.1,(u-.5)/.5) if u>.5 else '')
def cur(x,y,h_):return b(x,y,4,h_,K,2)
def m1(t):      # le rappel part a l'heure prevue
    g=t>=.42;s=tx(56,58,84,'Relancer')+b(40,190,930,250,BC)+tx(84,226,50,'Dossier Morel')+tx(84,296,37,'Il manque une pièce','I',500,'#6f6a62')+tx(84,360,37,'Rappel prévu à 8 h','I',600)
    s+=f'<div style="right:84px;top:246px;font:800 96px/1 B;letter-spacing:-.05em;color:{K}">{"8:00" if g else "7:59"}</div>'
    u=oo((t-.5)/.34);s+=f'<div style="left:0;top:0;width:{W}px;height:{H}px;opacity:{ou((t-.5)/.12):.2f};transform:translateY({90*(1-u):.1f}px)">'+b(200,486,770,330,K,40)+f'<div style="left:250px;top:534px;font:500 46px/1.36 I;letter-spacing:-.015em;color:#FFFDF8">Bonjour Mme Morel,<br>il manque une pièce<br>à votre dossier. Vous pouvez<br>l’envoyer ici.</div></div>'
    v=(t-.95)/.3;s+=(f'<div style="left:0;top:0;opacity:{ou(v*2):.2f}">'+tx(290,872,46,'Envoyé sans y penser' if 0 else 'Envoyé automatiquement','I',600)+'</div>' if v>0 else '')+(ok(200,858,72,v,JA) if v>0 else '')
    return s,JA
NOM='Claire Morel'
def m2(t):      # une saisie, trois documents
    n=int(ou((t-.12)/.72)*len(NOM)+.001);z=NOM[:n];c=n<len(NOM) or (t*1.8)%1<.55
    s=tx(56,58,84,'Recopier')+tx(58,196,37,'Nom du client','I',600)+f'<div style="left:40px;top:250px;width:930px;height:128px;border-radius:34px;background:{BC};border:5px solid {K};font:600 60px/116px I;letter-spacing:-.02em;color:{K};padding-left:42px">{z}<span style="display:inline-block;width:4px;height:62px;margin-left:4px;vertical-align:-12px;background:{K};opacity:{1 if c else 0}"></span></div>'
    for i,a in enumerate(('Devis','Planning','Facture')):
        x=40+i*316;s+=b(x,470,298,560,BC,26)+tx(x+30,506,50,a)+b(x+30,574,238,5,K,0)
        q=z.split(' ');s+=f'<div style="left:{x+30}px;top:614px;font:600 46px/1.16 I;letter-spacing:-.02em;color:{BL}">{q[0]}<br>{q[1] if len(q)>1 else ""}</div>'
        if i==1:s+=''.join(b(x+30+(j%4)*62,760+(j//4)*62,50,50,(RS if j==6 and t>.95 else '#ECE6DA'),9) for j in range(12))
        else:s+=''.join(b(x+30,760+j*46,(238,170,210,120)[j],16,'#DDD6C9',8) for j in range(4))
        v=(t-.95-.08*i)/.3
        if v>0:s+=ok(x+206,942,62,v,RS)
    return s,RS
def m3(t):      # le total se calcule
    L=(('Léa',35),('Malo',28),('Inès',21));s=tx(56,58,84,'Compter')+tx(58,196,37,'Heures de la semaine','I',600);T=0.
    for i,(a,n) in enumerate(L):
        u=oo((t-.12-.30*i)/.30);y=256+i*146;T+=n*u;s+=b(40,y,930,128,BC,34)+tx(84,y+40,50,a,'I',600)+b(300,y+42,480,44,'#E3EDF2',22)+(b(300,y+42,max(44,480*n/35*u),44,K,22) if u>.02 else '')+f'<div style="right:84px;top:{y+36}px;font:800 58px/1 B;letter-spacing:-.04em;color:{K}">{round(n*u)}</div>'
    v=(t-1.05)/.3
    return s+b(40,726,930,304,K,40)+tx(88,776,46,'Total','I',600,BC)+f'<div style="left:82px;top:838px;font:800 170px/.9 B;letter-spacing:-.055em;color:{BC}">{round(T)} h</div>'+(ok(840,900,84,v,K,BU) if v>0 else ''),BU
def m4(t):      # un nom, le bon dossier
    z='morel'[:int(ou((t-.1)/.42)*5+.001)];F_=('Atelier Garnier','Mairie, travaux','Morel, Claire','Planning mars','Stock, réserve');s=tx(56,58,84,'Chercher')
    s+=f'<div style="left:40px;top:190px;width:930px;height:128px;border-radius:64px;background:{BC};border:5px solid {K};font:600 60px/114px I;letter-spacing:-.02em;color:{K};padding-left:130px">{z}<span style="display:inline-block;width:4px;height:62px;margin-left:4px;vertical-align:-12px;background:{K};opacity:{1 if t<.6 or (t*1.8)%1<.55 else 0}"></span></div><svg style="left:78px;top:224px" width=64 height=64 fill=none stroke="{K}" stroke-width=7 stroke-linecap=round><circle cx=26 cy=26 r=20 /><path d="M42 42l16 16"/></svg>'
    e=oo((t-.5)/.34)
    for i,a in enumerate(F_):
        if i==2:continue
        y=366+i*136;s+=f'<div style="left:0;top:0;opacity:{1-ou((t-.42)/.2):.2f};transform:translateX({-60*e:.1f}px)">'+b(40,y,930,118,BC,30)+tx(84,y+36,46,a,'I',600)+'</div>'
    y=366+272*(1-e);hh=118+546*e;s+=b(40,y,930,hh,BC,30+6*e)+tx(84,y+36+12*e,46+18*e,F_[2],'I' if e<.02 else 'I',700)
    if e>.3:
        q=ou((e-.3)/.7);s+=f'<div style="left:0;top:0;opacity:{q:.2f}">'+''.join(b(84+i*286,y+168,264,300,('#E4F1D7','#F1ECE1','#E4F1D7')[i],22)+tx(84+i*286+28,y+398,42,a,'I',600)+''.join(b(84+i*286+28,y+206+j*38,(190,140,170)[j],14,K,7,'opacity:.8') for j in range(3)) for i,a in enumerate(('Devis','Photos','Courriers')))+tx(84,y+548,40,'Tout est au même endroit','I',500,'#6f6a62')+'</div>'
    return s,VE
P={}
for n,f in(('m1',m1),('m2',m2),('m3',m3),('m4',m4)):
    for i in range(48):
        s,c=f(i/30);P[f'{n}_{i:02d}']=(W,H,f'<div style="inset:0;background:{c}"></div>'+s)
P['entete']=(2070,200,f'<div style="inset:0;background:#F4ECDD"></div>'+tx(30,44,124,'Aujourd’hui')+f'<div style="right:20px;top:44px;width:112px;height:112px;border-radius:56px;background:{K}"></div>')
async def go():
    async with async_playwright() as pw:
        b_=await pw.chromium.launch();p=await b_.new_page(device_scale_factor=1.2);await p.goto('file:///home/claude/v7/tc/vide.html');await p.set_content(f'<style>{C}</style><div id=x></div>');d=None
        for n,(w,hh,x) in P.items():
            if (w,hh)!=d:await p.set_viewport_size({'width':w,'height':hh});d=(w,hh)
            await p.evaluate('([h,w,k])=>{const e=document.getElementById("x");e.style.cssText=`left:0;top:0;width:${w}px;height:${k}px;overflow:hidden`;e.innerHTML=h;return document.fonts.ready}',[x,w,hh]);await p.screenshot(path=f'tm/{n}.png')
        await b_.close()
asyncio.run(go())
r=lambda n:cv2.resize(cv2.imread(f'tm/{n}.png'),(505,545),interpolation=cv2.INTER_AREA)
cv2.imwrite('a.jpg',np.vstack([np.hstack([r(f'm{k}_{i}') for k in(1,2,3,4)]) for i in('14','47')]))
