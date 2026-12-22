import re,os,shutil,glob,json
N='/home/claude/n/';O='/home/claude/essai/apercu/';shutil.rmtree(O,ignore_errors=True)
P={'accueil':'index.html'}
for k in ['formules','fonctionnement','exemples','relais','collectivites','entreprises','contact','ressources','questions','outils-en-ligne','demande','diagnostic','simulateur','mentions-legales','diagnostic-express','calendrier','note','reglement','conditions']:P[k]=k+'/index.html'
import glob
for _f in sorted(glob.glob('/home/claude/n/ressources/*/index.html')):_k=_f.split('/')[-2];P[_k]='ressources/'+_k+'/index.html'
P['guide']='guide/index.html'
P['dossier']='dossier/index.html';P['espace']='espace/index.html'
js=open('apercu.js').read().replace('__PAGES__',json.dumps(P))
used=set()
for k,f in P.items():
    if k in('dossier','espace'):continue
    s=open(N+f).read()
    s=re.sub(r'<meta http-equiv="Content-Security-Policy"[^>]*>\n?','',s);s=re.sub(r'<script type="application/ld\+json">.*?</script>\n?','',s,flags=re.S)
    s=re.sub(r'<link rel="(?:icon|canonical|manifest|apple-touch-icon|preload|alternate)"[^>]*>\n?','',s);s=re.sub(r'<meta (?:property|name)="(?:og|twitter):[^>]*>\n?','',s);s=re.sub(r'<meta name="robots"[^>]*>','<meta name="robots" content="noindex">',s)
    s=re.sub(r'\?v=\d+"','"',s);s=s.replace('<html ','<html data-apercu="1" data-page="" ',1)
    r='../'*f.count('/')
    if k=='accueil':s=re.sub(r'<title>.*?</title>','<title>Fill, essai d’accueil</title>\n<meta name="claude:search" content="Essai privé du nouveau site de Fill, service de communication externalisé : accueil, formules, exemples, relais, fonctionnement, pages collectivités et entreprises. Un fil dessiné à la main relie des affiches et des publications colorées.">',s)
    s=s.replace('</body>',f'<script src="{r}assets/n/apercu.js" defer></script>\n</body>') if 'data-page' in s else s
    d=os.path.dirname(f)
    if d:s=re.sub(r'(src|href|srcset)="(?![a-z]+:|/|#|\.|")([^"]+)"',lambda m:m.group(1)+'="'+', '.join(r+d+'/'+x.strip() for x in m.group(2).split(','))+'"',s)
    os.makedirs(os.path.dirname(O+f) or O,exist_ok=True);open(O+f,'w').write(s)
    for a in re.findall(r'(?:src|href|content)="((?:\.\./|\./)*(?:assets/)[^"#?]+)"',s)+re.findall(r'"((?:\.\./)*assets/[^"#?]+)"',s):used.add(re.sub(r'^(\.\./|\./)+','',a))
    for a in re.findall(r'src(?:set)?="([^"]+)"',s):
        for x in a.split(','):
            x=x.strip().split(' ')[0]
            y=re.sub(r'^(\.\./|\./)+','',x)
            if y.startswith('ressources/'):used.add(y)
used|={'assets/ll.svg','assets/tex/t_doux.webp','assets/tex/t_sombre.webp','assets/n/i/t_doux.webp','assets/n/i/t_sombre.webp'}|{p.replace(N,'') for p in glob.glob(N+'assets/f/*')+glob.glob(N+'assets/n/f/*')+glob.glob(N+'assets/n/i/*')}
for u in sorted(used):
    if not os.path.isfile(N+u):
        if 'apercu' not in u:print('manque',u)
        continue
    os.makedirs(os.path.dirname(O+u),exist_ok=True);shutil.copy(N+u,O+u)
open(O+'assets/n/apercu.js','w').write(js)
for f in glob.glob(O+'assets/*.js')+glob.glob(O+'assets/n/*.js'):
    if f.endswith('apercu.js'):continue
    t=open(f).read();u=t.replace('new URLSearchParams(location.search)','new URLSearchParams(window.FILPQ||location.search)')
    if u!=t:open(f,'w').write(u)
SR='/home/claude/fill/'
def embarque(d,html):
    html=re.sub(r'<meta http-equiv="Content-Security-Policy"[^>]*>\n?','',html);html=re.sub(r'<link rel="(?:icon|canonical|manifest|apple-touch-icon|preload|alternate)"[^>]*>\n?','',html);html=re.sub(r'<meta (?:property|name)="(?:og|twitter):[^>]*>\n?','',html);html=re.sub(r'\?v=\d+"','"',html)
    return html.replace('<html ',f'<html data-apercu="1" data-page="{d}" ',1)
