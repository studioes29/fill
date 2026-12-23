from calques import *
import re
os.chdir('/tmp/w/cv4');import base;R=lambda x:base.rendre(f'<svg viewBox="0 0 1080 1350" width="1080" height="1350">{x}</svg>')
svg=open('/home/claude/essais/acces/index.html').read();lg=re.search(r'<svg viewBox="10 4 1364 716"[^>]*>(.*?)</svg>',svg,re.S).group(1);ll=re.findall(r'<g fill="none".*?</g>',lg,re.S)[0]
def fini(n,exp,w):
    sc=bpy.context.scene;sc.render.film_transparent=True;sc.render.image_settings.color_mode='RGBA';f=os.path.abspath(f't/_o_{n}.exr');sc.render.filepath=f;bpy.ops.render.render(write_still=True)
    q=bpy.data.images.load(f);q.colorspace_settings.name='Non-Color';a,b=q.size;p=np.empty(a*b*4,'f4');q.pixels.foreach_get(p);im=p.reshape(b,a,4)[::-1];al=np.clip(im[...,3:],0,1);c=im[...,2::-1]/np.maximum(al,1e-4)*exp;c=np.where(c>.86,.86+(1-np.exp(-(c-.86)/.14))*.14,c);s=np.where(c<=.0031308,c*12.92,1.055*np.power(np.maximum(c,1e-6),1/2.4)-.055)
    o=(np.clip(np.dstack([s,al]),0,1)*255+.5).astype('u1');ys,xs=np.where(o[...,3]>8);o=o[ys.min():ys.max()+1,xs.min():xs.max()+1];o=cv2.resize(o,(w,round(o.shape[0]*w/o.shape[1])),interpolation=cv2.INTER_AREA);cv2.imwrite(f'/home/claude/essais/acces/i/{n}.webp',o,[cv2.IMWRITE_WEBP_QUALITY,86]);print(n,o.shape,flush=True)
if 'enveloppe' in sys.argv:
    # timbre dentelé, aux deux l de Fill
    dents=''.join(f'<circle cx="{x}" cy="{y}" r="5.4"/>' for x,y in[(806+i*14.6,y) for i in range(11) for y in(388,574)]+[(x,388+j*14.3) for j in range(14) for x in(806,952)])
    T=R(f'<mask id="m"><rect x="806" y="388" width="146" height="186" fill="#fff"/><g fill="#000">{dents}</g></mask><g mask="url(#m)"><rect x="800" y="380" width="160" height="200" fill="#FFFDF8"/><rect x="818" y="400" width="122" height="162" fill="#1A1A1A"/><g transform="translate(760 432) scale(.128)">{ll}</g></g>')
    P=R('<g fill="none" stroke="#3A3550" stroke-width="4.5" opacity=".62" stroke-linecap="round">'+''.join(f'<path d="M560 {420+k*21}c26 -15 52 -15 78 0s52 15 78 0 52 -15 78 0 52 15 78 0"/>' for k in range(6))+'<circle cx="500" cy="472" r="62"/><circle cx="500" cy="472" r="45"/></g>')
    os.chdir('/tmp/w/pap');base_=np.zeros((2700,2160,3),'f4')+np.array([0xE4,0xF0,0xF6],'f4');a=P[...,3:]/255.;cv2.imwrite('t/env.png',(base_*(1-a)+P[...,:3]*a).astype('u1'))
    scene(ciel=.6,angle=5);w,h=9.6,6.6
    m=papier('t/env.png',trans=0,objet=True,verso=None,grain=.4,ech=4)
    nx,ny=300,210;u,v=np.meshgrid(np.linspace(0,1,nx+1),np.linspace(0,1,ny+1));x=(u-.5)*w;y=(v-.5)*h
    z=.10*(1-(2*u-1)**6)*(1-(2*v-1)**6)+.05*np.sin(u*3.1)*np.sin(v*3.1)+.012*np.sin(x*1.1+y*.6)
    # le rabat se devine sous le papier
    d=(v-(1-.62*(1-np.abs(2*u-1))))*h;z+=.022/(1+np.exp(-d/.035));d2=(.60*(1-np.abs(2*u-1))**1-v)*h;z+=.014/(1+np.exp(-d2/.035))
    r=.10;ax=np.clip(np.abs(x)-(w/2-r),0,None);ay=np.clip(np.abs(y)-(h/2-r),0,None);k=np.maximum(np.hypot(ax,ay)/r,1);x=np.sign(x)*(np.minimum(np.abs(x),w/2-r)+ax/k);y=np.sign(y)*(np.minimum(np.abs(y),h/2-r)+ay/k)
    obj(np.stack([x,y,z],-1).reshape(-1,3),grille(None,nx,ny),m);calque(T,.165,.185,.003,grain=.3,ech=3);fini('enveloppe',1.05,1100)
