"""7 janvier. « Votre site est resté en août ? » : une carte postale. Le site écrit, les visiteurs lisent."""
from impr import *
CW,CH=920,1180
N,CR='#1D1A20','#FBF6EC'
def grain(im,seed=1):
    """carte imprimée : noirs un peu relevés, papier crème, grain fin"""
    a=im.astype('f4')/255;h,w=a.shape[:2];a=a*np.array([.955,.985,1.0],'f4')*.965+.012;a*=1+.012*bruit(h,w,1.5,seed)[...,None]+.004*bruit(h,w,40,seed+1)[...,None];return (np.clip(a,0,1)*255).astype('u1')
def cachet(x,y,r,rot,a,b,c=N,op=.86):
    """oblitération : deux cercles, la date au milieu, les vagues"""
    v=''.join(f'<path d="M{r+14} {q}q{r*.2:.0f} -16 {r*.4:.0f} 0t{r*.4:.0f} 0t{r*.4:.0f} 0t{r*.4:.0f} 0t{r*.4:.0f} 0" stroke="{c}" stroke-width="6" fill="none"/>' for q in range(-54,60,27))
    return f'<g transform="translate({x} {y}) rotate({rot})" opacity="{op}"><circle r="{r}" fill="none" stroke="{c}" stroke-width="6"/><circle r="{r*.66:.0f}" fill="none" stroke="{c}" stroke-width="4"/><path id="ar{r}" d="M{-r*.77:.0f} 0A{r*.77:.0f} {r*.77:.0f} 0 0 1 {r*.77:.0f} 0" fill="none"/><path id="as{r}" d="M{-r*.9:.0f} 0A{r*.9:.0f} {r*.9:.0f} 0 0 0 {r*.9:.0f} 0" fill="none"/><text font-family="Br" font-weight="700" font-size="{r*.165:.0f}" fill="{c}" letter-spacing="2" text-anchor="middle"><textPath href="#ar{r}" startOffset="50%">DERNIÈRE</textPath></text><text font-family="Br" font-weight="700" font-size="{r*.165:.0f}" fill="{c}" letter-spacing="2" text-anchor="middle"><textPath href="#as{r}" startOffset="50%">ACTUALITÉ</textPath></text><text text-anchor="middle" font-family="Br" font-weight="800" font-size="{r*.62:.0f}" y="{r*.12:.0f}" letter-spacing="-2" fill="{c}">{a}</text><text text-anchor="middle" font-family="Br" font-weight="800" font-size="{r*.27:.0f}" y="{r*.42:.0f}" letter-spacing="0" fill="{c}">{b}</text>{v}</g>'
def recto(P):
    h=f'<div style="position:absolute;inset:0;background:{CR}"></div><div style="position:absolute;left:40px;top:400px;width:840px;height:740px;overflow:hidden"><img src="file:///home/claude/ph/img/lz-nageur.jpg" style="position:absolute;width:1130px;left:0;top:-300px;filter:saturate(1.02) contrast(1.05)"></div><h1 class="x" style="left:44px;top:62px;font-size:158px;line-height:.95;color:{N}">Votre site</h1><i class="x" style="left:50px;top:220px;font-size:102px;line-height:1.1;color:{N}">est resté en août ?</i>'+SV(cachet(566,650,172,-9,'15','AOÛT'),CW,CH)
    return grain(P.plat(h,CW,CH),3)

from ico import LOGO
import ico
IC=lambda t,x,y,z=1.:ico.ic(t,x,y,z,k=N,c='#FF8A6B',l='#B8A4FF',p=CR)
BG=f'<div style="position:absolute;inset:0;background:{CR}"></div>'
def tt(a,b,A=124,B=78,y=62):return f'<h1 class="x" style="left:52px;top:{y}px;font-size:{A}px;line-height:.95;color:{N}">{a}</h1><i class="x" style="left:56px;top:{y+A*1.02:.0f}px;font-size:{B}px;line-height:1.1;color:{N}">{b}</i>'
def dents(x,y,w,h,p=22):
    """contour d'un timbre : dents rondes"""
    n=round(w/p);m=round(h/p);a=w/n;b=h/m;r=p*.30;d=f'M{x} {y}'
    for i in range(n):d+=f'h{(a-2*r)/2:.2f}a{r} {r} 0 0 0 {2*r} 0h{(a-2*r)/2:.2f}'
    for i in range(m):d+=f'v{(b-2*r)/2:.2f}a{r} {r} 0 0 0 0 {2*r}v{(b-2*r)/2:.2f}'
    for i in range(n):d+=f'h{-(a-2*r)/2:.2f}a{r} {r} 0 0 0 {-2*r} 0h{-(a-2*r)/2:.2f}'
    for i in range(m):d+=f'v{-(b-2*r)/2:.2f}a{r} {r} 0 0 0 0 {-2*r}v{-(b-2*r)/2:.2f}'
    return d+'z'
