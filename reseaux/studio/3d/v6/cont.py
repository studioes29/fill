import sys,os
from playwright.sync_api import sync_playwright
os.chdir('/home/claude/bilan/v5')
for d,w,N in (('f3',640,288),('f5',600,240)):
    o=f'/home/claude/bilan/v6/k{d[1]}';os.makedirs(o,exist_ok=True)
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=b.new_page(viewport={'width':w,'height':round(w*489/313)},device_scale_factor=1.5);pg.goto(f'file:///home/claude/bilan/v5/{d}.html');pg.wait_for_selector('body[data-ok]');pg.add_style_tag(content='.holo,.sheen{display:none!important}');pg.wait_for_timeout(800)
        for i in range(N): pg.evaluate(f'set({i/24})');pg.screenshot(path=f'{o}/{i:04d}.jpg',type='jpeg',quality=95)
        b.close()
