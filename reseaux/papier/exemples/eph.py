"""L'éphéméride de Fill : « La com de <mois> ». Un bloc de papier, une feuille par date, le chiffre prend la forme du sujet.
Impression typographique deux couleurs (noir, corail, lavande) sur papier mince ; feuille détachée, coin qui se soulève."""
import cv2,numpy as np,os,sys
from playwright.sync_api import sync_playwright
W,H=1080,1350
LW,LH=960,1180   # la feuille
INK={'C':(1,0,0),'L':(0,1,0),'K':(0,0,1),'P':(0,0,0),'c':(.3,0,0),'l':(0,.36,0),'k':(0,0,.14),'M':(1,1,0),'N':(.0,1,1)}
def co(k,e):
    g=round(255*(1-INK[k][e]));return f'rgb({g},{g},{g})'
CSS='''@font-face{font-family:Br;font-weight:200 800;src:url(br.woff2)}@font-face{font-family:It;font-weight:100 900;src:url(it.woff2)}@font-face{font-family:Ur;font-style:italic;font-weight:100 900;src:url(ur-i.woff2)}
*{margin:0;box-sizing:border-box}body{width:960px;height:1180px;position:relative;overflow:hidden;background:#fff}svg{position:absolute;inset:0;overflow:visible}.x{position:absolute;white-space:nowrap}b,h1{font-family:Br;font-weight:800;letter-spacing:-.05em}i{font-family:Ur;font-style:italic;font-weight:330;letter-spacing:-.045em}p{font:500 34px/1.26 It;letter-spacing:-.02em}'''
def T(t,x,y,s,k,e,extra=''):return f'<text x="{x}" y="{y}" font-family="Br" font-weight="800" font-size="{s}" letter-spacing="{-s*.06:.1f}" fill="{co(k,e)}" {extra}>{t}</text>'
S=lambda k,e,w:f'stroke="{co(k,e)}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"'
# --- les chiffres, dans une boîte de 900 x 620
def n4(e):
    return T('4',0,612,880,'K',e)+f'<circle cx="668" cy="250" r="19" fill="{co("K",e)}"/><g transform="rotate(6 668 250)"><path d="M668 250L500 432M668 250L836 432" {S("K",e,9)}/><rect x="430" y="424" width="476" height="196" rx="26" fill="{co("C",e)}"/><rect x="449" y="443" width="438" height="158" rx="13" {S("K",e,5)}/><circle cx="500" cy="432" r="10" fill="{co("K",e)}"/><circle cx="836" cy="432" r="10" fill="{co("K",e)}"/>'+f'<text x="668" y="562" text-anchor="middle" font-family="Br" font-weight="800" font-size="116" letter-spacing="-6.5" fill="{co("K",e)}">Rouvert</text></g>'
def n6(e):
    star=' '.join(f'{716+(r:=(176 if i%2==0 else 146))*np.cos(np.pi*i/16):.0f},{166+r*np.sin(np.pi*i/16):.0f}' for i in range(32))
    return f'<g transform="rotate(5 380 340)"><path d="M130 40h380a40 40 0 0 1 40 40v480a40 40 0 0 1-40 40H130L40 510V130z" transform="translate(60 0)" fill="{co("C",e)}"/><circle cx="160" cy="320" r="26" fill="{co("P",e)}"/>'+T('6',215,560,700,'K',e)+f'</g><path d="M150 312C60 250-10 330-60 200" {S("K",e,8)}/><polygon points="{star}" fill="{co("L",e)}"/><text x="716" y="200" text-anchor="middle" font-family="Br" font-weight="800" font-size="94" letter-spacing="-5" transform="rotate(-9 716 166)" fill="{co("K",e)}">−30&#8239;%</text>'
