from playwright.sync_api import sync_playwright
import subprocess,time
s=subprocess.Popen(['python3','-m','http.server','8150','-d','/home/claude/gen'],stdout=-3,stderr=-3);time.sleep(.8)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':1200});pg.goto('http://localhost:8150/essai.html')
    for n,W,H,inc in(('m',780,880,0),('d',1600,900,1)):
        pg.evaluate("""async([W,H,big])=>{await document.fonts.load('80px Shrik');document.body.innerHTML='';document.body.style='margin:0;background:none';const c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d');document.body.append(c);const P=pl(PAP,'#D3302B','#F4B72F','#1C4F43'),cl=melange(P.f,P.a,.46);g.fillStyle=P.f;g.fillRect(0,0,W,H);const k=78;for(let i=0;i*k<W;i+=2){g.fillStyle=cl;g.fillRect(i*k,0,k,H)}for(let j=0;j*k<H;j+=2)for(let i=0;i*k<W;i++){g.fillStyle=i%2?cl:P.a;g.fillRect(i*k,j*k,k+.5,k)}
        const cx=big?W*.68:W/2,cy=big?H*.52:H*.56,R=big?W*.225:W*.41;rond(g,cx,cy,R,P.f);g.strokeStyle=P.b;g.lineWidth=11;g.beginPath();g.arc(cx,cy,R*.92,0,TAU);g.stroke();
        /* une galette pliée, un œuf */ g.save();g.translate(cx,cy);g.rotate(-.12);const q=R*.62;g.fillStyle='#8A4B22';g.beginPath();g.roundRect(-q,-q,2*q,2*q,q*.16);g.fill();g.fillStyle='#A9622F';for(const[a,b,r]of[[-.7,-.62,.09],[.6,-.7,.07],[-.75,.5,.08],[.72,.6,.1],[.1,-.8,.05],[-.2,.8,.06],[.82,-.05,.05],[-.84,0,.05]])rond(g,a*q,b*q,r*q,'#C07A3E');g.fillStyle=P.f;g.beginPath();for(let i=0;i<=40;i++){const a=i/40*TAU,r=q*(.60+.05*Math.sin(a*3+1)+.04*Math.cos(a*5));g.lineTo(Math.cos(a)*r,Math.sin(a)*r)}g.fill();rond(g,q*.06,-q*.04,q*.25,P.b);g.restore();
        poly(g,[],P.c);for(const a of[-.5,.1,.7]){g.save();g.translate(cx+R*.62,cy+R*.62);g.rotate(a);g.fillStyle=P.c;g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(-R*.09,-R*.18,0,-R*.36);g.quadraticCurveTo(R*.09,-R*.18,0,0);g.fill();g.restore()}}""",[W,H,inc])
        pg.locator('canvas').screenshot(path=f'{n}.png')
    b.close()
s.kill()
