"""12 janvier. « Tout le monde peut vous lire ? » : une publication ordinaire, quatre lecteurs, un geste pour chacun."""
from impr import *
import re
CW,CH=920,1180
S=lambda k,e,w:f'stroke="{co(k,e)}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"'
T=lambda t,x,y,s,k,e,ex='',ls=-.03,w=800:f'<text x="{x}" y="{y}" font-family="Br" font-weight="{w}" font-size="{s}" letter-spacing="{s*ls:.1f}" fill="{co(k,e)}" {ex}>{t}</text>'
def affiche(e,x,y,z=1.,flou=0,petit=True):
    """l'affiche du concert, 620 x 620 ; ses informations en tout petit"""
    f=f'filter="blur({flou}px)"' if 0 else (f'style="filter:blur({flou}px)"' if flou else '')
    g=f'<g transform="translate({x} {y}) scale({z})"><g {f}><rect width="620" height="620" fill="{co("L",e)}"/>'
    g+=f'<circle cx="446" cy="196" r="132" fill="{co("C",e)}"/><path d="M388 272V142l128 -28v130" {S("K",e,21)}/><ellipse cx="362" cy="274" rx="36" ry="27" fill="{co("K",e)}"/><ellipse cx="490" cy="246" rx="36" ry="27" fill="{co("K",e)}"/>'
    g+=T('Concert',38,442,122,'K',e)+T('d’hiver',38,550,122,'K',e)
    if petit:g+=f'<text x="42" y="590" font-family="It" font-weight="600" font-size="15.500" fill="{co("K",e)}">Samedi 16 janvier, 18 h, église du bourg, entrée libre</text>'
    return g+'</g></g>'
def couv(e):
    k=co('K',e);z=1.29;f=lambda t,y:f'<text x="188" y="{y}" text-anchor="middle" font-family="It" font-weight="700" font-size="19" letter-spacing="-.5" fill="{k}">{t}</text>'
    g=f'<g transform="translate(52 346) scale(1.316)"><rect width="620" height="600" fill="{co("L",e)}"/><circle cx="496" cy="132" r="96" fill="{co("C",e)}"/><path d="M456 186V94l90 -20v92" {S("K",e,18)}/><ellipse cx="437" cy="188" rx="26" ry="20" fill="{k}"/><ellipse cx="527" cy="168" rx="26" ry="20" fill="{k}"/>'+T('Concert',34,142,101,'K',e)+T('d’hiver',34,234,101,'K',e)+f('Samedi 16 janvier',434)+f('à 18 h, à l’église',458)+f('Entrée libre',482)+'</g>'
    return titre(e,'Tout le monde','peut vous lire ?',52,58,126,92)+SV(g,CW,CH)
def cadre(e,x,y,w,h,tx,aff=True):
    """une publication : en-tête, image, texte"""
    k=co('K',e);g=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="26" fill="{co("P",e)}" stroke="{k}" stroke-width="7"/><circle cx="{x+56}" cy="{y+52}" r="26" fill="{co("C",e)}"/><rect x="{x+98}" y="{y+34}" width="190" height="15" rx="7" fill="{k}"/><rect x="{x+98}" y="{y+60}" width="110" height="12" rx="6" fill="{co("k",e)}"/>'
    return g
def p2(e):
    k=co('K',e);x,y=52,300
    g=cadre(e,x,y,816,650,'')+affiche(e,x+30,y+104,.565)
    h=titre(e,'Une publication','comme on en voit tous les jours',52,58,116,62)
    h+=f'<p class="x" style="left:{x+410}px;top:{y+110}px;font:600 40px/1.35 It;color:{k}">VENEZ NOMBREUX<br>ON VOUS ATTEND</p><p class="x" style="left:{x+410}px;top:{y+318}px;font:600 34px/1.4 It;color:{k}">#concertdhiver<br>#egliseubourg</p>'.replace('egliseubourg','eglisedubourg')
    for i in range(6):g+=f'<g transform="translate({x+434+i*58} {y+262}) scale(.24)"><circle r="100" fill="{co("C",e)}"/><circle cx="-33" cy="-14" r="14" fill="{k}"/><circle cx="33" cy="-14" r="14" fill="{k}"/><path d="M-44 28q44 42 88 0" {S("K",e,13)}/></g>'
    g+=f'<path d="M{x+58} {y+546}c-26 -20 -36 -30 -36 -46 0 -24 28 -26 36 -6 8 -20 36 -18 36 6 0 16 -10 26 -36 46z" transform="translate(4 28)" fill="{k}"/><path d="M{x+140} {y+528}h64a12 12 0 0 1 12 12v32a12 12 0 0 1 -12 12h-36l-18 18v-18h-10a12 12 0 0 1 -12 -12v-32a12 12 0 0 1 12 -12z" {S("K",e,8)}/>'
    h+=f'<b class="x" style="left:52px;top:996px;font-size:50px;color:{k}">Quatre personnes ne la liront pas</b><p class="x" style="left:53px;top:1064px;font-size:37px;color:{k}">En France, une sur sept vit avec un handicap.</p>'
    return SV(g,CW,CH)+h
