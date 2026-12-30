/* L'atelier d'affiches de Studio ES : un événement, un monde graphique, une composition tirée de son titre et de sa date.
   Tout est dessiné ici, en aplats, dans le navigateur. Aucune image générée, aucun modèle partagé. */
'use strict';
const PI=Math.PI,TAU=PI*2;
const hache=s=>{let h=2166136261;for(const c of s){h^=c.codePointAt(0);h=Math.imul(h,16777619)}return h>>>0};
const alea=s=>{let a=s>>>0;const f=()=>{a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};f.e=(a,b)=>a+(b-a)*f();f.i=(a,b)=>Math.floor(f.e(a,b+1));f.p=L=>L[Math.floor(f()*L.length)];f.m=L=>{L=L.slice();for(let i=L.length-1;i>0;i--){const j=Math.floor(f()*(i+1));[L[i],L[j]]=[L[j],L[i]]}return L};return f};
const PAP='#F4EEDF',NOIR='#171513';
const lumi=h=>{const v=i=>{const c=parseInt(h.slice(i,i+2),16)/255;return c<=.03928?c/12.92:((c+.055)/1.055)**2.4};return .2126*v(1)+.7152*v(3)+.0722*v(5)};
const contraste=(a,b)=>{const x=lumi(a),y=lumi(b);return(Math.max(x,y)+.05)/(Math.min(x,y)+.05)};
/* sur une couleur, l'encre qui se lit : d'abord celles de la palette, sinon papier ou noir */
const lisible=(fond,L)=>{const O=[...(L||[]),PAP,NOIR].map(c=>[c,contraste(fond,c)]);const b=O.find(o=>o[1]>=5);return b?b[0]:O.sort((x,y)=>y[1]-x[1])[0][0]};
const fonte=(g,f,s)=>{g.font=`${s}px ${f}`};
const mes=(g,t)=>g.measureText(t).width;
/* un titre composé : on essaie toutes les coupes, on garde la plus grande qui tient, sans mot isolé trop court */
function composer(g,txt,f,W,H,o={}){const lh=o.lh||.98,PM=/^(l[eao]s?|une?|des?|du|à|au|aux|en|et|ou|de|sur|sous|pour|par|chez)$/i,M=(o.cap?txt.toUpperCase():txt).replace(/ ([?!:;»])/g,'\u00a0$1').split(/ +/).filter(Boolean).reduce((A,m)=>{const d=A[A.length-1];if(d&&PM.test(d.split('\u00a0').pop()))A[A.length-1]=d+'\u00a0'+m;else A.push(m);return A},[]).map(x=>x.replace(/\u00a0/g,' ')),n=M.length;fonte(g,f,100);const l=(a,b)=>mes(g,M.slice(a,b).join(' '));let best=null;
 for(let k=1;k<=Math.min(n,o.max||5);k++){const D=Array.from({length:k+1},()=>Array(n+1).fill(1e9)),P=Array.from({length:k+1},()=>Array(n+1).fill(0));D[0][0]=0;for(let c=1;c<=k;c++)for(let j=c;j<=n;j++)for(let i=c-1;i<j;i++){const v=Math.max(D[c-1][i],l(i,j));if(v<D[c][j]){D[c][j]=v;P[c][j]=i}}
  const L=[];for(let c=k,j=n;c>0;c--){const i=P[c][j];L.unshift(M.slice(i,j).join(' '));j=i}const s=Math.min(W/D[k][n]*100,H/(k*lh),o.smax||1e9);if(!best||s>best.s*1.02)best={L,s}}
 fonte(g,f,best.s);best.f=f;best.lh=lh;best.w=Math.max(...best.L.map(t=>mes(g,t)));const m=g.measureText('HEÉ');best.cap=g.measureText('H').actualBoundingBoxAscent;best.h=(best.L.length-1)*best.s*lh+best.cap;return best}
