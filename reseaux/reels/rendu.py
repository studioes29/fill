"""rendu.py <nom> [planche] : MP4 30 i/s (ou planche de contrôle de 10 images)."""
import asyncio, sys, os, subprocess, shutil, json
from playwright.async_api import async_playwright
from PIL import Image
async def m(n, planche):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': 1080, 'height': 1920}); await pg.goto(f'file:///home/claude/reels/html/{n}.html'); await pg.wait_for_timeout(1200)
        end = await pg.evaluate('END'); el = await pg.query_selector('#pg'); d = f'/tmp/fr_{n}'; shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
        if planche:
            T = json.load(open(f'/home/claude/reels/html/{n}.json'))['T']; ts = [.2, T[1] - .6] + [(T[i] + T[i + 1]) / 2 for i in range(1, len(T) - 2)] + [T[-2] + .3, end - .1]; ims = []
            for i, t in enumerate(ts):
                await pg.evaluate(f'seek({t})'); await el.screenshot(path=f'{d}/p{i}.png'); ims.append(Image.open(f'{d}/p{i}.png').convert('RGB').resize((270, 480)))
            s = Image.new('RGB', (278 * len(ims), 480), (30, 30, 30))
            for i, im in enumerate(ims): s.paste(im, (i * 278, 0))
            s.save(f'/home/claude/reels/img/{n}-planche.jpg', quality=84)
        else:
            N = int(end * 30)
            for i in range(N):
                await pg.evaluate(f'seek({i / 30})'); await el.screenshot(path=f'{d}/f{i:04d}.jpg', type='jpeg', quality=95)
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '30', '-i', f'{d}/f%04d.jpg', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', f'/home/claude/reels/mp4/{n}.mp4'], check=True)
            await pg.evaluate('seek(0.6)'); await el.screenshot(path=f'/home/claude/reels/img/{n}-couv.jpg', type='jpeg', quality=92); print(n, end, N)
        await b.close()
asyncio.run(m(sys.argv[1], len(sys.argv) > 2))
