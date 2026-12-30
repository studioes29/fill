import os
ICI=os.path.dirname(os.path.abspath(__file__))+'/';RACINE=os.path.abspath(ICI+'../..')+'/';BASE=ICI+'base/'
import sys,re,json,shutil
sys.path.insert(0,''+ICI+'')
from lib import *
import lib
tp=lambda x:x
U1=lambda n:f'{n} unité'+('s' if n>1 else '')
D=lambda u:f'{u*39}&nbsp;€'
# ================================================================ accueil
acc=eval("f'''"+open(ICI+'pages/accueil.brut').read().replace("'''","")+"'''")
acc,n_=re.subn(r'<p class="fs-n">.*?</p>','<p class="fs-n">Premier mois sans engagement, puis 6 mois minimum.</p><a class="fl" href="@/formules/#detail">Ce qui est compris '+fl+'</a>',acc,flags=re.S);assert n_==1
page('index.html','',acc,noms=P.keys(),belt=BELT,rare=True,ctc=contact(liens=[('Réserver 30 minutes','En visio ou au téléphone','@/contact/#rdv'),('Estimer mon besoin','Quelques questions, une formule','@/diagnostic/'),('Tester ma communication','L’adresse de votre site, une minute','@/diagnostic-express/'),('06&nbsp;51&nbsp;22&nbsp;21&nbsp;07','En semaine','tel:+33651222107')]))

# ================================================================ exemples
P.update({'x-bulletin':('Six kilomètres, du champ à l’assiette','Bulletin, double page',4,'Double page de bulletin : des carottes en très grand sur fond jaune, 6 km du champ à l’assiette'),
'x-voeux':('2027 a déjà pris racine','Carte de vœux, recto verso',2,'Carte de vœux : trois tulipes avec leurs racines et leur terre, 2027 a déjà pris racine'),
'x-kakemono':('Chut, à voix haute','Kakémono',4,'Kakémono orange : le mot Chut est rayé au feutre au-dessus d’un mégaphone'),
'x-carte':('Vendredi, sardines','Menu ou carte',2,'Menu de restaurant : le mot sardines, rempli de sardines'),
'x-actu':('Il grince ? Il parle.','Actualité du site',1,'Article du site d’un atelier de vélos')})
DOS.update({'x-bulletin':('Service scolaire, Lanvizec','Depuis la rentrée, les légumes de la cantine viennent de Kerhoas, à six kilomètres. On voudrait l’expliquer dans le bulletin. Je vous mets les chiffres.'),
'x-voeux':('Anne, Serres Rouvel','Il nous faut une carte pour les clients, à poster avant Noël, et la même par mail. Pas de sapin ni de boules, si possible.'),
'x-kakemono':('Médiathèque L’Estran','Pour la Nuit de la lecture, on lit à voix haute dans toute la médiathèque. Il faudrait que ça se voie depuis le parvis.'),
'x-carte':('Lucette','Le vendredi soir, on ne fait que des sardines. Je voudrais arrêter de l’expliquer à chaque table.'),
'x-actu':('Cycles Kerjean','On nous amène souvent les vélos trop tard. Vous pouvez écrire quelque chose sur les bruits qui doivent alerter ?')})
CATN={c['id']:c['nom'] for c in O['categories']}
def liste(prix,id_=''):
    v=lambda u:f'<i>{u*39}<small>€</small></i>' if prix else f'<i>{u}<small>{"unité" if u<2 else "unités"}</small></i>'
    l=''.join(f'<details><summary>{CATN[c]}<small>{len([x for x in O["catalogue"] if x["cat"]==c])}</small></summary><div><ul class="ta">'+''.join(f'<li><b>{x["nom"]}</b><span>{x["detail"]}</span>{v(x["u"])}</li>' for x in O['catalogue'] if x['cat']==c)+'</ul></div></details>' for c in CATN if any(x['cat']==c for x in O['catalogue']))
    return f'<details class="ba" id="{id_}"><summary><span><b>Tout ce que vous pouvez demander</b><small>{len(O["catalogue"])} supports, avec leur {"prix" if prix else "nombre d’unités"}</small></span><i class="plus" aria-hidden="true"></i></summary><div class="qr">{l}</div></details>'
lib.WEB=lambda n:'' if P[n][1] in('Affiche','Flyer') or n[:2] in('s-','x-') else ' web'
def tuile(n,id_='',k='',cl=''):
    t,g,u,a=P[n];return f'<figure class="mu-t {cl}" data-k="{k}"{f" id={id_}" if id_ else ""}>{lib.voir(n)}<figcaption><b>{t}</b><span>{g}</span><span class="mu-u">{U1(u)}</span></figcaption></figure>'
MUR=[('lz-affiche','affiche','i'),('x-carte','','i'),('ro-tomates','publication','p'),('ro-story','','p'),('lz-lettre','lettre','l'),('x-actu','actualite','l'),('lz-mardis','','i'),('ro-recrute','','p'),('x-bulletin','bulletin','i'),('lz-horaires','','p'),('x-voeux','voeux','i'),('ro-lettre','','l'),('ro-meres','','p')]
IDEE=[('lz-mole','L’accent fait barrage','Services techniques','On reprend les pavés rue du Môle du 5 au 16. Les voitures passeront par le quai Sainte-Anne.','Le cône de chantier prend la place de l’accent circonflexe. On comprend avant même d’avoir lu la date.','#BFE4F6','#1B2FC8'),
('lz-baignade','Un nageur, un rond rouge','Service des sports','Le poste de secours ouvre le 3 juillet, de 11 h à 19 h.','Entourer quelqu’un des yeux, c’est ce que fait un sauveteur toute la journée.','#FF9CC0','#1B2FC8'),
('ro-affiche','On entre par la tomate','Anne, Serres Rouvel','Samedi 22 mai, on ouvre les serres au public.','La grappe pend du haut de la feuille, comme elle pend dans la serre.','#143A2B','#FBF3E6'),
('x-kakemono','Un mot, rayé au feutre','Médiathèque L’Estran','Pour la Nuit de la lecture, on lit à voix haute dans toute la médiathèque.','Le mot qu’on y entend le plus souvent, barré d’un geste. Le reste tient dans un mégaphone.','#FFF1DC','#1D1410')]
idees=''.join(f'<article class="pan" style="--pf:{bg};--pc:{co}"><div class="w"><div class="pan-t"><div class="pan-d"><i aria-hidden="true">{q.split(', ')[0].replace('Médiathèque ','')[0]}</i><p><b>{q}</b>{d}</p></div><h3>{h}</h3><p class="pan-i">{i}</p><p class="pan-u">{P[n][1]}, {U1(P[n][2])}</p></div><div class="pan-v v-{n}">{lib.voir(n)}</div></div></article>' for n,h,q,d,i,bg,co in IDEE)
ex=f'''<section class="pg"><div class="w"><h1>Ce que vous recevez<span class="re">support par support</span></h1><p class="pg-l">Chaque support vaut un nombre d’unités, annoncé avant de commencer. Votre formule en comprend 15, 35 ou 75 par mois.</p>
<div class="pu fil" role="group" aria-label="Filtrer les exemples"><button type="button" aria-pressed="true" data-f="">Tout</button><button type="button" aria-pressed="false" data-f="i">Imprimés</button><button type="button" aria-pressed="false" data-f="p">Réseaux</button><button type="button" aria-pressed="false" data-f="l">Lettres et site</button></div>
<div class="mur">{''.join(tuile(n,i,k) for n,i,k in MUR)}</div>{liste(False,'supports')}</div></section>
{sh('On vous écrit','on cherche l’idée','','e','idees',lead='Quatre messages reçus, et ce qu’ils sont devenus.')}
<div class="pans">{idees}</div>'''
page('exemples/index.html','exemples/',ex,noms=[m[0] for m in MUR]+[m[0] for m in IDEE],ctc=contact('Votre premier support','trois lignes suffisent'),
 desc='Affiches, publications, lettres, bulletin, carte de vœux : des exemples complets, avec l’idée, la demande de départ et le nombre d’unités.')

