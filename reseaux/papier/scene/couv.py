from calques import *
import re
os.chdir('/tmp/w/cv4')
import base
R=lambda h:base.rendre(h)
def ici():os.chdir('/tmp/w/pap')
def laque(col,ro=.42,sp=.4,grain=.12):return papier(col=col,verso=col,trans=0,ro=ro,sp=sp,grain=grain,ech=2.5)
def k1():
    q=R('<div style="position:absolute;left:-40px;top:-90px;width:1160px;height:192px;background:#26252A;border-radius:0 0 46px 46px"></div>');f=R('<div style="position:absolute;left:104px;top:50px;width:872px;height:15px;border-radius:8px;background:#000"></div>');ici()
    scene(dirl=(-10,11,12),angle=5);fond('FF8A6B');q[...,3]=np.where(f[...,3]>99,0,q[...,3]);calque(q,0,.95,.055,m=papier(col='2A292E',verso='2A292E',trans=0,ro=.5,sp=.4,grain=.35,ech=1.6))
    pave(X(100),X(980),Y(40),Y(75),.02,.45,laque('0B0B0C'),0)
    d=np.zeros((2*H,2*W,4),'u1');cv2.circle(d,(2*1020,2*52),15,(255,164,184,255),-1,cv2.LINE_AA);calque(d,.93,.985,.02,ro=.3,sp=.5)
    w,h=8.0,15.0
    def fo(x,y):
        u=2*x/w-1;t=np.clip((y-.52)/4.4,0,1);z=.95*(1-t*t*(3-2*t))+.035;z=z+np.exp(-((y-.12)/.28)**2)*.05
        z=z+np.clip((y-1)/4,0,1)*(.10*u**2+.05*np.sin(y*.85+.4)*(1+.4*u)+.05)
        for py,am in((6.05,.085),(10.7,.07)):z=z+am*np.exp(-np.abs(y-py-u*.05)/.42)
        return x+.05*np.sin(y*.5),y,z
    feuille(X(136),Y(57),w,h,0,papier('t/ticket.png',trans=.05,ro=.62,sp=.3,grain=.10,verso='F6F8FA'),fo,nx=60,ny=900,rot=-.5);rendre('o/k1.jpg',expo=EX)
def k2():
    g={};exec(open('neige_k.py').read(),g);K=[R(k) for k in g['K']];T=R(f'<h1 class="x" style="left:54px;top:62px;font-size:176px;line-height:.84;letter-spacing:-.065em;color:{g["S"]}">Votre site</h1><i class="x" style="left:62px;top:216px;font-size:122px;line-height:1.02;font-weight:400;color:{g["S"]}">est resté en août ?</i>');ici()
    scene(dirl=(-10,11,14),angle=6,ciel=.55);fond('1F1C24',grain=.7)
    Z=[None,(.10,.15),(.10,.14),(.42,.47),(.72,.77),(.86,.91),(1.02,1.07),(1.16,1.23),(1.10,1.16),(1.24,1.29),(1.38,1.45),(1.38,1.45),(1.60,1.65),(1.76,1.81),(1.90,1.97),(2.10,2.15),(2.26,2.31),(2.50,2.55)]
    for q,z in zip(K,Z):
        if z:calque(q,z[0],z[1],.008,grain=.55,ech=4)
    calque(T,.05,.095,.006,grain=.4,off=False);rendre('o/k2.jpg',expo=EX*1.04)
