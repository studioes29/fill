import cv2,numpy as np,asyncio,math
from playwright.async_api import async_playwright
NA='#1a1c4f';JA='#FBE15A';PR='/home/claude/repos/site/projets/la-soute/'
N='/home/claude/v7/f/node_modules/@fontsource-variable/'
F=f"@font-face{{font-family:BS;font-weight:100 900;src:url({N}big-shoulders-display/files/big-shoulders-display-latin-wght-normal.woff2)}}@font-face{{font-family:AR;font-weight:100 900;font-stretch:62% 125%;src:url({N}archivo/files/archivo-latin-standard-normal.woff2)}}*{{box-sizing:border-box}}body{{margin:0;background:transparent}}div,img,b,span,i,svg{{position:absolute;font-style:normal;white-space:nowrap}}"
riv=lambda R,r,c:''.join(f'<circle cx="{R*math.cos(math.radians(22.5+45*i)):.1f}" cy="{R*math.sin(math.radians(22.5+45*i)):.1f}" r="{r}" fill="{c}"/>' for i in range(8))
hub=lambda R,a,b,c:f'<circle r="{R}" fill="{a}"/><circle r="{R*.74}" fill="{b}"/>{riv(R*.61,R*.07,a)}<circle r="{R*.443}" fill="{c}"/>'
etoile=lambda n,R,r,c:f'<polygon fill="{c}" points="'+' '.join(f'{(R if i%2==0 else r)*math.cos(math.pi*i/n-1.5708):.1f},{(R if i%2==0 else r)*math.sin(math.pi*i/n-1.5708):.1f}' for i in range(2*n))+'"/>'
fleur=lambda R,c:f'<circle r="{R*.62}" fill="{c}"/>'+''.join(f'<circle cx="{R*.62*math.cos(k*math.pi/3):.1f}" cy="{R*.62*math.sin(k*math.pi/3):.1f}" r="{R*.4}" fill="{c}"/>' for k in range(6))
def billet(fond,img,pos,nom,sous,date,pl,prix,num,forme,rot=0):
    W,H=1640,648;tx=''.join(f'<b style="left:560px;top:{62+i*128}px;font:800 156px/1 BS;letter-spacing:-1px;color:#1c1a1c">{l}</b>' for i,l in enumerate(nom));y=62+len(nom)*128+34
    dots=''.join(f'<circle cx=1228 cy={14+i*21.4} r=4.6 fill="#7c3b3a" opacity=.8 />' for i in range(30))
    return W,H,f'<div style="inset:0;background:{fond}"></div><div style="left:0;top:0;width:478px;height:648px;overflow:hidden"><img src="file://{img}" style="{pos}"></div>{tx}<span style="left:562px;top:{y}px;font:300 66px/1 BS;color:#1c1a1c">{sous}</span><b style="left:560px;top:470px;font:750 50px/1.04 AR;font-stretch:125%;color:#1c1a1c">{date}</b><svg width=1640 height=648 style="left:0;top:0">{dots}<g transform="translate(1128,520)">{forme}</g><g transform="translate(1434,222)">{hub(132,NA,fond,NA)}</g><rect x=1290 y=440 width=296 height=3 fill="#1c1a1c"/></svg><b style="left:1290px;top:458px;font:700 56px/1 BS;color:#1c1a1c">{prix}</b><b style="right:54px;top:458px;font:700 56px/1 BS;color:#1c1a1c">{pl}</b><span style="left:1292px;top:548px;font:500 28px/1 AR;font-stretch:125%;color:#1c1a1c">N° {num}</span>'