# ================================================================ collectivites, entreprises
BC=['lz-bandeau','lz-lettre','x-kakemono','lz-affiche','x-bulletin','lz-story','lz-carre'];BE=['ro-dstory','x-actu','ro-meres','x-carte','x-voeux','ro-lettre','ro-dcarre']
def hero(k,h,r,lead):return f'''<section class="ou in"><div class="w ou-t"><h1>{h}<span class="re">{r}</span></h1><div class="ou-d"><p>{lead}</p><div class="ou-a"><a class="bt pl" href="@/diagnostic/">Estimer mon besoin {fl}</a><a class="fl" href="#exemples">Voir des exemples {lib.bas}</a></div></div></div>
<div class="be" id="be" role="group" aria-label="Quelques supports d’un mois"><div class="be-l"></div><canvas aria-hidden="true"></canvas></div></section>'''
FC={'x-kakemono':('#FFF1DC','#1D1410'),'x-bulletin':('#1B2FC8','#FBF6EA'),'x-carte':('#FFC233','#1D1410'),'lz-horaires':('#1B2FC8','#FBF6EA'),'lz-mole':('#FFD21F','#1B2FC8'),'lz-baignade':('#FF9CC0','#1B2FC8'),'s-affiche-m':('#F0402E','#FBF6EA'),'lz-mardis':('#BFE4F6','#1B2FC8'),'lz-lettre':('#FFD21F','#1B2FC8'),'ro-affiche':('#143A2B','#FBF3E6'),'ro-tomates':('#C23019','#FBF3E6'),'ro-recrute':('#F4B8BE','#143A2B'),'ro-lettre':('#BFDAE6','#143A2B'),'ro-story':('#C23019','#FBF3E6'),'ro-meres':('#143A2B','#F4B8BE')}
def verbes(l):return cartes([f'<figure class="ve" style="--pf:{FC[n][0]};--pc:{FC[n][1]}"><figcaption><b>{v}</b><span>{t}</span></figcaption>{lib.voir(n)}</figure>' for v,n,t in l],'ves')
def situ(l):return cartes([f'<article class="ca si3 {c}">{lib.pic(k)}<h3>{t}</h3><p>{d}</p><p class="ca-p"><b>{p}</b> {q}</p><a class="bt" href="{u}">{b} {fl}</a></article>' for t,d,p,q,u,b,c,k in l],'trio')
def regles(l):return cartes([f'<article class="ca rg {c}">{lib.pic(k)}<h3>{t}</h3><p>{d}</p></article>' for t,d,k,c in l],'regs')
def accord(k,im0,im1,alt,obj,quand,mot,rep,lieux):
    im=lambda n,c,a:f'<img class="{c}" src="@i/{n}.webp" width="760" height="950" alt="{a}" loading="lazy" decoding="async">'
    return f'''<div class="vd {k}" data-mot="{mot}" data-rep="{rep}"><article class="vd-m ap0"><header><i aria-hidden="true">{lib.FI}</i><p><b>{obj}</b><span>À relire avant {quand}</span></p></header><div class="vd-i"><div>{im(im0,'v0',alt)}{im(im1,'v1','')}</div><svg viewBox="0 0 200 160" aria-hidden="true"><path pathLength="1" d="{lib.PIC['oui']}"/></svg></div><p class="vd-r" hidden></p><p class="vd-t" aria-live="polite">Votre réponse part d’ici. Essayez.</p><div class="vd-b"><button type="button" class="bt pl" data-oui>C’est bon</button><button type="button" class="bt" data-non>Un mot à corriger</button><button type="button" class="bt" data-re hidden>Recommencer</button></div></article>
<ol class="vd-l">{''.join(f'<li style="--k:{i}"><svg viewBox="0 0 60 60" aria-hidden="true"><path pathLength="1" d="M47 13C36 3 15 4 8 20C1 37 14 55 33 54C51 53 59 35 52 20C48 11 38 7 27 9"/></svg><p><b>{a}</b><span data-f="{q}">En attente de votre accord</span></p></li>' for i,(a,q) in enumerate(lieux))}</ol></div>'''
SEUIL='Non, en dessous de 60 000 € HT sur toute la durée du besoin (seuil en vigueur depuis le 1<sup>er</sup> avril 2026), reconductions comprises et en additionnant les prestations de même nature. Sur deux ans : Essentiel 11 760 €, Régulier 23 760 €, Soutenu 45 360 € ; un Relais de six mois : 14 940 € (TVA non applicable, franchise en base).'
col=hero('c','La communication de votre commune','tenue chaque mois','Pour les communes sans service communication, les postes vacants et les intercommunalités qui manquent de bras.')
col+=sh('Votre situation','et ce que fait Fill',situ([('Le secrétariat fait déjà tout','La mairie transmet l’information, puis valide. Fill écrit, met en page et publie.','490&nbsp;€','par mois','@/formules/','Voir Essentiel','s','noeud'),
('Le poste est vide','Relais tient la communication jusqu’à l’arrivée de la personne recrutée, puis lui remet un dossier complet.','690&nbsp;€','par semaine','@/relais/','Voir Relais','a','trou'),
('Le service manque de bras','Bulletin, pics d’activité, photo : Fill prend un périmètre défini. Le service garde la stratégie et la relation aux élus.','990&nbsp;€','par mois','@/formules/','Voir Régulier','s','plus')]),'e',fx=True)
col+=sh('Ce que voient','vos habitants',verbes([('Informer','lz-horaires','Les horaires d’été de la mairie, sur sa porte.'),('Prévenir','lz-mole','Une rue fermée, dite simplement.'),('Protéger','lz-baignade','Le poste de secours et ses horaires.'),('Programmer','lz-mardis','Quatre concerts sur une feuille.')]),'s','exemples',fx=True)
col+=sh('Rien ne paraît','sans votre accord',accord('c','v-horaires','lz-horaires','Horaires d’été de la mairie, sans le samedi','Horaires d’été','mardi 29 juin','Ajoutez le samedi matin, de\u00a09\u00a0h à\u00a012\u00a0h.','C’est corrigé.',[('Site de la commune','Publié le 1er juillet'),('Facebook et Instagram','Publié le 1er juillet'),('Porte de la mairie','Fichier d’impression envoyé'),('Lettre de juillet','Prévu le 8 juillet')]),'a','accord',lead='La personne qui valide répond par mail, sans se connecter.')
col+=sh('Les règles du public','déjà prises en compte',regles([('Neutralité','On informe sur l’action publique, sans mettre en avant une équipe ni une personne.','egal','s'),('Avant une élection','Chaque publication est relue avec cette contrainte. Un doute vous est signalé avant parution.','pause','s'),('Accessibilité','Textes alternatifs, contrastes, documents lisibles : vérifiés avant chaque publication.','oeil','s'),('Chorus Pro','Bon de commande, facture mensuelle à terme échu, paiement à 30 jours.','euro','a')]),'e','regles')
col+=DX('commune','www.votre-commune.fr')
col+=sh('Questions','de collectivité',faq([('Travaillez-vous partout en France&nbsp;?','Oui pour tout ce qui se fait à distance : site, réseaux, bulletin, presse, visuels. Les reportages photo se font en Bretagne, dans un rayon de 40 km, sur les unités de la formule (à partir de Régulier) ; au-delà, sur devis.'),
('Qui parle au nom de la commune&nbsp;?','Vous. Fill rédige et met en forme, la personne désignée valide, et les prises de parole politiques restent celles des élus.'),
('Peut-on commencer par le bulletin seulement&nbsp;?','Un numéro de 12 pages vaut 24 unités, à produire le mois de sa sortie. Il tient dans Soutenu, ou dans Régulier si le mois précédent laisse au moins 2 unités en report. Avec Essentiel, ce numéro dépasserait le forfait. Au-delà de 12 pages, un devis est établi.'),
('Faut-il une mise en concurrence&nbsp;?',f'<p>{SEUIL}</p><p>Ces montants sont un repère : il revient à votre structure d’estimer son besoin réel et de vérifier qu’aucun autre achat de même nature ne s’y ajoute. <a href="@/note/">Préparer une note de présentation</a></p>'),
('Les élus peuvent-ils envoyer leurs demandes&nbsp;?','Oui, depuis l’espace client, si le référent les invite comme contributeurs. Le référent fixe un plafond mensuel d’unités et donne son accord demande par demande au-delà.')]),'s')
page('collectivites/index.html','',col,fixe='c',noms=BC+['lz-horaires','lz-mole','lz-baignade','lz-mardis'],belt={'c':BC})
ent=hero('e','La communication de votre entreprise','sans recruter','Pour les PME et les commerces sans personne dédiée à la communication.')
ent+=sh('Votre situation','et ce que fait Fill',situ([('Personne n’a le temps','Le site et les réseaux sont tenus à jour, sans que ce soit le travail de quelqu’un de plus.','490&nbsp;€','par mois','@/formules/','Voir Essentiel','s','pause'),
('Vous voulez être vus chaque semaine','Publications, actualités, lettre aux clients, une affiche. Et la photo, avec un reportage dans vos locaux.','990&nbsp;€','par mois','@/formules/','Voir Régulier','a','liste'),
('Votre responsable s’absente','Relais tient les réseaux, le site et les supports pendant un congé ou un départ, puis passe la main.','690&nbsp;€','par semaine','@/relais/','Voir Relais','s','trou')]),'e',fx=True)
ent+=sh('Ce que voient','vos clients',verbes([('Inviter','ro-affiche','Les portes ouvertes, en vitrine et en ligne.'),('Conseiller','ro-tomates','Un savoir-faire, donné au bon moment.'),('Recruter','ro-recrute','Une offre qui montre le métier.'),('Annoncer','ro-story','Un arrivage, le matin même.')]),'s','exemples',fx=True)
ent+=sh('Un oui suffit','ou un mot à corriger',accord('e','v-recrute','ro-recrute','Offre d’emploi des Serres Rouvel','Il nous manque deux mains','lundi 17 mai','Précisez qu’on accepte les débutants.','C’est corrigé.',[('Page recrutement du site','Publié le 18 mai'),('Facebook et Instagram','Publié le 18 mai'),('LinkedIn','Publié le 18 mai'),('Lettre aux clients','Prévu le 2 juin')]),'a','accord',lead='Rien ne paraît sans votre accord. Essayez.')
ent+=sh('Quinze minutes','par mois, de votre côté',regles([('On liste ensemble','Une commande livrée, une embauche, un salon : au point de suivi, on repère ce qui mérite d’être raconté.','liste','s'),('Fill prépare','Chaque sujet a sa date, son support et son prix en unités. Vous voyez le mois avant qu’il commence.','feuille','s'),('Vous répondez','Un mail lu entre deux clients suffit. Fill publie sur vos comptes à l’heure prévue.','envoi','a')]),'e','minutes')
ent+=DX('entreprise','www.votre-entreprise.fr')
ent+=sh('Questions','d’entreprise',faq([('Pourquoi pas un community manager&nbsp;?','Un community manager gère les réseaux. Fill tient l’ensemble : réseaux, site, lettre, supports imprimés, photo et presse, avec un seul interlocuteur et un seul prix.'),
('La TVA s’applique-t-elle&nbsp;?','Pas à ce jour : TVA non applicable, franchise en base. Si cela change, vous êtes prévenu par écrit dès que possible. Pour une entreprise qui récupère la TVA, le coût réel reste le même.'),
('Comment se règle l’abonnement&nbsp;?','<p>Chaque mois à l’avance, au choix par virement automatique (un virement permanent que vous programmez depuis votre banque, d’après l’échéancier envoyé par Fill) ou par carte en ligne, avec le lien de paiement indiqué sur chaque facture.</p><p>L’abonnement démarre le jour du premier règlement, qui devient sa date anniversaire. Les unités sont créditées à ce règlement, puis chaque mois à la même date, une fois la mensualité réglée. Relais se règle de la même façon, chaque mois ou chaque semaine.</p>'),
('Peut-on arrêter rapidement&nbsp;?','Oui. Le premier mois est sans engagement : vous pouvez arrêter à son terme sans rien devoir de plus. Ensuite, après 6 mois comptés depuis le premier, le contrat se poursuit de mois en mois et s’arrête avec un mois de préavis, par simple courriel. Les fichiers et accès vous sont remis.')]),'s')
page('entreprises/index.html','',ent,fixe='e',noms=BE+['ro-affiche','ro-tomates','ro-recrute','ro-story'],belt={'e':BE})

