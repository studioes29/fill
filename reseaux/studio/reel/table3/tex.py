import cv2,numpy as np,os
from playwright.sync_api import sync_playwright
P='/home/claude/repos/site/projets/';SP='/home/claude/repos/site/p/';UP='/mnt/user-data/uploads/CLIENTS/';raw=open('/home/claude/reel/raw.txt').read().split('\n')
def rd(f):return cv2.imdecode(np.fromfile(f,np.uint8),1)
def cr(im,w,h,cx=.5,cy=.5):
    H,W=im.shape[:2];k=max(w/W,h/H);im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC);H,W=im.shape[:2];x=int(np.clip(cx*W-w/2,0,W-w));y=int(np.clip(cy*H-h/2,0,H-h));return im[y:y+h,x:x+w]
def sv(n,im,q=95):cv2.imwrite(f't/{n}.jpg',im,[1,q])
# --- cartes photo : filet noir, image arrondie
def carte(im,w,ratio=1.5,b=.028,fond=(19,20,23)):
    h=int(w*ratio);g=np.full((h,w,3),fond,np.uint8);m=int(w*b);iw,ih=w-2*m,h-2*m;c=cr(im,iw,ih,.5,.42);r=int(w*.055);k=np.zeros((ih,iw),np.uint8);cv2.rectangle(k,(r,0),(iw-r-1,ih-1),255,-1);cv2.rectangle(k,(0,r),(iw-1,ih-r-1),255,-1)
    for a in((r,r),(iw-r-1,r),(r,ih-r-1),(iw-r-1,ih-r-1)):cv2.circle(k,a,r,255,-1,cv2.LINE_AA)
    k=k[...,None]/255.;g[m:m+ih,m:m+iw]=(c*k+g[m:m+ih,m:m+iw]*(1-k)).astype(np.uint8);return g
R=lambda i:rd(UP+raw[i]);S_=lambda n:rd(SP+n+'.jpg')
GR=[29,16,20,5,35]                       # plein cadre
for k,i in enumerate(GR):sv(f'g{k}',carte(R(i),1500))
PT=[33,27,4,2,1,12,14,17,21,24,26,36,37,18]
for k,i in enumerate(PT):sv(f'a{k}',carte(R(i),520))
for k,n in enumerate(['axel-bauer-2','franglish-1','gael-faye-1','helena-1','starfish-3','fatal-bazooka-1','perceval-1']):
    f=SP+n+'.jpg'
    if os.path.exists(f):sv(f'a{14+k}',carte(rd(f),520))
    else:print('manque',n)
# --- pages a plat
def rect(p,x0,y0,x1,y1,n,w=None):
    im=rd(P+p+'/img/planche.webp')[y0:y1,x0:x1]
    if w:im=cv2.resize(im,(w,int(w*im.shape[0]/im.shape[1])),interpolation=cv2.INTER_CUBIC)
    sv(n,im)
rect('atrium',270,122,1056,1224,'b_atrium');rect('mjc-la-marelle',138,140,474,610,'b_marelle',800)
rect('la-soute',962,156,1288,614,'b_c0',900);rect('la-soute',1394,156,1720,614,'b_c1',900)
for i,(x,y,x2,y2) in enumerate([(1826,156,2150,614),(2154,156,2478,614),(962,724,1287,1186),(1292,724,1616,1186),(1832,722,2152,1186),(2160,722,2484,1186)]):rect('la-soute',x,y,x2,y2,f'b_p{i}',900)
rect('la-soute',122,160,852,1186,'aff')
s=rd(P+'fill/img/supports.webp');sv('fete',cv2.resize(s[66:836,190:732],None,fx=1.6,fy=1.6,interpolation=cv2.INTER_CUBIC))
# --- chiffres nacres
def chiffre(c,w=860,h=1380):
    g=np.zeros((h,w,3),np.float32)+np.array([20,17,17],np.float32);PT={'2':[(0,0),(1,0),(1,.5),(0,.5),(0,1),(1,1)],'0':[(0,0),(1,0),(1,1),(0,1),(0,0)],'6':[(1,0),(0,0),(0,1),(1,1),(1,.5),(0,.5)],'7':[(0,0),(1,0),(1,1)]}[c]
    e=.27*w;x0,x1,y0,y1=w*.12+e/2,w*.88-e/2,h*.085+e/2,h*.915-e/2;Q=np.array([(x0+(x1-x0)*a,y0+(y1-y0)*b) for a,b in PT]);n=len(Q);D=np.diff(Q,axis=0);D/=np.linalg.norm(D,axis=1)[:,None];Nn=np.stack([-D[:,1],D[:,0]],1);fer=c=='0';A=np.zeros((h*2,w*2,3),np.float32);M=np.zeros((h*2,w*2),np.float32)
    N=11
    for i in range(N):
        d=(i/(N-1)-.5)*(e-e/N*.5);L=[]
        for k in range(n):
            if fer:a=Nn[(k-1)%(n-1)];b=Nn[k%(n-1)]
            else:a=Nn[max(0,k-1)];b=Nn[min(n-2,k)]
            o=a+b if abs(a@b)<.5 else a
            t=0
            if not fer and k==0:t=-D[0]*0
            L.append(Q[k]+o*d)
        if not fer:
            L[0]=L[0]-D[0]*e/2;L[-1]=L[-1]+D[-1]*e/2*(-1 if c=='6' else 1)
        for k in range(n-1):
            p,q=L[k]*2,L[k+1]*2;v=D[k];hor=abs(v[0])>.5
            u=np.array([232,214,246],np.float32) if hor else np.array([246,206,196],np.float32)      # BGR : nacre chaude ou lavande
            f=.62+.38*np.cos(i*.9+k*1.3+(0 if hor else 1.6));col=u*(.55+.5*f)*np.array([1-.12*f,1-.04*f,.94+.10*f])
            t=np.zeros((h*2,w*2),np.uint8);cv2.line(t,tuple(int(z) for z in p),tuple(int(z) for z in q),255,max(2,int(e*2/N*.78)));k_=t[...,None]/255.;A=A*(1-k_)+col*k_;M=np.maximum(M,t/255.)
    A=cv2.resize(A,(w,h),interpolation=cv2.INTER_AREA);M=cv2.resize(M,(w,h),interpolation=cv2.INTER_AREA)[...,None];return np.clip(g*(1-M)+A*1.12,0,255).astype(np.uint8)
