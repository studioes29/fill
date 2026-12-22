exec(open('lib7.py').read())
sc.render.resolution_x=sc.render.resolution_y=1080;H=10.8;cam.lens=24*D/H;cam.dof.use_dof=False;sc.render.use_motion_blur=False
k=sys.argv[1];PH.default_value=float(os.environ.get('PHV',.1))
TB=[o for o in sc.collection.objects if o.name.startswith('Plane')][0]
def sol(c,rough=.85):
    m=bpy.data.materials.new('sol');n=nodes(m);b=bsdf(n,Base_Color=lin(c),Roughness=rough,Specular_IOR_Level=.2);n.links.new(bump(n,tile(n,'t/pap.png',9.).outputs[0],.42,.035),b.inputs['Normal']);out(n,b.outputs[0]);TB.data.materials[0]=m
def poser(n,w,h,r,t,loc,rot,front=None,edge=None,bx=0,tw=0):
    o=card(n,w,h,r,t,front or m_front(n),None,edge or EDGE);o.location=loc;o.rotation_euler=tuple(math.radians(a) for a in rot);kb=o.data.shape_keys.key_blocks;kb['bx'].value=bx;kb['tw'].value=tw;return o
def plein(c,rough=.5,spec=.4,coat=0.):
    m=bpy.data.materials.new('c');n=nodes(m);b=bsdf(n,Base_Color=lin(c),Roughness=rough,Specular_IOR_Level=spec,Coat_Weight=coat,Coat_Roughness=.12);out(n,b.outputs[0]);return m
R=489/313
if k=='photo':
    sol('1E1A19');w=5.0
    poser('a1',w,w*R,w*22/313,.07,(-1.9,.1,.35),(3,-4,17),bx=.6);poser('a5',w,w*R,w*22/313,.07,(1.95,-.1,.55),(3,5,-16),bx=.6)
    w=5.75;poser('hb1',w,w*978/626,w*22/313,.09,(0,-.25,1.35),(-5,7,3),edge=EDGEL)
if k=='saisons':
    sol('E9E0D2');pg_=plein('F6F1E8',.8,.1);w=6.3;h=w*923/700
    poser('b2',w,h,.06,.34,(.75,.35,.2),(0,0,-13),edge=pg_)
    poser('b2',w,h,.06,.34,(-.35,-.15,.85),(3,-7,6),edge=pg_)
if k=='sites':
    sol('1E1A19');w=8.9
    poser('b3',w,w*.8,.42,.26,(.1,-.1,1.0),(8,-9,7),edge=plein('2A2523',.4))
if k=='outils':
    sol('E9E0D2');w=5.5
    poser('b4',w,w*1290/620,.78,.42,(.1,-1.75,1.2),(9,10,-12),edge=plein('3A3634',.25,.6,.6))
if k=='fill':
    sol('BBA8F6')
    import re
    d=["M560 655C590 540 672 260 732 144C762 74 854 59 860 120C866 234 800 400 660 570C630 620 640 668 710 664C750 662 763 640 788 600","M788 600C818 540 900 260 960 144C990 74 1082 59 1088 120C1094 234 1028 400 888 570C858 620 868 668 938 664C1038 660 1088 615 1188 612C1258 610 1288 600 1318 575"]
    P=[]
    for s in d:
        q=[float(x) for x in re.findall(r'[\d.]+',s)];q=[(q[i],q[i+1]) for i in range(0,len(q),2)]
        for i in range(0,len(q)-1,3):
            a,b_,c,e=[np.array(v) for v in q[i:i+4]]
            for t in np.linspace(0,1,40,endpoint=False): P.append(a*(1-t)**3+3*b_*t*(1-t)**2+3*c*t*t*(1-t)+e*t**3)
    P.append(np.array([1318,575]));P=np.array(P);S=9.0/780;X=(P-[925,372])*[S,-S];th=-.10;X=X@np.array([[math.cos(th),math.sin(th)],[-math.sin(th),math.cos(th)]]).T
    L=np.r_[0,np.cumsum(np.hypot(*np.diff(X,axis=0).T))];rad=.60;N=1400;s=np.linspace(0,L[-1],N);x=np.interp(s,L,X[:,0]);y=np.interp(s,L,X[:,1])
    # le fil passe au dessus de lui-meme aux croisements
    z=np.full(N,rad+.02)
    for i in range(0,N,2):
        for j in range(i+140,N,2):
            dd=math.hypot(x[i]-x[j],y[i]-y[j])
            if dd<2.1*rad: z[j]=max(z[j],rad+.02+1.75*rad*(1-(dd/(2.1*rad))**2)**.5)
    kn=np.exp(-np.linspace(-2.5,2.5,121)**2);kn/=kn.sum();z=np.convolve(np.pad(z,60,mode='edge'),kn,'valid')
    # tresse : trois brins torsades
    T=np.gradient(np.stack([x,y,z],1),axis=0);T/=np.linalg.norm(T,axis=1)[:,None];U_=np.cross(T,[0,0,1]);U_/=np.linalg.norm(U_,axis=1)[:,None];V_=np.cross(U_,T)
    n1=int(N*.5)
    for br in range(3):
        a=2*math.pi*br/3+s*2*math.pi/2.5;pt=np.stack([x,y,z],1)+(U_*np.cos(a)[:,None]+V_*np.sin(a)[:,None])*rad*.50
        cu=bpy.data.curves.new('b','CURVE');cu.dimensions='3D';cu.bevel_depth=rad*.56;cu.bevel_resolution=10;cu.use_fill_caps=True;sp=cu.splines.new('POLY');sp.points.add(N-1);sp.points.foreach_set('co',np.c_[pt,np.ones(N)].ravel().astype(np.float32));sp.use_smooth=True
        o=bpy.data.objects.new('b',cu);sc.collection.objects.link(o)
        m=bpy.data.materials.new('fil');n=nodes(m);b=bsdf(n,Roughness=.72,Specular_IOR_Level=.25,Sheen_Weight=.35);tcx=n.nodes.new('ShaderNodeTexCoord');se=n.nodes.new('ShaderNodeSeparateXYZ');n.links.new(tcx.outputs['Object'],se.inputs[0])
        b.inputs['Base Color'].default_value=lin('FF8A6B');nz=noise(n,9.,4,stretch=(1,1,1));n.links.new(bump(n,nz.outputs[0],.35,.05),b.inputs['Normal']);out(n,b.outputs[0]);cu.materials.append(m)
sc.render.filepath=f'/home/claude/profil/b_{k}.exr';bpy.ops.render.render(write_still=True)
