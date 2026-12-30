# La carte du site et des stories, au gabarit exact de 3d/v5/cards.py (313 x 489, rayon 22, lisere 5, encoches 13)
import re,cv2,numpy as np,os
from playwright.sync_api import sync_playwright
ICI=os.path.dirname(os.path.abspath(__file__))+'/'
_s=open(ICI+'../../3d/v5/cards.py').read();CSS=re.search(r"CSS='''(.*?)'''",_s,re.S).group(1).replace('margin:4px','margin:0');FIT=re.search(r"FIT='''(.*?)'''",_s,re.S).group(1)
def carte(image,titre,sous='',onglet='',cls='rare',t=33,larg=1252):
    """rend la face de la carte (BGR), lisere compris ; image : fichier deja cadre a la fenetre (303 x 479)"""
    w=larg//2;lab=f'<div class="lab" style="--t:{t}"><b>{titre}</b>'+(f'<span>{sous}</span>' if sous else '')+'</div>' if titre else '';tb=f'<div class="tab">{onglet}</div>' if onglet else ''
    h=f'<!doctype html><meta charset=utf-8><style>{CSS}.c.rare .in{{background:#171413!important}}</style><div class="c {cls}" style="--w:{w}"><div class="in"><div class="w"><img src="{image}"></div>{tb}{lab}</div></div>{FIT}'
    open(ICI+'_c.html','w').write(h)
    with sync_playwright() as p:
        b=p.chromium.launch();pg=b.new_page(device_scale_factor=2,viewport=dict(width=w,height=round(w*489/313)));pg.goto('file://'+ICI+'_c.html');pg.wait_for_selector('body[data-ok]');pg.wait_for_timeout(200)
        x=cv2.imdecode(np.frombuffer(pg.screenshot(),np.uint8),1);b.close()
    os.remove(ICI+'_c.html');return x
