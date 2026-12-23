import os
ICI=os.path.dirname(os.path.abspath(__file__))+'/';RACINE=os.path.abspath(ICI+'../..')+'/';BASE=ICI+'base/'
import re,base64,json
F='@/'
N=RACINE
from PIL import Image
def dim(n):
    w,h=Image.open(N+f'assets/n/i/{n}.webp').size;return w,h
old=open(BASE+'index.html').read()
LOGO=re.search(r'<svg viewBox="0 0 1376 720".*?</svg>',old,re.S).group(0)
fl='<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
flg=fl.replace('M5 12h14M13 6l6 6-6 6','M19 12H5M11 6l-6 6 6 6')
bas=fl.replace('M5 12h14M13 6l6 6-6 6','M12 5v14M6 13l6 6 6-6')
def img(n,alt='',extra=''):
    w,h=dim(n);return f'<img src="@i/{n}.webp" width="{w}" height="{h}" alt="{alt}" decoding="async" {extra}>'
# ------------------------------------------------ les deux mois
P={
'lz-horaires':('Horaires d’été de la mairie','Publication',1,'Horaires d’été : la porte bleue de la mairie, son nom peint sur le bois'),
'lz-baignade':('Baignade surveillée','Affiche',4,'Affiche de baignade surveillée : un nageur entouré au crayon rouge, 11 h à 19 h'),
'lz-mole':('Rue du Môle fermée','Publication',1,'Info travaux : un cône de chantier à la place de l’accent de Môle'),
'lz-mardis':('Les mardis du quai','Flyer',3,'Flyer de concerts : un accordéoniste imprimé en deux encres'),
'lz-lettre':('La lettre de juillet','Lettre d’information',3,'Lettre d’information de la Ville de Lanvizec'),
'lz-affiche':('Fête du port','Affiche',4,'Affiche de la Fête du port : des rubans de couleur hissés au mât'),
's-affiche-m':('Fête du port','Affiche',4,'Affiche de la Fête du port dans un abribus'),
'lz-story':('Fête du port, la veille','Story',1,'Story : demain, c’est la fête du port'),
'lz-carre':('Fête du port, le concert','Déclinaison',1,'Publication : 19 h, le concert et le fest-noz'),
'lz-bandeau':('Fête du port, à la une du site','Déclinaison',1,'Bandeau du site pour la Fête du port'),
'ro-tomates':('Pas avant le 13 mai','Publication',1,'Publication : une main tient un jeune plant de tomate, pas avant le 13 mai'),
'ro-lettre':('Mai, c’est maintenant','Lettre d’information',3,'Lettre d’information des Serres Rouvel'),
'ro-affiche':('Portes ouvertes','Affiche',4,'Affiche des portes ouvertes : une grappe de tomates pend du haut de la feuille'),
'ro-story':('Arrivées ce matin','Story',1,'Story : 400 suspensions fleuries arrivées ce matin'),
'ro-recrute':('Il nous manque deux mains','Publication',1,'Offre d’emploi : deux mains gantées plantent un jeune plant'),
'ro-meres':('Fête des Mères','Publication',1,'Publication pour la fête des Mères : un pot d’azalée entre deux mains'),
'ro-dstory':('Portes ouvertes, la veille','Story',1,'Story : demain, portes ouvertes'),
'ro-dcarre':('Portes ouvertes, l’atelier','Déclinaison',1,'Publication : à 15 h, on rempote'),
'ro-dbandeau':('Portes ouvertes, à la une du site','Déclinaison',1,'Bandeau du site pour les portes ouvertes'),
}
# au dos de chaque support : la demande de départ
HF='Bonjour, la fête du port revient samedi 17 et dimanche 18 juillet. Régates, marché, concert à 20 h, feu d’artifice, et c’est gratuit. Il nous faudrait l’affiche avant le 15 juin. Merci !'
AF='Bonjour, samedi 22 mai on ouvre les serres au public : plants de tomates, fleurs, atelier de rempotage avec les enfants. De 10 h à 17 h, entrée libre. Il nous faudrait une affiche pour l’entrée. Merci !'
DOS={'lz-horaires':('Accueil de la mairie','Lundi on passe aux horaires d’été. Tous les ans, des gens trouvent porte close. Il faudrait que ça se voie.'),
'lz-baignade':('Service des sports','Le poste de secours ouvre le 3 juillet à Kerhoas, de 11 h à 19 h, jusqu’au 29 août. On peut avoir une affiche pour la cale et les commerces ?'),
'lz-mole':('Services techniques','On reprend les pavés rue du Môle du 5 au 16. Les voitures passeront par le quai Sainte-Anne. Il faut prévenir les riverains.'),
'lz-mardis':('Service culturel','Quatre concerts gratuits les mardis de juillet, à 19 h sur le quai. Je vous joins les noms des groupes.'),
'lz-lettre':('Secrétariat de la mairie','Pour la lettre de juillet : les mouillages, la fête du port et les travaux. Le reste attendra le mois prochain.'),
**{k:('Hélène, service animation',HF) for k in('lz-affiche','s-affiche-m','lz-story','lz-carre','lz-bandeau')},
'ro-tomates':('Anne, Serres Rouvel','Chaque printemps, on nous rapporte des plants gelés. On peut expliquer qu’il vaut mieux attendre les Saints de glace ?'),
'ro-lettre':('Anne, Serres Rouvel','Les serres sont pleines, on voudrait prévenir nos clients fidèles et glisser la date des portes ouvertes.'),
'ro-story':('Anne, Serres Rouvel','On vient de recevoir 400 suspensions, je vous envoie une photo. En général, ça part vite.'),
'ro-recrute':('Anne, Serres Rouvel','On cherche un saisonnier de juin à août. Pas besoin d’expérience, on lui montrera.'),
'ro-meres':('Anne, Serres Rouvel','Pour la fête des Mères, on ouvre le dimanche matin, de 9 h à 13 h. D’habitude on est fermés, il faut le dire.'),
**{k:('Anne, Serres Rouvel',AF) for k in('ro-affiche','ro-dstory','ro-dcarre','ro-dbandeau')}}
assert set(DOS)==set(P)
ins=lambda t:re.sub(r'(?<=\d) (?=h\b|mai|juin|juillet|août)','\u00a0',t)
DOS={k:(a_,ins(t)) for k,(a_,t) in DOS.items()};P={k:(ins(v[0]),*v[1:]) for k,v in P.items()}
WEB=lambda n:'' if P[n][1] in('Affiche','Flyer') or n.startswith('s-') else ' web'
def un(n):return f'{n} unité'+('s' if n>1 else '')
BELT={'c':['lz-story','lz-horaires','lz-affiche','lz-mole','lz-baignade','lz-mardis','lz-lettre'],'e':['ro-story','ro-tomates','ro-affiche','ro-recrute','ro-meres','ro-lettre','ro-dcarre']}
MOIS={
'c':dict(lieu='Lanvizec, 3 200 habitants',mois='Juillet',form='Régulier',tot=35,prix='990',items=[('1er juillet',['lz-horaires']),('3 juillet',['lz-baignade']),('5 juillet',['lz-mole']),('6 juillet',['lz-mardis']),('8 juillet',['lz-lettre']),('10 juillet',['s-affiche-m']),('La veille et le jour même',['lz-story','lz-carre','lz-bandeau'])],
 aussi=[('5 autres publications',5),('4 actualités sur le site',4),('3 événements à l’agenda',3),('1 communiqué de presse',2),('1 annonce dans les agendas des médias',1),('Page des plages mise à jour',1)]),
'e':dict(lieu='Serres Rouvel, 6 salariés',mois='Mai',form='Essentiel',tot=15,prix='490',items=[('3 mai',['ro-tomates']),('5 mai',['ro-lettre']),('7 mai',['ro-affiche']),('12 mai',['ro-story']),('18 mai',['ro-recrute']),('27 mai',['ro-meres'])],
 aussi=[('2 autres publications',2),('2 actualités sur le site',2)])}
