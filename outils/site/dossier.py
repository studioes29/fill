"""Dossier de présentation de Fill : une seule source pour la page /dossier/ et les deux PDF.

    python3 outils/site/dossier.py          la page
    python3 outils/site/dossier.py --pdf    la page, puis les PDF (Playwright, Chrome, pypdf) :
        assets/pj/fill-dossier-de-presentation.pdf   A4 paysage, à lire et à transmettre
        assets/pj/fill-dossier-imprimeur.pdf         le même, fonds perdus de 3 mm et format de coupe déclaré

Seize pages (multiple de quatre, pour la reliure). Tout est calculé en « --u », un millimètre de la page A4 : la page web
et le papier ont la même mise en page ; sur téléphone, les pages s'empilent sur une colonne. Le fil passe d'une page à
l'autre : il sort à droite à la hauteur où il entre à gauche (liste FIL). Prix et unités viennent de assets/offre.js.
"""
import re,sys,os,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lib
from lib import *
CAT={c['id']:c for c in O['catalogue']};U_={k:v['u'] for k,v in CAT.items()};F_={f['id']:f for f in O['formules']};R_=O['relais']
eur=lambda n:f'{n:,}'.replace(',','\u00a0')+'\u00a0€'
uu=lambda n:f'{n}\u00a0unité'+('s' if n>1 else '')
I=lambda n,alt='',c='':f'<img class="{c}" src="@i/{n}.webp" width="{dim(n)[0]}" height="{dim(n)[1]}" alt="{alt}" loading="lazy" decoding="async">'
def fe(n,l,t,w_,r=0,z=2):
    # un support posé à la main, en millimètres
    return f'<figure class="po{" wb" if WEB(n) and not n.startswith("x-") else ""}" style="--l:{l};--t:{t};--w:{w_};--r:{r}deg;z-index:{z}">{I(n,P[n][3] if n in P else "")}</figure>'
def car(l,c='c2'):return f'<div class="gr {c}">'+''.join(f'<div class="k {k}">{pic(p) if p else ""}<h3>{t}</h3><p>{d}</p></div>' for t,d,p,k in l)+'</div>'
PG=[]
def pg(id_,ton,titre,suite,corps,cl=''):PG.append((id_,ton,titre,suite,corps,cl))
pg('couverture','s','','',f'<div class="cv"><div class="cv-l">{LOGO}</div><h1>Votre communication<span class="re">sans perdre le fil</span></h1><p>Le service de communication externalisé des communes, des collectivités et des PME</p><a class="bt pl tel2" href="@/assets/pj/fill-dossier-de-presentation.pdf" download>Télécharger le PDF {bas}</a></div><div class="gu">'+''.join(voir_ for voir_ in [f'<span class="pn" style="--t:{t};--r:{r}deg">{I(n)}</span>' for n,t,r in (('lz-affiche',4,-3),('ro-recrute',12,2.5),('lz-horaires',15,-2),('ro-affiche',10,3),('x-kakemono',2,-2.5))])+'</div>','couv')
pg('situations','s','Qui publie','quand personne n’a le temps&nbsp;?',car([('Pas de service communication','Le secrétariat ou le dirigeant s’en charge, entre deux dossiers.','noeud','e'),('Un service qui manque de bras','Le bulletin, une grosse période, un reportage : tout arrive en même temps.','plus','a'),('Un poste vide','Recrutement, congé, arrêt : le site et les réseaux s’arrêtent.','trou','e'),('Pas assez pour embaucher','Il y a du travail chaque semaine, mais pas un temps plein.','pause','c')],'c4'))
mail=lambda q,t,c='',i='H',s='':f'<article class="m {c}"><header><i>{i}</i><p><b>{q}</b><span>{s}</span></p></header><p>{t}</p></article>'
fil_i=f'<svg class="fli" viewBox="500 60 860 660"><path stroke="#B8A4FF" d="M560 655C590 540 672 260 732 144C762 74 854 59 860 120C866 234 800 400 660 570C630 620 640 668 710 664C750 662 763 640 788 600"/><path stroke="#FF8A6B" d="M788 600C818 540 900 260 960 144C990 74 1082 59 1088 120C1094 234 1028 400 888 570C858 620 868 668 938 664C1038 660 1088 615 1188 612C1258 610 1288 600 1318 575"/></svg>'
pg('service','a','Vous écrivez','Fill fait le reste',f'<div class="sv"><div class="sv-1">{mail("Hélène, service animation","Bonjour, la fête du port revient samedi 17 et dimanche 18 juillet. Régates, marché, concert, feu d’artifice, et c’est gratuit. Il nous faudrait l’affiche pour la mi-juin. Merci&nbsp;!",s="Affiche de la fête du port")}</div><div class="sv-2">{I("lz-affiche",P["lz-affiche"][3])}</div><div class="sv-3">{I("lz-carre","","w1")}{I("lz-story","","w1")}{I("lz-bandeau","","w2")}</div></div><div class="gr c3 leg"><div><h3>Trois lignes suffisent</h3><p>Une information, une date, une photo. Par mail ou dans votre espace client.</p></div><div><h3>Fill écrit et compose</h3><p>Vous relisez, vous corrigez d’un mot. Rien ne paraît sans votre accord.</p></div><div><h3>Tout part aux bonnes dates</h3><p>Affiche, publication, story, bandeau du site : chaque support à sa place.</p></div></div>','serv')
def moisd(k,l):
    m=MOIS[k];return f'<div class="ms6">'+''.join(f'<figure>{I(n,P[n][3],"" if not WEB(n) else "wb")}<figcaption><b>{d}</b>{P[n][1]}, {uu(P[n][2])}</figcaption></figure>' for d,n in l)+'</div>'