for c in '2067':sv('n'+c,chiffre(c))
# --- tapis et textes
T={'photo':('29','artistes<br>photographiés','#171413','#F3E9DA'),'saisons':('3','saisons culturelles<br>conçues','#EE6A55','#171413'),'sites':('9','sites internet<br>livrés','#1B1F63','#F3E9DA'),'outils':('3','outils<br>conçus','#F5C945','#171413'),'graph':('8','projets<br>graphiques','#0E6E78','#F3E9DA'),'fill':('Fill','notre service de<br>communication<br>est lancé','#B9A6F5','#171413')}
W,H=1200,1920;k=W/7.5
CH='/home/claude/bilan/v5/br.woff2'
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':W,'height':H})
    FF=f"@font-face{{font-family:B;font-weight:200 800;src:url(file://{CH})}}body{{margin:0}}"
    for n,(a,l,bg,fg) in T.items():
        fs=3.55 if a!='Fill' else 2.9
        open('m.html','w').write(f"<meta charset=utf-8><style>{FF}body{{background:{bg};color:{fg};width:{W}px;height:{H}px}}b{{position:absolute;left:{.42*k}px;top:{(.42 if a!='Fill' else .55)*k}px;font:800 {fs*k}px/.74 B;letter-spacing:-.075em}}p{{position:absolute;margin:0;left:{.55*k}px;top:{3.42*k}px;font:700 {.82*k}px/1 B;letter-spacing:-.045em}}</style><b{' style="letter-spacing:-.045em"' if a=='Fill' else ''}>{a}</b><p>{l}</p>")
        pg.goto('file:///home/claude/r3/m.html');pg.wait_for_timeout(250);pg.screenshot(path=f't/m_{n}.png')
    # bandeau : titre pose sur la table, et carte de voeux
    open('m.html','w').write(f"<meta charset=utf-8><style>{FF}body{{background:#171413;color:#F3E9DA;width:1600px;height:420px;display:flex;align-items:center;justify-content:center}}p{{margin:0;font:800 170px/1 B;letter-spacing:-.05em}}</style><p>Meilleurs vœux</p>");pg.set_viewport_size({'width':1600,'height':420});pg.goto('file:///home/claude/r3/m.html');pg.wait_for_timeout(250);pg.screenshot(path='t/voeux.png')
    open('m.html','w').write(f"<meta charset=utf-8><style>{FF}body{{background:#171413;color:#F3E9DA;width:1600px;height:420px;display:flex;align-items:center;justify-content:center}}p{{margin:0;font:800 170px/1 B;letter-spacing:-.05em}}</style><p>Le bilan du studio</p>");pg.goto('file:///home/claude/r3/m.html');pg.wait_for_timeout(250);pg.screenshot(path='t/bilan.png')
    for i,c in enumerate(['#EE6A55','#F5C945','#B9A6F5','#171413','#F3E9DA','#1B1F63','#F29AB2','#3FA796']):
        open('m.html','w').write(f"<meta charset=utf-8><style>{FF}body{{background:{c};width:480px;height:1440px}}div{{position:absolute;left:0;right:0;top:0;height:420px;background:#FBF7F0;color:#171413}}b{{position:absolute;left:34px;top:22px;font:800 330px/1.1 B;letter-spacing:-.06em}}</style><div><b>{i+1}</b></div>");pg.set_viewport_size({'width':480,'height':1440});pg.goto('file:///home/claude/r3/m.html');pg.wait_for_timeout(200);pg.screenshot(path=f't/nu{i}.png')
    b.close()
sv('fa',rd(P+'fill/img/d-accueil.webp'));print(rd(P+'fill/img/d-accueil.webp').shape)
