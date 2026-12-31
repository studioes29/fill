# carte de lumiere : le mur nu, eclaire par le moteur des stories
import cartes as K,numpy as np,cv2
from cartes import *
st('sol',np.full((400,200,3),200,np.uint8));K.LK[:]=[1.,.40,1.,1.];L.set_holo(-99.,.1)
x=dev(image(lambda t:[box((0,0,-.06),SW,SH,.08,'sol',r=0,tr=lin('#D6C4AC'),gl=.0,gr=0)],lambda t:[0,DY/2,VW,0,0,0],0.,540,960,24,.0,it=4),0,0.).astype(np.float32)
x=cv2.resize(cv2.GaussianBlur(x,(0,0),5),(1080,1920),interpolation=cv2.INTER_CUBIC);g=x/x.mean((0,1));np.save('/tmp/w/lumiere.npy',g**1.15);print(g.min(),g.max());cv2.imwrite('/tmp/w/lum.jpg',x)