def visage(x,y,r,hum,c,e=N):
    """trois humeurs : perdu, agacé, déçu"""
    q=r/100;y1=f'<circle cx="{x-33*q}" cy="{y-14*q}" r="{13*q}" fill="{c}"/><circle cx="{x+33*q}" cy="{y-14*q}" r="{13*q}" fill="{c}"/>';S=f'stroke="{c}" stroke-width="{11*q}" fill="none" stroke-linecap="round"'
    b={'perdu':f'<path d="M{x-24*q} {y+38*q}q{12*q} {-14*q} {24*q} 0t{24*q} 0" {S}/><path d="M{x-46*q} {y-46*q}l{26*q} {-8*q}M{x+20*q} {y-44*q}l{26*q} {4*q}" {S}/>','agace':f'<path d="M{x-28*q} {y+36*q}h{56*q}" {S}/><path d="M{x-50*q} {y-48*q}l{28*q} {12*q}M{x+50*q} {y-48*q}l{-28*q} {12*q}" {S}/>','decu':f'<path d="M{x-32*q} {y+46*q}q{32*q} {-30*q} {64*q} 0" {S}/>'}[hum]
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{e}"/>{y1}{b}'
TIM=lambda x,y,w,h,c,g:f'<path d="{dents(x,y,w,h)}" fill="#fff"/><rect x="{x+16}" y="{y+16}" width="{w-32}" height="{h-32}" fill="{c}"/>{g}'
def verso(P):
    B='#4B39B5'
    m='Ici il fait toujours beau.<br>Rien n’a bougé depuis l’été :<br>les horaires sont ceux de juillet,<br>l’agenda est vide,<br>et ma dernière actualité<br>date du 15 août.<br>On me rend visite tous les jours…'
    h=BG+tt('Un petit mot','de votre site',112,76)+f'<p class="x" style="left:54px;top:322px;font:400 69px/71px Ma;letter-spacing:0;color:{B};rotate:-1.2deg">{m}</p>'
    g=f'<path d="M52 872H868" stroke="{N}" stroke-width="4"/>'+''.join(f'<path d="M52 {y}H474" stroke="{N}" stroke-width="2.500"/>' for y in(976,1050,1124))
    sol=f'<circle cx="752" cy="986" r="50" fill="#FFF3D9"/>'+''.join(f'<path d="M752 916v-22" stroke="#FFF3D9" stroke-width="11" stroke-linecap="round" transform="rotate({i*45} 752 986)"/>' for i in range(8))+f'<path d="M660 1066q23 -18 46 0t46 0t46 0t46 0v44H660z" fill="{N}"/>'
    g+=TIM(642,900,220,238,'#FF8A6B',sol)+cachet(606,1010,84,-12,'7','JANV.').replace('DERNIÈRE','REÇU LE').replace('ACTUALITÉ','2027')
    h+=f'<p class="x" style="left:58px;top:912px;font:400 63px/74px Ma;letter-spacing:0;color:{B}">À tous mes visiteurs<br>clients, habitants,<br>curieux de passage</p>'
    return grain(P.plat(h+SV(g,CW,CH),CW,CH),5)
