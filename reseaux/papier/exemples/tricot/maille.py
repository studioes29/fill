"""Tricot : jersey endroit, une couleur par maille, laine à deux brins et duvet."""
import sys;sys.path.insert(0,'.')
from corde import *
from PIL import Image,ImageDraw,ImageFont
def boucle(cols,rows,g,cw,ch,x0,y0,col,grain=20,fold=1.,R=None,seed=3):
    """grille g[r][c] (r=0 en haut) -> maillage unique, couleur par maille"""
    rng=np.random.default_rng(seed);R=R or cw*.235;S=grain;K=7;B=3;Vs=[];Fs=[];Cs=[];off=0;ctr=[]
    n=cols*S+1;t=np.linspace(0,2*np.pi*cols,n)
    for r in range(rows):
        a=cw*.115;b=ch*.93
        X_=x0+cw*(t/(2*np.pi))+a*np.sin(2*t);Y_=y0-(r+.5)*ch-b*np.cos(t);Z_=-R*.92*np.cos(2*t)
        j=np.repeat(rng.normal(0,1,(4,cols+1)),S,1)[:,:n];ker=np.hanning(S);ker/=ker.sum();j=np.stack([np.convolve(q,ker,'same') for q in j])
        X_=X_+j[0]*cw*.035;Y_=Y_+j[1]*ch*.05;Z_=Z_+j[2]*R*.12
        # plis doux du lainage
        Z_=Z_+fold*(.30*np.sin(X_*.55+Y_*.32+.6)+.22*np.sin(-X_*.38+Y_*.62+2.1)+.12*np.sin(X_*1.3+Y_*.9))
        C=np.stack([X_,Y_,Z_],1);ctr.append(C)
        T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];N=np.cross(T,np.tile([[0,0,1.]],(n,1)));N/=np.linalg.norm(N,axis=1)[:,None]+1e-9;M=np.cross(T,N)
        s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))];ph=rng.uniform(0,6)
        ci=np.minimum((np.arange(n)//S),cols-1);cc=np.array([col[k] for k in g[r]])[ci]*(1+rng.normal(0,.035,(cols,1)))[ci]
        for q in range(B):
            w=2*np.pi*(s/(R*7.4)+q/B)+ph;e=np.cos(w)[:,None]*N+np.sin(w)[:,None]*M;f=np.cos(w+np.pi/2)[:,None]*N+np.sin(w+np.pi/2)[:,None]*M
            O=C+e*R*.44;rr=R*.60*(1+j[3]*.05)[:,None]
            th=2*np.pi*np.arange(K)/K;P=O[:,None]+rr[:,None]*(np.cos(th)[None,:,None]*e[:,None]+np.sin(th)[None,:,None]*f[:,None])
            Vs.append(P.reshape(-1,3));Cs.append(np.repeat(cc,K,0))
            i=np.arange(n-1)[:,None]*K+np.arange(K)[None]+off;k=np.arange(n-1)[:,None]*K+(np.arange(K)[None]+1)%K+off;Fs.append(np.stack([i,k,k+K,i+K],-1).reshape(-1,4));off+=n*K
    return np.concatenate(Vs),np.concatenate(Fs),np.concatenate(Cs),ctr
def maillage(V,F,C,m):
    me=bpy.data.meshes.new('laine');me.vertices.add(len(V));me.vertices.foreach_set('co',V.ravel().astype('f4'));me.loops.add(F.size);me.loops.foreach_set('vertex_index',F.ravel().astype('i4'));me.polygons.add(len(F));me.polygons.foreach_set('loop_start',np.arange(0,F.size,4,dtype='i4'));me.polygons.foreach_set('use_smooth',np.ones(len(F),bool));me.update(calc_edges=True)
    a=me.color_attributes.new('col','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.c_[C,np.ones(len(C))].ravel().astype('f4'));return add(me,m)
def laine():
    m=bpy.data.materials.new('laine');m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];L=t.links
    a=t.nodes.new('ShaderNodeAttribute');a.attribute_name='col';b.inputs['Roughness'].default_value=.95;b.inputs['Specular IOR Level'].default_value=.12
    b.inputs['Sheen Weight'].default_value=.55;b.inputs['Sheen Roughness'].default_value=.45;b.inputs['Sheen Tint'].default_value=(1,.95,.9,1)
    n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=55;n.inputs['Detail'].default_value=3;c=t.nodes.new('ShaderNodeTexCoord');L.new(c.outputs['Object'],n.inputs['Vector'])
    p=t.nodes.new('ShaderNodeBump');p.inputs['Strength'].default_value=.5;p.inputs['Distance'].default_value=.02;L.new(n.outputs[0],p.inputs['Height']);L.new(p.outputs[0],b.inputs['Normal']);L.new(a.outputs['Color'],b.inputs['Base Color']);return m
def duvet(V,F,C,m,nb,lg=.16,r=.0035,seed=5,sauf=None):
    """fibres fines qui dépassent du fil"""
    rng=np.random.default_rng(seed);i=rng.integers(0,len(F),nb);q=V[F[i]];p=q.mean(1);no=np.cross(q[:,1]-q[:,0],q[:,3]-q[:,0]);no/=np.linalg.norm(no,axis=1)[:,None]+1e-9
    k=no[:,2]>-.25
    if sauf:k&=~((p[:,0]>sauf[0])&(p[:,0]<sauf[1])&(p[:,1]>sauf[2])&(p[:,1]<sauf[3]))
    p,no,i=p[k],no[k],i[k];n=len(p);tg=q[k][:,3]-q[k][:,0];tg/=np.linalg.norm(tg,axis=1)[:,None]+1e-9
    d=no*.75+tg*rng.normal(0,.9,(n,1))+rng.normal(0,.35,(n,3));d/=np.linalg.norm(d,axis=1)[:,None];d2=d+rng.normal(0,.8,(n,3));l=lg*rng.uniform(.35,1.2,(n,1))
    P=np.stack([p,p+d*l*.35,p+d*l*.6+d2*l*.15,p+d*l*.72+d2*l*.5],1)
    h=bpy.data.hair_curves.new('d');h.add_curves([4]*n);h.points.foreach_set('position',P.ravel().astype('f4'))
    ra=h.attributes.get('radius') or h.attributes.new('radius','FLOAT','POINT');ra.data.foreach_set('value',np.tile([r,r*.9,r*.7,r*.3],n).astype('f4'))
    a=h.attributes.new('col','FLOAT_COLOR','POINT');cc=np.repeat(C[F[i][:,0]]*1.04,4,0);a.data.foreach_set('color',np.c_[cc,np.ones(len(cc))].ravel().astype('f4'))
    h.materials.append(m);o=bpy.data.objects.new('d',h);bpy.context.scene.collection.objects.link(o);return o