# ================================================================ formules
det={'essentiel':[('Demandes courantes','2 jours ouvrés'),('Créations','5 jours ouvrés'),('Urgences','+1 unité'),('Reportage photo','non'),('Point de suivi','chaque trimestre')],
'regulier':[('Demandes courantes','2 jours ouvrés'),('Créations','5 jours ouvrés'),('Urgences','+1 unité'),('Reportage photo','13 unités'),('Point de suivi','chaque mois')],
'soutenu':[('Demandes courantes','1 jour ouvré'),('Créations','3 jours ouvrés'),('Urgences','2 par mois incluses'),('Reportage photo','13 unités'),('Point de suivi','tous les 15 jours')]}
FOS2=FOS
for i in det:
    FOS2=re.sub(r'(<p class="fo-e">[^<]*</p>)(<a class="bt" href="@/demande/\?formule='+i+')',lambda m:'<p class="fo-j" data-j="'+i+'"></p>'+m.group(1)+'<button type="button" class="fo-v" aria-expanded="false"><span>Délais et suivi</span><i class="plus" aria-hidden="true"></i></button><dl class="fo-d">'+''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in det[i])+'</dl>'+m.group(2),FOS2)
assert FOS2.count('fo-d')==3
prof=''.join(f'<button type="button" aria-pressed="{"true" if p["id"]=="commune" else "false"}" data-p="{p["id"]}">{p["court"]}</button>' for p in O['profils'])
CO=[('post', 'lz-mole', 'Publication'), ('affiche', 'lz-affiche', 'Affiche'), ('news', 'lz-lettre', 'Lettre'), ('actu', 'x-actu', 'Actualité'), ('story', 'ro-story', 'Story'), ('flyer', 'lz-mardis', 'Flyer'), ('bulletin2', 'x-bulletin', '2 pages de bulletin'), ('grandformat', 'x-kakemono', 'Kakémono'), ('voeux', 'x-voeux', 'Carte de vœux')]
UN={c['id']:c['u'] for c in O['catalogue']};UN['bulletin2']=4
def mini(n):
    w,h=lib.dim(n);return f'<img src="@i/{n}.webp" width="{w}" height="{h}" alt="" loading="lazy" decoding="async">'
