# canevas commun : table -> dos de la carte -> scene -> dos rempli -> table
from table7 import *
class Histoire:
    """scn(t,V,q) dessine la scene S ; carte = metier ; KA = echelle de la scene sur la carte, (CX,CY) = centre de la carte dans la scene"""
    def __init__(s,carte,larg,CX,CY,scn,suivi,FIN,A0=2.0,B0=2.0,garde=1.6,WP=None,prep=lambda t:None,eclat=lambda t:1.,bouge=lambda t:False,tvide=2.0,lk=(.62,.52,.92,.94),ech=1.,zs=.1):
        s.T=Table();s.CH=CH=Chemin();s.c=carte;s.scn=scn;s.FIN=FIN;s.lk=list(lk);s.prep=prep;s.bouge=bouge;s.eclat=eclat;s.WS=larg;s.C=(CX,CY);s.zs=zs
        KA=RW/larg;xs,ys,_=RARES[carte];CH.monde('S','T',KA,xs,ys,CX,CY);s.F2=FIN+2.3+garde;s.DUR=s.F2+4.4;WP=(larg*.885 if WP is None else WP)
        CH.E=[(CH.g('T',0,LY,LW),CH.v('T',0,.10,-.012),0.),(.45,1.9,CH.g('S',CX,CY,larg*1.02),CH.v('S',0,0,-.05),0,.5),(A0,B0,lambda t:suivi(min(t,FIN+2.4)),None,0,.25),
          (FIN,2.3,CH.g('S',CX,CY-.25*larg,larg*1.0),CH.v('S',0,0,.012),0,.2),(s.F2,1.9,CH.g('T',0,LY,LW),CH.v('T',0,.06,-.010),0,.35)]
        s.C1=premier(lambda t:CH.loc('S',CH.pos(t))[2]<WP*.965,1.,A0+B0);s.C2=premier(lambda t:CH.loc('S',CH.pos(t))[2]>WP*.965,FIN+.9,s.F2+2)
        s.B=[(.05,1.5),(s.F2+1.4,1.4),(s.DUR-1.75,1.7)];s.FO=None;s.dos(tvide)
    def monde(s,t):return('T',0,s.C1) if t<s.C1 else('S',s.C1,s.C2) if t<s.C2 else('T',s.C2,99)
    def cam(s,t):
        m=s.FO or s.monde(t)[0];q=s.CH.loc(m,s.CH.pos(t));ZC[0]=.30 if m=='T' else s.zs;LK[:]=[1.,.40,1.,1.] if m=='T' else s.lk;balai(t,s.B);return q
    def scene(s,t):
        V=[];m=s.FO or s.monde(t)[0]
        if m=='T':
            if t<s.FIN:s.T(V,(s.c,180*S5(ph(t,.95,1.1)),S5(ph(t,.95,1.0))),'dos1')
            else:u=1-S5(ph(t,s.F2+1.45,1.2));s.T(V,(s.c,180*u,S5(cl(u*1.6))),'dos2')
        else:s.scn(t,V,s.CH.loc('S',s.CH.pos(t)))
        return V
    def dos(s,tv):
        for n,t in(('dos1',tv),('dos2',s.F2+1.)):
            s.prep(t);q=[*s.C,s.WS,0,0,0];ZC[0]=s.zs;LK[:]=s.lk
            def f(u):V=[];s.scn(t,V,q);return V
            x=dev(image(f,lambda u:q,0.,1080,1687,10),1,0);cv2.imwrite(D7+f'dos_{s.c}_{n}.png',x);dos_carte(n,x)
    def vitesse(s,t):
        m,a,b=s.monde(t);lo=lambda u:s.CH.loc(m,s.CH.pos(min(max(u,a),b-1e-4)));p,q=lo(t-.25/F),lo(t+.25/F);w=(p[2]+q[2])/2;return math.hypot(p[0]-q[0],p[1]-q[1])/w*1080+abs(math.log(q[2]/p[2]))*700
    def rendu(s,t,Wd,H,n=16,ob=.5):
        if n==0:n=int(min(20,max(15 if s.bouge(t) else 7,5.5+s.vitesse(t)/4.)))
        s.prep(t);m,a,b=s.monde(t);it=4 if n>=12 else 3;x=image(s.scene,s.cam,t,Wd,H,n,ob,it=it,bornes=(a,b-1e-4))
        for c,g_,d_ in((s.C1,'T','S'),(s.C2,'S','T')):
            if c-.12<t<c+.12:
                u=S5((t-c+.12)/.24);s.FO=g_ if t>=c else d_;y=image(s.scene,s.cam,t,Wd,H,n,ob,it=it);s.FO=None;x=x*u+y*(1-u) if t>=c else y*u+x*(1-u)
        return x*s.eclat(t)
    def outil(s,A):
        print('passages',s.C1,s.C2,'duree',s.DUR,'fin',s.FIN,s.F2,flush=True)
        if A[1]=='pl':
            a,b,n,c=float(A[2]),float(A[3]) or s.DUR-.05,int(A[4]),int(A[5]);o=[]
            for i in range(n):
                t=a+(b-a)*i/max(1,n-1);z=np.ascontiguousarray(dev(s.rendu(t,270,480,6),i,0));z[381:384]=0;cv2.putText(z,f'{t:.2f}',(8,465),0,.8,(90,200,255),2);o.append(z)
            while len(o)%c:o.append(o[0]*0)
            cv2.imwrite(A[6],np.vstack([np.hstack(o[r:r+c]) for r in range(0,len(o),c)]),[1,88])
        elif A[1]=='im':
            Wd=int(A[2]);o=[]
            for t in A[4:]:z0=time.time();o.append(dev(s.rendu(float(t),Wd,Wd*16//9,int(A[3]))));print(t,round(time.time()-z0,1),flush=True)
            cv2.imwrite('e.jpg',np.hstack(o),[1,92])
class Etapes:
    """la camera glisse d'une etape a l'autre : [(x,y,w)] et [(debut,duree)]"""
    def __init__(s,P,T,z=.22,courbe=1.):s.P=[np.array(p,float) for p in P];s.T=T;s.z=z;s.c=courbe
    def brut(s,t):
        q=s.P[0].copy();z=0.;m=np.zeros(2)
        for p,(a,d),p0 in zip(s.P[1:],s.T,s.P[:-1]):u=S5(ph(t,a,d));q=q*(1-u)+p*u;b=math.sin(math.pi*u)**2;z+=b;m+=b*(p-p0)[:2]/12.
        return q,z,np.clip(m,-1,1)
    def __call__(s,CH,t):
        q,z,m=s.brut(t);w=q[2]*(1+s.z*z)*(1-.0035*math.sin(t*.7));return CH.c('S',q[0]+.10*math.sin(t*.7),q[1]+.12*math.sin(t*.8+1),w,2.4*math.cos(t*.5)+4.5*m[1],2.*math.sin(t*.6)+5*m[0],.6*math.sin(t*.45)+1.3*m[0])
