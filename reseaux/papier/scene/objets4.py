"""Quatre objets pour quatre pages : la clé qu'on taille, le ticket déjà servi, l'interphone, la porte."""
import re
from calques import *
os.chdir('/tmp/w/cv4');import base
R0=lambda x:base.rendre(x);R=lambda x:base.rendre(f'<svg viewBox="0 0 1080 1350" width="1080" height="1350" style="position:absolute;inset:0">{x}</svg>')
svg=open('/home/claude/essais/acces/index.html').read();lg=re.search(r'<svg viewBox="10 4 1364 716"[^>]*>(.*?)</svg>',svg,re.S).group(1)
OUT='/home/claude/essais/acces/i/'
def lire(n,exp):
    sc=bpy.context.scene;f=os.path.abspath(f't/_o_{n}.exr');sc.render.filepath=f
    if not os.environ.get('REPRISE'):bpy.ops.render.render(write_still=True)
    q=bpy.data.images.load(f);q.colorspace_settings.name='Non-Color';a,b=q.size;p=np.empty(a*b*4,'f4');q.pixels.foreach_get(p);im=p.reshape(b,a,4)[::-1];bpy.data.images.remove(q);al=np.clip(im[...,3:],0,1);c=im[...,2::-1]/np.maximum(al,1e-4)*exp;c=np.where(c>.86,.86+(1-np.exp(-(c-.86)/.14))*.14,c);s=np.where(c<=.0031308,c*12.92,1.055*np.power(np.maximum(c,1e-6),1/2.4)-.055)
    return (np.clip(np.dstack([s,al]),0,1)*255+.5).astype('u1')
def sauve(n,o,w,box):
    x0,y0,x1,y1=[round(v*o.shape[1]/1080) for v in box];o=o[y0:y1,x0:x1].copy();al=o[...,3].astype('f4')/255;al=np.where(al<.9,np.clip((al-.055)/.945,0,1),al);hh,ww=al.shape;yy,xx=np.mgrid[0:hh,0:ww];bd=np.clip(np.minimum(np.minimum(xx,ww-1-xx),np.minimum(yy,hh-1-yy))/28.,0,1);al=np.where(al<.9,al*bd,al);o[...,3]=(al*255).astype('u1');o=cv2.resize(o,(w,round(o.shape[0]*w/o.shape[1])),interpolation=cv2.INTER_AREA);cv2.imwrite(OUT+n+'.webp',o,[cv2.IMWRITE_WEBP_QUALITY,86]);print(n,o.shape,flush=True)
def poser_ombre(al=1):
    sc=bpy.context.scene;sc.render.film_transparent=True;sc.render.image_settings.color_mode='RGBA'
    p=obj([(-14,-14,0),(14,-14,0),(14,14,0),(-14,14,0)],[(0,1,2,3)],papier(col='E9E1FF',verso=None,trans=0,grain=0),lisse=False);p.is_shadow_catcher=True
def degrade():
    w0=bpy.context.scene.world.node_tree;N=w0.nodes.new;tc=N('ShaderNodeTexCoord');sp=N('ShaderNodeSeparateXYZ');ma=N('ShaderNodeMath');ma.operation='MULTIPLY_ADD';ma.inputs[1].default_value=.5;ma.inputs[2].default_value=.5;rp=N('ShaderNodeValToRGB');L=w0.links.new
    L(tc.outputs['Generated'],sp.inputs[0]);L(sp.outputs[1],ma.inputs[0]);L(ma.outputs[0],rp.inputs[0]);e=rp.color_ramp.elements;e[0].color=(.12,.11,.12,1);e[0].position=.22;e[1].position=.56;e[1].color=(1.25,1.2,1.15,1);L(rp.outputs[0],w0.nodes['Background'].inputs[0])
