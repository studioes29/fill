import bpy,math,sys,os,time,numpy as np
sys.path.insert(0,'../v5')
W,H=1080,1350;U=100.;CW,CH=2.16,3.375;D=27.
FPS=24
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene;sc.render.engine='CYCLES';cy=sc.cycles
cy.device='CPU';cy.samples=int(os.environ.get('SPP',32));cy.use_adaptive_sampling=True;cy.adaptive_threshold=.02;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.denoising_input_passes='RGB_ALBEDO_NORMAL';cy.denoising_prefilter=os.environ.get('PF','ACCURATE');cy.use_auto_tile=False
cy.max_bounces=4;cy.diffuse_bounces=2;cy.glossy_bounces=3;cy.transmission_bounces=0;cy.caustics_reflective=False;cy.caustics_refractive=False;cy.sample_clamp_indirect=3
sc.render.use_persistent_data=True
sc.render.resolution_x,sc.render.resolution_y=W,H;sc.render.resolution_percentage=int(os.environ.get('RES',100))
sc.render.fps=FPS;sc.view_settings.view_transform='Standard';sc.render.image_settings.file_format='OPEN_EXR';sc.render.image_settings.color_depth='16'
sc.render.use_motion_blur=True;sc.render.motion_blur_shutter=.4
lin=lambda c:tuple(((int(c[i:i+2],16)/255)**2.2) for i in (0,2,4))+(1,)
# camera
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co
co.location=(0,0,D);cam.sensor_fit='VERTICAL';cam.sensor_height=24;cam.lens=24*D/13.5;cam.clip_end=200
cam.dof.use_dof=True;cam.dof.focus_distance=D;cam.dof.aperture_fstop=.42*cam.lens/50
# materiaux
def nodes(m): m.use_nodes=True;n=m.node_tree;n.nodes.clear();return n
def img(n,p,raw=False,uv=None):
    t=n.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(os.path.abspath(p),check_existing=True);t.interpolation='Cubic';t.extension='EXTEND'
    if raw:t.image.colorspace_settings.name='Non-Color'
    if uv:u=n.nodes.new('ShaderNodeUVMap');u.uv_map=uv;n.links.new(u.outputs[0],t.inputs[0])
    return t
def out(n,s): o=n.nodes.new('ShaderNodeOutputMaterial');n.links.new(s,o.inputs[0])
def bsdf(n,**k):
    b=n.nodes.new('ShaderNodeBsdfPrincipled')
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=v
    return b
def noise(n,scale,detail=3,coord='Object',stretch=(1,1,1)):
    c=n.nodes.new('ShaderNodeTexCoord');m=n.nodes.new('ShaderNodeMapping');m.inputs['Scale'].default_value=stretch;t=n.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=scale;t.inputs['Detail'].default_value=detail
    n.links.new(c.outputs[coord],m.inputs[0]);n.links.new(m.outputs[0],t.inputs[0]);return t
def bump(n,h,st,dist,normal=None):
    b=n.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=st;b.inputs['Distance'].default_value=dist;n.links.new(h,b.inputs['Height'])
    if normal:n.links.new(normal,b.inputs['Normal'])
    return b.outputs[0]
def add(n,a,b,fa=1.,fb=1.):
    x=n.nodes.new('ShaderNodeMath');x.operation='MULTIPLY';x.inputs[1].default_value=fa;n.links.new(a,x.inputs[0]);y=n.nodes.new('ShaderNodeMath');y.operation='MULTIPLY_ADD';y.inputs[1].default_value=fb;n.links.new(b,y.inputs[0]);n.links.new(x.outputs[0],y.inputs[2]);return y.outputs[0]
def tile(n,p,size):
    c=n.nodes.new('ShaderNodeTexCoord');m=n.nodes.new('ShaderNodeMapping');m.inputs['Scale'].default_value=(1/size,)*3;t=img(n,p,True);t.extension='REPEAT';t.interpolation='Linear'
    n.links.new(c.outputs['Object'],m.inputs[0]);n.links.new(m.outputs[0],t.inputs[0]);return t
