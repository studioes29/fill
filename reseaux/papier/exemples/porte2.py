"""« Vos portes ouvertes » : une semaine, un verrou à ouvrir. La porte change de peinture à chaque page."""
import re
from ico import *
src=open('/tmp/w/cv4/porte_k.py').read();G={};exec(src,G);Q=G['Q'];Y=G['y'];X0=G['X']
E,C,L,S,B,Cd='#1B1A1D','#FF8A6B','#B8A4FF','#FFF4DF','#8D77E6','#E2694B'
# (n, titre, suite, supports, porte, cadre, texte, échange de couleurs du verrou, verrou)
P=[(6,'Fixer la date','avant tout le reste',[('carte','Sur la fiche Google','« Portes ouvertes, samedi 10 avril »'),('agenda','En événement Facebook','« De 10 h à 18 h, entrée libre »')],L,C,E,{},0),
(5,'Préparer la page','qui répond à tout',[('site','Sur le site, le programme','« Une visite toutes les heures »'),('carte','Sur le site, l’accès','« Parking gratuit, accès de plain-pied »')],C,L,E,{C:L,L:C},1),
(4,'Annoncer','à ceux qui vous suivent',[('post','Sur Facebook et Instagram','« On vous ouvre les portes ! »'),('affiche','En affiche, chez les voisins','« Samedi 10 avril, 10 h à 18 h »'),('mail','Par mail','« Vous êtes les premiers prévenus »')],S,C,E,{S:L},2),
(3,'Prévenir la presse','et la radio locale',[('presse','Au correspondant du journal','« Deux photos et le programme joints »'),('radio','À la radio','« Une annonce de trois lignes »')],L,E,E,{},3),
(2,'Entrer dans','les agendas du coin',[('agenda','Office de tourisme','« Samedi 10 avril, gratuit »'),('site','Site de la commune','« Portes ouvertes, de 10 h à 18 h »')],E,C,S,{E:L},4),
(1,'Montrer','les coulisses',[('photo','En semaine, deux coulisses','« Voici ce que vous verrez samedi »'),('story','En story, la veille','« C’est demain, dès 10 h »')],C,L,E,{C:S},5),
(0,'Le jour J','et le lendemain',[('photo','Pendant la journée','Des photos, une courte vidéo'),('post','Le lendemain','« Merci d’être venus »'),('mail','Aux visiteurs','« On garde le contact ? »')],L,C,E,{},None)]
XB=846;Z=1.42
def swap(s,m):
    if not m:return s
    k={a:f'@{i}@' for i,a in enumerate(m)}
    for a,t in k.items():s=s.replace(a,t)
    for i,(a,b) in enumerate(m.items()):s=s.replace(f'@{i}@',b)
    return s
def texte(p):
    n,t,s,R,po,ca,k,m,v=p;y=1350-44-len(R)*126;pal=dict(c=C if po not in(C,) else L,l=L if po not in(L,) else S,p=S if k==E else E)
    a,b=rangs(R,54,y,126,k=k,fs=36,**pal)
    sem=f'Semaine {7-n} sur 6' if n else 'Dans six semaines'
    num=SV(f'<circle cx="300" cy="590" r="216" fill="{k}"/><circle cx="226" cy="560" r="32" fill="{S}"/><circle cx="374" cy="560" r="32" fill="{S}"/><path d="M204 656q96 92 192 0" fill="none" stroke="{S}" stroke-width="26" stroke-linecap="round"/>') if not n else f'<b class="x" style="left:36px;top:372px;font-size:470px;line-height:.9;letter-spacing:-.08em;color:{k}">{7-n}</b><b class="x" style="left:56px;top:322px;font-size:44px;line-height:1.1;letter-spacing:-.04em;color:{k}">{n} semaine{"s" if n>1 else ""} avant</b>'
    return f'<h1 class="x" style="left:48px;top:58px;font-size:{136 if len(t)<14 else 104}px;line-height:.9;letter-spacing:-.065em;color:{k}">{t}</h1><i class="x" style="left:56px;top:{188 if len(t)<14 else 164}px;font-size:80px;line-height:1.05;font-weight:360;color:{k}">{s}</i>{num}{a}{SV(b)}'
def verrou(p):
    n,t,s,R,po,ca,k,m,v=p
    if v is None:return []
    s_=re.sub(r'(<circle [^>]*r="8"[^>]*/>)(<path [^>]*l8 8"[^>]*/>)',r'<g>\1\2</g>',Q[v]);l=re.findall(r'<g.*?</g>|<text.*?</text>|<[a-z]+ [^>]*/>',s_)
    yy={0:640,1:620,2:560,3:600,4:620,5:630}[v];return [swap(e,m) for e in l],f'translate({XB} {yy}) scale({Z}) translate({-X0} {-Y[v]})'
def aplat(p):
    n,t,s,R,po,ca,k,m,v=p;h=SV(f'<rect width="1080" height="1350" fill="#FFF4DF"/><rect width="{XB}" height="1350" fill="{po}"/><rect x="{XB+98}" width="300" height="1350" fill="{ca}"/>');r=verrou(p)
    return h+texte(p)+(SV(f'<g transform="{r[1]}">{"".join(r[0])}</g>') if r else '')
if __name__=='__main__':cv2.imwrite('v4.jpg',np.hstack([cv2.resize(rendre(aplat(p))[...,:3],(400,500),interpolation=3) for p in P]))
