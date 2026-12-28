// lancer de rayons pour cartes : une passe = un instant, un point de lentille ; accumulation
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <omp.h>
#define ST 40
typedef struct{int w,h,n;uint8_t*m[12];int mw[12],mh[12];}Tex;
static Tex T[256];static int ALT[256];static float*AL2=0;void set_alt(int a,int b){ALT[a]=b+1;}void set_al2(float*p){AL2=p;}static float LIN[256];typedef struct{int w,h;uint8_t*d;}Msk;static Msk MS[256];static int init=0;static float NO[256][256][2];
static inline float cl(float x,float a,float b){return x<a?a:x>b?b:x;}
static inline uint32_t hs(uint32_t x){x^=x>>16;x*=0x7feb352d;x^=x>>15;x*=0x846ca68b;x^=x>>16;return x;}
static inline float rf(uint32_t*s){*s=*s*1664525u+1013904223u;return ((*s)>>8)*(1.f/16777216.f);}
void start(){for(int i=0;i<256;i++){float c=i/255.f;LIN[i]=c<=.04045f?c/12.92f:powf((c+.055f)/1.055f,2.4f);}
 uint32_t s=77;static float a[256][256];for(int i=0;i<256;i++)for(int j=0;j<256;j++)a[i][j]=rf(&s);
 for(int k=0;k<2;k++){static float b[256][256];for(int i=0;i<256;i++)for(int j=0;j<256;j++){float q=0;for(int u=-1;u<2;u++)for(int v=-1;v<2;v++)q+=a[(i+u)&255][(j+v)&255];b[i][j]=q/9;}memcpy(a,b,sizeof a);}
 for(int i=0;i<256;i++)for(int j=0;j<256;j++){NO[i][j][0]=a[i][(j+1)&255]-a[i][(j-1)&255];NO[i][j][1]=a[(i+1)&255][j]-a[(i-1)&255][j];}init=1;}
void set_tex(int id,int w,int h,const uint8_t*d){Tex*t=&T[id];if(t->w!=w||t->h!=h){for(int i=0;i<t->n;i++)free(t->m[i]);t->n=0;int a=w,b=h;while(t->n<11){t->m[t->n]=malloc((size_t)a*b*3);t->mw[t->n]=a;t->mh[t->n]=b;t->n++;if(a<8||b<8)break;a/=2;b/=2;}t->w=w;t->h=h;}
 memcpy(t->m[0],d,(size_t)w*h*3);for(int l=1;l<t->n;l++){int a=t->mw[l],b=t->mh[l],pw=t->mw[l-1];uint8_t*p=t->m[l-1],*q=t->m[l];
 #pragma omp parallel for
 for(int y=0;y<b;y++)for(int x=0;x<a;x++)for(int c=0;c<3;c++){float s=LIN[p[(2*y*pw+2*x)*3+c]]+LIN[p[(2*y*pw+2*x+1)*3+c]]+LIN[p[((2*y+1)*pw+2*x)*3+c]]+LIN[p[((2*y+1)*pw+2*x+1)*3+c]];s*=.25f;s=s<=.0031308f?12.92f*s:1.055f*powf(s,1/2.4f)-.055f;q[(y*a+x)*3+c]=(uint8_t)(cl(s,0,1)*255+.5f);}}}
