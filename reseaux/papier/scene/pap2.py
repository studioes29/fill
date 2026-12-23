"""Papier en vraie lumière : feuilles qui se soulèvent, bords déchirés, carton, agrafes. Blender (bpy), lumière d'une fenêtre."""
import bpy,math,os,cv2,numpy as np
from mathutils import Vector
U=100.;W,H=1080,1350
S=lambda c:tuple(((int(c[i:i+2],16)/255+.055)/1.055)**2.4 if int(c[i:i+2],16)>10 else int(c[i:i+2],16)/255/12.92 for i in(0,2,4))+(1,)
X=lambda px:(px-W/2)/U
Y=lambda py:-(py-H/2)/U
def grains():
    if os.path.exists('t/fib.png'):return
    r=np.random.default_rng(1);n=1024
    def b(s):
        a=r.normal(0,1,(n,n)).astype('f4');k=np.fft.fftfreq(n);f=np.exp(-((k[:,None]**2+k[None]**2)*(s*6.28)**2/2));o=np.real(np.fft.ifft2(np.fft.fft2(a)*f));return o/o.std()
    g=.62*b(.9)+.42*b(2.4)+.10*b(14);cv2.imwrite('t/fib.png',np.clip(128+g*34,0,255).astype('u1'))
def scene(soleil=2.55,angle=5.5,dirl=(-10,11,13),ciel=.50,spp=80,tilt=0):
    grains();bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;sc.render.engine='CYCLES';c=sc.cycles
    c.device='CPU';c.samples=int(os.environ.get('SPP',spp));c.use_adaptive_sampling=True;c.adaptive_threshold=.045;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_input_passes='RGB_ALBEDO_NORMAL';c.denoising_prefilter='ACCURATE'
    c.max_bounces=4;c.diffuse_bounces=2;c.glossy_bounces=2;c.transmission_bounces=2;c.sample_clamp_indirect=4;c.caustics_reflective=False;c.caustics_refractive=False
    sc.render.resolution_x,sc.render.resolution_y=W,H;sc.render.resolution_percentage=int(os.environ.get('RES',150));sc.view_settings.view_transform='Raw' if 0 else 'Standard'
    sc.render.image_settings.file_format='OPEN_EXR';sc.render.image_settings.color_mode='RGB'
    t=math.radians(tilt);cam=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',cam);sc.collection.objects.link(o);sc.camera=o;cam.type='PERSP';cam.sensor_fit='VERTICAL';cam.lens=85;cam.sensor_height=24;d=H/U/2/(12/85);o.location=(0,-d*math.sin(t),d*math.cos(t));o.rotation_euler=(t,0,0)
    sl=bpy.data.lights.new('s','SUN');sl.energy=soleil;sl.angle=math.radians(angle);sl.color=(1,.965,.915);so=bpy.data.objects.new('s',sl);sc.collection.objects.link(so);so.rotation_euler=(-Vector(dirl)).to_track_quat('-Z','Y').to_euler()
    wd=bpy.data.worlds.new('w');sc.world=wd;wd.use_nodes=True;b=wd.node_tree.nodes['Background'];b.inputs[0].default_value=(.93,.95,1,1);b.inputs[1].default_value=ciel
    return sc
