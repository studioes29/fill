import os;os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
from pap import *
import sys
OUV={2:1.62,9:1.9}
def bloc(tex,suiv,bg,bande,seed=1,co=True,souche=True):
    scene();fond(bg);w,h=9.6,11.8;x0,y0=X(60),Y(104);E=.42
    # le bloc : une quarantaine de feuilles, pas tout à fait alignées
    nu=papier(col='F1E9DA',verso='EDE4D4',trans=0);r=np.random.default_rng(seed)
    for i in range(26):
        z=E*i/26+.004;dx,dy=r.normal(0,.011,2);feuille(x0+dx+.0012*(26-i),y0,w+r.normal(0,.008),h+dy+.0010*(26-i),z,nu,nx=1,ny=1)
    feuille(x0,y0,w,h,E+.012,papier(suiv,trans=0) if suiv else nu,coin(w,h,.0001,9,45,.01,.002,seed+3),nx=40,ny=50)
    feuille(x0,y0,w,h,E+.05,papier(tex,trans=.07,grain=.22),coin(w,h,OUV.get(seed,2.05) if co else .7,.40 if co else 2.6,47,.16,.045,seed,2.62))
    if souche:
        rr=np.random.default_rng(seed*5);nb=3
        for i in range(nb):
            base_=dechire(w,(.50,.30,.13)[i],(.050,.045,.03)[i],seed*9+i);la=[(rr.uniform(.05,.95),rr.uniform(.03,.10),rr.uniform(.10,.28)) for _ in range(2)];p=rr.uniform(0,6,3);cr=(.10,.20,.30)[i]
            nx,ny=1400,22;u,v=np.meshgrid(np.linspace(0,1,nx+1),np.linspace(1,0,ny+1));bo=base_(u)+sum(-c*(.7-.2*i)*np.exp(-((u-a)/b)**2)*(1 if q else -1) for q,(a,b,c) in enumerate(la));bo=np.clip(bo,.03,.68);xx=u*w;yy=v*bo
            t=yy/.45;C=.010+.030*i+t**2*cr*(.45+.22*np.sin(xx*.9+p[0])+.13*np.sin(xx*2.3+p[1])+.05*np.sin(xx*6+p[2]));B=yy*(1-.10*t*cr);P=np.stack([x0+xx,y0-B,E+.06+C],-1).reshape(-1,3);obj(P,grille(P,nx,ny),papier(col='F8F3E9',verso='F8F3E9',trans=.12,grain=.6))
    # reliure de carton et ses deux agrafes
    ca=papier(col=bande,verso=bande,trans=0,grain=.7,ech=3.2,ro=.8,dist=.02,sp=.25);pave(x0-.10,x0+w+.10,y0-.02,y0+.56,.0,E+.24,ca,.035)
    ag=metal();
    for k in(.25,.75):
        cx=x0+w*k;zz=E+.265;yy=y0+.27;fil([(cx-.47,yy,zz-.12),(cx-.465,yy,zz-.03),(cx-.43,yy,zz+.012),(cx,yy+.008,zz+.016),(cx+.43,yy,zz+.012),(cx+.465,yy,zz-.03),(cx+.47,yy,zz-.12)],.030,ag)
def vrac(F,bg):
    """dernière page : les feuilles détachées, posées en vrac, chacune avec son galbe"""
    scene();fond(bg)
    P=[(5,60,770,-15,.52),(1,1010,740,13,.52),(3,90,1300,10,.52),(6,985,1290,-10,.52),(4,420,1230,-5,.54),(0,760,1010,7,.54),(2,470,800,-4,.60)]
    for k,(i,cx,cy,a,s) in enumerate(P):
        w,h=9.6*s,11.8*s;r=np.random.default_rng(i*3+k);p=r.uniform(0,6,4);A=r.uniform(.05,.10,2);co=coin(w,h,r.uniform(.5,.9),r.uniform(1.3,2.0),r.uniform(38,52),.10,.01,i)
        def fo(x,y,p=p,A=A,co=co,w=w,h=h):
            a,b,z=co(x,y);u,v=x/w-.5,y/h-.5;return a,b,z+.02+A[0]*(2*u)**2+A[1]*(2*v)**2*(.6+.4*np.sin(p[0]+u*4))+.035*np.sin(u*5+p[1])*np.cos(v*4+p[2])
        feuille(X(cx)-w/2,Y(cy)+h/2,w,h,.03+k*.11,papier(F[i],trans=.08),fo,rot=-a,haut=dechire(w,.16*s,.045,i+20),nx=420,ny=120)
if __name__=='__main__':
    f='/tmp/w/eph/g%s.png';EX=1.07
    J={'c1':('c',0,'B8A4FF','232022',2),'c2':(0,1,'FF8A6B','232022',3),'c3':(1,2,'E4DBCC','232022',4),'c4':(2,3,'232022','F46E4C',5),'c5':(3,4,'B8A4FF','232022',6),'c6':(4,5,'FF8A6B','232022',7),'c7':(5,6,'E4DBCC','232022',8),'c8':(6,'s','B8A4FF','232022',9),'c9':('s',None,'232022','F46E4C',10)}
    for n in sys.argv[1:] or ['c2','c1','c10']+list(J)[2:]:
        if n=='c10':vrac([f%i for i in range(7)],'E4DBCC')
        else:
            a,b,bg,ba,sd=J[n];bloc(f%a,f%b if b is not None else None,bg,ba,sd,co=n!='c9')
        rendre(f'o2/{n}.jpg',expo=EX);print('fait',n,flush=True)