static inline void smp(const Tex*t,float u,float v,float lod,float*o){int l=(int)cl(lod,0,t->n-1);int w=t->mw[l],h=t->mh[l];const uint8_t*m=t->m[l];float x=cl(u,0,1)*w-.5f,y=cl(v,0,1)*h-.5f;x=cl(x,0,w-1.001f);y=cl(y,0,h-1.001f);int i=(int)x,j=(int)y;float a=x-i,b=y-j;const uint8_t*p=m+(j*w+i)*3,*q=p+w*3;for(int c=0;c<3;c++)o[c]=(LIN[p[c]]*(1-a)+LIN[p[c+3]]*a)*(1-b)+(LIN[q[c]]*(1-a)+LIN[q[c+3]]*a)*b;}
void set_mask(int id,int w,int h,const uint8_t*d){Msk*m=&MS[id];m->d=realloc(m->d,(size_t)w*h);memcpy(m->d,d,(size_t)w*h);m->w=w;m->h=h;}
static inline int trou(const float*B,const float*l){const Msk*m=&MS[(int)B[37]-1];int x=(int)((.5f+l[0]/(2*B[12]))*m->w),y=(int)((.5f-l[1]/(2*B[13]))*m->h);x=x<0?0:x>=m->w?m->w-1:x;y=y<0?0:y>=m->h?m->h-1:y;return m->d[(size_t)y*m->w+x]<128;}
static inline int hit(const float*B,const float*o,const float*d,float tmax,float*tt,int*face,float*l){
 float a[3]={o[0]-B[9],o[1]-B[10],o[2]-B[11]};float tn=1e-4f,tf=tmax;int f=-1;float L[3],D[3];
 for(int k=0;k<3;k++){const float*x=B+3*k;L[k]=a[0]*x[0]+a[1]*x[1]+a[2]*x[2];D[k]=d[0]*x[0]+d[1]*x[1]+d[2]*x[2];
  float inv=1.f/(fabsf(D[k])<1e-9f?1e-9f:D[k]);float t0=(-B[12+k]-L[k])*inv,t1=(B[12+k]-L[k])*inv;int s=0;if(t0>t1){float q=t0;t0=t1;t1=q;s=1;}
  if(t0>tn){tn=t0;f=k*2+s;}if(t1<tf)tf=t1;if(tn>tf)return 0;}
 if(f<0)return 0;for(int k=0;k<3;k++)l[k]=L[k]+D[k]*tn;if(B[37]>0&&((f>>1)!=2||trou(B,l)))return 0;
 if(B[25]>0){float X=fabsf(l[0]+B[28])-(B[26]-B[25]),Y=fabsf(l[1]+B[29])-(B[27]-B[25]);if(X>0&&Y>0&&X*X+Y*Y>B[25]*B[25]){float r=B[25],cx=(l[0]+B[28]>0?1:-1)*(B[26]-r)-B[28],cy=(l[1]+B[29]>0?1:-1)*(B[27]-r)-B[29];float ox=L[0]-cx,oy=L[1]-cy,qa=D[0]*D[0]+D[1]*D[1],qb=ox*D[0]+oy*D[1],qc=ox*ox+oy*oy-r*r,q=qb*qb-qa*qc;if(q<0||qa<1e-12f)return 0;float t=(-qb-sqrtf(q))/qa;if(t<=1e-4f||t>=tmax)return 0;float z=L[2]+D[2]*t;if(fabsf(z)>B[14])return 0;l[0]=(L[0]+D[0]*t-cx)/r;l[1]=(L[1]+D[1]*t-cy)/r;l[2]=0;*tt=t;*face=6;return 1;}}
 *tt=tn;*face=f;return 1;}
