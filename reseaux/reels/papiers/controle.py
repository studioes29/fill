"""controle.py <reel.py> [pas] : film en tout petit, liste des apparitions brusques (un papier qui surgit au lieu d'entrer)."""
import sys,importlib
m=sys.argv[1].replace('.py','');sys.argv=['x']
M=importlib.import_module(m);import cv2,numpy as np
av=getattr(M,'avant',None) or getattr(M,'encre',None);from base8 import image,dev,F
D=[];p=None
for i in range(int(M.DUR*F)):
    t=i/F
    if av:av(t)
    x=cv2.GaussianBlur(dev(image(M.scene,M.cam,t,135,240,5,.5,it=1),0).astype('f4'),(0,0),1.5);D.append(0 if p is None else np.abs(x-p).mean());p=x
D=np.array(D);d=[max(D[max(0,i-2):i].max(initial=0),D[i+1:i+3].max(initial=0)) for i in range(len(D))];print(m,[(round(i/F,2),round(float(D[i]),1),round(float(d[i]),1)) for i in range(2,len(D)) if D[i]>d[i]*1.35+3])
