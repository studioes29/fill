# decors de la story Saisons « la carte s'ouvre »
import re,cv2,numpy as np
from playwright.sync_api import sync_playwright
FF=re.search(r'^FF="(.*)"$',open('/home/claude/r4/tex4.py').read(),re.M)[1].replace('url(','url(../')
PS='file:///home/claude/ps/';I=PS+'s_bat/img/'
Y,N,J,R,K='#F1B334','#062E2A','#A9D9F1','#DF2A22','#FBEED6'
CSS=FF+f"@font-face{{font-family:T;src:url({PS}s_bat/fonts/sansita-latin-900-normal.woff2)}}*{{margin:0;box-sizing:border-box}}.k{{position:relative;overflow:hidden}}.k>*{{position:absolute}}img{{display:block}}"
L=[('Sam. 26 sept.','20 h 30','Les Marées basses'),('Mer. 14 oct.','15 h','Petit Phare'),('Sam. 7 nov.','20 h 30','Dernier car pour Kerlaouen'),('Mer. 25 nov.','15 h','Oust, le loup !'),('Sam. 19 déc.','17 h','Le Bal des moufles'),('Sam. 23 janv.','20 h 30','Madame Personne'),('Mer. 10 fév.','15 h','Carton'),('Sam. 27 fév.','20 h 30','La Part du sel'),('Sam. 20 mars','20 h 30','Vous êtes ici'),('Mer. 7 avril','15 h','Graine de géant'),('Sam. 24 avril','20 h 30','Le Discours du témoin'),('Sam. 22 mai','11 h, 17 h','Pluie d’été')]
W,H=1280,2000
liste=''.join(f'<tr><td>{a}<td>{b}<td>{c}' for a,b,c in L)
photo=lambda f,x,y,w,h,r:f'<div style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({r}deg);background:#fff url({f}) center/cover;border:14px solid #fff"></div>'
def tel(img,mode):
    if mode=='story':e=f'<div style="position:absolute;inset:0;background:#A9D9F1 url({img}) center 58%/100% no-repeat"></div><div style="position:absolute;left:36px;right:36px;top:110px;height:7px;border-radius:4px;background:rgba(255,255,255,.45)"><div style="width:62%;height:7px;border-radius:4px;background:#fff"></div></div><div style="position:absolute;left:36px;top:140px;display:flex;align-items:center;gap:16px;font:600 32px I;color:#fff"><i style="width:60px;height:60px;border-radius:50%;background:{Y} url({I}petite-s.png) center/auto 44px no-repeat"></i>lapetitescene</div>'
    else:e=f'<div style="position:absolute;inset:0;background:#fff"></div><div style="position:absolute;left:30px;top:120px;display:flex;align-items:center;gap:18px;font:600 34px I;color:#111"><i style="width:70px;height:70px;border-radius:50%;background:{Y} url({I}petite-s.png) center/auto 50px no-repeat"></i>lapetitescene</div><img src="{img}" style="position:absolute;left:0;top:216px;width:100%"><div style="position:absolute;left:32px;top:1005px;display:flex;gap:30px"><svg width=62 height=62 viewBox="0 0 24 24" fill="#e23" ><path d="M12 21s-8-5.2-9.6-10C1.2 7 3.4 4 6.7 4 9 4 11 5.300 12 7c1-1.700 3-3 5.300-3 3.300 0 5.500 3 4.300 7C20 15.800 12 21 12 21z"/></svg><svg width=62 height=62 viewBox="0 0 24 24" fill="none" stroke="#111" stroke-width=1.800><path d="M4 20l1.500-4.500A8 8 0 1 1 8.500 18.500z"/></svg><svg width=62 height=62 viewBox="0 0 24 24" fill="none" stroke="#111" stroke-width=1.800><path d="M21 3L10 14M21 3l-7 18-4-7-7-4z"/></svg></div><div style="position:absolute;left:34px;top:1100px;width:80%;height:22px;border-radius:9px;background:#dcdcdc"></div><div style="position:absolute;left:34px;top:1145px;width:58%;height:22px;border-radius:9px;background:#e8e8e8"></div>'
    return f'<div style="inset:0;background:#141416"></div><div style="left:26px;top:26px;right:26px;bottom:26px;border-radius:74px;overflow:hidden">{e}<div style="position:absolute;left:50%;top:26px;width:200px;height:54px;margin-left:-100px;border-radius:30px;background:#141416"></div></div>'
