from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':390,'height':790},device_scale_factor=3);g.goto('file:///home/claude/tengoku/site.html');g.wait_for_timeout(2500);g.screenshot(path='tel2.jpg',type='jpeg',quality=86);b.close()
