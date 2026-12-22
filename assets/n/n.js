/* Fill : un seul fil, du premier écran au dernier. Chaque bloc ne s'active que si la page le contient. */
(()=>{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)],H=document.documentElement,B=document.body;
const calme=matchMedia('(prefers-reduced-motion: reduce)').matches;
H.classList.add('js');if(calme)H.classList.add('fixe');
const D=JSON.parse($('#dn')?.textContent||'{"p":{},"b":{}}'),IMG=H.dataset.i||'assets/n/i/',S='http://www.w3.org/2000/svg';
const cl=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),seg=(p,a,b)=>cl((p-a)/(b-a)),mix=(a,b,t)=>a+(b-a)*t;
const out=t=>1-Math.pow(1-t,3),io=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
let vw=innerWidth,vh=innerHeight,cible=H.dataset.fixe||'c';
const visible=(el,m='0px')=>{const o={v:false};new IntersectionObserver(e=>{o.v=e[e.length-1].isIntersecting;if(o.v&&o.r)o.r()},{rootMargin:m}).observe(el);return o};

/* ---------------------------------------------------------------- le fil
   Le même trait que les deux « l » du logo : plat, à bouts ronds, avec l'épaisseur vivante d'un tracé à la main.
   Il passe derrière les feuilles et ne ressort que le temps d'un point de couture. */
const dpr=Math.min(2,devicePixelRatio||1),COUL={c:[184,164,255],e:[255,138,107],n:[26,26,26]},fils={t:1,de:'c',a:'c',maj:[]};
const teinte=f=>{if(f)return`rgb(${COUL[f]})`;const a=COUL[fils.de],b=COUL[fils.a];return`rgb(${a.map((v,i)=>Math.round(mix(v,b[i],fils.t)))})`};
const main=s=>1+.13*(.55*Math.sin(s*.019+1.3)+.3*Math.sin(s*.043+.4)+.15*Math.sin(s*.101));
/* X, Y : points rapprochés ; A, B : premier et dernier ; off : glissement du fil ; ox, oy : coin de la toile */
function trace2d(g,X,Y,A,B,off,D,ox,oy,fixe){if(B-A<2)return;g.setTransform(dpr,0,0,dpr,-ox*dpr,-oy*dpr);const n=B-A+1,L=new Float32Array(n*2),R=new Float32Array(n*2);let s=-off;
  for(let i=A;i<=B;i++){const p=Math.max(A,i-1),q=Math.min(B,i+1),dx=X[q]-X[p],dy=Y[q]-Y[p],l=Math.hypot(dx,dy)||1,w=D/2*main(s),k=(i-A)*2;L[k]=X[i]-dy/l*w;L[k+1]=Y[i]+dx/l*w;R[k]=X[i]+dy/l*w;R[k+1]=Y[i]-dx/l*w;if(i<B)s+=Math.hypot(X[i+1]-X[i],Y[i+1]-Y[i])}
  g.fillStyle=teinte(fixe);g.beginPath();g.moveTo(L[0],L[1]);for(let i=2;i<n*2;i+=2)g.lineTo(L[i],L[i+1]);for(let i=n*2-2;i>=0;i-=2)g.lineTo(R[i],R[i+1]);g.closePath();g.fill();
  for(const i of[A,B]){g.beginPath();g.arc(X[i],Y[i],D/2*main(i===A?-off:s),0,7);g.fill()}}
/* un croisement : le brin du dessus garde un liseré de vide de chaque côté */
function croise(g,X,Y,i,m,off,D,ox,oy,fixe){const a=i-m,b=i+m;g.setTransform(dpr,0,0,dpr,-ox*dpr,-oy*dpr);g.globalCompositeOperation='destination-out';g.lineCap='butt';g.lineJoin='round';g.lineWidth=D*1.95;g.beginPath();for(let k=a;k<=b;k++)k===a?g.moveTo(X[k],Y[k]):g.lineTo(X[k],Y[k]);g.stroke();g.globalCompositeOperation='source-over';trace2d(g,X,Y,a-3,b+3,off,D,ox,oy,fixe)}
const toile=(c,w,h)=>{const W=Math.round(w*dpr),Hh=Math.round(h*dpr);if(c.width!==W||c.height!==Hh){c.width=W;c.height=Hh;c.style.width=w+'px';c.style.height=h+'px'}const g=c.getContext('2d');g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,W,Hh);return g};
const diam=()=>vw<700?6:Math.min(9,5+vw*.0024);H.style.setProperty('--dfil',diam()+'px');
function changeCouleur(v){fils.de=fils.a;fils.a=v;if(calme){fils.t=1;fils.maj.forEach(f=>f());return}fils.t=0;const t0=performance.now();const f=t=>{fils.t=cl((t-t0)/700);fils.maj.forEach(f=>f());if(fils.t<1)requestAnimationFrame(f)};requestAnimationFrame(f)}
/* le point de couture : deux trous dans le papier, le fil passe dessus entre les deux */
const point=()=>{const i=document.createElement('i');i.className='pt';i.setAttribute('aria-hidden','true');i.innerHTML='<svg viewBox="0 0 48 16"><circle cx="6" cy="8" r="4.6"/><circle cx="42" cy="8" r="4.6"/><path d="M6 8.4C16 5.6 32 5.8 42 7.8"/></svg>';return i};
const dit=t=>window.dit&&window.dit(t);
const compteur=(n,u)=>{if(u){if(compteur[n])return;compteur[n]=1}try{window.goatcounter?.count({path:'fill-'+n,title:n,event:true})}catch(_){}};window.compteur=compteur;
if(/(^|\.)studioes\.fr$/.test(location.hostname)){const g=document.createElement('script');g.async=true;g.src='https://gc.zgo.at/count.js';g.dataset.goatcounter='https://studioes.goatcounter.com/count';document.head.append(g)}
const HP=()=>vw<700?15:20;

/* ---------------------------------------------------------------- 1. le fil tendu
   Le fil est une corde (équation d'onde, extrémités fixes) chargée par les supports ;
   chaque support est un pendule accroché à la corde. Rien ne bouge sans une cause :
   l'arrivée, le défilement, la main du visiteur ou le changement de cible. */
