"""Les poses : on rend une fois la lumière d'un papier vierge, puis on y imprime chaque page (lumière x encre)."""
import sys;AR=sys.argv[1:];sys.argv=['x'];sys.path.insert(0,'/tmp/w/pap')
from couv import *
ici();D='/tmp/w/p5/';EXP=1.07
def brut(f,res=100):
    sc=bpy.context.scene;sc.render.filepath=os.path.abspath(f't/_{os.path.basename(f)}.exr');sc.render.resolution_percentage=res;bpy.ops.render.render(write_still=True)
    q=bpy.data.images.load(sc.render.filepath);q.colorspace_settings.name='Non-Color';a,b=q.size;p=np.empty(a*b*4,'f4');q.pixels.foreach_get(p);bpy.data.images.remove(q);return p.reshape(b,a,4)[::-1,:,:3].copy()
def emis(k,alpha=None):
    """passe des coordonnées : feuille (u,v,1), fond (1,0,0), objet (0,1,0)"""
    m=bpy.data.materials.new('e');m.use_nodes=True;t=m.node_tree;t.nodes.clear();N=t.nodes.new;L=t.links.new;e=N('ShaderNodeEmission');o=N('ShaderNodeOutputMaterial')
    if k=='uv':
        u=N('ShaderNodeUVMap');s=N('ShaderNodeSeparateXYZ');c=N('ShaderNodeCombineXYZ');c.inputs[2].default_value=1;L(u.outputs[0],s.inputs[0]);L(s.outputs[0],c.inputs[0]);L(s.outputs[1],c.inputs[1]);L(c.outputs[0],e.inputs[0])
    else:e.inputs[0].default_value=(1,0,0,1) if k=='fond' else (0,1,0,1)
    if alpha:trou(t,e.outputs[0],o,alpha)
    else:L(e.outputs[0],o.inputs[0])
    return m
def trou(t,sortie,o,f):
    N=t.nodes.new;L=t.links.new;i=N('ShaderNodeTexImage');i.image=bpy.data.images.load(f,check_existing=True);i.image.colorspace_settings.name='Non-Color';i.extension='EXTEND';u=N('ShaderNodeUVMap');L(u.outputs[0],i.inputs[0]);tr=N('ShaderNodeBsdfTransparent');mx=N('ShaderNodeMixShader');L(i.outputs[0],mx.inputs[0]);L(tr.outputs[0],mx.inputs[1]);L(sortie,mx.inputs[2]);L(mx.outputs[0],o.inputs[0])
def percer(m,f):
    t=m.node_tree;o=[n for n in t.nodes if n.type=='OUTPUT_MATERIAL'][0];s=o.inputs[0].links[0].from_socket;trou(t,s,o,f)
def pose(n,F,G,autres=(),alpha=None):
    """F feuilles, G fond, autres objets gardés tels quels"""
    im=brut(n);sc=bpy.context.scene
    for o in F:o.data.materials[0]=emis('uv',alpha)
    G.data.materials[0]=emis('fond');k=emis('obj')
    for o in autres:o.data.materials.clear();o.data.materials.append(k)
    c=sc.cycles;c.samples=24;c.use_denoising=False;c.use_adaptive_sampling=False;sc.world.node_tree.nodes['Background'].inputs[1].default_value=0
    for o in list(sc.collection.objects):
        if o.type=='LIGHT':bpy.data.objects.remove(o)
    uv=brut(n+'_uv');np.savez_compressed(D+f'pose_{n}.npz',im=im.astype('f2'),uv=uv.astype('f4'));print('pose',n,flush=True)