for k,m in MOIS.items():
    s=sum(P[p][2] for _,l in m['items'] for p in l)+sum(u for _,u in m['aussi']);assert s==m['tot'],(k,s)
def voir(n,cl='',lazy=True):
    t,g,u,a=P[n];return f'<button type="button" class="vo {cl}" data-n="{n}" aria-label="Voir en grand : {t}, {g.lower()}"><span class="fe{WEB(n)}">{img(n,a,"loading=lazy" if lazy else "")}</span></button>'
def mois(k):
    m=MOIS[k];o=''
    for d,l in m['items']:
        d=d.replace('1er','1<sup>er</sup>')
        t,g,u,_=P[l[0]];us=sum(P[p][2] for p in l)
        if len(l)>1:t,g='Fête du port, déclinée','Story, publication et bandeau du site'
        o+=f'<li class="it n{len(l)} f-{l[0]}" data-u="{us}"><div class="it-p"><div class="it-s">{"".join(voir(p) for p in l)}</div></div><div class="it-t"><span class="it-d">{d}</span><b>{t}</b><span>{g}</span><span class="it-u">{un(us)}</span></div></li>'
    a=''.join(f'<li data-u="{u}"><span>{t}</span><span>{un(u)}</span></li>' for t,u in m['aussi'])
    return f'''<div class="ms" data-pour="{k}"{' hidden' if k=='e' else ''} data-tot="{m['tot']}">
<ol class="ms-l">{o}<li class="ms-c" aria-hidden="true"><canvas></canvas></li></ol>
<div class="ms-fin"><div class="ms-a"><h3>Et aussi, ce mois-là</h3><ul>{a}</ul></div>
<div class="ms-tt"><p><b>{m['tot']}</b> unités</p><p>La formule {m['form']},<br>{m['prix']}&nbsp;€ par mois.</p><a class="bt pl" href="{F}diagnostic/">Estimer mon besoin {fl}</a></div></div>
<div class="tk" aria-hidden="true"><b>0</b><span>unités sur {m['tot']}</span><i><u></u></i></div></div>'''
# ------------------------------------------------ montage
def mail(k,de,obj,corps):return f'<article class="ml" data-pour="{k}"{" hidden" if k=="e" else ""}><header><i aria-hidden="true">{de[0]}</i><b>{de}</b><span>{obj}</span></header><p>{corps}</p></article>'
w=lambda i,t:f'<mark data-w="{i}">{t}</mark>'
MAILS=mail('c','Hélène, service animation','Affiche de la fête du port',f'Bonjour, la {w(0,"fête du port")} revient {w(1,"samedi 17 et dimanche 18 juillet")}. Régates, marché, {w(2,"concert à 20&nbsp;h")}, feu d’artifice, et c’est {w(3,"gratuit")}. Il nous faudrait l’affiche pour la mi-juin. Merci&nbsp;!')+mail('e','Anne, Serres Rouvel','Portes ouvertes du 22 mai',f'Bonjour, {w(0,"samedi 22 mai")} on ouvre les serres au public : {w(1,"plants de tomates")}, {w(2,"fleurs")}, atelier de {w(3,"rempotage")} avec les enfants. De {w(4,"10&nbsp;h à 17&nbsp;h")}, entrée libre. Il nous faudrait une affiche pour l’entrée. Merci&nbsp;!')
def cou(n,l,t,la,anim,a,b,ex=''):return f'<img class="cc" src="@i/{n}.webp" alt="" data-an="{anim}" data-a="{a}" data-b="{b}" style="left:{l}%;top:{t}%;width:{la}%;{ex}">'
x=lambda px:round(px/10,3);y=lambda px:round(px/14.14,3)
AFC=f'''<div class="af" data-pour="c" style="background:#FFD21F">
<div class="ci-h" data-an="haut" data-a=".17" data-b=".225"><img class="cc" src="@i/c-pav.webp" alt="" data-an="hisse" data-a=".235" data-b=".34" style="left:11.21%;top:5.4%;width:74.5%"></div>
{cou('c-nom',5.14,3.54,22.5,'fond',.20,.24)}{cou('c-t1',5.43,57.74,55.5,'tire',.285,.33)}{cou('c-t2',5.21,69.66,90.79,'tire',.30,.355)}{cou('c-date',70.14,57.74,25.07,'tire',.375,.415)}
{cou('c-p1',5.14,92.04,9.29,'tire',.41,.43)}{cou('c-p2',26.36,92.04,18.93,'tire',.425,.445)}{cou('c-p3',52.07,95.52,21.07,'tire',.44,.465)}{cou('c-p4',78.5,92.04,14.36,'tire',.455,.475)}{cou('c-grat',79.14,4.5,15.86,'tampon',.485,.52)}
<span class="hr" data-an="tire" data-a=".44" data-b=".465"><span class="v1">20 h</span><span class="v2">19 h</span></span>
<svg class="cn" viewBox="0 0 100 60" aria-hidden="true"><path pathLength="1" d="M88 14C66 2 22 3 9 22C-3 41 26 56 56 54C84 52 100 36 91 20C86 11 70 7 52 8"/></svg></div>'''
AFE=f'''<div class="af" data-pour="e" hidden style="background:#F4B8BE">
{cou('m-t1',4.57,43.59,70.29,'tire',.225,.28)}{cou('m-t2',4.71,59.36,91.29,'tire',.255,.32)}{cou('m-tom',42.57,0,56.07,'pend',.30,.40,'transform-origin:52% 0')}
{cou('m-tete',5.29,3.94,15.29,'fond',.17,.23)}{cou('m-date',5,75.52,62.71,'tire',.325,.365)}{cou('m-l1',5.21,85.07,30.64,'tire',.36,.39)}{cou('m-l2',5.21,88.65,25.64,'tire',.39,.42)}{cou('m-l3',5.21,92.44,48.21,'tire',.42,.455)}{cou('m-h',65.86,84.41,16.36,'tire',.455,.485)}{cou('m-lib',75.79,92.34,19.21,'fond',.49,.52)}
<span class="hr" data-an="tire" data-a=".465" data-b=".495"><span class="v1">17 h</span><span class="v2">18 h</span></span>
<svg class="cn" viewBox="0 0 100 60" aria-hidden="true"><path pathLength="1" d="M88 14C66 2 22 3 9 22C-3 41 26 56 56 54C84 52 100 36 91 20C86 11 70 7 52 8"/></svg></div>'''
def dec(k,l):return f'<div class="dc" data-pour="{k}"{" hidden" if k=="e" else ""}>'+''.join(img(n,P[n][3],'loading=lazy') for n in l)+'</div>'
ET=[('Vous écrivez','trois lignes suffisent','Par mail ou dans votre espace client. Le prix est annoncé avant de commencer.'),
('Fill compose','le texte et l’image','Première version sous 5 jours ouvrés, 3 jours en formule Soutenu.'),
('Vous relisez','une correction, un mot','Un seul interlocuteur, du premier message au fichier final.'),
('Fill décline','et publie partout','Story, publication et bandeau du site partent aux bonnes dates.')]
CAP=''.join(f'<li class="cp"><h3>{a}<span class="re">{b}</span></h3><p>{c}</p></li>' for a,b,c in ET)
# ------------------------------------------------ citations (textes d'origine)
def cit(k):
    z=re.search(rf'<div class="cas-g" data-pour="{k}".*?</div>\s*</div>\s*</div>|<div class="cas-g" data-pour="{k}".*?(?=<div class="cas-g"|<div class="w">)',old,re.S).group(0)
    l=re.findall(r'<p class="cas-q">(.*?)</p><p class="cas-a"><span>(.*?)</span>',z);l=l[:8];assert len(l)==8,(k,len(l))
    return f'<ul class="ci" data-pour="{k}"{" hidden" if k=="e" else ""} tabindex="0" aria-label="Ce que disent les {"mairies" if k=="c" else "entreprises"}">'+''.join(f'<li><p>{q}</p><span>{a}</span></li>' for q,a in l)+'</ul>'
