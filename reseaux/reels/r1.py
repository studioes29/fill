from reel import *
c = lambda n: f'/home/claude/reels/cap/dx-{n}.png'
reel('r1-diagnostic-express', 'lavc',
     ('Votre communication', 'est-elle à jour ?', 'Votre communication est-elle à jour ?'),
     [('Donnez l’adresse de votre site.', [(c('a1'), None), (c('a2'), None), (c('a3'), None), (c('b'), (117, 205))]),
      ('Fill le parcourt et vous pose trois questions sur vos réseaux.', [(c('c'), None)]),
      ('Puis il dresse le bilan : actualités, agenda, lettre d’information, bulletin.', [(c('r0'), None), (c('r1'), None), (c('r2'), None)]),
      ('En une minute, vous savez par où commencer.', [(c('r3'), None), (c('r4'), None)])],
     ('Le diagnostic express est gratuit et sans inscription. Essayez-le sur le site de Fill.', 'Gratuit,', 'sans inscription.'), url='fill.studioes.fr/diagnostic-express')
