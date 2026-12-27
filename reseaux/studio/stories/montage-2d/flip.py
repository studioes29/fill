# la carte du metier, posee sur la table, se retourne : son dos est la premiere scene. python3 flip.py <metier> <texture recto>
import sys,asyncio
NOM=sys.argv[1];REC=sys.argv[2];HTML=sys.argv[3] if len(sys.argv)>3 else 's.html';sys.argv=['x']
exec(open('/home/claude/r4/sc6.py').read().split("if __name__=='__main__'")[0].split("# ---------- cartes animees")[0].split("for f in sorted(os.listdir(HD+'t')):")[0])
from playwright.async_api import async_playwright
os.makedirs(f'a/cx/{NOM}',exist_ok=True)
async def dos():
    async with async_playwright() as pw:
        b=await pw.chromium.launch();p=await b.new_page(viewport={'width':1230,'height':1920});await p.goto('file:///home/claude/m2/'+HTML);await p.evaluate('Promise.all([document.fonts.ready,...[...document.images].map(i=>i.decode().catch(()=>0))])');await p.wait_for_timeout(300)
        t=await p.evaluate('TT[1]+.001');await p.evaluate(f'R_({t})');await p.evaluate("""()=>{C.style.width='1230px';for(let i=0;i<sc.length;i++)if(i!=1)sc[i].style.display='none';band.style.display='none';const s=sc[1];s.style.overflow='visible';s.style.left='75px';s.style.right='75px';s.style.transform=(s.style.transform||'').replace('scale(','scale(0.9778) scale(');for(const e of s.querySelectorAll(':scope>.fd,:scope>.gr')){e.style.left='-90px';e.style.right='-90px'}}""")
        g=cv2.imdecode(np.frombuffer(await p.screenshot(),np.uint8),1);await p.goto('about:blank');await b.close();return g
async def vif():
    async with async_playwright() as pw:
        b=await pw.chromium.launch();p=await b.new_page(viewport={'width':1080,'height':1920});await p.goto('file:///home/claude/m2/'+HTML);await p.evaluate('Promise.all([document.fonts.ready,...[...document.images].map(i=>i.decode().catch(()=>0))])');await p.wait_for_timeout(300);await p.evaluate('R_(TT[1]+.001)');g=cv2.imdecode(np.frombuffer(await p.screenshot(),np.uint8),1);await b.close();return g
D0=asyncio.run(dos());V0=asyncio.run(vif());cv2.imwrite('dos.jpg',D0)
ID={};st('r',cv2.imread(REC));st('v',cv2.resize(D0,(1280,2000),interpolation=cv2.INTER_AREA))
CX=6.4;CY=10.;E=.06;DUR=1.71;LAV=NOM=='fill';BORD=lin('#B9A6F5') if LAV else NOIR
def scene(t):
    a=S5(ph(t,.36,.80));z=.1-E+math.sin(math.pi*a)*CX*.52;ant=0
    R=rot(rz=-1.6*(1-a)+.0*a+1.2*math.sin(math.pi*a),rx=5*math.sin(math.pi*a),ry=180*a)
    b=box((.12*math.sin(math.pi*a),0,z),CX,CY,E,'r','v',R=R,r=CX*.066,tr=BORD,gl=1.-.55*a,foil=0 if LAV else .35*(1-a),gr=.16*(1-a));return np.stack([b]).astype(np.float32)
def videos(t):pass
def cam(t):
    k=S5(ph(t,.88,.68));w=(8.7-.25*t)*(1-k)+5.5*k;w=math.exp(math.log(8.7-.25*t)*(1-k)+math.log(5.5)*k)*(1+.17*math.sin(math.pi*S5(ph(t,.36,.86))));return [0,-.05*(1-k),w,5*(1-k),-3*(1-k),-.9*(1-k)]
FOC=1.62;S0=open('/home/claude/r3/sc2.py').read();exec(S0[S0.index("def camera("):S0.index("if __name__")])
def lum(q):
    x,y,w,p,l,r=q;li=np.zeros(28,np.float32);li[0:3]=(-12,15,21);li[3:6]=(2.6,1.9,0);li[6:9]=(-.9,1.6,1.6);li[9:12]=np.array([1.00,.965,.91])*1.13;li[12:15]=np.array([.86,.91,1.0])*.42;li[15:18]=(0,0,16);li[18]=.8;li[19]=.0;li[20:22]=(1.5,-1.);li[22:25]=(-2,17,8);li[25]=1.2;return li
TAB=np.array(lin('#E3DACA'),np.float32);W,H=1080,1920
for i in range(51):
    t=i/30;im=dev(rendu(t,W,H,30 if .4<t<1.5 else 14),i);k=cl((i-46)/4)
    if k>0:im=cv2.addWeighted(im,1-k,V0,k,0)
    cv2.imwrite(f'a/cx/{NOM}/{i:03d}.jpg',im,[1,95])
cv2.imwrite(f'a/cx/{NOM}/051.jpg',V0,[1,95])
