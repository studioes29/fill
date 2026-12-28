import asyncio,subprocess,time
from playwright.async_api import async_playwright
s=subprocess.Popen(['python3','-m','http.server','8177','-d','/home/claude'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
A='http://localhost:8177/m2/a/'
FF=''.join(f"@font-face{{font-family:'Rubik';font-weight:{w};src:url({A}rubik-latin-{w}-normal.woff2)}}" for w in(300,400,500,600,700))+f"@font-face{{font-family:'Instrument Serif';font-style:italic;src:url({A}instrument-serif-latin-400-italic.woff2)}}@font-face{{font-family:'Instrument Serif';font-style:normal;src:url({A}instrument-serif-latin-400-normal.woff2)}}@font-face{{font-family:'Antonio';font-weight:500;src:url({A}antonio-latin-500-normal.woff2)}}@font-face{{font-family:'Antonio';font-weight:700;src:url({A}antonio-latin-700-normal.woff2)}}"
async def go():
    async with async_playwright() as pw:
        b=await pw.chromium.launch();c=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=1.6,is_mobile=True,has_touch=True);p=await c.new_page();import datetime;await p.clock.install(time=datetime.datetime(2027,4,5,10,0))
        await p.goto('http://localhost:8177/repos/piercevaltattoo/',wait_until='load');await p.add_style_tag(content=FF+'.fab{display:none!important}');await p.evaluate('document.fonts.ready.then(()=>1)');await p.wait_for_timeout(2500);await p.screenshot(path='ts/pt0.png')
        async def vue(n,dy=-40):
            await p.evaluate(f"(()=>{{document.documentElement.style.scrollBehavior='auto';const e=document.querySelector('#booker');window.scrollTo(0,window.scrollY+e.getBoundingClientRect().top+({dy}))}})()");await p.wait_for_timeout(900);await p.screenshot(path=f'ts/{n}.png')
        await vue('pt1',-190)
        await p.click('.choice[data-type="piercing"]');await p.wait_for_timeout(700);await p.locator('#pierceOpts button').first.click();await p.wait_for_timeout(300)
        for _ in range(3):
            if await p.locator('.step.on[data-step="date"]').count():break
            await p.evaluate("[...document.querySelectorAll('#booker button')].filter(b=>/Continuer/.test(b.textContent)&&b.offsetParent)[0]?.click()");await p.wait_for_timeout(800)
        await p.wait_for_timeout(600);await vue('pt2',-60)
        d=p.locator('#days button:not([disabled])');print('jours',await d.count());await d.nth(min(6,await d.count()-1)).click();await p.wait_for_timeout(700)
        q=p.locator('#slots button:not([disabled])');print('creneaux',await q.count())
        if await q.count():await q.nth(min(2,await q.count()-1)).click();await p.wait_for_timeout(500)
        await vue('pt3',-60);await b.close()
asyncio.run(go());s.kill()
