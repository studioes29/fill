from flip import *
import time
base=np.load('base8.npy').astype(np.float32) if os.path.exists('base8.npy') else np.full((H,W,3),.8,np.float32)
FR=fronts();o=[]
for t,l in ((0,0),(1.75,0),(2.4,15),(3.1,30),(5,60),(7,150)):
    a=time.time();o.append(tone(frame(t,base,FR,l)));print(time.time()-a)
I=np.vstack([np.hstack(o[:3]),np.hstack(o[3:])]);cv2.imwrite('/tmp/t.jpg',cv2.resize((I[...,::-1]*255).astype(np.uint8),(1800,1500),interpolation=cv2.INTER_AREA))
cv2.imwrite('/tmp/t5.jpg',(o[4][...,::-1]*255).astype(np.uint8))
