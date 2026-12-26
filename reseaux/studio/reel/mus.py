from son import *
rng=np.random.default_rng(4)
L=np.zeros((N,2)); REV=np.zeros((N,2)); PAD=np.zeros((N,2))
def put(bus,x,t,g=1,pan=0,rate=1.,dur=None,fade=.05,att=0):
    if rate!=1.:
        n=int(len(x)/rate); i=np.arange(n)*rate; j=np.clip(i.astype(int),0,len(x)-2); f=(i-j)[:,None]; x=x[j]*(1-f)+x[j+1]*f
    if dur: 
        n=min(len(x),int((dur+fade)*SR)); x=x[:n].copy(); m=min(int(fade*SR),n); x[-m:]*=np.linspace(1,0,m)[:,None]**1.5
    if att: x=x.copy(); m=int(att*SR); x[:m]*=np.linspace(0,1,m)[:,None]
    a=int(t*SR); 
    if a<0: x=x[-a:]; a=0
    n=min(len(x),N-a)
    if n>0: bus[a:a+n]+=x[:n]*g*np.array([min(1,1-pan),min(1,1+pan)])
TV={}; 
for k,i,_ in table('Vibes'): 
    if '_v2' in k: TV[i+24]=k
TF={24:'FMPiano_C1_vl3',28:'FMPiano_E1_vl3',36:'FMPiano_C2_vl2',40:'FMPiano_E2_vl2'}
TP={i+24:k for k,i,_ in table('Player')}
def note(bus,T,m,t,g,dur,pan=0,**k):
    q=min(T,key=lambda a:abs(a-m)); put(bus,S[T[q]],t,g,pan,2**((m-q)/12),dur,**k)
K='bdrum_muted_ff_rr1'
# grille : Am9, Fmaj9, Cmaj9, G6/9 ; une mesure = 2 s
CH=[(33,[60,64,67,71]),(29,[60,64,67,69]),(36,[59,64,67,74]),(31,[59,62,64,69])]
bar=lambda n:n*4*B
def kick(t,g=1): 
    put(L,S[K],t,.70*g,0,1.25,.24,.08); n=int(.16*SR); tt=np.arange(n)/SR; s=np.sin(2*np.pi*(48*tt+ (150-48)*.035*(1-np.exp(-tt/.035))))*np.exp(-tt/.07); put(L,np.stack([s,s],1),t,.50*g)
kicks=[]
for b in range(12):
    r,ch=CH[b%4]; t0=bar(b)
    plein=1<=b<9; fin=b>=10
    # accords au piano, contretemps
    pat=[(0,1.4)] if b in(0,) else [(0,.45),(1.5,.3),(2.5,.45)] if plein else [(0,3.6)] if fin and b==10 else []
    if b==9: pat=[]
    for p,d in pat:
        for i,m in enumerate(ch): note(REV if b in(0,10) else PAD,TP,m,t0+p*B+i*.006+rng.uniform(0,.004),.24 if plein else .24,d*B,pan=(i-1.5)*.18,fade=.25)
    # basse
    if plein or fin and b==10:
        for p,d,o,g in ([(0,.7,0,1),(1.5,.4,0,.8),(2,.3,12,.55),(2.75,.3,7,.6),(3.5,.4,0,.8)] if plein else [(0,3.4,0,1)]):
            note(L,TF,r+o if r+o>=28 else r+o+12,t0+p*B,.34*g,d*B,fade=.06)
    # vibraphone : petit motif
    mot={0:[(0,76),(.75,71),(1.5,67),(2.5,72)],1:[(0,72),(1.5,76),(2.25,79)],2:[(.5,71),(1.5,74),(3,79)],3:[(0,76),(.75,74),(1.5,69),(2.5,71)]}[b%4]
    if b in(0,2,4,5,6,7,8): 
        for p,m in mot: note(REV,TV,m,t0+p*B,.20 if b else .26,1.6,pan=.25*np.sin(p*2+b),fade=.5)
    if plein:
        for q in range(4): kick(t0+q*B); kicks.append(t0+q*B)
        if b in(4,8): kick(t0+3.75*B,.7)
        for q in(1,3):
            put(REV,S['Clap_rr1' if q==1 else 'Clap_rr3'],t0+q*B-.004,.62,-.1,1.05); put(L,S['Snare2_stick_v1_rr1_Mid'],t0+q*B,.42,.1)
        for q in range(4): put(L,S['HiHat_HitLoose_rr1_Mid'],t0+(q+.5)*B,.36,.25,1.1,.12,.06)
        for q in range(16):
            put(L,S[['Mid_ShakerDouble_Down_rr1','Mid_ShakerDouble_Up_rr1','Mid_ShakerDouble_Down_rr2','Mid_ShakerDouble_Up_rr2'][q%4]],t0+q*B/4+(.012 if q%2 else 0),[.34,.15,.24,.18][q%4],-.35,1.2,.09,.03)
        if b in(3,7): put(L,S['HiHat_HitC_v2_rr2_Mid'],t0+3.75*B,.4,.2)