T='/home/claude/v7/t/'
P={'b_keza':billet('#C6ECD6',T+'af_keza.png','height:1360px;left:-250px;top:-30px',['KÉZA'],'PLEINE MARGE','SAM 14 NOV<br>20H30','DEBOUT','16 €','0131',fleur(74,'#4a4fd0')),
'b_noemie':billet('#F9C9A4',T+'af_noemie.png','height:1560px;left:-300px;top:-6px',['NOÉMIE','KARVAL'],'LES HEURES CREUSES','SAM 17 OCT<br>20H30','ASSIS','16 €','0087',fleur(74,'#F0B4C8')),
'b_petit':billet('#FBE15A',T+'nuages.png','height:660px;left:-90px;top:-4px',['PETIT','ORAGE'],'CINÉ-CONCERT','MER 17 FÉV<br>15H','DÈS 4 ANS','6 €','0214',etoile(12,80,58,'#A9C6EE')),
'g_an':(860,860,f'<svg width=860 height=860 viewBox="-430 -430 860 860">{hub(430,NA,"#FBE15A","none")}</svg>'),
'g_carte':(1252,1956,f'<div style="inset:0;background:{NA}"></div><svg width=1252 height=1956 viewBox="-626 -800 1252 1956" style="left:0;top:0">{hub(540,JA,NA,NA)}</svg><div style="left:226px;top:1560px;width:800px;height:181px;background:#F4ECDD;-webkit-mask:url(file:///home/claude/v7/t/logo_a.png) 0 0/100% 100%"></div>')}
# nuages du billet Petit Orage : reprise de la photo d'origine
b=cv2.imread('t/bi_petit.png');k=b[22:-12,4:228];k=cv2.resize(k,None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC);k=cv2.bilateralFilter(k,9,30,9);cv2.imwrite('t/nuages.png',k)
l=cv2.imread(PR+'img/logo.webp',-1);cv2.imwrite('t/logo_a.png',l)
async def go():
    async with async_playwright() as pw:
        br=await pw.chromium.launch();p=await br.new_page()
        for n,(w,h,x) in P.items():
            open('c.html','w').write(f'<!doctype html><meta charset=utf-8><style>{F}</style>{x}');await p.set_viewport_size({'width':w,'height':h});await p.goto('file:///home/claude/v7/c.html');await p.evaluate('document.fonts.ready.then(()=>1)');await p.wait_for_timeout(200);await p.screenshot(path=f't/{n}.png')
        await br.close()
asyncio.run(go())
def rond(n,w,h,cx,cy,r):
    m=np.full((h,w),255,np.uint8);cv2.circle(m,(int(cx*16),int(cy*16)),int(r*16),0,-1,cv2.LINE_AA,4);cv2.imwrite(f't/m_{n}.png',m)
rond('an',860,860,430,430,430*.443);rond('carte',1252,1956,626,800,540*.443);rond('bi',1640,648,1434,222,132*.443*1.04)
# corail : la vraie photo des bracelets, prolongee
x=cv2.imread(PR+'img/bracelets.webp');H=1900;bas=x[690:716].mean(0);bas=cv2.GaussianBlur(bas[None].astype(np.float32),(0,0),60)[0];m=bas.mean(0);k=np.linspace(0,1,H-716)[:,None,None];k=np.clip(k*1.6,0,1);e=bas[None]*(1-k)+m*k
rgn=np.random.default_rng(2).standard_normal((H-716,1180,1)).astype(np.float32);g=cv2.GaussianBlur(rgn,(0,0),.8)[...,None]*4.5;_=x[640:716,20:300].astype(np.float32)-cv2.GaussianBlur(x[640:716,20:300],(0,0),3);e=np.clip(e+g,0,255);o=np.vstack([x[:716],e.astype(np.uint8)]);s=o[700:732].astype(np.float32);
o[704:728]=cv2.addWeighted(o[704:728],.5,cv2.GaussianBlur(o[690:742],(0,0),5)[14:38],.5,0);cv2.imwrite('t/corail.png',o)
# telephones : ecrans des publications et stories, sans le bord
for n in('pub1','pub3','st1','st2','st3'):
    z=cv2.imread(f't/{n}.png')[20:1200,22:578];cv2.imwrite(f't/e_{n}.png',cv2.resize(z,(600,1298),interpolation=cv2.INTER_CUBIC))
# fond du livre
c=cv2.VideoCapture(PR+'mo/pages.mp4');fr=[]
while 1:
    ok,f=c.read()
    if not ok:break
    if len(fr)<400:fr.append(f)
print(len(fr));md=np.median(np.stack(fr[::12]),0).astype(np.uint8);cv2.imwrite('t/pages_med.png',md)
