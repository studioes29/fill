from maille import *
from grille import g
import sys
W,H=3240,1350;P0=sys.argv[1] if len(sys.argv)>1 else 'pano';cw=22.5/U;ch=1350/78/U;R=cw*.235
sc=scene(W,H,spp=40,tilt=0);sc.world.node_tree.nodes['Background'].inputs[1].default_value=.52
for o in sc.objects:
    if o.type=='LIGHT':o.data.energy=3.1;o.data.angle=math.radians(5);o.rotation_euler=(-Vector((-14,13,13))).to_track_quat('-Z','Y').to_euler()
if len(sys.argv)>2:
    a,b=[float(v) for v in sys.argv[2].split(',')];sc.render.use_border=True;sc.render.use_crop_to_border=True;sc.render.border_min_x=a;sc.render.border_max_x=b
x=lambda v:X(v,W);y=lambda v:Y(v,H,0)
C_=lambda h:np.array(lin(h)[:3]);col={0:C_('EC6A49'),1:C_('FFFAF0')*1.22,2:C_('B39DFF'),3:C_('242322')}
plan(60,40,mat('F3EEE6',.92,.12,grain=.5),z=-.62)
G2=np.pad(g,((0,0),(1,2)),mode='wrap');n=G2.shape[1];m=laine();X0=x(-22.5);FO=.42
V,F,C,ctr=boucle(n,78,G2,cw,ch,X0,y(0),col,fold=FO);maillage(V,F,C,m);duvet(V,F,C,m,330000,lg=.13,r=.003,sauf=(x(540)-1.72,x(540)+1.72,y(1222)-1.12,y(1222)+1.12))
# envers : un fond tricoté sombre suit les plis
f=lambda a,b:FO*(.30*np.sin(a*.55+b*.32+.6)+.22*np.sin(-a*.38+b*.62+2.1)+.12*np.sin(a*1.3+b*.9))
gx=np.linspace(X0,X0+n*cw-.05,90);gy=np.linspace(y(-30),y(1380),110);A,B=np.meshgrid(gx,gy);VV=np.stack([A,B,f(A,B)-R*1.5],-1).reshape(-1,3);k=(np.arange(109)[:,None]*90+np.arange(89)).ravel()
me=bpy.data.meshes.new('e');me.from_pydata(VV.tolist(),[],np.stack([k,k+1,k+91,k+90],-1).tolist());add(me,mat('8E3A25',.95,.05,grain=0))
def fil(P,r=.075,c='EC6A49',nb=0,z=None,croise=True):
    """brin de laine libre"""
    _,L=lisse(P,50);nn=int(L/(r*.32));K,L=lisse(P,nn)
    if croise:K=dessus(K,r*.9)
    T=np.gradient(K,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];N=np.cross(T,np.tile([[0.01,0.02,1.]],(nn,1)));N/=np.linalg.norm(N,axis=1)[:,None]+1e-9;M=np.cross(T,N);s=np.linspace(0,L,nn);Vs=[];Fs=[];off=0;Q=9
    for q in range(3):
        w=2*np.pi*(s/(r*6.4)+q/3);e=np.cos(w)[:,None]*N+np.sin(w)[:,None]*M;h=-np.sin(w)[:,None]*N+np.cos(w)[:,None]*M;O=K+e*r*.46
        th=2*np.pi*np.arange(Q)/Q;Vs.append((O[:,None]+r*.6*(np.cos(th)[None,:,None]*e[:,None]+np.sin(th)[None,:,None]*h[:,None])).reshape(-1,3))
        i=np.arange(nn-1)[:,None]*Q+np.arange(Q)[None]+off;k=np.arange(nn-1)[:,None]*Q+(np.arange(Q)[None]+1)%Q+off;Fs.append(np.stack([i,k,k+Q,i+Q],-1).reshape(-1,4));off+=nn*Q
    V=np.concatenate(Vs);F=np.concatenate(Fs);C=np.tile(C_(c),(len(V),1))*(1+np.random.default_rng(1).normal(0,.03,(len(V),1)));maillage(V,F,C,m)
    duvet(V,F,C,m,nb or int(L*600),lg=.14,r=.0028);return K
# lisière : le fil repart d'un rang à l'autre
ex=X0+n*cw;Zf=lambda a,b:float(f(a,b))
for r in range(0,78,2):
    y1,y2=y(0)-(r+.5)*ch-ch*.93,y(0)-(r+1.5)*ch-ch*.93;fil([(ex-.02,y1,Zf(ex,y1)-.03),(ex+.085,y1-.02,Zf(ex,y1)),(ex+.115,(y1+y2)/2,Zf(ex,y1)+.02),(ex+.085,y2+.02,Zf(ex,y2)),(ex-.02,y2,Zf(ex,y2)-.03)],r=R*.95,croise=False,nb=260)