F={
'b1':(W,H,'#FDFCFA',f'<div style="left:110px;top:560px;font:700 92px Arial,Liberation Sans;color:#111">Programmation</div><div style="left:112px;top:676px;font:400 46px Arial,Liberation Sans;color:#444">La Petite Scène, douze spectacles</div><table style="left:104px;top:770px;border-spacing:0;font:400 45px/1 Arial,Liberation Sans;color:#1b1b1b;width:1060px">{liste}</table><style>td{{padding:17px 8px;border-bottom:2px solid #d9d6cf;white-space:nowrap}}</style>'),
'f1':(W,H,'#D9D5CC',''),
'b2':(W,H,Y,''),'f2':(W,H,Y,''),'b3':(W,H,J,''),'f3':(W,H,J,''),'b4':(W,H,N,''),'f4':(W,H,N,''),'b5':(W,H,R,''),'f5':(W,H,R,''),
'b6':(W,H,Y,f'<div style="left:96px;top:300px;font:900 262px/.88 T;letter-spacing:-.015em;white-space:nowrap;color:{N}">La Petite<br>Scène</div>'),'f6':(W,H,Y,''),
't1':(660,1360,'#141416',tel(PS+'s_liv/out/story-04.jpg','story')),'t2':(660,1360,'#141416',tel(PS+'s_liv/out/publication-06.jpg','post')),'t3':(660,1360,'#141416',tel(PS+'s_liv/out/story-02.jpg','story')),
'ph1':(900,1200,'#fff',f'<div style="inset:34px 34px 34px 34px;background:url({PS}s_liv/ph/village.jpg) center/cover"></div>'),
'ph2':(1200,900,'#fff',f'<div style="inset:34px;background:url({PS}s_liv/ph/sardines.jpg) center/cover"></div>'),
'ph3':(900,1200,'#fff',f'<div style="inset:34px;background:url({PS}s_liv/ph/graine.jpg) center/cover"></div>'),
'ph4':(1200,900,'#fff',f'<div style="inset:34px;background:url({PS}s_liv/ph/scene.jpg) center/cover"></div>'),
}
TX=[('Votre programmation','Vous envoyez les dates,<br>les textes et les photos.'),('Une idée','Une grande chaise pour le théâtre,<br>une petite pour les enfants.'),('La brochure','Mise en page, relectures,<br>suivi d’impression.'),('Les affiches','Une pour la saison,<br>une pour chaque spectacle.'),('Les écrans','Publications, stories,<br>bannières, écrans du hall.'),('Votre saison','Une seule idée,<br>sur tous vos supports.')]
if __name__=='__main__':
    with sync_playwright() as p:
        b=p.chromium.launch();pg=b.new_page()
        for n,(w,h,bg,x) in F.items():
            pg.set_viewport_size({'width':w,'height':h});open('th/_.html','w').write(f'<!doctype html><meta charset=utf-8><style>{CSS}</style><div class=k style="width:{w}px;height:{h}px;background:{bg}">{x}</div>');pg.goto('file:///home/claude/r4/th/_.html');pg.evaluate('document.fonts.ready');pg.wait_for_timeout(150);pg.screenshot(path=f'th/{n}.png')
        # textes du bandeau
        pg.set_viewport_size({'width':1080,'height':420})
        for i,(a,c) in enumerate(TX):
            for q,t in(('t',f'<div style="left:72px;top:58px;font:800 92px/1 B;letter-spacing:-.045em;color:#F3E9DA;white-space:nowrap">{a}</div>'),('d',f'<div style="left:74px;top:176px;font:450 45px/1.28 I;letter-spacing:-.02em;color:#F3E9DA;white-space:nowrap">{c}</div>')):
                open('th/_.html','w').write(f'<!doctype html><meta charset=utf-8><style>{CSS}html,body{{background:transparent!important}}</style><div class=k style="width:1080px;height:420px">{t}</div>');pg.goto('file:///home/claude/r4/th/_.html');pg.evaluate('document.fonts.ready');pg.wait_for_timeout(100);pg.screenshot(path=f'th/x{i}{q}.png',omit_background=True)
        open('th/_.html','w').write(f'<!doctype html><meta charset=utf-8><style>*{{margin:0}}body{{background:transparent}}</style><svg width=1080 height=420><path d="M0 420V0H906a56 56 0 0 1 56 56V364a56 56 0 0 0 56 56H1080V420z" fill="#171413"/></svg>');pg.goto('file:///home/claude/r4/th/_.html');pg.screenshot(path='th/bandeau.png',omit_background=True)
