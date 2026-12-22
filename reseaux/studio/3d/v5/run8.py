from flip import *
from multiprocessing import Pool
base=np.load('base8.npy').astype(np.float32);FR=fronts();N=300
def go(i):
    t=i/30;im=tone(frame(t,base,FR,light(t)))
    n=np.random.default_rng(i%7).uniform(-.5,.5,(H,W,1))
    cv2.imwrite(f'f8/{i:04d}.jpg',np.clip(im[...,::-1]*255+n+.5,0,255).astype(np.uint8),[1,96])
if __name__=='__main__':
    os.makedirs('f8',exist_ok=True)
    with Pool(2) as p: p.map(go,range(N),chunksize=5)
