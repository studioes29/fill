"""Images des mails de Fill et de Studio ES : bandeaux d'en-tête et cartes de signature.
Les messageries en mode sombre recolorent le HTML mais jamais les images : chaque bandeau et chaque signature est donc
une feuille complète, coins arrondis et fond transparent, qui reste juste sur n'importe quel fond.

  python3 outils/mail/images.py [dossier de studioes.fr]

Sorties (taille double) :
  assets/mail/entete.png                                         600 x 180
  assets/mail/sig-{haut,tel,site,coin,rdv}.png                     500 x 150
  <studioes.fr>/images/mail/entete.png et sig-*.png                mêmes formats
Le texte du mail reste du vrai texte : les bandeaux ne portent que la marque."""
import base64, sys, io
import imagequant
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

ICI = Path(__file__).resolve().parents[2]
ES = Path(sys.argv[1] if len(sys.argv) > 1 else "/home/claude/site")
FILL = "http://localhost:8793/assets"
SITE = "http://localhost:8772"

POL = lambda b: "".join(f"@font-face{{font-family:{n};src:url({b}/{f});font-weight:100 900;font-style:{s}}}"
      for n, f, s in (("Br", "br.woff2", "normal"), ("It", "it.woff2", "normal"), ("Ur", "ur-i.woff2", "italic")))
LOGO = lambda c="#1A1A1A": f'<svg class="lg" viewBox="10 4 1364 716"><g fill="{c}"><path d="M100 700V262C100 158 168 90 274 90H300V214H282C246 214 224 236 224 274V700Z"/><rect x="18" y="330" width="282" height="104" rx="8"/><rect x="360" y="330" width="124" height="370" rx="8"/><circle cx="422" cy="178" r="72"/></g><g fill="none" stroke-width="96" stroke-linecap="round" stroke-linejoin="round"><path stroke="#B8A4FF" d="M560 655C590 540 672 260 732 144C762 74 854 59 860 120C866 234 800 400 660 570C630 620 640 668 710 664C750 662 763 640 788 600"/><path stroke="#FF8A6B" d="M788 600C818 540 900 260 960 144C990 74 1082 59 1088 120C1094 234 1028 400 888 570C858 620 868 668 938 664C1038 660 1088 615 1188 612C1258 610 1288 600 1318 575"/></g></svg>'
ES_L = lambda c: f'<svg class="es" viewBox="101 57 98 186"><path fill="{c}" fill-rule="evenodd" d="M103.01,59.34h93.97v181.31h-93.97V59.34ZM195.66,60.67h-91.32v178.78h91.32V60.67Z"/><polygon fill="{c}" points="179.42 76.92 179.42 158.43 136.95 158.43 136.95 174.56 179.42 174.56 179.42 223.32 120.58 223.32 120.58 207.07 163.05 207.07 163.05 190.93 120.58 190.93 120.58 142.05 163.05 142.05 163.05 125.92 120.7 125.92 120.58 109.55 163.05 109.55 163.05 93.3 120.58 93.3 120.58 76.92 179.42 76.92"/></svg>'

BASE = "*{box-sizing:border-box;margin:0}html,body{background:transparent}.c{position:relative;overflow:hidden}svg{display:block;position:absolute}"

# ---------- un bandeau par marque, le même pour tous les messages ----------
CORDE = Path(sys.argv[2] if len(sys.argv) > 2 else "/tmp/w/co/corde-b.png")
def entete_fill():
    t = io.BytesIO(); Image.open(CORDE).resize((1200, 900), Image.LANCZOS).save(t, "PNG"); u = base64.b64encode(t.getvalue()).decode()
    return f"""<style>{BASE}.c{{width:600px;height:180px;border-radius:30px;background:#E9E1FF url({FILL}/n/i/t_doux.webp) 0 0/760px;background-blend-mode:multiply;clip-path:inset(0 round 30px)}}.lg{{left:32px;top:58px;height:64px}}img{{position:absolute;left:176px;top:-76px;width:500px;display:block;transform:rotate(33deg)}}</style>
<div class="c" id="c"><img src="data:image/png;base64,{u}">{LOGO()}</div>"""

def entete_es():
    return f"""<style>{POL(SITE+'/f')}{BASE}.c{{width:600px;height:180px;border-radius:30px;clip-path:inset(0 round 30px);background:url({SITE}/accueil/mat-creme.webp) 0 0/760px}}
.es{{left:32px;top:50px;height:80px}}p{{position:absolute;left:108px;top:36px;white-space:nowrap;font:800 104px/1 Br;letter-spacing:-.055em;color:#141414}}p i{{font:italic 200 94px/1 Ur;letter-spacing:-.05em;margin-left:.02em}}</style>
<div class="c" id="c">{ES_L('#141414')}<p>Studio ES</p></div>"""

