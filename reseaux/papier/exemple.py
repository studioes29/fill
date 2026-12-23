"""Exemple complet et court : une couverture, une page de conseils, la dernière page. python3 exemple.py <photo.jpg> <dossier de sortie>"""
import sys,os
from papier import *
f,D=sys.argv[1],sys.argv[2];os.makedirs(D,exist_ok=True);w,h=FORMATS['carte1']
with Presse() as P:
    a=grain(P.plat(titre('Un exemple','la suite du titre',150,84)+photo(f,40,400,840,740,1130),w,h),3)
    t,g=lignes([('site','Sur votre site','« Ouvert tout l’hiver »'),('post','Sur Facebook et Instagram','« On vous attend samedi »'),('affiche','Chez les voisins','« Samedi 10 avril, 10 h à 18 h »')],360)
    b=grain(P.plat(titre('Trois endroits','et la phrase à écrire',112,70)+t+SV(g,w,h),w,h),4)
imprimer('carte1',a,LAVANDE,D+'/p01.jpg');imprimer('carte2',b,CORAIL,D+'/p02.jpg');fin(a,NOIR,'Vous envoyez l’information, nous la publions.',D+'/p03.jpg')
planche_contact([D+f'/p0{i}.jpg' for i in(1,2,3)],D+'/planche.jpg')
