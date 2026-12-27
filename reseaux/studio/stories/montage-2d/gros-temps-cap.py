# filme le vrai site pas a pas : python3 cap.py <seance>
import asyncio,sys,os,shutil,cv2,numpy as np
from playwright.async_api import async_playwright
PAS='''(dt)=>{const A=window._A||(window._A=new Map());document.getAnimations().forEach(a=>{if(!A.has(a)){a.pause();A.set(a,0)}const n=A.get(a)+dt*1000,e=a.effect.getComputedTiming().endTime;A.set(a,n);if(n>=e)a.finish();else a.currentTime=n});Gav(dt,Math.max(1,Math.round(dt*30)))}'''
async def page(b,w,h,d,hs=''):
    p=await b.new_page(viewport={'width':w,'height':h},device_scale_factor=d);p.on('pageerror',lambda e:print('ERR',e))
    await p.goto('http://127.0.0.1:8123/i2.html'+hs)
    for _ in range(80):
        if await p.evaluate('window.Gpret&&Gpret()'):break
        await p.wait_for_timeout(300)
    await p.wait_for_timeout(600);return p
async def film(nom,p,plan,css=''):
    # plan : liste de (duree a l'ecran, vitesse, action avant)
    os.makedirs('v/'+nom,exist_ok=True);[os.remove(f'v/{nom}/{f}') for f in os.listdir('v/'+nom)]
    if css:await p.add_style_tag(content=css)
    n=0
    for d,v,act in plan:
        if act:
            for x in act if isinstance(act,list) else [act]:await p.evaluate('void('+x+')')
            await p.wait_for_timeout(30)
        if v==0:# avance muette
            for _ in range(round(d*10)):await p.evaluate(PAS+'',.1);await p.wait_for_timeout(5)
            continue
        for _ in range(round(d*30)):
            await p.evaluate(PAS,v/30);await p.wait_for_timeout(8);await p.screenshot(path=f'v/{nom}/{n:03d}.jpg',type='jpeg',quality=93);n+=1
    print(nom,n)
def pl(nom,k=18,w=180):
    L=sorted(os.listdir('v/'+nom));I=[]
    for i in range(k):
        f=L[min(len(L)-1,int(len(L)*(i+.5)/k))];x=cv2.imread(f'v/{nom}/{f}');x=cv2.resize(x,(w,int(x.shape[0]*w/x.shape[1])),interpolation=cv2.INTER_AREA);cv2.putText(x,f[:3],(4,16),0,.5,(80,255,80),1);I.append(x)
    return np.hstack(I)
TL='document.querySelector("#son").style.visibility="hidden"'
CS='#retour,#son{visibility:hidden!important}'
async def go():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        s=sys.argv[1]
        if s in('a','x'):
            p=await page(b,390,874,1.6);await film('a',p,[(.55,0,None),(1.15,3.9,None),(2.6,1.75,None)],CS)
        if s in('b','x'):
            p=await page(b,390,874,1.6,'#')
            await p.evaluate("localStorage.setItem('grostemps-vu','-1')");await p.close();p=await page(b,390,874,1.6,'#table');
            await film('b',p,[(3,0,TL),(3,0,'GFN.maison()'),(.1,1,None),(.95,2.6,'Gentrer(3)'),(.42,1.7,None),(.62,2.5,'Gessuie()'),
              (.2,1,["GFN.resa()"]),(.17,1,"document.querySelector('[name=nom]').value='Zoé'"),(.2,1,"document.querySelector('[name=tel]').value='06 39 98 12 24'"),(1.7,2.5,"document.querySelector('form').requestSubmit()"),
              (.95,2.8,'GFN.maison()')],CS)
        if s in('c','x'):
            p=await page(b,390,874,1.6,'#');await p.evaluate("localStorage.setItem('grostemps-vu','-1')");await p.close();p=await page(b,390,874,1.6,'#odile')
            await film('c',p,[(2,0,TL),(.45,1,None),(.42,1,"[...document.querySelectorAll('#touches button')].find(b=>b.dataset.n=='2').click()"),(.42,1,"[...document.querySelectorAll('#touches button')].find(b=>b.dataset.n=='5').click()"),(.42,1,"[...document.querySelectorAll('#touches button')].find(b=>b.dataset.n=='1').click()"),
              (.75,2.9,"document.querySelector('[data-o=\"1\"]').click()"),(.2,5,None),(1.5,3.6,"GV.salle.ecrire(['fest-noz','au bourg','à 21 h'].flatMap((x,i)=>window.GT.M.traits(x,74,140+i*100,94)),5.6,window.GT.T,3000)")],CS)
        if s in('d','x'):
            p=await page(b,540,960,2,'#');await p.evaluate("localStorage.setItem('grostemps-vu','-1')");await p.close();p=await page(b,540,960,2,'#table')
            css='#bas,#plaque,#son,#retour{opacity:0!important}'
            await film('d',p,[(3,0,None),(3,0,'GFN.maison()'),(1,0,'Gchanger(0)'),(.7,1,None),(.8,2.6,'Gchanger(1)'),(.8,2.6,'Gchanger(2)'),(1.0,2.6,'Gchanger(5)')],css)
        if s in('e',):
            p=await page(b,540,960,2,'#');await p.evaluate("localStorage.setItem('grostemps-vu','-1')");await p.close();p=await page(b,540,960,2,'#table')
            css='#bas,#plaque,#son,#retour{opacity:0!important}'
            await film('e',p,[(3,0,None),(3,0,'GFN.maison()'),(1,0,'Gveut([0,0,0,0,0])'),(.5,1,None),(.42,1,'Gveut([0,0,0,1,0])'),(.42,1,'Gveut([1,0,0,1,0])'),(1.4,1,'Gveut([1,0,1,1,0])')],css)
        await b.close()
    S=[pl(x) for x in ('a','b','c','d','e') if os.path.isdir('v/'+x) and (s==x or s=='x')];w=max(x.shape[1] for x in S);cv2.imwrite('g.jpg',np.vstack([np.pad(x,((0,0),(0,w-x.shape[1]),(0,0))) for x in S]))
asyncio.run(go())