def page(e,a,b,dessin,R,A=126,B=66):
    h=titre(e,a,b,52,58,A,B);h2,g2=lignes(R,e,52,908,132,38,1.);return h+h2+SV(f'<path d="M52 872H868" {S("K",e,5)}/>'+dessin(e)+g2,CW,CH)
def d_jeanne(e):
    k=co('K',e);g=f'<rect x="80" y="340" width="250" height="470" rx="44" fill="{k}"/><rect x="100" y="362" width="210" height="426" rx="26" fill="{co("C",e)}"/>'
    # le téléphone lit à voix haute
    for i,(r,o) in enumerate(((62,1),(104,1))):
        a=.62;g+=f'<path d="M{196+r*np.cos(-a):.0f} {575+r*np.sin(-a):.0f}A{r} {r} 0 0 1 {196+r*np.cos(a):.0f} {575+r*np.sin(a):.0f}" {S("K" if r<100 else "K",e,20)}/>'
    g+=f'<path d="M122 548h34l42 -38v130l-42 -38h-34z" fill="{k}"/>'
    g+=f'<path d="M420 372h420a28 28 0 0 1 28 28v344a28 28 0 0 1 -28 28H420a28 28 0 0 1 -28 -28V400a28 28 0 0 1 28 -28z" fill="{co("L",e)}"/><path d="M394 520l-42 40 42 44z" fill="{co("L",e)}"/>'
    for i,t in enumerate(('« Image.','Venez','nombreux. »')):g+=T(t,436,484+i*90,71,'K',e)
    return g
def d_paul(e):
    k=co('K',e);V=((262,582),(658,582))
    A=f'<rect x="52" y="326" width="816" height="512" fill="{co("L",e)}"/>'+T('Concert d’hiver',460,412,76,'K',e,'text-anchor="middle"')+T('16',V[0][0],630,176,'K',e,'text-anchor="middle"')+T('18 h',V[1][0],620,138,'K',e,'text-anchor="middle"')+T('Église du bourg',460,812,62,'K',e,'text-anchor="middle"')
    # sans lunettes, tout est flou ; dans les verres, c'est net
    return f'<clipPath id="q{e}"><rect x="52" y="326" width="816" height="512"/></clipPath><clipPath id="v{e}">'+''.join(f'<circle cx="{x}" cy="{y}" r="146"/>' for x,y in V)+f'</clipPath><g clip-path="url(#q{e})"><g style="filter:blur(13px)">{A}</g></g><g clip-path="url(#v{e})">{A}</g>'+''.join(f'<circle cx="{x}" cy="{y}" r="152" {S("K",e,26)}/>' for x,y in V)+f'<path d="M412 560q48 -40 96 0" {S("K",e,26)}/>'
def d_ines(e):
    k=co('K',e);g=f'<rect x="120" y="330" width="680" height="500" rx="34" fill="{k}"/><rect x="146" y="356" width="628" height="448" rx="16" fill="{co("L",e)}"/><path d="M290 804c0 -130 70 -186 170 -186s170 56 170 186z" fill="{co("C",e)}"/><circle cx="460" cy="512" r="104" fill="{co("P",e)}"/><path d="M356 512a104 104 0 0 1 208 0c-40 -4 -70 -24 -88 -54 -22 34 -62 54 -120 54z" fill="{k}"/><circle cx="426" cy="528" r="11" fill="{k}"/><circle cx="494" cy="528" r="11" fill="{k}"/><ellipse cx="460" cy="572" rx="22" ry="17" fill="{k}"/>'
    g+=f'<circle cx="694" cy="438" r="56" fill="{k}"/><path d="M668 426h17l22 -20v64l-22 -20h-17z" fill="{co("P",e)}"/><path d="M660 474l68 -72" {S("K",e,20)}/><path d="M660 474l68 -72" {S("P",e,8)}/>'
    g+=f'<rect x="190" y="700" width="540" height="78" rx="12" {S("K",e,6)} stroke-dasharray="4 16"/>'
    return g