def papier(tex=None,col='F6EFE3',ro=.88,grain=.35,ech=5.,trans=.10,verso='F3EBDD',sp=.18,objet=False,dist=.012):
    """recto imprimé, verso nu, un peu de lumière qui traverse"""
    m=bpy.data.materials.new('p');m.use_nodes=True;t=m.node_tree;t.nodes.clear();L=t.links;N=t.nodes.new;b=N('ShaderNodeBsdfPrincipled');b.inputs['Roughness'].default_value=ro;b.inputs['Specular IOR Level'].default_value=sp
    c=N('ShaderNodeTexCoord');co=N('ShaderNodeRGB');co.outputs[0].default_value=S(col);src=co.outputs[0]
    if tex:
        i=N('ShaderNodeTexImage');i.image=bpy.data.images.load(os.path.abspath(tex));i.interpolation='Cubic';i.extension='EXTEND'
        if objet:
            mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=(U/W,U/H,1);mp.inputs['Location'].default_value=(.5,.5,0);L.new(c.outputs['Object'],mp.inputs[0]);L.new(mp.outputs[0],i.inputs[0])
        else:u=N('ShaderNodeUVMap');L.new(u.outputs[0],i.inputs[0])
        src=i.outputs[0]
    ge=N('ShaderNodeNewGeometry');mx=N('ShaderNodeMix');mx.data_type='RGBA';L.new(ge.outputs['Backfacing'],mx.inputs[0]);L.new(src,mx.inputs[6]);mx.inputs[7].default_value=S(verso or col)
    if verso is None:L.new(src,mx.inputs[7])
    L.new(mx.outputs[2],b.inputs['Base Color'])
    mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1/ech,)*3;f=N('ShaderNodeTexImage');f.image=bpy.data.images.load(os.path.abspath('t/fib.png'),check_existing=True);f.image.colorspace_settings.name='Non-Color';
    L.new(c.outputs['Object'],mp.inputs[0]);L.new(mp.outputs[0],f.inputs[0]);p=N('ShaderNodeBump');p.inputs['Strength'].default_value=grain;p.inputs['Distance'].default_value=dist;L.new(f.outputs[0],p.inputs['Height']);L.new(p.outputs[0],b.inputs['Normal'])
    out=N('ShaderNodeOutputMaterial')
    if trans:
        tr=N('ShaderNodeBsdfTranslucent');L.new(mx.outputs[2],tr.inputs[0]);ms=N('ShaderNodeMixShader');ms.inputs[0].default_value=trans;L.new(b.outputs[0],ms.inputs[1]);L.new(tr.outputs[0],ms.inputs[2]);L.new(ms.outputs[0],out.inputs[0])
    else:L.new(b.outputs[0],out.inputs[0])
    return m
def metal(col='C9CCD0',ro=.28):
    m=bpy.data.materials.new('m');m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=S(col);b.inputs['Metallic'].default_value=1;b.inputs['Roughness'].default_value=ro;return m
def obj(V,F,m,uv=None,lisse=True):
    me=bpy.data.meshes.new('o');me.from_pydata([tuple(v) for v in V],[],F);
    if uv is not None:
        u=me.uv_layers.new(name='UVMap');k=np.empty(len(me.loops),'i4');me.loops.foreach_get('vertex_index',k);u.data.foreach_set('uv',np.asarray(uv,'f4')[k].ravel())
    if lisse:
        for q in me.polygons:q.use_smooth=True
    me.materials.append(m);o=bpy.data.objects.new('o',me);bpy.context.scene.collection.objects.link(o);return o
def grille(P,nx,ny):
    I=np.arange((nx+1)*(ny+1)).reshape(ny+1,nx+1);return np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4).tolist()
def feuille(x0,y0,w,h,z,m,forme=None,nx=120,ny=150,haut=None,rot=0,cx=0,cy=0,ep=.006):
    """feuille en coordonnées locales (0,0 en haut à gauche, y vers le bas) ; haut(u) : bord supérieur déchiré ; forme(x,y)->(x,y,z)"""
    u,v=np.meshgrid(np.linspace(0,1,nx+1),np.linspace(1,0,ny+1));x=u*w;top=haut(u) if haut else 0;y=top+v*(h-top);uv=np.stack([u,1-y/h],-1).reshape(-1,2)
    X_,Y_,Z_=forme(x,y) if forme else (x,y,np.zeros_like(x))
    a=math.radians(rot);dx,dy=X_-w/2,-(Y_-h/2)
    P=np.stack([x0+w/2+dx*math.cos(a)-dy*math.sin(a),y0-h/2+dx*math.sin(a)+dy*math.cos(a),z+Z_],-1).reshape(-1,3)
    return obj(P,grille(P,nx,ny),m,uv)
