"""Guide « La communication communale pendant une absence » : le PDF à télécharger (A4 portrait, huit pages).

    python3 outils/site/guide.py        assets/pj/guide-continuite-communication.pdf (Playwright, Chrome, pypdf)

Même main que le dossier de présentation : le fil traverse les pages, une idée par page, des cartes, pas de tableau.
La page /guide/ (build.py) reprend les mêmes listes : AVANT, SOLUTIONS, RETOUR, LISTE.
"""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lib
import re
from lib import RACINE as R,LOGO,PIC,typo
E,S,L,LP,C,B='#1A1A1A','#F8F5F2','#B8A4FF','#E9E1FF','#FF8A6B','#FFFFFF'
u=lambda p:'file://'+R+p
def pic(n,c):return f'<svg class="pic" viewBox="0 0 200 160" aria-hidden="true" style="stroke:{c}">'+''.join(f'<path d="{d}"/>' for d in PIC[n].split('|'))+'</svg>'
def k(t,d,c='b',p='',x=''):return f'<div class="k {c}">{p}<h3>{t}</h3><p>{d}</p>{x}</div>'
# hauteur du fil d'une page à l'autre (mm)
H=[0,84,66,80,60,84,86,84]
BOUCLE='C40 {a} 86 {a} 124 {a}C160 {a} 195 62 193 38C191 17 167 19 169 40C171 62 200 {b} 216 {b}'
CRETE='C50 {a} 110 {a} 150 {a}C174 {a} 168 22 186 22C202 22 196 {b} 216 {b}'
ANSE='C50 {a} 110 {a} 146 {a}C176 {a} 204 58 202 38C200 20 180 22 180 40C180 58 198 {b} 216 {b}'
DEUX='C40 {a} 84 {a} 112 {a}C140 {a} 164 52 162 34C160 20 145 22 147 36C150 58 188 60 196 38C201 22 186 16 182 28C177 48 192 {b} 216 {b}'
FIG=[BOUCLE,CRETE,ANSE,BOUCLE,CRETE,DEUX]  # choisies selon la longueur du titre : le fil ne passe jamais derrière un texte
def fil(i,c):
    a=H[i];b=H[i+1] if i<7 else 0
    if i==0:d=f'M-6 176C22 206 64 210 98 190C130 171 146 138 168 138C190 138 190 168 170 170C150 171 160 132 184 112C198 100 200 {b} 216 {b}'
    elif i==7:d=f'M-6 {a}C50 {a} 104 {a+2} 132 {a+26}C160 {a+52} 192 134 190 100C188 66 150 74 152 108C154 146 190 168 216 158'
    else:d=f'M-6 {a}'+FIG[i-1].format(a=a,b=b)
    return f'<svg class="fil" viewBox="0 0 210 297" aria-hidden="true"><path d="{d}" fill="none" stroke="{c}" stroke-width="3" stroke-linecap="round"/></svg>'
# textes communs au PDF et à la page /guide/ (build.py)
AVANT=[
 ('Les accès','Identifiants du site, des réseaux, de l’outil d’envoi de lettres, de l’hébergeur.','Un <span class="nw">coffre-fort</span> de mots de passe partagé, jamais un fichier texte','b'),
 ('La charte graphique','Logo en plusieurs formats, couleurs, typographies, gabarits d’affiche et de publication.','Un dossier partagé « Charte »','b'),
 ('Le calendrier','Temps forts des trois prochains mois, bouclage du bulletin, événements récurrents.','Un agenda partagé ou un tableau simple','b'),
 ('Les contacts','Élus référents, imprimeur, presse locale, associations, prestataire du site.','Une fiche dans le dossier','b'),
 ('Le circuit de validation','Qui relit, qui valide, en combien de temps. C’est l’oubli le plus fréquent.','Une page écrite, validée par la direction générale','a'),
 ('Les contenus prêts','Publications programmées, textes récurrents (horaires, démarches).','L’outil de programmation et un dossier « Modèles »','b')]
SOLUTIONS=[
 ('Le relais interne','Accueil, secrétariat, autre service. Pour une absence courte et les informations urgentes.','Une charge ajoutée à un poste déjà occupé, peu de création possible','b'),
 ('L’élu référent','Pour valider et publier ponctuellement sur les réseaux.','Disponibilité variable, confusion possible entre communication institutionnelle et expression politique','b'),
 ('L’intérim du centre de gestion','Pour une absence longue, quand un profil communication est disponible.','Profils rares, délai de recherche, prise en main de la charte et des outils','b'),
 ('Le prestataire externe','Agence, indépendant ou service externalisé. Pour un volume régulier et de la création.','Budget à prévoir, règles de la commande publique, transmission des accès et de la charte','b')]