FO=[('Essentiel','490',15,'9 publications, 3 actualités et 1 lettre d’information','Présence entretenue','essentiel'),('Régulier','990',35,'14 publications, 8 actualités ou événements, 2 lettres d’information, 1 affiche et 3 déclinaisons','Présence chaque semaine','regulier'),('Soutenu','1&nbsp;890',75,'20 publications, 16 actualités ou événements, 2 lettres d’information, 2 affiches, 1 reportage photo et 6 pages de bulletin','Production soutenue','soutenu')]
FO=[(a,b_,c_,re.sub(r'(?<=\d) (?=\w)','&nbsp;',d),e_,i) for a,b_,c_,d,e_,i in FO]
FOS=''.join(f'<article class="fo{" rare" if i=="regulier" else ""}">'+('<i class="fo-l" aria-hidden="true"><svg viewBox="540 40 800 660" aria-hidden="true"><path class="lg-l1" d="M560 655C590 540 672 260 732 144C762 74 854 59 860 120C866 234 800 400 660 570C630 620 640 668 710 664C750 662 763 640 788 600"/><path class="lg-l2" d="M788 600C818 540 900 260 960 144C990 74 1082 59 1088 120C1094 234 1028 400 888 570C858 620 868 668 938 664C1038 660 1088 615 1188 612C1258 610 1288 600 1318 575"/></svg></i>' if i=='regulier' else '')+f'<div class="fo-i"><h3>{n}</h3><p class="fo-c">{c}</p><p class="fo-p"><b>{pr}<small>&nbsp;€</small></b><span>par mois<br><strong>{u}&nbsp;unités</strong></span></p><p class="fo-e">{e}.</p><a class="bt" href="{F}demande/?formule={i}">Choisir {n} {fl}</a></div></article>' for n,pr,u,e,c,i in FO)
CH=lambda c='':f'<div class="ch {c}" role="group" aria-label="Vous êtes"><button type="button" data-v="c" aria-pressed="true"><span class="ch-t"><small>Vous êtes</small><b>une collectivité</b></span><span class="ch-n"><small>Ou bien</small><b>collectivité&nbsp;?</b></span><img src="@i/lz-affiche.webp" alt="" width="760" height="1075"></button><button type="button" data-v="e" aria-pressed="false"><span class="ch-t"><small>Vous êtes</small><b>une entreprise</b></span><span class="ch-n"><small>Ou bien</small><b>entreprise&nbsp;?</b></span><img src="@i/ro-affiche.webp" alt="" width="760" height="1075"></button></div>'
CHIPS={'c':[('Une affiche','une\u00a0affiche'),('Les réseaux sociaux','les réseaux sociaux'),('Le bulletin','le bulletin municipal'),('Un remplacement','un\u00a0remplacement'),('Toute la communication','toute la communication')],'e':[('Une affiche','une\u00a0affiche'),('Les réseaux sociaux','les réseaux sociaux'),('Une lettre aux clients','une lettre aux clients'),('Un remplacement','un\u00a0remplacement'),('Toute la communication','toute la communication')]}
PU=''.join(f'<div class="pu" data-pour="{k}"{" hidden" if k=="e" else ""}>'+''.join(f'<button type="button" aria-pressed="false" data-t="{t}">{l}</button>' for l,t in v)+'</div>' for k,v in CHIPS.items())
NAV=[('Formules','formules/'),('Relais','relais/'),('Créations','exemples/'),('Méthode','fonctionnement/'),('Ressources','ressources/')]
NAVD={'formules/':'À l’année, dès 490 € par mois','relais/':'Le temps d’une absence','exemples/':'Ce que Fill fabrique','fonctionnement/':'De la demande à la publication','ressources/':'Guides et modèles gratuits'}