COMP='<div class="cz" id="cz"><div class="cz-f" aria-hidden="true"><svg><path/></svg><span class="cz-g"><i></i></span></div><ul class="cz-l">'+''.join(f'<li><button type="button" data-c="{c}" data-u="{UN[c]}"><span class="cz-i">{mini(n)}<i class="plus" aria-hidden="true"></i></span><span class="cz-x"><b>{t}</b><span>{U1(UN[c])}</span></span></button></li>' for c,n,t in CO)+'</ul><div class="cz-b"><div class="cz-t"><p class="cz-n" aria-live="polite"><b>0</b> <span>unité</span></p><p class="cz-r">Votre fil est vide.</p></div><div class="cz-a"><a class="bt pl" href="@/demande/">Recevoir une proposition '+fl+'</a><button type="button" class="cz-v" hidden>Recommencer</button></div></div></div>'
fo=f'''<section class="fs pf0"><div class="w"><h1>Trois formules<span class="re">un prix fixe</span></h1>
<div class="qf" id="comparer"><div class="pu" role="group" aria-label="Votre structure">{prof}</div><p class="qf-r" aria-live="polite"></p></div>
<h2 class="sr">Essentiel, Régulier, Soutenu</h2><div class="fos-t">{FX}</div><div class="fos" tabindex="0" role="group" aria-label="Les trois formules">{FOS2}</div>
<ol class="en"><li><b>1<sup>er</sup> mois</b><span>sans engagement</span></li><li><b>6 mois</b><span>minimum, premier compris</span></li><li><b>Ensuite</b><span>un mois de préavis</span></li></ol></div></section>
{sh('Composez','votre mois',COMP+liste(False,'unites'),'s','composer',lead='Touchez un support, il s’accroche au fil et la formule suit.')}
{sh('En renfort','pour une absence',cartes([f'<article class="ca e"><h3>Relais</h3><p>Un recrutement en cours, un congé, un arrêt : la communication continue, puis un dossier complet est remis à la personne qui arrive ou revient. 20 unités par semaine, urgences sans majoration.</p><p class="ca-p"><b>690&nbsp;€</b> par semaine, dès deux semaines</p><a class="bt" href="@/relais/">Calculer mon relais {fl}</a></article>',f'<article class="ca s"><h3>Relais en veille</h3><p>Un arrêt ne prévient pas. Le dossier se prépare maintenant, en 30 minutes, et le devis est prêt, sans date. Le jour venu, un mail suffit.</p><p class="ca-p"><b>0&nbsp;€</b> d’ici là</p><a class="bt" href="@/demande/?besoin=veille">Préparer mon relais {fl}</a></article>'],'duo'),'a')}
{sh('Face à','un poste interne','<div class="pi"><div class="pi-f"><label>Formule<select id="pi-f"><option value="490">Essentiel</option><option value="990" selected>Régulier</option><option value="1890">Soutenu</option></select></label><label>Coût mensuel d’un poste à temps plein<span class="pi-e"><input id="pi-c" inputmode="numeric" value="3200"> €</span></label><label>Temps de travail comparé <output id="pi-o">50 %</output><input type="range" id="pi-q" min="20" max="100" step="10" value="50"></label></div><div class="pi-r" aria-live="polite"><p class="pi-b a"><span>Poste interne</span><b></b><i></i></p><p class="pi-b f"><span>Fill</span><b></b><i></i></p><p class="pi-t"></p></div></div>','s',lead='Le coût proposé (salaire brut et cotisations patronales) est une hypothèse : <span style="white-space:nowrap">remplacez-le</span> par le vôtre.')}
{sh('Le détail','avant de signer',faq([('Ce que couvre l’abonnement','Publications et stories, actualités et agenda du site, lettres d’information, affiches, flyers et visuels, communiqués de presse, pages de bulletin jusqu’à 12 par numéro, et reportages photo dès Régulier.'),('Ce qui est compris au démarrage','Un audit de votre communication, la récupération des accès, six gabarits à vos couleurs, le calendrier du trimestre et la fiche de fonctionnement (qui demande, qui valide, sous quel délai).'),
('Les unités non utilisées','Elles sont reportées une fois, sur le mois suivant, et consommées en premier. Elles ne sont ni remboursées ni reportées au-delà. <a href="@/calendrier/">Le calendrier</a> simule ce report mois par mois.'),
('Au-delà du forfait','39 € l’unité, seulement après votre accord écrit. Si le dépassement se répète trois mois, la formule adaptée vous est proposée plutôt que des suppléments.'),
('Engagement et résiliation','<p>Le premier mois est sans engagement : vous pouvez arrêter à son terme, par courriel, sans rien devoir de plus. Si vous continuez, 6 mois minimum comptés depuis le premier mois, puis le contrat continue de mois en mois et se résilie avec un mois de préavis, par courriel.</p><p>Vers une formule supérieure : dès le mois suivant. Vers une formule inférieure : à la fin de la période d’engagement.</p>'),
('Les accès pour votre équipe','Le référent invite ses collègues dans l’espace client, jusqu’à 25 personnes, sans surcoût. <a href="@/fonctionnement/#equipe">Les rôles en détail</a>'),
('Ce qui n’est pas compris','La présence sur place hors reportage photo, la captation vidéo, vos outils informatiques et vos budgets, l’impression et l’achat d’espace. Sur devis : site complet, identité visuelle, bulletin de plus de 12 pages, signalétique, campagne.'),
('Facturation','<p>Entreprise : l’abonnement est réglé chaque mois à l’avance, par virement automatique ou par carte en ligne, avec le lien de paiement indiqué sur chaque facture. Il démarre le jour du premier règlement, qui fixe sa date anniversaire : les unités sont créditées à ce règlement, puis chaque mois à la même date.</p><p>Collectivité : l’abonnement démarre à la validation du bon de commande ; facture mensuelle à terme échu, déposée sur Chorus Pro, payée à 30 jours.</p><p>TVA non applicable, franchise en base.</p>')]),'l','detail')}'''
page('formules/index.html','formules/',fo,rare=True,outils=True)

# ================================================================ fonctionnement
def ml(cl,ini,nom,sujet,corps,h):return f'<li class="ma {cl} ap0"><header><i aria-hidden="true">{ini}</i><p><b>{nom}</b><span>{sujet}</span></p><time>{h}</time></header>{corps}</li>'
fil_='<ol class="mas">'+ml('v','A','Accueil de la mairie','Horaires d’été','<p>Lundi prochain on passe aux horaires d’été. Tous les ans, des gens trouvent porte close. Il faudrait que ça se voie.</p>','lun. 9 h 12')+ml('f',FI,'Fill','Horaires d’été','<p>Bien reçu. Une publication : <b>1 unité</b>, prête mercredi. Quelqu’un peut photographier la porte de la mairie ?</p>','lun. 9 h 40')+ml('f',FI,'Fill','À relire',lib.voir('lz-horaires')+'<p>Voici l’épreuve. Si tout va bien, répondez « D’accord ».</p>','mer. 11 h 05')+ml('v','A','Accueil de la mairie','À relire','<p>D’accord !</p>','mer. 11 h 20')+'<li class="ma-z ap0"><b>Publié</b><span>Jeudi 1<sup>er</sup> juillet à 8 h, sur Facebook, Instagram et le site de la commune.</span></li></ol>'
def piste(t,s,et):
    o=''.join(f'<li class="se-p{" d" if x[2:] else ""}" style="grid-column:{a}{" / "+str(z+1) if z>a else ""}"><b>{x[0]}</b><span>{x[1]}</span></li>' for a,z,*x in et);return f'<div class="se-r"><h3>{t}<span>{s}</span></h3><ol>{o}</ol></div>'
SEM='<div class="se"><div class="se-h" aria-hidden="true">'+''.join(f'<span>{d}</span>' for d in ('lun.','mar.','mer.','jeu.','ven.','lun.'))+'</div>'+piste('Une publication','1 unité',[(1,1,'Vous demandez','le matin'),(2,2,'C’est confirmé','unités et date'),(3,3,'Vous relisez','et c’est publié',1)])+piste('Une affiche','4 unités',[(1,1,'Vous demandez','le matin'),(2,2,'C’est confirmé','unités et date'),(3,5,'Fill compose','une idée, une mise en page'),(6,6,'Vous relisez','deux corrections comprises',1)])+'</div><p class="apr se-a">Délais d’Essentiel et de Régulier, en jours ouvrés. Avec Soutenu ou Relais : 1 jour pour une publication, 3 pour une affiche.</p>'
FQ4=['Essentiel','Régulier','Soutenu','Relais']
DELAIS='<div class="df" data-f="1"><div class="pu" role="group" aria-label="Formule">'+''.join(f'<button type="button" aria-pressed="{"true" if k==1 else "false"}" data-k="{k}">{t}</button>' for k,t in enumerate(FQ4))+'</div><dl>'+''.join('<div><dt>'+r[0]+'</dt>'+(f'<dd>{r[1]}</dd>' if len(r)==2 else ''.join(f'<dd data-k="{k}">{x}</dd>' for k,x in enumerate(r[1:])))+'</div>' for r in [('Demandes courantes','2 jours ouvrés','2 jours ouvrés','1 jour ouvré','1 jour ouvré'),('Créations','5 jours ouvrés','5 jours ouvrés','3 jours ouvrés','3 jours ouvrés'),('Urgences, sous 24 h ouvrées','+1 unité','+1 unité','2 par mois incluses','sans majoration'),('Point de suivi','chaque trimestre','chaque mois','tous les 15 jours','chaque semaine'),('Confirmation d’une demande','24 h ouvrées'),('Reportage photo','date convenue une semaine avant'),('Bulletin ou magazine','rétroplanning fixé ensemble, éléments trois semaines avant parution')])+'</dl><p>Jours ouvrés : du lundi au vendredi, hors jours fériés.</p></div>'
rol=lambda n,r,d,q,c:f'<article class="ca {c}"><h3>{r}</h3><p class="ca-n"><b>{n}</b>{q}</p><p>{d}</p></article>'
fn=f'''<section class="pg fn"><div class="w"><div class="fn-t"><h1>Un circuit court<span class="re">quatre messages</span></h1><p class="pg-l">Vous envoyez l’information, vous relisez, vous répondez « D’accord ». Rien à installer, rien à apprendre.</p></div>{fil_}</div></section>
{sh('Démarrer','en quatre étapes',cartes([f'<article class="ca {c}"><span class="ca-j">{j}</span><h3>{t}</h3><p>{d}</p></article>' for t,d,j,c in [('Un échange','30 minutes sur votre situation, vos canaux, votre volume. Rien à préparer.','Jour 1','a'),('Une proposition écrite','Formule, mois type, prix et dates : de quoi signer, ou établir un bon de commande.','Sous 48 h','s'),('Votre accord','Vous ouvrez votre espace, envoyez votre logo et écrivez une première demande. Une personne valide de votre côté.','Opérationnel sous 24 h','s'),('Le premier mois','Les demandes circulent. Un premier point fait le bilan en fin de mois, et vous décidez de continuer.','Dès la première demande','s')]],'quatre')+'<p class="apr"><a class="bt" href="@/espace/?demo">Essayer l’espace client '+fl+'</a></p>','e','demarrer',fx=True)}
{sh('Chacun demande','une seule personne décide',cartes([rol('Marion, directrice des services','Référent','Gère l’équipe et le budget : invite, fixe les plafonds, valide et commande les unités.','','e'),rol('Yannick, service culture','Contributeur','Dépose ses demandes et relit ses supports, dans la limite de son plafond mensuel.','4 unités sur 6 ce mois','s'),rol('Gaëlle, élue à la culture','Lecture seule','Suit les demandes et les supports, sans en déposer.','','s')],'trio')+'<p class="apr">Jusqu’à 25 personnes, sans surcoût. Chacun a son propre accès, que le référent change ou retire à tout moment.</p>','a','equipe',fx=True)}
{sh('Les délais','écrits d’avance',SEM+faq([('Les délais, formule par formule',DELAIS),('Pendant l’été et les vacances','Aucune période de fermeture : le service continue toute l’année.'),('Avant une élection','Les contenus d’une collectivité sont relus avec les règles de la période, et signalés quand un doute existe.')]),'l','regles')}'''
page('fonctionnement/index.html','fonctionnement/',fn,noms=['lz-horaires'])