if not (len(sys.argv)>3):
    zb=-.62+.075
    # le brin sort du tricot, trace le « ll » et rejoint la pelote
    import re
    def bez(d,k=9):
        v=[float(i) for i in re.findall(r'-?[\d.]+',d)];p=v[:2];O=[tuple(p)];i=2
        while i<len(v):
            c=v[i:i+6];i+=6
            for t in np.linspace(0,1,k)[1:]:O.append(tuple((1-t)**3*p[j]+3*(1-t)**2*t*c[j]+3*(1-t)*t*t*c[2+j]+t**3*c[4+j] for j in(0,1)))
            p=c[4:]
        return O
    A=bez('560 655 590 540 672 260 732 144 762 74 854 59 860 120 866 234 800 400 660 570 630 620 640 668 710 664 750 662 763 640 788 600')[1:]
    B=bez('788 600 818 540 900 260 960 144 990 74 1082 59 1088 120 1094 234 1028 400 888 570 858 620 868 668 938 664 1010 660 1070 636 1130 628')[1:]
    S=1.13;ox,oy=1310-560*S,1262-690*S
    L=[(1085,1328),(1112,1322),(1170,1290),(1235,1276),(1292,1250)]+[(ox+a*S,oy+b*S) for a,b in A+B]+[(2050,1212),(2170,1236),(2290,1240),(2410,1230),(2520,1215)]
    P=[(x(a),y(b),zb) for a,b in L];P[0]=(ex-.03,P[0][1],Zf(ex,P[0][1])-.05);P[1]=(P[1][0],P[1][1],-.3);fil(P,r=.105)
    # la pelote et ses aiguilles
    cx,cy=x(2790),y(920);RB=2.55;cz=-.62+RB*.98;rng=np.random.default_rng(8);K=[]
    pas=.19;ax=np.array([.2,.3,1.]);t0=0
    for b in range(17):
        a=rng.normal(0,1,3);a[2]=abs(a[2])*.8+.15;a/=np.linalg.norm(a);u=np.cross(a,[.3,.9,.2]);u/=np.linalg.norm(u);w=np.cross(a,u);tours=int(rng.integers(7,12));tt=np.linspace(0,2*np.pi*tours,tours*26)
        la=np.linspace(-1,1,len(tt))*tours*pas/2/RB;rr=RB-.20+.018*b+.035*np.sin(tt*2+b)
        K.append((np.array([cx,cy,cz])+(rr*np.cos(la))[:,None]*(np.cos(tt)[:,None]*u+np.sin(tt)[:,None]*w)+(rr*np.sin(la))[:,None]*a)[::2])
    bpy.ops.mesh.primitive_uv_sphere_add(radius=RB-.22,location=(cx,cy,cz),segments=64,ring_count=48);bpy.context.object.data.materials.append(mat('A8452D',.95,.05,grain=0))
    for q in K:fil([tuple(p) for p in q],r=.105,croise=False,nb=9000)
    fil([(x(2500),y(1217),zb),(x(2570),y(1200),zb+.02),(x(2650),y(1165),zb+.25),(cx-.9,cy-1.9,cz-1.2)],r=.105,croise=False)
    bois=mat('E3C39A',.42,.45,grain=.12,coat=.35);en=mat('242322',.35,.5,grain=0,coat=.5)
    def aig(p,q,r=.105):
        p,q=Vector(p),Vector(q);d=q-p;L=d.length
        bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=L,vertices=40,location=(p+q)/2);o=bpy.context.object;o.rotation_euler=d.to_track_quat('Z','Y').to_euler();o.data.materials.append(bois);bpy.ops.object.shade_smooth()
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.27,location=q,segments=40,ring_count=30);o=bpy.context.object;o.data.materials.append(en);bpy.ops.object.shade_smooth()
    aig((cx-1.5,cy-1.2,cz+1.2),(cx+2.6,cy+4.0,cz+1.9));aig((cx+1.6,cy-1.1,cz+1.3),(cx-1.6,cy+4.3,cz+2.1))
# étiquette tissée, cousue au bas du tricot
def eti():
    w,h=3.15,1.96;cx,cy=x(540),y(1222);k=40;V=[];F=[];uv=[]
    for j in range(k+1):
        for i in range(k+1):
            a,b=i/k-.5,j/k-.5;px,py=cx+a*w,cy+b*h;V.append((px,py,float(f(px,py))+R*3.6+.012*math.sin(a*9)*math.cos(b*7)));uv.append((i/k,j/k))
    for j in range(k):
        for i in range(k):q=j*(k+1)+i;F.append((q,q+1,q+k+2,q+k+1))
    me=bpy.data.meshes.new('l');me.from_pydata(V,[],F);u=me.uv_layers.new(name='UVMap')
    for l in me.loops:u.data[l.index].uv=uv[l.vertex_index]
    for q in me.polygons:q.use_smooth=True
    o=add(me,mat('FFFFFF',.55,.35,tex='eti.png',grain=.5,ech=1.1));s=o.modifiers.new('s','SOLIDIFY');s.thickness=.05;s.offset=-1
    for sx in(-1,1):
        for j in range(9):
            py=cy+(j/8-.5)*(h-.24);px=cx+sx*(w/2-.10);z=float(f(px,py))+R*3.6+.03;fil([(px-.075,py-.03,z-.03),(px-.04,py-.01,z+.02),(px+.04,py+.01,z+.02),(px+.075,py+.03,z-.03)],r=.022,c='F8F0E3',croise=False,nb=20)
eti()
rendre(sc,P0+'.exr')
