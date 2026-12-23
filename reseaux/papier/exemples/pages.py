from oie import *
W,H=1080,1350;U=270
def fond(ton,e):return coul({'c':'C','l':'L','p':'P','k':'K'}[ton],e)
def txt(ton,e):return coul('P' if ton=='k' else 'K',e)
def rect(x,y,w,h,ton,e):return f'<div class="x" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{fond(ton,e)}"></div>'
def svg(s):return f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}">{s}</svg>'
def num(n,ton,e,x,y,s=44):return f'<b class="x" style="left:{x}px;top:{y}px;font-size:{s}px;line-height:1;color:{txt(ton,e)}">{n}</b>'
# le plateau : départ en haut à gauche, puis on tourne dans le sens des aiguilles d'une montre
POS=[(0,0),(1,0),(2,0),(3,0),(3,1),(3,2),(3,3),(3,4),(2,4),(1,4),(0,4),(0,3),(0,2),(0,1)]
# teintes choisies pour que deux voisines ne se touchent jamais
TP=['k','l','c','p','l','c','p','l','c','p','l','c','p','c']
def plateau(e,noir=(),cache=False):
    h='';s=''
    for i,(cx,cy) in enumerate(POS):
        x,y=cx*U,cy*U;t=TP[i] if i<13 else 'l'
        if i==13:t='l'
        h+=rect(x,y,U,U,t,e)
        if i==0:s+=ill('depart','k',e,x+62,y+44,150);h+=f'<b class="x" style="left:{x+20}px;top:{y+20}px;font-size:34px;line-height:1;color:{txt(t,e)}">Départ</b>'
        elif i<13:
            n=CASES[i-1][0];s+=ill(n,t,e,x+54,y+58,176);h+=num(i,t,e,x+18,y+16)
        else:h+=f'<b class="x" style="left:{x+20}px;top:{y+20}px;font-size:34px;line-height:1;color:{txt(t,e)}">Arrivée</b><b class="x" style="left:{x+14}px;top:{y+104}px;font-size:116px;line-height:.9;letter-spacing:-.075em;color:{txt(t,e)}">2027</b><i class="x" style="left:{x+20}px;top:{y+206}px;font-size:36px;line-height:1;color:{txt(t,e)}">bien réglée</i>'
    return h,s
def p1(e):
    h,s=plateau(e);k=coul('K',e)
    c=f'<div class="x" style="left:310px;top:312px;color:{k}"><h1 style="font-size:139px;line-height:.84;letter-spacing:-.06em">Le jeu<br>de l’oie</h1><i style="display:block;font-size:112px;line-height:.98;margin-top:12px;white-space:nowrap">de janvier</i></div><p class="x" style="left:312px;top:940px;font:600 37px/1.24 It;letter-spacing:-.02em;color:{k}">Douze réglages<br>pour bien démarrer l’année</p>'
    s+=fil(e)+oie(e,520,682,250);return h+svg(s)+c
def fil(e):
    """le fil de Fill part du foulard de l'oie, fait ses deux boucles et rejoint l'arrivée"""
    return f'<path d="M664 792C640 850 560 900 500 880C440 860 470 730 512 716C552 704 540 800 488 868C452 900 408 880 400 850C392 800 420 726 452 718C486 710 474 806 420 866C384 896 330 880 270 812" fill="none" stroke="{coul("C",e)}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/>'
def oie(e,x,y,s,inv=False):
    k,p,a,l=[coul(q,e) for q in ('PKCL' if inv else 'KPCL')]
    return f'''<g transform="translate({x} {y}) scale({s/100})"><path d="M8 58c-4-10 4-18 14-18 12 0 18 10 30 10 8 0 10-8 9-18-1-14 4-26 15-26 9 0 14 6 14 13 0 6-4 8-6 14-3 9 2 16-1 30-3 16-18 26-38 26-20 0-34-14-37-31z" fill="{k}"/><path d="M88 15l16 5-15 6z" fill="{a}"/><circle cx="79" cy="17" r="2.6" fill="{p}"/><path d="M22 56c10-4 22 2 34 0-2 14-14 20-24 17-7-2-10-9-10-17z" fill="{l}"/><path d="M27 60q12 2 22-1M29 66q9 2 16-1" stroke="{k}" stroke-width="1.8" fill="none"/><path d="M62 38h20" stroke="{a}" stroke-width="6.5"/><path d="M80 38l9 12" stroke="{a}" stroke-width="6" stroke-linecap="round"/><path d="M38 87v9h-8M52 88v8h-8" stroke="{a}" stroke-width="4" fill="none" stroke-linecap="round"/></g>'''
