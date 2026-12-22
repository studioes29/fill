"""Icônes de Fill : le « ll » du logo en corde (corde.jpg). Usage : python3 outils/site/icones.py
Après un changement, augmenter ?v= sur les liens d'icônes."""
import base64, io, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')) + '/'
im = Image.open(R + 'outils/site/corde.jpg')
im = ImageEnhance.Contrast(ImageEnhance.Color(im.convert('RGB')).enhance(1.16)).enhance(1.08)  # teintes rapprochées du corail et du lavande de la charte
a = np.asarray(im).astype(np.float32); H, W = a.shape[:2]
# fond prolongé autour de l'image (icône Android, qui rogne ses bords)
P = 260; bord = np.zeros((H, W), bool); bord[:70] = bord[-60:] = True; bord[:, :60] = True; yy, xx = np.nonzero(bord); s = slice(None, None, 37)
T = lambda x, y: np.stack([np.ones_like(x), x, y], -1)
c, *_ = np.linalg.lstsq(T(xx[s] / W, yy[s] / H), a[yy[s], xx[s]], rcond=None)
Y, X = np.mgrid[0:H + 2 * P, 0:W + 2 * P].astype(np.float32); g = T((X - P).clip(0, W) / W, (Y - P).clip(0, H) / H) @ c + np.random.default_rng(1).normal(0, 1.2, (H + 2 * P, W + 2 * P, 1))
d = np.minimum.reduce([X - P, Y - P, H + P - 1 - Y, np.where(X - P > W / 2, 9e3, 9e3)]).clip(0, 50) / 50; d = d * d * (3 - 2 * d)
b = np.zeros_like(g); b[P:P + H, P:P + W] = a; m = (d * ((X >= P) & (X < P + W)))[..., None]
G = Image.fromarray((g * (1 - m) + b * m).clip(0, 255).astype('uint8'))
def cadre(x, y, c): return G.crop((x + P, y + P, x + c + P, y + c + P))
GRAND, PETIT, ANDROID = cadre(0, 0, 1080), cadre(-35, 60, 960), cadre(-210, -95, 1280)
def tire(q, n, rond=0):
    o = q.resize((n, n), Image.LANCZOS)
    if n <= 96:  # en tout petit, les torons doivent rester lisibles
        o = o.filter(ImageFilter.UnsharpMask(.7, 70, 0))
    if rond:
        k = Image.new('L', (n * 8, n * 8)); ImageDraw.Draw(k).rounded_rectangle((0, 0, n * 8 - 1, n * 8 - 1), n * 8 * rond, fill=255); o = o.convert('RGBA'); o.putalpha(k.resize((n, n), Image.LANCZOS))
    return o
if __name__ == '__main__':
    t = io.BytesIO(); tire(PETIT, 160).save(t, 'WEBP', quality=88)
    v = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><clipPath id="c"><rect width="64" height="64" rx="15"/></clipPath><image width="64" height="64" clip-path="url(#c)" href="data:image/webp;base64,%s"/></svg>' % base64.b64encode(t.getvalue()).decode()
    for d in ('assets/', 'espace/'):
        open(R + d + 'favicon.svg', 'w').write(v)
        for n in (192, 512): tire(GRAND, n, .234).save(R + d + 'icon-%d.png' % n, optimize=True)
        tire(ANDROID, 512).save(R + d + 'icon-512-maskable.png', optimize=True)
    for n in (48, 96): tire(PETIT, n, .234).save(R + 'assets/icon-%d.png' % n)
    for d in ('', 'espace/'): tire(GRAND, 180).save(R + d + 'apple-touch-icon.png', optimize=True)
    L = [tire(PETIT, n, .2) for n in (16, 32, 48)]; L[-1].save(R + 'favicon.ico', format='ICO', sizes=[i.size for i in L], append_images=L[:-1])
