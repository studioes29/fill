// cordelette de coton : trois brins, chacun fait de fils, chacun fait de fibres. Relief calcule, lumiere rasante, ombres propres.
#include <math.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
static inline float cl(float x){return x<0?0:x>1?1:x;}
static inline uint32_t hs(uint32_t x){x^=x>>16;x*=0x7feb352d;x^=x>>15;x*=0x846ca68b;x^=x>>16;return x;}
static inline float rn(int a,int b){return hs(a*73856093u^b*19349663u)*(1.f/4294967296.f);}
static float vn(float x,int s){int i=(int)floorf(x);float f=x-i;f=f*f*(3-2*f);return rn(i,s)*(1-f)+rn(i+1,s)*f;}
static float vn2(float x,float y,int s){int j=(int)floorf(y);float f=y-j;f=f*f*(3-2*f);return vn(x,s+j*131)*(1-f)+vn(x,s+j*131+131)*f;}
#define TAU 6.2831853f
// relief a l'abscisse s (en rayons) et au decalage d (-1..1) ; dir = direction locale des fibres (pente laterale)
static float relief(float s,float d,float P,float*dir,float*oc,float*fil){
 float best=-9;const float c=.47f;float gros=1.f+.07f*(vn(s*.16f,7)-.5f)*2.f;
 for(int k=0;k<3;k++){float a=TAU*(s/P+k/3.f)+.35f*(vn(s*.35f,20+k)-.5f);float o=c*cosf(a),z=c*sinf(a);float r=(.545f+.05f*(vn(s*.5f,40+k)-.5f))*gros;float x=(d-o)/r;if(fabsf(x)>=1)continue;
  float base=sqrtf(1-x*x);float ph=asinf(x);                      // angle autour du brin
  float t=ph*3.4f+s*1.55f+.6f*(vn(s*.8f,60+k)-.5f);               // fils : helice serree dans l'autre sens
  float y=t-floorf(t)-.5f;int id=(int)floorf(t);float yarn=sqrtf(fmaxf(0,1-3.1f*y*y));
  float fb=vn2(s*2.6f+id*7.7f,t*9.f+rn(id,3)*40.f,90+k)-.5f;float fb2=vn2(s*7.f,t*23.f,190+k)-.5f;
  float h=z+r*base*(1.f+.115f*(yarn-.8f)+.075f*fb+.04f*fb2);if(h>best){best=h;*dir=-TAU*c*sinf(a)/P*.55f-.62f*cosf(ph);*oc=yarn;*fil=rn(id,k*17+5)+.5f*fb;}}
 return best;}