const be=$('#be');
const fil={off:0,vit:0,cib:0,base:0,mesure(){},bascule(){},vise(){},reveil(){}};
if(be){
const lay=$('.be-l',be),cv=$('canvas',be),pcs=[];let trace=1,N=0,dx=5,M=0,Y,V,F,Hb=0,Lb=0,haut=0,pente=0,sag=0;
const N_=7;
for(let i=0;i<N_;i++){const b=document.createElement('button');b.type='button';b.className='pc';b.innerHTML='<span class="fe"><img alt="" draggable="false"></span>';b.append(point());lay.append(b);pcs.push({el:b,im:b.querySelector('img'),th:0,om:0,c:null,x:0,i})}
const EC=[1,.92,1.13,.98,1.1,.9,1.06];
function habille(p){const n=D.b[cible][p.i],q=D.p[n];p.c=cible;p.im.src=IMG+n+'.webp';p.im.alt=q[3];p.el.setAttribute('aria-label','Voir en grand : '+q[0]+', '+q[1].toLowerCase());p.el.dataset.n=n;p.el.firstChild.className='fe'+(q[6]?' web':'');p.r=q[4]/q[5];taille(p)}
function taille(p){let h=Hb*EC[p.i],w=h*p.r;const wm=Math.min(vw*(vw<700?.56:.3),p.r>1?Hb*.92:1e4);if(w>wm){w=wm;h=w/p.r}p.w=w;p.h=h;p.el.style.width=w+'px';p.el.style.marginLeft=-w/2+'px';p.l=Math.max(120,h*.62)}
function mesure(){const r=be.getBoundingClientRect(),hh=r.height;const petit=vw<700;
  haut=petit?Math.max(12,hh*.05):Math.max(16,hh*.03);pente=petit?6:16;sag=petit?Math.min(34,hh*.09):Math.min(66,hh*.14);Hb=(hh-haut-pente*2-sag*1.25-(petit?14:62)+HP())/1.13;Hb=Math.max(130,Math.min(Hb,petit?330:430));
  let s=0;pcs.forEach(p=>{if(!p.c)habille(p);else taille(p)});
  const slot=petit?Hb*.86:Hb*.96;pcs.forEach(p=>{p.pos=s+slot/2;s+=slot});Lb=Math.max(s,vw+slot*2.2);if(Lb>s)pcs.forEach((p,i)=>p.pos=(i+.5)*Lb/N_);
  M=(Lb-vw)/2;N=Math.ceil((vw+2*M)/dx)+1;Y=new Float32Array(N);V=new Float32Array(N);F=new Float32Array(N);Xs=new Float32Array(N);Ys=new Float32Array(N);for(const p of pcs)p.x=place(p);for(let k=0;k<3;k++)repos();dess()}
const place=p=>{let x=(p.pos+fil.off)%Lb;if(x<0)x+=Lb;return x-M+(vw-(Lb-2*M))/2};
let Xs,Ys;
/* position d'équilibre exacte (système tridiagonal), pour partir au repos */
function repos(){const c=1500,k=c*c/(dx*dx),Lz=N*dx,ch=8*c*c*sag/(Lz*Lz)*Lz/N_/dx*.95;F.fill(0);for(const p of pcs){const u=cl((p.x+M)/dx,1,N-2.01),i=u|0,f=u-i;F[i]+=ch*(1-f);F[i+1]+=ch*f}const a=new Float64Array(N),b=new Float64Array(N);for(let i=1;i<N-1;i++){const m=2-a[i-1];a[i]=1/m;b[i]=((F[i]+240)/k+b[i-1])/m}Y[N-1]=0;for(let i=N-2;i>0;i--)Y[i]=b[i]+a[i]*Y[i+1];Y[0]=0;V.fill(0)}
function corde(dt){const c=1500,k=c*c/(dx*dx),Lz=N*dx,charge=8*c*c*sag/(Lz*Lz)*Lz/N_/dx*.95;F.fill(0);
  for(const p of pcs){const u=cl((p.x+M)/dx,1,N-2.01),i=u|0,f=u-i;F[i]+=charge*(1-f)*(p.g||1);F[i+1]+=charge*f*(p.g||1)}
  for(let i=1;i<N-1;i++)V[i]+=((Y[i+1]-2*Y[i]+Y[i-1])*k+F[i]+240-V[i]*3.4)*dt;for(let i=1;i<N-1;i++)Y[i]+=V[i]*dt}
const base=x=>haut-pente+pente*2*(x/vw);
const yA=x=>{const u=cl((x+M)/dx,0,N-1.01),i=u|0;return base(x)+mix(Y[i],Y[i+1],u-i)};
const PH=()=>haut+pente+sag*2+90;
function dess(){const A=cl(Math.floor((M-24)/dx),0,N-1),B0=cl(Math.ceil((M+vw+24)/dx),0,N-1),B=Math.round(mix(A,B0,trace));for(let i=A;i<=B0;i++){Xs[i]=i*dx-M;Ys[i]=base(Xs[i])+Y[i]}
  trace2d(toile(cv,vw,PH()+40),Xs,Ys,A,B,fil.off+(fil.dec||0)-A*dx,diam(),0,-40);
  for(const p of pcs){const T=`translate3d(${p.x.toFixed(2)}px,${yA(p.x).toFixed(2)}px,0)`;p.el.style.transform=`${T} rotate(${p.th.toFixed(4)}rad)`;const hors=p.x<-p.w*.9-40||p.x>vw+p.w*.9+40;if(hors!==p.hr){p.hr=hors;p.el.style.visibility=hors?'hidden':''}}}
fils.maj.push(()=>{if(vis.v)dess()});
let tp=0,run=false,som=0;const vis=visible(be,'80px');
function pas(t){if(!vis.v){run=false;return}let dt=Math.min(.034,(t-tp)/1000||.016);tp=t;
  const n=Math.ceil(dt/.0026),h=dt/n;let en=0;
  for(let s=0;s<n;s++){const a=(fil.cib-fil.off)*fil.k-fil.vit*fil.a;fil.vit+=a*h;fil.off+=fil.vit*h;
    for(const p of pcs){const x0=p.x;p.x=place(p);
      const ay=0;p.om+=(-(2600/p.l)*Math.sin(p.th)-830*Math.tanh(a/4200)/p.l*Math.cos(p.th)-p.om*1.35)*h;p.th=cl(p.th+p.om*h,-.9,.9);en=Math.max(en,Math.abs(p.om)+Math.abs(p.th)*2)}
    corde(h)}
  dess();let ev=0;for(let i=0;i<N;i+=5)ev=Math.max(ev,Math.abs(V[i]));
  if(en<.004&&Math.abs(fil.vit)<.4&&ev<.7){if(++som>12){run=false;return}}else som=0;requestAnimationFrame(pas)}
fil.k=26;fil.a=9.2;
fil.reveil=()=>{if(calme){fil.off=fil.cib;for(const p of pcs){p.x=place(p);if(p.c!==cible)habille(p)}repos();dess();return}som=0;if(!run){run=true;tp=performance.now();requestAnimationFrame(pas)}};
vis.r=()=>fil.reveil();
mesure();{let h0=be.offsetHeight;new ResizeObserver(()=>{if(Math.abs(be.offsetHeight-h0)>4){h0=be.offsetHeight;fil.mesure?.()}}).observe(be)}
/* arrivée : le fil se tend de gauche à droite, puis les supports arrivent portés par lui */
if(!calme){trace=0;lay.style.visibility='hidden';dess();const tt=performance.now()+60;const tr_=t=>{trace=io(cl((t-tt)/850));if(!fil.pret)dess();if(trace<1)requestAnimationFrame(tr_)};requestAnimationFrame(tr_);
  /* on arrive par la droite, sans jamais faire réapparaître un support par la gauche */
  for(const p of pcs)p.g=.02;
  setTimeout(()=>{fil.off=0;fil.entre=vw+M*.6;const t0=performance.now(),d=1500;const ar=t=>{const q=cl((t-t0)/d),e=1-Math.pow(1-q,4);const av=fil.dec||0;fil.dec=(1-e)*fil.entre;for(const p of pcs)p.g=1;const v=(fil.dec-av)/Math.max(.008,(t-(ar.t||t0))/1000);const acc=(v-(ar.v||0));ar.v=v;ar.t=t;lay.style.transform=`translate3d(${fil.dec}px,0,0)`;for(const p of pcs)p.om-=cl(acc/p.l*.135*(1+.25*Math.sin(p.i*2.1)),-.6,.6);lay.style.visibility='';if(q<1)requestAnimationFrame(ar);else{lay.style.transform='';fil.dec=0;fil.pret=true}};fil.reveil();requestAnimationFrame(ar)},720)}
else fil.pret=true;
/* la main */
let g=null;
be.addEventListener('pointerdown',e=>{if(e.button)return;g={x:e.clientX,y:e.clientY,b:fil.base,l:e.clientX,t:e.timeStamp,v:0,m:0}});
addEventListener('pointermove',e=>{if(!g)return;const d=e.clientX-g.x;if(!g.m&&Math.abs(d)>7&&Math.abs(d)>Math.abs(e.clientY-g.y)){g.m=1;be.classList.add('tn');try{be.setPointerCapture(e.pointerId)}catch(_){}}if(g.m){g.v=mix(g.v,(e.clientX-g.l)/Math.max(1,e.timeStamp-g.t),.4);g.l=e.clientX;g.t=e.timeStamp;fil.base=g.b+d;vise()}});
const fin=()=>{if(!g)return;if(g.m){fil.base+=cl(g.v*260,-vw,vw);vise();fil.tire=performance.now()}be.classList.remove('tn');g=null};addEventListener('pointerup',fin);addEventListener('pointercancel',fin);
be.addEventListener('click',e=>{if(performance.now()-(fil.tire||0)<250){e.stopPropagation();e.preventDefault()}},true);
be.addEventListener('dragstart',e=>e.preventDefault());
be.addEventListener('focusin',e=>{const p=pcs.find(q=>q.el===e.target);if(!p||!e.target.matches(':focus-visible'))return;let d=vw/2-p.x;fil.base+=d;vise();be.scrollLeft=0});
/* pincer le fil : il vibre, et les feuilles avec */
function pince(x,f){if(calme||!fil.pret)return;const c=(x+M)/dx,l=9;for(let i=Math.max(1,Math.floor(c-l*3));i<Math.min(N-1,c+l*3);i++)V[i]+=f*Math.exp(-(((i-c)/l)**2));for(const p of pcs){const d=(p.x-x)/260;if(Math.abs(d)<2)p.om+=Math.sign(d||1)*f*.0011*Math.exp(-d*d)}fil.reveil()}
let ym=null;be.addEventListener('pointermove',e=>{if(e.pointerType==='touch'||g?.m)return;const y=e.clientY-be.getBoundingClientRect().top-yA(e.clientX);if(ym!==null&&Math.sign(y)!==Math.sign(ym)&&Math.abs(y-ym)<90)pince(e.clientX,cl((y-ym)*26,-420,420));ym=y});be.addEventListener('pointerleave',()=>ym=null);
be.addEventListener('pointerup',e=>{if(g?.m)return;const y=e.clientY-be.getBoundingClientRect().top-yA(e.clientX);if(Math.abs(y)<34&&!e.target.closest('.pc'))pince(e.clientX,760)});
function vise(){fil.cib=fil.base-scrollY*(vw<700?.28:.36);fil.reveil()}
fil.vise=vise;addEventListener('scroll',()=>{if(scrollY<vh*1.3&&fil.pret)vise()},{passive:true});
fil.bascule=()=>{for(const p of pcs){habille(p);if(!calme)p.om+=(p.i%2?-1:1)*(1.1+.5*Math.sin(p.i*2.3))}fil.reveil()};
fil.mesure=()=>{mesure();fil.reveil()};
document.fonts?.ready.then(()=>fil.mesure());
}