def m_table():
    m=bpy.data.materials.new('table');n=nodes(m);b=bsdf(n,Base_Color=lin('EFE6D8'),Roughness=.92,Specular_IOR_Level=.25)
    h=tile(n,'t/pap.png',15.).outputs[0]
    n.links.new(bump(n,h,.38,.04),b.inputs['Normal'])
    out(n,b.outputs[0]);return m
def m_front(k):
    m=bpy.data.materials.new('f'+k);n=nodes(m);t=img(n,f't/{k}.png',uv='front');b=bsdf(n,Roughness=.45,Specular_IOR_Level=.15,Coat_Weight=.25,Coat_Roughness=.16)
    n.links.new(t.outputs[0],b.inputs['Base Color'])
    h=tile(n,'t/ond.png',9.);nn=bump(n,h.outputs[0],.3,.06);n.links.new(nn,b.inputs['Coat Normal'])
    out(n,b.outputs[0]);return m
def m_back():
    m=bpy.data.materials.new('back');n=nodes(m)
    w=tile(n,'t/ond.png',9.);g=tile(n,'t/pap.png',7.);soft=w.outputs[0]
    nm=n.nodes.new('ShaderNodeNormalMap');nm.uv_map='back';n.links.new(img(n,'t/n.png',True,'back').outputs[0],nm.inputs['Color'])
    fo=bsdf(n,Base_Color=(.93,.92,.93,1),Metallic=1.,Roughness=float(os.environ.get('FR',.07)));n.links.new(bump(n,soft,.3,.05,nm.outputs[0]),fo.inputs['Normal'])
    ma=img(n,'t/foil.png',True,'back');tx=img(n,'t/txt.png',True,'back')
    # carton noir mat, legerement foule autour de la dorure
    ca=bsdf(n,Roughness=.66,Specular_IOR_Level=.2);mx=n.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=lin('151211');mx.inputs[7].default_value=lin('F3E9DA');n.links.new(tx.outputs[0],mx.inputs[0]);n.links.new(mx.outputs[2],ca.inputs['Base Color'])
    n.links.new(bump(n,ma.outputs[0],.25,-.012,bump(n,g.outputs[0],.5,.022)),ca.inputs['Normal'])
    s=n.nodes.new('ShaderNodeMixShader');n.links.new(ma.outputs[0],s.inputs[0]);n.links.new(ca.outputs[0],s.inputs[1]);n.links.new(fo.outputs[0],s.inputs[2]);out(n,s.outputs[0]);return m
def m_edge(c='2A2523'):
    m=bpy.data.materials.new('edge');n=nodes(m);b=bsdf(n,Base_Color=lin(c),Roughness=.5);out(n,b.outputs[0]);return m
