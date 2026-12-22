import numpy as np,cv2
rng=np.random.default_rng(4);n=2048
fy=np.fft.fftfreq(n)[:,None];fx=np.fft.fftfreq(n)[None]
def band(sx,sy,th=0):
    c,s=np.cos(th),np.sin(th);u=fx*c+fy*s;v=-fx*s+fy*c
    F=np.fft.fft2(rng.standard_normal((n,n)))*np.exp(-2*np.pi**2*((u*sx)**2+(v*sy)**2));a=np.fft.ifft2(F).real;return a/a.std()
h=.35*band(1,1)+.5*sum(band(9,1.1,t) for t in rng.uniform(0,np.pi,7))/2.6+.55*band(5,5)+.6*band(16,16)+.5*band(50,50)
h=np.clip(h/h.std()/7+.5,0,1);cv2.imwrite('t/pap.png',(h*65535).astype(np.uint16))
w=band(80,80)*.8+band(26,26)*.10;w=np.clip(w/w.std()/7+.5,0,1);cv2.imwrite('t/ond.png',(w*65535).astype(np.uint16))