BL='EDEDED'
def blanc():return papier(col=BL,verso='F1EBE0',trans=.05,ro=.8,grain=.20,sp=.2)
def carte(n,rot,sd,x0=80,y0=85,w=9.2,h=11.8,arc=.16,cor=None):
    scene(dirl=(-10,11,12),angle=5,spp=72);g=fond(BL);r=np.random.default_rng(sd);p=r.uniform(0,6,3);co=cor and coin(w,h,cor[0],cor[1],46,.10,.03,sd,2.6)
    def fo(x,y):
        a,b,z=co(x,y) if co else (x,y,0);u,v=2*x/w-1,2*y/h-1;return a,b,z+arc*(.55*u*u+.6*v*v*(1+.3*np.sin(u*1.4+p[0])))+.02*np.sin(u*2.2+p[1])*np.cos(v*2.4+p[2])
    o=feuille(X(x0),Y(y0),w,h,.03,blanc(),fo,rot=-rot,nx=260,ny=320);pose(n,[o],g)
def tour(P,m,cx,cy,k=128):
    """surface de révolution : P = [(r,z)]"""
    P=np.array(P);a=np.linspace(0,2*np.pi,k+1);V=np.stack([cx+P[:,0,None]*np.cos(a),cy+P[:,0,None]*np.sin(a),np.repeat(P[:,1,None],k+1,1)],-1).reshape(-1,3);return obj(V,grille(None,k,len(P)-1),m)
def lisse(P,n=14):
    """profil lissé (Catmull-Rom)"""
    P=np.array(P,float);Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);o=[]
    for i in range(1,len(Q)-2):
        for t in np.linspace(0,1,n,endpoint=False):o.append(.5*((2*Q[i])+(-Q[i-1]+Q[i+1])*t+(2*Q[i-1]-5*Q[i]+4*Q[i+1]-Q[i+2])*t*t+(-Q[i-1]+3*Q[i]-3*Q[i+1]+Q[i+2])*t**3))
    o.append(Q[-2]);return np.array(o)
def ciel():
    w0=bpy.context.scene.world.node_tree;N=w0.nodes.new;tc=N('ShaderNodeTexCoord');sp=N('ShaderNodeSeparateXYZ');ma=N('ShaderNodeMath');ma.operation='MULTIPLY_ADD';ma.inputs[1].default_value=.5;ma.inputs[2].default_value=.5;rp=N('ShaderNodeValToRGB');L=w0.links.new
    L(tc.outputs['Generated'],sp.inputs[0]);L(sp.outputs[1],ma.inputs[0]);L(ma.outputs[0],rp.inputs[0]);e=rp.color_ramp.elements;e[0].color=(.10,.10,.11,1);e[0].position=.25;e[1].position=.60;e[1].color=(1.35,1.3,1.25,1);L(rp.outputs[0],w0.nodes['Background'].inputs[0])
def accroche(n='acc',rot=-1.3):
    HW,HH,cx,cy,R=800,1230,400,176,104;f=D+'acc_a.png';a=np.zeros((HH*2,HW*2),'u1');q=48*2
    cv2.rectangle(a,(q,4),(2*HW-q,2*HH-4),255,-1);cv2.rectangle(a,(4,q),(2*HW-4,2*HH-q),255,-1)
    for x in(q+4,2*HW-q-4):
        for y in(q+4,2*HH-q-4):cv2.circle(a,(x,y),q,255,-1,cv2.LINE_AA)
    cv2.circle(a,(2*cx,2*cy),2*R,0,-1,cv2.LINE_AA);cv2.imwrite(f,a)
    scene(dirl=(-10,11,12),angle=5,spp=90,ciel=.55);ciel();bpy.context.scene.cycles.transparent_max_bounces=8;g=fond(BL);m=blanc();percer(m,f);w,h=HW/U,HH/U;x0,y0=140,62
    def fo(x,y):
        v=y/h;u=2*x/w-1;return x,y,.10+.34*np.clip((v-.25)/.75,0,1)**2+.05*u*u+.03*np.sin(v*5+u)
    o=feuille(X(x0),Y(y0),w,h,.02,m,fo,rot=-rot,nx=240,ny=360)
    # le trou, une fois la feuille tournée
    t=math.radians(-rot);dx,dy=(cx-HW/2)/U,-(cy-HH/2)/U;px=X(x0)+w/2+dx*math.cos(t)-dy*math.sin(t);py=Y(y0)-h/2+dx*math.sin(t)+dy*math.cos(t)
    mk=metal('E9BE78',.24);O=[tour(lisse([(1.42,0),(1.42,.05),(1.36,.09),(.9,.10),(.52,.14)]),mk,px,py),tour(lisse([(.42,.1),(.40,.55),(.46,.80),(.74,.98),(.90,1.22),(.86,1.48),(.62,1.64),(.30,1.70),(.001,1.715)]),mk,px,py+.06)]
    pose(n,[o],g,O,f)
