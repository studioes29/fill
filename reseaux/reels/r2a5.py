from reel import *
c = lambda n: f'/home/claude/reels/cap/{n}.png'
reel('r2-estimer-mon-besoin', 'sable', ('De combien de communication', 'avez-vous besoin ?', 'De combien de communication avez-vous besoin ?'),
     [('Répondez à cinq questions sur votre structure et vos canaux.', [(c('dq-00'), (195, 508)), (c('dq-01'), None), (c('dq-02'), None), (c('dq-06'), None), (c('dq-07'), None)]),
      ('Vous obtenez la formule adaptée, son prix et vos priorités.', [(c('dq-09'), None), (c('dq-10'), None)]),
      ('Tout reste ajustable, avant de demander quoi que ce soit.', [(c('dq-11'), None)])],
     ('Deux minutes, sur le site de Fill.', 'Deux minutes,', 'cinq questions.'), url='fill.studioes.fr/diagnostic')
reel('r3-simulateur-de-prix', 'corc', ('Combien coûte un mois', 'de communication ?', 'Combien coûte un mois de communication ?'),
     [('Composez le vôtre : publications, actualités, lettre d’information, affiche.', [(c('si-01'), (293, 393)), (c('si-02'), None), (c('si-03'), None), (c('si-04'), None)]),
      ('Le prix se calcule pendant que vous composez.', [(c('si-04'), (310, 803))]),
      ('Vous voyez la formule adaptée, le coût du mois et celui de la première année.', [(c('si-05'), None), (c('si-06'), None)])],
     ('Le simulateur est en libre accès, sur le site de Fill.', 'En libre accès,', 'sans inscription.'), url='fill.studioes.fr/simulateur')
reel('r4-espace-de-demonstration', 'lav', ('Externaliser,', 'ça ressemble à quoi ?', 'Externaliser sa communication, ça ressemble à quoi, au quotidien ?'),
     [('Ouvrez l’espace de démonstration : un compte fictif, rien à installer.', [(c('es-00'), (324, 613)), (c('es-01'), None)]),
      ('Vous déposez une demande en quelques lignes.', [(c('en-02'), None), (c('en-03'), None)]),
      ('Vous suivez son avancement et vous relisez chaque livrable.', [(c('ev-02'), None), (c('ev-03'), None)]),
      ('Demandes, unités, prochaines parutions : le mois se lit d’un coup d’œil.', [(c('es-02'), None), (c('es-03'), None)])],
     ('Essayez-le sur le site de Fill.', 'À essayer,', 'sans compte.'), url='fill.studioes.fr/outils-en-ligne')
reel('r5-ressources', 'lavf', ('Par où commencer', 'sa communication ?', 'Par où commencer pour tenir sa communication ?'),
     [('Les ressources de Fill sont gratuites : guides du mois, calendrier 2027, kit de vœux.', [(c('re-02'), None), (c('re-03'), None), (c('re-04'), None)]),
      ('Chaque guide se lit en quelques minutes, avec ses dates et ses exemples.', [(c('rk-00'), None), (c('rk-02'), None), (c('rk-03'), None)]),
      ('Le dossier de présentation et le guide pour les communes se téléchargent.', [(c('re-01'), None)])],
     ('À lire sur le site de Fill.', 'À lire,', 'quand vous voulez.'), url='fill.studioes.fr/ressources')
