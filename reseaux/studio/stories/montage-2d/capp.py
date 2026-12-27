import asyncio,cv2,numpy as np
from playwright.async_api import async_playwright
async def go():
    async with async_playwright() as pw:
        b=await pw.chromium.launch();p=await b.new_page(viewport={'width':430,'height':764},device_scale_factor=2.5117)
        await p.goto('http://127.0.0.1:8124/');await p.wait_for_timeout(1500)
        await p.add_style_tag(content='.reveal{opacity:1!important;transform:none!important}')
        print(await p.evaluate("[...document.querySelectorAll('#amounts *')].map(e=>e.tagName+':'+e.textContent.trim().slice(0,20)).join('|')"))
        print(await p.evaluate("[...document.querySelectorAll('#cadeau input,#cadeau textarea')].map(e=>e.id+'/'+e.name).join('|')"))
        await p.add_style_tag(path='fp.css');await p.evaluate('document.fonts.ready');v=await p.query_selector('#voucher');await v.evaluate("e=>{e.style.transform='none';e.style.boxShadow='none';e.style.borderRadius='0'}")
        for n,js in (('v50',"[...document.querySelectorAll('#amounts button')][1].click()"),('v100',"[...document.querySelectorAll('#amounts button')][2].click()"),('v100b',"for(const [k,x] of [['gDe','Julie'],['gPour','Thomas'],['gMsg','Joyeux anniversaire']]){const e=document.getElementById(k);e.value=x;e.dispatchEvent(new Event('input',{bubbles:true}))}")):
            await p.evaluate(js);await p.wait_for_timeout(900);await v.scroll_into_view_if_needed();await p.wait_for_timeout(400);await v.screenshot(path=f'a/si/{n}.png')
        await b.close()
asyncio.run(go())
