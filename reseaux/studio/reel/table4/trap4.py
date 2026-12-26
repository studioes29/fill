from trapc import *
Z=lambda:np.zeros((N,2))
DRY,WET,BAS,KIK,STR=Z(),Z(),Z(),Z(),Z()
T=lambda b,q=0:b*BAR+q*B           # mesure, noire
# ---------- grille en ut diese mineur : i, VI, iv, V
CH=[(37,[61,64,68]),(33,[57,64,69]),(30,[54,61,69]),(32,[56,63,68])]
MEL={0:[(0,80),(1.5,76),(2,75),(3,73)],1:[(0,76),(1.5,73),(2,71),(3,69)],2:[(0,73),(1.5,69),(2,68),(2.667,69),(3.333,73)],3:[(0,75),(1.5,72),(2,68),(3,75)]}
def arp(b,g,haut=False,F_=PN):
    r,ch=CH[b%4]
    for q in range(8):
        m=[ch[0],ch[1],ch[2],ch[1]+12 if ch[1]+12<78 else ch[1],ch[2],ch[1],ch[0]+12,ch[1]][q]-12
        note(WET,F_,m,T(b,q/2)+rng.uniform(0,.006),g*(1 if q%4==0 else .62),.9*B,pan=-.25+.5*(q%2),fade=.35)
def chant(b,g,F_=PF,o=0):
    for q,m in MEL[b%4]:note(WET,F_,m+o,T(b,q)+rng.uniform(0,.005),g,1.6*B,pan=.12*np.sin(q),fade=.6)
# ---------- cordes graves synthetisees : dents de scie desaccordees, filtre qui s'ouvre
def cordes(t,d,ms,g,f0,f1):
    n=int(d*SR);tt=np.arange(n)/SR;y=np.zeros((n,2))
    for m in ms:
        for k in range(7):
            f=hz(m)*2**(rng.uniform(-.11,.11)/12);ph=rng.uniform()+np.cumsum(f*(1+.0025*np.sin(2*np.pi*(4.6+.3*k)*tt+k)))/SR;s=2*(ph%1)-1;p=(k-3)/4;y[:,0]+=s*(1-p)*.5;y[:,1]+=s*(1+p)*.5
    K=24;o=np.zeros_like(y);L=n//K+1
    for i in range(K):
        a,b=i*L,min(n,(i+1)*L+600)
        if a>=n:break
        f=f0*(f1/f0)**(i/(K-1));s=F(y[max(0,a-1500):b],'lp',f,4)[a-max(0,a-1500):];w=np.ones(len(s));m_=min(600,len(s))
        if i:w[:m_]=np.linspace(0,1,m_)
        if b<n:w[-m_:]=np.linspace(1,0,m_)
        o[a:b]+=s*w[:,None]
    e=np.minimum(1,tt/.35)*np.minimum(1,(d-tt)/.25);put(STR,o*e[:,None]/(len(ms)*3),t,g)
# ---------- basse 808 : sinus, attaque plongeante, saturation, glisse
def b808(t,m,d,g=1,vers=None,quand=.7):
    n=int((d+.05)*SR);tt=np.arange(n)/SR;f=hz(m)*(1+1.6*np.exp(-tt/.012))
    if vers:x=np.clip((tt-d*quand)/(.14),0,1);x=x*x*(3-2*x);f=f*2**((vers-m)*x/12)
    s=np.sin(2*np.pi*np.cumsum(f)/SR);e=np.minimum(1,tt/.003)*np.exp(-tt/1.5)*np.clip((d+.05-tt)/.05,0,1)
    y=np.tanh(s*e*3.0)*.62+.30*np.tanh(s*e*9)*np.exp(-tt/.7);put(BAS,F(y,'lp',2600),t,g*.72)
def kick(t,g=1):
    n=int(.22*SR);tt=np.arange(n)/SR;s=np.sin(2*np.pi*(52*tt+(230-52)*.022*(1-np.exp(-tt/.022))))*np.exp(-tt/.085);s=np.tanh(s*2.4)
    put(KIK,s,t,.70*g);put(KIK,S['bdrum_f_rr1'],t,.28*g,0,1.5,.10,.06);KS.append(t)
KS=[]
r_=np.random.default_rng(3).standard_normal((int(1.2*SR),2))
def bruit(d,tau,lo,hi):n=int(d*SR);return F(r_[:n],'bp',[lo,hi])*np.exp(-np.arange(n)/SR/tau)[:,None]
CLAP=bruit(.30,.075,900,9000);CLAP/=np.abs(CLAP).max();SN=bruit(.35,.10,1800,14000);SN/=np.abs(SN).max()
def caisse(t,g=1):
    n=int(.16*SR);tt=np.arange(n)/SR;c=np.sin(2*np.pi*(190*tt+60*.02*(1-np.exp(-tt/.02))))*np.exp(-tt/.045)
    put(DRY,c,t,.30*g);put(DRY,S['Snare2_HitSN_v5_rr1_Mid'],t,.55*g,0,1.12,.22,.08);put(WET,SN,t,.20*g)
    for d,a in((-.018,.3),(-.009,.4),(0,1)):put(WET,CLAP,t+d,.24*g*a)
    put(WET,S['Clap_rr1'],t-.004,.42*g,0,1.0)
