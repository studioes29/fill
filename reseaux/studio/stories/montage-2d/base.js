const $=(p,h)=>{const d=document.createElement('div');d.innerHTML=h.trim();const e=d.firstElementChild;p.appendChild(e);return e},C=document.getElementById('cadre');
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ph=(t,a,d)=>cl((t-a)/d),out=(x,k=4)=>1-Math.pow(1-cl(x),k),io=x=>{x=cl(x);return x<.5?16*x**5:1-Math.pow(-2*x+2,5)/2},sm=x=>{x=cl(x);return x*x*(3-2*x)},ie=x=>{x=cl(x);return x*x*x};
const back=(x,s=1.9)=>{x=cl(x);return 1+(s+1)*Math.pow(x-1,3)+s*Math.pow(x-1,2)},mix=(a,b,x)=>a+(b-a)*x,sp=(u,k=7,f=2.6)=>u>0?Math.exp(-k*u)*Math.sin(6.283*f*u):0;
const css=(e,o)=>{for(const k in o)e.style[k]=o[k]},AFF=(e,v)=>e.style.display=v?'block':'none',TX3=(e,x,y,r=0,s=1)=>e.style.transform=`translate(${x}px,${y}px) rotate(${r}deg) scale(${s})`;
const BI=[];// toutes les images de sequence, a decoder avant de filmer
const seq=(d,n,ext='jpg')=>{const L=[];for(let i=0;i<n;i++){const im=new Image;im.src=`${d}/${String(i).padStart(3,'0')}.${ext}`;L.push(im);BI.push(im)}return L};
const HB=396,NOIR='#15120f';
const mkb=p=>[$(p,`<svg width=1080 height=${HB} style="left:0;bottom:0"><path d="M0 ${HB}V0H922a56 56 0 0 1 56 56V${HB-56}a56 56 0 0 0 56 56H1080z" fill="#15120f"/></svg>`),$(p,`<div class="tx a" style="bottom:${HB-172}px"></div>`),$(p,`<div class="tx b" style="bottom:${HB-318}px"></div>`)];
/* pose d'un objet : il arrive en glissant et se cale */
const pose=(e,a,d,x,y,r,x0,y0,k=1)=>{const q=out(ph(a,d,.42),3.5);AFF(e,a>d||d<-1);e.style.transform=`translate(${x+x0*(1-q)}px,${y+y0*(1-q)}px) rotate(${r+15*(1-q)*(x0>0?1:-1)+sp(a-d-.3,9,2.4)*1.2}deg) scale(${k*(1+.2*(1-q))})`};
const story=(O)=>{const {T,TX,push,sc:SC,fin,fond='#EAE5DA',ordre}=O,N=TX.length;
 const sc=[];for(let i=0;i<=N;i++)sc.push($(C,`<div class=sc id=s${i}></div>`));window.sc=sc;const X={};for(let i=1;i<N;i++)if(i!=2)X[i]=SC[i].b(sc[i])||{};
 const lg=$(sc[2],O.logo||'<img src=a/mono.png style="left:240px;top:430px;width:600px">');
 /* derniere scene : l'ecran redevient une carte parmi les autres */
 const s9=sc[N];$(s9,`<div class=fd style="background:${fond}"></div>`);$(s9,'<div class=gr style="opacity:.35"></div>');
 const cx=(ordre||[1,2,3,4,5,6,7,8,9,10,11,12]),PO=[[-1,0],[1,0],[-1,-1],[1,1],[0,-1],[0,1],[1,-1],[-1,1],[-2,0],[2,0],[-2,-1],[2,1]];
 const CX=cx.map((n,i)=>[$(s9,`<div class=carte style="left:0;top:0;width:470px;height:734px;border-radius:32px"><img src=${typeof n=='string'?n:'a/c'+n+'.jpg'} style="width:470px;height:734px;object-fit:cover"></div>`),...PO[i]]);
 const cen=$(s9,`<div class=carte style="left:0;top:0;width:1080px;height:1920px;border-radius:0;transform-origin:50% 50%;box-shadow:0 4px 8px rgba(40,30,20,.3),24px 46px 70px rgba(60,45,30,.36)"></div>`);const XF=fin.b(cen)||{};
 const band=$(C,'<div id=band></div>'),bp=$(band,'<div class=p></div>');window.band=band;const [sv,ta,tb]=mkb(band);
 const TT_=TX.map(([a,b],j)=>[j+1,$(ta,`<div>${a}</div>`),$(tb,`<div>${b}</div>`)]);
 const c9=mkb(cen);$(c9[1],`<div>${TX[N-1][0]}</div>`);$(c9[2],`<div>${TX[N-1][1]}</div>`);c9.forEach(e=>e.style.visibility='hidden');
 const s0=sc[0];C.appendChild(s0);const CI=window.SANSCARTE?[]:seq('a/cx/'+O.nom,52);const c0=$(s0,'<canvas width=1080 height=1920></canvas>');
 const coupe=new Set(O.coupe||[]);
 window.R_=t=>{const u=i=>t-T[i];
  sc.forEach((s,i)=>AFF(s,i==0?t<T[1]:t>=T[i]-(i==1||i==N||coupe.has(i)?0:.34)&&t<T[i+1]+.02));
  for(let i=1;i<N;i++){sc[i].style.zIndex=i;sc[i].style.transform='none'}
  for(let i=4;i<N;i++){if(coupe.has(i))continue;const d=push[i],e=io(ph(t,T[i]-.30,.46));if(t<T[i]+.3)sc[i].style.transform=`translate(${d[0]*1080*(1-e)}px,${d[1]*1920*(1-e)}px)`;if(t>T[i]-.31&&t<T[i]+.2)sc[i-1].style.transform=`translate(${-d[0]*(O.plein?1080:380)*e}px,${-d[1]*(O.plein?1920:620)*e}px)`}
  s9.style.zIndex=N;band.style.zIndex=20;s0.style.zIndex=30;
  if(t<T[1]&&CI.length)c0.getContext('2d').drawImage(CI[Math.min(50,Math.round(t*30-.001))],0,0);
  for(let i=1;i<N;i++)if(i!=2&&u(i)>-.4&&t<T[i+1]+.3)SC[i].d(u(i),X[i],t);
  const m=io(ph(t,T[2]-.30,.50)),d=io(ph(t,T[3]-.24,.50)),av=out(ph(t,T[1]+.05,.55),4);const h=t<T[3]-.24?mix(HB,1990,m):mix(1990,HB,d);const vis=t>T[2]-.31&&t<T[3]+.27;bp.style.height=(vis?h:0)+'px';bp.style.bottom='0px';sv.style.transform=`translateY(${(1-av)*HB}px)`;ta.style.transform=tb.style.transform=`translateY(${(1-av)*HB}px)`;
  AFF(sc[2],t>T[2]+.1&&t<T[3]-.05);sc[2].style.zIndex=21;lg.style.clipPath=`inset(${50*(1-io(ph(t,T[2]+.06,.42)))}% 0)`;lg.style.transform=`scale(${1.06-.06*out(ph(t,T[2]+.06,.9))})`;lg.style.opacity=1-ph(t,T[3]-.16,.10);ta.style.zIndex=tb.style.zIndex=5;
  AFF(band,t<T[N]+.6);
  TT_.forEach(([i,a,b])=>{const A=T[i]+(i==1?.18:i==2?-.02:.02),Z=(i<N?T[i+1]:99)-.16;const on=t>A-.02&&t<Z+.3;[[a,0,118],[b,.06,130]].forEach(([e,d,h])=>{AFF(e,on);const q=out(ph(t,A+d,.42),4),z=ie(ph(t,Z+d*.5,.22));e.style.transform=`translateY(${(1-q)*h*1.05-z*h*1.05}px)`})});
  if(u(N)>-.1){const a=u(N),z=io(ph(a,1.15,1.1)),lent=ph(a,2.0,2.0),s=mix(1,.545,z)-.012*lent,h=mix(1920,1740,z);
   css(cen,{height:h+'px',borderRadius:mix(0,70,cl(z*6))+'px'});cen.style.transform=`translate(0,${(1920-h)/2-mix(0,30,z)}px) scale(${s}) rotate(${-1.2*z}deg)`;fin.d(a,XF,z,h);
   c9.forEach(e=>e.style.visibility=a>.6?'visible':'hidden');
   CX.forEach(([e,x,y],i)=>{const q=out(ph(a,1.22+.035*(Math.abs(x)+Math.abs(y))*2,.75),3.4);const X=540-235+x*mix(1500,560,q),Y0=960-367-30+y*mix(2300,(y&&x==0)?870:780,q)+(x%2?(x>0?-150:150):0);e.style.transform=`translate(${X}px,${Y0}px) rotate(${[2.2,-1.8,-1.4,1.6,1.2,-1.1,1.9,-2,1,1,1,1][i]}deg) scale(${.98-.012*lent})`})}
 };window.DUR=T[N+1];window.TT=T};