def n8(e):
    r=np.random.default_rng(12);k,c,l,p=[co(q,e) for q in 'KCLP'];s=''
    for i in range(70):
        x,y=r.uniform(-20,900),r.uniform(-20,640)
        if 175<x<705:continue
        s+=f'<rect x="{x:.0f}" y="{y:.0f}" width="34" height="13" rx="2" fill="{co("CLK"[i%3],e)}" transform="rotate({r.uniform(0,180):.0f} {x:.0f} {y:.0f})"/>'
    # le bonhomme de neige : deux boules, un huit
    s+=f'<path d="M252 372L120 250M160 288l-62 6M168 294l-4-66" {S("K",e,17)}/><path d="M628 372L760 250" {S("K",e,17)}/><g transform="rotate(11 800 190)"><rect x="716" y="110" width="176" height="132" rx="8" fill="{l}"/><rect x="716" y="110" width="176" height="132" rx="8" {S("K",e,8)}/><path d="M716 114l88 72 88-72" {S("K",e,8)}/></g>'
    s+=f'<circle cx="440" cy="440" r="206" fill="{k}"/><circle cx="440" cy="440" r="146" fill="{p}"/><circle cx="440" cy="180" r="168" fill="{k}"/><circle cx="440" cy="180" r="112" fill="{p}"/>'
    s+=f'<circle cx="404" cy="160" r="13" fill="{k}"/><circle cx="482" cy="160" r="13" fill="{k}"/><path d="M440 178l122 30-118 22a26 26 0 0 1-4-52z" fill="{c}"/><path d="M398 232q34 34 78 14" {S("K",e,9)}/>'
    s+=f'<path d="M282 268q158 84 316 0l22 50q-180 94-360 0z" fill="{c}"/><path d="M556 312l84 20-22 128-78-14z" fill="{c}"/><path d="M548 424l80 14" {S("K",e,8)}/><circle cx="440" cy="404" r="14" fill="{k}"/><circle cx="440" cy="464" r="14" fill="{k}"/><circle cx="440" cy="524" r="14" fill="{k}"/>'
    s+=f'<g transform="rotate(-9 440 30)"><path d="M352 28V-104h176V28z" fill="{l}"/><rect x="352" y="-14" width="176" height="34" fill="{k}"/><rect x="296" y="16" width="288" height="26" rx="13" fill="{k}"/></g>'
    return s
def n12(e):
    s=''
    for i,(h,k) in enumerate(((190,'l'),(280,'c'),(250,'L'),(400,'c'),(500,'L'),(620,'C'))):s+=f'<rect x="{i*150}" y="{620-h}" width="132" height="{h}" fill="{co(k,e)}"/>'
    return s+T('12',26,600,850,'K',e,'style="mix-blend-mode:multiply"')
def n16(e):
    cx,cy,R=606,400,192;a0,a1=np.radians(-58),np.radians(-12);p=lambda a,r,dx=0,dy=0:f'{cx+dx+r*np.cos(a):.1f} {cy+dy+r*np.sin(a):.1f}'
    gal=f'M{cx} {cy}L{p(a1,R)}A{R} {R} 0 1 1 {p(a0,R)}Z';part=f'M{cx+52} {cy-40}L{p(a1,R,52,-40)}A{R} {R} 0 0 0 {p(a0,R,52,-40)}Z'
    s=T('1',-10,612,850,'K',e)+f'<path d="M{cx-R} {cy}C{cx-R} 200 {cx-60} 34 {cx+176} 30" {S("K",e,112)} style="stroke-linecap:butt"/><circle cx="{cx}" cy="{cy}" r="{R+56}" fill="{co("K",e)}"/><circle cx="{cx}" cy="{cy}" r="{R+12}" fill="{co("P",e)}"/>'
    for d in(gal,part):s+=f'<path d="{d}" fill="{co("C",e)}"/>'
    s+=f'<clipPath id="g{e}"><path d="{gal}"/></clipPath><g clip-path="url(#g{e})">'
    for i in range(8):
        a=i*np.pi/4+.2;s+=f'<path d="M{cx} {cy}Q{cx+R*.6*np.cos(a-.5):.0f} {cy+R*.6*np.sin(a-.5):.0f} {cx+R*np.cos(a):.0f} {cy+R*np.sin(a):.0f}M{cx+R*.5*np.cos(a):.0f} {cy+R*.5*np.sin(a):.0f}L{cx+R*.95*np.cos(a+.35):.0f} {cy+R*.95*np.sin(a+.35):.0f}" {S("K",e,7)}/>'
    s+='</g>'+f'<circle cx="{cx+30}" cy="{cy-112}" r="17" fill="{co("P",e)}"/>'
    return s+f'<g transform="translate(-6 -78) rotate(-8 150 80)"><path d="M40 150L22 30l66 52 44-88 44 88 66-52-18 120z" fill="{co("L",e)}"/><circle cx="22" cy="26" r="13" fill="{co("C",e)}"/><circle cx="132" cy="-10" r="13" fill="{co("C",e)}"/><circle cx="242" cy="26" r="13" fill="{co("C",e)}"/><path d="M52 128h160" {S("K",e,9)}/></g>'
