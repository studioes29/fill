import cv2,numpy as np,asyncio,math
from rec import fr
from playwright.async_api import async_playwright
co=cv2.imread('t/corail.png').astype(np.float32);b=fr(26.4)[:1524].astype(np.float32);Y,X=np.mgrid[0:1524,0:1080]
li=222+.285*(X-347);a=((X>690)&(Y<li-10)).astype(np.float32);a=cv2.GaussianBlur(a,(0,0),6)*(Y<li-6)
co=co*(1-a[...,None])+b*a[...,None]
m=((X>700)&(Y>=li-14)&(Y<660)).astype(np.uint8)*255
s=cv2.resize(co.astype(np.uint8),(270,381),interpolation=cv2.INTER_AREA);z=cv2.inpaint(s,cv2.resize(m,(270,381),interpolation=cv2.INTER_NEAREST),5,cv2.INPAINT_TELEA);z=cv2.resize(cv2.GaussianBlur(z,(0,0),3),(1080,1524),interpolation=cv2.INTER_CUBIC);q=cv2.GaussianBlur(m,(0,0),5)[...,None]/255.
co=co*(1-q)+z*q;co=cv2.copyMakeBorder(np.clip(co,0,255).astype(np.uint8),0,0,40,40,cv2.BORDER_REFLECT);co[-46:]=co[-92:-46][::-1];co[:16]=co[16:32][::-1];cv2.imwrite('t/corail.png',co)
def bas(t,n):
    x=fr(t);x=x[:1520];e=cv2.GaussianBlur(np.repeat(x[-12:].mean(0,keepdims=True),400,0).astype(np.float32),(0,0),25);cv2.imwrite(f't/{n}.png',np.vstack([x,e.astype(np.uint8)]))
bas(31.4,'ph2');bas(32.4,'ph3')
NA='#1a1c4f';NV='#22255f';JA='#FBE15A';CO='#FA6A50';ME='#C6ECD6';LV='#C9BFF2'
F="@font-face{font-family:C;src:url(/usr/share/fonts/truetype/crosextra/Carlito-Regular.ttf)}*{box-sizing:border-box}body{margin:0;background:transparent}div,img,b,span,i{position:absolute}"
D=[('Sam. 3 octobre','Ouverture de saison','Tout public','gratuit'),('Ven. 9 octobre','Louve Majeure','Rock, post-punk','10 à 16 €'),('Sam. 17 octobre','Noémie Karval','Chanson','10 à 16 €'),('Ven. 6 novembre','Sayo et le Collectif Mangrove','Afro-jazz','15 à 22 €'),('Sam. 14 novembre','Kéza','Rap','10 à 16 €'),('Sam. 28 novembre','Dolmen Solaire','Stoner, doom','10 à 16 €'),('Ven. 4 décembre','Fest-noz amplifié','Trad à danser','7 à 12 €'),('Sam. 12 décembre','Soute Club #1','Électro','7 à 12 €'),('Sam. 16 janvier','Hellé & The Low Tide','Folk','10 à 16 €'),('Ven. 22 janvier','Vélodrome','Synth-pop','10 à 16 €'),('Sam. 13 février','La Réplique','Chanson punk','7 à 12 €'),('Mer. 17 février','Petit Orage','Ciné-concert','6 €'),('Ven. 26 mars','Lame de fond #1','Temps fort','20 €'),('Sam. 27 mars','Lame de fond #2','Temps fort','20 €'),('Ven. 9 avril','Orchestre Minuscule','Jazz','10 à 16 €'),('Sam. 17 avril','Ligne de Flottaison','Reggae, dub','10 à 16 €'),('Ven. 21 mai','Tremplin Soute 2027','La finale','gratuit'),('Sam. 12 juin','La Soute prend le quai','Fête de clôture','gratuit')]
rows=''.join(f'<div style="left:80px;top:{262+i*58}px;width:840px;height:58px;border-bottom:1.5px solid #cfccc6"><span style="left:0;top:15px">{a}</span><b style="left:215px;top:15px">{b}</b><span style="left:560px;top:15px">{c}</span><span style="right:0;top:15px">{d}</span></div>' for i,(a,b,c,d) in enumerate(D))
P={'doc1':(1000,1400,f'<div style="inset:0;background:#fbfaf7;font:25px/1 Carlito,sans-serif;color:#2a2825;white-space:nowrap"><b style="left:80px;top:96px;font-size:46px">Programmation 2026-2027</b><span style="left:80px;top:160px;font-size:27px;color:#6c6861">La Soute, scène de musiques actuelles</span>{rows}</div>'),
'doc2':(1000,1400,'<div style="inset:0;background:#fbfaf7;font:29px/1.45 Carlito,sans-serif;color:#2a2825"><b style="left:80px;top:90px;font-size:44px;white-space:nowrap">La saison est bouclée</b><div style="left:80px;top:170px;width:820px;color:#6c6861;font-size:26px">De : La Soute &nbsp; À : Studio ES<br>Pièces jointes : dates, textes, photos</div><div style="left:80px;top:290px;width:830px">Bonjour,<br><br>La programmation est bouclée, voici de quoi commencer : les dates et les tarifs, les textes des artistes et leurs photos.<br><br>Il manque la biographie de Vélodrome, elle arrive dans la semaine.<br><br>Bonne lecture, et à lundi pour en parler.</div></div>'),
'noir':(1500,1940,'<div style="inset:0;background:#15120f"></div><img src="file:///home/claude/m2/a/mono.png" style="left:570px;top:745px;width:360px">'),
}
def disque(n,w,fond,anneau,trous,k=1000,txt=''):
    r=k/2;o=f'<svg width={k} height={k} viewBox="-500 -500 1000 1000" style="position:absolute;left:0;top:0"><rect x=-500 y=-500 width=1000 height=1000 fill="{fond}"/>{txt}</svg>';return (k,k,o)
