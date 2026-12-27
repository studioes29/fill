"""Images de partage (1200 x 630) : une par page, celle qui s'affiche quand on envoie le lien par mail, SMS ou sur un réseau.

    python3 outils/site/partage.py            toutes
    python3 outils/site/partage.py relais     une seule

Sorties : assets/og/<nom>.jpg (moins de 300 Ko, limite de WhatsApp). lib.tete() branche chaque page sur son image (dictionnaire PAGES).
Même fond, même fil et mêmes supports que le site ; le texte est celui du titre de la page.
"""
import os,sys,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
S,L,LP,C,E,CR='#EDE8DF','#B8A4FF','#E9E1FF','#FF8A6B','#1A1A1A','#F8F5F2'
# page : (fichier, fond, titre, suite, ligne du bas, visuels)
im=lambda n,l,t,w,r=0:('im',n,l,t,w,r)
PAGES={
'index.html':('accueil',S,'Votre<br>communication','sans perdre le fil','Communes, collectivités et PME, dès 490 € par mois',[im('ro-affiche',1010,92,290,5),im('lz-affiche',690,112,312,-3)]),
'collectivites/index.html':('collectivites',S,'La communication<br>de votre commune','tenue chaque mois','Mairies et intercommunalités, dès 490 € par mois',[im('lz-horaires',1000,70,250,4),im('lz-affiche',716,196,282,-4)]),
'entreprises/index.html':('entreprises',C,'La communication<br>de votre entreprise','sans recruter','PME, commerces et artisans, dès 490 € par mois',[im('ro-recrute',1004,64,250,4),im('ro-affiche',728,184,280,-4)]),
'formules/index.html':('formules',E,'Trois formules','un prix fixe','Premier mois sans engagement',['prix']),
'relais/index.html':('relais',LP,'Le poste est vide','la communication<br>continue','Relais, 690 € par semaine',['absence']),
'exemples/index.html':('creations',S,'Ce que vous<br>recevez','support par support','Affiches, publications, lettres, bulletins',[im('x-kakemono',1048,40,180,4),im('ro-affiche',838,300,226,3),im('lz-mole',596,58,226,-4),im('lz-horaires',826,24,216,-2),im('lz-affiche',606,336,222,2)]),
'fonctionnement/index.html':('methode',L,'Un circuit court','quatre messages','Vous écrivez, vous relisez, Fill fait le reste',['message']),
'diagnostic-express/index.html':('bilan',LP,'Votre<br>communication','est-elle à jour ?','Le bilan en une minute, gratuit',['bilan']),
'diagnostic/index.html':('besoin',S,'Votre besoin','en cinq questions','Une formule et un prix, tout de suite',['unites']),
'simulateur/index.html':('simulateur',S,'Composez','votre mois','Ajoutez des supports, le prix suit',['unites']),
'calendrier/index.html':('calendrier',L,'Trois mois','à prévoir ensemble','Votre calendrier de communication, gratuit',[('im','r-calendrier-communication-2027',780,56,404,0)]),
'outils-en-ligne/index.html':('outils',C,'Quatre outils','en libre accès','Gratuits, sans inscription',['fil']),
'ressources/index.html':('ressources',S,'Ressources','à lire et à copier','Guides et modèles gratuits',[im('r-la-com-de-decembre',1010,70,260,4),im('r-kit-voeux-2027',716,150,318,-3)]),
'guide/index.html':('guide',LP,'La communication<br>communale','pendant une absence','Le guide, avec sa liste de contrôle',['guide']),
'dossier/index.html':('dossier',E,'Le dossier de<br>présentation','le service, les prix,<br>la méthode','Seize pages, à lire ou à imprimer',['dossier']),
'contact/index.html':('contact',L,'À vous d’écrire','trois lignes suffisent','Réponse sous 48 h ouvrées, avec un prix',['fil']),
'questions/index.html':('questions',S,'Vos questions','des réponses courtes','Délais, engagement, facturation, fichiers',['fil']),
'espace/index.html':('espace',L,'Votre espace','tout au même endroit','Demander, relire, suivre, partager',['fil']),
}
ALT={k:re.sub('<br>',' ',v[2]+', '+v[3]).replace(' ?','\u00a0?') for k,v in PAGES.items()}
def dessine(noms=None):
    import lib
    from playwright.sync_api import sync_playwright
    R=lib.RACINE;u=lambda p:'file://'+R+p
    css=f'''@font-face{{font-family:B;font-weight:200 800;src:url({u("assets/f/br.woff2")})}}@font-face{{font-family:U;font-style:italic;font-weight:100 900;src:url({u("assets/f/ur-i.woff2")})}}@font-face{{font-family:I;font-weight:100 900;src:url({u("assets/f/it.woff2")})}}
*{{box-sizing:border-box}}body{{margin:0;width:1200px;height:630px;position:relative;overflow:hidden;font:500 26px/1.35 I;color:{E}}}body.n{{color:{CR}}}.tx{{position:absolute;inset:0;background:url({u("assets/n/i/t_doux.webp")}) 0 0/700px;mix-blend-mode:multiply}}body.n .tx{{background-image:url({u("assets/n/i/t_sombre.webp")});mix-blend-mode:screen;opacity:.8}}
.lo{{position:absolute;left:66px;top:62px}}.lo svg{{display:block;height:88px;width:auto;overflow:visible}}.lo .lg-l1,.lo .lg-l2{{fill:none;stroke-width:96;stroke-linecap:round;stroke-linejoin:round}}.lo .lg-l1{{stroke:var(--l1)}}.lo .lg-l2{{stroke:var(--l2)}}.lo .lg-fi{{fill:{E}}}body.n .lo .lg-fi{{fill:{CR}!important}}h1{{position:absolute;left:66px;bottom:138px;margin:0;font:800 72px/.98 B;letter-spacing:-.055em;white-space:nowrap}}h1 i{{display:block;font:300 64px/1.06 U;letter-spacing:-.045em;margin-top:8px}}p.b{{position:absolute;left:66px;bottom:58px;margin:0;font:600 26px/1.2 I;letter-spacing:-.012em}}
.f{{position:absolute;inset:0}}.f path{{fill:none;stroke-width:14;stroke-linecap:round}}.im{{position:absolute;box-shadow:0 26px 44px -20px rgba(26,26,26,.5)}}.im img{{display:block;width:100%}}.im.r{{border-radius:20px;overflow:hidden}}
.pr{{position:absolute;right:56px;top:86px;display:grid;gap:14px;width:470px}}.pr div{{border-radius:34px;background:{CR};color:{E};padding:22px 30px;display:grid;grid-template-columns:1fr auto;align-items:center;height:144px}}.pr div:nth-child(2){{background:{L}}}.pr b{{font:800 38px/1 B;letter-spacing:-.05em}}.pr strong{{font:800 60px/1 B;letter-spacing:-.06em}}.pr span{{font:500 22px I}}.pr em{{font:500 22px I;justify-self:end}}
.m{{position:absolute;border-radius:36px;padding:28px 32px;background:#fff;color:{E};font:500 25px/1.36 I;box-shadow:0 26px 44px -24px rgba(26,26,26,.4)}}.m b{{display:block;font:700 25px/1.2 I;letter-spacing:-.02em;margin-bottom:10px}}.m.f_{{background:{E};color:{CR}}}
.bi{{position:absolute;right:56px;top:70px;width:470px;display:grid;gap:12px}}.bi div{{border-radius:30px;background:#fff;height:90px;padding:0 30px;display:flex;align-items:center;justify-content:space-between;font:800 29px/1 B;letter-spacing:-.045em}}.bi span{{font:650 21px/1 I;letter-spacing:-.01em;border-radius:99px;padding:12px 18px;background:{LP}}}.bi .k span{{background:{C}}}.bi .q{{background:{E};color:{CR}}}.bi .q span{{color:{E}}}
.un{{position:absolute;right:56px;top:76px;width:474px;display:grid;grid-template-columns:1fr 1fr;gap:12px}}.un div{{border-radius:36px;height:232px;padding:26px 30px;display:flex;flex-direction:column;justify-content:space-between;background:{E};color:{CR};font:600 24px/1.15 I}}.un b{{font:800 104px/.8 B;letter-spacing:-.06em}}.un div:nth-child(2){{background:{L};color:{E}}}.un div:nth-child(3){{background:#fff;color:{E}}}.un div:nth-child(4){{background:{C};color:{E}}}'''
    fils={'a':'M640 -30C700 130 840 150 1000 118S1160 74 1240 96','b':'M560 660C700 520 800 470 860 330C920 180 1090 40 1130 170C1166 290 960 330 900 214C850 118 990 -10 1090 -40','c':'M600 -20C640 120 760 180 900 170C1090 156 1190 60 1130 -30','p':'M470 640C560 560 700 560 800 610S1010 640 1240 560'}
    def visuel(v,fond):
        if isinstance(v,tuple):
            _,n,l,t,w,r=v;return f'<div class="im{" r" if n[:2] in("r-",) else ""}" style="left:{l}px;top:{t}px;width:{w}px;transform:rotate({r}deg)"><img src="{u("assets/n/i/"+n+".webp")}"></div>'
        if v=='prix':return '<div class="pr">'+''.join(f'<div><b>{a}</b><strong>{p}&nbsp;€</strong><span>{q} unités</span><em>par mois</em></div>' for a,p,q in (('Essentiel','490',15),('Régulier','990',35),('Soutenu','1&nbsp;890',75)))+'</div>'
        if v=='absence':return '<div class="m" style="left:664px;top:92px;width:450px;transform:rotate(-2deg)"><b>Nolwenn, communication</b>Bonjour, je suis absente jusqu’au 26 juillet. Pour le site, les réseaux et le bulletin, écrivez à Fill.</div><div class="m f_" style="left:744px;top:352px;width:410px;transform:rotate(1.5deg)"><b>Fill</b>Bien reçu. La lettre de juillet part jeudi, comme prévu.</div>'
        if v=='message':return '<div class="m" style="left:600px;top:70px;width:350px;transform:rotate(-2deg)"><b>Accueil de la mairie</b>Lundi on passe aux horaires d’été. Tous les ans, des gens trouvent porte close.</div>'+visuel(im('v-horaires' if 0 else 'lz-horaires',890,262,250,3),fond)+'<div class="m f_" style="left:604px;top:452px;width:262px;transform:rotate(1deg)"><b>Fill</b>Voici l’épreuve.</div>'
        if v=='bilan':return '<div class="bi">'+''.join(f'<div class="{c}">{a}<span>{b}</span></div>' for a,b,c in (('Actualités du site','À jour',''),('Agenda','À jour',''),('Réseaux sociaux','À reprendre','k'),('Lettre d’information','À jour',''),('Votre priorité','Facebook','q')))+'</div>'
        if v=='unites':return '<div class="un"><div><b>1</b>une publication</div><div><b>1</b>une actualité</div><div><b>3</b>une lettre<br>d’information</div><div><b>4</b>une affiche</div></div>'
        if v=='dossier':return ''.join(f'<div class="im" style="left:{l}px;top:{t}px;width:{w}px;transform:rotate({r}deg);border-radius:14px;overflow:hidden"><img src="file:///tmp/fill-og/d-{n:02d}.jpg"></div>' for n,l,t,w,r in ((7,790,40,440,4),(4,700,330,440,2),(1,640,190,430,-3)))
        if v=='guide':return ''.join(f'<div class="im" style="left:{l}px;top:{t}px;width:{w}px;transform:rotate({r}deg);border-radius:14px;overflow:hidden"><img src="file:///tmp/fill-og/g-{n}.jpg"></div>' for n,l,t,w,r in ((2,940,96,330,5),(1,680,84,350,-3)))
        return ''
    os.makedirs('/tmp/fill-og',exist_ok=True);os.makedirs(R+'assets/og',exist_ok=True)
    os.system(f'pdftoppm -r 90 -jpeg {R}assets/pj/fill-dossier-de-presentation.pdf /tmp/fill-og/d; pdftoppm -r 90 -jpeg {R}assets/pj/guide-continuite-communication.pdf /tmp/fill-og/g')
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome');x=b.new_page(viewport={'width':1200,'height':630})
        for ch,(nom,fond,t,s,bas,vis) in PAGES.items():
            if noms and nom not in noms:continue
            nuit=fond==E;fc=CR if fond in(L,C) else L
            fil='b' if vis==['fil'] else 'p' if nom in('formules','bilan','besoin','simulateur') else 'c' if nom in('relais','methode','calendrier') else 'a'
            logo=lib.LOGO
            l1,l2=('#fff' if fond==L else L),('#fff' if fond==C else C)
            h=f'<!doctype html><meta charset="utf-8"><style>{css}</style><body class="{"n" if nuit else ""}" style="background:{fond};--l1:{l1};--l2:{l2}"><div class="tx"></div><svg class="f" viewBox="0 0 1200 630"><path stroke="{fc}" d="{fils[fil]}" style="{"stroke-width:20" if fil=="b" else ""}"/></svg><div class="lo">{logo}</div><h1>{lib.typo(t)}<i>{lib.typo(s)}</i></h1><p class="b">{lib.typo(bas)}</p>{"".join(visuel(v,fond) for v in vis)}'
            open('/tmp/fill-og/p.html','w').write(h);x.goto('file:///tmp/fill-og/p.html');x.evaluate('document.fonts.ready');x.wait_for_timeout(250)
            d=x.evaluate('(()=>{const r=q=>document.querySelector(q).getBoundingClientRect();return [r("h1").right,r("p.b").right,r("h1").top]})()')
            f=R+f'assets/og/{nom}.jpg';q=88
            while True:
                x.screenshot(path=f,type='jpeg',quality=q)
                if os.path.getsize(f)<280_000 or q<60:break
                q-=6
            print(nom,os.path.getsize(f)//1024,'Ko',[round(i) for i in d])
        b.close()
if __name__=='__main__':dessine(sys.argv[1:])