def loupe(n,tex,bg,px,py,ang=-38,r=2.12):
    """vraie lentille biconvexe : c'est elle qui grossit le texte imprimé dessous"""
    scene(dirl=(-10,11,13),angle=11,spp=160,ciel=.60);ciel();sc=bpy.context.scene;sc.cycles.max_bounces=12;sc.cycles.transmission_bounces=10;sc.cycles.glossy_bounces=4;fond(bg);[setattr(o,'visible_glossy',False) for o in sc.collection.objects if o.type=='LIGHT']
    w,h=9.2,11.8;feuille(X(80),Y(85),w,h,.03,papier(tex,trans=.05,ro=.8,grain=.20,sp=.2),lambda x,y:(x,y,.05*((2*x/w-1)**2+(2*y/h-1)**2)),rot=.8,nx=60,ny=80)
    cx,cy,z=X(px),Y(py),1.75;f=4.5;s=lambda q:(r*r-q*q)/(2*f)
    gl=bpy.data.materials.new('v');gl.use_nodes=True;t=gl.node_tree;t.nodes.clear();N=t.nodes.new;L=t.links.new;g=N('ShaderNodeBsdfRefraction');g.inputs['Roughness'].default_value=0;g.inputs['IOR'].default_value=1.5;tr=N('ShaderNodeBsdfTransparent');tr.inputs[0].default_value=(.94,.95,.95,1);lp=N('ShaderNodeLightPath');mx=N('ShaderNodeMixShader');o=N('ShaderNodeOutputMaterial');ou=N('ShaderNodeMath');ou.operation='MAXIMUM';L(lp.outputs['Is Shadow Ray'],ou.inputs[0]);L(lp.outputs['Is Diffuse Ray'],ou.inputs[1]);L(ou.outputs[0],mx.inputs[0]);L(g.outputs[0],mx.inputs[1]);L(tr.outputs[0],mx.inputs[2]);L(mx.outputs[0],o.inputs[0])
    q=np.linspace(.0005,r,90);tour(([(a,z+s(a)) for a in q]+[(a,z-s(a)) for a in q[::-1]])[::-1],gl,cx,cy,256)
    ac=metal('C9CCD2',.20);no=papier(col='17161A',verso=None,trans=0,ro=.28,sp=.5,grain=.03)
    e=np.linspace(0,2*np.pi,40);tour([(r+.085+.115*np.sign(np.cos(a))*abs(np.cos(a))**.6,z+.24*np.sign(np.sin(a))*abs(np.sin(a))**.6) for a in e],ac,cx,cy,256)
    a=math.radians(ang);c_,s_=math.cos(a),math.sin(a)
    def manche(P,m):
        P=lisse(P);k=96;b=np.linspace(0,2*np.pi,k+1);d=P[:,0,None];R=P[:,1,None];V=np.stack([cx+(d*c_-R*np.cos(b)*s_),cy+(d*s_+R*np.cos(b)*c_),z+R*np.sin(b)],-1).reshape(-1,3);obj(V,grille(None,k,len(P)-1),m)
    manche([(r+.12,.13),(r+.5,.13),(r+.62,.20),(r+.70,.30),(r+.80,.33),(r+1.15,.33),(r+1.22,.31)],ac)
    manche([(r+1.18,.30),(r+1.5,.36),(r+2.3,.44),(r+3.4,.43),(r+4.6,.36),(r+5.2,.33),(r+5.45,.24),(r+5.52,.01)],no)
    rendre(D+n+'.jpg',expo=EXP)
