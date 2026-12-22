/* Fill : menu, pied de page et titre d'onglet, communs à toutes les pages */
(()=>{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)],calme=matchMedia('(prefers-reduced-motion: reduce)').matches;
const cl=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),mix=(a,b,t)=>a+(b-a)*t,io=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
const dit=t=>{const m=document.createElement('p');m.className='dit';m.setAttribute('role','status');m.textContent=t;document.body.append(m);requestAnimationFrame(()=>m.classList.add('vu'));setTimeout(()=>{m.classList.remove('vu');setTimeout(()=>m.remove(),500)},2600)};window.dit=dit;
{const h=$('.nb'),f=()=>h.classList.toggle('po',scrollY>260);addEventListener('scroll',f,{passive:true});f();
const m=$('.nm'),b=$('.nb');b.addEventListener('click',()=>{m.classList.remove('sort');m.showModal();b.setAttribute('aria-expanded','true')});
const ferme=()=>{if(!m.open)return;if(calme){m.close();return}m.classList.add('sort');setTimeout(()=>{m.close();m.classList.remove('sort')},320)};
m.addEventListener('close',()=>{b.setAttribute('aria-expanded','false')});m.addEventListener('cancel',e=>{e.preventDefault();ferme()});
m.addEventListener('click',e=>{if(e.target.closest('.nm-x')||e.target===m)ferme();else{const a=e.target.closest('a[href^="#"]');if(a)ferme()}})}

{const z=$('.ng'),sv=$('svg',z),l1=$('.ng-1',sv),l2=$('.ng-2',sv),q=$('.ng-q',sv),h=$('.ng-h',sv),bt=$('.ng-b',z),RP={x:1470,y:560};let t=0,ent=calme?1:0,px=RP.x,py=RP.y,anim=0,dr=null;
const dess=()=>{const a=cl(t*2),b=cl(t*2-1),e1=cl(ent*2),e2=cl(ent*2-1);l1.style.strokeDasharray=`${Math.max(0,e1-a)} 3`;l1.style.strokeDashoffset=-a;l1.style.opacity=e1-a>.004?1:0;l2.style.strokeDasharray=`${Math.max(0,e2-b)} 3`;l2.style.strokeDashoffset=-b;l2.style.opacity=e2-b>.004?1:0;
  q.style.opacity=ent>=1&&t<1?1:0;const dx=px-1318,dy=py-575,L=Math.hypot(dx,dy),mou=Math.max(0,1-L/520)*170;q.setAttribute('d',`M1318 575C${1318+dx*.25} ${575+dy*.25+mou*.55} ${px-dx*.3} ${py-dy*.3+mou} ${px} ${py}`);h.setAttribute('transform',`translate(${px} ${py}) rotate(${mix(-24,Math.atan2(dy,dx)*57.3-90,cl(L/520-.3))})`);h.style.opacity=q.style.opacity;
  z.classList.toggle('nu',t>=1)};
const va=(ct,d,f)=>{cancelAnimationFrame(anim);const a=t,x0=px,y0=py,s=performance.now();const p=n=>{const k=cl((n-s)/d),e=io(k);t=mix(a,ct,e);px=mix(x0,ct?1750:RP.x,e);py=mix(y0,ct?820:RP.y,e);dess();if(k<1)anim=requestAnimationFrame(p);else f&&f()};if(calme){t=ct;px=RP.x;py=RP.y;dess();f&&f()}else anim=requestAnimationFrame(p)};
const remet=()=>va(0,1200),nu=()=>{dit('Vous avez tiré sur le fil. On le recoud.');setTimeout(remet,2300)};
bt.addEventListener('click',()=>{if(dr?.m||t>0)return;va(1,1700,nu)});
const loc=e=>{const r=sv.getBoundingClientRect(),k=1560/r.width;return[(e.clientX-r.left)*k,(e.clientY-r.top)*k]};
bt.addEventListener('pointerdown',e=>{if(t>=1||calme)return;const[x,y]=loc(e);dr={x,y,m:0};cancelAnimationFrame(anim);try{bt.setPointerCapture(e.pointerId)}catch(_){}});
bt.addEventListener('pointermove',e=>{if(!dr||t>=1)return;const[x,y]=loc(e),d=Math.hypot(x-dr.x,y-dr.y);if(d>24)dr.m=1;if(dr.m){px=x;py=y;t=cl((d-60)/760);dess()}});
const fin=()=>{if(!dr)return;const m=dr.m;if(m){t>.55?va(1,500,nu):va(0,700)}setTimeout(()=>dr=null,0)};bt.addEventListener('pointerup',fin);bt.addEventListener('pointercancel',fin);
dess();if(!calme){const o=new IntersectionObserver(e=>{if(!e[0].isIntersecting)return;o.disconnect();const s=performance.now(),p=n=>{ent=io(cl((n-s)/1900));if(n-s>=1900)ent=1;dess();if(ent<1)requestAnimationFrame(p)};requestAnimationFrame(p)},{threshold:.45});o.observe(z)}}
{const t=document.title;document.addEventListener('visibilitychange',()=>document.title=document.hidden?'On garde le fil':t)}
})();