/* y = haut des capitales de la première ligne */
function poser(g,b,x,y,col,al='left'){fonte(g,b.f,b.s);g.fillStyle=col;g.textBaseline='alphabetic';g.textAlign=al;b.L.forEach((t,i)=>g.fillText(t,x,y+b.cap+i*b.s*b.lh));g.textAlign='left'}
/* chaque ligne remplit la largeur : le corps change, la justification est parfaite */
function justifier(g,L,f,x,y,W,col,ec=.13,smax=1e9){g.textAlign='left';g.textBaseline='alphabetic';let Y=y;for(const t of L){fonte(g,f,100);let m=g.measureText(t),w=m.actualBoundingBoxLeft+m.actualBoundingBoxRight,s=Math.min(smax,W/w*100);fonte(g,f,s);const c=g.measureText('H').actualBoundingBoxAscent;m=g.measureText(t);g.fillStyle=col;g.fillText(t,x+m.actualBoundingBoxLeft,Y+c);Y+=c+s*ec}return Y}
const lignes=(g,t,W)=>{const o=[];for(const p of String(t).split('\n')){let l='';for(const m of p.replace(/ ([?!:;»€])/g,'\u00a0$1').replace(/(\d) (\d{3})/g,'$1\u00a0$2').replace(/(\d) h/g,'$1\u00a0h').replace(/\b0\d( \d\d){4}\b/g,z=>z.replace(/ /g,'\u00a0')).split(/ +/)){const e=l?l+' '+m:m;if(!l||mes(g,e)<=W)l=e;else{o.push(l);l=m}}if(l)o.push(l)}return o};
/* un papier et une encre : grain léger, tiré une fois */
let GR=null;function grain(g,W,H,k,force=1){if(!GR){GR=document.createElement('canvas');GR.width=GR.height=512;const q=GR.getContext('2d'),d=q.createImageData(512,512),r=alea(7);for(let i=0;i<d.data.length;i+=4){const v=r();d.data[i]=244;d.data[i+1]=238;d.data[i+2]=223;d.data[i+3]=v>.955?115:v>.80?26:0}q.putImageData(d,0,0)}g.save();g.globalAlpha=force;g.scale(k,k);g.fillStyle=g.createPattern(GR,'repeat');g.fillRect(0,0,W/k,H/k);g.restore()}
/* une encre en plus : multiplier, avec un très léger décalage de calage */
function encre(g,f,dx=0,dy=0){g.save();g.globalCompositeOperation='multiply';g.translate(dx,dy);f();g.restore()}
const rond=(g,x,y,r,c)=>{g.fillStyle=c;g.beginPath();g.arc(x,y,r,0,TAU);g.fill()};
const poly=(g,P,c)=>{g.fillStyle=c;g.beginPath();P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]));g.closePath();g.fill()};
const rr=(g,x,y,w,h,r,c)=>{g.fillStyle=c;g.beginPath();g.roundRect(x,y,w,h,r);g.fill()};
/* la date en grand et les informations, calées sur la même ligne de base ; plusieurs façons de les poser */
const cap1=t=>t?t[0].toUpperCase()+t.slice(1):t;
function pied(g,I,z,col,k,f='X8'){const{x,y,w,h}=z,u=w/900;g.textAlign='left';g.textBaseline='alphabetic';g.fillStyle=col;const sig=()=>{fonte(g,'T5',15*u);g.fillText('Affiche : Ewen Soupault, Studio ES, studioes.fr',x,y+h)};
 const B=[[I.h,I.lieu].filter(Boolean).join(', '),I.ville].filter(Boolean),R=[I.detail].filter(Boolean),bas=y+h-34*u;
 const para=(X,W,Y0,H)=>{let s=30*u,o;for(;;){fonte(g,'T7',s);const a=B.flatMap(t=>lignes(g,t,W));fonte(g,'T5',s);const b=R.flatMap(t=>lignes(g,t,W)),c=I.orga?lignes(g,I.orga,W):[];o={a,b,c,n:a.length+(b.length?b.length+.45:0)+(c.length?c.length+.45:0)};if(o.n*s*1.22<=H||s<15*u)break;s*=.96}let Y=Y0+s*.78;const l=s*1.22;fonte(g,'T7',s);o.a.forEach(t=>{g.fillText(t,X,Y);Y+=l});fonte(g,'T5',s);if(o.b.length){Y+=l*.45;o.b.forEach(t=>{g.fillText(t,X,Y);Y+=l})}if(o.c.length){Y+=l*.45;o.c.forEach(t=>{g.fillText(t,X,Y);Y+=l})}};
 if(k===0){ /* le jour et le mois à gauche, le quantième en énorme, le reste à droite */
  const H=bas-y;fonte(g,f,100);const c=g.measureText('8').actualBoundingBoxAscent/100;let s=Math.min(H*.98/c,w*.315/(mes(g,I.n)/100));fonte(g,f,s);const m=g.measureText(I.n);g.fillText(I.n,x+m.actualBoundingBoxLeft,y+c*s);const X=x+m.actualBoundingBoxLeft+m.actualBoundingBoxRight+26*u;const lw=x+w*.565-X,ff=f==='X8'?'C8':f;fonte(g,ff,100);const es=Math.min(56*u,lw/Math.max(mes(g,cap1(I.j)),mes(g,I.m))*100);fonte(g,ff,es);const ec=g.measureText('H').actualBoundingBoxAscent;g.fillText(cap1(I.j),X,y+ec);g.fillText(I.m,X,y+ec+es*1.04);para(x+w*.60,w*.40,y,H)}
 else if(k===1){ /* la date sur toute la largeur, puis deux colonnes */
  const t=[cap1(I.j),I.n,I.m].join(' ');fonte(g,f,100);const s=Math.min(w/mes(g,t)*100,(bas-y)*.42/.72);fonte(g,f,s);const c=g.measureText('H').actualBoundingBoxAscent;g.fillText(t,x-g.measureText(t).actualBoundingBoxLeft*0,y+c);const Y=y+c+34*u,H=bas-Y;const S=(X,W,A,G)=>{let q=32*u,o;for(;;){fonte(g,G?'T7':'T5',q);o=A.flatMap(t=>lignes(g,t,W));if(o.length*q*1.22<=H||q<15*u)break;q*=.96}let yy=Y+q*.78;o.forEach(t=>{g.fillText(t,X,yy);yy+=q*1.22})};S(x,w*.46,[...B,I.orga].filter(Boolean),1);S(x+w*.52,w*.48,R,0)}
 else{ /* la date en pile, serrée, puis une colonne */
  const L=[cap1(I.j),I.n+' '+I.m],H=bas-y;const e=composer(g,L[1],f,w*.50,H*.42,{max:1});const s=Math.min(e.s,w*.50/((fonte(g,f,100),mes(g,L[0]))/100));fonte(g,f,s);const c=g.measureText('H').actualBoundingBoxAscent;g.fillText(L[0],x,y+c);g.fillText(L[1],x,y+c+s*1.0);if(I.h){fonte(g,f,s);g.fillText(I.h,x,y+c+s*2.0<bas+2?y+c+s*2.0:-999)}para(x+w*.56,w*.44,y,H)}
 sig()}