def n19(e):
    return T('1',20,612,850,'K',e)+f'<path d="M790 236C800 400 752 520 590 634" {S("K",e,74)} style="stroke-linecap:butt"/><path d="M762 440C728 528 672 578 590 634" {S("C",e,112)}/><path d="M766 424l-4 16" {S("K",e,124)} style="stroke-linecap:butt"/><circle cx="600" cy="222" r="222" fill="{co("K",e)}"/><circle cx="600" cy="222" r="166" fill="{co("L",e)}"/><clipPath id="z{e}"><circle cx="600" cy="222" r="166"/></clipPath><g clip-path="url(#z{e})"><path d="M468 420c0-116 60-160 132-160s132 44 132 160z" fill="{co("K",e)}"/><circle cx="600" cy="176" r="66" fill="{co("P",e)}"/><path d="M534 176a66 66 0 0 1 132-6c-34 4-52-10-62-34-12 26-38 40-70 40z" fill="{co("K",e)}"/><circle cx="580" cy="186" r="6" fill="{co("K",e)}"/><circle cx="622" cy="186" r="6" fill="{co("K",e)}"/><path d="M584 208q17 14 34 0" {S("K",e,6)}/><path d="M572 262l28 44 28-44z" fill="{co("P",e)}"/></g><path d="M480 150A140 140 0 0 1 560 90" {S("P",e,16)}/>'
def n21(e):
    vis=''.join(f'<circle cx="{x}" cy="{y}" r="15" fill="{co("P",e)}"/><path d="M{x-9} {y-6}l18 12" {S("K",e,5)}/>' for x in(52,588) for y in(52,528))
    return f'<rect x="0" y="0" width="640" height="580" rx="58" fill="{co("L",e)}"/><rect x="0" y="0" width="640" height="580" rx="58" fill="none" stroke="{co("K",e)}" stroke-width="14"/><rect x="82" y="26" width="476" height="528" rx="18" {S("P",e,9)}/>{vis}'+T('21',76,470,560,'K',e)+f'<rect x="700" y="150" width="190" height="400" rx="30" fill="{co("K",e)}"/><rect x="722" y="178" width="146" height="120" rx="10" fill="{co("P",e)}"/>'+T('Sonnez',736,226,34,'K',e)+f'<path d="M738 250h112M738 274h70" {S("K",e,7)}/><circle cx="795" cy="420" r="66" fill="{co("P",e)}"/><circle cx="795" cy="420" r="46" fill="{co("C",e)}"/><path d="M795 -10v70M700 20l34 56M890 20l-34 56" {S("C",e,15)}/>'
D=[(4,'Lundi','Saint Odilon','La reprise','on rouvre, on le dit','Les horaires et l’agenda à jour, partout<br>où l’on vous cherche.','Une page du site, une publication',2,n4),
(6,'Mercredi','Épiphanie','Les soldes','premier jour, 8 heures','Chez vous, ou chez les commerçants<br>de la commune. L’annonce, puis le rappel.','Une publication, une story',2,n6),
(8,'Vendredi','Saint Lucien','Les vœux','une info, trois formats','La date et le lieu d’abord.<br>Le reste se dit sur place.','Une publication, une story, l’agenda',3,n8),
(12,'Mardi','Sainte Tatiana','Le bilan','l’année en chiffres','Quatre ou cinq chiffres suffisent.<br>Et un merci à ceux qui les ont faits.','Une publication en plusieurs pages',1,n12),
(16,'Samedi','Saint Marcel','La galette','avant, puis après','L’invitation une semaine plus tôt,<br>les photos dès le lendemain.','Deux publications',2,n16),
(19,'Mardi','Saint Marius','L’offre d’emploi','on cherche quelqu’un','Le poste, le lieu, la date limite.<br>Et à qui écrire.','Une page du site, une publication',2,n19),
(21,'Jeudi','Sainte Agnès','Le recensement','avant le coup de sonnette','Dans les communes concernées, montrez<br>vos agents avant leur premier passage.','Une actualité, une publication',2,n21)]
def feuille(d,e):
    n,j,f,t,s,p,q,u,g=d;k=co('K',e);c=co('C',e)
    w={4:880,6:830,8:900,12:900,16:850,19:830,21:890}[n];ech=min(1,(LW-110)/w)
    h=f'<b class="x" style="left:48px;top:64px;font-size:46px;line-height:1;color:{k}">{j} {n}</b><i class="x" style="right:50px;top:64px;font-size:42px;line-height:1.05;color:{k}">{f}</i>'
    h+=f'<h1 class="x" style="left:44px;top:140px;font-size:122px;line-height:.9;letter-spacing:-.06em;color:{k}">{t}</h1><i class="x" style="left:48px;top:252px;font-size:76px;line-height:1.05;color:{k}">{s}</i>'
    ox=48+{4:0,6:30,8:12,12:-8,16:26,19:26,21:6}[n];oy={16:436,8:452,21:386}.get(n,382);z={16:.88,21:.97,8:.87,12:.95,6:.96,19:.87}.get(n,.94)
    h+=f'<svg viewBox="0 0 {LW} {LH}" width="{LW}" height="{LH}"><g transform="translate({ox} {oy}) scale({ech*z:.3f})">{g(e)}</g></svg>'
    h+=f'<p class="x" style="left:48px;top:1006px;color:{k}"><b style="font-size:37px;line-height:1.3;letter-spacing:-.04em">{q}</b><br>{p}</p>'
    return h
