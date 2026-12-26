import numpy as np,glob,os,subprocess,re
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve
SR=44100;BPM=140;B=60/BPM;BAR=4*B;NB=19;DUR=NB*BAR;N=int((DUR+3)*SR);rng=np.random.default_rng(7)
def lire(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,2).astype(np.float64)
S={}
for p in glob.glob('t/*.wav')+['s/Clap_rr1.wav','s/Clap_rr3.wav','s/Snare2_stick_v1_rr1_Mid.wav','s/Snare2_HitSN_v5_rr1_Mid.wav','s/slapstick_quiet_rr1.wav','s/slapstick_quiet_rr2.wav','s/bdrum_f_rr1.wav','s/wood_click_pp_rr1.wav']:
    x=lire(p);e=np.abs(x).max(1);i=np.argmax(e>e.max()*.03);S[os.path.basename(p)[:-4]]=x[max(0,i-60):]/(e.max()+1e-9)
F=lambda x,k,f,o=2:sosfilt(butter(o,f,k,fs=SR,output='sos'),x,axis=0)
def put(bus,x,t,g=1,pan=0,rate=1.,dur=None,fade=.05,att=0):
    if x.ndim==1:x=np.stack([x,x],1)
    if rate!=1:
        n=int(len(x)/rate);i=np.arange(n)*rate;j=np.clip(i.astype(int),0,len(x)-2);f=(i-j)[:,None];x=x[j]*(1-f)+x[j+1]*f
    x=x.copy()
    if dur:
        n=min(len(x),int((dur+fade)*SR));x=x[:n].copy();m=min(int(fade*SR),n);x[-m:]*=np.linspace(1,0,m)[:,None]**1.5
    if att:m=min(int(att*SR),len(x));x[:m]*=np.linspace(0,1,m)[:,None]
    a=int(round(t*SR))
    if a<0:x=x[-a:];a=0
    n=min(len(x),N-a)
    if n>0:bus[a:a+n]+=x[:n]*g*np.array([min(1,1-pan),min(1,1+pan)])
NOM='C C# D D# E F F# G G# A A# B'.split()
def hz(m):return 440*2**((m-69)/12)
def tab(rx,oct_):
    T={}
    for k in S:
        m=re.search(rx,k)
        if m:T[NOM.index(m.group(1))+12*(int(m.group(2))+oct_)]=k
    return T
PN=tab(r'JHPiano_Sus_Close_([A-G]#?)(\d)_vl3',1);PF=tab(r'JHPiano_Sus_Close_([A-G]#?)(\d)_vl4',1);OR=tab(r'Rode_Pedal_([A-G]#?)(\d)',1);CL=tab(r'chimes_([A-G]#?)(\d)',1)
def verif(T,n=3):
    for m in list(T)[:n]:
        x=S[T[m]][4000:4000+65536].mean(1);sp=np.abs(np.fft.rfft(x*np.hanning(len(x)),1<<18));fr=np.fft.rfftfreq(1<<18,1/SR)
        w=(fr>hz(m)*.94)&(fr<hz(m)*1.06);w2=(fr>hz(m)*.47)&(fr<hz(m)*.53);print(T[m],m,'pic',round(69+12*np.log2(fr[np.argmax(sp)]/440),2),'grave/att',round(sp[w2].max()/sp[w].max(),3))
def note(bus,T,m,t,g,dur,pan=0,**k):
    q=min(T,key=lambda a:abs(a-m));put(bus,S[T[q]],t,g,pan,2**((m-q)/12),dur,**k)
if __name__=='__main__':
    for T in(PN,OR,CL):verif(T,4)
