from post import *
import os
os.makedirs('f',exist_ok=True);import glob
P=lambda f:f'e/{f:04d}.exr'
N=216
for f in range(N):
    if f<20: s=[(0,1)]
    elif f<=82 or f%2==0: s=[(f,1)]
    else: s=[(f-1,.5),(f+1,.5)]
    ims=[dev(P(g),f) for g,_ in s]
    o=ims[0] if len(ims)==1 else cv2.addWeighted(ims[0],.5,ims[1],.5,0)
    cv2.imwrite(f'f/{f:04d}.jpg',o,[1,96])
