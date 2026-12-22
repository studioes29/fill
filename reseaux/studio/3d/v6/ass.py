from fin7 import *
C={}
rh=np.linspace(0,1,35,dtype=np.float32)[:,None,None]
def full(f):
    if os.path.exists(f'es/{f:04d}.exr'): return rd(f'es/{f:04d}.exr')
    h,b,c=rd(f'es/{f:04d}h.exr'),rd(f'es/{f:04d}b.exr'),rd(f'e8/{f:04d}.exr')
    o=np.empty((1920,1080,3),np.float32);o[285:1635]=c;o[:285]=h[:285];o[1635:]=b[35:]
    o[285:320]=h[285:]*(1-rh)+c[:35]*rh;o[1600:1635]=c[-35:]*(1-rh)+b[:35]*rh;return o
def g(f):
    if f not in C:
        while len(C)>2:C.pop(min(C))
        k=.5*min(1,max(0,(f-20)/12))*min(1,max(0,(78-f)/8)) if f<=82 else 0
        x=full(f);C[f]=clair(x,k) if k>0 else x
    return C[f]
for f in range(216):
    im=g(0) if f<20 else g(f) if (f<=82 or f%2==0) else (g(f-1)+g(f+1))/2
    cv2.imwrite(f'vs/{f:04d}.jpg',tone(im,f),[1,95])
enc('vs','voeux-2027-story.mp4',18)