# ================================================================ relais
def cal(k,mois,j0,nom,ev):
    o='';j=j0
    for s in range(3):
        o+=f'<li class="cl-b"><b>Semaine {s+1}</b>, personne au poste</li>'
        for d in range(5):
            n=ev.get(j);o+=f'<li class="cl-j{" o" if n else ""}"><span>{j}</span>{lib.voir(n).replace("<button","<button style=--r:%.3f"%(lib.dim(n)[0]/lib.dim(n)[1]),1) if n else ""}</li>';j+=1
        j+=2
    return f'<div class="cl" data-pour="{k}"{" hidden" if k=="e" else ""}><p class="cl-m">{mois}, trois semaines d’absence</p><ol class="cl-g"><li class="cl-h">lun.</li><li class="cl-h">mar.</li><li class="cl-h">mer.</li><li class="cl-h">jeu.</li><li class="cl-h">ven.</li>{o}</ol></div>'
CJ={'c':{5:'lz-mole',6:'lz-mardis',8:'lz-lettre',9:'lz-affiche',12:'lz-baignade',15:'lz-carre',16:'lz-story',19:'lz-horaires'},'e':{3:'ro-tomates',5:'ro-lettre',7:'ro-affiche',12:'ro-story',14:'ro-recrute',18:'ro-meres',20:'ro-dcarre',21:'ro-dstory'}}
CAL=cal('c','Juillet',5,'Nolwenn',CJ['c'])+cal('e','Mai',3,'Julie',CJ['e'])
PREP=[('bc','Un bon de commande ou un engagement signé','Un devis signé'),('ref','Une personne qui valide, joignable','Une personne qui valide, joignable'),('acc','Les accès : site, réseaux, lettre, application','Les accès : site, réseaux, lettre, fiche Google'),('cal','Le calendrier des mois à venir, même incomplet','Le calendrier des mois à venir, même incomplet'),('ch','La charte et les modèles, s’ils existent','La charte et les modèles, s’ils existent'),('pr','Les contacts presse','Les contacts presse')]
rl=f'''<section class="pg rl0"><div class="w"><div><h1>Le poste est vide<span class="re">la communication continue</span></h1><p class="pg-l">Congé, arrêt, recrutement en cours : Fill tient le site, les réseaux et les supports, puis passe la main.</p></div></div><div class="w ca0">{CAL}</div></section>
{sh('Votre relais','au jour près',f"""<form class="si" id="si"><div class="si-g"><fieldset><legend>Qui s’absente&nbsp;?</legend><div class="pu"><button type="button" aria-pressed="true" data-s="vacant">Poste vide</button><button type="button" aria-pressed="false" data-s="conge">Congé ou arrêt</button><button type="button" aria-pressed="false" data-s="ete">Congés d’été</button></div></fieldset>
<label class="si-d">Pendant <output id="si-o">3 mois</output><input type="range" id="si-r" min="0" max="6" step="1" value="4"></label>
<label class="si-j">À partir du<input type="date" id="si-j"></label><label class="si-a"><input type="checkbox" id="si-a"><i></i><span>Ajouter 3 mois d’appui après le relais <small>Formule Essentiel, 490 € par mois</small></span></label></div>
<div class="si-r"><p class="si-t"><b>7&nbsp;470</b>&nbsp;€</p><p class="si-x" aria-live="polite">3 mois à 2 490 €</p><a class="bt" href="@/demande/">Demander ce relais {fl}</a></div></form>""",'e','calculer')}
{sh('Comment','ça se passe',cartes([f'<article class="ca {c}"><span class="ca-j">{j}</span><h3>{t}</h3><p>{d}</p></article>' for j,t,d,c in [('La veille','Votre accord','Bon de commande ou devis signé, et le nom de la personne qui valide.','s'),('Jour 1','Le départ','Un brief de cinq minutes suffit. Une visio si vous préférez en parler.','s'),('Jour 2','Les premières publications','Demandes courantes en 1 jour ouvré, urgences sous 24 h ouvrées, sans majoration.','s'),('Chaque semaine','Un point de 30 minutes','Ce qui est sorti, ce qui arrive, ce qui attend. Rien ne paraît sans votre accord.','s'),('Dernier jour','La passation','Accès, fichiers sources, gabarits, calendrier, publications : tout est remis, avec une heure de passation.','a')]],'quatre'),'l',fx=True)}
{sh('Relais en veille','prêt le jour où il faut',f'<div class="ve2"><div><p class="ve-l">Un arrêt ne prévient pas. Le dossier se prépare maintenant, en 30 minutes : vos canaux, vos rendez-vous de l’année, la personne qui valide. Le devis est prêt, sans date.</p><p class="ve-l">Le jour venu, un mail suffit. D’ici là, c’est 0&nbsp;€ et aucun engagement.</p><a class="bt" href="@/demande/?besoin=veille">Préparer mon relais {fl}</a></div><div class="pre" id="prep" role="group" aria-label="À réunir"><p class="pre-t">À réunir</p>'+''.join(f'<label><input type="checkbox" data-k="{k}"><i></i><span data-pour="c">{a}</span><span data-pour="e" hidden>{b}</span></label>' for k,a,b in PREP)+'</div></div>','a','veille')}
{sh('Questions','fréquentes',faq([('Peut-on prolonger&nbsp;?','Oui, par semaine ou par mois, sur simple courriel avant la fin de la période en cours. Le prix reste le même.'),('Et si la personne arrive ou revient plus tôt&nbsp;?','Le relais s’arrête à la fin de la semaine en cours, passation comprise. Rien d’autre n’est dû.'),('Relais travaille-t-il sur place&nbsp;?','Le travail se fait à distance, avec vos outils et vos accès. Un reportage photo sur place, dans un rayon de 40 km, se prend sur les unités du relais (13 unités la demi-journée) ; au-delà, sur devis.'),('Le volume est-il limité&nbsp;?','Le relais comprend 85 unités par mois, ou 20 par semaine : de quoi tenir le site, les réseaux, la lettre et les supports courants. Au-delà, rien n’est produit sans votre accord.'),('Est-ce moins cher qu’un intérim&nbsp;?','Un remplacement en intérim ou en CDD coûte un salaire chargé, la majoration de l’agence et le temps de formation. Relais est opérationnel sous 24 h après l’accord, au prix affiché ; la comparaison se fait sur votre propre coût de poste.'),('Comment justifier la dépense&nbsp;?','Une collectivité achète des contenus et des supports définis à l’avance, comme toute prestation : Relais ne pourvoit pas un poste et n’exerce aucune fonction d’agent. <a href="@/note/">La note de présentation</a> reprend le besoin, le coût et le cadre d’achat ; votre service des marchés valide la procédure.')]),'s')}'''
page('relais/index.html','relais/',rl,outils=True,noms=[*CJ['c'].values(),*CJ['e'].values()],ctc=contact('Parlons de l’absence','trois lignes suffisent',coche=['un\u00a0remplacement','un remplacement']))

