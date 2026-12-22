import sys,os;sys.path.insert(0,'/home/claude/bilan/v5');os.chdir('/home/claude/bilan/v5')
import cards;from cards import *
S='/home/claude/site/p/'
add('hs1',800,img(V+'a_danakil.jpg','60% 50%',1.06),'Photographie','concerts et festivals','mono','rare',t=38)
for k,f,pos,t in [('q1',V+'a_fouine.jpg','50% 20%','La Fouine'),('q2',V+'a_helena.jpg','50% 30%','Helena'),('q3','src/a_bekar.jpg','55% 30%','Bekar'),('q4',V+'a_rimk.jpg','45% 20%','Rim’K'),('q5',V+'a_genezio.jpg','50% 25%','Genezio'),('q6',V+'a_mentissa.jpg','50% 30%','Mentissa'),('q7',V+'a_matmatah.jpg','50% 40%','Matmatah'),('q8','src/a_faye.jpg','50% 25%','Gaël Faye'),('q9',V+'a_aupinard.jpg','50% 40%','Aupinard'),('q10',V+'a_starfish.jpg','50% 40%','Starfish'),('q11',V+'a_rdm.jpg','50% 25%','Ramoneurs'),('q12',S+'franglish-1.jpg','50% 40%','Franglish')]: add(k,340,img(f,pos),t,'','',t=30)
for k,f,pos,t in [('q13','biga-ranx-1','50% 40%','Biga Ranx'),('q14','dali-1','50% 40%','Dali'),('q15','kemmler-1','50% 40%','Kemmler'),('q16','jahneration-1','50% 40%','Jahneration')]: add(k,340,img(S+f+'.jpg',pos),t,'','',t=30)
add('u1',500,img(V+'f_pf.jpg','50% 40%'),'Les Petites Folies','le public','',t=28)
add('u2',500,img(V+'f_eu.jpg','45% 45%'),'L’Eucalyptus','le public','',t=28)
add('u3',500,img(V+'c_foule.jpg','50% 40%'),'Au premier rang','le public','',t=28)
add('u4',500,img(V+'f_ns.jpg','50% 50%'),'No Skip','le public','',t=28)
add('w1',540,img(S+'philippe-katerine-1.jpg','50% 40%'),'Soirée','un concert ou une demi-journée','350 €',t=34)
add('w2',540,img(V+'f_fd.jpg','36% 0%',1.13),'Journée ou festival','une journée entière,<br>ou chaque jour d’un festival','550 € par jour',t=30)
add('w3',540,img(V+'c_toast.jpg','60% 50%'),'Livraison','sélection sous trois jours,<br>le soir même en option','option : 150 €',t=34)
cards.CSS2=1
src=open('../v6/tex7.py').read();src=src[src.index("O='../v6/t7'"):]
import cv2,numpy as np
from playwright.sync_api import sync_playwright
sys.argv=['x','hs1','u1','u2','u3','u4','w1','w2','w3']+[f'q{i}' for i in range(1,17)]
# prix : encoche plus lisible
for k in ('w1','w2','w3'): cards.C[k]=(540,cards.C[k][1].replace('</style>','.tab{font:700 calc(19*var(--k))/calc(22*var(--k)) B!important;height:calc(47*var(--k))!important}</style>',1))
exec(src)