def tas(n,F,bg,P,w=9.2,h=11.8,ech=.6,arc=.2):
    scene(dirl=(-10,11,12),angle=5,spp=72);fond(bg)
    for k,(i,cx,cy,a) in enumerate(P):
        r=np.random.default_rng(i*7+k);p=r.uniform(0,6,3);W_,H_=w*ech,h*ech
        def fo(x,y,p=p,W_=W_,H_=H_):u,v=2*x/W_-1,2*y/H_-1;return x,y,arc*(.5*u*u+.6*v*v*(1+.3*np.sin(u+p[0])))+.02*np.sin(u*2+p[1])
        feuille(X(cx)-W_/2,Y(cy)+H_/2,W_,H_,.03+k*.26,papier(F[i],trans=.05,ro=.8,grain=.2,sp=.2),fo,rot=-a,nx=90,ny=110)
    rendre(D+n+'.jpg',expo=EXP)
def slip(tex,cx,cy,H_,rot=0,z=.02,ech=1.,sd=1,leve=.30,plis=(),w0=800,m=None):
    w,h=w0/U*ech,H_/U*ech;r=np.random.default_rng(sd);p=r.uniform(0,6,4);nx,ny=960,420
    u,v=np.meshgrid(np.linspace(0,1,nx+1),np.linspace(1,0,ny+1));de=.055*ech*(1-np.abs(((u*36)%1)*2-1));y=de+v*(h-2*de);x=u*w;uv=np.stack([u,1-y/h],-1).reshape(-1,2)
    q=2*u-1;Z=leve*(np.clip(1-y/1.5,0,1)**2*(.6+.4*np.sin(p[0]+u*2))+np.clip(1-(h-y)/2.2,0,1)**2*(.9+.5*np.sin(p[1]+u*2)))+.09*q**2*(1+.4*np.sin(y*.6+p[2]))+.05*(1+np.sin(y*.8+p[3]+u))
    for py,am in plis:Z=Z+am*np.exp(-np.abs(y-py*ech-q*.06)/.40)
    a=math.radians(rot);dx,dy=x-w/2,-(y-h/2);return obj(np.stack([X(cx)+dx*math.cos(a)-dy*math.sin(a),Y(cy)+dx*math.sin(a)+dy*math.cos(a),z+Z],-1).reshape(-1,3),grille(None,nx,ny),m or papier(tex,trans=.05,ro=.62,sp=.3,grain=.10,verso='F6F8FA'),uv)
def pticket(n,rot,sd,pli):
    scene(dirl=(-10,11,12),angle=5,spp=72);g=fond(BL);o=slip(None,540,675,1240,rot,ech=.985,sd=sd,plis=((pli,.065),),m=papier(col=BL,verso='F6F8FA',trans=.05,ro=.62,sp=.3,grain=.10));pose(n,[o],g)