#define GX 64
#define GY 96
#define ML 40
static float HP=-99,HQ=0;void set_holo(float a,float b){HP=a;HQ=b;}
static uint8_t SG[GY][GX][ML],AG[GY][GX][ML];static uint8_t SN[GY][GX],AN[GY][GX];
static float gx0,gy0,gs;
static void ins(uint8_t G[GY][GX][ML],uint8_t N[GY][GX],float x0,float x1,float y0,float y1,int id){int a=(int)floorf((x0-gx0)/gs),b=(int)floorf((x1-gx0)/gs),c=(int)floorf((y0-gy0)/gs),d=(int)floorf((y1-gy0)/gs);if(a<0)a=0;if(c<0)c=0;if(b>GX-1)b=GX-1;if(d>GY-1)d=GY-1;for(int y=c;y<=d;y++)for(int x=a;x<=b;x++)if(N[y][x]<ML)G[y][x][N[y][x]++]=id;}
// cam: C[3], X[3], Y[3], F[3](vers la scene), foc, lens, focus ; li : Lc[3], Lx[3], Ly[3], key[3], amb[3], spot x,y,r, spotmin, gobo, gobx, goby, softbox cx,cy, sz, rad
void passe(int W,int H,int nb,const float*B,const float*cam,const float*li,const float*tab,int pass,int npass,uint32_t seed,float*alb,float*irr,float*spe,float*gui){
 const float*C=cam,*X=cam+3,*Y=cam+6,*F=cam+9;float foc=cam[12],lens=cam[13],fd=cam[14];
 int TW=(W+31)/32,TH=(H+31)/32;static uint8_t*TL=0;static int*TN=0;static int cap=0;static float*AOB=0;static size_t acap=0;if(acap<(size_t)W*H){acap=(size_t)W*H;AOB=realloc(AOB,acap*4);}if(cap<TW*TH){cap=TW*TH;TL=realloc(TL,cap*64);TN=realloc(TN,cap*sizeof(int));}memset(TN,0,TW*TH*sizeof(int));
 memset(SN,0,sizeof SN);memset(AN,0,sizeof AN);gs=fd/1.62f/42.f;if(gs<1.f)gs=1.f;gx0=C[0]+F[0]*fd-GX*gs/2.f;gy0=C[1]+F[1]*fd-GY*gs/2.f;
 float ld[2]={(li[0]-(C[0]+F[0]*fd))/li[2],(li[1]-(C[1]+F[1]*fd))/li[2]};
 for(int i=0;i<nb;i++){const float*b=B+i*ST;float x0=1e9,x1=-1e9,y0=1e9,y1=-1e9,u0=1e9,u1=-1e9,v0=1e9,v1=-1e9,zm=-1e9,zn=1e9;int beh=0;
  for(int k=0;k<8;k++){float p[3];float a=(k&1?1:-1)*b[12],c=(k&2?1:-1)*b[13],e=(k&4?1:-1)*b[14];for(int q=0;q<3;q++)p[q]=b[9+q]+a*b[q]+c*b[3+q]+e*b[6+q];
   if(p[0]<x0)x0=p[0];if(p[0]>x1)x1=p[0];if(p[1]<y0)y0=p[1];if(p[1]>y1)y1=p[1];if(p[2]>zm)zm=p[2];if(p[2]<zn)zn=p[2];
   float r[3]={p[0]-C[0],p[1]-C[1],p[2]-C[2]};float z=r[0]*F[0]+r[1]*F[1]+r[2]*F[2];if(z<.3f){beh=1;continue;}float sx=W*.5f+foc*(r[0]*X[0]+r[1]*X[1]+r[2]*X[2])/z,sy=H*.5f-foc*(r[0]*Y[0]+r[1]*Y[1]+r[2]*Y[2])/z;if(sx<u0)u0=sx;if(sx>u1)u1=sx;if(sy<v0)v0=sy;if(sy>v1)v1=sy;}
  if(beh){u0=v0=0;u1=W;v1=H;}float m=6+lens*foc*.12f;int a=(int)floorf((u0-m)/32),e=(int)floorf((u1+m)/32),c=(int)floorf((v0-m)/32),d=(int)floorf((v1+m)/32);if(a<0)a=0;if(c<0)c=0;if(e>TW-1)e=TW-1;if(d>TH-1)d=TH-1;
  for(int y=c;y<=d;y++)for(int x=a;x<=e;x++){int q=y*TW+x;if(TN[q]<64)TL[q*64+TN[q]++]=i;}
  if(b[16]<-1.5f)continue;float dx=ld[0]*zm,dy=ld[1]*zm,mg=.15f+zm*.35f;ins(SG,SN,(dx>0?x0-dx:x0)-mg,(dx>0?x1:x1-dx)+mg,(dy>0?y0-dy:y0)-mg,(dy>0?y1:y1-dy)+mg,i);
  if(zn<3.f)ins(AG,AN,x0-1.5f,x1+1.5f,y0-1.5f,y1+1.5f,i);}
 float jx=(pass*.754877666f)-floorf(pass*.754877666f),jy=(pass*.569840296f)-floorf(pass*.569840296f);
 float st=(pass+.5f)/npass;
 #pragma omp parallel for schedule(dynamic,8)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){uint32_t s=hs(x+y*W*1u+seed*7919u);s=hs(s+pass*2654435u);
  float bn=(hs(x*73856093u^y*19349663u)>>8)*(1.f/16777216.f);
  float px=x+jx+(rf(&s)-.5f)*.25f,py=y+jy+(rf(&s)-.5f)*.25f;float a=(px-W*.5f)/foc,b=(H*.5f-py)/foc;float d[3],o[3]={C[0],C[1],C[2]};
  for(int k=0;k<3;k++)d[k]=F[k]+a*X[k]+b*Y[k];
  if(lens>0){float r=lens*sqrtf(st),t=6.2831853f*(pass*.61803399f+rf(&s)*.22f);float lx=r*cosf(t),ly=r*sinf(t);for(int k=0;k<3;k++){float p=C[k]+d[k]*fd;o[k]=C[k]+lx*X[k]+ly*Y[k];d[k]=(p-o[k])/fd;}}
  float dn=1.f/sqrtf(d[0]*d[0]+d[1]*d[1]+d[2]*d[2]);d[0]*=dn;d[1]*=dn;d[2]*=dn;
  float t=d[2]<-1e-4f?-o[2]/d[2]:1e9f;int id=-1,fc=4;float l[3]={0};int q=(y>>5)*TW+(x>>5);
  for(int i=0;i<TN[q];i++){int k=TL[q*64+i];float tt,L[3];int f;if(hit(B+k*ST,o,d,t,&tt,&f,L)){t=tt;id=k;fc=f;l[0]=L[0];l[1]=L[1];l[2]=L[2];}}
  if(t>1e8f)t=400;float P[3]={o[0]+d[0]*t,o[1]+d[1]*t,o[2]+d[2]*t},N[3]={0,0,1},A[3],gl=.0f,foil=0,ro=.25f;float NS[3];
  float HC[3]={0,0,0};float A2[3];int DEUX=0;float px_u=t/foc;// taille d'un pixel en unites
  if(id<0){float u=P[0]*22.f,v=P[1]*22.f;int i=(int)floorf(u),j=(int)floorf(v);const float*n=NO[j&255][i&255];float fa=cl(.03f/px_u,0,1);N[0]=n[0]*.55f*fa;N[1]=n[1]*.55f*fa;A[0]=tab[0];A[1]=tab[1];A[2]=tab[2];gl=.35f;ro=.5f;}
  else{const float*b=B+id*ST;int ax=fc>>1;float sg=(fc&1)?1:-1;if(ax<3)for(int k=0;k<3;k++)N[k]=b[3*ax+k]*sg;else for(int k=0;k<3;k++)N[k]=b[k]*l[0]+b[3+k]*l[1];
   if(ax==2){int back=sg<0;const float*uv=b+(back?21:17);int tx=(int)b[back?16:15];float u=uv[0]+uv[1]*l[0],v=uv[2]+uv[3]*l[1];
     if(tx>=0){Tex*tt=&T[tx];float c=fabsf(d[0]*N[0]+d[1]*N[1]+d[2]*N[2]);float ps=px_u*fabsf(uv[1])*tt->w/sqrtf(c>.15f?c:.15f);float ld=log2f(ps>1e-4f?ps:1e-4f)-.35f;smp(tt,u,v,ld,A);if(ALT[tx]){smp(&T[ALT[tx]-1],u,v,ld,A2);DEUX=back?(fabsf(A2[0]-A[0])+fabsf(A2[1]-A[1])+fabsf(A2[2]-A[2])>.006f):1;}}
     else{A[0]=b[30];A[1]=b[31];A[2]=b[32];}
     float bx=b[34]*(l[0]+b[28]),by=b[35]*(l[1]+b[29]);int i=(int)floorf(l[0]*75.f),j=(int)floorf(l[1]*75.f);const float*n=NO[j&255][i&255];float fa=cl(.012f/px_u,0,1)*b[38]*.7f*cl((px_u*75.f-.12f)*3.2f,0,1);
     for(int k=0;k<3;k++)N[k]+=b[k]*(bx+n[0]*fa)+b[3+k]*(by+n[1]*fa);gl=b[33];foil=b[36];
     if(foil>=10&&back)foil=0;
     if(foil>=10){int md=(int)(foil/10);foil=0;float ex=b[12]-fabsf(l[0]),ey=b[13]-fabsf(l[1]);float e=ex<ey?ex:ey;float lu=(A[0]+A[1]+A[2])/3;float ms=e<.165f?1:0;if(md==1&&ms<.5f&&l[1]>-.60f*b[13])ms=cl((lu-.02f)*9.f,0,1)*.75f;
      float vx=d[0]*8.f,vy=d[1]*8.f;float p=l[0]*.16f+l[1]*.11f+vx*.30f+vy*.22f+HQ;float br=.5f+.5f*cosf(6.2832f*(p*1.9f+.15f));br=.42f+1.05f*br*br;float w=P[0]*.80f-P[1]*.60f-HP;float g1_=expf(-w*w/3.2f),g2_=.45f*expf(-(w+3.6f)*(w+3.6f)/.35f);float gg=g1_+g2_;
      for(int q=0;q<3;q++){static const float N0[3]={.84f,.70f,.86f};float c=N0[q]+(q==1?.20f:.17f)*cosf(6.2832f*(p*1.3f+w*.045f+q*.30f));float c2=(q==1?.52f:.68f)+.27f*cosf(6.2832f*(w*.16f+q*.33f+.1f));A[q]=A[q]*(1-ms)+ms*((md==1&&e>=.165f?.25f+.75f*lu*1.6f:.80f))*c*br;HC[q]=gg*c2*(.105f+.55f*A[q]+.50f*ms);}}
     if(foil>0){float lu=(A[0]+A[1]+A[2])/3;foil*=cl((lu-.05f)*3.f,0,1);}
   }else{A[0]=b[30];A[1]=b[31];A[2]=b[32];gl=.5f;}}
  if(!DEUX){A2[0]=A[0];A2[1]=A[1];A2[2]=A[2];}
  float nn=1.f/sqrtf(N[0]*N[0]+N[1]*N[1]+N[2]*N[2]);N[0]*=nn;N[1]*=nn;N[2]*=nn;
  float O[3]={P[0]+N[0]*.004f,P[1]+N[1]*.004f,P[2]+N[2]*.004f};int cx=(int)floorf((P[0]-gx0)/gs),cy=(int)floorf((P[1]-gy0)/gs);int in=cx>=0&&cy>=0&&cx<GX&&cy<GY;
  // lumiere principale (surface)
  float r1=st+bn;r1-=floorf(r1);float r2=(pass*.61803399f)+bn*7.13f;r2-=floorf(r2);r1=2*r1-1;r2=2*r2-1;float Lp[3];for(int k=0;k<3;k++)Lp[k]=li[k]+r1*li[3+k]+r2*li[6+k]-P[k];
  float dl=sqrtf(Lp[0]*Lp[0]+Lp[1]*Lp[1]+Lp[2]*Lp[2]);float Ld[3]={Lp[0]/dl,Lp[1]/dl,Lp[2]/dl};float c=N[0]*Ld[0]+N[1]*Ld[1]+N[2]*Ld[2];float vis=c>0?1:0;float em=id>=0?B[id*ST+39]:0,oc=1;
  if(vis>0&&in)for(int i=0;i<SN[cy][cx];i++){int k=SG[cy][cx][i];float tt,L[3];int f;if(hit(B+k*ST,O,Ld,dl,&tt,&f,L)){vis=0;oc=0;break;}}
  if(vis>0&&li[19]>0){float z=6.f,tz=(z-P[2])/Ld[2];float gx=P[0]+Ld[0]*tz-li[20],gy=P[1]+Ld[1]*tz-li[21];float u=gx*.93f+gy*.37f,v=-gx*.37f+gy*.93f;u=fabsf(u/7.5f-floorf(u/7.5f)-.5f)*7.5f;v=fabsf(v/10.f-floorf(v/10.f)-.5f)*10.f;if(u<.9f||v<.9f)vis*=1-li[19];}
  float sx=(P[0]-li[15])/li[17],sy=(P[1]-li[16])/(li[17]*1.55f);float sp=li[18]+(1-li[18])/(1+powf(sx*sx+sy*sy,2.2f));
  float at=900.f/(dl*dl);float k=vis*(c>0?c:0)*sp*at;
  // occlusion ambiante
  float r3=2*3.14159265f*rf(&s),r4=sqrtf(rf(&s));float ux[3]={N[2]>-.99f?1-N[0]*N[0]/(1+N[2]):1,-N[0]*N[1]/(1+N[2]),-N[0]},uy[3]={-N[0]*N[1]/(1+N[2]),1-N[1]*N[1]/(1+N[2]),-N[1]};
  float w3=sqrtf(1-r4*r4),e[3];for(int q=0;q<3;q++)e[q]=ux[q]*r4*cosf(r3)+uy[q]*r4*sinf(r3)+N[q]*w3;float ao=1;
  size_t pq=(size_t)y*W+x;if(pass&1)ao=AOB[pq];else{if(in){for(int i=0;i<AN[cy][cx];i++){int k=AG[cy][cx][i];float tt,L[3];int f;if(hit(B+k*ST,O,e,1.5f,&tt,&f,L)){ao=.12f+.5f*tt/1.5f;break;}}if(e[2]<0&&id>=0)ao*=.6f;}AOB[pq]=ao;}
  float am=ao*(.35f+.65f*sp);
  // reflet d'une boite a lumiere
  float cr=-(d[0]*N[0]+d[1]*N[1]+d[2]*N[2]);float R[3];for(int q=0;q<3;q++)R[q]=d[q]+2*cr*N[q];float g1=(rf(&s)+rf(&s)-1)*ro,g2=(rf(&s)+rf(&s)-1)*ro;for(int q=0;q<3;q++)R[q]+=ux[q]*g1*.35f+uy[q]*g2*.35f;
  float env=.10f;if(R[2]>.05f){float tz=24.f/R[2];float ex=fabsf(P[0]+R[0]*tz-li[22])/li[24],ey=fabsf(P[1]+R[1]*tz-li[23])/(li[24]*.55f);float w1=cl((1.15f-ex)*3.3f,0,1)*cl((1.15f-ey)*3.3f,0,1);env+=li[25]*w1;}
  float fr=.04f+.96f*powf(cl(1-cr,0,1),5);float S=fr*env*gl*(.4f+.6f*sp);
  size_t p=(size_t)y*W+x;if(AL2){for(int q=0;q<3;q++)AL2[p*4+q]+=A2[q]*(1-.55f*foil);AL2[p*4+3]+=DEUX;}for(int q=0;q<3;q++){float I=li[9+q]*k+li[12+q]*am;if(em>0)I=I*(1-em)+em*1.165f*(.50f+.50f*oc)*(.55f+.45f*ao);alb[p*3+q]+=A[q]*(1-.55f*foil);irr[p*3+q]+=I;float ir=q==0?1.f:q==1?.90f:.97f;spe[p*3+q]+=HC[q]+S*(1-em)+foil*A[q]*env*.55f*ir*(.4f+.6f*sp);}
  gui[p*2]+=t;if(pass==0)gui[p*2+1]=id;}}