BACK=m_back();EDGE=m_edge();EDGEL=m_edge('E9E2E6')
# maillage de carte : rangees lissees, coins ronds, chant biseaute
def card(name,w,h,r,t,front,cell=None,edge=None):
    b=min(.35*t,.012);nx=18
    ang=[0,12,25,40,56,73,90]
    def layer(ins,z,rr):
        hw,hh,q=w/2-ins,h/2-ins,max(rr-ins,1e-4)
        dys=[(r-ins)*(1-math.cos(math.radians(a))) for a in ang];ys=[hh-d for d in dys];ws=[hw if d>=q else hw-q+math.sqrt(max(0,q*q-(q-d)**2)) for d in dys]
        mid=np.linspace(hh-(r-ins),-(hh-(r-ins)),26)[1:-1]
        Y=ys+list(mid)+[-y for y in ys[::-1]];X=ws+[hw]*len(mid)+ws[::-1]
        return np.array([[(-1+2*i/nx)*x,y,z] for x,y in zip(X,Y) for i in range(nx+1)])
    def full(rr): return np.concatenate([layer(b,t/2,rr),layer(0,t/2-b,rr),layer(0,-t/2+b,rr),layer(b,-t/2,rr)])
    V=full(r);n1=nx+1;nr=len(V)//4//n1;L=len(V)//4;F=[];M=[]
    idx=lambda l,j,i:l*L+j*n1+i
    for j in range(nr-1):
        for i in range(nx): F.append((idx(0,j,i),idx(0,j+1,i),idx(0,j+1,i+1),idx(0,j,i+1)));M.append(0)
    for j in range(nr-1):
        for i in range(nx): F.append((idx(3,j,i),idx(3,j,i+1),idx(3,j+1,i+1),idx(3,j+1,i)));M.append(1)
    ring=[(0,i) for i in range(nx)]+[(j,nx) for j in range(nr-1)]+[(nr-1,i) for i in range(nx,0,-1)]+[(j,0) for j in range(nr-1,0,-1)]
    for l in range(3):
        for a in range(len(ring)):
            p,q=ring[a],ring[(a+1)%len(ring)];F.append((idx(l,*p),idx(l,*q),idx(l+1,*q),idx(l+1,*p)));M.append(2)
    me=bpy.data.meshes.new(name);me.from_pydata(V.tolist(),[],F);me.polygons.foreach_set('material_index',M);me.polygons.foreach_set('use_smooth',[m<2 for m in M])
    vi=np.empty(len(me.loops),int);me.loops.foreach_get('vertex_index',vi)
    uf=me.uv_layers.new(name='front');P=V[vi];uf.data.foreach_set('uv',np.stack([P[:,0]/w+.5,P[:,1]/h+.5],1).ravel().astype(np.float32))
    if cell is not None:
        Q=full(1e-3)[vi];rw,cl=cell;ub=me.uv_layers.new(name='back');ub.data.foreach_set('uv',np.stack([(cl+.5-Q[:,0]/w)/5,1-(rw+.5-Q[:,1]/h)/4],1).ravel().astype(np.float32))
    for m in (front,BACK,edge or EDGE): me.materials.append(m)
    me.set_sharp_from_angle(angle=math.radians(25))
    o=bpy.data.objects.new(name,me);sc.collection.objects.link(o)
    o.shape_key_add(name='B');n=V/[w/2,h/2,1]
    for k,z in (('bx',n[:,0]**2),('by',n[:,1]**2),('tw',n[:,0]*n[:,1])):
        s=o.shape_key_add(name=k);s.slider_min=-10;s.slider_max=10;Z=V.copy();Z[:,2]+=z*.1;s.data.foreach_set('co',Z.ravel().astype(np.float32))
    s=o.shape_key_add(name='sq');s.data.foreach_set('co',full(1e-3).ravel().astype(np.float32))
    for k in o.data.shape_keys.key_blocks[1:]:k.value=0
    return o
