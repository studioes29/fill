# Affiche « après » du loto : le titre est le village, la lune est la boule du 13. Trois encres (nuit, vermillon, jaune) sur papier crème, imprimées à la façon d'une risographie.
import random,math,io
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.transformPen import TransformPen
from playwright.sync_api import sync_playwright
import numpy as np
from PIL import Image
from scipy import ndimage as nd
N='/home/claude/envoi/af/node_modules/'
G=TTFont(N+'@fontsource/gasoek-one/files/gasoek-one-latin-400-normal.woff2');gs=G.getGlyphSet();cm=G.getBestCmap()
NU,VE,JA,CR='#152052','#F2452D','#FFC22E','#FBF0DA'   # nuit, vermillon, jaune, papier
def lettre(c,x,y,w,h):  # la lettre remplit la boite (x, y = coin haut gauche)
    g=gs[cm[ord(c)]];b=BoundsPen(gs);g.draw(b);x0,y0,x1,y1=b.bounds;sx,sy=w/(x1-x0),h/(y1-y0);p=SVGPathPen(gs);g.draw(TransformPen(p,(sx,0,0,-sy,x-x0*sx,y+y1*sy)));return p.getCommands()
SOL=1068
o=[]
def poly(pts,f,ex=''):o.append('<polygon points="%s" fill="%s" %s/>'%(' '.join('%.1f,%.1f'%p for p in pts),f,ex))
def rect(x,y,w,h,f,ex=''):o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" {ex}/>')
def fen(x,y,n=None,w=46,h=58,al=1):  # une fenêtre est une case de carton : allumée, elle porte son numéro
    if al:
        rect(x,y,w,h,JA);o.append(f'<text x="{x+w/2}" y="{y+h*.69}" text-anchor="middle" font-family="Ga" font-size="{h*.5}" fill="{NU}" letter-spacing="-.5">{n}</text>')
    else: rect(x,y,w,h,NU)
def chem(x,y,w=34,h=62):rect(x,y,w,h,CR);rect(x-5,y-10,w+10,13,VE)
def fumee(x,y,s=1):
    o.append(f'<path d="M{x} {y}c{-26*s} {-34*s} {30*s} {-52*s} {4*s} {-92*s}c{-20*s} {-32*s} {22*s} {-54*s} {10*s} {-84*s}" fill="none" stroke="{CR}" stroke-width="{11*s}" stroke-linecap="round" opacity=".9"/>')
# ciel
random.seed(4)
etoiles=''.join(f'<circle cx="{random.uniform(20,980):.0f}" cy="{random.uniform(130,640):.0f}" r="{random.choice([2.2,3,4.4])}" fill="{CR}"/>' for _ in range(46))
# lune : la boule, son ombre en trame vermillon
R=300;cx,cy=650,352
tr=[]
for j in range(-46,47):
    for i in range(-46,47):
        x=(i+(.5 if j%2 else 0))*14.6;y=j*12.6;d=math.hypot(x,y)
        if d>R+9:continue
        k=(x*.62+y*.78)/R  # lumière en haut à gauche
        t=max(0,(k-.12))/.88;r=min(9.2,1+t**.8*9.6)
        if k>.12:tr.append(f'<circle cx="{cx+x:.1f}" cy="{cy+y:.1f}" r="{r:.1f}"/>')
