"""Moteur « papier » des posts Fill (validé par Ewen le 23 décembre 2026).
On dessine une planche en HTML et SVG, on l'imprime sur un papier dont la lumière réelle a été calculée une fois (poses/).
Aucun moteur 3D à lancer : une page prend quelques secondes. Voir LISEZMOI.md et exemple.py."""
import os,cv2,numpy as np
from playwright.sync_api import sync_playwright
ICI=os.path.dirname(os.path.abspath(__file__));W,H=1080,1350
CORAIL,LAVANDE,SABLE,NOIR='FF8A6B','B8A4FF','E4DBCC','232022'      # fonds
N,CR='#1D1A20','#FBF6EC'                                          # encre, papier
FORMATS={'carte1':(920,1180),'carte2':(920,1180),'feuille1':(920,1180),'tic1':(800,1240)}
_F=[('Br','200 800','normal','br'),('It','100 900','normal','it'),('Ur','100 900','italic','ur-i'),('Mo','600','normal','mono'),('Mo','400','normal','mono4'),('Ma','400','normal','reenie-beanie-latin-400-normal')]
CSS=''.join(f'@font-face{{font-family:{a};font-weight:{b};font-style:{c};src:url(file://{ICI}/polices/{d}.woff2)}}' for a,b,c,d in _F)+'''*{margin:0;box-sizing:border-box}body{position:relative;overflow:hidden}svg{position:absolute;left:0;top:0;overflow:visible}.x{position:absolute;white-space:nowrap}b,h1{font-family:Br;font-weight:800;letter-spacing:-.03em}h1{letter-spacing:-.035em}i{font-family:Ur;font-style:italic;font-weight:340;letter-spacing:-.04em}p{font:500 38px/1.26 It;letter-spacing:-.02em}'''
class Presse:
    """with Presse() as P: im = P.plat(html, largeur, hauteur)"""
    def __enter__(s):
        s.pw=sync_playwright().start();e=os.environ.get('CHROME') or ('/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None);s.b=s.pw.chromium.launch(**({'executable_path':e} if e else {}));return s
    def __exit__(s,*a):s.b.close();s.pw.stop()
    def plat(s,h,w,H_,alpha=False,z=2):
        g=s.b.new_page(viewport={'width':w,'height':H_},device_scale_factor=z);f=f'/tmp/_papier_{os.getpid()}';open(f+'.html','w').write(f'<meta charset="utf-8"><style>{CSS}body{{width:{w}px;height:{H_}px;background:{"transparent" if alpha else CR}}}</style><body>{h}</body>');g.goto(f'file://{f}.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(200);g.screenshot(path=f+'.png',omit_background=alpha);g.close();return cv2.imread(f+'.png',-1 if alpha else 1)
def bruit(h,w,s,g):
    r=np.random.default_rng(g);n=cv2.resize(r.normal(0,1,(int(h/s)+2,int(w/s)+2)).astype('f4'),(w,h),interpolation=cv2.INTER_CUBIC);return n/n.std()
def grain(im,seed=1):
    """impression : noirs un peu relevés, papier crème, grain fin. À appliquer à chaque planche avant imprimer()."""
    a=im.astype('f4')/255;h,w=a.shape[:2];a=a*np.array([.955,.985,1.0],'f4')*.965+.012;a*=1+.012*bruit(h,w,1.5,seed)[...,None]+.004*bruit(h,w,40,seed+1)[...,None];return (np.clip(a,0,1)*255).astype('u1')
def titre(a,b,A=124,B=78,x=52,y=62,k=N):
    """le titre, puis sa suite en italique sur la ligne d'après"""
    return f'<h1 class="x" style="left:{x}px;top:{y}px;font-size:{A}px;line-height:.95;color:{k}">{a}</h1><i class="x" style="left:{x+4}px;top:{y+A*1.02:.0f}px;font-size:{B}px;line-height:1.1;color:{k}">{b}</i>'
def photo(f,x,y,w,h,zw,dx=0,dy=0,fil='contrast(1.04) saturate(1.03)'):
    """photo recadrée dans une fenêtre : zw = largeur de la photo, dx et dy = décalage"""
    return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;overflow:hidden"><img src="file://{os.path.abspath(f)}" style="position:absolute;width:{zw}px;left:{dx}px;top:{dy}px;filter:{fil}"></div>'
def lignes(R,y,dy=190,z=1.22,x=52,fs=42,k=N):
    """[(dessin, où, la phrase à écrire)] : renvoie (html, svg)"""
    h=g=''
    for i,(t,u,v) in enumerate(R):
        yy=y+i*dy;g+=ic(t,x,yy,z,k=k,p=CR);h+=f'<b class="x" style="left:{x+92*z+28:.0f}px;top:{yy-2}px;font-size:{fs}px;line-height:1.15;color:{k}">{u}</b><p class="x" style="left:{x+92*z+29:.0f}px;top:{yy+fs*1.22:.0f}px;font-size:{fs*.9:.0f}px;color:{k}">{v}</p>'
    return h,g
_L=lambda h:np.array([(lambda v:((v+.055)/1.055)**2.4 if v>.04045 else v/12.92)(int(h[i:i+2],16)/255) for i in(0,2,4)],'f4')
_c={}
def charge(n):
    if n not in _c:
        z=np.load(f'{ICI}/poses/{n}.npz');im=z['im'].astype('f4')/20000;uv=z['uv'].astype('f4')/65535;H,W=im.shape[:2];S=(2*W,2*H);f=uv[...,2:]
        # coordonnées prolongées sous le bord, pour un contour propre
        u=np.where(f>.5,uv[...,:2]/np.maximum(f,1e-3),0);m=(f[...,0]>.98).astype('u1');d,l=cv2.distanceTransformWithLabels(1-m,cv2.DIST_L2,3,labelType=cv2.DIST_LABEL_PIXEL);ix=np.zeros(l.max()+1,'i8');ix[l[m>0]]=np.flatnonzero(m)
        # au bord, on prend la lumière de la feuille elle-même
        flat=ix[l];near=d<3
        up=lambda a:cv2.resize(a,S,interpolation=cv2.INTER_CUBIC)
        U=np.where(near[...,None],u.reshape(-1,2)[flat],u);
        # dérive linéaire hors du bord : assez pour deux pixels
        lum_f=np.where(near[...,None],im.reshape(-1,3)[flat],im)
        g=(uv[...,0]>.98)&(uv[...,2]<.02);d2,l2=cv2.distanceTransformWithLabels(1-g.astype('u1'),cv2.DIST_L2,3,labelType=cv2.DIST_LABEL_PIXEL);i2=np.zeros(l2.max()+1,'i8');i2[l2[g]]=np.flatnonzero(g);lum_g=np.where((d2<3)[...,None],im.reshape(-1,3)[i2[l2]],im)
        _c[n]=dict(U=up(U),lf=up(lum_f),lg=up(lum_g),f=np.clip(up(f[...,0]),0,1),g=np.clip(up(np.where(uv[...,2]>0,np.clip(1-uv[...,2]-uv[...,1]*(uv[...,2]<.02),0,1),uv[...,0])),0,1),im=up(im))
    return _c[n]
def imprimer(n,tex,fond,out=None,expo=1.07):
    """imprime la planche `tex` (sortie de grain) sur la pose n ('carte1', 'carte2', 'feuille1', 'tic1'), fond en hexadécimal sans #"""
    p=charge(n);t=cv2.imread(tex) if isinstance(tex,str) else tex;h,w=t.shape[:2];q=t[...,::-1].astype('f4')/255;q=np.where(q<=.04045,q/12.92,((q+.055)/1.055)**2.4).astype('f4')
    e=cv2.remap(q,(p['U'][...,0]*w-.5).astype('f4'),((1-p['U'][...,1])*h-.5).astype('f4'),cv2.INTER_AREA if 0 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    bl=_L('EDEDED');F=p['lf']/bl*np.clip(e,0,1);G=p['lg']/bl*_L(fond);f=p['f'][...,None];g=np.minimum(p['g'][...,None],1-f);o=np.clip(1-f-g,0,1)
    im=F*f+G*g+p['im']*o;im=np.clip(im*expo,0,None);im=np.where(im>.86,.86+(1-np.exp(-(im-.86)/.14))*.14,im);s=np.where(im<=.0031308,im*12.92,1.055*np.power(np.maximum(im,1e-6),1/2.4)-.055)
    s=cv2.resize(np.clip(s,0,1).astype('f4'),(1080,1350),interpolation=cv2.INTER_AREA);s+=np.random.default_rng(2).normal(0,.0035,s.shape[:2])[...,None];s=(np.clip(s,0,1)[...,::-1]*255+.5).astype('u1')
    if out:cv2.imwrite(out,s,[1,93])
    return s

K0,C0,L0,P0='#1B1A1D','#FF8A6B','#B8A4FF','#FBF7EF'
def ic(t,x,y,s=1.,k=K0,c=C0,l=L0,p=P0):
    """les supports, une même famille : boîte de 92"""
    S=lambda q,w:f'stroke="{q}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"'
    D={'site':f'<rect x="0" y="8" width="92" height="76" rx="12" fill="{k}"/><path d="M8 30h76v38a8 8 0 0 1-8 8H16a8 8 0 0 1-8-8z" fill="{p}"/><circle cx="16" cy="19" r="4" fill="{p}"/><circle cx="29" cy="19" r="4" fill="{p}"/><rect x="16" y="38" width="28" height="30" rx="3" fill="{l}"/><path d="M52 42h24M52 53h24M52 64h15" {S(k,5)}/>',
    'post':f'<rect x="4" y="0" width="84" height="92" rx="12" fill="{k}"/><rect x="12" y="8" width="68" height="54" rx="6" fill="{c}"/><path d="M12 56l20-22 15 15 10-10 23 23H18a6 6 0 0 1-6-6z" fill="{k}"/><circle cx="63" cy="24" r="8" fill="{p}"/><path d="M25 84c-7-5-11-9-11-14 0-7 8-8 11-2 3-6 11-5 11 2 0 5-4 9-11 14z" fill="{p}"/><path d="M48 75h26" {S(p,5)}/>',
    'story':f'<rect x="19" y="0" width="54" height="92" rx="12" fill="{k}"/><rect x="26" y="7" width="40" height="78" rx="6" fill="{l}"/><path d="M31 14h12M49 14h12" {S(k,4)}/><circle cx="46" cy="46" r="13" fill="{p}"/><path d="M42 39l12 7-12 7z" fill="{k}"/>',
    'agenda':f'<rect x="4" y="8" width="84" height="80" rx="12" fill="{k}"/><path d="M12 34h68v38a8 8 0 0 1-8 8H20a8 8 0 0 1-8-8z" fill="{p}"/><path d="M26 2v16M66 2v16" {S(k,8)}/>'+''.join(f'<rect x="{20+i*19}" y="{42+j*17}" width="12" height="10" rx="2" fill="{c if (i,j)==(2,1) else k}"/>' for i in range(3) for j in range(2)),
    'mail':f'<rect x="0" y="14" width="92" height="66" rx="12" fill="{k}"/><path d="M12 28l34 26 34-26" {S(p,7)}/><circle cx="80" cy="18" r="13" fill="{c}"/>',
    'lettre':f'<rect x="0" y="14" width="92" height="66" rx="10" fill="{k}"/><rect x="8" y="22" width="76" height="50" rx="5" fill="{p}"/><path d="M8 26l38 26 38-26" {S(k,6)}/>',
    'papier':f'<path d="M14 0h46l22 22v62a8 8 0 0 1-8 8H18a8 8 0 0 1-8-8V8a8 8 0 0 1 4-8z" fill="{k}"/><path d="M24 34h44M24 49h44M24 64h28" {S(p,6)}/><path d="M60 0v14a8 8 0 0 0 8 8h14z" fill="{l}"/>',
    'photo':f'<rect x="0" y="16" width="92" height="66" rx="13" fill="{k}"/><path d="M28 18l7-11h22l7 11z" fill="{k}"/><circle cx="46" cy="49" r="22" fill="{p}"/><circle cx="46" cy="49" r="13" fill="{c}"/><circle cx="78" cy="29" r="4.500" fill="{p}"/>',
    'ecran':f'<rect x="0" y="6" width="92" height="62" rx="10" fill="{k}"/><rect x="8" y="14" width="76" height="46" rx="4" fill="{l}"/><path d="M46 68v10M28 86l18-12 18 12" {S(k,7)}/><path d="M22 46l14-14 12 10 20-18" {S(k,6)}/>',
    'affiche':f'<rect x="12" y="4" width="68" height="88" rx="6" fill="{k}"/><rect x="19" y="11" width="54" height="74" rx="2" fill="{c}"/><circle cx="46" cy="38" r="15" fill="{k}"/><path d="M29 66h34M35 76h22" {S(k,6)}/><rect x="34" y="-3" width="24" height="13" fill="{l}"/>',
    'panneau':f'<rect x="0" y="6" width="92" height="54" rx="9" fill="{k}"/><path d="M18 60v32M74 60v32" {S(k,8)}/><path d="M16 24h60M16 40h38" stroke="{c}" stroke-width="9" stroke-dasharray="7 4"/>',
    'carte':f'<path d="M46 92C24 64 14 50 14 34a32 32 0 0 1 64 0c0 16-10 30-32 58z" fill="{k}"/><circle cx="46" cy="34" r="14" fill="{c}"/>',
    'presse':f'<rect x="0" y="10" width="78" height="76" rx="9" fill="{k}"/><path d="M78 30h14v44a12 12 0 0 1-14 12z" fill="{k}"/><rect x="11" y="22" width="26" height="24" rx="2" fill="{c}"/><path d="M46 26h20M46 41h20M12 59h54M12 73h40" {S(p,5.5)}/>',
    'radio':f'<path d="M16 26L70 2" {S(k,6)}/><rect x="0" y="22" width="92" height="66" rx="12" fill="{k}"/><circle cx="30" cy="55" r="19" fill="{l}"/><circle cx="30" cy="55" r="8" fill="{k}"/><path d="M60 42h20M60 55h20" {S(p,6)}/><circle cx="70" cy="72" r="6" fill="{c}"/>',
    'horaire':f'<circle cx="46" cy="46" r="46" fill="{k}"/><circle cx="46" cy="46" r="35" fill="{p}"/><path d="M46 24v22l15 11" {S(k,8)}/>',
    'plus':f'<circle cx="46" cy="46" r="34" fill="{k}"/><path d="M46 31v30M31 46h30" {S(p,8)}/>'}
    return f'<g transform="translate({x} {y}) scale({s})">{D[t]}</g>'
def rangs(R,x,y,dy=122,k=K0,fs=36,s=1.,mono=None,**pal):
    """[(support, où, phrase)] : un dessin, le nom du support, la phrase à publier"""
    h='';g=''
    for i,r in enumerate(R):
        yy=y+i*dy;g+=ic(r[0],x,yy,s,k=k,**pal);tx=x+92*s+26*s
        h+=f'<b class="x" style="left:{tx}px;top:{yy+2*s}px;font-size:{fs}px;line-height:1.1;letter-spacing:-.04em;color:{k}">{r[1]}</b><p class="x" style="left:{tx}px;top:{yy+2*s+fs*1.17}px;font:500 {fs*1.02:.1f}px/1.2 It;letter-spacing:-.025em;color:{k}">{r[2]}</p>'
    return h,g
SV=lambda x,w=W,h=H:f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}">{x}</svg>'
LG='''<g fill="{K}"><path d="M100 700V262C100 158 168 90 274 90H300V214H282C246 214 224 236 224 274V700Z"/><rect x="18" y="330" width="282" height="104" rx="8"/><rect x="360" y="330" width="124" height="370" rx="8"/><circle cx="422" cy="178" r="72"/></g><g fill="none" stroke-width="96" stroke-linecap="round" stroke-linejoin="round"><path stroke="{L}" d="M560 655C590 540 672 260 732 144C762 74 854 59 860 120C866 234 800 400 660 570C630 620 640 668 710 664C750 662 763 640 788 600"/><path stroke="{C}" d="M788 600C818 540 900 260 960 144C990 74 1082 59 1088 120C1094 234 1028 400 888 570C858 620 868 668 938 664C1038 660 1088 615 1188 612C1258 610 1288 600 1318 575"/></g>'''
LOGO=lambda k='#1A1A1A',l='#B8A4FF',c='#FF8A6B':LG.replace('{K}',k).replace('{L}',l).replace('{C}',c)
def poser(fond_jpg,html,out,q=93):
    """texte à plat posé sur une image finie (dernière page)"""
    with Presse() as P:t=cv2.resize(P.plat(html,W,H,True),(W,H),interpolation=cv2.INTER_AREA).astype('f4')
    b=cv2.resize(fond_jpg if not isinstance(fond_jpg,str) else cv2.imread(fond_jpg),(W,H),interpolation=cv2.INTER_AREA).astype('f4');a=t[...,3:]/255;im=(b*(1-a)+t[...,:3]*a).astype('u1');cv2.imwrite(out,im,[1,q]);return im
def fin(planche,fond,phrase,out,clair=None):
    """dernière page, la même pour tous les posts : « Pas le temps ? », sur la planche du sujet qui dépasse du bas"""
    clair=fond not in (NOIR,) if clair is None else clair;k='#1A1A1A' if clair else '#FBF4E6';l='#A890FB' if clair else '#B8A4FF'
    im=imprimer('carte2',planche,fond);b=im.astype('f4');m=np.float32([[1,0,0],[0,1,470]]);d=cv2.warpAffine(b,m,(W,H),borderMode=cv2.BORDER_REPLICATE);ton=cv2.GaussianBlur(b[:24].mean(0,keepdims=True),(0,0),90,sigmaY=.01);gr=b[-360:-20,:60]-b[-360:-20,:60].mean((0,1));gr=np.tile(np.vstack([gr,gr[::-1]]),(1,W//120+1,1))[:470];d[:470]=ton+np.concatenate([gr if k%2==0 else gr[:,::-1] for k in range(2)],1)[:,:W]
    return poser(d.astype('u1'),f'<h1 class="x" style="left:84px;top:92px;font-size:112px;line-height:.95;color:{k}">Pas le temps\u00a0?</h1><i class="x" style="left:88px;top:204px;font-size:74px;line-height:1.1;color:{k}">Fill s’en occupe pour vous</i><b class="x" style="left:89px;top:318px;font-size:41px;line-height:1.2;color:{k}">{phrase}</b><b class="x" style="left:89px;top:372px;font-size:41px;line-height:1.2;color:{k if clair else "#FF8A6B"}">Dès 490\u00a0€ par mois, fill.studioes.fr</b>'+SV(f'<g transform="translate(846 164) scale(.112)">{LOGO(k,l,"#FF8A6B" if fond!=CORAIL else "#1A1A1A")}</g>'),out)
def planche_contact(fichiers,out,l=540):
    """toutes les pages côte à côte, à regarder avant de proposer"""
    F=[cv2.resize(cv2.imread(f),(l,int(l*1.25)),interpolation=cv2.INTER_AREA) for f in fichiers]
    while len(F)%4:F.append(F[0]*0+200)
    cv2.imwrite(out,np.vstack([np.hstack(F[i:i+4]) for i in range(0,len(F),4)]),[1,85])