VW=f'''<dialog class="vw" aria-label="Support en grand"><button type="button" class="vw-x" aria-label="Fermer"><svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button><div class="vw-f"><div class="vw-r"><img alt=""></div><div class="vw-v"><b></b><p></p></div></div><div class="vw-l"><p><b></b><span></span></p><button type="button" class="vw-t" aria-pressed="false">Voir la demande de départ</button></div></dialog>'''
HEAD=lambda nav:f'''<header class="nh" id="haut"><div class="nwr"><a class="nl" href="{F}" aria-label="Fill, accueil">{LOGO}</a><nav aria-label="Menu principal">{nav}</nav><a class="nh-e" href="{F}espace/">Espace client</a><a class="nbt" href="{F}contact/">Rendez-vous</a></div></header>'''
MENU=f'''<button type="button" class="nr" hidden aria-label="Revenir à la page précédente"><svg viewBox="0 0 26 26" aria-hidden="true"><path d="M22 13H4M11 5.5L3.5 13L11 20.5"/></svg><span></span></button>
<button type="button" class="nb" aria-label="Ouvrir le menu" aria-expanded="false"><svg viewBox="0 0 26 26" aria-hidden="true"><path d="M3 9.5H23"/><path d="M9 16.5H23"/></svg></button>
<dialog class="nmn" aria-label="Menu"><div class="nm-i"><button type="button" class="nm-x" aria-label="Fermer le menu"><svg viewBox="0 0 26 26" aria-hidden="true"><path d="M5 5L21 21M21 5L5 21"/></svg></button>
<svg class="nm-f" viewBox="0 0 400 800" preserveAspectRatio="xMaxYMid slice" aria-hidden="true"><path pathLength="1" d="M430 236C340 250 272 330 306 424C330 490 412 478 400 420C386 358 300 420 302 522C304 616 372 648 430 636"/></svg>
<nav aria-label="Menu">{''.join(f'<a href="{F}{u}">{t}<small>{NAVD[u]}</small></a>' for t,u in NAV)}</nav>
<div class="nm-b"><a class="nbt" href="{F}contact/#rdv">Prendre rendez-vous {fl}</a><p><a href="{F}diagnostic/">Estimer mon besoin</a><a href="{F}espace/">Espace client</a><a href="mailto:contact@studioes.fr">contact@studioes.fr</a><a href="tel:+33651222107">06&nbsp;51&nbsp;22&nbsp;21&nbsp;07</a></p></div></div></dialog>'''
FOOT=f'''<footer class="nf"><div class="nwr"><div class="ng"><svg viewBox="0 60 1376 680" aria-hidden="true"><g class="ng-f"><path d="M100 700V262C100 158 168 90 274 90H300V214H282C246 214 224 236 224 274V700Z"/><rect x="18" y="330" width="282" height="104" rx="8"/><rect x="360" y="330" width="124" height="370" rx="8"/><circle cx="422" cy="178" r="72"/></g><g class="ng-l"><path class="ng-1" pathLength="1" d="M560 655C590 540 672 260 732 144C762 74 854 59 860 120C866 234 800 400 660 570C630 620 640 668 710 664C750 662 763 640 788 600"/><path class="ng-2" pathLength="1" d="M788 600C818 540 900 260 960 144C990 74 1082 59 1088 120C1094 234 1028 400 888 570C858 620 868 668 938 664C1038 660 1088 615 1188 612C1258 610 1288 600 1318 575"/></g></svg><button type="button" class="ng-b" aria-label="Tirer sur le fil"></button></div>
<nav aria-label="Pied de page"><a href="{F}formules/">Formules</a><a href="{F}relais/">Relais</a><a href="{F}exemples/">Créations</a><a href="{F}fonctionnement/">Méthode</a><a href="{F}collectivites/">Collectivités</a><a href="{F}entreprises/">Entreprises</a><a href="{F}ressources/">Ressources</a><a href="{F}espace/">Espace client</a></nav>
<p class="nf-b"><span>Un service de <a href="https://studioes.fr">Studio ES</a>, en Bretagne</span><a href="{F}questions/">Questions</a><a href="{F}outils-en-ligne/">Outils</a><a href="{F}conditions/">Conditions</a><a href="{F}mentions-legales/">Mentions légales</a></p></div></footer>'''
CONTACT=f'''<section class="fi" id="contact"><div class="w"><div class="fi-t"><h2>À vous d’écrire<span class="re">trois lignes suffisent</span></h2><p>Un seul interlocuteur vous répond, sous 48&nbsp;h ouvrées, avec un prix.</p></div>
<form class="fm" novalidate><header><span class="fm-l">{LOGO}</span><p><b>À Fill</b><span>contact@studioes.fr</span></p></header>
<p class="fm-q" id="fm-q">De quoi avez-vous besoin&nbsp;?</p>{PU}
<label class="sr" for="fm-m">Votre message</label><textarea id="fm-m" rows="3"></textarea>
<div class="fm-b"><button type="submit" class="bt pl">Envoyer {fl}</button></div></form>
<ul class="fi-a"><li><a href="{F}contact/"><b>Réserver 30 minutes</b><span>En visio ou au téléphone</span>{fl}</a></li><li><a href="{F}diagnostic/"><b>Estimer mon besoin</b><span>Quelques questions, une formule</span>{fl}</a></li><li><a href="tel:+33651222107"><b>06&nbsp;51&nbsp;22&nbsp;21&nbsp;07</b><span>En semaine</span>{fl}</a></li></ul></div></section>'''

