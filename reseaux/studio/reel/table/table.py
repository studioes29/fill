import os
exec(open('lib7.py').read())
import cv2
PX=float(os.environ.get('PX',150));TW,TH=24.,42.667
sc.render.resolution_x,sc.render.resolution_y=int(TW*PX)//2*2,int(TH*PX)//2*2;sc.render.resolution_percentage=100;sc.render.use_motion_blur=False
DD=95.;co.location=(0,0,DD);cam.sensor_height=24;cam.lens=24*DD/TH;cam.dof.use_dof=False
bpy.data.objects['Plane'].scale=(3,3,1)
# (nom, x, y, largeur, angle)
Z=[]
def zone(m,cx,cy,w,h): Z.append((m,cx,cy,w,h))
zone('mp',-5.9,13.0,11.5,15.9);zone('mc',5.9,13.0,11.5,15.9);zone('ms',-5.9,-13.0,11.5,15.9);zone('mo',5.9,-13.0,11.5,15.9);zone('mf',-5.9,0,11.5,9.3);zone('mg',5.9,0,11.5,9.3)
def quatre(cx,cy,hero,L,seed):
    q=np.random.default_rng(seed).uniform(-1,1,(12,3));o=[]
    P=[(-4.35,3.35),(-4.45,-.95),(-4.2,-5.35),(4.35,4.1),(4.45,-.35),(4.2,-4.75),(-1.45,-5.45),(1.6,-5.6),(-1.5,3.75),(1.5,3.95)]
    for i,(n,(x,y)) in enumerate(zip(L,P)): o.append((n,cx+x+q[i,0]*.12,cy+y+q[i,1]*.14,2.75,q[i,2]*5.5))
    o.append((hero,cx,cy-.75,4.9,0));return o
A=[]
A+=quatre(-5.9,12.2,'h2',['a1','a3','a5','a2','a4','a6','a7','a8','a9','a10'],3)
A+=quatre(5.9,12.2,'h4',['k2','k3','k1','k5','k4','k6','k8','k7'],5)
A+=quatre(-5.9,-13.8,'h3',['s2','s1','s4','s5','s3','s7','s6'],8)
A+=quatre(5.9,-13.8,'h5',['o4','o1','o7','o5','o2','o3','o6'],11)
A+=[('f1',-10.1,-1.5,2.7,-4),('f2',-3.3,1.2,2.7,5),('f3',-3.7,-2.6,2.6,-3),('h6',-6.95,-.95,4.0,0)]
import math as M
for i in range(7):
    a=-58+i*19.; A.append((f'g{i+1}',7.1+3.25*M.sin(M.radians(a)),-3.75+3.45*M.cos(M.radians(a)),2.6,a))
A+=[('h7',7.1,-1.35,3.9,0),('h1',0,-.75,3.9,0)]
S_=20.;Hm=np.zeros((int(50*S_),int(32*S_)),np.float32)
for m,cx,cy,w,h in Z:
    o=card(m,w,h,.55,.03,m_front(m),None,EDGE);o.location=(cx,cy,.018)
    x0,x1,y0,y1=[int(v) for v in ((cx-w/2+16)*S_,(cx+w/2+16)*S_,(25-cy-h/2)*S_,(25-cy+h/2)*S_)];Hm[y0:y1,x0:x1]=.034
POS={}
for n,x,y,w,a in A:
    h=w*489/313;t=.013 if n[0]=='g' else (.034 if n[0]!='h' else .055);r=M.radians(a)
    P=np.array([[u*M.cos(r)+v*M.sin(r)+x,-u*M.sin(r)+v*M.cos(r)+y] for u,v in((-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2))])
    m=np.zeros(Hm.shape,np.uint8);cv2.fillPoly(m,[np.stack([(P[:,0]+16)*S_,(25-P[:,1])*S_],1).astype(np.int32)],1);z0=float(Hm[m>0].max());z=z0+(.42 if n=='h1' else .30 if n[0]=='h' else .012)+t/2;Hm[m>0]=z+t/2
    ed=EDGEV if n[0]=='f' or n=='h6' else(EDGEL if n[0]=='h' else EDGE)
    o=card(n,w,h,w*22/313,t,m_front(n),None,ed);o.location=(x,y,z);o.rotation_euler=(0,0,-r);kb=o.data.shape_keys.key_blocks;q=np.random.default_rng(sum(map(ord,n))).uniform(-1,1,3)
    if n[0] not in 'gh': kb['bx'].value=.10+.08*q[0];kb['tw'].value=.10*q[1]
    POS[n]=(x,y,w,a)
json.dump(POS,open('table.json','w'))
PH.default_value=.18
N=int(os.environ.get('N',1));ov=.006;sc.render.use_border=N>1;sc.render.use_crop_to_border=True
for i in range(N):
    if N>1: sc.render.border_min_x=0;sc.render.border_max_x=1;sc.render.border_min_y=max(0,i/N-ov);sc.render.border_max_y=min(1,(i+1)/N+ov)
    t0=time.time();sc.render.filepath=os.path.abspath(f"{os.environ.get('OUT','tb')}{i}.exr");bpy.ops.render.render(write_still=True);print('rendu',i,time.time()-t0,flush=True)
