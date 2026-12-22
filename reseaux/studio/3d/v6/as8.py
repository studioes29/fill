from fin7 import *
os.makedirs('v8',exist_ok=True);C={}
def g(f):
    if f not in C:
        while len(C)>2:C.pop(min(C))
        k=.5*min(1,max(0,(f-20)/12))*min(1,max(0,(78-f)/8)) if f<=82 else 0
        x=rd(f'e8/{f:04d}.exr');C[f]=clair(x,k) if k>0 else x
    return C[f]
for f in range(216):
    im=g(0) if f<20 else g(f) if (f<=82 or f%2==0) else (g(f-1)+g(f+1))/2
    cv2.imwrite(f'v8/{f:04d}.jpg',tone(im,f),[1,95])
enc('v8','out/n8.mp4',20)