import os
O=json.JSONDecoder().raw_decode((lambda s:s[s.index('{'):])(open(RACINE+'assets/offre.js').read()))[0]['offre']
AR=fl
def contact(h='À vous d’écrire',re_='trois lignes suffisent',lead='Un seul interlocuteur vous répond, sous 48&nbsp;h ouvrées, avec un prix.',n='h2',coche=(),liens=None):
    c=CONTACT.replace('<h2>À vous d’écrire<span class="re">trois lignes suffisent</span></h2><p>Un seul interlocuteur vous répond, sous 48&nbsp;h ouvrées, avec un prix.</p>',f'<{n}>{h}<span class="re">{re_}</span></{n}><p>{lead}</p>')
    c=c.replace('<form class="fm" novalidate>','<form class="fm" novalidate action="https://nfnbseonwgmtouxsaajd.supabase.co/functions/v1/formulaire" method="post">')
    c=c.replace('id="fm-m" rows="3"','id="fm-m" name="message" rows="3"')
    c=c.replace('<div class="fm-b">','''<div class="fm-c"><label><span>Votre nom</span><input name="nom" autocomplete="name" maxlength="120"></label><label><span>Votre adresse mail</span><input name="email" type="email" autocomplete="email" maxlength="160"></label></div><label class="miel" aria-hidden="true">Ne pas remplir <input name="_honey" tabindex="-1" autocomplete="off"></label><p class="fm-er" role="alert" hidden></p>
<div class="fm-b"><p>Vos informations servent uniquement à vous répondre. <a href="@/mentions-legales/#donnees">Données personnelles</a></p>''')
    c=c.replace('href="@/contact/"','href="@/contact/#rdv"')
    for x in coche:c=c.replace(f'aria-pressed="false" data-t="{x}"',f'aria-pressed="true" data-t="{x}"')
    if liens:c=re.sub(r'<ul class="fi-a">.*?</ul>','<ul class="fi-a">'+''.join(f'<li><a href="{u}"><b>{t}</b><span>{d}</span>{fl}</a></li>' for t,d,u in liens)+'</ul>',c,flags=re.S)
    return c