def laiton(col='F3CB82',ro=.30,vert=True):
    mk=metal(col,ro);t=mk.node_tree;N=t.nodes.new;L=t.links.new;c0=N('ShaderNodeTexCoord');mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.9,.05,.9) if vert else (.05,.9,.9);f=N('ShaderNodeTexImage');f.image=bpy.data.images.load(os.path.abspath('t/fib.png'));f.image.colorspace_settings.name='Non-Color';b0=N('ShaderNodeBump');b0.inputs['Strength'].default_value=.5;b0.inputs['Distance'].default_value=.02
    L(c0.outputs['Object'],mp.inputs[0]);L(mp.outputs[0],f.inputs[0]);L(f.outputs[0],b0.inputs['Height']);L(b0.outputs[0],t.nodes['Principled BSDF'].inputs['Normal']);return mk
def plast(col,ro=.42,grain=.15):return papier(col=col,verso=None,trans=0,ro=ro,sp=.45,grain=grain,ech=2.2)
if 'cle' in sys.argv:
    P0=[34,52,22,46,58,28,50,36];X0,PAS=92,66
    def lame(t):
        d='M44 640L70 612H700V738H660'
        x=X0+8*PAS;d+=f'L{x} 738'
        for i in range(7,-1,-1):
            a=X0+i*PAS;p=P0[i] if t else 0;d+=f'L{a+PAS-3} 738L{a+PAS-3-min(p*.62,26):.0f} {738-p}L{a+3+min(p*.62,26):.0f} {738-p}L{a+3} 738L{a} 738'
        return d+'L70 738L44 706Z'
    gor='<path d="M40 652H690v14H40zM90 684H690v9H90z" fill="#000"/>'
    L=[(R(f'<path d="{lame(t)}" fill="#ccc"/>'),R(gor)) for t in(0,1)];emb=R('<path d="M690 596h34v158h-34z" fill="#ccc"/>')
    cap=R('<path fill-rule="evenodd" d="M720 560h62c36 -44 82 -62 128 -62 92 0 150 76 150 177s-58 177 -150 177c-46 0 -92 -18 -128 -62h-62a14 14 0 0 1 -14 -14V574a14 14 0 0 1 14 -14zM972 635a40 40 0 1 0 .1 0z" fill="#FF8A6B"/>');creux=R('<path d="M776 640h110a35 35 0 0 1 0 70h-110a35 35 0 0 1 0 -70z" fill="#FF8A6B"/>')
    os.chdir('/tmp/w/pap')
    for t in(0,1):
        scene(ciel=.72,angle=6);poser_ombre();degrade();mk=laiton(vert=False);q,g=L[t];calque(q,.06,.24,.03,m=mk);h=q.copy();h[...,3]=np.where(g[...,3]>127,0,h[...,3]);calque(h,.20,.31,.028,m=mk);calque(emb,.03,.40,.05,m=mk);c2=cap.copy();c2[...,3]=np.where(creux[...,3]>127,0,c2[...,3]);calque(cap,.02,.44,.07,m=plast('FF8A6B'));calque(c2,.36,.52,.06,m=plast('FF8A6B'))
        al=bpy.data.lights.new('a','AREA');al.energy=240;al.size=5;o=bpy.data.objects.new('a',al);bpy.context.scene.collection.objects.link(o);o.location=(-4,6,9);o.rotation_euler=(-Vector((-4,8,9))).to_track_quat('-Z','Y').to_euler()
        sauve(f'cle{t}',lire(f'cle{t}',1.0),1300,(10,460,1080,930))