// lissage guide de l'eclairement
void lisse(int W,int H,float*a,float*tmp,const float*gui,int it,float sg){for(int i=0;i<it;i++){int st=1<<i;
 #pragma omp parallel for schedule(static)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){size_t p=(size_t)y*W+x;float s[3]={0},w=0;float g=gui[p*2],id=gui[p*2+1];const float*c=a+p*3;float lc=c[0]+c[1]+c[2];
  for(int v=-2;v<=2;v++){int yy=y+v*st;if(yy<0||yy>=H)continue;for(int u=-2;u<=2;u++){if(abs(u)+abs(v)>3)continue;int xx=x+u*st;if(xx<0||xx>=W)continue;size_t q=(size_t)yy*W+xx;if(gui[q*2+1]!=id)continue;const float*e=a+q*3;float dl=(e[0]+e[1]+e[2]-lc)/(sg*(lc+.25f));float ww=1.f/(1.f+dl*dl*dl*dl)*(3-abs(u))*(3-abs(v));s[0]+=ww*e[0];s[1]+=ww*e[1];s[2]+=ww*e[2];w+=ww;}}
  tmp[p*3]=s[0]/w;tmp[p*3+1]=s[1]/w;tmp[p*3+2]=s[2]/w;}
 memcpy(a,tmp,(size_t)W*H*12);}}
