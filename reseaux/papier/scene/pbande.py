import sys,os;os.environ['REPRISE']='1';sys.argv=['x']
exec(open('objets4.py').read().split("if 'cle' in sys.argv")[0]);os.chdir('/tmp/w/pap')
bpy.ops.wm.read_factory_settings(use_empty=True)
K=lambda f,w,h:np.array([[f/24*h,0,w/2],[0,f/24*h,h/2],[0,0,1.]])
a=math.radians(89.3-85.0);R=np.array([[1,0,0],[0,math.cos(a),-math.sin(a)],[0,math.sin(a),math.cos(a)]])
K1,K2=K(45,1080,1350),K(50,860,1000);best=None
old=cv2.imread('/tmp/w/porte8_old.png').astype('f4');n8=lire('porte8',1.)[...,:3]
for r in(R,R.T):
    H=K2@r@np.linalg.inv(K1);w=cv2.warpPerspective(n8,H,(860,1000)).astype('f4');e=np.abs(w-old)[200:800].mean();print(e)
    if best is None or e<best[0]:best=(e,H)
H=best[1];m=cv2.warpPerspective(np.full((1350,1080),255,'u1'),H,(860,1000));m[-1]=0;m=np.pad(m[:-1],((1,1),(1,1)));m[0]=m[1];m=np.clip(cv2.distanceTransform((m[:,1:-1]>250).astype('u1'),cv2.DIST_L2,5)/40,0,1)[...,None][:1000]
for i in range(9):
    w=cv2.warpPerspective(lire(f'porte{i}',1.)[...,:3],H,(860,1000),flags=cv2.INTER_CUBIC).astype('f4');o=cv2.imread(f't/porte{i}.png').astype('f4');mm=m if m.shape[0]==1000 else m[:1000];cv2.imwrite(f't/porten{i}.png',(w*mm+o*(1-mm)).clip(0,255).astype('u1'))
import shutil
for i in range(9):shutil.copy(f't/porten{i}.png',f't/porte{i}.png')
cv2.imwrite('/tmp/w/v.jpg',np.hstack([cv2.imread(f't/porte{i}.png') for i in(1,4,8)]))
