import re,cv2,numpy as np,sys,io,os,subprocess
from PIL import Image,ImageOps,ImageCms
from playwright.sync_api import sync_playwright
U='/mnt/user-data/uploads/';PF=U+'LES PETITES FOLIES 2026/Public/©Ewen Soupault-';EU=U+'CLIENTS/EUCALYPTUS 2026/Public & ambiance/_EUC';FE=U+'CLIENTS/FESTIDREUZ 2026/Public/@Studio ES_04_07_AMBIANCE-'
src2=open('/home/claude/bilan/v5/cards.py').read();src=open('tex.py').read()
CSS=re.search(r"CSS='''(.*?)'''",src2,re.S).group(1);FIT=re.search(r"FIT='''(.*?)'''",src2,re.S).group(1)
CO=re.search(r"^CO='(.*)'",src,re.M).group(1);CSS+='.lab span{font-size:calc(15.6*var(--k))!important;line-height:1.3!important;margin-top:calc(7*var(--k))!important;opacity:1!important}';MA=CO+re.search(r"^MA=CO\+'(.*)'",src,re.M).group(1)
bar=''.join(f'<i class="r" style="left:738px;width:{w}px;top:{170+i*76}px;height:46px"></i>' for i,w in enumerate((298,214,262,176,240)))
code=''.join(f'<i class="r" style="border-radius:0;left:936px;width:84px;top:{y}px;height:{h}px"></i>' for y,h in ((760,10),(776,4),(788,14),(810,4),(822,8),(838,4),(850,16),(874,6),(888,4),(900,12),(920,4),(932,8),(948,14),(970,4),(982,10)))
perf=''.join(f'<i class="n" style="left:872px;top:{y}px;width:14px;height:14px;border-radius:50%"></i>' for y in range(18,1350,34))
T=['le bar','les entrées','','la scène','les repas','le camping']
tabs=''.join((f'<i class="c0" style="left:{i*180}px;top:1160px;width:{180}px;height:190px;{"border-left:3px solid #141110" if i else ""}"></i><span class="s" style="color:#141110;font-weight:600;font-size:30px;left:{i*180}px;width:180px;text-align:center;top:1236px">{t}</span>') if t else '' for i,t in enumerate(T))
H=lambda t,b=30,l=44,w=992:f'<b class="h" data-w="{w}" style="left:{l}px;bottom:{b}px">{t}</b>'
N=lambda l,t,w,h,r:f'<i class="n" style="left:{l}px;top:{t}px;width:{w}px;height:{h}px;border-radius:{r}"></i>'
P={
'p1':dict(f=PF+'FB-38.jpg',ox=.5,oy=0,z=1,cw=616,cx=540,cy=592,enc='C8202A',t='3 jours',s='de&nbsp;festival, et&nbsp;des&nbsp;photos<br>pour toute l’année',o=H('Festival&nbsp;2027')),
'p2':dict(f=PF+'PU-4.jpg',ox=.60,oy=1,z=1.28,cw=600,cx=692,cy=560,enc='2F63E0',t='Septembre',s='la&nbsp;foule, dans le&nbsp;dossier<br>des&nbsp;partenaires',o=H('Dossier partenaires')+N(0,0,214,196,'0 0 32px 0')+'<span class="s" style="left:48px;top:60px;font-size:40px;line-height:1.2;font-weight:600">Édition<br>2027</span>'),
'p3':dict(f=EU+'0008.jpg',ox=.5,oy=.35,z=1,cw=616,cx=370,cy=592,enc='D5236F',t='Février',s='elle attend<br>les&nbsp;premiers noms',o=H('Premiers noms')+bar+N(720,540,360,150,'32px 0 0 32px')+'<span class="s" style="left:738px;top:567px;font-size:40px;line-height:1.2;font-weight:600">le 2 février<br>à 18 h</span>'),
'p4':dict(f=EU+'0221.jpg',ox=.5,oy=.3,z=1,cw=616,cx=436,cy=592,enc='E9A91F',t='Mars',s='un&nbsp;sourire,<br>sur&nbsp;la&nbsp;billetterie',o='<i class="n" style="left:879px;top:0;width:201px;height:1350px"></i>'+perf+H('Billetterie ouverte',w=800)+code+'<span class="v">Pass 3 jours</span>'),
'p5':dict(f=FE+'2.jpg',ox=0,oy=0,z=1.075,cw=560,cx=440,cy=500,enc='2E9E6B',t='Mai',s='l’équipe, pour trouver<br>de&nbsp;nouveaux bénévoles',o=H('Il manque vos bras',b=212)+tabs),
'p6':dict(f=EU+'0070.jpg',ox=.5,oy=.5,z=1,cw=590,cx=540,cy=540,enc='E8602A',t='Juillet',s='les&nbsp;portes rouvrent,<br>et&nbsp;tout recommence',o=H('studioes.fr',b=26)+N(0,1034,592,82,'0 28px 28px 0')+'<span class="s" style="left:48px;top:1051px;font-size:40px;font-weight:600">Un festival à photographier&nbsp;?</span>'),
}
TY='''<meta charset=utf-8><style>@font-face{font-family:B;font-weight:200 800;src:url(br.woff2)}@font-face{font-family:I;font-weight:100 900;src:url(it.woff2)}*{box-sizing:border-box}body{margin:0;background:transparent;width:1080px;height:1350px;position:relative;overflow:hidden;color:#EFE4D3}
.h{position:absolute;font:800 100px/1 B;letter-spacing:-.028em;white-space:nowrap}.s{position:absolute;font:400 34px/1.2 I;letter-spacing:-.01em;white-space:nowrap}.r,.c0{position:absolute;background:#EFE4D3}.r{border-radius:7px}.n{position:absolute;background:#141110}.v{position:absolute;left:978px;top:380px;font:800 78px/1 B;letter-spacing:-.03em;white-space:nowrap;transform:translate(-50%,-50%) rotate(-90deg)}</style>'''
def go(k,g_b):
    q=P[k];im=Image.open(q['f']);p=im.info.get('icc_profile');im=ImageOps.exif_transpose(im).convert('RGB')
    if p: im=ImageCms.profileToProfile(im,ImageCms.ImageCmsProfile(io.BytesIO(p)),ImageCms.createProfile('sRGB'))
    W,Hh=im.size;w=min(W,Hh/1.25)/q['z'];h=w*1.25;x=q['ox']*(W-w);y=q['oy']*(Hh-h)
    if 'x' in q:x=q['x']
    im.crop((round(x),round(y),round(x+w),round(y+h))).resize((2160,2700),Image.LANCZOS).save('cadre.png')
    cw,cx,cy=q['cw'],q['cx'],q['cy'];ch=cw*489/313;f=(cx-cw/2,cy-ch/2);i=5*cw/313
    open('c.html','w').write(f'<!doctype html><meta charset=utf-8><style>{CSS}</style><div class="c rare" style="--w:{cw}"><div class="in"><div class="w"><img src="cadre.png" style="position:absolute;width:1080px;height:1350px;max-width:none;left:{-(f[0]+i)}px;top:{-(f[1]+i)}px;object-fit:fill"></div><div class="lab" style="--t:{46*616/cw if len(q["t"])<8 else 41}"><b>{q["t"]}</b><span>{q["s"]}</span></div></div></div>{FIT}')
    open('ty.html','w').write(TY+q['o']+'<script>document.fonts.ready.then(()=>{document.querySelectorAll(".h").forEach(b=>b.style.fontSize=100*b.dataset.w/b.offsetWidth+"px");document.body.dataset.ok=1})</script>')
    g=g_b.new_page(device_scale_factor=2,viewport={'width':cw,'height':round(ch)});g.goto('file:///home/claude/dk/c.html');g.wait_for_selector('body[data-ok]');g.wait_for_timeout(500)
    r=lambda:cv2.imdecode(np.frombuffer(g.screenshot(omit_background=True),np.uint8),-1).astype(np.float32)
    g.add_style_tag(content=CO);g.wait_for_timeout(80);c=r();g.add_style_tag(content=MA);g.wait_for_timeout(80);m=r();g.close()
    g=g_b.new_page(device_scale_factor=2,viewport={'width':1080,'height':1350});g.goto('file:///home/claude/dk/ty.html');g.wait_for_selector('body[data-ok]');g.wait_for_timeout(200);ty=r();g.close()
    a=c[...,3:]/255;os.makedirs('t7',exist_ok=True);cv2.imwrite('t7/h10.png',(c[...,:3]*a+np.array((19,20,23))*(1-a)).astype(np.uint8));cv2.imwrite('t7/h10_m.png',(m[...,:3]*a+np.array([0,0,255.])*(1-a)).astype(np.uint8))
    sys.argv=['impr.py','9','p'];exec(open('impr.py').read(),{});d=cv2.imread('impr.png',0).astype(np.float32)/255
    hx=lambda s:np.array([int(s[j:j+2],16) for j in(4,2,0)],np.float32)
    o=hx('141110')*(1-d[...,None])+hx(q['enc'])*d[...,None];al=ty[...,3:]/255;o=o*(1-al)+ty[...,:3]*al
    cv2.imwrite('impr_c.png',o.astype(np.uint8));cv2.imwrite('impr.png',(np.maximum(d*(1-al[...,0]),(ty[...,:3].mean(2)>120)*al[...,0])*255).astype(np.uint8))
    e=dict(os.environ,CW=str(cw/100),CX=str(cx),CY=str(cy),VER='.12',Z='.3');subprocess.run([sys.executable,'sc2.py',k],env=e,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    sys.path.insert(0,'/home/claude/bilan/v6');from post import dev
    cv2.imwrite(f'pub/{k}.jpg',dev(k+'.exr',3),[1,95])
if __name__=='__main__':
    ks=sys.argv[1:] or list(P)
    with sync_playwright() as p:
        b=p.chromium.launch()
        for k in ks: go(k,b);print(k,flush=True)
