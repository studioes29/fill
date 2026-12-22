# Couvertures des ressources de Fill : une idée graphique par sujet, 900 x 1125
import math,random,html
E,S,L,C,V,LP,CP='#1A1A1A','#F8F5F2','#B8A4FF','#FF8A6B','#5B3F9C','#E9E1FF','#FFE0D5'
T='font-family="Bricolage Grotesque" font-weight="800"'
def tx(x,y,t,s,f,a='middle',ls=-.05,extra=''):return f'<text x="{x}" y="{y}" {T} font-size="{s}" fill="{f}" text-anchor="{a}" letter-spacing="{ls}em" {extra}>{t}</text>'
def fil(d,c,w=30):return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
K={}
# douze réglages : douze interrupteurs, un seul encore éteint
g=''
for i in range(12):
    x=96+(i%3)*246;y=96+(i//3)*240;on=i!=7
    g+=f'<rect x="{x}" y="{y}" width="216" height="116" rx="58" fill="{E if on else S}"/><circle cx="{x+(158 if on else 58)}" cy="{y+58}" r="43" fill="{L if on else C}"/>'
    g+=tx(x+8,y+182,str(i+1),52,E,'start')
K['douze-reglages-communication-2027']=(L,g)
# pendant les fêtes : la pancarte sur la porte
K['communication-pendant-les-fetes']=(C,fil('M-40 60C200 190 330 214 450 214S720 176 940 30',E,16)+f'<g transform="rotate(-7 450 214)">{fil("M450 214L190 540M450 214L710 540",E,9)}<rect x="96" y="520" width="708" height="430" rx="46" fill="{S}"/><circle cx="190" cy="568" r="15" fill="{E}"/><circle cx="710" cy="568" r="15" fill="{E}"/>{tx(450,734,"De retour",134,E)}{tx(450,870,"le 4 janvier",112,E)}</g>')
# kit voeux : cinq feuilles qui sortent d'une enveloppe
g=''
for i,(a,c) in enumerate([(-26,V),(-13,L),(0,S),(13,CP),(26,C)]):
    g+=f'<g transform="rotate({a} 450 1080)"><rect x="288" y="{190+abs(a)*2.2}" width="324" height="640" rx="16" fill="{c}"/>'+''.join(f'<rect x="326" y="{250+abs(a)*2.2+k*46}" width="{[190,248,220,250,140][k]}" height="17" rx="8.5" fill="{E if c not in(V,) else S}" opacity="{.9 if k==0 else .34}"/>' for k in range(5))+'</g>'
K['kit-voeux-2027']=(E,g+f'<path d="M84 640L450 880L816 640V1010A44 44 0 0 1 772 1054H128A44 44 0 0 1 84 1010Z" fill="{L}"/><path d="M104 1040L392 838M796 1040L508 838" fill="none" stroke="{E}" stroke-width="7" stroke-linejoin="round"/>')
# préparer janvier : la dernière page se détache
K['preparer-janvier-avant-les-conges']=(LP,f'<rect x="130" y="180" width="640" height="790" rx="40" fill="{V}"/>{tx(470,935,"4",560,S)}<path d="M130 220A40 40 0 0 1 170 180H730A40 40 0 0 1 770 220V560C690 536 640 600 560 622C500 640 470 606 408 640C330 680 300 770 216 812C186 828 156 836 130 838Z" fill="{S}"/><clipPath id="jp"><path d="M130 220A40 40 0 0 1 170 180H730A40 40 0 0 1 770 220V560C690 536 640 600 560 622C500 640 470 606 408 640C330 680 300 770 216 812C186 828 156 836 130 838Z"/></clipPath><g clip-path="url(#jp)">{tx(450,610,"31",400,E,ls=-.06)}<rect x="130" y="180" width="640" height="112" fill="{C}"/></g>'+''.join(f'<rect x="{x}" y="128" width="26" height="110" rx="13" fill="{E}"/>' for x in (262,437,612)))
# calendrier 2027 : 365 points, et ceux qui comptent
import datetime as dt
D=[(1,1),(1,6),(2,14),(3,8),(3,20),(3,28),(4,1),(5,1),(5,8),(5,30),(6,21),(7,14),(8,15),(9,1),(9,18),(10,31),(11,11),(11,26),(12,5),(12,25)];D={dt.date(2027,a,b).timetuple().tm_yday for a,b in D}
g='';n=0
for r in range(23):
    for q in range(16):
        n+=1
        if n>365:break
        x=81+q*49.2;y=62+r*45.5;m=n in D
        c=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{25 if m else 12.5}" fill="{C if m else L}"/>';g=g+c if m else c+g
K['calendrier-communication-2027']=(E,g)
# décembre en huit rendez-vous, janvier en sept : le chiffre au fil
K['la-com-de-decembre']=(V,fil('M930 250C820 180 640 130 490 150C330 172 250 270 290 380C330 490 560 530 620 670C680 820 590 960 440 960C290 960 210 830 270 690C330 560 560 510 610 380C650 270 590 180 480 160',C,92)+fil('M930 250C820 180 640 130 490 150C330 172 250 270 290 380',C,92))
K['la-com-de-janvier']=(C,fil('M-40 190C60 150 160 170 260 196C420 236 560 220 680 176C640 420 470 620 420 990',V,92))
# sites des communes : cinq fenêtres vivantes, une éteinte
g=''
for i in range(6):
    x=70+(i%2)*394;y=78+(i//2)*334;off=i==3
    c=S if not off else 'none'
    w=f'<rect x="{x}" y="{y}" width="366" height="300" rx="34" fill="{c}" {"stroke=%s stroke-width=5 stroke-dasharray=%s"%(chr(34)+E+chr(34),chr(34)+"16 16"+chr(34)) if off else ""}/>'
    if not off:
        cc=[L,C,V,None,C,L][i];w+=f'<circle cx="{x+38}" cy="{y+36}" r="9" fill="{E}"/><circle cx="{x+66}" cy="{y+36}" r="9" fill="{E}" opacity=".3"/><rect x="{x+28}" y="{y+68}" width="310" height="122" rx="18" fill="{cc}"/><rect x="{x+28}" y="{y+212}" width="{[230,190,250,0,210,240][i]}" height="17" rx="8" fill="{E}"/><rect x="{x+28}" y="{y+244}" width="{[170,240,150,0,250,180][i]}" height="17" rx="8" fill="{E}" opacity=".3"/>'
    g+=f'<g transform="rotate({9 if off else 0} {x+366} {y+300})">{w}</g>'
K['sites-internet-communes-barometre-2026']=(CP,g)
# budget : la part à inscrire
def part(cx,cy,r,a,b):
    p=lambda t:(cx+r*math.cos(math.radians(t)),cy+r*math.sin(math.radians(t)));x,y=p(a);X,Y=p(b);return f'M{cx} {cy}L{x:.1f} {y:.1f}A{r} {r} 0 {1 if b-a>180 else 0} 1 {X:.1f} {Y:.1f}Z'
K['budget-2027-communication']=(LP,f'<path d="{part(420,600,356,-22,306)}" fill="{V}"/><path d="{part(420,600,222,-22,306)}" fill="none" stroke="{L}" stroke-width="7" opacity=".55"/><path d="{part(476,556,356,-54,-22)}" fill="{C}" stroke="{C}" stroke-width="1"/>{tx(352,712,"€",330,LP)}'+fil('M724 366C780 300 836 330 800 382C764 430 716 380 762 312C800 250 860 190 960 150',E,14))
# publication lisible : la planche de l'opticien
g='';y=262
for t,s,ls in (('L',300,0),('IS',214,.10),('IBLE',150,.14),('PARTOUS',98,.18),('SANSEXCEPTION',52,.24)):
    g+=tx(450+s*ls/2,y,t,s,E,ls=ls);y+=s*.40+{300:142,214:112,150:92,98:66,52:0}[s]
K['publication-accessible-reseaux-sociaux']=(S,g+f'<rect x="150" y="{y-8}" width="600" height="20" rx="10" fill="{C}"/><rect x="150" y="{y+40}" width="600" height="20" rx="10" fill="{L}"/>')
# une semaine : cinq jours, et le jeudi qui déborde
g=''
H=[5,3,4,9,3];cs=[E,V,S,C];random.seed(4)
for d,h in enumerate(H):
    y=1010
    for k in range(h):
        hh=[96,74,118,84][(k*3+d)%4];y-=hh+9;r=(k-4)*2.6 if d==3 and k>4 else 0;dx=(k-4)*7 if d==3 and k>4 else 0
        if y<34:break
        g+=f'<rect x="{72+d*154+dx}" y="{y}" width="140" height="{hh}" rx="20" fill="{cs[(k+d)%4]}" transform="rotate({r} {142+d*154} {y+hh})"/>'
    g+=tx(142+d*154,1082,'LMMJV'[d],58,E,ls=0)
K['une-semaine-de-com-commune-3000-habitants']=(L,g)
if __name__=='__main__':
    open('/home/claude/essai/src/couv.html','w').write('<!doctype html><meta charset=utf-8><link rel=stylesheet href="/assets/n/n.css"><style>body{margin:0;background:none}.k{position:relative;width:900px;height:1125px;overflow:hidden}.k::after{content:"";position:absolute;inset:0;background:url(/assets/n/i/t_doux.webp) 0 0/700px;mix-blend-mode:multiply;opacity:.8}svg{display:block}</style>'+''.join(f'<div class=k id="{k}" style="background:{bg}"><svg viewBox="0 0 900 1125" width=900 height=1125>{s}</svg></div>' for k,(bg,s) in K.items()))
    import shutil,os;from playwright.sync_api import sync_playwright;from PIL import Image
    shutil.copy('/home/claude/essai/src/couv.html','/home/claude/n/_couv.html')
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome');x=b.new_page(viewport={'width':900,'height':1125});x.goto('http://localhost:8793/_couv.html');x.wait_for_timeout(1500)
        for k in K:
            x.locator(f'[id="{k}"]').screenshot(path=f'/tmp/w/cv/{k}.png');Image.open(f'/tmp/w/cv/{k}.png').convert('RGB').crop((3,3,897,1119)).resize((720,900),Image.LANCZOS).save(f'/home/claude/n/assets/n/i/r-{k}.webp',quality=84,method=6)
        b.close()
    os.remove('/home/claude/n/_couv.html')