def nav(act):return ''.join(f'<a href="@/{u}"{" aria-current=page" if u==act else ""}>{t}</a>' for t,u in NAV)
def dn(noms,belt=None):return '<script type="application/json" id="dn">'+typo(json.dumps({'p':{n:[*P[n][:3],P[n][3],*dim(n),1 if WEB(n) else 0,*DOS[n]] for n in noms},'b':belt or {}},ensure_ascii=False))+'</script>'
NB='\u00a0'
def typo(t):
    t=re.sub(r'[ \u00a0]([:;?!»])',NB+r'\1',t);t=re.sub(r'« ','«'+NB,t);t=re.sub(r'(?<=\d) (?=[\w€%×])',NB,t)
    return re.sub(r"(?<![\w’'-])((?:à|a|de|du|la|le|les|un|une|et|en|on|au|aux|ou|ne|se|ce|y|si|sa|son|par|sur|sous|des|dès|vos|nos|il|n°)) (?=\S)",lambda m:m.group(1)+NB,t,flags=re.I)
def typoh(cor):
    cor=re.sub(r'(>)([^<]+)(?=<)',lambda m:m.group(1)+typo(m.group(2)),cor)
    nu=re.sub(r'<(script|style).*?</\1>','',cor,flags=re.S);nu=re.sub(r'<[^>]+>','',nu)
    x=re.search(r'.{0,20}[a-zé0-9] [:;?!»]',nu);assert not x,x
    return cor