def annonce(n,garde,rot=1.0):
    """l'annonce à languettes : le corps, puis les languettes encore là, chacune avec son galbe"""
    scene(dirl=(-10,11,12),angle=5,spp=72);g=fond(BL);w,h,yb,x0,y0=9.2,11.8,9.72,80,85;a=math.radians(-rot);r=np.random.default_rng(4);P=[r.uniform(.10,.42,6),r.uniform(-.10,.10,6)];F=[]
    z0=lambda x,y:.05+.10*(2*x/w-1)**2+.05*(y/h)**2
    def met(x,y,z,uv,nx,ny):
        dx,dy=x-w/2,-(y-h/2);V=np.stack([X(x0)+w/2+dx*math.cos(a)-dy*math.sin(a),Y(y0)-h/2+dx*math.sin(a)+dy*math.cos(a),z],-1).reshape(-1,3);F.append(obj(V,grille(None,nx,ny),blanc(),uv.reshape(-1,2)))
    # le corps descend jusqu'à la ligne ; là où une languette est partie, le bord est déchiré
    nx,ny=1200,140;u,v=np.meshgrid(np.linspace(0,1,nx+1),np.linspace(1,0,ny+1));k=np.minimum((u*6).astype(int),5);bas=np.full(nx+1,yb)
    for i in range(6):
        if i not in garde:
            m=k[0]==i;q=dechire(1.,.12,.055,40+i,400);bas[m]=yb+np.clip(q((u[0][m]*6)%1),.02,.4)
    x=u*w;y=v*bas[None];met(x,y,z0(x,y),np.stack([u,1-y/h],-1),nx,ny)
    for i in garde:
        nx,ny=30,60;e=.018;u,v=np.meshgrid(np.linspace(0,1,nx+1),np.linspace(1,0,ny+1));xa,xb=i*w/6+(e if i else 0),(i+1)*w/6-(e if i<5 else 0);L=h-yb;t=v*L;th=P[0][i]*t/L*1.6;R=L/(P[0][i]*1.6);yy=yb+R*np.sin(th);zz=R*(1-np.cos(th))+P[1][i]*(u-.5)*t/L*1.4;x=xa+u*(xb-xa);met(x,yy,z0(x,yy)+zz+.004*(v>0),np.stack([x/w,1-(yb+t)/h],-1),nx,ny)
    pose(n,F,g)
if __name__=='__main__':
    for a in AR:
        if a=='carte1':carte('carte1',-1.6,3)
        if a=='carte2':carte('carte2',1.3,8)
        if a=='feuille1':carte('feuille1',.9,5,arc=.10,cor=(1.5,.62))
        if a=='feuille2':carte('feuille2',-1.1,6,arc=.12,cor=(1.35,.58))
        if a=='acc':accroche()
        if a=='loupe':loupe('l12_1',D+'f12_1.png','FF8A6B',390,1010)
        if a=='tas7':tas('t7',[D+f'f7_{i}.png' for i in range(1,7)],'232022',[(5,200,1090,-13),(3,900,1080,14),(4,540,1210,5),(1,600,1000,-4)])
        if a=='tas14':tas('t14',[D+f'g14_{i}.png' for i in range(1,10)],'232022',[(6,200,1100,12),(4,900,1080,-13),(8,470,1200,6),(1,600,1010,-5)])
        if a=='tas12':tas('t12',[D+f'f12_{i}.png' for i in range(1,9)],'E4DBCC',[(7,200,1100,12),(3,900,1080,-13),(5,470,1200,6),(6,600,1000,-5)])
        if a=='tic1':pticket('tic1',1.3,2,5.6)
        if a=='tic2':pticket('tic2',-1.2,5,7.4)
        if a=='ann1':annonce('ann1',range(6))
        if a=='ann0':annonce('ann0',[])
        if a[:3]=='anp':annonce(a,range(int(a[3]),6))
        if a=='k1':
            import shutil;shutil.copy(D+'t1.png','/tmp/w/pap/t/ticket.png');k1();os.replace('o/k1.jpg',D+'l5_1.jpg')
        if a=='tas5':
            scene(dirl=(-10,11,12),angle=5,spp=72);fond('E4DBCC')
            for k,(i,cx,cy,r) in enumerate(((2,120,1030,13),(5,965,1000,-14),(3,770,1250,9),(4,400,1250,-6),(6,540,1040,-3))):slip(D+f't{i}.png',cx,cy,1240,r,z=.03+k*.30,ech=.64,sd=i+20,leve=.34)
            rendre(D+'t5.jpg',expo=EXP)
        print('ok',a,flush=True)
