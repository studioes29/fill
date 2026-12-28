import sys,os,cv2,numpy as np,time
ARGS=sys.argv[1:];sys.argv=['x','rien']
import importlib;M_=importlib.import_module(os.environ.get('ST','st7'));globals().update({k:v for k,v in vars(M_).items() if not k.startswith('__')})
Wd=int(ARGS[0]);NE=int(ARGS[1]);SOR=ARGS[2];a0=float(ARGS[3]) if len(ARGS)>3 else 0;a1=float(ARGS[4]) if len(ARGS)>4 else 1e9
os.makedirs(SOR+'/n',exist_ok=True);H=Wd*16//9
i0=int(a0*F);i1=min(int(DUR*F),int(a1*F));z=time.time()
for i in range(i0,i1):
    f=f'{SOR}/n/{i+1:04d}.jpg'
    if os.path.exists(f):continue
    cv2.imwrite(f,dev(rendu(i/F,Wd,H,NE),i),[1,95])
    if i%60==0:print(i,round(time.time()-z),flush=True)
print('fini',round(time.time()-z))