# ================================================================ contact
RDV='''<dialog class="rdv" id="rdv" aria-label="Réserver 30 minutes"><div class="rdv-h"><b>Réserver 30 minutes</b><button type="button" class="rdv-f" aria-label="Fermer"><svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div><div class="rdv-z"></div><p class="rdv-b">Le calendrier ne s’affiche pas&nbsp;? <a href="https://cal.com/studioes/30min" target="_blank" rel="noopener">Ouvrez-le dans un nouvel onglet</a></p></dialog>'''
page('contact/index.html','','',ctc=contact('À vous d’écrire','trois lignes suffisent',n='h1',liens=[('Réserver 30 minutes','En visio ou au téléphone','https://cal.com/studioes/30min'),('contact@studioes.fr','Réponse sous 48 h','mailto:contact@studioes.fr'),('06&nbsp;51&nbsp;22&nbsp;21&nbsp;07','En semaine, ou laissez un message','tel:+33651222107'),('Le dossier de présentation','À lire ou à transmettre','@/dossier/')]).replace('class="fi"','class="fi seul"').replace('href="https://cal.com/studioes/30min"','href="https://cal.com/studioes/30min" data-cal'),fin_=RDV)
shutil.copy(ICI+'chrome.css',N+'assets/n/chrome.css');open(N+'assets/n/n.css','w').write(open(ICI+'fontes.css').read()+open(ICI+'n.css').read()+open(ICI+'p.css').read())
for f in('chrome.js','n.js','outils.js','rare.js'):shutil.copy(ICI+f,N+'assets/n/'+f)

# ================================================================ pages d'outils et d'articles : même en-tête, même menu, même pied
import glob
# ================================================================ questions (textes repris de la page en ligne)
_q=open(BASE+'questions/index.html').read();QG=[]
for sec in re.findall(r'<section class="(?:sec|feuille)[^>]*>.*?</section>',_q,re.S):
    t=re.search(r'<h2[^>]*>(.*?)</h2>',sec,re.S);l=re.findall(r'<details class="qa"[^>]*><summary>(.*?)</summary><div>(.*?)</div></details>',sec,re.S)
    if t and l:QG.append((re.sub('<[^>]+>','',t.group(1)).strip(),[(x,y.replace('href="../','href="@/')) for x,y in l]))
assert sum(len(l) for _,l in QG)==_q.count('<details'),(len(QG),_q.count('<details'))
QG[-1][1][1:1]=[('Qui garde les accès\u202f?', '<p>Vous pouvez publier vous-même, avec des contenus prêts à poster. Si Fill publie pour vous, c’est avec des accès que vous créez et que vous pouvez retirer à tout moment. Fill n’est jamais l’unique administrateur d’un de vos outils.</p>'), ('Que se passe-t-il en fin de contrat\u202f?', '<p>Un dossier de restitution vous est remis : accès, fichiers, gabarits, calendrier, liste des publications. Une heure de passation est comprise si quelqu’un prend la suite. Les données de l’Espace Fill sont ensuite supprimées dans les trois mois, sauf les factures, conservées dix ans, et les créations réalisées, conservées pour pouvoir vous en remettre une copie.</p>')]
slug=lambda t:re.sub('[^a-z]+','-',t.lower().replace('é','e')).strip('-')
QCO=['e','a','c','e']
qs=f"""<section class="pg q0"><div class="w"><h1>Vos questions<span class="re">des réponses courtes</span></h1><div class="q-z"><label class="sr" for="q-i">Chercher dans les questions</label><svg viewBox="0 0 26 26" aria-hidden="true"><path d="M18 18C14.500 21 7 20.500 4.500 15C2.500 9.500 6 4 11.500 4C17.500 4 21 9.500 19 14.500C18.700 16 18.400 17 18 18L23 23.500"/></svg><input id="q-i" type="search" placeholder="Délai, prix, photo, élus" autocomplete="off" enterkeyhint="search"></div>
<p class="q-0" role="status" hidden>Rien sur ce mot. <a href="#contact">Posez-nous la question</a></p>
<div class="q-g">{''.join(f'<section class="qc {QCO[i%4]}" id="{slug(t)}"><h2>{t}</h2>{faq(l)}</section>' for i,(t,l) in enumerate(QG))}</div></div></section>"""
page('questions/index.html','',qs,ctc=contact('Une autre question','trois lignes suffisent'))
# ================================================================ outils : un dessin au fil par outil
OU=[('diagnostic/','Estimer','mon besoin','Cinq questions, une formule et son prix.','<path pathLength="1" d="M58 62C52 10 146 4 146 54C146 92 100 84 100 120"/><path pathLength="1" d="M100 150v.1"/>','e'),
('diagnostic-express/','Regarder','mon site','Une adresse, et le bilan de votre communication en une minute.','<path pathLength="1" d="M122 96C98 124 48 114 40 78C32 40 66 14 98 20C134 27 146 66 122 96C132 116 152 132 178 152"/>','a'),
('calendrier/','Prévoir','mon trimestre','Vos temps forts, et ce qu’il faut lancer pour chacun.','<path pathLength="1" d="M-60 118C34 124 66 24 46 20C24 18 26 122 62 122C104 122 126 24 106 20C84 18 86 122 122 122C164 122 186 24 166 20C144 18 146 122 260 118"/>','s'),
('espace/?demo','Essayer','l’espace client','Un compte fictif : demandes, validations, suivi.','<path pathLength="1" d="M22 88C46 92 62 124 74 144C92 88 132 34 182 16"/>','p')]
ou=f"""<section class="pg o0"><div class="w"><h1>Quatre outils<span class="re">en libre accès</span></h1><p class="pg-l">Gratuits, sans inscription.</p><div class="oz">{''.join(f'<a class="oz-c {c}" href="@/{u}"><svg viewBox="0 0 200 160" aria-hidden="true">{d}</svg><h2>{v}<span class="re">{r}</span></h2><p>{t}</p></a>' for u,v,r,t,d,c in OU)}</div></div></section>"""
page('outils-en-ligne/index.html','',ou)
# le bilan et le trimestre : mêmes données que l'ancien modèle, écrans refaits
_t=open(RACINE+'assets/t.js').read()
_d=re.search(r"calendrier-type:mois:debut.*?\*/\s*const D = (\{.*?\});\s*/\* @calendrier-type:mois:fin",_t,re.S).group(1);_p=re.search(r"calendrier-type:packs:debut.*?\*/\s*const PACKS = (\{.*?\});\s*/\* @calendrier-type:packs:fin",_t,re.S).group(1)
open(N+'assets/n/temps.js','w').write('/* temps forts types et ce qu’ils demandent, repris de assets/t.js */\nwindow.FILL_TF='+_d+';\nwindow.FILL_PK='+_p+';\n')
for f in('bilan.js','trimestre.js'):shutil.copy(ICI+f,N+'assets/n/'+f)
bl=f"""<section class="pg bl0" id="bl"><div class="w"><form class="bl-f" novalidate><h1>Votre communication<span class="re">est-elle à jour&nbsp;?</span></h1>
<label class="sr" for="bl-s">Adresse de votre site</label><input id="bl-s" name="site" inputmode="url" autocomplete="url" autocapitalize="off" spellcheck="false" placeholder="L’adresse de votre site">
<div class="pu" role="group" aria-label="Vous êtes">{''.join(f'<button type="button" aria-pressed="false" data-p="{k}">{t}</button>' for k,t in [('commune','Commune'),('collectivite','Intercommunalité'),('structure','Office, structure publique'),('entreprise','Entreprise, commerce'),('association','Association')])}</div>
<div class="bl-hab" hidden><p>Combien d’habitants&nbsp;? <span>Facultatif</span></p><div class="pu" role="group" aria-label="Nombre d’habitants">{''.join(f'<button type="button" aria-pressed="false" data-h="{k}">{t}</button>' for k,t in [('1200','Moins de 2 000'),('4500','2 000 à 8 000'),('12000','Plus de 8 000')])}</div></div>
<button type="button" class="bl-v" data-v aria-pressed="false"><i aria-hidden="true"></i><span>La personne chargée de la communication est absente, ou le poste est vacant</span></button>
<input class="miel" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true"><p class="bl-e" role="alert" hidden></p>
<button class="bt pl">Lancer le bilan {fl}</button><p class="bl-i">Une minute, gratuit. Seules les pages publiques sont lues, aucun mail n’est envoyé.</p></form>
<div class="bl-q" hidden><header><p class="bl-h"></p><p class="bl-s" role="status"></p><svg class="bl-l" viewBox="0 0 1000 40" preserveAspectRatio="none" aria-hidden="true"><path d="M4 22C120 2 220 40 340 20S560 4 680 22S880 36 996 16"/><path pathLength="1" d="M4 22C120 2 220 40 340 20S560 4 680 22S880 36 996 16"/></svg></header><div class="bl-z"></div><button type="button" class="fl bl-p">Passer les questions</button></div>
<div class="bl-r" hidden></div><noscript><p>Le bilan demande JavaScript. <a href="@/contact/">Demandez un avis par écrit</a>.</p></noscript></div></section>"""
page('diagnostic-express/index.html','',bl,js_=('n/temps.js','mois.js','n/bilan.js'))
tr=f"""<section class="pg tr0" id="tr"><div class="w"><h1>Trois mois<span class="re">à prévoir ensemble</span></h1>{lib.CH('tr-ch')}<div class="tr-g"></div><div class="tr-s" aria-live="polite"></div></div></section>"""
page('calendrier/index.html','',tr,js_=('n/temps.js','n/trimestre.js'))