# table
bpy.ops.mesh.primitive_plane_add(size=80);bpy.context.object.data.materials.append(m_table())
# lumieres
from mathutils import Vector
def area(loc,size,power,col,sy=None):
    l=bpy.data.lights.new('a','AREA');l.size=size;l.energy=power;l.color=col
    if sy:l.shape='RECTANGLE';l.size_y=sy
    o=bpy.data.objects.new('a',l);sc.collection.objects.link(o);o.location=loc;o.rotation_euler=(-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
KEY=area((-15.5,21.5,24.5),7.5,float(os.environ.get('KEY',12600)),(1,.955,.89))
# studio vu par les reflets
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;n=w.node_tree;n.nodes.clear()
tc=n.nodes.new('ShaderNodeTexCoord');dt=n.nodes.new('ShaderNodeVectorMath');dt.operation='DOT_PRODUCT';dt.inputs[1].default_value=(.62*2.4,-.78*2.4,0);n.links.new(tc.outputs['Generated'],dt.inputs[0])
ph=n.nodes.new('ShaderNodeMath');ph.operation='ADD';n.links.new(dt.outputs['Value'],ph.inputs[0]);PH=ph.inputs[1]
wz=n.nodes.new('ShaderNodeTexNoise');wz.inputs['Scale'].default_value=2.2;n.links.new(tc.outputs['Generated'],wz.inputs[0]);wa=n.nodes.new('ShaderNodeMath');wa.operation='MULTIPLY_ADD';wa.inputs[1].default_value=.1;n.links.new(wz.outputs[0],wa.inputs[0]);n.links.new(ph.outputs[0],wa.inputs[2])
fr=n.nodes.new('ShaderNodeMath');fr.operation='FRACT';n.links.new(wa.outputs[0],fr.inputs[0])
stops=[(0,'F3D9C6',.52),(26,'F7B9CC',.42),(52,'A98AE6',.17),(80,'5B4599',.07),(104,'C9A9F2',.42),(126,'FFD9E4',.95),(138,'FFFAF2',1.7),(150,'FFE2BC',1.0),(176,'F0A98E',.45),(204,'A877AE',.11),(230,'E8B8D4',.3),(255.9,'F3D9C6',.52)]
cr=n.nodes.new('ShaderNodeValToRGB');n.links.new(fr.outputs[0],cr.inputs[0]);E=cr.color_ramp.elements
while len(E)<len(stops): E.new(.5)
for e,(p,c,g) in zip(E,stops): e.position=p/256;q=lin(c);e.color=(q[0]*g,q[1]*g,q[2]*g,1)
b1=n.nodes.new('ShaderNodeBackground');n.links.new(cr.outputs[0],b1.inputs[0]);b1.inputs[1].default_value=float(os.environ.get('ENV',1.45))
b2=n.nodes.new('ShaderNodeBackground');b2.inputs[0].default_value=(.93,.95,1,1);b2.inputs[1].default_value=float(os.environ.get('SKY',.55))
lp=n.nodes.new('ShaderNodeLightPath');mx=n.nodes.new('ShaderNodeMixShader');n.links.new(lp.outputs['Is Glossy Ray'],mx.inputs[0]);n.links.new(b2.outputs[0],mx.inputs[1]);n.links.new(b1.outputs[0],mx.inputs[2]);ow=n.nodes.new('ShaderNodeOutputWorld');n.links.new(mx.outputs[0],ow.inputs[0])
# cartes voisines de la page 7
T=.030
PXY=lambda x,y:((x-540)/U,-(y-675)/U)
r8=math.radians(-46+13.1*7);g8=(520+600*math.sin(r8)*.86-1080,1010-600*math.cos(r8),350,(-46+13.1*7)*.8)
def static(k,x,y,w,a,z,edge=None):
    W_=w/U;o=card(k,W_,W_*489/313,W_*22/313,T if k[0]=='h' else .005,m_front(k),None,edge);X,Y=PXY(x,y);o.location=(X,Y,z);o.rotation_euler=(0,0,-math.radians(a));o.data.shape_keys.key_blocks['bx'].value=.25 if k[0]=='h' else 0;return o
r7=math.radians(-46+13.1*6);static('g7',520+600*math.sin(r7)*.86-1080,1010-600*math.cos(r7),350,(-46+13.1*6)*.8,.003)
static('g8',*g8,.009);static('h7',520-1080,800,580,0,.46,EDGEL)
# les 20 cartes
os.chdir('../v5');import flip;os.chdir('../v6')
LO=flip.LO;JIT=np.random.default_rng(29).uniform(-1,1,(20,6));LS=flip.LS
sm=lambda x:x*x*x*(x*(6*x-15)+10);cl=lambda x:min(1.,max(0.,x))
OB=[]
for i in range(20):
    o=card(f'r{i+1}',CW,CH,CW*22/313,T,m_front(f'r{i+1}'),divmod(i,5));o.rotation_mode='QUATERNION';OB.append(o)
from mathutils import Quaternion
T0,DUR=.85,1.05;LAST=T0+4*.17+3*.075+DUR
def pose(i,t):
    r,c=divmod(i,5);d=T0+c*.17+r*.075+JIT[i,0]*.05;q=(t-d)/DUR;p=cl(q);x,y,a=LO[i];X0,Y0=PXY(x,y);X1,Y1=(c+.5)*CW-5.4,6.75-(r+.5)*CH
    # retournement : depart souple, chute, petit rebond
    e=p**1.9*(1.9-.9*p) if p<1 else 1.;e=sm(p)*.45+e*.55
    phi=math.pi*e
    if q>1: k=(q-1)*DUR;phi=math.pi-math.radians(5.5)*abs(math.sin(k*19))*math.exp(-k*11)
    m=sm(cl(q/.96));s=LS+(.9965-LS)*m
    lk=sm(cl((t-LAST-.05)/.5));s+=.0035*lk
    hop=math.sin(math.pi*cl(p))**1.3*(1.05+.35*JIT[i,1])
    ax=math.radians(16*JIT[i,2]+10)*math.sin(phi)
    z=T/2+.014+CW/2*s*abs(math.sin(phi))+CH/2*s*abs(math.sin(ax))*abs(math.sin(phi))*.7+hop*.8
    z+= (.0 if q<=0 else 0)
    A=-math.radians(a)*(1-m)+math.radians(JIT[i,3]*2.2)*math.sin(math.pi*m)
    X=X0+(X1-X0)*m+math.sin(math.pi*m)*.12*JIT[i,4];Y=Y0+(Y1-Y0)*m+math.sin(math.pi*m)*.10*JIT[i,5]
    Q=Quaternion((math.sin(ax),math.cos(ax),0),phi)@Quaternion((0,0,1),A)
    if q>1: # calage final : infime devers, garde les reflets vivants
        Q=Quaternion((1,0,0),math.radians(.10*JIT[i,4]))@Quaternion((0,1,0),math.radians(.12*JIT[i,5]))@Q
    # flexion
    v=math.sin(math.pi*cl(p));bx=.22*(1-m)+1.5*math.sin(2*math.pi*cl(p))*v-.05*m;by=.12*(1-m)+.9*JIT[i,1]*v;tw=.18*JIT[i,2]*(1-m)+1.2*JIT[i,3]*v
    if q>1:k=(q-1)*DUR;bx+=.5*math.sin(k*30)*math.exp(-k*9)
    z+=.1*max(0,bx,by)*0+abs(bx)*.03*v
    return (X,Y,z),Q,s,bx,by,tw,lk
def phase(t): return .07*t+.62*sm(cl((t-2.7)/3.0))
def keys(f0,f1):
    for f in range(f0-1,f1+2):
        t=f/FPS
        for i,o in enumerate(OB):
            L,Q,s,bx,by,tw,lk=pose(i,t);o.location=L
            if f>f0-1 and Q.dot(o.rotation_quaternion)<0:Q=-Q
            o.rotation_quaternion=Q;o.scale=(s,s,1)
            for p in ('location','rotation_quaternion','scale'):o.keyframe_insert(p,frame=f)
            kb=o.data.shape_keys.key_blocks
            for k,v in (('bx',bx),('by',by),('tw',tw),('sq',lk)):kb[k].value=v;kb[k].keyframe_insert('value',frame=f)
        PH.default_value=phase(t);PH.keyframe_insert('default_value',frame=f)
def render(f,p): sc.frame_set(f);sc.render.filepath=os.path.abspath(p);bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    fs=[int(x) for x in sys.argv[1].split(',')];keys(min(fs),max(fs))
    for f in fs:
        a=time.time();render(f,f'e/{f:04d}.exr');print('T',f,time.time()-a,flush=True)