/* ---------------------------------------------------------------- 3. le montage, piloté par le défilement */
const mt=$('.mt')||{pose(){}};
if($('.mt')){
const st=$('.mt-s'),z=$('.mt-z'),cps=$$('.cp'),vols=$('.vols'),mls=$('.mls');let L=null,p=0,run=false;
/* où se posent les mots du mail sur l'affiche (en % de sa largeur et de sa hauteur) et quand */
const POSE={c:[[5,58.6,52,.21,.33],[62,58,33,.28,.41],[51.8,91.4,21,.35,.465],[79.6,8,15,.42,.515]],e:[[5,75.6,62,.21,.355],[5.2,84.9,31,.25,.385],[5.2,88.5,13,.28,.415],[5.2,92.3,22,.31,.445],[65.8,84.2,29,.35,.485]]};
function pose(){const k=cible,af=$(`.af[data-pour=${k}]`),dc=$$(`.dc[data-pour=${k}] img`),bu=$(`.bu[data-pour=${k}]`),ml=$(`.ml[data-pour=${k}]`);
  const R=st.getBoundingClientRect(),zr=z.getBoundingClientRect(),A={x:zr.left-R.left,y:zr.top-R.top,w:zr.width,h:zr.height},pt=vw<=900;
  let h=A.h,w=h/1.414;if(w>A.w){w=A.w;h=w*1.414}af.style.width=w+'px';
  const aff={x:A.x+(pt?(A.w-w)/2:A.w-w),y:pt?A.y:A.y+(A.h-h)/2,w,h};
  /* planche justifiée : affiche et story en haut, bandeau et publication dessous */
  const g=pt?10:16,ra=1/1.414,rs=.5625,rb=2.5,rc=.8;let h1=Math.min((A.h-g)/(1+(ra+rs)/(rb+rc)),(A.w-g)/(ra+rs));const W1=(ra+rs)*h1+g,h2=(W1-g)/(rb+rc),Ht=h1+g+h2,x0=A.x+(pt?(A.w-W1)/2:A.w-W1),y0=A.y+(A.h-Ht)*(pt?.25:.5);
  const pl=[{x:x0,y:y0,w:ra*h1},{x:x0+ra*h1+g,y:y0,w:rs*h1},{x:x0,y:y0+h1+g,w:rb*h2},{x:x0+rb*h2+g,y:y0+h1+g,w:rc*h2}];
  dc.forEach((im,i)=>im.style.width=pl[i+1].w+'px');
  mls.style.transform='';const colY=Math.min(ml.getBoundingClientRect().bottom-R.top+16,R.height-230);let cum=0;const mk=$$('mark',ml);vols.textContent='';
  const fl=mk.map((m,i)=>{const r=m.getClientRects()[0],q=POSE[k][i],v=document.createElement('span');v.className='vl';v.textContent=m.textContent;vols.append(v);const o={m,v,w:v.offsetWidth,h:v.offsetHeight,x:r.left-R.left-3,y:r.top-R.top-1,q};if(pt){o.sx=A.x+(i%2?22:4);o.sy=colY+cum;cum+=o.h+11}return o});
  L={k,af,dc,bu,ml,A,aff,pl,fl,pt,z:{x:A.x,y:A.y},cc:$$('[data-an]',af).map(e=>({e,an:e.dataset.an,a:+e.dataset.a,b:+e.dataset.b})),hr:$('.hr',af),cn:$('.cn path',af),afs:$('.afs')};
  dessine()}
function dessine(){if(!L||calme)return;const{aff,pl,pt,A}=L;
  /* titres d'étape */
  const E=[0,.175,.56,.775,1.01];cps.forEach((c,i)=>{const a=i?out(seg(p,E[i],E[i]+.035)):1,b=i<3?seg(p,E[i+1]-.022,E[i+1]):0,o=a*(1-b);c.style.opacity=o;c.style.visibility=o>.01?'visible':'hidden';c.style.transform=`translateY(${(1-a)*40-b*26}px)`});
  /* le mail : les mots utiles se surlignent, se détachent, le papier s'efface */
  const s=pt?out(seg(p,.115,.17)):out(seg(p,.55,.6));mls.style.opacity=1-s;mls.style.transform=`translateY(${-s*(pt?10:60)}px)`;mls.style.visibility=s>.99?'hidden':'visible';
  L.fl.forEach((f,i)=>{f.m.style.setProperty('--s',seg(p,.03+i*.018,.05+i*.018));
    const q=f.q,dec=seg(p,.095+i*.006,.12+i*.006),t=seg(p,q[3],q[4]),e=io(t),X=aff.x+aff.w*q[0]/100,Y=aff.y+aff.h*q[1]/100,sc=aff.w*q[2]/100/f.w;
    const lev=dec*(1-e),arc=Math.sin(Math.PI*e);const ox=pt&&s>0?0:0;
    const ra=out(seg(p,.082+i*.004,.106+i*.004)),fx0=pt?mix(f.x,f.sx,ra):f.x,fy0=pt?mix(f.y,f.sy,ra):f.y;const x=mix(fx0,X,e)+ox,y=mix(fy0,Y,e)-lev*6-arc*(pt?18:34),k=mix(1,sc,e);
    f.v.style.transform=`translate(${x}px,${y}px) scale(${k}) rotate(${lev*(i%2?1.6:-1.8)*(1-arc)+arc*(i%2?-4:4)}deg)`;
    f.v.style.opacity=dec>0?(1-seg(t,.72,.94))*(pt?seg(dec,0,.45):1):0;f.m.style.opacity=dec>0&&!pt?.28:1});
  /* l'affiche arrive en feuille blanche, les encres passent l'une après l'autre */
  const m=out(seg(p,.12,.2));const zo=io(seg(p,.585,.635))*(1-io(seg(p,.715,.765)));const pf=io(seg(p,.79,.86));
  const cx=(L.k==='c'?.566:.80),cy=(L.k==='c'?.931:.862),Z=pt?1.7:2.5;
  let x=mix(aff.x,pl[0].x,pf),y=mix(aff.y,pl[0].y,pf)+(1-m)*(pt?vh-aff.y-Math.min(150,vh*.17):aff.h*.4),k=mix(1,pl[0].w/aff.w,pf);
  let fy_=pt?A.y+aff.h-aff.h*(1-cy)*Z-8:Math.max(A.y+A.h*.7,A.y+A.h-aff.h*Z*(1-cy));if(zo){const kz=mix(1,Z,zo),fx=Math.max(A.x+A.w*.5,A.x+A.w-aff.w*Z*(1-cx)),fy=fy_;const px=aff.x+aff.w*cx,py=aff.y+aff.h*cy;x=mix(px,fx,zo)-aff.w*cx*kz;y=mix(py,fy,zo)-aff.h*cy*kz;k=kz}
  L.af.style.transform=`translate(${x-L.z.x}px,${y-L.z.y}px) scale(${k}) rotate(${(1-m)*(pt?3:2)}deg)`;L.af.style.willChange=zo>.97?'auto':'transform';L.af.style.setProperty('--o',1-seg(zo,0,.4));L.afs.style.clipPath=zo>0?`inset(0 0 ${Math.max(0,A.y+A.h-y-aff.h*k).toFixed(1)}px 0 round ${Math.round(30*seg(zo,0,.5))}px)`:'';
  for(const c of L.cc){const t=seg(p,c.a,c.b),e=out(t),y_=c.e.style;
    if(c.an==='rouge'||c.an==='marine'){const d=c.an==='rouge'?-1:1;y_.opacity=cl(t*3);y_.clipPath=`inset(0 0 ${(1-t)*100}% 0)`;const u=1-out(seg(p,c.a+.02,.47));y_.transform=`translate(${d*u*1.5}%,${u*.9}%)`}
    else if(c.an==='tire'){y_.opacity=t>0?1:0;y_.clipPath=`inset(-10% ${(1-e)*100}% -10% 0)`}
    else if(c.an==='pend'){const u=t<1?Math.sin(t*9.5)*(1-t):0;y_.opacity=t>0?1:0;y_.transform=`translateY(${-(1-e)*104}%) rotate(${u*11}deg)`}
    else if(c.an==='haut'){y_.clipPath=`inset(0 0 ${(1-e)*100}% 0)`}
    else if(c.an==='hisse'){const u=t<1?Math.sin(t*11)*(1-t):0;y_.opacity=t>0?1:0;y_.transform=`translateY(${(1-e)*104}%) rotate(${u*3.5}deg)`}
    else if(c.an==='pose'){y_.opacity=cl(t*2.4);y_.transform=`scale(${1+.16*(1-e)}) rotate(${(1-e)*-9}deg)`}
    else if(c.an==='tampon'){y_.opacity=cl(t*4);y_.transform=`scale(${1+.9*(1-e)}) rotate(${(1-e)*-24}deg)`}
    else y_.opacity=t}
  /* la correction : un mot, un trait, l'heure change */
  const co=out(seg(p,.605,.635)),cf=seg(p,.74,.765);L.bu.style.opacity=co*(1-cf);{const bw=L.bu.offsetWidth,bx=A.x+A.w-bw-(pt?14:28),by=fy_-L.bu.offsetHeight-(pt?34:L.k==='c'?44:74);L.bu.style.transform=`translate(${bx}px,${by-(1-co)*20}px) scale(${.9+.1*co})`}
  L.cn.style.strokeDashoffset=1.02*(1-io(seg(p,.64,.668)));L.cn.parentNode.style.opacity=1-seg(p,.70,.72);
  const ch=io(seg(p,.675,.695));L.hr.firstChild.style.cssText=`opacity:${1-ch};transform:translateY(${-ch*60}%)`;L.hr.lastChild.style.cssText=`opacity:${ch};transform:translateY(${(1-ch)*60}%)`;
  /* les déclinaisons sortent de derrière l'affiche */
  L.dc.forEach((im,i)=>{const t=io(seg(p,.805+i*.022,.885+i*.022)),q=pl[i+1],a0=pl[0],h0=im.offsetHeight,sx=a0.x+a0.w/2-q.w/2,sy=a0.y+a0.w*1.414/2-h0/2;im.style.opacity=t>0?1:0;im.style.transform=`translate(${mix(sx,q.x,t)-L.z.x}px,${mix(sy,q.y,t)-L.z.y}px) scale(${mix(.72,1,t)}) rotate(${Math.sin(Math.PI*t)*(i%2?-5:5)}deg)`})}
const but=()=>{const r=mt.getBoundingClientRect();return cl(-r.top/(r.height-st.offsetHeight))};
const vis=visible(mt,'10px');let t0=0;
function pas(t){if(!vis.v){run=false;return}const b=but(),d=Math.min(.05,(t-t0)/1000||.016);t0=t;const n=p+(b-p)*(1-Math.exp(-d*11));p=Math.abs(b-n)<.0002?b:n;dessine();if(p!==b)requestAnimationFrame(pas);else run=false}
const go=()=>{if(!run&&vis.v&&!calme){run=true;t0=performance.now();requestAnimationFrame(pas)}};vis.r=go;addEventListener('scroll',go,{passive:true});
mt.pose=()=>{if(!calme)pose()};mt.pose();document.fonts?.ready.then(()=>{p=but();mt.pose()});
}

