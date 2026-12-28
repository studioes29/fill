import asyncio
from playwright.async_api import async_playwright
import json,sys
NOM=sys.argv[1];B=json.load(open(f'txt_{NOM}.json'))['B']
C='@font-face{font-family:B;font-weight:200 800;src:url(file:///home/claude/m2/a/br.woff2)}*{margin:0;box-sizing:border-box}body{background:transparent}div{position:absolute}'
async def go():
    async with async_playwright() as pw:
        b=await pw.chromium.launch();p=await b.new_page(viewport={'width':1080,'height':480})
        async def s(h,n):
            open('c.html','w').write(f'<!doctype html><meta charset=utf-8><style>{C}</style>{h}');await p.goto('file:///home/claude/v7/c.html');await p.wait_for_timeout(150);await p.screenshot(path=n,omit_background=True)
        await s('<svg width=1080 height=480 style="position:absolute"><path fill="#15120f" d="M0 36 A48 48 0 0 0 48 84 H930 A48 48 0 0 1 978 132 V432 A48 48 0 0 0 1026 480 H0 Z"/></svg>','t/bande.png')
        for i,(a,c) in enumerate(B):await s(f'<div style="left:72px;top:131px;font:800 103px/1 B;letter-spacing:-.05em;font-variant-ligatures:none;color:#F4ECDD;white-space:nowrap">{a}</div><div style="left:76px;top:270px;font:400 46px/59px B;letter-spacing:-.012em;color:#F4ECDD;white-space:nowrap">{c}</div>',f't/tx_{NOM}{i}.png')
        await b.close()
asyncio.run(go())