riv=lambda R,r,c:''.join(f'<circle cx="{R*math.cos(math.radians(22.5+45*i)):.1f}" cy="{R*math.sin(math.radians(22.5+45*i)):.1f}" r="{r}" fill="{c}"/>' for i in range(8))
P['d_anneau']=disque('a',1,JA,0,0,1400,f'<circle r=500 fill="{JA}"/><circle r=352 fill="{NA}"/>{""}'+riv(426,0,NA));
P['d_anneau']=disque('a',1,JA,0,0,1400,f'<circle r=500 fill="{JA}"/>'+riv(0,0,NA))
P['c_rivet']=disque('r',1,NA,0,0,200,'')
for n,c in(('c_na',NA),('c_co',CO),('c_lv',LV),('c_me',ME),('c_ja',JA)):P[n]=(200,200,f'<div style="inset:0;background:{c}"></div>')
P['nuit']=(400,500,f'<div style="inset:0;background:{NV}"></div>');P['jaune']=(400,500,'<div style="inset:0;background:#F6DC4E"></div>')
# gros plan du billet perce et carte de fin a hublot
P['g_bi']=(2000,2000,f'<svg width=2000 height=2000 viewBox="-1000 -1000 2000 2000" style="position:absolute"><rect x=-1000 y=-1000 width=2000 height=2000 fill="#F3DB55"/><circle r=430 fill="#1d1c48"/><circle r=368 fill="none"/>{riv(318,30,"#F3DB55")}<circle r=218 fill="#1d1c48"/></svg>')
P['g_bi']=(2000,2000,f'<svg width=2000 height=2000 viewBox="-1000 -1000 2000 2000" style="position:absolute"><rect x=-1000 y=-1000 width=2000 height=2000 fill="#F3DB55"/><circle r=430 fill="#1d1c48"/><circle r=338 fill="#F3DB55"/>{riv(276,27,"#1d1c48")}</svg>')
P['g_an']=(860,860,f'<svg width=860 height=860 viewBox="-430 -430 860 860" style="position:absolute"><circle r=431 fill="#1d1c48"/><circle r=338 fill="#F3DB55"/>{riv(276,27,"#1d1c48")}</svg>')
P['g_carte']=(1252,1956,f'<svg width=1252 height=1956 viewBox="-626 -800 1252 1956" style="position:absolute"><rect x=-626 y=-800 width=1252 height=1956 fill="{NA}"/><circle r=560 fill="{JA}"/><circle r=352 fill="{NA}"/>{riv(456,46,NA)}</svg>')
async def go():
    async with async_playwright() as pw:
        b=await pw.chromium.launch();p=await b.new_page()
        for n,(w,h,x) in P.items():
            open('c.html','w').write(f'<!doctype html><meta charset=utf-8><style>{F}</style>{x}');await p.set_viewport_size({'width':w,'height':h});await p.goto('file:///home/claude/v7/c.html');await p.wait_for_timeout(120);await p.screenshot(path=f't/{n}.png')
        await b.close()
asyncio.run(go())
# masques (rond de decoupe)
def rond(n,w,h,cx,cy,r):
    m=np.full((h,w),255,np.uint8);cv2.circle(m,(int(cx*16),int(cy*16)),int(r*16),0,-1,cv2.LINE_AA,4);cv2.imwrite(f't/m_{n}.png',m)
rond('bi',2000,2000,1000,1000,205);rond('an',860,860,430,430,205);rond('carte',1252,1956,626,800,352)
# petites photos du dossier
k=cv2.imread('t/af_keza.png');cv2.imwrite('t/p_a.png',k[20:700,0:940]);n=cv2.imread('t/af_noemie.png');cv2.imwrite('t/p_b.png',n[:640]);h=cv2.imread('t/pub1.png');cv2.imwrite('t/p_c.png',h[210:455,24:576]);bd=cv2.imread('ref/bd.png');cv2.imwrite('t/bd.png',bd[0:900,330:1170])