/* ---------------------------------------------------------------- 4. le mois : le fil relie, le compteur additionne */
const mois=$$('.ms').map(ms=>{
  const l=$('.ms-l',ms),cv=$('.ms-c canvas',ms),its=$$('.it',ms).map(e=>{const p=$('.it-p',e);p.append(point());return{e,p,u:+e.dataset.u,th:0,om:0,v:false}}),aus=$$('.ms-a li',ms).map(e=>({e,u:+e.dataset.u})),tk=$('.tk',ms),tb=$('b',tk),tu=$('u',tk),tot=+ms.dataset.tot;
  let PX,PY,bou=[],gx=0,tyy=-1e9,der=-1,LL=0,pts=[],tab=[],aff=0,run=false,cour=0;
  function mesure(){if(ms.hidden)return;const R=l.getBoundingClientRect(),W=R.width,pt=vw<=900,ex=-R.left;its.forEach(i=>{const s=i.p.style.transform;i.p.style.transform='';const r=i.p.getBoundingClientRect();i.x=r.left+r.width/2-R.left;i.y=r.top-R.top+HP();i.w=r.width;i.h=r.height;i.l=Math.max(140,r.height*.6);i.p.style.transform=s});
    const ax=[],ay=[],mk=[],bo=[];let x=ex-40,y=its[0].y-Math.min(70,vh*.07);ax.push(x);ay.push(y);
    const C=(a,b,c,d,X,Y)=>{const n=Math.max(12,Math.ceil((Math.abs(X-x)+Math.abs(Y-y)+Math.abs(a-x)+Math.abs(d-Y))/7));for(let i=1;i<=n;i++){const t=i/n,u=1-t;ax.push(u*u*u*x+3*u*u*t*a+3*u*t*t*c+t*t*t*X);ay.push(u*u*u*y+3*u*u*t*b+3*u*t*t*d+t*t*t*Y)}x=X;y=Y};
    /* une boucle d'écriture ; s : sens de marche, r : taille */
    const B=(mx,my,r,s)=>{const X0=mx-r*.9*s,n=Math.hypot(X0-x,my-y)*.42;C(x+n*s,y+n*.1,X0-n*.8*s,my+n*.5,X0,my);C(mx+4.3*r*s,my-3.25*r,mx-4.3*r*s,my-3.25*r,mx+r*.9*s,my);bo.push(ax.length-1)};const lr=its.map(i=>{const q=$('.it-t',i.e).getBoundingClientRect();return[q.left-R.left-16,q.top-R.top-14,q.right-R.left+16,q.bottom-R.top+10]}),libre=(mx,my,r)=>!lr.some(q=>mx+r*2.6>q[0]&&mx-r*2.6<q[2]&&my+r>q[1]&&my-r*2.8<q[3]);
    its.forEach((i,k)=>{const p=its[k-1],y0=y;
      if(!p)C(x+(i.x-x)*.4,y+44,i.x-i.w*.5,i.y+6,i.x,i.y);
      else if(pt){const large=p.w>W*.8,bd=vw-R.left-6;
        const dr=p.x<W*.55,bx=dr?p.x+p.w/2:0,la=dr?bd-bx:0,ht=lr[k-1][1];
        if(!large&&dr&&la>96){const r=Math.min(17,la*.13),bas=Math.min(y0+p.h*.34,ht-4);B(bx+la*.4,y0+Math.min(20,p.h*.08),r,1);const ym_=mix(y,bas,.5);C(x+r*2.2,y+r*1.65,bd,ym_-30,bd-3,ym_);C(bd-6,ym_+(bas-ym_)*1.05,bd-46,bas+3,bx+20,bas+1);C(bx,bas,p.x+20,bas,p.x,bas)}
        else if(!large){const f=y0-HP()+p.h;C(x+70,y0+30,p.x+80,f-70,p.x+10,f+6);C(p.x-60,f+66,ex+90,f-6,ex+16,f+30);C(ex-6,f+42,i.x-i.w*.5,i.y+4,i.x,i.y);mk.push(ax.length-1);return}
        else C(x+60,y0+30,p.x+60,y0+p.h*.5,p.x,y0+p.h*.6);
        C(p.x-p.w*.5,y0+p.h*.8,ex-14,i.y-120,ex+12,i.y-34);C(ex+24,i.y+4,i.x-i.w*.45,i.y+2,i.x,i.y)}
      else{const s=Math.sign(i.x-x)||1,d=Math.abs(i.x-x);if(d>380){const r=Math.min(32,vw*.02);let ok=0;for(const f of[.42,.6,.26]){for(const g of[66,120,180]){const mx=x+(p.w/2+(d-p.w/2-i.w/2)*f)*s,my=y0+g;if(!ok&&my<i.y-20&&libre(mx,my,r)){ok=1;B(mx,my,r,s)}}}}const q=Math.abs(i.x-x)*.5;C(x+q*s,y+(k%2?-14:46),i.x-q*s,i.y+30,i.x,i.y)}
      mk.push(ax.length-1)});
    C(x+(vw-R.left-x)*.5,y+30,vw-R.left-40,l.offsetHeight-60,vw-R.left+60,l.offsetHeight+30);
    /* rééchantillonnage : un point tous les 4 px */
    const cum=[0];for(let i=1;i<ax.length;i++)cum.push(cum[i-1]+Math.hypot(ax[i]-ax[i-1],ay[i]-ay[i-1]));LL=cum[cum.length-1];const n=Math.ceil(LL/4);PX=new Float32Array(n+1);PY=new Float32Array(n+1);for(let i=0,j=0;i<=n;i++){const v=LL*i/n;while(j<cum.length-2&&cum[j+1]<v)j++;const f=(v-cum[j])/(cum[j+1]-cum[j]||1);PX[i]=mix(ax[j],ax[j+1],f);PY[i]=mix(ay[j],ay[j+1],f)}
    pts=mk.map(i=>cum[i]);bou=bo.map(j=>{const b=Math.round(cum[j]/LL*n);let a=b;for(let k=b,m=1e9;k>b-14&&k>0;k--){let h=1e9;for(let q=k-60;q<k-9;q++)if(q>0)h=Math.min(h,Math.hypot(PX[k]-PX[q],PY[k]-PY[q]));if(h<m){m=h;a=k}}return a});
    gx=ex;tyy=-1e9;tab=[];let mx=-1e9;for(let i=0;i<=120;i++){mx=Math.max(mx,PY[Math.round(n*i/120)]);tab.push(mx)}}
  const vis=visible(ms,'120px');let t0=0;
  /* la toile ne couvre que l'écran (et un peu plus) et suit le défilement */
  function trait(force){if(!PX)return;const v=-l.getBoundingClientRect().top,Hc=vh*1.7;let b=force;if(v<tyy+30||v+vh>tyy+Hc-30){tyy=Math.round(v-vh*.35);b=true}if(!b&&der===cour)return;der=cour;const g=toile(cv,vw,Hc);cv.style.transform=`translate(${gx}px,${tyy}px)`;const n=PX.length-1,fin=Math.round(n*cl((calme?LL:cour)/LL));let A=-1,B=0;for(let i=0;i<=fin;i++){if(PY[i]>tyy-40&&PY[i]<tyy+Hc+40){if(A<0)A=i;B=i}}if(A>=0){const k=LL/n,D=diam();trace2d(g,PX,PY,A,B,-A*k,D,gx,tyy);for(const c of bou)if(c>A+9&&c+9<B)croise(g,PX,PY,c,5,-(c-8)*k,D,gx,tyy)}}
  fils.maj.push(()=>{if(!ms.hidden)trait(true)});
  function etat(){const top=l.getBoundingClientRect().top,oeil=vh*(vw<900?.74:.7)-top;let i=0;while(i<120&&tab[i]<oeil)i++;const b=i>0&&i<120?(i-1+(oeil-tab[i-1])/Math.max(1,tab[i]-tab[i-1])):i;return LL*cl(b/120)}
  function pas(t){if(!vis.v){run=false;return}const d=Math.min(.034,(t-t0)/1000||.016);t0=t;const b=etat();cour+=(b-cour)*(1-Math.exp(-d*7));if(Math.abs(b-cour)<.5)cour=b;trait();let act=cour!==b;
    its.forEach((i,n)=>{const la=cour>=pts[n]-6;if(la&&!i.v){i.v=true;i.om=(n%2?-1:1)*Math.min(.75,190/i.p.offsetWidth);i.e.classList.add('la');compte()}else if(!la&&i.v&&cour<pts[n]-60){i.v=false;i.e.classList.remove('la');compte()}
      i.om+=(-(2600/i.l)*Math.sin(i.th)-i.om*1.7)*d;i.th+=i.om*d;if(Math.abs(i.om)+Math.abs(i.th)>.0015){i.p.style.transform=`rotate(${i.th.toFixed(4)}rad)`;act=true}else if(i.th){i.th=i.om=0;i.p.style.transform=''}});
    if(act)requestAnimationFrame(pas);else run=false}
  function compte(){let s=0;its.forEach(i=>{if(i.v||calme)s+=i.u});const lim=vh*.8;aus.forEach(a=>{const y=a.e.getBoundingClientRect().top;if(y<lim)s+=a.u});if(s!==aff){const de=aff;aff=s;tu.style.transform=`scaleX(${s/tot})`;tb.nextElementSibling.textContent=(s>1?'unités':'unité')+' sur '+tot;const t1=performance.now();const r=t=>{const k=cl((t-t1)/380);if(aff===s){tb.textContent=Math.round(mix(de,s,out(k)));if(k<1)requestAnimationFrame(r)}};requestAnimationFrame(r)}
    tk.classList.toggle('fin',$('.ms-tt',ms).getBoundingClientRect().top<vh*.97||l.getBoundingClientRect().top>vh*.7)}
  const go=()=>{if(ms.hidden||!vis.v)return;compte();if(calme)trait();if(!run&&!calme){run=true;t0=performance.now();requestAnimationFrame(pas)}};vis.r=go;addEventListener('scroll',go,{passive:true});
  return{ms,mesure(){mesure();go()},zero(){cour=0;its.forEach(i=>i.v=false)}}});