def coin(w,h,ouv=1.75,r=.62,ang=45,leve=.10,vague=.02,seed=0,tm=9.):
    """coin bas droit qui s'enroule : pli cylindrique, et tout le bas qui se soulève à peine"""
    R=np.random.default_rng(seed);ph=R.uniform(0,6,4);c,s=math.cos(math.radians(ang)),math.sin(math.radians(ang));D=w*c+h*s-ouv
    def f(x,y):
        t=np.clip((y/h-.45)/.55,0,1);q=np.clip(x/w,0,1);z=leve*t**2*(.35+.65*q)+vague*(np.sin(x*.62+ph[0])*np.sin(y*.38+ph[1])+.5*np.sin(x*1.3+y*.7+ph[2])+1.5)*np.clip(y/1.5,0,1)
        d=x*c+y*s-D;k=d>0;th=np.where(k,d/r,0);t2=np.minimum(th,tm);rs=np.maximum(d-r*tm,0);a=np.where(k,r*np.sin(t2)+rs*np.cos(t2),d);b=np.where(k,r*(1-np.cos(t2))+rs*np.sin(t2),0);return x+(a-d)*c,y+(a-d)*s,z+b
    return f
def dechire(w,y0,amp=.05,seed=0,ncol=600):
    """bord déchiré : grandes ondes, dents fines, fibres"""
    r=np.random.default_rng(seed);xs=np.linspace(0,1,ncol);n=np.zeros(ncol)
    for k,a in((3,.9),(9,.6),(28,.45),(90,.30),(260,.16)):n+=np.interp(xs,np.linspace(0,1,k+2),r.normal(0,a,k+2))
    n-=np.linspace(n[0],n[-1],ncol);return lambda u:y0+amp*np.interp(u,xs,n)
def pave(x0,x1,y0,y1,z0,z1,m,bis=.03,seg=4):
    V=[(x,y,z) for z in(z0,z1) for y in(y0,y1) for x in(x0,x1)];o=obj(V,[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)],m,lisse=False)
    if bis:
        b=o.modifiers.new('b','BEVEL');b.width=bis;b.segments=seg;b.limit_method='NONE'
        for q in o.data.polygons:q.use_smooth=True
    return o
def fil(P,r,m,res=10):
    c=bpy.data.curves.new('f','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=6;c.use_fill_caps=True;s=c.splines.new('BEZIER');s.bezier_points.add(len(P)-1)
    for b,p in zip(s.bezier_points,P):b.co=p;b.handle_left_type=b.handle_right_type='AUTO'
    c.resolution_u=res;c.materials.append(m);o=bpy.data.objects.new('f',c);bpy.context.scene.collection.objects.link(o);return o
def fond(col,grain=.5,ech=7):
    m=papier(col=col,verso=col,grain=grain,ech=ech,trans=0,ro=.95,sp=.12,dist=.02);return obj([(-12,-12,0),(12,-12,0),(12,12,0),(-12,12,0)],[(0,1,2,3)],m,lisse=False)
def rendre(f,ref=None,expo=None):
    """rendu, puis exposition calée : une feuille posée à plat garde la valeur imprimée"""
    sc=bpy.context.scene;sc.render.filepath=os.path.abspath('t/_r%d.exr'%os.getpid()+'');bpy.ops.render.render(write_still=True)
    os.environ['OPENCV_IO_ENABLE_OPENEXR']='1';q=bpy.data.images.load(sc.render.filepath);q.colorspace_settings.name='Non-Color';ww,hh=q.size;a=np.empty(ww*hh*4,'f4');q.pixels.foreach_get(a);im=a.reshape(hh,ww,4)[::-1,:,2::-1].copy()
    im=im*(expo or 1);im=np.clip(im,0,None);im=np.where(im>.86,.86+(1-np.exp(-(im-.86)/.14))*.14,im)
    s=np.where(im<=.0031308,im*12.92,1.055*np.power(np.maximum(im,1e-6),1/2.4)-.055)
    s=cv2.resize(np.clip(s,0,1).astype('f4'),(W,H),interpolation=cv2.INTER_AREA);s+=np.random.default_rng(2).normal(0,.0035,s.shape[:2])[...,None];cv2.imwrite(f,(np.clip(s,0,1)*255+.5).astype('u1'),[1,95])