# ================================================================ ressources : les articles viennent de la page générée
_r=open(BASE+'ressources/index.html').read();RS=[]
for c in re.findall(r'<article class="ra-carte.*?</article>',_r,re.S):
    g=lambda x:re.search(x,c,re.S).group(1).strip()
    t=re.search(r'class="ra-carte-t">(.*?) <span class="it">(.*?)</span>',c,re.S);m=re.findall(r'<span>([^<]*)</span>',c)
    RS.append(dict(s=g(r'href="([^"]+?)/?"'),c=g(r'data-cat="([^"]*)"'),t=t.group(1),i=t.group(2),d=g(r'ra-carte-d">(.*?)</span>'),j=m[0],m=[x for x in m if 'min' in x][0],r='ra-resv' in c))
def couv(s):
    import os
    return f'@i/r-{s}.webp' if os.path.exists(N+f'assets/n/i/r-{s}.webp') else f'@/ressources/{s}/img/p01-720.webp'
def rcarte(a,une=False,h='h2'):
    return f'<a class="rc{" une" if une else ""}" data-c="{a["c"]}" href="@/ressources/{a["s"]}/"><span class="rc-i"><img src="{couv(a["s"])}" width="720" height="900" alt="" {"" if une else "loading=lazy "}decoding="async"></span><span class="rc-t"><{h}>{a["t"]}<span class="re">{a["i"]}</span></{h}><small>{a["c"]}, {a["m"]}</small>{"<span class=rc-d>"+a["d"]+"</span>" if une else ""}</span></a>'
CATS=[c for c in ('Guide','Constat','Récit','Étude') if any(a['c']==c for a in RS)];PLU={'Guide':'Guides','Constat':'Constats','Récit':'Récits','Étude':'Études'}
rs=f"""<section class="pg rs0"><div class="w"><h1>Ressources<span class="re">à lire et à copier</span></h1>
<!-- filtres --><div class="pu rs-f" role="group" aria-label="Filtrer"><button type="button" aria-pressed="true" data-f="">Tout</button>{''.join(f'<button type="button" aria-pressed="false" data-f="{c}">{PLU[c]}</button>' for c in CATS)}</div><!-- /filtres -->
<!-- liste --><div class="rs-g">{''.join(rcarte(a,i==0) for i,a in enumerate(RS))}</div><!-- /liste --></div></section>
{sh('Deux documents','à transmettre',cartes([f'<article class="ca e"><h3>Le dossier de présentation</h3><p>Seize pages pour la personne qui décide : le service, les prix, les conditions.</p><p class="ca-l"><a class="bt" href="@/dossier/">Lire {fl}</a><a class="fl" href="@/assets/pj/fill-dossier-de-presentation.pdf" download>PDF {lib.bas}</a></p></article>',f'<article class="ca s"><h3>La communication pendant une absence</h3><p>Le guide pour préparer un départ, avec sa liste de contrôle.</p><p class="ca-l"><a class="bt" href="@/guide/">Lire {fl}</a><a class="fl" href="@/assets/pj/guide-continuite-communication.pdf" download>PDF {lib.bas}</a></p></article>'],'duo')+'<p class="rs-s"><b>Les suivre là où vous lisez</b><a class="fl" href="https://www.instagram.com/fill.communication/" target="_blank" rel="noopener">Instagram '+fl+'</a><a class="fl" href="https://www.linkedin.com/company/fill-communication/" target="_blank" rel="noopener">LinkedIn '+fl+'</a></p>','l')}"""
page('ressources/index.html','ressources/',rs)
def article(ch,s,r):
    k=ch.split('/')[1];im=typoh(couv(k)).replace('@i/',r+'assets/n/i/').replace('@/',r)
    t=re.search(r'<h1 class="d">(.*?)</h1>',s,re.S).group(1);mt=re.search(r'class="ra-cat[^"]*">(.*?)</span>',s).group(1);mn=re.search(r'<span>(\d+ min) de lecture</span>|<span>(\d+.min)',s);mn=(mn.group(1) or mn.group(2)) if mn else '';dt_=re.search(r'<time[^>]*>(.*?)</time>',s).group(1)
    s,n=re.subn(r'<section class="ph court ra-h">.*?</section>',lambda m:f'<section class="ph ra-n"><div class="w"><div><h1 class="d">{t}</h1><p>{mt}, {mn}<br>{dt_}</p></div><img src="{im}" width="720" height="900" alt=""></div></section>',s,count=1,flags=re.S);assert n==1,ch
    s=re.sub(r'<div class="ra-figs.*?</figure></div>','',s,flags=re.S)
    au=[a for a in RS if a['s'] in re.findall(r'class="ra-carte-l" href="\.\./([^"/]+)/',s)][:3]
    s=re.sub(r'<div class="ra-grille">.*?</div></div></section>',lambda m:'<div class="rs-g">'+typoh(''.join(rcarte(a,h='h3') for a in au)).replace('@i/',r+'assets/n/i/').replace('@/',r)+'</div></div></section>',s,flags=re.S)
    return s

def habille(ch,act=''):
    s=open(BASE+ch).read();r='../'*ch.count('/') if ch!='404.html' else '/'
    h=(HEAD(nav(act))+'\n'+MENU).replace('class="nbt" href="@/contact/"','class="nbt" href="@/contact/" data-cal')
    f=lambda t:typoh(t).replace('@/',r or './')
    s,n=re.subn(r'<header class="hd".*?</header>\s*<div class="mn" id="mn".*?</div>\s*</div>\s*(?=<main)',lambda m:f(h)+'\n\n',s,flags=re.S);assert n==1,(ch,n)
    s,n=re.subn(r'<footer class="ft.*?</footer>',lambda m:f(FOOT),s,flags=re.S);assert n==1,(ch,n)
    s=re.sub(r'\n<script src="[^"]*blackweek.js[^"]*" defer></script>','',s)
    s,n=re.subn('</head>',f'<link rel="stylesheet" href="{r}assets/n/chrome.css?v={V}"><link rel="stylesheet" href="{r}assets/n/reste.css?v={V}">\n</head>',s);assert n==1
    s,n=re.subn(r'(?=</body>)',f'<script src="{r}assets/n/chrome.js?v={V}" defer></script>\n',s);assert n==1
    s=s.replace('Les exemples présentés comme fictifs ne décrivent aucune structure réelle.','Les communes, commerces et entreprises des exemples (Lanvizec, Serres Rouvel, médiathèque L’Estran, Chez Lucette, Cycles Kerjean) ont été imaginés pour montrer le travail de Fill : ils ne décrivent aucune structure réelle.')
    s=re.sub(r'<section class="sec feuille lav-c" aria-labelledby="t-cm">.*?</section>','',s,flags=re.S)
    s=s.replace('t.js?v=39','t.js?v=43').replace('>Le simulateur <','>Composer mon mois <').replace('>Le diagnostic<','>Estimer mon besoin<').replace('>Le diagnostic <','>Estimer mon besoin <')
    if re.match(r'ressources/.+/',ch):s=article(ch,s,r)
    open(N+ch,'w').write(s)
