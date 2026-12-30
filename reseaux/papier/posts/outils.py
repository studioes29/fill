"""Outils communs aux posts de présentation et aux posts de janvier et février 2027 (30 décembre 2026)."""
import os,sys,json,subprocess
BASE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,BASE)
import papier as pp
from papier import *
OUT=os.environ.get('SORTIE_POSTS','/tmp/w/out/');RAC=os.path.dirname(os.path.dirname(BASE))
IMG=RAC+'/img/';SITE=os.environ.get('SITE_FILL','/home/claude/fillmain')+'/assets/n/i/'
NB='\u00a0';VI='#4B35B8';BLANC='#F7F6F3';JAUNE='#FFD98A';L_='#B8A4FF';C_='#FF8A6B'
def S(q,w,f='none',d=''):return f'stroke="{q}" stroke-width="{w}" fill="{f}" stroke-linecap="round" stroke-linejoin="round"'+(f' stroke-dasharray="{d}"' if d else '')
def T(x,y,t,fs=42,k=N,f='It',w=500,ls=-.02,lh=1.22,ex=''):
    return f'<div class="x" style="left:{x}px;top:{y}px;font:{w} {fs}px/{lh} {f};letter-spacing:{ls}em;color:{k};{ex}">{t}</div>'
B=lambda x,y,t,fs=42,k=N,ex='',lh=1.12:T(x,y,t,fs,k,'Br',800,-.03,lh,ex)
I_=lambda x,y,t,fs=60,k=N,ex='':T(x,y,t,fs,k,'Ur;font-style:italic',340,-.04,1.1,ex).replace('font:340','font-weight:340;font:italic 340').replace('Ur;font-style:italic','Ur')
def M(x,y,t,fs=64,k=VI,rot=0,lh=1.0,ex=''):
    """à la main"""
    return f'<div class="x" style="left:{x}px;top:{y}px;font:400 {fs}px/{lh} Ma;color:{k};transform:rotate({rot}deg);transform-origin:0 50%;-webkit-text-stroke:{fs*.012:.2f}px {k};{ex}">{t}</div>'
def filet(y,x=52,w=816,k=N,e=2.5,o=.35):return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{e}px;background:{k};opacity:{o}"></div>'
def bloc(x,y,w,h,c,r=0,ex=''):return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{c};border-radius:{r}px;{ex}"></div>'
def cercle(cx,cy,rx,ry,k=C_,e=8,g=1,tours=1.12):
    """un rond au feutre"""
    r=np.random.default_rng(g);a0=r.uniform(-2.6,-2.0);n=46;p=r.uniform(0,6,3);Q=[]
    for i in range(n+1):
        t=i/n*tours;a=a0+t*2*np.pi;m=1+.035*np.sin(a*2+p[0])+.02*np.sin(a*3+p[1])+.05*(t-.5);Q.append((cx+rx*m*np.cos(a),cy+ry*m*np.sin(a)))
    d=f'M{Q[0][0]:.1f} {Q[0][1]:.1f}'+''.join(f'Q{Q[i][0]:.1f} {Q[i][1]:.1f} {(Q[i][0]+Q[i+1][0])/2:.1f} {(Q[i][1]+Q[i+1][1])/2:.1f}' for i in range(1,n))
    return f'<path d="{d}" {S(k,e)}/>'
def coche(x,y,s=1,k=C_,e=11):return f'<path d="M{x} {y}q{12*s} {10*s} {20*s} {26*s}q{18*s} {-44*s} {48*s} {-62*s}" {S(k,e)}/>'
def raye(x,y,w,k=C_,e=8,g=2):
    r=np.random.default_rng(g);q=r.uniform(-5,5,4);return f'<path d="M{x} {y+q[0]:.0f}C{x+w*.3:.0f} {y+q[1]-6:.0f} {x+w*.6:.0f} {y+q[2]+6:.0f} {x+w} {y+q[3]:.0f}" {S(k,e)}/>'
def fluo(x,y,w,h,c=L_,g=1):
    r=np.random.default_rng(g);q=r.uniform(-4,4,8);return f'<path d="M{x+q[0]:.0f} {y+q[1]:.0f}L{x+w*.5:.0f} {y+q[2]*.6:.0f}L{x+w+q[3]:.0f} {y+q[4]:.0f}L{x+w+q[5]*1.4:.0f} {y+h+q[6]:.0f}L{x+w*.4:.0f} {y+h+q[7]*.6:.0f}L{x+q[2]:.0f} {y+h+q[1]:.0f}z" fill="{c}"/>'