const mesMois=()=>mois.forEach(m=>m.mesure());mesMois();document.fonts?.ready.then(mesMois);

/* ---------------------------------------------------------------- 6. relais : la chaise vide roule jusqu'à sa place ; on peut la pousser */
if($('.rl-c')){const c=$('.rl-c'),im=$('img',c);let x=0,v=0,run=false,t0=0,cible_=0,deb=calme;const vis=visible(c,'0px');
const pas=t=>{const d=Math.min(.03,(t-t0)/1000||.016);t0=t;const loin=cible_-x;v+=(loin*9-v*3.1)*d;x+=v*d;im.style.transform=`translateX(${x.toFixed(1)}px) rotate(${cl(v*.006,-5,5).toFixed(2)}deg)`;if(vis.v&&(Math.abs(v)>.6||Math.abs(loin)>.4))requestAnimationFrame(pas);else{run=false;if(!vis.v){x=cible_=0;v=0;im.style.transform=''}}};
const go=()=>{if(!run){run=true;t0=performance.now();requestAnimationFrame(pas)}};
if(!calme){im.style.opacity=0;new IntersectionObserver((e,o)=>{if(!e[e.length-1].isIntersecting)return;o.disconnect();x=Math.min(vw*.7,620);v=-260;im.style.opacity=1;go()},{threshold:.35}).observe(c);
c.addEventListener('click',()=>{v+=(x>-20?-1:1)*Math.min(1500,vw*2.2+500);go()})}}