def pense(P):
    h=BG+tt('Vos visiteurs','en tirent des conclusions');g=''
    R=[('perdu','« C’est fermé ? »','Le client va voir ailleurs.','#FF8A6B'),('agace','« Ces horaires sont bons ? »','L’habitante appelle l’accueil.','#B8A4FF'),('decu','« Ils recrutent toujours ? »','Le candidat n’écrit pas.','#FF8A6B')]
    for i,(q,a,b,c) in enumerate(R):
        y=352+i*262;g+=visage(150,y+98,98,q,N if i<2 else CR,["#FF8A6B","#B8A4FF",N][i])+f'<circle cx="150" cy="{y+98}" r="98" fill="none"/>';h+=f'<b class="x" style="left:284px;top:{y+36}px;font-size:46px;line-height:1.15;color:{N}">{a}</b><p class="x" style="left:285px;top:{y+100}px;font-size:40px;color:{N}">{b}</p>'
        if i:g+=f'<path d="M52 {y-33}H868" stroke="{N}" stroke-width="3" opacity=".22"/>'
    return grain(P.plat(h+SV(g,CW,CH),CW,CH),7)
MOT={'mairie':'<path d="M-52 52V-8h104v60zM-64 -8L0 -56 64 -8z"/><rect x="-10" y="16" width="20" height="36" fill="{f}"/><path d="M0 -56v-22h26l-7 9 7 9H0" /><rect x="-38" y="8" width="16" height="16" fill="{f}"/><rect x="22" y="8" width="16" height="16" fill="{f}"/>'}
def timbres(P):
    """six timbres, un par site ; le sixième est resté en août"""
    h=BG+tt('Un site sur six','ne publie plus');g=''
    for i in range(6):
        x=52+(i%3)*280;y=338+(i//3)*310;w,H=256,286;c=['#FF8A6B','#B8A4FF','#FFD9A8','#B8A4FF','#FF8A6B','#D8D1C8'][i];k=N if i<5 else '#A79F98'
        d=f'<g transform="translate({x+128} {y+158}) scale(1.22)" fill="{k}">{MOT["mairie"].replace("{f}",c)}</g>'
        g+=f'<path d="{dents(x,y,w,H)}" fill="#fff" stroke="#DDD2C2" stroke-width="2"/><rect x="{x+17}" y="{y+17}" width="{w-34}" height="{H-34}" fill="{c}"/>{d}'
    g+=cachet(790,790,104,-10,'15','AOÛT')
    h+=f'<b class="x" style="left:52px;top:996px;font-size:48px;line-height:1.15;color:{N}">17 % n’ont rien publié depuis trois mois</b><p class="x" style="left:53px;top:1062px;font-size:38px;color:{N}">sur 1 093 sites de communes de l’Ouest.</p>'
    return grain(P.plat(h+SV(g,CW,CH),CW,CH),9)
def liste(P,a,b,R,sd,A=124,B=78):
    h=BG+tt(a,b,A,B);g=''
    for i,(t,u,v) in enumerate(R):
        y=352+i*200;g+=IC(t,56,y+14,1.28)+(f'<path d="M52 {y-28}H868" stroke="{N}" stroke-width="3" opacity=".22"/>' if i else '');h+=f'<b class="x" style="left:214px;top:{y+16}px;font-size:46px;line-height:1.15;color:{N}">{u}</b><p class="x" style="left:215px;top:{y+76}px;font-size:39px;color:{N}">{v}</p>'
    return grain(P.plat(h+SV(g,CW,CH),CW,CH),sd)
if __name__=='__main__':
    with Presse() as P:
        F=[recto(P),verso(P),pense(P),timbres(P),
        liste(P,'Quatre endroits','à remettre à l’heure',[('site','La page d’accueil','« Bonne année 2027 à tous »'),('horaire','Les horaires','« Du lundi au vendredi, 9 h à 17 h »'),('post','La dernière actualité','« Les travaux reprennent lundi »'),('agenda','L’agenda','« Prochaine date, le 16 janvier »')],11,118),
        liste(P,'Et ensuite ?','une nouvelle par semaine',[('post','Semaine 1','« La piscine rouvre lundi »'),('photo','Semaine 2','« Notre nouvel atelier, en images »'),('site','Semaine 3','« L’enquête publique commence »'),('mail','Semaine 4','« Nous recrutons pour avril »')],13)]
    for i,f in enumerate(F):cv2.imwrite(f'f7_{i+1}.png',f)
    cv2.imwrite('/tmp/w/v.jpg',np.vstack([np.hstack([cv2.resize(f,(640,821),interpolation=3) for f in F[a:a+3]]) for a in(0,3)]))
