"""Impression deux couleurs sur papier, au format voulu. f(e) dessine la planche e : 0 corail, 1 lavande, 2 noir."""
import sys;sys.path.insert(0,'/tmp/w/eph')
import cv2,numpy as np,os
from playwright.sync_api import sync_playwright
_d=os.getcwd();os.chdir('/tmp/w/eph');import eph;os.chdir(_d)
from eph import tirage,co,INK,bruit
CSS='''@font-face{font-family:Br;font-weight:200 800;src:url(br.woff2)}@font-face{font-family:It;font-weight:100 900;src:url(it.woff2)}@font-face{font-family:Ur;font-style:italic;font-weight:100 900;src:url(ur-i.woff2)}@font-face{font-family:Mo;font-weight:600;src:url(mono.woff2)}@font-face{font-family:Ma;src:url(MAIN)}
*{margin:0;box-sizing:border-box}body{position:relative;overflow:hidden;background:#fff}svg{position:absolute;left:0;top:0;overflow:visible}.x{position:absolute;white-space:nowrap}b,h1{font-family:Br;font-weight:800;letter-spacing:-.03em}h1{letter-spacing:-.035em}i{font-family:Ur;font-style:italic;font-weight:340;letter-spacing:-.04em}p{font:500 34px/1.26 It;letter-spacing:-.02em}'''.replace('MAIN','reenie-beanie-latin-400-normal.woff2')
class Presse:
    def __enter__(s):s.pw=sync_playwright().start();s.b=s.pw.chromium.launch();return s
    def __exit__(s,*a):s.b.close();s.pw.stop()
    def plat(s,h,w,H,alpha=False,z=2):
        g=s.b.new_page(viewport={'width':w,'height':H},device_scale_factor=z);open('_.html','w').write(f'<meta charset="utf-8"><style>{CSS}body{{width:{w}px;height:{H}px;{"background:transparent" if alpha else ""}}}</style><body>{h}</body>');g.goto('file://'+os.getcwd()+'/_.html');g.wait_for_timeout(160);g.screenshot(path='_.png',omit_background=alpha);g.close();return cv2.imread('_.png',-1 if alpha else 1)
    def tirer(s,f,w,H,seed=1):return tirage([cv2.cvtColor(s.plat(f(e),w,H),cv2.COLOR_BGR2GRAY) for e in range(3)],seed)
def sup(t,e,x,y,s=1.):
    """les supports de communication, une seule famille (boîte de 92), en trois encres"""
    k,c,l,p=[co(q,e) for q in 'KCLP'];S=lambda q,w:f'stroke="{q}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"'
    import importlib.util as u
    m=_ico();return m.ic(t,x,y,s,k=k,c=c,l=l,p=p)
_I=[None]
def _ico():
    if _I[0] is None:
        import ico;_I[0]=ico
    return _I[0]
SV=lambda x,w,h:f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}">{x}</svg>'
def lignes(R,e,x,y,dy=128,fs=38,s=1.):
    """un support, ce qu'on y fait, la phrase"""
    h=g='';k=co('K',e)
    for i,r in enumerate(R):
        yy=y+i*dy;tx=x
        if r[0]:g+=sup(r[0],e,x,yy,s);tx=x+92*s+28
        h+=f'<b class="x" style="left:{tx}px;top:{yy+1}px;font-size:{fs+1}px;line-height:1.1;letter-spacing:-.035em;color:{k}">{r[1]}</b><p class="x" style="left:{tx}px;top:{yy+fs*1.24:.0f}px;font-size:{fs}px;line-height:1.2;color:{k}">{r[2]}</p>'
    return h,g
def titre(e,a,b,x,y,A=124,B=76,ec=.98):
    k=co('K',e);return f'<h1 class="x" style="left:{x}px;top:{y}px;font-size:{A}px;line-height:.92;color:{k}">{a}</h1><i class="x" style="left:{x+4}px;top:{y+A*ec:.0f}px;font-size:{B}px;line-height:1.05;color:{k}">{b}</i>'
