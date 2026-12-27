import asyncio
from playwright.async_api import async_playwright
B=[('Votre saison','Vous envoyez les dates,<br>les textes et les photos.'),('Le studio crée','L’identité, la brochure,<br>les supports et les photos.'),('L’identité','Un signe, des couleurs,<br>une typographie.'),('La brochure','Mise en page, relectures,<br>suivi d’impression.'),('Les affiches','Une pour la saison,<br>une pour chaque événement.'),('Le site','Agenda, fiches artistes,<br>billetterie.'),('Les publications','Annonces, carrousels,<br>infos pratiques.'),('Les stories','Temps forts, infos,<br>appels à bénévoles.'),('Sur place','Billets, bracelets,<br>signalétique.'),('En photo','La scène, l’ambiance,<br>le public.'),('Votre saison','Une identité,<br>tous vos supports.')]
C='@font-face{font-family:B;font-weight:200 800;src:url(file:///home/claude/m2/a/br.woff2)}*{margin:0;box-sizing:border-box}body{background:transparent}div{position:absolute}'
async def go():
    async with async_playwright() as pw:
        b=await pw.chromium.launch();p=await b.new_page(viewport={'width':1080,'height':480})
        async def s(h,n):
            open('c.html','w').write(f'<!doctype html><meta charset=utf-8><style>{C}</style>{h}');await p.goto('file:///home/claude/v7/c.html');await p.wait_for_timeout(150);await p.screenshot(path=n,omit_background=True)
        await s('<svg width=1080 height=480 style="position:absolute"><path fill="#15120f" d="M0 36 A48 48 0 0 0 48 84 H930 A48 48 0 0 1 978 132 V432 A48 48 0 0 0 1026 480 H0 Z"/></svg>','t/bande.png')
        for i,(a,c) in enumerate(B):await s(f'<div style="left:72px;top:131px;font:800 103px/1 B;letter-spacing:-.05em;font-variant-ligatures:none;color:#F4ECDD;white-space:nowrap">{a}</div><div style="left:76px;top:270px;font:400 46px/59px B;letter-spacing:-.012em;color:#F4ECDD;white-space:nowrap">{c}</div>',f't/tx{i}.png')
        await b.close()
asyncio.run(go())
import cv2,numpy as np
o=cv2.imread('t/bande.png',-1)[...,:3];t=cv2.imread('t/tx4.png',-1);k=t[...,3:]/255.;cv2.imwrite('b.jpg',o*(1-k)+t[...,:3]*k)