if 'cle' in sys.argv:
    E=R(f'<path fill-rule="evenodd" d="M340 150h400a22 22 0 0 1 22 22v398l-86 96h-272l-86 -96v-398a22 22 0 0 1 22 -22zM540 588a24 24 0 1 0 .1 0z" fill="#F8F3E9"/>');D=R(f'<g transform="translate(392 336) scale(.216)">{lg}</g>')
    a=D[...,3:]/255.;E[...,:3]=E[...,:3]*(1-a)+D[...,:3]*a
    K=R('<path fill-rule="evenodd" d="M540 760c68 0 118 48 118 112 0 50 -30 88 -76 105v212l26 24v30l-30 22 30 24v32l-42 40h-48V977c-46 -17 -76 -55 -76 -105 0 -64 50 -112 98 -112zM540 792a30 30 0 1 0 .1 0z" fill="#ccc"/>');G=R('<rect x="533" y="1000" width="9" height="330" rx="4" fill="#ccc"/>')
    os.chdir('/tmp/w/pap');scene(ciel=.7,angle=5);calque(E,.0,.05,.012,grain=.5,ech=3)
    mk=metal('F3CB82',.30);t=mk.node_tree;N=t.nodes.new;c0=N('ShaderNodeTexCoord');mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.9,.05,.9);f=N('ShaderNodeTexImage');f.image=bpy.data.images.load(os.path.abspath('t/fib.png'));f.image.colorspace_settings.name='Non-Color';b0=N('ShaderNodeBump');b0.inputs['Strength'].default_value=.5;b0.inputs['Distance'].default_value=.02;t.links.new(c0.outputs['Object'],mp.inputs[0]);t.links.new(mp.outputs[0],f.inputs[0]);t.links.new(f.outputs[0],b0.inputs['Height']);t.links.new(b0.outputs[0],t.nodes['Principled BSDF'].inputs['Normal'])
    w0=bpy.context.scene.world.node_tree;tc=w0.nodes.new('ShaderNodeTexCoord');sp=w0.nodes.new('ShaderNodeSeparateXYZ');rp=w0.nodes.new('ShaderNodeValToRGB');w0.links.new(tc.outputs['Generated'],sp.inputs[0]);ma=w0.nodes.new('ShaderNodeMath');ma.operation='MULTIPLY_ADD';ma.inputs[1].default_value=.5;ma.inputs[2].default_value=.5;w0.links.new(sp.outputs[1],ma.inputs[0]);w0.links.new(ma.outputs[0],rp.inputs[0]);rp.color_ramp.elements[0].color=(.12,.11,.12,1);rp.color_ramp.elements[0].position=.22;rp.color_ramp.elements[1].position=.56;rp.color_ramp.elements[1].color=(1.25,1.2,1.15,1);w0.links.new(rp.outputs[0],w0.nodes['Background'].inputs[0])
    calque(K,.10,.27,.075,m=mk);G2=R('<path d="M526 1010h7v262h-7zM547 1010h7v290h-7z" fill="#7A5420"/>');calque(G2,.262,.272,.001,ro=.6)
    c=laq=papier(col='FF8A6B',verso='FF8A6B',trans=0,ro=.75,grain=.6,ech=1.2)
    y1,y2=Y(612),Y(822);fil([(X(538),y1+.10,-.05),(X(540),y1+.02,.10),(X(522),(y1+y2)/2,.20),(X(536),y2+.02,.30),(X(542),y2-.16,.20),(X(545),y2-.06,.0)],.052,c);fil([(X(542),y1+.10,-.05),(X(544),y1+.0,.12),(X(561),(y1+y2)/2,.16),(X(546),y2+.06,.05),(X(542),y2-.10,.0)],.052,c)
    # une fenêtre à refléter dans le métal
    al=bpy.data.lights.new('a','AREA');al.energy=260;al.size=4;o=bpy.data.objects.new('a',al);bpy.context.scene.collection.objects.link(o);o.location=(-4,5,9);o.rotation_euler=(-Vector((-4,8,9))).to_track_quat('-Z','Y').to_euler();fini('cle',1.0,640)