if 'ticket' in sys.argv:
    k,l,c='#1A1A1A','#B8A4FF','#FF8A6B';w0,h0=560,900
    bar=''.join(f'<rect x="{40+x}" y="800" width="{b}" height="62" fill="{k}"/>' for x,b in(lambda r:[(int(a),int(b)) for a,b in zip(np.cumsum(r.integers(8,17,40)),r.integers(3,9,40)) if a<470])(np.random.default_rng(4)))
    im=R0(f'<div style="position:absolute;left:0;top:0;width:{w0}px;height:{h0}px;background:{c};overflow:hidden"><b class="x" style="left:36px;top:34px;font-size:50px;line-height:1;color:{k}">Lien d’accès</b><i class="x" style="right:38px;top:34px;font-size:44px;line-height:1.05;color:{k}">1 heure</i><h1 class="x" style="left:14px;top:62px;font-size:610px;line-height:1;letter-spacing:-.09em;color:{k}">1</h1><b class="x" style="left:36px;top:598px;font-size:118px;line-height:1;letter-spacing:-.065em;color:{k}">seule fois</b><svg viewBox="0 0 {w0} {h0}" width="{w0}" height="{h0}" style="position:absolute;inset:0"><path d="M36 768H524" stroke="{k}" stroke-width="5" stroke-dasharray="2 14" stroke-linecap="round"/>{bar}</svg></div>')
    os.chdir('/tmp/w/pap');s=im.shape[1]//1080;cv2.imwrite('t/tk.png',im[:h0*s,:w0*s,:3]);scene(ciel=.62,angle=5);poser_ombre();m=papier('t/tk.png',trans=.05,ro=.8,grain=.35,verso='F3EBDD');w,h=w0/U,h0/U
    b=dechire(w,0,.075,11,900);bo=lambda u:4.35+1.05*(u-.5)+.16*np.sin(u*7+1)+b(u)
    def morceau(haut,cx,cy,rot,z,lift,sd):
        nx,ny=700,160;u,v=np.meshgrid(np.linspace(0,1,nx+1),np.linspace(1,0,ny+1));B=bo(u);y=v*B if haut else B+v*(h-B);x=u*w;uv=np.stack([u,1-y/h],-1).reshape(-1,2)
        Bs=4.35+1.05*(u-.5);d=np.clip(1-np.abs(y-Bs)/2.6,0,1);r=np.random.default_rng(sd);p=r.uniform(0,6,3);Z=lift*d**2*(.7+.3*np.sin(x*1.3+p[0]))+.03*(1+np.sin(x*.9+p[1])*np.sin(y*.8+p[2]))+.06*(2*u-1)**2
        a=math.radians(rot);dx,dy=x-w/2,-(y-h/2);P=np.stack([X(cx)+dx*math.cos(a)-dy*math.sin(a),Y(cy)+dx*math.sin(a)+dy*math.cos(a),z+Z],-1).reshape(-1,3);obj(P,grille(P,nx,ny),m,uv)
    morceau(True,520,650,4,.02,.55,1);morceau(False,572,718,-7,.03,.42,5)
    sauve('ticket',lire('ticket',1.06),900,(150,130,980,1250))