NUMS={4:n4,6:n6,8:n8,12:n12,16:n16,19:n19,21:n21}
def tete(e,a,b,t,s_):
    k=co('K',e);return f'<b class="x" style="left:48px;top:64px;font-size:46px;line-height:1;color:{k}">{a}</b><i class="x" style="right:50px;top:64px;font-size:42px;line-height:1.05;color:{k}">{b}</i><h1 class="x" style="left:44px;top:134px;font-size:140px;line-height:.9;letter-spacing:-.06em;color:{k}">{t}</h1><i class="x" style="left:48px;top:256px;font-size:100px;line-height:1.02;color:{k}">{s_}</i>'
def couv(e):
    h=tete(e,'Janvier 2027','sept rendez-vous','La com','de janvier')
    pos={4:(46,384,.315),6:(350,384,.33),8:(638,414,.315),12:(44,618,.42),16:(486,632,.41),19:(40,896,.375),21:(404,900,.385)}
    return h+f'<svg viewBox="0 0 {LW} {LH}" width="{LW}" height="{LH}">'+''.join(f'<g transform="translate({x} {y}) scale({z})">{NUMS[n](e)}</g>' for n,(x,y,z) in pos.items())+'</svg>'
def somme(e):
    k=co('K',e);p=co('P',e);h=tete(e,'Janvier 2027','tout compris','Sept dates','quatorze unités').replace('font-size:140px','font-size:122px').replace('top:256px;font-size:100px','top:252px;font-size:76px')
    for i,d in enumerate(D):
        y=362+i*86;h+=f'<b class="x" style="left:48px;top:{y}px;width:104px;font-size:68px;line-height:1;letter-spacing:-.07em;color:{co("C",e) if 0 else k}">{d[0]}</b><b class="x" style="left:168px;top:{y+2}px;font-size:41px;line-height:1;color:{k}">{d[3]}</b><p class="x" style="left:168px;top:{y+42}px;font-size:28px;line-height:1.1;color:{k}">{d[6]}</p>'
        h+='<svg viewBox="0 0 960 1180" width="960" height="1180">'+''.join(f'<rect x="{894-(d[7]-1-j)*50}" y="{y+16}" width="38" height="38" rx="10" fill="{co("CL"[i%2],e)}" transform="translate(-20 0)"/>' for j in range(d[7]))+'</svg>'
    h+=f'<div class="x" style="left:48px;top:988px;width:690px;height:140px;border-radius:30px;background:{k}"></div><b class="x" style="left:80px;top:1010px;font-size:46px;line-height:1.02;color:{p}">Tout tient dans Essentiel</b><p class="x" style="left:81px;top:1064px;font-size:33px;color:{p}">15 unités, 490 € par mois</p>'
    return h