h=embarque('dossier',open(SR+'dossier/index.html').read())
for m in set(re.findall(r'(?:src|href)="((?:captures|img)/[^"]+)"',h)):
    os.makedirs(os.path.dirname(O+'dossier/'+m),exist_ok=True);shutil.copy(SR+'dossier/'+m,O+'dossier/'+m)
for m in re.findall(r'srcset="([^"]+)"',h):
    for x in m.split(','):
        x=x.strip().split(' ')[0]
        if not x.startswith('..'):os.makedirs(os.path.dirname(O+'dossier/'+x),exist_ok=True);shutil.copy(SR+'dossier/'+x,O+'dossier/'+x)
shutil.copy(SR+'dossier/dossier.css',O+'dossier/dossier.css')
for m in set(re.findall(r'"\.\./(assets/[^"]+)"',h)):
    if os.path.isfile(SR+m) and not os.path.isfile(O+m):os.makedirs(os.path.dirname(O+m),exist_ok=True);shutil.copy(SR+m,O+m)
rel=lambda d,t:re.sub(r'((?:src|href|srcset)=")(?![a-z]+:|/|#|\.\.|")\.?/?([^"]+)"',lambda m:m.group(1)+', '.join('../'+d+'/'+x.strip().removeprefix('./') for x in m.group(2).split(','))+'"',t)
SUP='<a class="ap-r" href="../" style="position:fixed;z-index:9999;left:16px;bottom:calc(max(16px,env(safe-area-inset-bottom)) + var(--bas,0px));width:52px;height:52px;border-radius:50%;justify-content:center;background:#1A1A1A;color:#F8F5F2;display:flex;align-items:center;font:600 16px/1 sans-serif;text-decoration:none;box-shadow:0 0 0 3px #F8F5F2,0 14px 26px -8px rgba(26,26,26,.6)" aria-label="Revenir au site"><svg viewBox="0 0 26 26" width="24" height="24" aria-hidden="true"><path d="M22 13H4M11 5.5L3.5 13L11 20.5" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></a>'
open(O+'dossier/index.html','w').write(rel('dossier',h).replace('</body>',SUP+'<script src="../assets/n/apercu.js" defer></script>\n</body>'))
os.makedirs(O+'espace/assets',exist_ok=True)
for f in glob.glob(SR+'espace/assets/*'):shutil.copy(f,O+'espace/assets/')
for f in('ouverture.css','ouverture.js','favicon.svg'):shutil.copy(SR+'espace/'+f,O+'espace/')
h=rel('espace',embarque('espace',open(SR+'espace/index.html').read())).replace(' crossorigin','')
open(O+'espace/index.html','w').write(h.replace('</body>','<script>try{sessionStorage.setItem("fill-demo","1")}catch(e){}</script>'+SUP.replace('left:16px;bottom:calc(max(16px,env(safe-area-inset-bottom))','left:16px;bottom:calc(max(92px,env(safe-area-inset-bottom))')+'<script src="../assets/n/apercu.js"></script>\n</body>'))
p=O+'assets/offre.js';t=open(p).read();assert '"preview": false' in t;open(p,'w').write(t.replace('"preview": false','"preview": true'))
# polices intégrées : l'artefact n'accepte que les polices en ligne
import base64
def inl(css,base):
    def f(m):
        q=os.path.normpath(os.path.join(os.path.dirname(O+base),m.group(1)));return 'url(data:font/woff2;base64,'+base64.b64encode(open(q,'rb').read()).decode()+')'
    return re.sub(r'url\(([^)]+\.woff2)\)',f,css)
CSSI=['assets/n/n.css','assets/t.css','dossier/dossier.css','espace/ouverture.css']+[os.path.relpath(x,O) for x in glob.glob(O+'espace/assets/*.css')]
for c in CSSI:
    t=open(O+c).read();t=re.sub(r'@font-face\{[^}]*-ext\.woff2[^}]*\}','',t);open(O+c,'w').write(inl(t,c))
for f in glob.glob(O+'**/*.woff2',recursive=True):os.remove(f)
fs=[os.path.relpath(f,O) for f in glob.glob(O+'**/*',recursive=True) if os.path.isfile(f)]
print(len(fs),sum(os.path.getsize(O+f) for f in fs)//1024,'Ko');open('/tmp/w/liste.json','w').write(json.dumps([{"as":f,"path":O+f} for f in sorted(fs)]))