pg('commune','s','Pour une commune','un mois de juillet',moisd('c',[('1<sup>er</sup> juillet','lz-horaires'),('3 juillet','lz-baignade'),('5 juillet','lz-mole'),('6 juillet','lz-mardis'),('8 juillet','lz-lettre'),('10 juillet','lz-affiche')])+f'<p class="nt">Avec les actualités du site, l’agenda, les déclinaisons et le communiqué, ce mois de la commune fictive de Lanvizec compte {uu(35)} : la formule Régulier, {eur(990)}.</p>','mo_')
pg('entreprise','c','Pour une entreprise','un mois de mai',moisd('e',[('3 mai','ro-tomates'),('5 mai','ro-lettre'),('7 mai','ro-affiche'),('12 mai','ro-story'),('18 mai','ro-recrute'),('27 mai','ro-meres')])+f'<p class="nt">Avec quatre autres contenus pour le site et les réseaux, ce mois des Serres Rouvel, entreprise fictive de six salariés, compte {uu(15)} : la formule Essentiel, {eur(490)}.</p>','mo_')
pg('unite','s','Une unité','à quoi elle sert',f'<p class="ch">Vos besoins changent d’un mois à l’autre, le prix ne change pas. Chaque support vaut un nombre d’unités connu d’avance, votre formule en donne un nombre par mois.</p><div class="un">'+''.join(f'<div class="k {c}"><b>{U_[k]}</b><span>{l}</span>{I(n)}</div>' for k,l,n,c in (('post','une publication','ro-meres','e'),('actu','une actualité','x-actu','a'),('news','une lettre d’information','lz-lettre','e'),('affiche','une affiche','lz-affiche','c')))+f'</div><p class="nt">Les unités non utilisées servent le mois suivant, une fois. Au-delà du forfait, {eur(O["unite_sup"])} l’unité, seulement avec votre accord écrit.</p>','unit')
EX={'essentiel':'9&nbsp;publications, 3&nbsp;actualités et 1&nbsp;lettre d’information','regulier':'14&nbsp;publications, 8&nbsp;actualités ou événements, 2&nbsp;lettres d’information, 1&nbsp;affiche et 3&nbsp;déclinaisons','soutenu':'20&nbsp;publications, 16&nbsp;actualités ou événements, 2&nbsp;lettres d’information, 2&nbsp;affiches, 1&nbsp;reportage photo et 6&nbsp;pages de bulletin'}
CO={'essentiel':'Présence entretenue','regulier':'Présence chaque semaine','soutenu':'Production soutenue'}
pg('formules','e','Trois formules','un prix fixe','<div class="gr c3 fo3">'+''.join(f'<div class="k {"r" if i=="regulier" else "s"}"><h3>{F_[i]["nom"]}</h3><p class="su">{CO[i]}</p><p class="px"><b>{eur(F_[i]["prix"])}</b><span>par mois</span></p><p class="uq">{uu(F_[i]["unites"])}</p><p>Par exemple {EX[i]}.</p></div>' for i in ('essentiel','regulier','soutenu'))+'</div><p class="nt">Les mêmes prix pour une commune et pour une entreprise. Premier mois sans engagement. TVA non applicable, art.&nbsp;293&nbsp;B du CGI.</p>')
T=[('Prix par mois',*[eur(F_[i]['prix']) for i in EX],eur(R_['prix_mois'])),('Unités par mois',*[F_[i]['unites'] for i in EX],85),('Demandes courantes','2 jours ouvrés','2 jours ouvrés','1 jour ouvré','1 jour ouvré'),('Créations','5 jours ouvrés','5 jours ouvrés','3 jours ouvrés','3 jours ouvrés'),('Urgences','+1 unité','+1 unité','2 par mois','comprises'),('Reportage photo','non','oui','oui','oui'),('Point de suivi','par trimestre','par mois','tous les 15 jours','par semaine'),('Engagement',*['6 mois, dont 1 libre']*3,'l’absence')]
pg('comparer','s','Les formules','côte à côte','<table><thead><tr><th><span class="sr">Critère</span></th><th>Essentiel</th><th>Régulier</th><th>Soutenu</th><th>Relais</th></tr></thead><tbody>'+''.join('<tr><th scope="row">'+str(r[0])+'</th>'+''.join(f'<td data-n="{n}">{x}</td>' for n,x in zip(('Essentiel','Régulier','Soutenu','Relais'),r[1:]))+'</tr>' for r in T)+'</tbody></table><p class="nt">Toute demande est confirmée sous 24&nbsp;h ouvrées, avec son coût et sa date. Deux allers-retours de corrections par support.</p>','tabl')
pg('relais','l','Le poste est vide','la communication continue',f'<div class="rl_"><div class="rl_m">{mail("Nolwenn, communication","Bonjour, je suis absente jusqu’au 26 juillet. Pour le site, les réseaux et le bulletin, écrivez à Fill.",i="N",s="Réponse automatique")}{mail("Fill","Bien reçu. La lettre de juillet part jeudi, comme prévu.","f",fil_i,"En relais")}<div class="pxx"><p class="px"><b>{eur(R_["prix_semaine"])}</b><span>par semaine, dès deux semaines</span></p><p class="px"><b>{eur(R_["prix_mois"])}</b><span>par mois</span></p></div></div>'+car([('Avant','Relais se prépare à l’avance : un devis prêt, sans date, sans rien payer.','','e'),('Le jour venu','Opérationnel sous 24&nbsp;h après votre accord écrit.','','e'),('Pendant','Demandes courantes en un jour ouvré, un point chaque semaine.','','e'),('Au retour','Accès, fichiers, calendrier, demandes en cours : tout est remis.','','a')])+'</div>')
pg('demande','s','Une demande','quatre messages',f'<div class="qm">{mail("Accueil de la mairie","Lundi on passe aux horaires d’été. Tous les ans, des gens trouvent porte close.","",  "A","lun. 9&nbsp;h&nbsp;12")}{mail("Fill","Bien reçu. Une publication : une unité, prête mercredi.","f",fil_i,"lun. 9&nbsp;h&nbsp;40")}<div class="de-i">{mail("Fill","Voici l’épreuve.","f",fil_i,"mer. 11&nbsp;h&nbsp;05")}{I("lz-horaires",P["lz-horaires"][3])}</div>{mail("Accueil de la mairie","D’accord&nbsp;!","","A","mer. 11&nbsp;h&nbsp;20")}</div><p class="nt">Vous écrivez à fill@studioes.fr ou depuis votre espace client. Vous relisez sur un lien reçu par mail, sans mot de passe.</p>','dem')
pg('espace','a','Votre espace client','tout au même endroit','<div class="es"><figure><img src="captures/nouvelle-supports.jpg" alt="Espace client : choix des supports d’une demande, avec leur coût en unités" loading="lazy"></figure>'+car([('Demander','Le coût s’affiche avant l’envoi.','','s'),('Relire','Un oui, ou un mot à corriger.','','s'),('Suivre','Vos unités, vos dates, vos fichiers.','','s'),('Partager','Élus, collègues et associés, sans supplément.','','s')],'c1')+'</div><p class="nt">Démonstration libre sur fill.studioes.fr/espace</p>','esp')
pg('demarrer','s','Démarrer','sans rien installer',car([('30 <br>minutes','Un échange sur vos canaux et votre volume. Rien à préparer.','','e'),('48&nbsp;h <br>ouvrées','La proposition écrite : formule, contenu d’un mois, prix et dates.','','e'),('24&nbsp;h<br>','Après votre accord, le service est opérationnel.','','e'),('Un mois','Vous jugez sur pièces, et vous pouvez en rester là.','','a')],'c4 gros'))
pg('cadre','e','L’engagement','et le règlement',car([('La durée','Le premier mois est libre. Ensuite, six mois au total, puis de mois en mois avec un mois de préavis.','','s'),('Pour une collectivité','Bon de commande, puis facture mensuelle à terme échu sur Chorus Pro, payable à 30&nbsp;jours.','','s'),('Pour une entreprise','Chaque mois à l’avance, par virement permanent ou par carte. Aucun prélèvement.','','s'),('La règle d’achat',f'Sous 60&nbsp;000&nbsp;€ HT sur la durée du besoin, un marché de services peut se conclure sans mise en concurrence. Sur deux ans : {eur(490*24)}, {eur(990*24)} ou {eur(1890*24)} selon la formule. À confirmer avec votre service des marchés.','','a')]))
import collections
G=collections.OrderedDict((g['id'],(g['nom'],[c for c in O['catalogue'] if c['cat']==g['id']])) for g in O['categories'])
pg('catalogue','l','Les supports','et leurs unités','<div class="cat">'+''.join(f'<div class="k s"><h3>{n}</h3>'+''.join(f'<p><span>{c["nom"]}</span><b>{c["u"]}</b></p>' for c in l)+'</div>' for n,l in G.values() if l)+'</div>','dense')
pg('questions','s','Avant de décider','les questions qui reviennent',car([('Fill remplace-t-il un agent&nbsp;?','Il remplace la production, pas la présence sur place ni les réunions.','','e'),('À qui sont les fichiers&nbsp;?','À vous. Les fichiers sources sont remis et vos accès restent les vôtres.','','e'),('Faut-il écrire les textes&nbsp;?','Non. Quelques lignes suffisent, Fill rédige et vous relisez.','','a'),('Qui répond&nbsp;?','Un seul interlocuteur, du premier échange à la dernière publication.','','e'),('Et hors de Bretagne&nbsp;?','Tout se fait à distance. Au-delà de 40&nbsp;km, les reportages photo sont sur devis.','','e'),('Et pour un seul support&nbsp;?',f'C’est possible, à {eur(O["unite_sup"])} l’unité, sans abonnement.','','c')],'c3'))
pg('contact','e','Parlons','de votre mois',f'<div class="ct"><a href="https://fill.studioes.fr">fill.studioes.fr</a><a href="mailto:contact@studioes.fr">contact@studioes.fr</a><a href="tel:+33651222107">06&nbsp;51&nbsp;22&nbsp;21&nbsp;07</a><a href="https://cal.com/studioes/30min">cal.com/studioes/30min</a></div><p class="nt">Fill est un service de Studio ES, entrepreneur individuel (Ewen Soupault), SIRET 834&nbsp;922&nbsp;486&nbsp;00016. TVA non applicable, art.&nbsp;293&nbsp;B du CGI. Les exemples sont conçus pour des structures fictives.</p>','fin')
assert len(PG)==16,len(PG)
# le fil : hauteur de passage d'une page à l'autre (mm), sous les titres, et une figure dans le coin libre en haut à droite
H=[0,70,72,68,71,69,73,68,70,72,69,71,70,68,66,70]
TON={'s':'#B8A4FF','l':'#B8A4FF','e':'#B8A4FF','a':'#F8F5F2','c':'#F8F5F2'}
FIG=['C60 {a} 120 {a} 168 {a}C212 {a} 252 58 250 34C248 14 218 16 220 38C222 62 268 {b} 303 {b}',
'C70 {a} 130 {a} 178 {a}C214 {a} 206 26 238 26C268 26 262 {b} 303 {b}',
'C60 {a} 130 {a} 170 {a}C204 {a} 226 50 224 32C222 18 204 20 206 34C209 56 252 58 262 36C268 20 250 14 246 26C240 46 268 {b} 303 {b}']
def leFil(i,ton):
    a,b=H[i],(H[i+1] if i<15 else 0)
    if i==0:d=f'M-6 104C40 122 70 126 110 118S196 100 240 108S282 {b} 303 {b}'
    elif i==15:d=f'M-6 {a}C80 {a} 150 {a+4} 186 {a+22}C226 {a+42} 262 120 262 84C262 46 214 54 216 92C218 134 262 150 303 142'
    elif i in(1,8,14):d=f'M-6 {a}C80 {a} 160 {a} 204 {a}C250 {a} 277 50 275 32C273 16 247 18 249 36C251 56 280 {b} 303 {b}' # titres longs
    else:d=f'M-6 {a}'+FIG[(i-1)%3].format(a=a,b=b)
    return f'<svg class="dfl" viewBox="0 0 297 210" preserveAspectRatio="none" aria-hidden="true"><path d="{d}" fill="none" stroke="{TON[ton]}" stroke-width="3.2" stroke-linecap="round"/></svg>'