def k3(tex='t/planche.png',px=540,py=756,deg=29,f=1.,out='o/k3.jpg'):
    ici();scene(dirl=(-10,11,12),angle=5,ciel=.55);m=papier(tex,trans=0,ro=.7,grain=.18,sp=.25)
    q=np.zeros((H*2,W*2,4),'u1');obj([(X(0),Y(H),0),(X(W),Y(H),0),(X(W),Y(0),0),(X(0),Y(0),0)],[(0,1,2,3)],m,[(0,0),(1,0),(1,1),(0,1)],lisse=False)
    cx,cy=X(px),Y(py);a=-math.radians(deg);c,s=math.cos(a),math.sin(a);P=lambda d,z:(cx+(d-2.67*(1-f))*c,cy+(d-2.67*(1-f))*s,z);n=laque('1D1C1F',.3,.5,.05);A=metal('B9BCC2',.3)
    def anneau(r,rr,z,mt,ex=0):
        cu=bpy.data.curves.new('a','CURVE');cu.dimensions='3D';cu.bevel_depth=rr;cu.bevel_resolution=8;sp=cu.splines.new('POLY');k=160;sp.points.add(k-1);sp.use_cyclic_u=True
        for i,p in enumerate(sp.points):p.co=(cx+r*math.cos(i/k*6.28318),cy+r*math.sin(i/k*6.28318),z,1)
        cu.materials.append(mt);o=bpy.data.objects.new('a',cu);bpy.context.scene.collection.objects.link(o)
    z=.62;anneau(2.67*f,.195,z,n);anneau(2.67*f-.185,.045,z+.13,A)
    def cyl(d0,d1,r,mt,z0,z1,bout=0):
        cu=bpy.data.curves.new('c','CURVE');cu.dimensions='3D';cu.bevel_depth=1;cu.bevel_resolution=16;cu.use_fill_caps=True;sp=cu.splines.new('POLY');L=[]
        k=14 if bout else 0
        L.append((d0,r))
        if bout:
            L[0]=(d0,r*.86);L.append((d0+.05,r))
            for i in range(k+1):t=i/k*math.pi/2;L.append((d1-r+math.sin(t)*r,max(r*math.cos(t),.01)))
        else:L.append((d1,r))
        sp.points.add(len(L)-1)
        for p,(d,rr) in zip(sp.points,L):p.co=(*P(d,z0+(z1-z0)*(d-d0)/(d1-d0)),1);p.radius=rr
        cu.materials.append(mt);o=bpy.data.objects.new('c',cu);bpy.context.scene.collection.objects.link(o)
    cyl(2.75,3.45,.17,A,z,z-.03);cyl(3.38,3.62,.40,laque('B8A4FF',.35,.5,.05),z-.03,z-.05);cyl(3.62,7.5,.43,n,z-.05,.44,1)
    # le verre : un dôme très plat, qui prend le reflet d'une fenêtre
    g=bpy.data.materials.new('v');g.use_nodes=True;t=g.node_tree;t.nodes.clear();Nn=t.nodes.new;tr=Nn('ShaderNodeBsdfTransparent');gl=Nn('ShaderNodeBsdfGlossy');gl.inputs['Roughness'].default_value=.03;mx=Nn('ShaderNodeMixShader');mx.inputs[0].default_value=.055;o=Nn('ShaderNodeOutputMaterial');t.links.new(tr.outputs[0],mx.inputs[1]);t.links.new(gl.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],o.inputs[0])
    V=[(cx,cy,z+.24)];F=[];k=96;nr=24
    for i in range(1,nr+1):
        r=2.5*f*i/nr
        for j in range(k):V.append((cx+r*math.cos(j/k*6.28318),cy+r*math.sin(j/k*6.28318),z+.24-.24*(r/2.5/f)**2))
    for j in range(k):F.append((0,1+j,1+(j+1)%k))
    for i in range(nr-1):
        for j in range(k):F.append((1+i*k+j,1+(i+1)*k+j,1+(i+1)*k+(j+1)%k,1+i*k+(j+1)%k))
    dv=obj(V,F,g);dv.visible_shadow=False
    e=bpy.data.materials.new('e');e.use_nodes=True;e.node_tree.nodes.clear();em=e.node_tree.nodes.new('ShaderNodeEmission');em.inputs[1].default_value=9;ou=e.node_tree.nodes.new('ShaderNodeOutputMaterial');e.node_tree.links.new(em.outputs[0],ou.inputs[0])
    for i in(0,1):
        for j in(0,1):
            x,y=cx-5.5+i*1.45,cy+3.6+j*1.75;w=obj([(x,y,14),(x+1.3,y,14),(x+1.3,y+1.6,14),(x,y+1.6,14)],[(0,1,2,3)],e,lisse=False);w.visible_camera=w.visible_diffuse=w.visible_shadow=False
    rendre(out,expo=EX)
