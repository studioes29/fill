# kit.py <dossier> : t.html -> site.html (polices réduites aux signes utiles, images en webp) ; captures avec « v »
import re,base64,sys,os,subprocess,json
d=sys.argv[1];os.chdir('/home/claude/sites/'+d);N='/home/claude/envoi/af/node_modules/'
t=open('t.html').read();conf=json.load(open('conf.json'));b=lambda p:base64.b64encode(open(p,'rb').read()).decode();os.makedirs('out',exist_ok=True)
U='U+20-7E,U+A0-FF,U+152,U+153,U+178,U+2019,U+2018,U+201C,U+201D,U+2026,U+20AC,U+2192'
def police(m):
    o='out/'+m[1]+'.woff2'
    if not os.path.exists(o): subprocess.run(['pyftsubset',N+conf['f'][m[1]],'--unicodes='+U,'--flavor=woff2','--layout-features=*','--output-file='+o],check=True)
    return 'data:font/woff2;base64,'+b(o)
t=re.sub(r'\{\{f:(\w+)\}\}',police,t);t=re.sub(r'\{\{i:([\w.-]+)\}\}',lambda m:'data:image/webp;base64,'+b('out/'+m[1]),t)
i=t.index('</head>');j=t.index('<!--SES-->');t=t[:i]+re.sub(r"(?<=[A-Za-zàâéèêîôûç])'(?=[A-Za-zàâéèêîôÉ])",'\u2019',t[i:j])+t[j:]
assert not re.search('[\u2013\u2014]',t),re.findall('.{20}[\u2013\u2014].{20}',t)
open('site.html','w').write(t);open('test.html','w').write(t.replace('<!--SES-->',open('../ses.txt').read()).replace('<!--ES-->',open('../es.txt').read()));print(len(t)//1024,'Ko')
if 'v' in sys.argv[2:]:
    from playwright.sync_api import sync_playwright
    from PIL import Image
    import io
    with sync_playwright() as p:
        br=p.chromium.launch();L=[]
        for w,h in((1440,900),(390,844)):
            c=br.new_context(viewport={'width':w,'height':h},has_touch=w<500,is_mobile=w<500);g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.goto('file://'+os.getcwd()+'/test.html');g.wait_for_timeout(1500)
            if conf.get('js'): g.evaluate(conf['js']);g.wait_for_timeout(800)
            H=g.evaluate('document.documentElement.scrollHeight');n=-(-H//h);I=Image.new('RGB',(w,H),'#fff')
            for k in range(n):
                y=min(k*h,H-h);g.evaluate(f'document.documentElement.style.scrollBehavior="auto";scrollTo(0,{y})');g.wait_for_timeout(1000 if k<1 else 1150);I.paste(Image.open(io.BytesIO(g.screenshot())),(0,y))
            print(w,H,er,'débord',g.evaluate("[document.documentElement.scrollWidth-innerWidth,[...document.querySelectorAll('body *')].filter(e=>{let r=e.getBoundingClientRect();return r.width&&(r.right>innerWidth+2)&&!e.closest('[data-ok]')}).slice(0,4).map(e=>e.className||e.tagName)]"));L.append(I)
        a,m=L;a=a.resize((1000,a.height*1000//1440),3);a.crop((0,0,1000,1900)).save('/tmp/v1.png');a.crop((0,1900,1000,a.height)).save('/tmp/v2.png') if a.height>1950 else None
        k=-(-m.height//1900);M=Image.new('RGB',(400*k,1900),'#888')
        for i in range(k):M.paste(m.crop((0,i*1900,390,min(m.height,(i+1)*1900))),(i*400,0))
        M.save('/tmp/v3.png');br.close()