def sec(i,p):
    id_,ton,t,s,c,cl=p
    return f'<section class="p t-{ton} {cl}" id="{id_}"><div class="pi_">{leFil(i,ton)}'+(f'<h2>{t}<span class="re">{s}</span></h2>' if t else '')+f'<div class="co">{c}</div></div>'+(f'<p class="fol">{i+1}</p>' if 0<i<15 else '')+'</section>'
corps='<div class="doss">'+''.join(sec(i,p) for i,p in enumerate(PG))+'</div><a class="bt pl tel" href="@/assets/pj/fill-dossier-de-presentation.pdf" download>Télécharger le PDF '+bas+'</a>'
CSS=open(ICI+'dossier.css').read()
# fonds déjà teintés : le grain et la couleur dans une seule image, même rendu à l'écran et sur le papier
import numpy as np
for nom,tex,coul,mode in (('fond-clair','t_doux',(241,237,232),'x'),('fond-sombre','t_sombre',(26,26,26),'s')):
    a=np.asarray(Image.open(N+f'assets/n/i/{tex}.webp').convert('RGB')).astype(int);c=np.array(coul);r_=a*c//255 if mode=='x' else 255-(255-a)*(255-c)//255
    os.makedirs(N+'dossier',exist_ok=True);Image.fromarray(r_.astype('uint8')).save(N+f'dossier/{nom}.jpg',quality=82)