/* ---------------------------------------------------------------- collectivité ou entreprise */
const lu=()=>{try{return JSON.parse(localStorage.getItem('fil.v1')||'{}').public}catch(_){}},garde=v=>{try{const e=JSON.parse(localStorage.getItem('fil.v1')||'{}')||{};e.public=v;e.maj=Date.now();localStorage.setItem('fil.v1',JSON.stringify(e))}catch(_){}};
function choisit(v,init){if(v===cible&&!init)return;const anc=document.activeElement,avant=anc&&anc.closest('.ch')?anc.getBoundingClientRect().top:null;cible=v;H.dataset.cible=v;$$('[data-pour]').forEach(e=>e.hidden=e.dataset.pour!==v);$$('.ch [data-v]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.v===v));
  if(avant!==null){const d=anc.getBoundingClientRect().top-avant;if(Math.abs(d)>1)scrollBy({top:d,behavior:'instant'})}
  mt.pose();mois.forEach(m=>m.zero());mesMois();changeCouleur(v);fil.bascule();dispatchEvent(new Event('cible'));garde(v)}
/* toute la page change de couleur depuis la carte touchée */
$$('.ch').forEach(t=>t.addEventListener('click',e=>{const b=e.target.closest('button');if(!b||b.dataset.v===cible)return;const v=b.dataset.v;compteur('cible-'+v);const f=()=>{choisit(v)};
  if(calme||!document.startViewTransition){f();return}const q=b.getBoundingClientRect(),x=e.clientX||q.left+q.width/2,y=e.clientY||q.top+q.height/2,R=Math.hypot(Math.max(x,vw-x),Math.max(y,innerHeight-y));
  H.classList.add('vague');const tr=document.startViewTransition(f);tr.ready.then(()=>H.animate({clipPath:[`circle(0px at ${x}px ${y}px)`,`circle(${R}px at ${x}px ${y}px)`]},{duration:820,easing:'cubic-bezier(.5,.05,.15,1)',pseudoElement:'::view-transition-new(root)'})).catch(()=>{});tr.finished.finally(()=>H.classList.remove('vague'))}));

/* ---------------------------------------------------------------- citations, visionneuse, titres */
$$('.fx button').forEach(b=>b.addEventListener('click',()=>{const z=b.closest('section'),c=$('.fos,.ci:not([hidden]),.hz:not([hidden])',z);c.scrollBy({left:+b.dataset.d*(c.firstElementChild.offsetWidth),behavior:calme?'auto':'smooth'})}));
if($('.vw')){const v=$('.vw'),im=$('.vw-r img',v),f=$('.vw-f',v),b=$('.vw-l b',v),s=$('.vw-l span',v),q1=$('.vw-v b',v),q2=$('.vw-v p',v),re=$('.vw-t',v);let de=null;
const tourne=x=>{f.classList.toggle('dos',x);re.setAttribute('aria-pressed',x);re.textContent=x?'Revoir le support':'Voir la demande de départ'};
document.addEventListener('click',e=>{const t=e.target.closest('[data-n]');if(!t)return;const q=D.p[t.dataset.n];im.src=IMG+t.dataset.n+'.webp';im.width=q[4];im.height=q[5];im.alt=q[3];f.className='vw-f'+(q[6]?' web':'');f.style.setProperty('--ra',q[4]/q[5]);b.textContent=q[0];s.textContent=q[1]+', '+q[2]+(q[2]>1?' unités':' unité');q1.textContent=q[7];q2.textContent=q[8];tourne(false);de=t;v.showModal()});
re.addEventListener('click',()=>tourne(!f.classList.contains('dos')));f.addEventListener('click',()=>tourne(!f.classList.contains('dos')));
v.addEventListener('click',e=>{if(e.target===v||e.target.closest('.vw-x'))v.close()});v.addEventListener('close',()=>de?.focus({preventScroll:true}))}
/* ---------------------------------------------------------------- pied de page : le fil du logo se tire */
/* ---------------------------------------------------------------- à vous d'écrire : les besoins cochés rédigent le début du message */
if($('.fm')){const f=$('.fm'),m=$('#fm-m'),S_={c:'nous sommes une collectivité',e:'nous sommes une entreprise'},er=$('.fm-er',f);let auto=true;
const redige=()=>{if(!auto)return;const l=$$('.pu:not([hidden]) [aria-pressed=true]',f).map(b=>b.dataset.t),n=l.length,q=n?(n>1?l.slice(0,-1).join(', ')+' et '+l[n-1]:l[0]):'';m.value='Bonjour, '+S_[cible]+(q?' et nous cherchons de l’aide pour '+q+'.':'.');taille()},taille=()=>{m.style.height='auto';m.style.height=m.scrollHeight+4+'px'};
f.addEventListener('click',e=>{const b=e.target.closest('.pu button');if(!b)return;b.setAttribute('aria-pressed',b.getAttribute('aria-pressed')!=='true');redige()});
m.addEventListener('input',()=>{auto=!m.value.trim();taille()});addEventListener('cible',redige);
const ch=$$('.fm-c input',f);const juge=i=>{const v=i.value.trim(),bon=i.type==='email'?/^\S+@\S+\.\S{2,}$/.test(v):!!v;i.setAttribute('aria-invalid',!bon);i.closest('label').classList.toggle('er',!bon);return bon};
ch.forEach(i=>i.addEventListener('input',()=>{if(i.getAttribute('aria-invalid')==='true')juge(i)}));
f.addEventListener('submit',async e=>{e.preventDefault();er.hidden=true;const ko=ch.filter(i=>!juge(i));if(ko.length){ko[0].focus();er.hidden=false;er.textContent=ko[0].type==='email'?'Il manque votre adresse mail pour vous répondre.':'Il manque votre nom.';return}
  const d=Object.fromEntries(new FormData(f)),bt=$('[type=submit]',f),secours=()=>{er.hidden=false;er.innerHTML='L’envoi n’a pas abouti. Votre message est conservé : réessayez, ou <a>envoyez-le par mail</a>.';$('a',er).href='mailto:contact@studioes.fr?subject='+encodeURIComponent('Fill · Message')+'&body='+encodeURIComponent(d.message+'\n\n'+d.nom+'\n'+d.email)};if(d._honey){secours();return}
  const fini=t=>{const b=document.createElement('div');b.className='fm-ok';b.tabIndex=-1;b.innerHTML='<svg viewBox="0 0 200 60" aria-hidden="true"><path pathLength="1" d="M4 34C28 18 44 20 60 32C82 50 92 56 104 44C122 24 142 10 196 6"/></svg><h3></h3><p></p>';$('h3',b).textContent=t[0];$('p',b).textContent=t[1];f.replaceChildren(b);f.classList.add('ok');b.focus({preventScroll:true});b.scrollIntoView({block:'center',behavior:calme?'auto':'smooth'});compteur('message-envoye')};
  if(H.dataset.apercu){fini(['Aperçu : rien n’est parti','Sur le site en ligne, votre message arriverait à contact@studioes.fr.']);return}
  bt.disabled=true;const t0=bt.innerHTML;bt.textContent='Envoi en cours…';const ac=new AbortController(),to=setTimeout(()=>ac.abort(),25000);
  try{const r=await fetch(f.action,{method:'POST',keepalive:true,signal:ac.signal,headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify({_template:'table',_captcha:'false',_subject:'Fill · Message · '+d.nom,_replyto:d.email,nom:d.nom,structure:cible==='e'?'Entreprise':'Collectivité',email:d.email,message:d.message})});clearTimeout(to);if(!r.ok)throw 0;const j=await r.json().catch(()=>({}));if(j.success===false||j.success==='false')throw 0;fini(['Message reçu','Réponse sous 48 h ouvrées, à '+d.email+'.'])}
  catch(x){clearTimeout(to);if(x&&x.name==='AbortError'&&navigator.onLine){fini(['Message parti','Le service tarde à confirmer. Sans réponse sous 48 h ouvrées, écrivez à contact@studioes.fr.']);return}bt.disabled=false;bt.innerHTML=t0;secours()}});
redige();document.fonts?.ready.then(taille);addEventListener('resize',taille)}
if(!calme){const o=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('vu');o.unobserve(e.target)}}),{rootMargin:'0px 0px -12% 0px'});$$('.qu-h h2,.mo-h h2,.mo-h p,.fs-h,.fos,.ms-fin,.rl-t,.fi-t,.fm,.ap0').forEach(e=>{e.classList.add('ap');o.observe(e)})}

