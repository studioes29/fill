import sys
sys.path[:0]=['/tmp/w/pap','/tmp/w/p4'];AR=sys.argv[1:];sys.argv=['x']
from couv import *
os.chdir('/tmp/w/p4');import porte2 as O;from ico import rendre as RR,SV
HH=[[.12]+[.15]*4+[.30,.37,.37,.50,.30,None],[.13,None,.18,.21,.21]+[.27,.33]*4+[.27,.42],[.12,.15,.15,.24,.32,.52,None,None],[.14,.22,.40,.24,None],[.16]+[.25,None]*4,[.16]+[.19]*4+[.26,.36,.13,.30]]
def page(p,out):
    os.chdir('/tmp/w/p4');n,t,s,R,po,ca,k,m,v=p;XB=O.XB
    tex=RR(SV(f'<rect width="1080" height="1350" fill="{po}"/>')+O.texte(p));vt=RR(SV(f'<rect x="-30" y="-30" width="{XB+30}" height="1410" fill="#fff"/>'));cad=RR(SV(f'<rect x="{XB+100}" y="-30" width="300" height="1410" fill="{ca}"/>'));J=[]
    if v is not None:
        l,tr=O.verrou(p);h=HH[v];assert len(l)==len(h);i=0
        while i<len(l):
            s_=l[i];q=i+1
            while q<len(l) and h[q] is None:s_+=l[q];q+=1
            im=RR(SV(f'<g transform="{tr}">{s_}</g>'))
            if s_.startswith('<g transform'):c=np.array([int(po[z:z+2],16) for z in(5,3,1)]);d=np.abs(im[...,:3].astype(int)-c).sum(2)<40;im[...,3]=np.where(cv2.dilate(d.astype('u1'),np.ones((3,3)))>0,0,im[...,3])
            J.append((im,h[i]*O.Z));i=q
    ici();f=f't/pt{os.getpid()}.png';cv2.imwrite(f,tex[...,:3]);scene(dirl=(-10,10.5,11),angle=1.6,soleil=3.0,ciel=.42);fond('E2694B')
    e=bpy.data.materials.new('e');e.use_nodes=True;e.node_tree.nodes.clear();em=e.node_tree.nodes.new('ShaderNodeEmission');em.inputs[0].default_value=(1,.88,.66,1);em.inputs[1].default_value=.95;ou=e.node_tree.nodes.new('ShaderNodeOutputMaterial');e.node_tree.links.new(em.outputs[0],ou.inputs[0]);obj([(X(XB-60),-8,.01),(X(XB+140),-8,.01),(X(XB+140),8,.01),(X(XB-60),8,.01)],[(0,1,2,3)],e,lisse=False)
    calque(vt,.02,.62,.04,m=papier(f,trans=0,objet=True,verso=None,ro=.5,sp=.35,grain=.45,ech=3.5,dist=.014));calque(cad,.02,.66,.03,ro=.5,sp=.35,grain=.4,ech=3.5)
    for im,h in J:calque(im,.60,.62+h,min(.06,h*.35),ro=.36,sp=.45,grain=.10,ech=2.5)
    rendre(out,expo=EX*.98)
EX=1.07
for a in AR:
    n=int(a)
    if n==1:os.chdir('/tmp/w/cv4');k4();os.replace('/tmp/w/pap/o/k4.jpg','/tmp/w/p4/d1.jpg')
    else:page(O.P[n-2],f'/tmp/w/p4/d{n}.jpg')
    print('fait',n,flush=True)