V=18
def tete(chemin,titre=None,desc=None):
    s=open(BASE+chemin).read();t=s[:s.index('</head>')]
    t=re.sub(r'\n?<link rel="stylesheet"[^>]*>','',t);t=re.sub(r'\n?<noscript><style>.*?</noscript>','',t,flags=re.S)
    t=re.sub(r'<html[^>]*>','<html lang="fr">',t)
    if titre:
        old_=re.search(r'<title>(.*?)</title>',t).group(1);t=t.replace(f'<title>{old_}</title>',f'<title>{titre}</title>')
    if desc:
        d0=re.search(r'<meta name="description" content="(.*?)">',t).group(1);t=t.replace(d0,desc)
    return t
def page(chemin,act,corps,js='',fixe='',titre=None,desc=None,noms=(),belt=None,fin_='',ctc=None,rare=False,outils=False,js_=()):
    r='../'*chemin.count('/');t=tete(chemin,titre,desc)
    t=t.replace('<html lang="fr">',f'<html lang="fr" data-i="{r}assets/n/i/"'+(f' data-fixe="{fixe}" data-cible="{fixe}"' if fixe else '')+'>')
    h=t+f'\n<link rel="stylesheet" href="{r}assets/n/chrome.css?v={V}"><link rel="stylesheet" href="{r}assets/n/n.css?v={V}">\n</head>\n'
    b=f'<body>\n<a class="ev" href="#contenu">Aller au contenu</a>\n{HEAD(nav(act))}\n{MENU}\n<main id="contenu">\n{corps}\n{contact() if ctc is None else ctc}\n</main>\n{FOOT}\n{VW if noms else ""}{fin_}'
    b=b.replace('@i/','@/assets/n/i/')
    b=typoh(b)
    b+='\n'+(dn(noms,belt) if noms else '')+f'\n<script src="@/assets/n/chrome.js?v={V}" defer></script>'+(f'<script src="@/assets/offre.js?v=20" defer></script>' if outils or js_ else '')+(f'<script src="@/assets/n/rare.js?v={V}" defer></script>' if rare else '')+f'<script src="@/assets/n/n.js?v={V}" defer></script>'+(f'<script src="@/assets/n/outils.js?v={V}" defer></script>' if outils else '')+''.join(f'<script src="@/assets/{x}?v={V}" defer></script>' for x in js_)+'\n</body>\n</html>\n'
    b=b.replace('@/',r or './').replace('href="./"','href="./"')
    h=h+b;assert '—' not in b and '–' not in b,re.search('.{30}[—–].{10}',b)
    f=N+chemin;os.makedirs(os.path.dirname(f),exist_ok=True);open(f,'w').write(h);print(chemin,len(h))