$$('.fo-v').forEach(b=>b.addEventListener('click',()=>{const o=b.closest('.fos').classList.toggle('dv');$$('.fo-v').forEach(x=>{x.setAttribute('aria-expanded',o)})}));
/* la formule choisie suit jusqu'à la demande */
document.addEventListener('click',e=>{const a=e.target.closest('a[href*="?formule="]');if(!a)return;const f=new URL(a.href).searchParams.get('formule');try{const s=JSON.parse(localStorage.getItem('fil.v1')||'{}')||{};s.selection={src:'formule',formule:f,quand:Date.now()};s.maj=Date.now();localStorage.setItem('fil.v1',JSON.stringify(s))}catch(_){}compteur('formule-'+f)});
/* ---------------------------------------------------------------- le fil relie des éléments au défilement (calendrier, messages) */
const coutures=[];function couture(z,its,pts){const sv=document.createElementNS(S,'svg'),pa=document.createElementNS(S,'path');sv.setAttribute('class','cou');sv.setAttribute('aria-hidden','true');sv.append(pa);z.prepend(sv);let L=0,seuil=[],p=0,run=false,W=0,Hh=0;
  const mesure=()=>{if(!z.offsetWidth)return;W=z.offsetWidth;Hh=z.offsetHeight;sv.setAttribute('width',W);sv.setAttribute('height',Hh);const P=pts(z.getBoundingClientRect());let d=`M${P[0][0]} ${P[0][1]}`;const dk=[];for(let i=1;i<P.length;i++){const[a,b]=P[i-1],[c,e]=P[i],q=P[i][2];if(q&&q.raw)d+=q.raw;else if(q)d+=`C${q[0]} ${q[1]} ${q[2]} ${q[3]} ${c} ${e}`;else{const m=(c-a)*.5;d+=`C${a+m} ${b} ${c-m} ${e} ${c} ${e}`}pa.setAttribute('d',d);dk.push(pa.getTotalLength())}L=dk[dk.length-1];seuil=P[0][3]?[0,...dk]:dk;pa.style.strokeDasharray=`${L} ${L+60}`;rend()};
  const rend=()=>{pa.style.strokeDashoffset=L*(1-p);pa.style.opacity=p>.002?1:0;its.forEach((e,i)=>e.classList.toggle('la',calme||p*L>=seuil[i]-8))};
  const but=()=>{const r=z.getBoundingClientRect();return cl((vh*.78-r.top)/(r.height*.96))};
  const pas=()=>{const b=but();p+=(b-p)*.1;if(Math.abs(b-p)<.001)p=b;rend();if(p!==b)requestAnimationFrame(pas);else run=false},go=()=>{if(calme||run||!z.offsetWidth)return;run=true;requestAnimationFrame(pas)};
  if(calme)p=1;addEventListener('scroll',go,{passive:true});const o={mesure(){mesure();go()}};coutures.push(o);o.mesure();return o}
$$('.cl-g').forEach(z=>{const l=$$('.vo',z);if(calme)l.forEach(e=>e.classList.add('la'));else{const o=new IntersectionObserver(q=>q.filter(x=>x.isIntersecting).forEach((x,i)=>{o.unobserve(x.target);setTimeout(()=>x.target.classList.add('la'),i*110)}),{rootMargin:'0px 0px -12% 0px'});l.forEach(e=>o.observe(e))}});
$$('.df').forEach(d=>$$('.pu button',d).forEach(b=>b.addEventListener('click',()=>{d.dataset.f=b.dataset.k;$$('.pu button',d).forEach(x=>x.setAttribute('aria-pressed',x===b))})));
if($('.mas')){const z=$('.mas'),its=$$('.ma,.ma-z',z);couture(z,its,R=>its.map((e,i)=>{const c=e.getBoundingClientRect(),y=c.top-R.top+c.height/2,x=i%4===0||i===3?c.left-R.left+c.width*.5:c.left-R.left+c.width*.5;if(!i)return[x,y,0,1];const a=its[i-1].getBoundingClientRect(),ax=a.left-R.left+a.width*.5,ay=a.top-R.top+a.height/2,s=i%2?1:-1;return[x,y,[ax+s*R.width*.85,ay+30,x-s*R.width*.85,y-30]]}))}
document.fonts?.ready.then(()=>coutures.forEach(c=>c.mesure()));addEventListener('load',()=>coutures.forEach(c=>c.mesure()));addEventListener('cible',()=>coutures.forEach(c=>c.mesure()));{let t;addEventListener('resize',()=>{clearTimeout(t);t=setTimeout(()=>coutures.forEach(c=>c.mesure()),160)})}
if($('.se')){const e=$('.se');if(calme)e.classList.add('vu');else{const o=new IntersectionObserver(q=>{if(q[0].isIntersecting){o.disconnect();e.classList.add('vu')}},{threshold:.25});o.observe(e)}}
$$('.mur .vo').forEach(v=>v.append(point()));
/* ---------------------------------------------------------------- exemples : filtrer le mur */
/* une feuille plus haute que l'écran se lit jusqu'en bas avant d'être recouverte */
if($('.pan')){const f=()=>$$('.pan').forEach(e=>e.style.top=Math.min(0,innerHeight-e.offsetHeight)+'px');f();document.fonts?.ready.then(f);addEventListener('load',f);addEventListener('resize',f)}
/* deux ou trois vraies colonnes : les colonnes CSS se coupent sous Safari */
if($('.mur')){const z=$('.mur'),T=$$('.mu-t',z);let C=0;const range=f=>{const k=C=vw<=900?2:3,co=[...Array(k)].map(()=>{const d=document.createElement('div');d.className='mu-c';return[d,0]}),l=T.filter(t=>!f||t.dataset.k===f);l.forEach(t=>{const c=co.reduce((a,b)=>b[1]<a[1]-.02?b:a),i=$('img',t);c[0].append(t);c[1]+=i.getAttribute('height')/i.getAttribute('width')+.42});z.classList.add('ok');z.replaceChildren(...co.map(c=>c[0]))};let F='';
  range();addEventListener('resize',()=>{if((innerWidth<=900?2:3)!==C)range(F)});
  $$('.fil button').forEach(b=>b.addEventListener('click',()=>{const f=()=>{$$('.fil button').forEach(x=>x.setAttribute('aria-pressed',x===b));range(F=b.dataset.f)};if(calme||!document.startViewTransition)f();else document.startViewTransition(f)}))}