def k4():
    g={};exec(open('porte_k.py').read(),g);V,L,E,S,C,Cd,XX,y=[g[k] for k in('V','L','E','S','C','Cd','X','y')]
    T=f'<h1 class="x" style="left:44px;top:56px;font-size:150px;line-height:.84;letter-spacing:-.065em;color:{E}">Vos<br>portes<br>ouvertes</h1><i class="x" style="left:86px;top:528px;font-size:92px;line-height:.98;color:{E}">en six<br>semaines,<br>six étapes</i>'
    px=((46,486,470,352),(46,884,470,424))
    tex=R(V(f'<rect width="1080" height="1350" fill="{L}"/>')+T);trou=lambda e:''.join(f'<rect x="{a+e}" y="{b+e}" width="{c-2*e}" height="{d-2*e}" rx="{3 if not e else 6}" fill="#fff"/>' for a,b,c,d in px)
    tr=R(V(trou(0)));ta=R(V(trou(34)));vt=R(V(f'<rect x="-30" y="-30" width="{XX+30}" height="1410" fill="#fff"/>'))
    cadre=R(V(f'<rect x="{XX+104}" y="-30" width="180" height="1410" fill="{C}"/>'))
    LQ=[]
    for q in g['Q']:
        q=re.sub(r'(<circle [^>]*r="8"[^>]*/>)(<path [^>]*l8 8"[^>]*/>)',r'<g>\1\2</g>',q);LQ.append(re.findall(r'<g.*?</g>|<text.*?</text>|<[a-z]+ [^>]*/>',q))
    M=None
    HH=[[.12]+[.15]*4+[.30,.37,.37,.50,.30,M],[.13,M,.18,.21,.21]+[.27,.33]*4+[.27,.42],[.12,.15,.15,.24,.32,.52,M,M],[.14,.22,.40,.24,M],[.16]+[.25,M]*4,[.16]+[.19]*4+[.26,.36,.13,.30]]
    DY=[92,96,92,104,4,104]
    J=[]
    for l,h in zip(LQ,HH):
        assert len(l)==len(h),(len(l),len(h),l);i=0
        while i<len(l):
            s=l[i];k=i+1
            while k<len(l) and h[k] is None:s+=l[k];k+=1
            im=R(V(s))
            if s.startswith('<g transform'):d=np.abs(im[...,:3].astype(int)-np.array([0xFF,0xA4,0xB8])).sum(2)<40;im[...,3]=np.where(cv2.dilate(d.astype('u1'),np.ones((3,3)))>0,0,im[...,3])
            J.append((im,h[i]));i=k
    af=re.sub(r'<g transform="rotate\(-3 280 1096\)">','<g>',g['AF']) if 'AF' in g else None
    src=open('porte.py').read();a=src.index("AF=V(");b=src.index("\n",a);d=dict(g);exec(src[a:b],d);af=d['AF'].replace('rotate(-3 280 1096)','rotate(0)');AF=R(af)[2*914:2*1280,2*104:2*456,:3]
    ad=R(V(f'<g transform="rotate(-42 104 926)"><rect x="62" y="912" width="92" height="30" fill="{C}"/></g><g transform="rotate(38 452 910)"><rect x="410" y="894" width="92" height="30" fill="{C}"/></g>'))
    et=R(V(''.join(f'<circle cx="1008" cy="{yy+DY[i]}" r="31" fill="{S}"/><text x="1006.5" y="{yy+DY[i]+17}" text-anchor="middle" font-family="Br" font-weight="800" font-size="46" letter-spacing="-2" fill="{E}">{i+1}</text>' for i,yy in enumerate(y))))
    ici();cv2.imwrite('t/af.png',AF);cv2.imwrite('t/porte.png',tex[...,:3])
    scene(dirl=(-10,10.5,11),angle=1.6,soleil=3.0,ciel=.42);fond('E2694B')
    e=bpy.data.materials.new('e');e.use_nodes=True;e.node_tree.nodes.clear();em=e.node_tree.nodes.new('ShaderNodeEmission');em.inputs[0].default_value=(1,.88,.66,1);em.inputs[1].default_value=.95;ou=e.node_tree.nodes.new('ShaderNodeOutputMaterial');e.node_tree.links.new(em.outputs[0],ou.inputs[0]);obj([(X(XX-60),-8,.01),(X(XX+140),-8,.01),(X(XX+140),8,.01),(X(XX-60),8,.01)],[(0,1,2,3)],e,lisse=False)
    pe=papier('t/porte.png',trans=0,objet=True,verso=None,ro=.5,sp=.35,grain=.45,ech=3.5,dist=.014)
    v2=vt.copy();calque(v2,.02,.48,.01,m=pe);v1=vt.copy();v1[...,3]=np.where(tr[...,3]>127,0,v1[...,3]);calque(v1,.40,.62,.035,m=pe);calque(ta,.40,.60,.055,m=pe)
    calque(cadre,.02,.66,.03,ro=.5,sp=.35,grain=.4,ech=3.5)
    for im,h in J:calque(im,.60,.62+h,min(.045,h*.35),ro=.36,sp=.45,grain=.10,ech=2.5)
    calque(et,.64,.71,.012,ro=.4,sp=.4,grain=.08)
    w,h=3.52,3.66;co=coin(w,h,.55,.75,45,.10,.006,4)
    def fo(x,yy):
        a,b,z=co(x,yy);return a,b,z+.05*(1+np.sin(x*1.5-1.2))*np.clip(yy/1.2,0,1)+.03
    feuille(X(104),Y(914),w,h,.61,papier('t/af.png',trans=.08),fo,rot=3);calque(ad,.635,.648,.002,ro=.6,sp=.3)
    rendre('o/k4.jpg',expo=EX*.98)
EX=float(os.environ.get('EX',1.07))
if __name__=='__main__' and len(sys.argv)>1:
    for n in sys.argv[1:]:os.chdir('/tmp/w/cv4');globals()[n]();print('fait',n,flush=True)