void fil(int W,int H,float x0,float y1,float px,int n,const float*p,float R,float pas,const float*alb,const float*L0,uint8_t*rgb,float*arc,float*D){
 for(long i=0;i<(long)W*H;i++){arc[i]=-1;D[i]=9;}float Rm=R*1.10f;
 for(int i=0;i<n-1;i++){float ax=p[3*i],ay=p[3*i+1],bx=p[3*i+3],by=p[3*i+4],sa=p[3*i+2],sb=p[3*i+5];float ex=bx-ax,ey=by-ay,l2=ex*ex+ey*ey;if(l2<1e-12f)continue;
  int u0=(int)((fminf(ax,bx)-Rm-x0)*px),u1=(int)((fmaxf(ax,bx)+Rm-x0)*px)+1,v0=(int)((y1-fmaxf(ay,by)-Rm)*px),v1=(int)((y1-fminf(ay,by)+Rm)*px)+1;if(u0<0)u0=0;if(v0<0)v0=0;if(u1>W-1)u1=W-1;if(v1>H-1)v1=H-1;
  for(int v=v0;v<=v1;v++)for(int u=u0;u<=u1;u++){float X=x0+(u+.5f)/px,Y=y1-(v+.5f)/px;float t=((X-ax)*ex+(Y-ay)*ey)/l2;t=t<0?0:t>1?1:t;float dx=X-ax-t*ex,dy=Y-ay-t*ey;float d=sqrtf(dx*dx+dy*dy);if(d>Rm||d>=fabsf(D[(long)v*W+u]))continue;long q=(long)v*W+u;arc[q]=sa+t*(sb-sa);D[q]=(ex*dy-ey*dx)>0?d:-d;}}
 float ln=1/sqrtf(L0[0]*L0[0]+L0[1]*L0[1]+L0[2]*L0[2]);float L[3]={L0[0]*ln,L0[1]*ln,L0[2]*ln};float P=pas;
 #pragma omp parallel for schedule(dynamic,32)
 for(int v=0;v<H;v++)for(int u=0;u<W;u++){long q=(long)v*W+u;if(arc[q]<0){for(int z=0;z<3;z++)rgb[3*q+z]=(uint8_t)alb[6+z];continue;}
  float s=arc[q]/R,d=D[q]/R;int i=0,j=n-1;while(j-i>1){int m=(i+j)/2;if(p[3*m+2]<=arc[q])i=m;else j=m;}float tx=p[3*i+3]-p[3*i],ty=p[3*i+4]-p[3*i+1],tl=1/sqrtf(tx*tx+ty*ty+1e-12f);tx*=tl;ty*=tl;float nx=-ty,ny=tx;
  float dir,oc,fi,a,b,c_;float h=relief(s,d,P,&dir,&oc,&fi);if(h<-5){arc[q]=-1;for(int z=0;z<3;z++)rgb[3*q+z]=(uint8_t)alb[6+z];continue;}
  float e=.75f/(px*R);if(e<.012f)e=.012f;float h1=relief(s+e,d,P,&a,&b,&c_),h2=relief(s-e,d,P,&a,&b,&c_),h3=relief(s,d+e,P,&a,&b,&c_),h4=relief(s,d-e,P,&a,&b,&c_);if(h1<-5)h1=h;if(h2<-5)h2=h;if(h3<-5)h3=h-.9f*e*3;if(h4<-5)h4=h-.9f*e*3;
  float gs=(h1-h2)/(2*e),gd=(h3-h4)/(2*e);gs=fmaxf(-3,fminf(3,gs));gd=fmaxf(-4,fminf(4,gd));
  float N[3]={-gs*tx-gd*nx,-gs*ty-gd*ny,1};float nn=1/sqrtf(N[0]*N[0]+N[1]*N[1]+1);N[0]*=nn;N[1]*=nn;N[2]*=nn;
  // ombre propre : on remonte vers la lumiere dans le relief
  float ls=L[0]*tx+L[1]*ty,ld=L[0]*nx+L[1]*ny;float sh=1;for(int k=1;k<=9;k++){float g=k*.085f;float hh=relief(s+ls*g,d+ld*g,P,&a,&b,&c_);if(hh<-5)continue;float o=hh-(h+L[2]*g+.02f);if(o>0){float w=1-cl(o*7.f)*.85f;if(w<sh)sh=w;}}
  float env=sqrtf(fmaxf(0,1.02f-d*d));float ao=cl(.30f+1.05f*(h-.42f*env)/(.75f*env+.12f));ao=.34f+.66f*ao;ao*=.80f+.20f*oc;
  float df=N[0]*L[0]+N[1]*L[1]+N[2]*L[2];float wr=cl((df+.28f)/1.28f);       // le coton diffuse
  // reflet doux le long des fibres
  float F[3]={tx+nx*dir,ty+ny*dir,0};float fl=1/sqrtf(F[0]*F[0]+F[1]*F[1]);F[0]*=fl;F[1]*=fl;float tl_=F[0]*L[0]+F[1]*L[1];float sp=powf(fmaxf(0,sqrtf(1-tl_*tl_)*sqrtf(1.f)-0.f),18)*.5f*cl(df*1.5f);
  float ton=1.f+.13f*(fi-.5f)+.05f*(vn(s*.09f,5)-.5f);float bord=.62f+.38f*cl(env*1.7f);
  for(int z=0;z<3;z++){float am=(z==2?.30f:z==1?.265f:.25f);float I=(am*ao+.98f*wr*(.22f+.78f*sh))*bord*(.72f+.28f*ao);float w=alb[z]*ton;float V=w*I*(1+(1-ao)*(z==0?.10f:z==2?-.10f:0))+.035f*sp*sh;V=V<.0031308f?12.92f*V:1.055f*powf(V,1/2.4f)-.055f;rgb[3*q+z]=(uint8_t)(cl(V)*255+.5f);}
 }}