$$('.rs-f button').forEach((b,_,L)=>b.addEventListener('click',()=>{const f=()=>{L.forEach(x=>x.setAttribute('aria-pressed',x===b));$$('.rs-g .rc').forEach(c=>c.hidden=!!b.dataset.f&&c.dataset.c!==b.dataset.f)};if(calme||!document.startViewTransition)f();else document.startViewTransition(f)}));
if($('.ba')){const o=()=>{const e=location.hash&&$('.ba'+location.hash);if(e){e.open=true;e.scrollIntoView()}};o();addEventListener('hashchange',o)}
/* ---------------------------------------------------------------- rendez-vous : le calendrier Cal.com dans la page */
if($('#rdv')){const d=$('#rdv'),z=$('.rdv-z',d);let etat=0;const charge=()=>{if(etat)return;etat=1;
(function(C,A,L){const p=(a,ar)=>a.q.push(ar),dc=C.document;C.Cal=C.Cal||function(){const cal=C.Cal,ar=arguments;if(!cal.loaded){cal.ns={};cal.q=cal.q||[];dc.head.appendChild(dc.createElement('script')).src=A;cal.loaded=true}if(ar[0]===L){const api=function(){p(api,arguments)},ns=ar[1];api.q=api.q||[];if(typeof ns==='string'){cal.ns[ns]=cal.ns[ns]||api;p(cal.ns[ns],ar);p(cal,['initNamespace',ns])}else p(cal,ar);return}p(cal,ar)}})(window,'https://app.cal.com/embed/embed.js','init');
Cal('init','fill',{origin:'https://app.cal.com'});Cal.ns.fill('inline',{elementOrSelector:z,calLink:'studioes/30min',config:{layout:'month_view',theme:'light'}});Cal.ns.fill('ui',{theme:'light',layout:'month_view',cssVarsPerTheme:{light:{'cal-brand':'#1A1A1A'}}});Cal.ns.fill('on',{action:'bookingSuccessful',callback:()=>compteur('rdv-confirme')})};
const ouvre=()=>{compteur('rdv-ouverture');d.showModal();charge()};document.addEventListener('click',e=>{if(H.dataset.apercu)return;const a=e.target.closest('[data-cal]');if(!a)return;e.preventDefault();ouvre()});d.addEventListener('click',e=>{if(e.target===d||e.target.closest('.rdv-f'))d.close()});if(location.hash==='#rdv'&&!H.dataset.apercu)ouvre();addEventListener('hashchange',()=>{if(location.hash==='#rdv'&&!H.dataset.apercu&&!d.open)ouvre()});d.addEventListener('close',()=>{if(location.hash==='#rdv')history.replaceState(history.state,'',location.pathname)})}

/* ---------------------------------------------------------------- taille d'écran */
let tm;addEventListener('resize',()=>{const w=innerWidth,h=innerHeight;if(w===vw&&Math.abs(h-vh)<140){vh=h;return}clearTimeout(tm);tm=setTimeout(()=>{vw=innerWidth;vh=innerHeight;H.style.setProperty('--dfil',diam()+'px');fil.mesure();mt.pose();mesMois()},140)});
addEventListener('load',()=>{mesMois();mt.pose()});
{const v=H.dataset.fixe||lu();if(H.dataset.fixe)choisit(v,true);else if(v==='e')choisit('e')}
/* ---- votre accord : relire, corriger, publier */
$$('.vd').forEach(z=>{const m=$('.vd-m',z),t=$('.vd-t',z),r=$('.vd-r',z),oui=$('[data-oui]',z),non=$('[data-non]',z),re=$('[data-re]',z),li=$$('.vd-l li',z);let j=0;const at=ms=>new Promise(o=>setTimeout(o,calme?0:ms)),att=li.map(l=>$('span',l).textContent);
non.addEventListener('click',async()=>{const k=++j;compteur('accord-correction',true);non.hidden=true;oui.disabled=true;r.textContent=z.dataset.mot;r.hidden=false;t.textContent='Fill corrige';z.classList.add('zo');await at(1500);if(k!==j)return;z.classList.add('co');await at(1500);if(k!==j)return;z.classList.remove('zo');t.textContent=z.dataset.rep+' Deux allers-retours sont compris.';oui.disabled=false});
oui.addEventListener('click',async()=>{const k=++j;compteur('accord-oui',true);oui.hidden=non.hidden=true;z.classList.remove('zo');z.classList.add('ok');t.textContent='Merci, tout part aux bonnes dates.';for(const l of li){await at(420);if(k!==j)return;l.classList.add('ok');const s=$('span',l);s.textContent=s.dataset.f}await at(500);if(k===j)re.hidden=false});
re.addEventListener('click',()=>{j++;z.classList.remove('ok','co','zo');li.forEach((l,i)=>{l.classList.remove('ok');$('span',l).textContent=att[i]});r.hidden=true;re.hidden=true;oui.hidden=non.hidden=false;oui.disabled=false;t.textContent='Votre réponse part d’ici. Essayez.'})});
/* ---- questions : on cherche un mot, les réponses se resserrent */
if($('#q-i')){const i=$('#q-i'),n=t=>t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[’\u00a0\u202f]/g,' '),d=$$('.q-g details').map(e=>({e,t:n(e.textContent)})),cs=$$('.qc'),r=$('.q-0');i.addEventListener('input',()=>{const m=n(i.value).split(/\s+/).filter(x=>x.length>1).map(x=>x.length>4?x.replace(/s$/,''):x);d.forEach(x=>{x.e.hidden=!m.every(y=>x.t.includes(y))});cs.forEach(c=>c.hidden=!$('details:not([hidden])',c));const k=d.filter(x=>!x.e.hidden);r.hidden=!!k.length;if(m.length&&k.length<4)k.forEach(x=>x.e.open=true);if(!m.length)d.forEach(x=>x.e.open=false);compteur('questions-recherche',true)})}
/* les petits dessins se tracent en arrivant à l'écran */
$$('.pic').forEach(p=>{if(calme)return p.classList.add('la');new IntersectionObserver((e,o)=>{if(e[0].isIntersecting){o.disconnect();p.classList.add('la')}},{threshold:.6}).observe(p)});
})();
