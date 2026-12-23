/* Fill : menu, pied de page et titre d'onglet, communs à toutes les pages */
(()=>{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)],calme=matchMedia('(prefers-reduced-motion: reduce)').matches;
const cl=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),mix=(a,b,t)=>a+(b-a)*t,io=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
const dit=t=>{const m=document.createElement('p');m.className='dit';m.setAttribute('role','status');m.textContent=t;document.body.append(m);requestAnimationFrame(()=>m.classList.add('vu'));setTimeout(()=>{m.classList.remove('vu');setTimeout(()=>m.remove(),500)},2600)};window.dit=dit;
{const h=$('.nb');let dem=0;const f=()=>{dem=0;h.classList.toggle('po',scrollY>260);const r=h.getBoundingClientRect();let s=false;for(const e of document.elementsFromPoint(r.left+r.width/2,r.top+r.height/2)){if(e.closest('.nb,.nr,.dit'))continue;const c=(getComputedStyle(e).backgroundColor.match(/[\d.]+/g)||[]).map(Number);if(c.length<3||c.length>3&&c[3]<.5)continue;s=c[0]*.3+c[1]*.59+c[2]*.11<95;break}h.classList.toggle('inv',s);/* jamais posé sur un bouton à toucher */const x=r.left,y=r.top,w=r.width;h.classList.toggle('ec',y>innerHeight/2&&[[.1,.5],[.5,.1],[.5,.9],[.1,.15],[.1,.85],[.5,.5]].some(q=>document.elementsFromPoint(x+w*q[0],y+w*q[1]).some(e=>e.closest('main :is(.bt,button[type=submit])'))))},g=()=>{if(!dem)dem=requestAnimationFrame(f)};addEventListener('scroll',g,{passive:true});addEventListener('resize',g);addEventListener('load',g);g();
const m=$('.nmn'),b=$('.nb');b.addEventListener('click',()=>{m.classList.remove('sort');m.showModal();b.setAttribute('aria-expanded','true')});
const ferme=()=>{if(!m.open)return;if(calme){m.close();return}m.classList.add('sort');setTimeout(()=>{m.close();m.classList.remove('sort')},320)};
m.addEventListener('close',()=>{b.setAttribute('aria-expanded','false')});m.addEventListener('cancel',e=>{e.preventDefault();ferme()});
m.addEventListener('click',e=>{if(e.target.closest('.nm-x')||e.target===m)ferme();else{const a=e.target.closest('a[href^="#"]');if(a)ferme()}})}