RESTE=['404.html','conditions/index.html','demande/index.html','diagnostic/index.html','mentions-legales/index.html','simulateur/index.html','note/index.html','reglement/index.html']
for c in RESTE:habille(c)
# le guide : les mêmes textes que le PDF (guide.py)
import guide as gd_
def gk(l,etq):return '<div class="gz">'+''.join(f'<article class="ca {"a" if c=="a" else "s" if etq=="Limites" else ""}"><h3>{t}</h3><p>{d}</p><p class="gz-o"><b>{etq}</b>{o}</p></article>' for t,d,o,c in l)+'</div>'
gu=f"""<section class="pg gu0"><div class="w"><div><h1>La communication communale<span class="re">pendant une absence</span></h1><p class="pg-l">Ce qu’il faut préparer, ce qui doit continuer et les solutions possibles quand la personne chargée de la communication est absente. Pour les communes et les petites collectivités, libre de diffusion.</p><p class="gu-a"><a class="bt pl" href="@/assets/pj/guide-continuite-communication.pdf" download>Télécharger le PDF {lib.bas}</a><a class="fl" href="#liste">Voir la liste de contrôle {lib.bas}</a></p></div><img src="@/assets/n/i/g-couv.webp" width="720" height="1018" alt="Couverture du guide"></div></section>"""
gu+=sh('Le constat','ce qui s’arrête en premier','<div class="gz q4">'+''.join(f'<article class="ca {c}">{lib.pic(k)}<h3>{t}</h3><p>{d}</p></article>' for t,d,k,c in [('Le site et les réseaux','Les publications et les actualités.','trou','e'),('Les affiches','Les annonces des événements des semaines suivantes.','trou','e'),('Les urgences','Travaux, coupures, fermetures, alertes météo.','noeud','a'),('Le bulletin municipal','Son calendrier de bouclage, lui, ne se décale pas.','trou','e')])+'</div>','s',lead='Dans une commune de 2 000 à 10 000 habitants, la communication repose souvent sur une seule personne. Congés, arrêt, congé parental, départ non remplacé : la plupart des canaux s’arrêtent en même temps.')
gu+=sh('Avant l’absence','six éléments à rassembler',gk(gd_.AVANT,'Où le ranger'),'l',lead='La continuité se prépare une fois, puis se met à jour deux fois par an. Un dossier partagé suffit, si une deuxième personne sait où il se trouve.')
gu+=sh('Pendant l’absence','ce qui ne peut pas attendre','<div class="gp"><article class="ca e"><h3>Maintenu</h3><div><p><b>Le jour même</b>Travaux, coupures, alertes, fermetures, annonces réglementaires.</p><p><b>Deux à trois semaines avant</b>Affiche et publication des événements déjà programmés par la commune.</p></div></article><article class="ca"><h3>Réduit</h3><div><p><b>Une à deux fois par semaine</b>Actualités du site, relais des associations.</p></div></article><article class="ca gp-s"><h3>Suspendu</h3><div><p><b>Reprise au retour</b>Nouveaux projets, refonte de supports, campagnes.</p></div></article></div><p class="gz-n">Au-delà de trois semaines, le bulletin municipal est le point critique : bouclage, impression et distribution ont des dates fixes. Il faut avancer le bouclage, ou prévoir qui le prend en charge.</p>','a',lead='Tout ne doit pas continuer au même rythme. Ce qui est maintenu, réduit ou suspendu se décide avant le départ.')
gu+=sh('Quatre solutions','et leurs limites',gk(gd_.SOLUTIONS,'Limites').replace('class="gz"','class="gz q2"')+'<p class="gz-n">Dans tous les cas : désigner une seule personne qui valide, et inscrire une ligne « continuité de la communication » au budget primitif. Pour un prestataire, le service des marchés publics indique la procédure selon le montant.</p>','e',lead='Aucune n’est idéale. Le bon choix dépend de la durée de l’absence et du volume habituel.')
gu+=sh('Au retour','la reprise en quatre points','<ol class="gz q4 go">'+''.join(f'<li class="ca e"><i aria-hidden="true">{i}</i><h3>{t}</h3><p>{d}</p></li>' for i,t,d,c in gd_.RETOUR)+'</ol>','s',lead='Elle se passe mieux quand elle est préparée par la personne qui a assuré le relais.')
gu+=sh('Liste de contrôle','à cocher avant de partir','<div class="gl">'+''.join(f'<label><input type="checkbox"><i aria-hidden="true"></i><span>{t}</span></label>' for t in gd_.LISTE)+'</div>','l',id_='liste')
page('guide/index.html','ressources/',gu,ctc=contact('Un renfort','le temps d’une absence','Fill assure la communication pendant une absence, à la semaine ou au mois. Réponse sous 48&nbsp;h, avec un prix.',coche=('un\u00a0remplacement',),liens=[('Relais','690 € par semaine, 2 490 € par mois','@/relais/'),('Les formules','À l’année, dès 490 € par mois','@/formules/'),('Le guide en PDF','Huit pages, à transmettre','@/assets/pj/guide-continuite-communication.pdf')]))
shutil.copy(ICI+'reste.css',N+'assets/n/reste.css');print('reste ok')

# ================================================================ métadonnées à jour
def meta(ch,rem):
    s=open(N+ch).read()
    for a,c in rem:
        assert a in s,(ch,a);s=s.replace(a,c)
    open(N+ch,'w').write(s)
meta('outils-en-ligne/index.html',[('Cinq outils gratuits','Quatre outils gratuits'),(' calculer un prix,','')])
meta('diagnostic-express/index.html',[('Diagnostic express de votre communication','Bilan gratuit de votre communication en une minute'),('"Diagnostic express"','"Bilan de votre communication"')])

# ================================================================ dernière passe : image de partage de chaque page, police du titre annoncée
import partage
META={'ressources/index.html':('Ressources de communication : guides et modèles · Fill','Guides, modèles et études pour tenir la communication d’une commune ou d’une entreprise : calendrier 2027, vœux, budget, accessibilité. À lire et à copier.'),
'guide/index.html':(None,'Guide gratuit pour les communes : quoi préparer, quoi maintenir et quelles solutions quand la personne chargée de la communication est absente.'),
'outils-en-ligne/index.html':('Outils gratuits de communication, mairies et PME · Fill',None),
'formules/index.html':('Tarifs de communication externalisée dès 490 € · Fill',None),
'relais/index.html':('Absence en communication : un relais à la semaine · Fill','Poste vacant, congé ou arrêt : Relais assure votre communication pendant l’absence, sous 24 h après votre accord. 690 € par semaine, 2 490 € par mois.'),
'diagnostic-express/index.html':(None,'Actualités du site, agenda, réseaux sociaux, lettre, bulletin : le bilan de votre communication en une minute, puis vos priorités. Gratuit, sans inscription.')}
def finition(ch,cle=None):
    s=open(N+ch).read()
    t_,d_=META.get(ch,(None,None))
    if t_:s=re.sub(r'<title>.*?</title>',f'<title>{t_}</title>',s,count=1);s=re.sub(r'(<meta (?:property="og:title"|name="twitter:title") content=")[^"]*',lambda m:m.group(1)+t_,s)
    if d_:assert len(d_)<=160,(ch,len(d_));s=re.sub(r'(<meta (?:name="description"|property="og:description"|name="twitter:description") content=")[^"]*',lambda m:m.group(1)+d_,s)
    nom,alt=(partage.PAGES[cle or ch][0],partage.ALT[cle or ch]) if (cle or ch) in partage.PAGES else ('accueil',partage.ALT['index.html'])
    im=f'https://fill.studioes.fr/assets/og/{nom}.jpg'
    s=re.sub(r'(<meta (?:property="og:image"|name="twitter:image") content=")[^"]*',lambda m:m.group(1)+im,s)
    s=re.sub(r'(<meta property="og:image:alt" content=")[^"]*',lambda m:m.group(1)+alt,s)
    if 'ur-i.woff2" as="font"' not in s:s=re.sub(r'(<link rel="preload" href="([^"]*)assets/f/)it(\.woff2"[^>]*>)',lambda m:m.group(0)+'\n'+m.group(1)+'ur-i'+m.group(3),s,count=1)
    open(N+ch,'w').write(s)
if __name__=='__main__':
    for c in [*partage.PAGES,*RESTE]:
        if c not in('dossier/index.html','espace/index.html'):finition(c)
    print('partage ok')