# --- bruits de cartes (papier) : souffle court filtre + claquement sec
def souffle(d,f1,f2,seed):
    r=np.random.default_rng(seed); n=int(d*SR); x=r.standard_normal((n,2)); y=np.zeros_like(x); K0=12
    for k in range(K0):
        a,b=n*k//K0,min(n,n*(k+1)//K0+800); f=f1*(f2/f1)**(k/(K0-1)); s=sosfilt(butter(2,[f*.6,min(f*1.7,20000)],'bp',fs=SR,output='sos'),x[max(0,a-600):b],axis=0)[a-max(0,a-600):]
        w=np.ones(len(s)); m=min(800,len(s)); w[:m]=np.linspace(0,1,m); w[-m:]*=np.linspace(1,0,m); y[a:b]+=s*w[:,None]
    e=np.linspace(0,1,n)**1.6; e[-int(.012*SR):]*=np.linspace(1,0,int(.012*SR)); return y*e[:,None]/np.abs(y).max()
def pose(t,g=1,s=0):   # une carte glisse puis se pose
    put(L,souffle(.24,900,5200,s),t-.235,.42*g,[-.4,.4][s%2]); 
    put(L,S[f'slapstick_quiet_rr{1+s%2}'],t-.003,.55*g,0,.92+.05*(s%3),.09,.06); put(L,S['Cajon_hit3_mp_rr1'],t,.26*g,0,1.1,.12,.08); put(L,S['wood_click_pp_rr1'],t,.10*g,.1,1.4)
CUTS=[2,4,6,10,14,16,18]
for i,t in enumerate(CUTS): pose(t,1,i)
put(L,S['Cajon_hit3_mp_rr1'],.02,.22,0,1.1,.12,.08); put(L,S['slapstick_quiet_rr1'],.02,.22,0,.95,.09,.06)
# cartes qui se retournent, une par une (images 36 a 72 de la derniere page)
T8=18-1.0
for i in range(20):
    c,r=divmod(i,4); t=18.83+c*.20+r*.072+rng.uniform(-.02,.02)
    put(L,souffle(.09,1500,6500,50+i),t-.09,.30,-.6+.3*c); put(L,S[f'slapstick_quiet_rr{1+i%2}'],t+.0,.36,-.6+.3*c,1.0+.03*(i%7),.05,.04); put(L,S['wood_click_pp_rr%d'%(1+i%3)],t,.15,-.6+.3*c,1.5+.05*(i%5))
put(REV,S['susCymb1_cresc_2s'],18.0,.40,0,1.,2.0,.25); 
D=20.0   # arrivee de 2027
kick(D,1.05); put(REV,S['susCymb1_hit_mp1'],D,.24,0,1,3.4,1.0); put(REV,S['windchimes_fastAsc1'],D+.05,.16,.2,1,3.0,1.0)
for i,(p,m) in enumerate([(0,83),(.5,79),(1,76),(1.5,74),(2.5,88)]): note(REV,TV,m,D+p*B,.24,2.6,pan=(-1)**i*.3,fade=1.)
for i,m in enumerate([48,55,59,64,67,74]): note(REV,TP,m,D+i*.012,.22,3.6,pan=(i-2.5)*.12,fade=.8)
note(L,TF,36,D,.5,3.2,fade=.6)
# mixage : pompage leger, reverberation courte, limiteur
duck=np.ones(N); 
for k in kicks: a=int(k*SR); n=int(.26*SR); duck[a:a+n]=np.minimum(duck[a:a+n],1-.45*np.exp(-np.arange(min(n,N-a))/SR/.09))
n=int(1.5*SR); r=np.random.default_rng(9).standard_normal((n,2))*np.exp(-np.arange(n)/SR/.32)[:,None]; r=sosfilt(butter(2,[300,6500],'bp',fs=SR,output='sos'),r,axis=0); r/=np.sqrt((r**2).sum(0))
src=REV+PAD*.55; W=np.stack([fftconvolve(src[:,c],r[:,c])[:N] for c in(0,1)],1)
PAD=sosfilt(butter(2,7000,'lp',fs=SR,output='sos'),PAD,axis=0)
M=L+(REV+PAD)*duck[:,None]+W*.30*duck[:,None]
M=sosfilt(butter(2,32,'hp',fs=SR,output='sos'),M,axis=0); M/=np.percentile(np.abs(M),99.7); M=np.tanh(M*.95)/np.tanh(1.25)
M=np.clip(M,-.97,.97)*.72; f=int(1.1*SR); e=int(23.98*SR); M[e:]=0; M[e-f:e]*=np.linspace(1,0,f)[:,None]
wavfile.write('mus.wav',SR,(M[:int(24*SR)]*32767).astype(np.int16)); print('rms par mesure',[round(float(20*np.log10(np.sqrt((M[int(b*2*SR):int((b*2+2)*SR)]**2).mean())+1e-9)),1) for b in range(12)])