{const z=$('.ng'),sv=$('svg',z),l1=$('.ng-1',sv),l2=$('.ng-2',sv),bt=$('.ng-b',z),RP={x:1318,y:575};let t=0,ent=calme?1:0,px=RP.x,py=RP.y,anim=0,dr=null;
const dess=()=>{const a=cl(t*2),b=cl(t*2-1),e1=cl(ent*2),e2=cl(ent*2-1);l1.style.strokeDasharray=`${Math.max(0,e1-a)} 3`;l1.style.strokeDashoffset=-a;l1.style.opacity=e1-a>.004?1:0;l2.style.strokeDasharray=`${Math.max(0,e2-b)} 3`;l2.style.strokeDashoffset=-b;l2.style.opacity=e2-b>.004?1:0;
  z.classList.toggle('nu',t>=1)};
const va=(ct,d,f)=>{cancelAnimationFrame(anim);const a=t,x0=px,y0=py,s=performance.now();const p=n=>{const k=cl((n-s)/d),e=io(k);t=mix(a,ct,e);px=mix(x0,ct?1750:RP.x,e);py=mix(y0,ct?820:RP.y,e);dess();if(k<1)anim=requestAnimationFrame(p);else f&&f()};if(calme){t=ct;px=RP.x;py=RP.y;dess();f&&f()}else anim=requestAnimationFrame(p)};
const remet=()=>va(0,1200),nu=()=>{dit('Vous avez tiré sur le fil. On le recoud.');setTimeout(remet,2300)};
bt.addEventListener('click',()=>{if(dr?.m||t>0)return;va(1,1700,nu)});
const loc=e=>{const r=sv.getBoundingClientRect(),k=1376/r.width;return[(e.clientX-r.left)*k,(e.clientY-r.top)*k]};
bt.addEventListener('pointerdown',e=>{if(t>=1||calme)return;const[x,y]=loc(e);dr={x,y,m:0};cancelAnimationFrame(anim);try{bt.setPointerCapture(e.pointerId)}catch(_){}});
bt.addEventListener('pointermove',e=>{if(!dr||t>=1)return;const[x,y]=loc(e),d=Math.hypot(x-dr.x,y-dr.y);if(d>24)dr.m=1;if(dr.m){px=x;py=y;t=cl((d-60)/760);dess()}});
const fin=()=>{if(!dr)return;const m=dr.m;if(m){t>.55?va(1,500,nu):va(0,700)}setTimeout(()=>dr=null,0)};bt.addEventListener('pointerup',fin);bt.addEventListener('pointercancel',fin);
dess();if(!calme){const o=new IntersectionObserver(e=>{if(!e[0].isIntersecting)return;o.disconnect();const s=performance.now(),p=n=>{ent=io(cl((n-s)/1900));if(n-s>=1900)ent=1;dess();if(ent<1)requestAnimationFrame(p)};requestAnimationFrame(p)},{threshold:.45});o.observe(z)}}
/* revenir où on en était : la page quittée et sa position sont gardées le temps de la visite */
{const b=$('.nr'),PG=window.FILPG||{ici:()=>location.pathname.replace(/index\.html$/,''),va:e=>{let r='';try{r=new URL(document.referrer).pathname.replace(/index\.html$/,'')}catch(_){}if(r===e.u&&history.length>1)history.back();else location.href=e.u}};
const NOM={formules:'Formules',relais:'Relais',exemples:'Créations',fonctionnement:'Méthode',ressources:'Ressources',collectivites:'Collectivités',entreprises:'Entreprises',contact:'Contact',questions:'Questions','outils-en-ligne':'Outils',diagnostic:'Estimer',demande:'Demande',simulateur:'Simulateur','diagnostic-express':'Bilan'};
const lit=()=>{try{return JSON.parse(sessionStorage.getItem('fil.pile')||'[]')}catch(_){return[]}},ecrit=p=>{try{sessionStorage.setItem('fil.pile',JSON.stringify(p.slice(-14)))}catch(_){}};
const nom=u=>{const k=u.replace(/\/$/,'').split('/').pop();return NOM[k]||(k===''||k==='accueil'?'Accueil':/ressources\//.test(u)?'Ressources':'Retour')};
const remet=y=>{let fini=false;const st=()=>fini=true;['wheel','touchstart','keydown'].forEach(e=>addEventListener(e,st,{once:true,passive:true}));for(const d of[0,140,420,900,1500])setTimeout(()=>{if(!fini&&Math.abs(scrollY-y)>2)scrollTo({top:y,behavior:'instant'})},d)};
const arrive=(v)=>{const u=PG.ici();let p=lit();if(p.length&&p[p.length-1].u===u){const e=p.pop();ecrit(p);if(!v&&e.y>40)remet(e.y)}const d=p[p.length-1];b.hidden=!d||d.u===u;if(d){$('span',b).textContent=nom(d.u);b.setAttribute('aria-label','Revenir à la page précédente : '+nom(d.u))}};
arrive();addEventListener('pageshow',e=>{if(e.persisted)arrive(true)});
document.addEventListener('click',e=>{const a=e.target.closest('a[href]');if(!a||a.target==='_blank'||a.hasAttribute('download')||e.metaKey||e.ctrlKey||e.shiftKey)return;const h=a.getAttribute('href');if(/^(#|mailto:|tel:)/.test(h)||a.origin!==location.origin&&!/^\./.test(h))return;const p=lit(),u=PG.ici();if(p.length&&p[p.length-1].u===u)p.pop();p.push({u,y:Math.round(scrollY)});ecrit(p)},true);
const po=()=>b.classList.toggle('po',scrollY>260);addEventListener('scroll',po,{passive:true});po();
b.addEventListener('click',()=>{const p=lit();if(p.length)PG.va(p[p.length-1])})}
{const t=document.title;document.addEventListener('visibilitychange',()=>document.title=document.hidden?'On garde le fil':t)}
})();
