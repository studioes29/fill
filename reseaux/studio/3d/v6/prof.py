exec(open('lib7.py').read())
import sys
sc.render.resolution_x=sc.render.resolution_y=1080;H=10.8;cam.lens=24*D/H;cam.dof.aperture_fstop=.42*cam.lens/50;sc.render.use_motion_blur=False
k=sys.argv[1];PH.default_value=float(os.environ.get('PHV',.1))
if k[0]=='p':
    if k=='p5':
        T=[o for o in sc.collection.objects if o.name.startswith('Plane')][0];m=bpy.data.materials.new('lav');n=nodes(m);b=bsdf(n,Base_Color=lin('C3B1F8'),Roughness=.88,Specular_IOR_Level=.2);n.links.new(bump(n,tile(n,'t/pap.png',9.).outputs[0],.4,.03),b.inputs['Normal']);out(n,b.outputs[0]);T.data.materials[0]=m
    W_=5.5;o=card(k,W_,W_*489/313,W_*22/313,.05,m_front(k),None,EDGE);o.location=(0,0,.10);a={'p1':-7,'p2':6,'p3':-5,'p4':7,'p5':-6}[k];o.rotation_euler=(math.radians(.6),math.radians(-1.2),math.radians(a))
    o.data.shape_keys.key_blocks['bx'].value=.6;o.data.shape_keys.key_blocks['tw'].value=.4
else:
    m=bpy.data.materials.new('pdp');n=nodes(m);L=n.links
    def tx(p):
        c=n.nodes.new('ShaderNodeTexCoord');mp=n.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1/60*60/10.8*1,)*3;mp.inputs['Location'].default_value=(.5,.5,0);t=img(n,p,True);L.new(c.outputs['Object'],mp.inputs[0]);L.new(mp.outputs[0],t.inputs[0]);return t
    ma=tx('/home/claude/profil/mono.png');he=tx('/home/claude/profil/mono_h.png');g=tile(n,'t/pap.png',7.)
    ca=bsdf(n,Base_Color=lin('1B1817'),Roughness=.7,Specular_IOR_Level=.25);L.new(bump(n,he.outputs[0],.5,-.03,bump(n,g.outputs[0],.55,.03)),ca.inputs['Normal'])
    if k=='mat':
        fo=bsdf(n,Base_Color=lin('F3E9DA'),Roughness=.75,Specular_IOR_Level=.2);L.new(bump(n,he.outputs[0],1.,.10,bump(n,g.outputs[0],.5,.02)),fo.inputs['Normal'])
    else:
        w_=tile(n,'t/ond.png',9.);fo=bsdf(n,Base_Color=(.95,.94,.95,1),Metallic=1.,Roughness=.12);L.new(bump(n,he.outputs[0],1.,.16,bump(n,w_.outputs[0],.5,.07)),fo.inputs['Normal'])
    s=n.nodes.new('ShaderNodeMixShader');L.new(ma.outputs[0],s.inputs[0]);L.new(ca.outputs[0],s.inputs[1]);L.new(fo.outputs[0],s.inputs[2]);out(n,s.outputs[0])
    [o for o in sc.collection.objects if o.name.startswith('Plane')][0].data.materials[0]=m
sc.render.filepath=f'/home/claude/profil/{k}.exr';bpy.ops.render.render(write_still=True)
