exec(open('lib7.py').read())
import cv2
SW,SH=1080,1350
os.chdir('../v5');import flip,scene;os.chdir('../v6')
S=scene.S;LO=flip.LO;JIT=np.random.default_rng(29).uniform(-1,1,(20,6));LS=flip.LS
# hauteurs : empilement
Hm=np.zeros(((1350+400)//2,(8*1080+400)//2),np.float32);INFO=[]
order=[(k,c) for k,sl in enumerate(S) for c in sl];order.sort(key=lambda q:q[1][0][0]=='h')
for k,(n,x,y,w,a) in order:
    X,Y=x+k*1080,y;hh=w*489/313;t=.013 if n[0]=='g' else (.030 if n[0]!='h' else .045)
    r=math.radians(a);P=np.array([[u*math.cos(r)-v*math.sin(r)+X,u*math.sin(r)+v*math.cos(r)+Y] for u,v in ((-w/2,-hh/2),(w/2,-hh/2),(w/2,hh/2),(-w/2,hh/2))])
    m=np.zeros(Hm.shape,np.uint8);cv2.fillPoly(m,[((P+200)/2).astype(np.int32)],1);z0=float(Hm[m>0].max())
    z=z0+(.36 if n[0]=='h' else .004)+t/2+(.006 if k==5 and n[0]!='h' else 0);Hm[m>0]=z+t/2;INFO.append((n,k,x,y,w,a,z,t))
ED=lambda n:EDGEV if n[0]=='f' or n=='h6' else (EDGEL if n[0]=='h' else EDGE)
def place(n,k,x,y,w,a,z,t,page):
    W_=w/U;o=card(n,W_,W_*489/313,W_*22/313,t,m_front(n),None,ED(n));X,Y=PXY(x+(k-page)*1080,y);o.location=(X,Y,z);o.rotation_euler=(0,0,-math.radians(a))
    kb=o.data.shape_keys.key_blocks;q=np.random.default_rng(abs(hash(n))%999 if 0 else sum(map(ord,n))).uniform(-1,1,3)
    kb['bx'].value=.10+.08*q[0] if n[0] not in 'gh' else 0;kb['tw'].value=.10*q[1] if n[0] not in 'gh' else 0
    return o
def lavande(page):
    if abs(5-page)>1:return
    m=bpy.data.materials.new('lav');n=nodes(m);b=bsdf(n,Base_Color=lin('D0C0FB'),Roughness=.85,Specular_IOR_Level=.2);n.links.new(bump(n,tile(n,'t/pap.png',9.).outputs[0],.4,.03),b.inputs['Normal']);out(n,b.outputs[0])
    bpy.ops.mesh.primitive_cube_add(size=1);o=bpy.context.object;o.scale=(10.8,15.5,.010);o.location=((5-page)*10.8,0,.006);o.data.materials.append(m)
def page(p,skip=()):
    lavande(p);r={}
    for n,k,x,y,w,a,z,t in INFO:
        X=x+(k-p)*1080
        if n in skip or not -420<X-(0)<1500: continue
        r[n]=place(n,k,x,y,w,a,z,t,p)
    return r
def render(f,p): sc.frame_set(f);sc.render.filepath=os.path.abspath(p);bpy.ops.render.render(write_still=True)
