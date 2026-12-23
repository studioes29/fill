"""Formes découpées : chaque calque SVG devient une feuille (ou une plaque) avec une vraie épaisseur."""
import sys,os
sys.path.insert(0,'/tmp/w/cv4')
from pap2 import *
import contourpy,bpy
def contours(a):
    a=np.pad(a.astype('f4'),63,mode='edge');a[:6]=a[-6:]=0;a[:,:6]=a[:,-6:]=0;g=cv2.GaussianBlur(a,(0,0),.8);C=contourpy.contour_generator(z=g).lines(.5);o=[]
    for c in C:
        if len(c)<8:continue
        c=cv2.approxPolyDP(c.astype('f4').reshape(-1,1,2),.22,True).reshape(-1,2)-63
        if len(c)>=3:o.append(c)
    return o
def etale(q,n=14):
    """la couleur déborde un peu du contour, pour que le chant prenne la teinte de la feuille"""
    rgb=q[...,:3].copy();a=q[...,3]>200;d,l=cv2.distanceTransformWithLabels((~a).astype('u1'),cv2.DIST_L2,3,labelType=cv2.DIST_LABEL_PIXEL);idx=np.zeros(l.max()+1,'i8');idx[l[a]]=np.flatnonzero(a);r=rgb.reshape(-1,3)[idx[l]];return r.reshape(rgb.shape)
N=[0]
def calque(q,z0,z1,bis=.006,m=None,tex=True,off=True,**k):
    """q : image RGBA à l'échelle s de la page"""
    s=q.shape[1]/W;N[0]+=1;f=f't/k{os.getpid()}_{N[0]}.png'
    cs=contours(q[...,3])
    if not cs:return
    if m is None:
        P=q[q[...,3]>250][:,:3]
        if len(P) and P.reshape(-1,3).std(0).max()<1.2:
            b,g,r=np.median(P,0).astype(int);h=f'{r:02X}{g:02X}{b:02X}';m=papier(col=h,verso=h,trans=0,**k)
        else:cv2.imwrite(f,etale(q));m=papier(f,trans=0,objet=True,verso=None,**k)
    c=bpy.data.curves.new('k','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=max((z1-z0)/2-bis,.0005);c.bevel_depth=bis;c.bevel_resolution=2;c.offset=-bis if off else 0
    for p in cs:
        sp=c.splines.new('POLY');sp.points.add(len(p)-1);sp.use_cyclic_u=True
        P=np.zeros((len(p),4),'f4');P[:,0]=(p[:,0]/s-W/2)/U;P[:,1]=-(p[:,1]/s-H/2)/U;P[:,3]=1;sp.points.foreach_set('co',P.ravel())
    c.materials.append(m);o=bpy.data.objects.new('k',c);o.location=(0,0,(z0+z1)/2);kk=1-z1/47.8;o.scale=(kk,kk,1);bpy.context.scene.collection.objects.link(o);return o
