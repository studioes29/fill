import asyncio,cv2,numpy as np
from playwright.async_api import async_playwright
A='file:///home/claude/m2/a/'
C=f"@font-face{{font-family:B;font-weight:200 800;src:url({A}br.woff2)}}@font-face{{font-family:I;font-weight:100 900;src:url({A}it.woff2)}}"+''.join(f"@font-face{{font-family:{n};src:url({A}{f}-latin-400-normal.woff2)}}" for n,f in(('H1','caveat'),('H2','nothing-you-could-do'),('H3','reenie-beanie'),('H4','covered-by-your-grace'),('H5','gochi-hand'),('H6','homemade-apple')))+"*{margin:0;box-sizing:border-box}body{background:transparent}div,svg,span.a{position:absolute;white-space:nowrap}"
def t(x,y,s,f,c,txt,r=0,ex=''):return f'<div style="left:{x}px;top:{y}px;font:{s}px/1 {f};color:{c};transform:rotate({r}deg);transform-origin:0 50%;{ex}">{txt}</div>'
BL,NO,RO='#2b3fae','#2a2826','#c9291f'
grille='<svg width=1000 height=1320 style="left:0;top:0">'+''.join(f'<path d="M{x} 0V1320" stroke="#a9b9d6" stroke-width=1.6 opacity=.75 />' for x in range(20,1000,40))+''.join(f'<path d="M0 {y}H1000" stroke="#a9b9d6" stroke-width=1.6 opacity=.75 />' for y in range(20,1320,40))+'<path d="M120 0V1320" stroke="#e08a8a" stroke-width=3 /></svg>'
barre=lambda x,y,w,r=-1:f'<div style="left:{x}px;top:{y}px;width:{w}px;height:5px;background:{BL};transform:rotate({r}deg);border-radius:3px"></div>'
P={}
L=[('mardi','Jeanne','paddle 12','14 h 10',1),('mardi','Alix M.','gilet + paddle','14 h 20',1),('mardi','Titouan','combi noire','15 h',0),('merc.','Nolwenn','paddle 7','9 h 30 ?',0),('merc.','Malo','gilet 4 (ou 14)','10 h',0),('merc.','Erwan','rend tout ce soir','',0)]
P['cahier']=(1000,1320,'<div style="inset:0;background:#fbfaf5"></div>'+grille+t(150,64,58,'H2',NO,'Nom')+t(430,58,58,'H2',NO,'Matériel',-1)+t(790,66,58,'H2',NO,'Parti')+f'<div style="left:130px;top:140px;width:820px;height:4px;background:{NO}"></div>'+''.join(t(150,196+i*112,68,'H1',BL if i%2==0 else NO,b,-1.5+i*.6)+t(420,194+i*112,66,'H1',BL if i%2==0 else NO,c,1-i*.5)+t(790,198+i*112,62,'H1',NO,d,-1)+(barre(140,232+i*112,800,-.6+i) if e else '') for i,(a,b,c,d,e) in enumerate(L))+t(190,950,150,'H4',RO,'qui a le 42 ?',-4)+f'<svg style="left:180px;top:1080px" width=680 height=60 fill=none stroke="{RO}" stroke-width=8 stroke-linecap=round><path d="M6 34C160 14 420 6 660 22M60 52C220 34 420 30 600 40"/></svg>')
def ligne(y,a,b):return f'<div style="left:80px;top:{y}px;width:840px;height:66px;border-bottom:2px solid #d9d5cc;font:400 32px/62px I;color:#2a2826">{a}<span class=a style="right:0;font-weight:500">{b}</span></div>'
def devis(n,nom,dt,ls,tot):return '<div style="inset:0;background:#fdfcf8"></div>'+t(80,86,40,'I',NO,'Atelier Claire Morvan',0,'font-weight:700')+t(80,138,30,'I','#77726a','Menuiserie, agencement')+t(80,262,58,'B',NO,f'Devis n° {n}',0,'font-weight:800;letter-spacing:-.04em')+t(80,340,34,'I',NO,nom)+t(80,388,30,'I','#77726a',dt)+''.join(ligne(490+i*82,a,b) for i,(a,b) in enumerate(ls))+t(80,940,44,'I',NO,'Total',0,'font-weight:700')+t(660,936,50,'I',NO,tot,0,'font-weight:700')
P['devis1']=(1000,1320,devis('2026-118','M. Paul Marchand','4 janvier',[('Dépose de l’existant','420 €'),('Escalier quart tournant, chêne','5 260 €'),('Rampe et balustres','1 340 €'),('Finition huilée','380 €'),('Pose, deux jours','400 €')],'7 800 €')+t(545,176,112,'H4',RO,'relancer !!',-6)+f'<svg style="left:630px;top:900px" width=300 height=130 fill=none stroke="{RO}" stroke-width=7><path d="M150 10C60 8 10 40 14 70C20 112 120 122 190 116C260 108 290 84 284 54C276 20 210 8 120 18"/></svg>')
P['devis2']=(1000,1320,devis('2026-121','Mme Nadia Roussel','9 janvier',[('Bibliothèque sur mesure','3 150 €'),('Échelle et rail','620 €'),('Pose','560 €')],'4 330 €')+t(570,150,104,'H1',BL,'envoyé ?',-6)+t(600,330,104,'H1',BL,'quand ?',-6))
def tick(titre,ls,tot,dt):return '<div style="inset:0;background:#fcfbf7"></div>'+f'<div style="left:0;top:56px;width:560px;text-align:center;font:800 50px/1 B;letter-spacing:-.03em;color:#222">{titre}</div><div style="left:0;top:118px;width:560px;text-align:center;font:400 24px/1 I;color:#666">{dt}</div>'+''.join(f'<div style="left:44px;top:{196+i*56}px;width:472px;font:500 30px/1 monospace;color:#2a2826">{a}<span class=a style="right:0">{b}</span></div>' for i,(a,b) in enumerate(ls))+f'<div style="left:44px;top:{214+len(ls)*56}px;width:472px;border-top:3px dashed #555;padding-top:26px;font:800 42px/1 monospace;color:#1a1816">TOTAL<span class=a style="right:0">{tot}</span></div>'
P['tick1']=(560,760,tick('Marché couvert',[('Légumes','14,20'),('Fromage','9,80'),('Pain','3,40'),('Poisson','18,60')],'46,00 €','samedi, 10 h 42'))
P['tick2']=(560,640,tick('Station du Bourg',[('Gazole 38 L','62,30'),('Lavage','7,00')],'69,30 €','mardi, 18 h 05'))
P['tick3']=(560,700,tick('Quincaillerie',[('Vis x 200','11,90'),('Peinture','34,50'),('Pinceaux','8,20')],'54,60 €','vendredi, 9 h 20'))
def post(c,txts):return f'<div style="inset:0;background:{c}"></div>'+''.join(txts)
P['po1']=(700,700,post('#F8DC55',[t(60,150,128,'H4',NO,'qui a',-3),t(60,280,128,'H4',NO,'les clés',-3),t(60,410,128,'H4',NO,'du local ?',-3)]))
P['po2']=(700,700,post('#F4A9BE',[t(56,140,150,'H1',BL,'Heures',-4,'font-weight:700'),t(56,280,150,'H1',BL,'de mars',-4,'font-weight:700'),t(56,450,96,'H1',RO,'à recompter',-4)]))
P['po3']=(700,700,post('#A9D8F0',[t(56,150,170,'H5',NO,'Stock',3),t(56,330,150,'H5',RO,'???',3),t(56,500,70,'H5',NO,'voir avec Léa',3)]))
P['po4']=(700,700,post('#C5E8A9',[t(50,170,120,'H3',NO,'Rappeler',-2),t(50,280,120,'H3',NO,'la mairie',-2),t(50,390,120,'H3',NO,'avant jeudi',-2),f'<svg style="left:60px;top:520px" width=500 height=40 fill=none stroke="{RO}" stroke-width=8><path d="M4 24C120 4 300 4 480 20"/></svg>']))
P['po5']=(700,700,post('#FBC08A',[t(50,140,110,'H2',NO,'planning',-3),t(50,270,110,'H2',NO,'version 4',-3),t(50,410,82,'H1',RO,'(la bonne ?)',-3)]))
P['ecran']=(600,1298,f'<div style="inset:0;background:#F4ECDD"></div><svg width=600 height=600 style="left:0;top:290px"><path d="M300 130V470M130 300H470" stroke="#15120f" stroke-width=64 stroke-linecap=round /></svg><div style="left:0;top:900px;width:600px;text-align:center;font:800 86px/1 B;letter-spacing:-.05em;color:#15120f">Votre outil</div>')
async def go():
    async with async_playwright() as pw:
        b=await pw.chromium.launch();p=await b.new_page()
        for n,(w,h,x) in P.items():
            open('co.html','w').write(f'<!doctype html><meta charset=utf-8><style>{C}</style>{x}');await p.set_viewport_size({'width':w,'height':h});await p.goto('file:///home/claude/v7/co.html');await p.evaluate('document.fonts.ready.then(()=>1)');await p.wait_for_timeout(200);await p.screenshot(path=f'to/{n}.png')
        await b.close()
asyncio.run(go())
o=[]
for n in P:
    x=cv2.imread(f'to/{n}.png');q=520/x.shape[0];o.append(cv2.resize(x,None,fx=q,fy=q,interpolation=cv2.INTER_AREA))
A_=np.hstack(o[:6]);B_=np.hstack(o[6:]);w=max(A_.shape[1],B_.shape[1]);f=lambda z:cv2.copyMakeBorder(z,0,0,0,w-z.shape[1],0);cv2.imwrite('a.jpg',np.vstack([f(A_),f(B_)]))