def metal(d,tau,o=1):
    n=int(d*SR);tt=np.arange(n)/SR;y=sum(np.sign(np.sin(2*np.pi*f*o*tt+i)) for i,f in enumerate((2071,3110,3659,5353,6480,8213)));y=F(y+3*r_[:n,0],'hp',7600,4)*np.exp(-tt/tau);return y/np.abs(y).max()
HH,HO,HL=metal(.06,.016),metal(.42,.13),metal(.05,.012,1.12)
def hat(t,g=1,pan=.12,o=1.):put(DRY,HH if o==1 else HL,t,.17*g,pan,1.+rng.uniform(-.015,.015))
def roul(t,d,k,g0,g1,p0=1.,p1=1.):
    for i in range(k):put(DRY,HH,t+d*i/k,.17*(g0+(g1-g0)*i/k),-.3+.6*i/k,p0+(p1-p0)*i/k)
# ---------- transitions
def inv(x,d):y=x[:int(d*SR)][::-1].copy();return y
def souffle(t,d,g,f1=500,f2=7000,retour=.35):
    n=int((d+retour)*SR);x=np.random.default_rng(int(t*100)).standard_normal((n,2));K=30;L=n//K+1;y=np.zeros_like(x);pk=d/(d+retour)
    for i in range(K):
        a,b=i*L,min(n,(i+1)*L+500)
        if a>=n:break
        u=i/K;v=u/pk if u<pk else 1-(u-pk)/(1-pk)*.8;f=f1*(f2/f1)**v;s=F(x[max(0,a-800):b],'bp',[f*.6,min(f*1.6,19000)])[a-max(0,a-800):];w=np.ones(len(s));m=min(500,len(s));w[:m]=np.linspace(0,1,m)
        if b<n:w[-m:]=np.linspace(1,0,m)
        y[a:b]+=s*w[:,None]
    u=np.arange(n)/n;e=np.where(u<pk,(u/pk)**2.4,np.exp(-(u-pk)/(1-pk)*5));p=np.clip(-.7+1.4*u,-1,1);y=y*e[:,None]/np.abs(y).max()*np.stack([1-np.maximum(p,0),1+np.minimum(p,0)],1);put(WET,y,t-d,g)
def boum(t,g=1):
    n=int(2.6*SR);tt=np.arange(n)/SR;s=np.sin(2*np.pi*(30*tt+(75-30)*.28*(1-np.exp(-tt/.28))))*np.exp(-tt/.8);put(BAS,np.tanh(s*1.8),t,.62*g)
    put(WET,S['Timpani3_Hit_v4_rr1_Sum'],t,.55*g,0,.8,2.4,.8);put(WET,S['gong_2_mp'],t,.22*g,0,.7,3.,1.5);put(WET,S['cymbal_crash1_ff2'],t,.26*g,.1,1,2.8,1.2)