def d_karim(e):
    k=co('K',e);return ''.join(f'<text x="52" y="{470+i*166}" font-family="Br" font-weight="800" font-size="174" textLength="816" lengthAdjust="spacingAndGlyphs" fill="{co(q,e)}">{t}</text>' for i,(t,q) in enumerate((('VENEZNOM','K'),('BREUXON','K'),('VOUSATTEND','K'))))
def p7(e):
    k=co('K',e);x,y=52,292;g=cadre(e,x,y,816,840,'')+affiche(e,x+30,y+104,.565,0,False);h=titre(e,'La même','lisible par tous',52,58,126,72)
    g=g.replace('</g></g>','</g></g>',1)
    h+=f'<p class="x" style="left:{x+410}px;top:{y+100}px;font:700 42px/1.3 It;letter-spacing:-.03em;color:{k}">Concert d’hiver</p><p class="x" style="left:{x+410}px;top:{y+166}px;font:500 37px/1.42 It;color:{k}">Samedi 16 janvier<br>à 18 h, église<br>du bourg.<br>Entrée libre. ♪<br>#ConcertDHiver</p>'
    g+=f'<path d="M{x+30} {y+500}H{x+786}" {S("K",e,4)}/>'
    for i,(a,b) in enumerate((('Odette','entend la date et le lieu'),('Paul','lit l’affiche sans lunettes'),('Inès','comprend sans le son'),('Karim','lit des phrases courtes'))):
        yy=y+530+i*74;g+=f'<circle cx="{x+58}" cy="{yy+27}" r="27" fill="{co("LCLC"[i],e)}"/><path d="M{x+45} {yy+27}l10 11 19 -22" {S("K",e,8)}/>';h+=f'<p class="x" style="left:{x+104}px;top:{yy+3}px;font-size:38px;color:{k}"><b style="font-size:39px">{a}</b> {b}</p>'
    return SV(g,CW,CH)+h
def p8(e):
    k=co('K',e);h=titre(e,'Avant de publier','six questions à se poser',52,58,112,68);g=''
    for i,t in enumerate(('La date est-elle écrite dans le texte ?','L’image est-elle décrite ?','Se lit-elle à bout de bras ?','La vidéo a-t-elle ses sous-titres ?','Les phrases sont-elles courtes ?','Le mot-dièse a-t-il ses majuscules ?')):
        y=318+i*138;g+=f'<rect x="54" y="{y}" width="72" height="72" rx="15" {S("K",e,8)}/>'+(f'<path d="M72 {y+36}l17 19 38 -52" {S("C" if i%2 else "L",e,17)}/>')+(f'<path d="M52 {y-34}H868" {S("K",e,3)} opacity=".3"/>' if i else '');h+=f'<b class="x" style="left:160px;top:{y+11}px;font-size:{42}px;line-height:1.15;color:{k}">{t}</b>'
    return h+SV(g,CW,CH)
PG=[couv,p2,
lambda e:page(e,'Odette','écoute son téléphone',d_jeanne,[('post','Écrire la date et le lieu dans le texte','l’affiche seule reste muette'),('photo','Décrire l’image','« Affiche du concert du 16 janvier »')]),
lambda e:page(e,'Paul','a oublié ses lunettes',d_paul,[('affiche','Peu de mots, en gros','la date se lit à bout de bras'),('ecran','Du foncé sur du clair','jamais de texte posé sur une photo')]),
lambda e:page(e,'Inès','regarde sans le son',d_ines,[('story','Sous-titrer chaque vidéo','« Le conseil se réunit jeudi à 20 h »'),('post','Dire l’essentiel dans le texte','en une phrase, au début')]),
lambda e:page(e,'Karim','est dyslexique',d_karim,[('papier','Des phrases courtes, en minuscules','« On vous attend samedi à 18 h »'),('post','Une majuscule par mot-dièse','').__class__(('post','Des majuscules dans le mot-dièse','#ConcertDHiver'))]),
p7,p8]
if __name__=='__main__':
    q=[int(a) for a in sys.argv[1:]] or range(1,9)
    with Presse() as P:
        for i in q:cv2.imwrite(f'f12_{i}.png',P.tirer(PG[i-1],CW,CH,i+20))
    F=[cv2.resize(cv2.imread(f'f12_{i}.png'),(640,821),interpolation=3) for i in range(1,9)]
    cv2.imwrite('/tmp/w/v.jpg',np.vstack([np.hstack(F[:4]),np.hstack(F[4:])]))