if 'interphone' in sys.argv:
    rr=lambda x,y,w,h,r,f='#26252A':f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"/>';Yl=(560,740,920)
    pl=R(rr(170,190,740,960,58));tr=R(''.join(f'<circle cx="{x}" cy="{y}" r="9" fill="#000"/>' for j,y in enumerate(range(282,440,34)) for x in range(372+(17 if j%2 else 0),716,34)));fe=R(''.join(rr(232,y,430,126,16) for y in Yl));bt=R(''.join(f'<circle cx="778" cy="{y+63}" r="62" fill="#000"/>' for y in Yl))
    an=R(''.join(f'<path fill-rule="evenodd" d="M778 {y+3}a60 60 0 1 0 .1 0zM778 {y+16}a47 47 0 1 1 -.1 0z" fill="#ccc"/>' for y in Yl));bo_=[R(f'<circle cx="778" cy="{y+63}" r="44" fill="#ccc"/>') for y in Yl];et=[R(rr(236,y+4,422,118,12,'#FBF7EF')) for y in Yl];vi=R(''.join(f'<circle cx="{x}" cy="{y}" r="15" fill="#ccc"/>' for x in(214,866) for y in(234,1106)));fv=R(''.join(f'<path d="M{x-10} {y-6}l20 12" stroke="#4a3a1c" stroke-width="5"/>' for x in(214,866) for y in(234,1106)))
    os.chdir('/tmp/w/pap');scene(ciel=.62,angle=5);poser_ombre();degrade();mk=laiton('F0D3A0',.32);dk=plast('2B2A30',.5,.35);p2=pl.copy();ouv=np.maximum(np.maximum(tr[...,3],fe[...,3]),bt[...,3]);p2[...,3]=np.where(ouv>127,0,p2[...,3]);calque(pl,.02,.34,.05,m=dk);calque(p2,.30,.52,.045,m=dk)
    for e in et:calque(e,.35,.375,.006,grain=.4,ro=.8,sp=.2)
    calque(an,.36,.58,.04,m=mk)
    for i,b in enumerate(bo_):calque(b,.36,.66 if i<2 else .64,.09,m=mk if i<2 else plast('FF8A6B',.3,.05))
    calque(vi,.5,.57,.03,m=mk);calque(fv,.565,.573,.001,ro=.6)
    al=bpy.data.lights.new('a','AREA');al.energy=200;al.size=5;o=bpy.data.objects.new('a',al);bpy.context.scene.collection.objects.link(o);o.location=(-4,6,9);o.rotation_euler=(-Vector((-4,8,9))).to_track_quat('-Z','Y').to_euler()
    sauve('interphone',lire('interphone',1.0),900,(110,140,1000,1270))
def bande(n,w=700):
    F=[]
    for i in range(n):
        a=cv2.imread(f'/tmp/w/pap/t/porte{i}.png');a=cv2.resize(a,(w,round(a.shape[0]*w/a.shape[1])),interpolation=cv2.INTER_AREA);h=a.shape[0];x=np.minimum(np.arange(w),w-1-np.arange(w))/110.;yh=np.arange(h)/90.;yb=(h-1-np.arange(h))/170.
        f=lambda t:(lambda q:q*q*(3-2*q))(np.clip(t,0,1));lu=cv2.GaussianBlur(a.max(2),(0,0),1.2).astype('f4');F.append(np.dstack([a,(255*f((lu-24)/26)*f(x)[None]*(f(yh)*f(yb))[:,None]).astype('u1')]))
    o=np.hstack(F);cv2.imwrite(OUT+'porte.webp',o,[cv2.IMWRITE_WEBP_QUALITY,80]);print('bande',o.shape,os.path.getsize(OUT+'porte.webp'))
