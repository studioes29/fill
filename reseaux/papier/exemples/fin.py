"""Dernière page de chaque post : la même, au mot près, sur la pile du sujet."""
from ico import *
import sys
def fin(im,out,clair,t):
    k='#FBF4E6' if not clair else '#1A1A1A';l='#B8A4FF' if not clair else '#A890FB'
    q=rendre(f'<h1 class="x" style="left:84px;top:92px;font-size:112px;line-height:.95;letter-spacing:-.035em;color:{k}">Pas le temps ?</h1><i class="x" style="left:88px;top:204px;font-size:74px;line-height:1.1;font-weight:350;color:{k}">Fill s’en occupe pour vous</i><b class="x" style="left:89px;top:318px;font-size:41px;line-height:1.2;letter-spacing:-.025em;color:{k}">{t}</b><b class="x" style="left:89px;top:372px;font-size:41px;line-height:1.2;letter-spacing:-.025em;color:{k if clair else "#FF8A6B"}">Dès 490 € par mois, fill.studioes.fr</b>'+SV(f'<g transform="translate(846 164) scale(.112)">{LOGO(k,l,"#FF8A6B")}</g>'))
    b=cv2.resize(cv2.imread(im),(1080,1350),interpolation=cv2.INTER_AREA).astype('f4');q=cv2.resize(q,(1080,1350),interpolation=cv2.INTER_AREA).astype('f4');a=q[...,3:]/255;cv2.imwrite(out,(b*(1-a)+q[...,:3]*a).astype('u1'),[1,95])
F={'5':('t5.jpg','l5_9.jpg',1,'Vous transmettez, nous écrivons et publions.'),'7':('t7.jpg','l7_7.jpg',0,'Vous envoyez l’information, nous la publions.'),'12':('t12.jpg','l12_9.jpg',1,'Des publications que tout le monde peut lire.'),'14':('t14.jpg','l14_10.jpg',0,'Annonces, affiche, presse et publications.')}
for a in sys.argv[1:]:fin(*F[a])