LG='''<g fill="{K}"><path d="M100 700V262C100 158 168 90 274 90H300V214H282C246 214 224 236 224 274V700Z"/><rect x="18" y="330" width="282" height="104" rx="8"/><rect x="360" y="330" width="124" height="370" rx="8"/><circle cx="422" cy="178" r="72"/></g><g fill="none" stroke-width="96" stroke-linecap="round" stroke-linejoin="round"><path stroke="{L}" d="M560 655C590 540 672 260 732 144C762 74 854 59 860 120C866 234 800 400 660 570C630 620 640 668 710 664C750 662 763 640 788 600"/><path stroke="{C}" d="M788 600C818 540 900 260 960 144C990 74 1082 59 1088 120C1094 234 1028 400 888 570C858 620 868 668 938 664C1038 660 1088 615 1188 612C1258 610 1288 600 1318 575"/></g>'''
def tas(F,texte):
    """dernière page : les feuilles du mois, détachées, en vrac"""
    s=2;w,h=W*s,H*s;out=np.ones((h,w,3),'f4')*np.array([0xE4,0xDB,0xCC][::-1],'f4')/255;out*=1+.014*bruit(h,w,2.4,3)[...,None]+.012*bruit(h,w,16,4)[...,None]
    P=[(4,180,640,-13),(1,900,600,9),(6,560,1330,-4),(0,1010,1180,14),(3,90,1130,8),(2,560,760,-3),(5,330,1190,-9)][:0] or [(5,60,770,-15,.52),(1,1010,740,13,.52),(3,90,1300,10,.52),(6,985,1290,-10,.52),(4,420,1230,-5,.54),(0,760,1010,7,.54),(2,470,800,-4,.60)]
    for q,(i,cx,cy,a,z) in enumerate(P):
        f=F[i].astype('f4')/255;hh,ww=f.shape[:2];r=np.random.default_rng(i+2);m=np.ones((hh,ww),'u1')*255
        xs=np.linspace(0,ww,150);ys=np.abs(16+np.cumsum(r.normal(0,1.4,150))*.7+r.normal(0,3,150));cv2.fillPoly(m,[np.int32(np.vstack([[0,0],np.c_[xs,ys],[ww,0]]))],0)
        M=cv2.getRotationMatrix2D((ww/2,hh/2),-a,z);M[0,2]+=cx*s-ww/2;M[1,2]+=cy*s-hh/2
        mm=cv2.warpAffine(m,M,(w,h),flags=cv2.INTER_AREA).astype('f4')/255;ff=cv2.warpAffine(f,M,(w,h),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        for dx,dy,fl,al in((8,16,16,.38),(2,4,3,.3)):
            o=cv2.GaussianBlur(cv2.warpAffine(mm,np.float32([[1,0,dx*s],[0,1,dy*s]]),(w,h)),(0,0),fl*s);out*=1-(o*al)[...,None]
        out=out*(1-mm[...,None])+ff*mm[...,None]
    t=cv2.imread(texte,-1).astype('f4')/255;a=t[...,3:];out=out*(1-a)+t[...,:3]*a
    return cv2.resize((np.clip(out,0,1)*255).astype('u1'),(W,H),interpolation=cv2.INTER_AREA)
def pose(im,fond,coin=True,dessous=None,seed=1,bande='K'):
    """pose la feuille imprimée sur le bloc : reliure, souche déchirée, tranche, coin soulevé"""
    r=np.random.default_rng(seed);BG={'L':(0xB8,0xA4,0xFF),'C':(0xFF,0x8A,0x6B),'K':(0x1E,0x1C,0x1C),'S':(0xE4,0xDB,0xCC)}[fond]
    s=2;w,h=W*s,H*s;out=np.ones((h,w,3),'f4')*np.array(BG[::-1],'f4')/255;out*=1+.014*bruit(h,w,2.4,3)[...,None]+.012*bruit(h,w,16,4)[...,None]
    x0,y0=60*s,96*s;lw,lh=LW*s,LH*s
    def ombre(m,dx,dy,fl,a):
        nonlocal out;o=cv2.GaussianBlur(cv2.warpAffine(m,np.float32([[1,0,dx*s],[0,1,dy*s]]),(w,h)),(0,0),fl*s);out*=1-(o*a)[...,None]
    def mask(pts):
        m=np.zeros((h,w),'u1');cv2.fillPoly(m,[np.int32(np.array(pts)*16)],255,cv2.LINE_AA,4);return m.astype('f4')/255
    R=lambda a,b,c,d:[(a,b),(c,b),(c,d),(a,d)]
    bl=mask(R(x0,y0,x0+lw+10*s,y0+lh+14*s));ombre(bl,10,20,20,.42);ombre(bl,3,5,4,.35)
    pap=np.array([0xF4,0xEC,0xDF][::-1],'f4')/255
    for i in range(6,0,-1):
        m=mask(R(x0+i*1.6*s,y0+i*2.2*s,x0+lw+i*1.6*s,y0+lh+i*2.2*s))[...,None];out=out*(1-m)+m*pap*(.80+.028*(6-i) if i%2 else .93)
    # la feuille d'en dessous, visible sous le coin
    m=mask(R(x0,y0,x0+lw,y0+lh))[...,None];nx=np.array({'C':(0xF9,0x6F,0x4C),'L':(0xA8,0x90,0xFB),'P':(0xF4,0xEC,0xDF)}[dessous or 'P'][::-1],'f4')/255;out=out*(1-m)+m*pap
    f=im.astype('f4')/255;c=172*s if coin else 0
    P=[(x0,y0),(x0+lw,y0),(x0+lw,y0+lh-c),(x0+lw-c,y0+lh),(x0,y0+lh)];mf=mask(P)
    if coin:
        z=mask([(x0+lw-c*1.0,y0+lh),(x0+lw,y0+lh-c),(x0+lw,y0+lh)])[...,None];out=out*(1-z)+z*nx*.97
        g=cv2.GaussianBlur(mf,(0,0),15*s)*mask(R(x0,y0,x0+lw,y0+lh));out*=1-(np.clip(g,0,1)*.42*(1-mf))[...,None]
    full=np.zeros_like(out);full[y0:y0+lh,x0:x0+lw]=f;out=out*(1-mf[...,None])+full*mf[...,None]
    if coin:
        # triangle replié : symétrique du coin par rapport au pli, légèrement courbe
        a,b=np.array([x0+lw-c,y0+lh],float),np.array([x0+lw,y0+lh-c],float);q=np.array([x0+lw-c*.86,y0+lh-c*.86])
        t=np.linspace(0,1,30)[:,None];cur=lambda u,v,k:u*(1-t)**2+2*t*(1-t)*k+v*t**2
        n=np.vstack([cur(a,q,(a+q)/2+np.array([-7*s,5*s])),cur(q,b,(b+q)/2+np.array([5*s,-7*s]))]);mt=mask(n)
        ombre(mt,-7,-3,9,.34);yy,xx=np.mgrid[0:h,0:w].astype('f4');dd=((xx-a[0])*(b[1]-a[1])-(yy-a[1])*(b[0]-a[0]))/np.hypot(*(b-a));dd=np.abs(dd)/(c*.62)
        cl=pap*(np.clip(.80+.24*np.sin(np.clip(dd,0,1)*2.2),0,1.02))[...,None];out=out*(1-mt[...,None])+cl*mt[...,None]
    # souche : bords déchirés des feuilles déjà parties, puis la reliure
    for i in range(3):
        xs=np.linspace(x0-1,x0+lw+1,170);ys=y0+(26-i*7)*s+np.cumsum(r.normal(0,1.0*s,170))*.5+r.normal(0,1.7*s,170);ys-=np.linspace(0,ys[-1]-ys[0],170)
        m=mask([(x0,y0-20*s)]+[(x0+lw,y0-20*s)]+list(zip(xs[::-1],ys[::-1])));ombre(m,1,4,3,.3);out=out*(1-m[...,None])+m[...,None]*pap*(.93+.03*i)
    bb=mask(R(x0-10*s,y0-52*s,x0+lw+14*s,y0+6*s));ombre(bb,3,7,7,.4);bc={'K':(0x22,0x20,0x20),'C':(0xF4,0x6E,0x4C),'L':(0xA4,0x8C,0xF7)}[bande]
    out=out*(1-bb[...,None])+bb[...,None]*np.array(bc[::-1],'f4')/255*(1+.02*bruit(h,w,3,7)[...,None])
    for cx in(.25,.75):
        x=x0+lw*cx;m=np.zeros((h,w),'u1');cv2.line(m,(int(x-46*s),int(y0-23*s)),(int(x+46*s),int(y0-23*s)),255,int(6*s),cv2.LINE_AA);m=m.astype('f4')/255;ombre(m,1,3,2,.6);out=out*(1-m[...,None])+m[...,None]*np.array([.78,.80,.82])
        m2=cv2.GaussianBlur(cv2.warpAffine(m,np.float32([[1,0,0],[0,1,-1.5*s]]),(w,h)),(0,0),1)*m;out=np.clip(out+.16*m2[...,None],0,1)
    return cv2.resize((np.clip(out,0,1)*255).astype('u1'),(W,H),interpolation=cv2.INTER_AREA)
E_=np.array([[0xF9,0x6F,0x4C],[0xA8,0x90,0xFB],[0x23,0x20,0x20]],float)/255
def bruit(h,w,s,g):
    r=np.random.default_rng(g);n=cv2.resize(r.normal(0,1,(int(h/s)+2,int(w/s)+2)).astype('f4'),(w,h),interpolation=cv2.INTER_CUBIC);return n/n.std()
def tirage(L,seed=1):
    """impression typographique : encre dense, léger foulage au bord des formes, papier mince"""
    h,w=L[0].shape;im=np.ones((h,w,3),'f4')*np.array([0xF7,0xF0,0xE4],'f4')/255;im*=1+.010*bruit(h,w,1.4,seed)[...,None]+.010*bruit(h,w,9,seed+1)[...,None]
    y,x=np.mgrid[0:h,0:w].astype('f4')
    for i,(a,dx,dy,ang) in enumerate(zip(L,(2,-2,0),(1.5,2,0),(20,70,45))):
        v=1-a.astype('f4')/255;v=cv2.warpAffine(v,np.float32([[1,0,dx],[0,1,dy]]),(w,h),borderMode=cv2.BORDER_REPLICATE)
        t=np.radians(ang);p=12.;d=(np.cos((x*np.cos(t)+y*np.sin(t))*2*np.pi/p)+np.cos((-x*np.sin(t)+y*np.cos(t))*2*np.pi/p))/4+.5
        m=cv2.blur(v,(9,9));tr=(v>.05)&(v<.7)&(np.abs(m-v)<.02);v=np.where(tr,np.clip((v-(1-d)+.18)*6,0,1),v)
        bord=np.clip(cv2.GaussianBlur(v,(0,0),5)-.5,0,.5)*2;den=.90+.10*(1-bord)+bruit(h,w,2,seed*7+i)*.022+bruit(h,w,60,seed*7+i+3)*.007
        gr=cv2.GaussianBlur(np.random.default_rng(seed*3+i).random((h,w)).astype('f4'),(0,0),1.1);den=np.where(gr>.5+.15,den*.62,den)
        im*=1-(v*np.clip(den,0,1))[...,None]*(1-E_[i].astype('f4'))
        # foulage : liseré clair et sombre au bord
        g=cv2.GaussianBlur(v,(0,0),1.6);rel=(cv2.warpAffine(g,np.float32([[1,0,1.5],[0,1,2]]),(w,h))-g)*.07;im+=rel[...,None]
    return (np.clip(im,0,1)[...,::-1]*255).astype('u1')
class Page:
    def __enter__(s):
        s.pw=sync_playwright().start();s.b=s.pw.chromium.launch();s.g=s.b.new_page(viewport={'width':LW,'height':LH},device_scale_factor=2);return s
    def __exit__(s,*a):s.b.close();s.pw.stop()
    def texte(s,h,f,fond='#E4DBCC'):
        open('_.html','w').write(f'<meta charset="utf-8"><style>{CSS}body{{width:1080px;height:1350px;background:transparent}}</style><body>{h}</body>');s.g.set_viewport_size({'width':W,'height':H});s.g.goto('file://'+os.getcwd()+'/_.html');s.g.wait_for_timeout(120);s.g.screenshot(path=f,omit_background=True);s.g.set_viewport_size({'width':LW,'height':LH})
    def tirer(s,f,seed):
        L=[]
        for e in range(3):
            open('_.html','w').write(f'<meta charset="utf-8"><style>{CSS}</style><body>{f(e)}</body>');s.g.goto('file://'+os.getcwd()+'/_.html');s.g.wait_for_timeout(120);s.g.screenshot(path='_.png');L.append(cv2.imread('_.png',0))
        return tirage(L,seed)
