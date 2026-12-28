import asyncio,cv2,glob
from playwright.async_api import async_playwright
C='@font-face{font-family:B;font-weight:200 800;src:url(file:///home/claude/m2/a/br.woff2)}*{margin:0;box-sizing:border-box}body{background:transparent}div,svg{position:absolute}'
def msg(ini,nom,txt,fond,enc):
    return f'''<div style="inset:0;background:#FFFDF8"></div><div style="left:72px;top:66px;width:112px;height:112px;border-radius:56px;background:{fond};color:{enc};font:800 46px/112px B;letter-spacing:-.04em;text-align:center">{ini}</div><div style="left:216px;top:92px;font:700 50px/1.2 B;letter-spacing:-.03em;color:#15120f;white-space:nowrap">{nom}</div><div style="left:72px;top:232px;font:500 66px/84px B;letter-spacing:-.028em;color:#15120f;white-space:nowrap">{txt}</div>'''
P={'msg1':(760,560,msg('L','Mairie de Lanvizec','La fête du port, c’est<br>les 17 et 18 juillet.<br>Il faut l’annoncer.','#1a2fd0','#fff')),
'msg2':(760,560,msg('SR','Serres Rouvel','On ouvre nos portes<br>samedi 22 mai.<br>Il faut le faire savoir.','#e4402b','#fff'))}
fi='<g fill="#000"><path d="M100 700V262C100 158 168 90 274 90H300V214H282C246 214 224 236 224 274V700Z"/><rect x="18" y="330" width="282" height="104" rx="8"/><rect x="360" y="330" width="124" height="370" rx="8"/><circle cx="422" cy="178" r="72"/></g>'
P['fi']=(1500,2160,f'<svg width=1500 height=2160 viewBox="0 0 500 720"><rect width=500 height=720 fill="#fff"/>{fi}</svg>')
async def go():
    async with async_playwright() as pw:
        b=await pw.chromium.launch();p=await b.new_page()
        for n,(w,h,x) in P.items():
            open('c.html','w').write(f'<!doctype html><meta charset=utf-8><style>{C}</style>{x}');await p.set_viewport_size({'width':w,'height':h});await p.goto('file:///home/claude/v7/c.html');await p.evaluate('document.fonts.ready.then(()=>1)');await p.wait_for_timeout(200);await p.screenshot(path=f'tf/{n}.png')
        await b.close()
asyncio.run(go())
x=cv2.imread('tf/fi.png',0);cv2.imwrite('tf/m_fi.png',255-x)
I='/home/claude/repos/fill/assets/n/i/'
for n in('lz-affiche','lz-baignade','lz-bandeau','lz-carre','lz-horaires','lz-lettre','lz-mardis','lz-mole','lz-story','s-affiche-m','ro-affiche','ro-dbandeau','ro-dcarre','ro-dstory','ro-lettre','ro-meres','ro-recrute','ro-story','ro-tomates','x-voeux'):
    x=cv2.imread(I+n+'.webp');print(n,x.shape[:2]);cv2.imwrite(f'tf/{n}.jpg',x,[1,95])
