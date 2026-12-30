import sys,json
from playwright.sync_api import sync_playwright
import subprocess,time
E=json.load(open('evts.json'));A=sys.argv
H=1414;W=1000;sel=A[2].split(',') if len(A)>2 and A[2] else None;var=int(A[3]) if len(A)>3 else 0;S=float(A[4]) if len(A)>4 else .5;hh=int(A[5]) if len(A)>5 else H;cols=int(A[6]) if len(A)>6 else 6
s=subprocess.Popen(['python3','-m','http.server','8130'],stdout=-3,stderr=-3);time.sleep(.8)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':int(cols*(W*S+12))+12,'height':900});pg.on('pageerror',lambda e:print('ERR',e));pg.goto('http://localhost:8130/essai.html')
    print(pg.evaluate("""async([E,W,H,S,v,sel])=>{await Promise.all([...document.styleSheets[0].cssRules].map(r=>document.fonts.load('20px '+r.style.getPropertyValue('font-family'),'Aé1')));const o=[];document.body.style.cssText='margin:0;background:#8a8a8a;display:flex;flex-wrap:wrap;gap:12px;padding:12px';for(const e of E){const I=infos(...e);const k=deviner(I.titre,I.detail);if(sel&&!sel.includes(k))continue;const c=document.createElement('canvas');c.width=W*S*1;c.height=H*S;const g=c.getContext('2d');g.scale(S,S);try{const t=performance.now();const z=affiche(g,W,H,I,{essai:v});o.push(k+' '+Math.round(performance.now()-t)+'ms')}catch(x){o.push(k+' '+x.stack)}document.body.append(c)}return o.join('\\n')}""",[E,W,hh,S,var,sel]));pg.screenshot(path=A[1],full_page=True,type='jpeg',quality=90);b.close()
s.kill()