def pose(t,g=1,s=0):put(DRY,S[f'slapstick_quiet_rr{1+s%2}'],t,.34*g,0,.9+.05*(s%3),.09,.06);put(DRY,S['wood_click_pp_rr1'],t,.12*g,.1,1.2)
# ================= ARRANGEMENT
# intro 0-1
for b in(0,1,2):arp(b,.30);chant(b,.34)
for i,m in enumerate((25,37)):note(WET,OR,m,0,.16,3*BAR-.2,fade=.2,att=1.2)
cordes(0,3*BAR-.05,[49,56,61],.55,180,2600);put(WET,S['gong_2_mp'],0,.30,0,.6,3.2,.3)
put(WET,S['Timpani4_Roll_v5_rr1_Sum'][:int(1.7*SR)],T(2),.30,0,1,BAR*.96,.05,1.2)
put(WET,inv(S['cymbal_crash1_ff2'],BAR),T(3)-BAR,.34);roul(T(2,3),B,12,.3,1.,.9,1.5)
for q in(0,2.5):kick(T(2,q),.55)
# couplet 2-10
BL={0:[(0,1.4,None),(1.5,.9,None),(2.75,1.2,'g')],1:[(0,1.9,None),(2.5,1.4,'g')],2:[(0,1.4,None),(1.5,.45,12),(2.5,1.4,None)],3:[(0,1.4,None),(1.75,.7,None),(2.5,.7,None),(3.25,.7,'g')]}
for b in range(3,18):
    c=(b-3)%4;r,ch=CH[c];nx=CH[(c+1)%4][0]
    for q,d,v in BL[c]:
        m=r+(v if isinstance(v,int) else 0);b808(T(b,q),m,d*B,1,nx if v=='g' else None);kick(T(b,q))
    caisse(T(b,2))
    if c==3:caisse(T(b,3.5),.55);caisse(T(b,3.75),.4)
    p=(b-3)%4
    for q in range(8):
        if p==1 and q==6 or p==3 and q in(3,7) or p==0 and q==5 or p==2 and q==7:continue
        hat(T(b,q/2),1 if q%2==0 else .72)
        if q in(1,4) and p!=2:hat(T(b,q/2+.25),.5,-.1)
    if p==1:roul(T(b,3),B/2,6,.55,1.);hat(T(b,3.5))
    if p==0:roul(T(b,2.5),B/2,4,1.,.5,1.1,.9)
    if p==3:roul(T(b,1.5),B/2,3,.7,1.);roul(T(b,3.5),B/2,8,.5,1.1,1.,1.6)
    if p==2:roul(T(b,3.5),B/2,6,1.,.4,1.3,.85)
    put(DRY,HO,T(b,3.5 if p in(0,2) else 1.5),.10,.2)
    # harmonie
    sv=MEL,CH
    rr=(b-3)%4
    for q in range(8):
        m=[ch[0],ch[1],ch[2],ch[1]+12,ch[2],ch[1],ch[0]+12,ch[1]][q]-(0 if ch[0]>58 else 0);note(WET,PN,m,T(b,q/2)+rng.uniform(0,.006),.21*(1 if q%4==0 else .6),.8*B,pan=-.3+.6*(q%2),fade=.3)
    for q,m in MEL[rr]:note(WET,PF,m,T(b,q)+rng.uniform(0,.004),.36,1.5*B,pan=.1,fade=.5)
    cordes(T(b),BAR,[ch[0]-12,ch[1]-12,ch[2]],.34,700,1500)
    if b in(3,6,9,12,15,17):note(WET,CL,ch[0]+(12 if ch[0]<60 else 0),T(b),.13,2.4,pan=-.2,fade=1.)
put(WET,S['cymbal_crash1_ff2'],T(3),.34,.15,1,2.6,1.2);boum(T(3),.55);put(WET,S['susCymb1_hit_f1'],T(9),.2,-.2,1,2.,1.)
# 18 : tout s'arrete, montee
cordes(T(18),BAR-.03,[49,56,61,64],.75,300,6500);put(WET,S['Timpani4_Roll_v5_rr1_Sum'],T(18),.55,0,1,BAR*.95,.05,1.0);put(WET,inv(S['cymbal_crash1_ff2'],BAR),T(18),.5)
for q,m in((0,85),(1,80),(2,76),(3,73)):note(WET,PF,m,T(18,q),.40,1.2*B,fade=.4)
for i in range(4):put(WET,SN,T(18,2+i*.5),.10+.03*i,0,1+.06*i)
roul(T(18,3),B*.9,16,.2,1.1,.8,2.)
# 12-14 : 2027
boum(T(19),1.);b808(T(19),25+12,3.2*B,1.05);kick(T(19));caisse(T(19,2),1)
for b in(19,20,21):
    c=[0,1,0][b-19];r,ch=CH[c];cordes(T(b),BAR if b<21 else BAR+1.2,[ch[0]-12,ch[1]-12,ch[2],ch[2]+12 if ch[2]<68 else ch[2]],.62 if b<21 else .5,1200 if b<21 else 2400,3200 if b<21 else 400)
    for m in(r-12,r):note(WET,OR,max(24,m),T(b),.14,BAR if b<21 else BAR+1,fade=.25,att=.05)
for q,m in MEL[0]:note(WET,PF,m,T(19,q),.46,1.8*B,fade=.6);note(WET,PN,m+12 if m<77 else m-12,T(19,q),.22,1.8*B,fade=.6)
for q,m in MEL[1]:note(WET,PF,m,T(20,q),.44,1.8*B,fade=.6)
b808(T(20),33,1.9*B,1,None);kick(T(20));b808(T(20,2.5),33,1.4*B,1,37,.6);kick(T(20,2.5));caisse(T(20,2))
for q in range(8):
    hat(T(19,q/2),.8 if q%2==0 else .5);hat(T(20,q/2),1 if q%2==0 else .7)
