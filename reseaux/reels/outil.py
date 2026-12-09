"""Outils communs : serveur local, page mobile, planche contact."""
import subprocess, time, json, io
from playwright.sync_api import sync_playwright
from PIL import Image
def serveur(racine, port):
    s = subprocess.Popen(['python3', '-m', 'http.server', str(port)], cwd=racine, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1); return s
def navigateur(p):
    return p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'])
def mobile(b, w=390, h=844, dpr=3):
    cx = b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=dpr, is_mobile=True, has_touch=True, locale='fr-FR', timezone_id='Europe/Paris', reduced_motion='reduce')
    cx.add_init_script("try{sessionStorage.setItem('fil.intro','1');sessionStorage.setItem('at-vu','1')}catch(e){}")
    return cx
def planche(fichiers, sortie, larg=300, col=6):
    ims = [Image.open(f).convert('RGB') for f in fichiers]; ims = [i.resize((larg, round(i.height * larg / i.width))) for i in ims]
    h = max(i.height for i in ims); l = (len(ims) + col - 1) // col
    s = Image.new('RGB', (larg * min(col, len(ims)) + 8 * (min(col, len(ims)) - 1), (h + 8) * l), (40, 40, 40))
    for k, i in enumerate(ims): s.paste(i, ((k % col) * (larg + 8), (k // col) * (h + 8)))
    s.save(sortie, quality=85)