/* telephone, avec un ecran en canvas alimente par une sequence */
const tel=(p,x,y,s=1)=>{const e=$(p,`<div class=tel style="left:${x}px;top:${y}px;transform-origin:50% 40%"><div class=ec></div><div class=ile style="top:46px"></div></div>`);return e};
const ecran=(p,w,h,st='')=>{const c=$(p,`<canvas width=${w} height=${h} style="${st}"></canvas>`),g=c.getContext('2d');let der=-1;c.va=(L,k)=>{k=Math.round(cl(k,0,L.length-1));if(der!==L[k]){der=L[k];g.drawImage(L[k],0,0,w,h)}};return c};
/* appui : liste de [t, x, y] dans l'ecran */
const appui=(e,a,L)=>{let v=0;for(const [t,x,y] of L){const q=ph(a,t-.16,.16),z=ph(a,t+.1,.2);if(a>t-.16&&a<t+.3){v=1;e.style.opacity=q*(1-z);e.style.transform=`translate(${x}px,${y}px) scale(${1.5-.7*out(q)+.35*z})`}}AFF(e,v)};
/* une vraie corde, dessinee brin par brin le long d'un trace */
const trace=(d,pas=13)=>{const p=document.createElementNS('http://www.w3.org/2000/svg','path');p.setAttribute('d',d);const L=p.getTotalLength(),n=Math.round(L/pas),P=[];for(let i=0;i<=n;i++){const q=p.getPointAtLength(L*i/n);P.push([q.x,q.y])}return P};
const LAV=['#B8A4FF','#DCD2FF','#7F68CF'],COR=['#FF8A6B','#FFC0AC','#C8543A'];
const corde=(g,P,k0,k1,w,c,ox=0,oy=0)=>{const a=Math.max(0,Math.floor(P.length*k0)),b=Math.min(P.length-1,Math.floor((P.length-1)*k1));if(b-a<2)return;
 g.save();g.translate(ox,oy);g.save();g.filter='blur(9px)';g.globalAlpha=.30;g.strokeStyle='#3a2a20';g.lineWidth=w*.86;g.lineCap='round';g.beginPath();for(let i=a;i<=b;i++)g.lineTo(P[i][0]+9,P[i][1]+17);g.stroke();g.restore();
 for(let i=a;i<=b;i++){const p=P[Math.max(0,i-1)],q=P[Math.min(P.length-1,i+1)],t=Math.atan2(q[1]-p[1],q[0]-p[0]);g.save();g.translate(P[i][0],P[i][1]);g.rotate(t+.72);g.fillStyle=c[2];g.beginPath();g.ellipse(0,0,w*.66,w*.27,0,0,7);g.fill();g.fillStyle=c[0];g.beginPath();g.ellipse(-w*.02,-w*.035,w*.61,w*.205,0,0,7);g.fill();g.rotate(-t-.72);const lx=-.42,ly=-.6;g.rotate(t+.72);g.globalAlpha=.75;g.fillStyle=c[1];g.beginPath();g.ellipse(-w*.10,-w*.09,w*.34,w*.07,0,0,7);g.fill();g.restore()}
 g.restore()};