RETOUR=[(1,'Un point de 30 minutes','Le premier jour : ce qui a été publié, ce qui est en cours, ce qui a été reporté.','e'),(2,'Les demandes en attente','Reçues et non traitées, classées par date d’échéance.','e'),(3,'Les accès modifiés','Mots de passe changés, nouveaux comptes.','e'),(4,'Les retours à suivre','Ceux des habitants et des associations qui méritent une suite.','e')]
LISTE=['Les accès (site, réseaux, lettre d’information) sont dans un <span class="nw">coffre-fort</span> partagé','La charte et les gabarits sont dans un dossier accessible à une deuxième personne','Le calendrier des trois prochains mois est à jour','La date de bouclage du prochain bulletin est connue de tous','Une personne est désignée pour valider pendant l’absence','Les priorités (maintenu, réduit, suspendu) sont écrites','La solution de relais est choisie et son budget prévu','Un point de reprise est fixé au retour']
PG=[]
def pg(ton,t,s,corps,cl=''):PG.append((ton,t,s,corps,cl))
pg('s','','',f'<div class="lo">{LOGO}</div><p class="et">Guide pratique</p><h1>La communication communale<span class="re">pendant une absence</span></h1><div class="cvb"><p>Ce qu’il faut préparer, ce qui doit continuer et les solutions possibles quand la personne chargée de la communication est absente.</p><p>Pour les communes et les petites collectivités. Liste de contrôle en page 7. Libre de diffusion.</p></div><p class="ed">Édition de décembre 2026</p>','cv')
pg('l','Le constat','ce qui s’arrête en premier','<p class="ch">Dans une commune de 2 000 à 10 000 habitants, la communication repose souvent sur une seule personne. Congés, arrêt, congé parental, départ non remplacé : la plupart des canaux s’arrêtent en même temps.</p><div class="g2">'
 +k('Le site et les réseaux','Les publications et les actualités.','e',pic('trou',L))+k('Les affiches','Les annonces des événements des semaines suivantes.','e',pic('trou',L))+k('Les urgences','Travaux, coupures, fermetures, alertes météo.','c',pic('noeud',E))+k('Le bulletin municipal','Son calendrier de bouclage, lui, ne se décale pas.','e',pic('trou',L))
 +'</div><p>Des habitants mal informés, des associations sans relais, et beaucoup à rattraper au retour de l’agent.</p>')
pg('s','Avant l’absence','six éléments à rassembler','<p class="ch">La continuité se prépare une fois, puis se met à jour deux fois par an. Un dossier partagé suffit, si une deuxième personne sait où il se trouve.</p><div class="g2 six">'
 +''.join(k(t,d,c,'',f'<p class="ou"><b>Où le ranger</b>{o}</p>') for t,d,o,c in AVANT)+'</div>')
pg('a','Pendant l’absence','ce qui ne peut pas attendre','<p class="ch">Tout ne doit pas continuer au même rythme. Ce qui est maintenu, réduit ou suspendu se décide avant le départ.</p><div class="g1">'
 +'<div class="k e pr"><h3>Maintenu</h3><div><p><b>Le jour même</b>Travaux, coupures, alertes, fermetures, annonces réglementaires.</p><p><b>Deux à trois semaines avant</b>Affiche et publication des événements déjà programmés par la commune.</p></div></div>'
 +'<div class="k b pr"><h3>Réduit</h3><div><p><b>Une à deux fois par semaine</b>Actualités du site, relais des associations.</p></div></div>'
 +'<div class="k c pr"><h3>Suspendu</h3><div><p><b>Reprise au retour</b>Nouveaux projets, refonte de supports, campagnes.</p></div></div>'
 +'</div><p>Au-delà de trois semaines, le bulletin municipal est le point critique : bouclage, impression et distribution ont des dates fixes. Il faut avancer le bouclage, ou prévoir qui le prend en charge.</p>')
pg('s','Quatre solutions','et leurs limites','<p class="ch">Aucune n’est idéale. Le bon choix dépend de la durée de l’absence et du volume habituel.</p><div class="g2">'
 +''.join(k(t,d,c,'',f'<p class="ou"><b>Limites</b>{o}</p>') for t,d,o,c in SOLUTIONS)
 +'</div><div class="k e"><h3>Dans tous les cas</h3><p>Désigner une seule personne qui valide. Inscrire une ligne « continuité de la communication » au budget primitif. Pour un prestataire, le service des marchés publics indique la procédure selon le montant.</p></div>','so')