def image(f,x,y,w,h=None,r=0,ex=''):return f'<img src="file://{f}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;'+(f'height:{h}px;object-fit:cover;' if h else '')+f'border-radius:{r}px;{ex}">'
def logo(x,y,s,k=N,l=L_,c=C_):return f'<g transform="translate({x} {y}) scale({s})">{LOGO(k,l,c)}</g>'
SVG=lambda x,w=920,h=1180:SV(x,w,h)
def _charge(n):
    if n not in pp._c and not os.path.exists(f'{BASE}/poses/{n}.npz'):
        raise SystemExit('pose absente : '+n)
class Post:
    """with Post('slug') as p: p.page(html, pose, fond) ; p.fin(phrase, fond, tas) """
    def __init__(s,slug):s.s=slug;s.D=OUT+slug+'/';os.makedirs(s.D,exist_ok=True);s.n=0;s.F=[]
    def __enter__(s):s.P=Presse().__enter__();return s
    def __exit__(s,*a):
        s.P.__exit__()
        if not a[0]:planche_contact(sorted(s.F),s.D+'planche.jpg')
    def page(s,h,pose,fond,fmt=(920,1180),papier_=None,i=None,dessus=None,z=2):
        s.n=i or s.n+1;f=s.D+f'p{s.n:02d}.jpg';s.F.append(f)
        if SEUL and s.n not in SEUL:return
        _charge(pose);a=s.P.plat((bloc(0,0,*fmt,papier_) if papier_ else '')+h,*fmt,z=z);g=grain(a,s.n+2);cv2.imwrite(s.D+f'_f{s.n}.png',g);im=imprimer(pose,g,fond)
        if dessus:
            t=cv2.resize(s.P.plat(dessus,W,H,True),(W,H),interpolation=cv2.INTER_AREA).astype('f4');A=t[...,3:]/255;im=(im*(1-A)+t[...,:3]*A).astype('u1')
        cv2.imwrite(f,im,[1,93])
    def fin(s,phrase,fond,ordre,prix=f'Dès 490{NB}€ par mois, fill.studioes.fr',w=9.2,h=11.8,refaire=True):
        s.n+=1;f=s.D+f'p{s.n:02d}.jpg';s.F.append(f)
        if SEUL and s.n not in SEUL:return
        t=s.D+'_tas.jpg'
        if refaire or not os.path.exists(t):
            hx={v:k for k,v in dict(c=CORAIL,l=LAVANDE,s=SABLE,n=NOIR).items()};PL=[(200,1100,12),(900,1080,-13),(470,1200,6),(600,1010,-5)]
            json.dump(dict(out=t,bg=fond,w=w,h=h,F={},P=[]),open('/tmp/_tas.json','w'));d=dict(out=t,bg=fond,w=w,h=h,F=[os.path.abspath(s.D+f'_f{q}.png') for q in ordre],P=[(k,*PL[k]) for k in range(4)]);json.dump(d,open(s.D+'_tas.json','w'))
            r=subprocess.run([sys.executable,'poses2.py','tas:'+s.D+'_tas.json'],cwd=os.environ.get('SCENE',BASE+'/scene'),capture_output=True,text=True)
            if not os.path.exists(t):print(r.stdout[-800:],r.stderr[-1500:])
        clair=fond!=NOIR;k='#1A1A1A' if clair else '#FBF4E6';l='#A890FB' if clair else '#B8A4FF'
        if fond==LAVANDE:l='#FBF4E6'
        poser(t,f'<h1 class="x" style="left:84px;top:92px;font-size:112px;line-height:.95;color:{k}">Pas le temps{NB}?</h1><i class="x" style="left:88px;top:204px;font-size:74px;line-height:1.1;color:{k}">Fill s’en occupe pour vous</i><b class="x" style="left:89px;top:318px;font-size:41px;line-height:1.2;color:{k}">{phrase}</b><b class="x" style="left:89px;top:372px;font-size:41px;line-height:1.2;color:{k if clair else "#FF8A6B"}">{prix}</b>'+SV(f'<g transform="translate(846 164) scale(.112)">{LOGO(k,l,"#FF8A6B" if fond!=CORAIL else "#FBF4E6")}</g>'),f)
SEUL=[int(a) for a in sys.argv[1:] if a.isdigit()]
