import os,sys,math
os.chdir('/home/claude/dk')
if not os.path.exists('t'): os.symlink('/home/claude/bilan/v6/t','t')
if not os.path.exists('lib7.py'): os.symlink('/home/claude/bilan/v6/lib7.py','lib7.py')
exec(open('lib7.py').read())
sc.render.use_motion_blur=False;cam.dof.use_dof=False;PH.default_value=float(os.environ.get('PHASE',.15))
INK=float(os.environ.get('INK','.16'));VER=float(os.environ.get('VER','.35'))
T=[o for o in sc.collection.objects if o.name.startswith('Plane')][0]
m=bpy.data.materials.new('impression');n=nodes(m);L=n.links
c=n.nodes.new('ShaderNodeTexCoord');mp=n.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1/10.8,1/13.5,1);mp.inputs['Location'].default_value=(.5,.5,0);L.new(c.outputs['Object'],mp.inputs[0])
t=img(n,'impr.png',True);t.extension='EXTEND';L.new(mp.outputs[0],t.inputs[0])
t2=img(n,'impr_c.png');t2.extension='EXTEND';L.new(mp.outputs[0],t2.inputs[0]);mx=n.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=lin('141110');k=INK;mx.inputs[7].default_value=tuple(v*INK for v in lin(os.environ.get('ENCRE','F3E9DA'))[:3])+(1,);L.new(t.outputs[0],mx.inputs[0])
b=bsdf(n,Roughness=.72,Specular_IOR_Level=.2,Coat_Roughness=.24,Coat_IOR=1.45);L.new(t2.outputs[0],b.inputs['Base Color'])
q=n.nodes.new('ShaderNodeMath');q.operation='MULTIPLY';q.inputs[1].default_value=VER;L.new(t.outputs[0],q.inputs[0]);L.new(q.outputs[0],b.inputs['Coat Weight'])
g=tile(n,'t/pap.png',11.);L.new(bump(n,g.outputs[0],.55,.03),b.inputs['Normal']);w_=tile(n,'t/ond.png',9.);L.new(bump(n,g.outputs[0],.16,.02,bump(n,w_.outputs[0],.3,.05)),b.inputs['Coat Normal'])
out(n,b.outputs[0]);T.data.materials[0]=m
W_=float(os.environ.get('CW','6.4'));z=float(os.environ.get('Z','.16'));o=card('h10',W_,W_*489/313,W_*22/313,.05,m_front('h10'),None,EDGEL);s=(D-z-.025)/D;o.scale=(s,s,1);o.location=((float(os.environ.get('CX','540'))-540)/U*s,(675-float(os.environ.get('CY','675')))/U*s,z)
sc.render.filepath='/home/claude/dk/'+sys.argv[1]+'.exr';bpy.ops.render.render(write_still=True)