# ---------- signatures : 500 x 150, l'encoche du bas porte le rendez-vous, comme sur les sites ----------
def signature(m):
    f = m == "fill"
    if f: fond = f"background:#E9E1FF url({FILL}/n/i/t_doux.webp) 0 0/760px;background-blend-mode:multiply"; en, cl = "#1A1A1A", "#F8F5F2"
    else: fond = f"background:url({SITE}/accueil/mat-creme.webp) 0 0/760px"; en, cl = "#141414", "#F0EBDF"
    logo = LOGO() if f else ES_L("#141414")
    metier = "Service de communication externalisé" if f else "Photographie, saisons culturelles, sites et outils"
    site = "fill.studioes.fr" if f else "studioes.fr"
    deco = ('<svg class="fi" viewBox="0 0 500 150" fill="none" stroke-linecap="round" stroke-linejoin="round"><path stroke="#B8A4FF" stroke-width="6" d="M396 -8C392 20 414 36 434 28C454 20 450 -2 434 4C416 12 432 54 466 54C484 54 496 48 512 36"/></svg>' if f else "")
    return f"""<style>{POL((FILL if f else SITE)+'/f')}{BASE}.c{{width:500px;height:150px;border-radius:26px;color:{en};clip-path:inset(0 round 26px)}}.fd{{position:absolute;inset:0;{fond}}}.fi{{inset:0;width:500px;height:150px}}
.lg{{left:26px;top:30px;height:36px}}.es{{left:26px;top:24px;height:58px}}
h1{{position:absolute;left:{122 if f else 76}px;top:{22 if f else 25}px;font:800 27px/1 Br;letter-spacing:-.045em;white-space:nowrap}}h2{{position:absolute;left:{122 if f else 76}px;top:{51 if f else 54}px;font:italic 300 18px/1.2 Ur;letter-spacing:-.02em;white-space:nowrap}}
.l{{position:absolute;top:112px;font:500 14.5px/1 It;letter-spacing:0;word-spacing:.06em;font-variant-numeric:tabular-nums;white-space:nowrap}}
.en{{position:absolute;right:0;bottom:0;width:206px;height:52px;background:{en};color:{cl};border-radius:22px 0 0 0;font:700 14.5px/52px Br;letter-spacing:-.02em;padding-left:24px;white-space:nowrap}}
.en svg{{right:22px;top:19px;width:15px;height:15px;fill:none;stroke:{cl};stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}}
.k{{position:absolute;width:22px;height:22px;background:radial-gradient(circle at 0 0,transparent 21.5px,{en} 22px)}}</style>
<div class="c" id="c"><div class="fd"></div>{deco}{logo}<h1>Ewen Soupault</h1><h2>{metier}</h2><span class="l" id="tel" style="left:26px">06 51 22 21 07</span><span class="l" id="site" style="left:148px">{site}</span>
<span class="k" style="right:206px;bottom:0"></span><span class="k" style="right:0;bottom:52px"></span>
<div class="en" id="rdv">Prendre rendez-vous<svg viewBox="0 0 16 16"><path d="M2 8h12M9.5 3.5L14 8l-4.500 4.500"/></svg></div></div>"""

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    def rendre(html, w, h, base, js=""):
        x = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=2)
        x.goto(base); x.set_content("<!doctype html>" + html); x.evaluate("document.fonts.ready"); js and x.evaluate("()=>{" + js + "}"); x.wait_for_timeout(500)
        im = Image.open(io.BytesIO(x.locator("#c").screenshot(omit_background=True))).convert("RGBA"); x.close(); return im
    def poser(im, f):
        f.parent.mkdir(parents=True, exist_ok=True)
        imagequant.quantize_pil_image(im, dithering_level=1.0, max_colors=256).save(f, optimize=True)
    A, B = ICI / "assets/mail", ES / "images/mail"
    poser(rendre(entete_fill(), 600, 180, "http://localhost:8793/404.html"), A / "entete.png")
    poser(rendre(entete_es(), 600, 180, SITE + "/404.html"), B / "entete.png")
    for m, d, base in (("fill", A, "http://localhost:8793/404.html"), ("studio", B, SITE + "/404.html")):
        im = rendre(signature(m), 500, 150, base)
        # haut 500 x 98, puis la bande du bas : téléphone, site, jonction de l'encoche, rendez-vous
        poser(im, d / "sig.png")
        for n, (a, z) in {"tel": (0, 136), "site": (136, 270), "coin": (270, 294), "rdv": (294, 500)}.items(): poser(im.crop((a * 2, 196, z * 2, 300)), d / f"sig-{n}.png")
        poser(im.crop((0, 0, 1000, 196)), d / "sig-haut.png")
    b.close()