DESC='Fill en seize pages : ce que le service produit, les formules et leurs prix, Relais pendant une absence, le démarrage et les conditions.'
lib.page('dossier/index.html','ressources/',corps,ctc='',desc=DESC)
f=N+'dossier/index.html';s=open(f).read()
csp=re.search(r'<meta http-equiv="Content-Security-Policy"[^>]*>',open(N+'questions/index.html').read()).group(0);s=re.sub(r'<meta http-equiv="Content-Security-Policy"[^>]*>',lambda m:csp,s,count=1)
import partage
s=re.sub(r'(<meta (?:property="og:image"|name="twitter:image") content=")[^"]*',r'\1https://fill.studioes.fr/assets/og/dossier.jpg',s);s=re.sub(r'(<meta property="og:image:alt" content=")[^"]*',lambda m:m.group(1)+partage.ALT['dossier/index.html'],s)
s=s.replace('</head>','<link rel="preload" href="../dossier/fond-clair.jpg" as="image"><link rel="stylesheet" href="../dossier/dossier.css?v=10">\n</head>',1).replace('&nbsp;','\u00a0');open(f,'w').write(s);open(N+'dossier/dossier.css','w').write(CSS)
if '--pdf' in sys.argv:
    from playwright.sync_api import sync_playwright
    import subprocess,time
    srv=subprocess.Popen([sys.executable,'-m','http.server','8799','-d',N],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
    # Chrome n'intègre tel quel que le JPEG : les visuels sont convertis le temps de l'impression (PDF quatre fois plus léger)
    import shutil;J=N+'dossier/_j/';os.makedirs(J,exist_ok=True)
    for n in set(re.findall(r'assets/n/i/([\w-]+)\.webp',open(f).read())):Image.open(N+f'assets/n/i/{n}.webp').convert('RGB').save(J+n+'.jpg',quality=88)
    try:
        with sync_playwright() as pw:
            b=pw.chromium.launch(executable_path='/usr/bin/google-chrome')
            for nom,pr in (('fill-dossier-de-presentation',0),('fill-dossier-imprimeur',1)):
                x=b.new_page(viewport={'width':1200,'height':850},reduced_motion='reduce');x.goto('http://localhost:8799/dossier/')
                x.evaluate("p=>{document.documentElement.classList.toggle('fp',!!p);document.querySelectorAll('.doss img').forEach(i=>{i.loading='eager';i.src=i.src.replace(/assets\\/n\\/i\\/([\\w-]+)\\.webp/,'dossier/_j/$1.jpg')})}",pr);x.emulate_media(media='print');x.wait_for_timeout(1800)
                x.evaluate("Promise.all([...document.images].map(i=>i.decode().catch(()=>0)))")
                w,h=(303,216) if pr else (297,210)
                x.pdf(path=N+f'assets/pj/{nom}.pdf',width=f'{w}mm',height=f'{h}mm',print_background=True,tagged=True,outline=True,margin=dict(top='0',right='0',bottom='0',left='0'));x.close()
            b.close()
    finally:srv.terminate();shutil.rmtree(J,ignore_errors=True)
    from pypdf import PdfReader,PdfWriter
    from pypdf.generic import RectangleObject
    for nom in ('fill-dossier-de-presentation','fill-dossier-imprimeur'):
        r=PdfReader(N+f'assets/pj/{nom}.pdf');assert len(r.pages)==16,(nom,len(r.pages));w=PdfWriter(clone_from=r)
        if 'imprimeur' in nom:
            mm=72/25.4
            for q in w.pages:
                W_,H_=float(q.mediabox.width),float(q.mediabox.height);q.bleedbox=RectangleObject([0,0,W_,H_]);q.trimbox=RectangleObject([3*mm,3*mm,W_-3*mm,H_-3*mm])
        w.add_metadata({'/Title':'Fill, votre communication sans perdre le fil','/Author':'Fill, un service de Studio ES'});w.write(N+f'assets/pj/{nom}.pdf');print(nom,len(w.pages),'pages',os.path.getsize(N+f'assets/pj/{nom}.pdf')//1024,'Ko')