roul(T(20,3.5),B/2,8,.4,1.1,1,1.6)
boum(T(21),.8);b808(T(21),37,3.6*B,.95);kick(T(21))
for i,m in enumerate((49,56,61,64,68,73,80)):note(WET,PF,m,T(21)+i*.014,.30,3.2,pan=(i-3)*.12,fade=1.2)
# bruits cales sur l'image : balayages avant chaque theme, carte posee sur la photo d'ensemble
def flip(t,g=1,p=0):put(DRY,S['slapstick_quiet_rr2'],t+.40,.26*g,p,.85,.09,.06);souffle(t+.30,.28,.10*g,1200,6500,.2)
for i in range(30):put(DRY,S[f'slapstick_quiet_rr{1+i%2}'],T(0,2.3)+.36+.085*(i%5)+.035*(i//5),.13,-.6+.3*(i%5),1.05+.03*(i%7),.05,.04)
souffle(T(0,2.3)+.45,.5,.32,400,6000);pose(T(0,2.3)+1.,.9,0);souffle(T(1,1.6),.45,.24,300,3500);souffle(T(3)-.85,.45,.34,500,7500)
flip(T(3)-.40,1.2)
for i,q in enumerate((1,2,3,3.5,4,4.5,5)):pose(T(3,q),1.15,i)
for b in(6,9,12,15):
    souffle(T(b)-.1,.42,.30,400,6000);flip(T(b,1))
    if b<15:souffle(T(b,4.1),.3,.18,700,5500);flip(T(b,4),1,-.3)
for b,q in((3,6.4),(6,7),(9,7),(12,7),(15,4)):
    souffle(T(b,q)+.30,.42,.26,300,5000);flip(T(b,q),1.3)
    for i in range(12):put(DRY,S[f'slapstick_quiet_rr{1+i%2}'],T(b,q)+.42+i*.028,.10,-.6+i*.1,1.1+.03*(i%7),.04,.03)
souffle(T(17)-.05,.5,.36,300,7000);pose(T(17)+.3,1.,1)
for i in range(12):put(DRY,S[f'slapstick_quiet_rr{1+i%2}'],T(18,2.3)+.36+.085*(i%5)+.05*(i//5),.22,-.6+.3*(i%5),.9+.03*(i%7),.08,.05)
souffle(T(19),.75,.5,300,9000)
# ================= MIXAGE
n=int(2.8*SR);g=np.random.default_rng(9).standard_normal((n,2))*np.exp(-np.arange(n)/SR/.62)[:,None];g=F(g,'bp',[260,6800]);pre=int(.022*SR);g=np.vstack([np.zeros((pre,2)),g]);g/=np.sqrt((g**2).sum(0))
W=np.stack([fftconvolve(WET[:,c],g[:,c])[:N] for c in(0,1)],1)
W2=np.stack([fftconvolve(STR[:,c],g[:,c])[:N] for c in(0,1)],1)
d=np.ones(N)
for k in KS:a=int(k*SR);m=min(int(.3*SR),N-a);d[a:a+m]=np.minimum(d[a:a+m],1-.55*np.exp(-np.arange(m)/SR/.10))
d2=np.ones(N)
for k in KS:a=int(k*SR);m=min(int(.12*SR),N-a);d2[a:a+m]=np.minimum(d2[a:a+m],1-.75*np.exp(-np.arange(m)/SR/.028))
MU=F(WET+W*.42,'hp',110)+F(STR*.9+W2*.3,'hp',90)
BA=BAS.mean(1,keepdims=True)*np.ones((1,2))
HAR=F(np.tanh(BA*2.2),'bp',[160,1400])
AUT=np.ones(N);AUT[:int(T(3)*SR)]=np.linspace(.50,.72,int(T(3)*SR));AUT[int(T(18)*SR):int(T(19)*SR)]=.72
MU=MU*AUT[:,None]
M=MU*d[:,None]*2.05+BA*d2[:,None]*.60+HAR*d2[:,None]*.30+KIK*.85+DRY*3.2
M=F(M,'hp',27);M/=np.percentile(np.abs(M),99.5);sh=F(M,'hp',5000);M=np.tanh((M+sh*.6)*1.0)
E=int(DUR*SR);f=int(1.3*SR);M=M[:E];M[-f:]*=(np.linspace(1,0,f)[:,None])**1.4;M*=.93/np.abs(M).max()
wavfile.write('/home/claude/r4/mus4.wav',SR,(M*32767).astype(np.int16))
for nom,x in(('musique',MU),('basse',BA),('grosse caisse',KIK),('percus',DRY)):print(nom,round(20*np.log10(np.sqrt((x[int(T(3)*SR):int(T(18)*SR)]**2).mean())),1))
x=M.mean(1)[int(T(3)*SR):int(T(18)*SR)]
for lo,hi in((25,90),(90,250),(250,800),(800,2500),(2500,7000),(7000,16000)):print(lo,hi,round(20*np.log10(np.sqrt((F(x,'bp',[lo,hi])**2).mean())),1))
print('par mesure',[round(20*np.log10(np.sqrt((M[int(b*BAR*SR):int((b+1)*BAR*SR)]**2).mean())),1) for b in range(NB)])