lune=f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{JA}"/><g fill="{VE}" clip-path="url(#cl)">{"".join(tr)}</g><circle cx="{cx-14}" cy="{cy-16}" r="204" fill="{CR}"/>'
lune+=f'<g fill="{NU}" text-anchor="middle"><text x="{cx-16}" y="{cy+58}" font-family="Ga" font-size="206" letter-spacing="-8">13</text><text x="{cx-14}" y="{cy-120}" font-family="Fa" font-weight="700" font-size="44" letter-spacing="-1">samedi</text><text x="{cx-14}" y="{cy+122}" font-family="Fa" font-weight="700" font-size="44" letter-spacing="-1">février</text></g>'
# le village : L O T O, quatre bâtiments blanchis à la chaux
yb=SOL
def toit(pts):poly(pts,VE)
# L : la longère et son appentis
fumee(137,552,.8)
rect(120,574,34,80,CR);rect(114,564,46,14,VE)
o.append(f'<path d="{lettre("L",44,650,214,yb-650)}" fill="{CR}"/>')
toit([(26,672),(98,556),(171,672)])
toit([(152,846),(276,914),(152,914)])
fen(70,700,7);fen(70,784,n=None,al=0);fen(70,868,41);fen(180,944,63);rect(70,972,48,yb-972,NU);o.append(f'<circle cx="107" cy="{(972+yb)/2+4}" r="3.6" fill="{JA}"/>')
# O : la maison
rect(418,650,32,70,CR);rect(412,640,44,14,VE)
o.append(f'<path d="{lettre("O",270,700,218,yb-700)}" fill="{CR}"/>')
toit([(272,748),(379,642),(486,748)])
rect(371,811,16.4,146,JA,'rx="8"')
fen(303,800,16);fen(303,880,None,al=0);fen(409,800,None,al=0);fen(409,880,58)
# T : la chapelle, son clocher devant la lune, son horloge à l'heure dite
poly([(574,642),(606,536),(638,642)],NU);o.append(f'<path d="M606 540v-40M584 512h40" stroke="{NU}" stroke-width="5"/><path d="M622 502l16 10-16 10zM584 503h9v18h-9z" fill="{NU}"/>')
o.append(f'<path d="{lettre("T",500,672,212,yb-672)}" fill="{CR}"/>')
toit([(486,690),(530,628),(682,628),(726,690)])
hx,hy=606,752
o.append(f'<circle cx="{hx}" cy="{hy}" r="43" fill="{NU}"/><circle cx="{hx}" cy="{hy}" r="35" fill="{JA}"/><g stroke="{NU}" stroke-width="6.5" stroke-linecap="round"><path d="M{hx} {hy}v25"/><path d="M{hx} {hy}l{-19*math.cos(math.radians(15)):.1f} {19*math.sin(math.radians(15)):.1f}"/></g>')
fen(513,724,22);fen(654,724,30)
o.append(f'<path d="M582 {yb}v-92a24 24 0 0 1 48 0v92z" fill="{NU}"/><path d="M606 {yb}v-114" stroke="{CR}" stroke-width="3"/>')
o.append(f'<circle cx="606" cy="884" r="22" fill="{JA}"/><path d="M606 862v44M584 884h44" stroke="{NU}" stroke-width="4"/>')
# O : la salle polyvalente, porte ouverte
o.append(f'<path d="{lettre("O",724,700,236,yb-700)}" fill="{CR}"/>')
toit([(726,748),(766,664),(918,664),(958,748)])
fen(752,800,85);fen(886,800,3);fen(752,880,None,al=0);fen(886,880,72)
PORTE=(811,800,62)
o.append(f'<path d="M{PORTE[0]} {yb}V{PORTE[1]+28}a31 28 0 0 1 62 0V{yb}z" fill="{JA}"/>')
open('/tmp/base.txt','w').write('\n'.join(o))
if __name__=='__main__':
    def hab(x,y,h,extra='',c=NU):  # un habitant : une tête, un manteau, deux pas
        k=h/100;return f'<g transform="translate({x} {y}) scale({k})" fill="{c}"><circle cx="0" cy="-89" r="11.5"/><path d="M-17 -30C-18 -60 -13 -76 0 -76S18 -60 17 -30L20 -24H-20z"/><path d="M-12 -26L-15 0H-5L0 -22L7 0H17L11 -26z"/>{extra}</g>'
    jambon=f'<g transform="translate(20 -80) rotate(24)"><path d="M-20 0C-22 -20 4 -27 16 -13C24 -4 36 -6 42 -4L42 4C34 4 26 8 16 12C2 18 -18 16 -20 0Z" fill="{CR}"/><ellipse cx="-9" cy="-3" rx="7" ry="10" fill="{VE}"/></g>'
    carton=f'<rect x="13" y="-60" width="26" height="17" transform="rotate(-9 13 -60)" fill="{CR}"/>'
    px,py,pw=PORTE
    lum=f'<polygon points="{px},{SOL} {px+pw},{SOL} {px+pw+118},1266 {px-250},1266" fill="{JA}"/>'
    gens=hab(842,1064,84)+hab(798,1140,100,carton)+hab(724,1206,112)+hab(664,1212,78)+hab(906,1216,124,jambon)
    G1=f'<g font-family="Fa" font-weight="700" fill="{CR}"><text x="56" y="92" font-size="38" letter-spacing="-1.1">Le grand loto</text><text x="56" y="133" font-size="38" letter-spacing="-1.1">du comité des fêtes</text><text x="56" y="174" font-size="38" letter-spacing="-1.1">de Kerlaouen</text></g>'
    bas=f'<g font-family="Ga" fill="{CR}"><text x="52" y="1172" font-size="88" letter-spacing="-2">20 h 30</text></g><g font-family="Fa" font-weight="700"><text x="56" y="1236" font-size="50" letter-spacing="-1.8" fill="{CR}">à la salle polyvalente</text><path d="M56 1268H944" stroke="{NU}" stroke-width="5"/><g font-size="24.5" letter-spacing="-.35" fill="{NU}"><text x="56" y="1306">Bons d’achat 400 €, téléviseur, jambons,</text><text x="56" y="1337">paniers garnis et nombreux lots.</text><text x="56" y="1368">Buvette, crêpes et gâteaux sur place.</text><text x="600" y="1306">Portes ouvertes à 18 h 30</text><text x="600" y="1337">3 € le carton, 8 € les 3, 15 € les 7</text><text x="600" y="1368">Renseignements : 02 61 91 44 12</text></g></g>'
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1414" width="1000" height="1414"><defs><clipPath id="cl"><circle cx="{cx}" cy="{cy}" r="{R}"/></clipPath></defs><rect width="1000" height="1414" fill="{NU}"/>{etoiles}{lune}{"".join(o)}<rect y="{SOL}" width="1000" height="400" fill="{VE}"/>{lum}{gens}{G1}{bas}</svg>'
    html=f"<style>@font-face{{font-family:Ga;src:url(file://{N}@fontsource/gasoek-one/files/gasoek-one-latin-400-normal.woff2)}}@font-face{{font-family:Fa;font-weight:400 700;src:url(file://{N}@fontsource-variable/familjen-grotesk/files/familjen-grotesk-latin-wght-normal.woff2)}}body{{margin:0}}</style>{s}"
    open('a.html','w').write(html)
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page(viewport={'width':1000,'height':1414});g.goto('file:///home/claude/envoi/af/a.html');g.wait_for_timeout(400);
        g=b.new_page(viewport={'width':1000,'height':1414},device_scale_factor=2);g.goto('file:///home/claude/envoi/af/a.html');g.wait_for_timeout(400);A=np.asarray(Image.open(io.BytesIO(g.screenshot())).convert('RGB')).astype(float)
    # impression : quatre plages franches, chaque encre reçoit son grain et un léger décalage
    P=np.array([[int(c[i:i+2],16) for i in(1,3,5)] for c in(NU,VE,JA,CR)],float);h,w=A.shape[:2]
    W=np.stack([1/(((A-p)**2).sum(2)+60) for p in P]);W/=W.sum(0)
    W=W**3;W/=W.sum(0);rg=np.random.default_rng(7);T=np.zeros((h,w));T[2545:]=1;W[1]=np.where(T>0,np.clip(W[1]+W[0],0,1),W[1])
    fin=nd.gaussian_filter(rg.standard_normal((h,w)),.75);fin/=fin.std();mou=nd.gaussian_filter(rg.standard_normal((h,w)),38);mou/=mou.std()
    fib=nd.gaussian_filter(rg.standard_normal((h,w)),(.6,3));fib/=fib.std()
    pap=P[3]+(fib[...,None]*1.5+mou[...,None]*1.2)
    out=pap.copy()
    dec=[(0,0),(2,-1.4),(-1.2,1.4)]
    for i,(encre,seuil) in enumerate(((JA,2.25),(VE,2.0),(NU,2.15))):
        k={JA:2,VE:1,NU:0}[encre];m=nd.shift(W[k],dec[i],order=1,mode='nearest')
        c=1/(1+np.exp((fin+mou*.32-seuil-T*1.1)*5.5));m=m*np.clip(c*.985+.0,0,1)
        out=out*(1-m[...,None])+P[k]*m[...,None]
    im=Image.fromarray(np.clip(out,0,255).astype('uint8'));im.save('apres.png');im.resize((1000,1414),3).save('/tmp/v.png')