def faq(l,ouv=False):return '<div class="qr">'+''.join(f'<details{" open" if ouv and i==0 else ""}><summary>{q}</summary><div>{a if a.startswith("<") else "<p>"+a+"</p>"}</div></details>' for i,(q,a) in enumerate(l))+'</div>'
def cartes(l,c=''):return f'<div class="hz {c}" tabindex="0" role="group">'+''.join(l)+'</div>'
FX=f'<div class="fx"><button type="button" data-d="-1" aria-label="Précédent">{flg}</button><button type="button" data-d="1" aria-label="Suivant">{fl}</button></div>'
def sh(t,re_,corps,c='s',id_='',lead='',fx=False):return f'<section class="sh {c}"{f" id={id_}" if id_ else ""}><div class="w"><div class="sh-h ap0"><h2>{t}<span class="re">{re_}</span></h2>{f"<p>{lead}</p>" if lead else ""}{FX if fx else ""}</div>{corps}</div></section>'
DX=lambda pro,ph:f'<section class="sh l dxs"><div class="w"><div class="sh-h ap0"><h2>Votre communication<span class="re">est-elle à jour ?</span></h2><p>Fill lit votre site, vous pose trois questions sur vos réseaux et dresse votre bilan. Une minute, gratuit.</p></div><form class="dxf" action="@/diagnostic-express/" method="get"><input type="hidden" name="profil" value="{pro}"><label class="sr" for="dx-s">Adresse de votre site</label><input id="dx-s" name="site" inputmode="url" autocomplete="url" autocapitalize="off" spellcheck="false" placeholder="{ph}" required><button class="bt pl">Lancer le bilan {fl}</button></form></div></section>'

FI=f'<svg viewBox="500 60 860 660"><path class="lg-l1" d="M560 655C590 540 672 260 732 144C762 74 854 59 860 120C866 234 800 400 660 570C630 620 640 668 710 664C750 662 763 640 788 600"/><path class="lg-l2" d="M788 600C818 540 900 260 960 144C990 74 1082 59 1088 120C1094 234 1028 400 888 570C858 620 868 668 938 664C1038 660 1088 615 1188 612C1258 610 1288 600 1318 575"/></svg>'
def absence():
    o=''
    for k,ini,nom,a,b in (('c','N','Nolwenn, communication','Bonjour, je suis absente jusqu’au 26 juillet. Pour le site, les réseaux et le bulletin, écrivez à Fill.','Bien reçu. La lettre de juillet part jeudi, comme prévu.'),('e','J','Julie, marketing','Bonjour, je suis absente jusqu’au 24 mai. Pour le site, les réseaux et la lettre aux clients, écrivez à Fill.','Bien reçu. La lettre de mai part mercredi, comme prévu.')):
        o+=f'<div class="ab" data-pour="{k}"{" hidden" if k=="e" else ""}><article class="ma v ap0"><header><i aria-hidden="true">{ini}</i><p><b>{nom}</b><span>Réponse automatique</span></p><time>8 h 02</time></header><p>{a}</p></article><article class="ma f ap0"><header><i aria-hidden="true">{FI}</i><p><b>Fill</b><span>En relais</span></p><time>8 h 40</time></header><p>{b}</p></article></div>'
    return o

# petits dessins au fil
PIC={'noeud':'M14 96C34 18 124 8 134 62C142 104 62 124 56 78C52 34 150 26 162 84C170 132 92 152 82 106C76 70 142 58 186 118','trou':'M8 104C26 58 52 54 72 82|M130 86C148 54 174 60 192 98','plus':'M101 24C97 58 104 96 99 136|M44 81C78 76 122 85 156 79','egal':'M36 60C78 50 122 70 164 58|M36 104C78 94 122 114 164 102','pause':'M74 28C69 62 79 98 73 134|M126 28C121 62 131 98 125 134','oui':'M30 88C48 98 60 114 72 134C92 84 126 40 172 22','oeil':'M12 84C48 30 152 30 188 84C152 134 48 134 12 84|M100 64C124 64 124 102 100 102C76 102 76 64 100 64','euro':'M152 38C92 8 52 44 52 82C52 124 98 150 150 124|M26 72C56 66 88 74 118 69|M26 98C54 92 82 100 108 95','liste':'M74 38C104 32 142 44 176 37|M74 82C104 76 142 88 176 81|M74 126C98 120 122 132 146 125|M30 38v.1|M30 82v.1|M30 126v.1','envoi':'M20 136C62 138 60 78 108 74C136 72 154 54 172 28|M126 32C142 32 158 28 174 26C174 42 170 58 170 74','feuille':'M52 22C82 16 118 26 150 20C146 58 154 98 149 138C116 132 82 142 50 136C55 98 46 58 52 22|M76 74C92 70 108 78 126 73'}
def pic(n):return '<svg class="pic" viewBox="0 0 200 160" aria-hidden="true">'+''.join(f'<path pathLength="1" style="--k:{i}" d="{d}"/>' for i,d in enumerate(PIC[n].split('|')))+'</svg>'