def cases(e,titre,suite,L,tons,tete):
    h=rect(0,0,W,U,tete,e);s='';c=txt(tete,e)
    h+=f'<h1 class="x" style="left:36px;top:44px;font-size:104px;line-height:.92;letter-spacing:-.055em;color:{c};white-space:nowrap">{titre}</h1><i class="x" style="left:36px;top:136px;font-size:88px;line-height:1.05;color:{c};white-space:nowrap">{suite}</i>'
    for j,n in enumerate(L):
        x,y=(j%2)*540,U+(j//2)*540;t=tons[j];q=CASES[n-1];k=txt(t,e);h+=rect(x,y,540,540,t,e)+num(n,t,e,x+34,y+30,96)
        s+=ill(q[0],t,e,x+176,y+30,262)
        inv='P' if t!='k' else 'K'
        h+=f'<div class="x" style="left:{x+36}px;top:{y+306}px;width:490px;color:{k}"><b style="display:block;font-size:47px;line-height:1;white-space:nowrap">{q[1]}</b><p style="font:500 29px/1.24 It;letter-spacing:-.02em;margin-top:10px">{q[2]}</p><b style="display:inline-block;font-size:29px;line-height:1;letter-spacing:-.035em;margin-top:16px;padding:11px 16px 13px;border-radius:13px;background:{k};color:{coul(inv,e)}">{q[3]}</b></div>'
    return h+svg(s)
def de(e,x,y,s,n,ton='P',rot=0):
    P={1:[(50,50)],2:[(28,28),(72,72)],3:[(25,25),(50,50),(75,75)],4:[(28,28),(72,28),(28,72),(72,72)],5:[(26,26),(74,26),(50,50),(26,74),(74,74)],6:[(28,24),(28,50),(28,76),(72,24),(72,50),(72,76)]}[n];k=coul('K',e)
    return f'<g transform="translate({x} {y}) scale({s/100}) rotate({rot} 50 50)"><rect x="0" y="0" width="100" height="100" rx="20" fill="{coul(ton,e)}"/>'+''.join(f'<circle cx="{a}" cy="{b}" r="9.500" fill="{k}"/>' for a,b in P)+'</g>'
def pion(e,x,y,s,c):
    return f'<g transform="translate({x} {y}) scale({s/100})"><path d="M50 4a19 19 0 0 1 10 35c2 18 7 31 19 40v13H21V79c12-9 17-22 19-40A19 19 0 0 1 50 4z" fill="{coul(c,e)}" stroke="{coul("P" if c=="K" else "K",e)}" stroke-width="5" paint-order="stroke"/><path d="M17 86h66v10H17z" fill="{coul("K",e)}"/></g>'
def p2(e):
    k=coul('K',e);h=rect(0,0,W,U*2,'c',e)+rect(0,U*2,540,810,'l',e)+rect(540,U*2,540,405,'p',e)+rect(540,945,540,405,'k',e)
    h+=f'<h1 class="x" style="left:36px;top:44px;font-size:104px;line-height:.92;letter-spacing:-.055em;color:{k}">La règle</h1><i class="x" style="left:36px;top:136px;font-size:88px;line-height:1.05;color:{k}">est simple</i>'
    h+=f'<p class="x" style="left:38px;top:300px;width:520px;font:600 39px/1.24 It;letter-spacing:-.025em;color:{k}">Chaque case est un réglage<br>de votre communication.<br>Fait, vous avancez.<br>Oublié, vous reculez.</p>'
    s=de(e,640,72,300,5,'P',-11)+de(e,850,300,190,3,'L',14)
    s+=pion(e,20,640,330,'K')+pion(e,215,730,330,'P')
    h+=f'<b class="x" style="left:36px;top:1120px;font-size:54px;line-height:.98;color:{k}">Un tour<br>en janvier</b><i class="x" style="left:36px;top:1232px;font-size:52px;line-height:1;color:{k}">et l’année est réglée</i>'
    s+=ill('deux','p',e,784,652,268)
    h+=f'<b class="x" style="left:576px;top:582px;font-size:54px;line-height:.98;color:{k}">À une,<br>à deux,<br>en équipe</b>'
    s+=oie(e,700,1000,300,True)
    return h+svg(s)
def p6(e):
    h,s=plateau(e);k=coul('K',e)
    for i in(1,9,10,11,12):
        cx,cy=POS[i];s+=pion(e,cx*U+158,cy*U+126,136,'K' if TP[i]!='k' else 'P')
    c=f'<div class="x" style="left:310px;top:320px;color:{k}"><h1 style="font-size:150px;line-height:.84;letter-spacing:-.06em">Cinq<br>cases</h1><i style="display:block;font-size:112px;line-height:.98;margin-top:12px;white-space:nowrap">d’avance</i></div><p class="x" style="left:312px;top:800px;font:600 37px/1.26 It;letter-spacing:-.02em;color:{k}">Avec Fill, l’adresse unique,<br>le calendrier, la photothèque,<br>le logo et le point du mois<br>sont faits dès le départ.</p>'
    return h+svg(s)+c
LG='''<g fill="{K}"><path d="M100 700V262C100 158 168 90 274 90H300V214H282C246 214 224 236 224 274V700Z"/><rect x="18" y="330" width="282" height="104" rx="8"/><rect x="360" y="330" width="124" height="370" rx="8"/><circle cx="422" cy="178" r="72"/></g><g fill="none" stroke-width="96" stroke-linecap="round" stroke-linejoin="round"><path stroke="{L}" d="M560 655C590 540 672 260 732 144C762 74 854 59 860 120C866 234 800 400 660 570C630 620 640 668 710 664C750 662 763 640 788 600"/><path stroke="{C}" d="M788 600C818 540 900 260 960 144C990 74 1082 59 1088 120C1094 234 1028 400 888 570C858 620 868 668 938 664C1038 660 1088 615 1188 612C1258 610 1288 600 1318 575"/></g>'''
def p7(e):
    k=coul('K',e);p=coul('P',e);h=rect(0,0,W,U,'p',e)+rect(0,U,540,540,'c',e)+rect(540,U,540,540,'k',e)+rect(0,810,540,540,'k',e)+rect(540,810,540,540,'l',e)
    h+=f'<h1 class="x" style="left:36px;top:44px;font-size:104px;line-height:.92;letter-spacing:-.055em;color:{k};white-space:nowrap">Parlons de</h1><i class="x" style="left:36px;top:136px;font-size:88px;line-height:1.05;color:{k};white-space:nowrap">votre communication</i>'
    h+=svg(f'<g transform="translate(846 66) scale(.146)">'+LG.replace('{K}',k).replace('{L}',coul('L',e)).replace('{C}',coul('C',e))+'</g>')+f'<b class="x" style="left:838px;top:190px;font-size:29px;line-height:1;letter-spacing:-.03em;color:{k}">fill.studioes.fr</b>'
    for t,x,y,c in(('2',72,200,k),('0',596,200,p),('2',72,740,p),('7',600,740,k)):h+=f'<b class="x" style="left:{x}px;top:{y}px;font-size:640px;line-height:1;letter-spacing:0;color:{c}">{t}</b>'
    return h
P={'p1':p1,'p2':p2,'p3':lambda e:cases(e,'Les accès','cases 1 à 4',[1,2,3,4],['l','c','p','l'],'p'),'p4':lambda e:cases(e,'Les infos','cases 5 à 8',[5,6,7,8],['c','p','l','c'],'l'),'p5':lambda e:cases(e,'L’organisation','cases 9 à 12',[9,10,11,12],['p','l','c','p'],'k'),'p6':p6,'p7':p7}
E=np.array([[0xF9,0x6F,0x4C],[0xA8,0x90,0xFB],[0x22,0x20,0x20]],float)/255;PAP=np.array([0xF6,0xF0,0xE6],float)/255
def bruit(h,w,s,g):
    r=np.random.default_rng(g);n=cv2.resize(r.normal(0,1,(int(h/s)+2,int(w/s)+2)).astype('f4'),(w,h),interpolation=cv2.INTER_CUBIC);return n/n.std()
def riso(L,seed=1):
    h,w=L[0].shape;im=np.ones((h,w,3))*PAP;im*=1+.012*bruit(h,w,1.3,9)[...,None]+.010*bruit(h,w,7,8)[...,None]
    y,x=np.mgrid[0:h,0:w];
    for i,(a,dx,dy,ang) in enumerate(zip(L,(-3,2,0),(2,-3,0),(15,75,45))):
        v=1-a.astype('f4')/255;v=cv2.warpAffine(v,np.float32([[1,0,dx],[0,1,dy]]),(w,h),borderMode=cv2.BORDER_REPLICATE)
        t=np.radians(ang);p=11.;d=(np.cos((x*np.cos(t)+y*np.sin(t))*2*np.pi/p)+np.cos((-x*np.sin(t)+y*np.cos(t))*2*np.pi/p))/4+.5
        tr=(v>.05)&(v<.7);v=np.where(tr,np.clip((v-(1-d)*1.0+.18)*6,0,1),v)
        n=bruit(h,w,1.6,seed*10+i)*.055+bruit(h,w,30,seed*10+i+5)*.014;den=np.clip(.955+(n if i<2 else n*.55),0,1)
        gr=np.random.default_rng(seed+i).random((h,w));den=np.where(cv2.GaussianBlur(gr.astype('f4'),(0,0),.9)>.5+(.135 if i<2 else .2),den*.45,den)
        im*=1-(v*den)[...,None]*(1-E[i])
    return (np.clip(im,0,1)[...,::-1]*255).astype('u1')
if __name__=='__main__':
    qui=sys.argv[1:] or list(P)
    with sync_playwright() as pw:
        b=pw.chromium.launch();g=b.new_page(viewport={'width':W,'height':H},device_scale_factor=2);D=os.getcwd()
        for i,n in enumerate(qui):
            L=[]
            for e in range(3):
                open('_.html','w').write(f'<meta charset="utf-8"><style>{CSS}</style><body>{P[n](e)}</body>');g.goto('file://'+D+'/_.html');g.wait_for_timeout(120);g.screenshot(path='_.png');L.append(cv2.imread('_.png',0))
            im=riso(L,i+1);cv2.imwrite(n+'.jpg',cv2.resize(im,(W,H),interpolation=cv2.INTER_AREA),[1,94])
        b.close()