pg('l','Au retour','la reprise en quatre points','<p class="ch">Elle se passe mieux quand elle est préparée par la personne qui a assuré le relais.</p><ol class="g1 et4">'
 +''.join(f'<li class="k {c}"><i aria-hidden="true">{i}</i><div><h3>{t}</h3><p>{d}</p></div></li>' for i,t,d,c in RETOUR)
 +'</ol><p>C’est aussi le bon moment pour compléter le dossier de continuité avec ce qui a manqué.</p>')
pg('s','Liste de contrôle','à imprimer, à cocher','<ul class="k b li">'+''.join(f'<li><i aria-hidden="true"></i><span>{t}</span></li>' for t in LISTE)+'</ul>','ls')
pg('e','Un renfort','le temps d’une absence','<p class="ch">Fill est un service de communication externalisé pour les communes, les collectivités et les PME. Relais assure la communication pendant une absence, à la semaine ou au mois.</p><p class="ct"><a href="https://fill.studioes.fr/relais/">fill.studioes.fr/relais</a><a href="mailto:contact@studioes.fr">contact@studioes.fr</a><a href="tel:+33651222107">06 51 22 21 07</a></p><p class="nt">Ce guide est libre de diffusion, sans modification. Fill est un service de Studio ES, en Bretagne.</p>','fin')
TON={'s':L,'l':L,'e':L,'a':S,'c':S}
CSS=f'''@font-face{{font-family:B;font-weight:200 800;src:url({u("assets/f/br.woff2")})}}@font-face{{font-family:U;font-style:italic;font-weight:100 900;src:url({u("assets/f/ur-i.woff2")})}}@font-face{{font-family:I;font-weight:100 900;src:url({u("assets/f/it.woff2")})}}
@page{{size:210mm 297mm;margin:0}}*{{box-sizing:border-box;margin:0;padding:0}}body{{font:500 4.35mm/1.42 I;text-wrap:pretty;color:{E};-webkit-print-color-adjust:exact;print-color-adjust:exact}}ol,ul{{list-style:none}}a{{color:inherit;text-decoration:none}}
.p{{position:relative;width:210mm;height:297mm;overflow:hidden;break-after:page;padding:19mm 17mm 21mm;display:flex;flex-direction:column}}.p:last-child{{break-after:auto}}.t-s{{background:#F1EDE8 url({u("dossier/fond-clair.jpg")}) 0 0/300mm}}.t-l{{background:{LP}}}.t-a{{background:{L}}}.t-e{{background:{E} url({u("dossier/fond-sombre.jpg")}) 0 0/300mm;color:{S}}}
.fil{{position:absolute;inset:0;width:100%;height:100%}}.p>*:not(.fil){{position:relative}}h1,h2{{font:800 17.5mm/.94 B;letter-spacing:-.06em}}h2 .re,h1 .re{{display:block;font:300 14mm/1.1 U;letter-spacing:-.045em;margin-top:1mm}}h3{{font:800 6.6mm/1.04 B;letter-spacing:-.045em}}
.co{{margin-top:auto;display:grid;gap:7mm}}.nw{{white-space:nowrap}}.ch{{font-size:5mm;line-height:1.4;max-width:162mm;letter-spacing:-.005em}}.g1{{display:grid;gap:3.4mm}}.g2{{display:grid;grid-template-columns:1fr 1fr;gap:3.4mm}}
.k{{border-radius:8mm;padding:7mm;display:flex;flex-direction:column;gap:2.4mm}}.k.b{{background:{B}}}.k.e{{background:{E};color:{S}}}.k.a{{background:{L}}}.k.c{{background:{C}}}.t-e .k.e{{background:#2c292b}}.pic{{width:25mm;fill:none;stroke-width:9;stroke-linecap:round;stroke-linejoin:round;margin-bottom:5mm}}
.ou{{margin-top:auto;padding-top:2mm;font-size:3.95mm;line-height:1.36}}.ou b{{display:block;font-weight:750;letter-spacing:-.01em}}.six .k{{padding:6mm 6.4mm}}
.pr{{display:grid;grid-template-columns:44mm 1fr;gap:6mm;padding:8mm}}.pr>div{{display:grid;gap:4mm}}.pr h3{{font-size:8.6mm}}.pr b{{display:block;font-weight:750;font-size:4.7mm;letter-spacing:-.015em}}
.so .k{{padding:6mm 6.6mm}}.so .co{{gap:5mm}}.et4 .k{{flex-direction:row;align-items:center;gap:8mm;padding:6.4mm 8mm}}.et4 i{{font:800 17mm/.8 B;letter-spacing:-.06em;color:{L};width:15mm}}.et4 h3{{margin-bottom:1.2mm}}
.li{{gap:0;padding:4mm 9mm}}.li li{{display:flex;gap:6mm;align-items:center;min-height:19mm;font-size:4.9mm;line-height:1.3}}.li i{{flex:none;width:9mm;height:9mm;border-radius:3mm;background:{LP}}}
.fo{{position:absolute!important;right:17mm;bottom:9mm;font:800 4.2mm/1 B}}.fl{{position:absolute!important;left:17mm;bottom:9mm;font:600 3.7mm/1 I}}
.lo svg{{display:block;height:17mm;width:auto;overflow:visible}}.lg-l1,.lg-l2{{fill:none;stroke-width:96;stroke-linecap:round;stroke-linejoin:round}}.lg-l1{{stroke:{L}}}.lg-l2{{stroke:{C}}}.et{{position:absolute!important;right:0;top:4mm;font-weight:650;font-size:4.6mm}}
.cv .co{{margin:0;height:100%;display:block}}.cv h1{{position:absolute;left:0;top:47mm;font-size:21mm}}.cv h1 .re{{font-size:18mm}}.cvb{{position:absolute;left:0;bottom:16mm;width:112mm;display:grid;gap:4mm;font-size:5mm}}.ed{{position:absolute;left:0;bottom:0;font-weight:650;font-size:4.2mm}}
.ct{{display:grid;gap:2.4mm;font:800 12.4mm/1.06 B;letter-spacing:-.055em}}.nt{{font-size:4mm;opacity:.8}}.fin .nw{{white-space:nowrap}}.ch{{max-width:150mm}}.fin .co{{gap:14mm}}'''
def sec(i,p):
    ton,t,s,c,cl=p
    return f'<section class="p t-{ton} {cl}">{fil(i,TON[ton])}'+(f'<h2>{typo(t)}<span class="re">{typo(s)}</span></h2>' if t else '')+f'<div class="co">{lib.typoh("<div>"+c+"</div>")[5:-6]}</div>'+(f'<p class="fl">fill.studioes.fr</p><p class="fo">{i+1}</p>' if 0<i<7 else '')+'</section>'
