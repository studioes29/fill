import OpenEXR
import cv2,numpy as np
def rd(p):
    c=OpenEXR.File(p).channels();k=[q for q in c if q.endswith('RGB') or q.endswith('RGBA')]
    a=c[k[0]].pixels if k else np.dstack([c[q].pixels for q in 'RGB'])
    return a[...,2::-1].astype(np.float32)
def dev(p,seed=0):
    im=np.maximum(rd(p),0);h,w=im.shape[:2]
    s=cv2.resize(np.minimum(np.maximum(im-1.08,0),3),(w//4,h//4),interpolation=cv2.INTER_AREA);b=sum(cv2.resize(cv2.GaussianBlur(s,(0,0),k),(w,h))*a for k,a in ((3,.22),(12,.25),(40,.18)))
    im=im+b;x=np.where(im>.8,.8+.2*np.tanh((im-.8)/.45),im)
    o=np.where(x<=.0031308,12.92*x,1.055*np.power(np.maximum(x,1e-6),1/2.4)-.055)
    g=np.random.default_rng(seed).normal(0,1,(h,w,1))*.0055
    return (np.clip(o+g,0,1)*255+.5).astype(np.uint8)
