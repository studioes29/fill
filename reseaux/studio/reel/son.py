import numpy as np, glob, os
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve
SR=44100; BPM=120; B=60/BPM; DUR=24.6; N=int(DUR*SR)
def lire(p):
    import subprocess
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout
    return np.frombuffer(r,np.float32).reshape(-1,2).copy()
S={os.path.basename(p)[:-4]:lire(p) for p in glob.glob('s/*.wav')}
for k,x in S.items():
    e=np.abs(x).max(1); i=np.argmax(e>e.max()*.04); S[k]=x[max(0,i-40):]/(e.max()+1e-9)
def f0(x):
    y=x[2000:2000+32768].mean(1); y=y-y.mean(); n=1<<17
    sp=np.abs(np.fft.rfft(y*np.hanning(len(y)),n)); fr=np.fft.rfftfreq(n,1/SR); h=sp.copy()
    for m in (2,3): h[:len(sp)//m]*=1  # pic principal suffit pour vibraphone ; piano : produit harmonique
    hps=sp.copy()
    for m in (2,3): d=sp[::m]; hps[:len(d)]*=(d+1e-6)
    lo=np.searchsorted(fr,30); return fr[lo+np.argmax(hps[lo:len(sp)//3])]
def table(pref):
    t=[]
    for k,x in S.items():
        if k.startswith(pref):
            y=x[1500:1500+40000].mean(1); n=1<<18; sp=np.abs(np.fft.rfft(y*np.hanning(len(y)),n)); fr=np.fft.rfftfreq(n,1/SR)
            nom=k.split('_')[1] if pref!='Vibes' else k.split('_')[2]
            if pref=='Player': nom=k.split('_')[-1]
            j='C C# D D# E F F# G G# A A# B'.split().index(nom.rstrip('-0123456789')); o=int(nom[len(nom.rstrip('-0123456789')):])
            pk=fr[np.argmax(sp)]; t.append((k,j+12*o,round(69+12*np.log2(pk/440),2)))
    return sorted(t,key=lambda a:a[1])
if __name__=='__main__':
    for p in('Vibes','FMPiano','Player'): print(p,[(a[0][-14:],a[1],a[2]) for a in table(p)])