if 'bande' in sys.argv:bande(9)
if 'porte' in sys.argv:
    os.chdir('/tmp/w/pap');n=int(os.environ.get('N',9))
    ims=[]
    for f in ([n-1] if os.environ.get('UN') else range(n)):
        t=f/(n-1);t=1-(1-t)**2.2;an=math.radians(3+71*t);scene(soleil=0,ciel=.028,spp=64);sc=bpy.context.scene;sc.render.film_transparent=False;sc.render.image_settings.color_mode='RGBA';sc.render.resolution_x,sc.render.resolution_y=1080,1350;sc.render.resolution_percentage=100;sc.cycles.max_bounces=6;sc.cycles.diffuse_bounces=4;sc.cycles.sample_clamp_indirect=6
        c=sc.camera;c.data.sensor_fit='VERTICAL';c.data.lens=45;c.location=(.25,-15.5,1.3);c.rotation_euler=(math.radians(89.3),0,0)
        mur=papier(col='2A282D',verso='2A282D',trans=0,ro=.9,grain=.35,ech=5,sp=.15);sol=papier(col='38343C',verso='38343C',trans=0,ro=.55,grain=.25,ech=6,sp=.35);lav=papier(col='B8A4FF',verso='B8A4FF',trans=0,ro=.5,grain=.3,ech=4,sp=.35);cad=papier(col='FF8A6B',verso='FF8A6B',trans=0,ro=.5,grain=.3,ech=4,sp=.35);cr=papier(col='D9CCFF',verso='D9CCFF',trans=0,ro=.9,grain=.2)
        F0,F1,HT,S0=-1.15,1.15,2.35,-2.35
        for x0,x1,z0,z1 in((-12,F0,S0,9),(F1,12,S0,9),(F0,F1,HT,9)):pave(x0,x1,0,.28,z0,z1,mur,0)
        obj([(-12,-14,S0),(12,-14,S0),(12,6,S0),(-12,6,S0)],[(0,1,2,3)],sol,lisse=False)
        for x0,x1,z0,z1 in((F0-.17,F0+.02,S0,HT-.02),(F1-.02,F1+.17,S0,HT-.02),(F0-.17,F1+.17,HT-.02,HT+.17)):pave(x0,x1,-.08,.30,z0,z1,cad,.02)
        # la pièce, claire et chaude
        for V in([(-3.4,3.6,S0),(3.4,3.6,S0),(3.4,3.6,4),(-3.4,3.6,4)],[(-3.4,.28,S0),(-3.4,3.6,S0),(-3.4,3.6,4),(-3.4,.28,4)],[(3.4,.28,S0),(3.4,3.6,S0),(3.4,3.6,4),(3.4,.28,4)],[(-3.4,.28,4),(3.4,.28,4),(3.4,3.6,4),(-3.4,3.6,4)]):obj(V,[(0,1,2,3)],cr,lisse=False)
        a=bpy.data.lights.new('a','AREA');a.energy=430;a.size=2.6;a.color=(1,.90,.76);o=bpy.data.objects.new('a',a);sc.collection.objects.link(o);o.location=(.5,3.2,2.9);o.rotation_euler=(Vector((-.12,-1,-.62))).to_track_quat('-Z','Y').to_euler()
        for f_,x,z,hh in(('entrez',.18,.35,2.9),):
            q_=cv2.imread('/tmp/w/pap/t/entrez.png');cv2.imwrite(f't/_{f_}.png',q_);ww=hh*q_.shape[1]/q_.shape[0]
            obj([(x-ww/2,3.52,z-hh/2),(x+ww/2,3.52,z-hh/2),(x+ww/2,3.52,z+hh/2),(x-ww/2,3.52,z+hh/2)],[(0,1,2,3)],papier(f't/_{f_}.png',trans=0,verso=None),[(0,0),(1,0),(1,1),(0,1)],lisse=False)
        # une lumière froide et basse, pour lire la porte
        a=bpy.data.lights.new('b','AREA');a.energy=520;a.size=5;a.color=(.92,.90,1);o=bpy.data.objects.new('b',a);sc.collection.objects.link(o);o.location=(-6,-9,6);o.rotation_euler=(-Vector((-6,-9,6))).to_track_quat('-Z','Y').to_euler()
        # le battant, charnière à gauche, s'ouvre vers nous
        e=bpy.data.objects.new('g',None);sc.collection.objects.link(e);L=[];lw=F1-F0-.06
        L.append(pave(0,lw,-.13,0,S0+.03,HT-.03,lav,.012))
        for z0,z1 in((-1.95,-.35),(.05,1.95)):L.append(pave(.32,lw-.32,-.165,-.12,z0,z1,lav,.03));L.append(pave(.44,lw-.44,-.20,-.15,z0+.12,z1-.12,lav,.03))
        mk=metal('F0CE8E',.25);L.append(fil([(lw-.16,-.13,-.12),(lw-.16,-.30,-.12),(lw-.20,-.34,-.12),(lw-.52,-.34,-.12)],.036,mk));L.append(pave(lw-.225,lw-.095,-.155,-.12,-.42,.08,mk,.012))
        for q in L:q.parent=e
        e.location=(F0+.03,0,0);e.rotation_euler=(0,0,-an)
        o=lire(f'porte{f}',float(os.environ.get('EP',1)));cv2.imwrite(f'/tmp/w/p4/fin_porte.png',o[...,:3]);print('porte',f,flush=True)
