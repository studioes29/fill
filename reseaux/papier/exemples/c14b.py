"""14 janvier. « Vos portes ouvertes commencent six semaines avant » : l'annonce à languettes. Une semaine passée, une languette de moins."""
from c7 import *
J=[42,35,28,21,14,7];C,L='#FF8A6B','#B8A4FF';YB=972   # haut des languettes
def photo(n,x,y,w,h,zw,dx,dy,fil=''):return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;overflow:hidden"><img src="file:///home/claude/ph/img/{n}.jpg" style="position:absolute;width:{zw}px;left:{dx}px;top:{dy}px;{fil}"></div>'
def langues(actif=None,cc=C):
    w=CW/6;h='';g=f'<path d="M0 {YB}H{CW}" stroke="{N}" stroke-width="3" stroke-dasharray="4 11" stroke-linecap="round" opacity=".55"/>'
    for i,j in enumerate(J):
        if i==actif:g+=f'<rect x="{i*w:.1f}" y="{YB+4}" width="{w:.1f}" height="{CH-YB}" fill="{cc}"/>'
        g+=f'<text transform="translate({(i+.5)*w+24:.1f} {CH-26}) rotate(-90)" font-family="Br" font-weight="800" font-size="70" letter-spacing="-1.5" fill="{N}">J−{j}</text>'
        if i:g+=f'<path d="M{i*w:.1f} {YB}V{CH}" stroke="{N}" stroke-width="1.500" opacity=".35"/>'
    return g
def couv(P):
    h=BG+f'<h1 class="x" style="left:48px;top:50px;font-size:132px;line-height:.92;color:{N}">Vos portes<br>ouvertes</h1><i class="x" style="left:54px;top:296px;font-size:59px;line-height:1.1;color:{N}">commencent six semaines avant</i>'+photo('po-potier',40,392,840,546,1080,-128,-70,'filter:contrast(1.04) saturate(1.03)')+SV(langues(),CW,CH);return grain(P.plat(h,CW,CH),21)
def rang(R,y,dy,z=1.02):
    h=g=''
    for i,(t,u,v) in enumerate(R):
        yy=y+i*dy;g+=IC(t,56,yy,z);h+=f'<b class="x" style="left:{56+92*z+28:.0f}px;top:{yy-2}px;font-size:42px;line-height:1.15;color:{N}">{u}</b><p class="x" style="left:{57+92*z+28:.0f}px;top:{yy+51}px;font-size:38px;color:{N}">{v}</p>'
    return h,g
def pourquoi(P):
    h,g=rang([('papier','Le bulletin se boucle tôt','souvent un mois avant sa sortie'),('presse','La presse prévoit sa semaine','et choisit ce qu’elle couvre'),('agenda','Vos visiteurs aussi','un samedi, ça se réserve')],368,190,1.22)
    s=''.join(f'<path d="M52 {368+190*i-37}H868" stroke="{N}" stroke-width="3" opacity=".22"/>' for i in(1,2))
    return grain(P.plat(BG+tt('Six semaines','pourquoi si tôt ?',124,78,60)+h+SV(g+s+langues(),CW,CH),CW,CH),22)
def semaine(P,k,a,b,ph,R):
    h,g=rang(R,700,132);return grain(P.plat(BG+tt(a,b,112,68,54)+photo(ph[0],52,282,816,376,*ph[1:])+h+SV(g+langues(k,L if k in(0,3) else C),CW,CH),CW,CH),23+(k or 0))
def jour(P):
    h,g=rang([('photo','Pendant la journée','des photos, une courte vidéo'),('mail','Le lendemain','« Merci d’être venus si nombreux »')],700,132);return grain(P.plat(BG+tt('Le jour J','et le lendemain',112,68,54)+photo('atelier-couronnes',52,282,816,376,816,0,-330)+h+SV(g,CW,CH),CW,CH),33)
SEM=[(0,'Fixer la date','avant tout le reste',('br-machine',1010,-20,-395),[('carte','Sur la fiche Google','« Portes ouvertes, samedi 10 avril »'),('agenda','En événement Facebook','« De 10 h à 18 h, entrée libre »')]),
(1,'Préparer','la page qui répond à tout',('po-atelier',816,0,-110),[('site','Le programme','« Une visite toutes les heures »'),('carte','L’accès','« Parking gratuit, plain-pied »')]),
(2,'Annoncer','à ceux qui vous suivent',('po-verrier',816,0,-70),[('post','Sur Facebook et Instagram','« On vous ouvre les portes ! »'),('affiche','En affiche, chez les voisins','« Samedi 10 avril, 10 h à 18 h »')]),
(3,'Prévenir','la presse et la radio',('atelier-ceramique',816,0,-560),[('presse','Le correspondant du journal','« Deux photos et le programme »'),('radio','La radio locale','« Une annonce de trois lignes »')]),
(4,'Entrer','dans les agendas du coin',('ja-allee',816,0,-330),[('agenda','L’office de tourisme','« Samedi 10 avril, gratuit »'),('site','Le site de la commune','« Portes ouvertes aux serres »')]),
(5,'Montrer','les coulisses',('br-main',816,0,-90),[('photo','En semaine, deux photos','« Voici ce que vous verrez »'),('story','La veille, en story','« C’est demain, dès 10 h »')])]
if __name__=='__main__':
    with Presse() as P:
        F=[couv(P),pourquoi(P)]+[semaine(P,*s) for s in SEM]+[jour(P)]
    for i,f in enumerate(F):cv2.imwrite(f'g14_{i+1}.png',f)
    F=[cv2.copyMakeBorder(cv2.resize(f,(500,641),interpolation=3),6,6,6,6,0,value=(90,60,60)) for f in F]+[np.zeros((653,512,3),'u1')];cv2.imwrite('/tmp/w/v.jpg',np.vstack([np.hstack(F[:5]),np.hstack(F[5:])]))