def fabrique():
    from playwright.sync_api import sync_playwright
    from pypdf import PdfReader,PdfWriter
    h=f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>La communication communale pendant une absence</title><style>{CSS}</style></head><body>'+''.join(sec(i,p) for i,p in enumerate(PG))+'</body></html>'
    t='/tmp/fill-guide.html';open(t,'w').write(h);f=R+'assets/pj/guide-continuite-communication.pdf'
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path='/usr/bin/google-chrome');x=b.new_page(viewport={'width':794,'height':1123});x.goto('file://'+t);x.emulate_media(media='print');x.evaluate('document.fonts.ready');x.wait_for_timeout(500)
        # rien ne doit toucher le fil du haut ni sortir de la page
        for i,(a,c,d) in enumerate(x.evaluate("[...document.querySelectorAll('.p')].map(p=>{const r=p.getBoundingClientRect(),c=p.querySelector('.co').getBoundingClientRect(),h=p.querySelector('h2');return [Math.round((c.top-r.top)/3.7795),Math.round((c.bottom-r.top)/3.7795),h?Math.round((h.getBoundingClientRect().bottom-r.top)/3.7795):0]})")):print('page',i+1,'contenu de',a,'à',c,'mm, titre jusqu’à',d)
        x.pdf(path=f,width='210mm',height='297mm',print_background=True,tagged=True,outline=True,margin=dict(top='0',right='0',bottom='0',left='0'));b.close()
    r=PdfReader(f);assert len(r.pages)==8,len(r.pages);w=PdfWriter(clone_from=r);w.add_metadata({'/Title':'La communication communale pendant une absence','/Author':'Fill, un service de Studio ES','/Subject':'Guide pratique pour les communes et les petites collectivités'});w.write(f);print(os.path.getsize(f)//1024,'Ko')
if __name__=='__main__':fabrique()
