# Outils : quatre cases, quatre situations. Le papier entre dans le telephone.
from monde7 import *
S_='/home/claude/repos/site/projets/'
im8=lambda n:cv2.imread(D7+'to/'+n+'.png')
k=.0885;X=lambda x:(x-540)*k;Y=lambda y:(720-y)*k
CREM=lin('#EFE8DA');st('fond',im8('fond'))
for n,c in(('sar','#1F5F5B'),('rou','#B43B2B'),('vio','#5B37C6'),('creme','#F0E9DC')):
    h=[int(c[i:i+2],16) for i in(5,3,1)];st('c_'+n,np.full((8,8,3),h,np.uint8))
PA=('cahier','devis1','devis2','tick1','tick2','tick3','po1','po2','po3','po4','po5','ecran');AS={}
for n in PA:x=im8(n);AS[n]=x.shape[0]/x.shape[1];st(n,x)
QU=np.float32([(127+560,100),(493+560,112),(441+560,906),(66+560,887)])
class Tel7:
    def __init__(s,n,f,d,v):s.n,s.d,s.v=n,d,v;s.c=cv2.VideoCapture(S_+f);s.N=int(s.c.get(7));s.k=s.pos=-1;s.M=cv2.getPerspectiveTransform(QU,np.float32([(0,0),(600,0),(600,1298),(0,1298)]));s.aller(0)
    def aller(s,t):
        i=int(min(s.N-2,max(0,s.d*30+max(0,t)*30*s.v)))
        if i==s.k:return
        s.k=i
        if i<s.pos or i>s.pos+60:s.c.set(1,i);s.pos=i-1
        while s.pos<i:s.c.grab();s.pos+=1
        st(s.n,cv2.warpPerspective(s.c.retrieve()[1],s.M,(600,1298),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE))
T1,T2,T3,T4=3.35,7.95,12.5,17.1;DT=1.55
FI=[Tel7('v1','kerlaouen/mo/pret.mp4',1.0,1.25),Tel7('v2','plateforme-interne/mo/relance.mp4',2.32,1.3),Tel7('v3','flouz/mo/tableau.mp4',.1,1.)]
AU=[Tel7('w1','kerlaouen/mo/retour.mp4',2.,1),Tel7('w2','kerlaouen/mo/revision.mp4',3.,1),Tel7('w3','plateforme-interne/mo/devis.mp4',9.,1),Tel7('w4','plateforme-interne/mo/relance.mp4',5.5,1),Tel7('w5','flouz/mo/saisie.mp4',6.5,1)]
C1_,C2_,C3_,C4_=(X(369.5),Y(560)),(X(369.5),Y(900.5)),(X(709),Y(900.5)),(X(713),Y(563));CO=300*k
m=np.zeros((1200,1200),np.uint8);e=int(1200*61/147);cv2.rectangle(m,(600-e//2-10,0),(600+e//2+10,1200),255,-1);cv2.rectangle(m,(0,600-e//2-10),(1200,600+e//2+10),255,-1);ma('plus',m)
OB=[]
def aj(g,n,c,x,y,w,a,t,z,**o):OB.append(dict(g=g,n=n,c=c,x=c[0]+x,y=c[1]+y,w=w,a=a,t=t,z=z,sg=1 if len(OB)%2 else -1,**o))
# 1. le cahier
aj('pap','cahier',C1_,0,.2,8.6,-3.5,T1-.45,.22,r=.12,rentre=T1+DT);aj('tel','v1',C1_,0,.1,5.6,-2.,T1+DT,.30)
aj('tel','w1',C1_,-8.6,-2.,4.2,5.,T1-.8,.20);aj('tel','w2',C1_,8.7,1.4,4.2,-6.,T1-.6,.20)
# 2. les devis
aj('pap','devis2',C2_,1.0,-.9,7.6,6.,T2-.65,.20,r=.02,rentre=T2+DT+.06);aj('pap','devis1',C2_,-.4,.4,8.0,-3.,T2-.40,.27,r=.02,rentre=T2+DT);aj('tel','v2',C2_,0,.1,5.6,1.8,T2+DT,.34)
aj('tel','w3',C2_,8.7,-2.2,4.2,5.,T2-1.0,.20);aj('tel','w4',C2_,-8.8,2.0,4.2,-5.,T2-.9,.20)
# 3. les tickets
aj('pap','tick2',C3_,2.75,-2.6,4.2,9.,T3-.70,.20,r=.0,rentre=T3+DT+.12);aj('pap','tick3',C3_,2.3,3.3,4.1,-7.,T3-.52,.26,r=.0,rentre=T3+DT+.06);aj('pap','tick1',C3_,-1.95,.2,4.8,-4.,T3-.34,.32,r=.0,rentre=T3+DT);aj('tel','v3',C3_,0,.1,5.6,-1.8,T3+DT,.38)
aj('tel','w5',C3_,-8.7,-1.6,4.2,-5.,T3-1.0,.20);aj('pap','tick2',C3_,8.6,2.6,4.2,6.,T3-1.1,.20,r=.0);aj('pap','tick1',C3_,8.9,-4.8,4.2,-8.,T3-1.0,.27,r=.0)
# 4. le plus
for i,(n,x,y,a) in enumerate((('po1',-2.5,3.9,-5),('po2',2.5,2.9,4),('po3',-2.7,-1.2,3),('po4',2.3,-2.6,-4),('po5',-1.0,-5.8,-3))):aj('pap',n,C4_,x,y,4.5,a,T4-.45+.38*i,.20+.05*i,r=.0,rentre=T4+3.05+.05*i)
aj('tel','ecran',C4_,0,.0,5.6,0.,T4+3.05,.50)
FIN=T4+4.75;VUE=Etapes([(C1_[0],C1_[1],10.3),(C2_[0],C2_[1],10.3),(C3_[0],C3_[1],10.3),(C4_[0],C4_[1]-.3,10.8)],[(T2-1.3,1.4),(T3-1.3,1.4),(T4-1.3,1.4)])
def scn(t,V,q):
    w=q[2];V.append(box((0,Y(843.5),-.02),1080*k,1687*k,.10,'fond',r=4.4,tr=lin('#1a1715'),gl=.2))
    for c,n in((C1_,'c_sar'),(C2_,'c_rou'),(C3_,'c_vio')):V.append(box((c[0],c[1],.085),CO,CO,.07,n,r=1.1,tr=CREM,gl=.45))
    V.append(box((C4_[0],C4_[1],.085),CO,CO,.07,'c_creme',mk='plus',r=0,tr=CREM,gl=.45))
    for o in OB:
        if t<o['t'] or max(abs(o['x']-q[0]),abs(o['y']-q[1])/1.8)>w*.5+8+w*.06:continue
        sg=o['sg'];x,y,z,W_=o['x'],o['y'],o['z'],o['w'];a=o['a']
        if o['g']=='tel':
            h=W_*1298/600;p=W_/4.55
            if o['n'][0] in 've':   # glisse depuis le bas et recouvre les papiers
                u=out(ph(t,o['t'],.80),3.6);l=1-u;R=rot(a+7*l*sg);y-=17*l;z+=.5*l
            else:l,ex,ey,ez,er=entree(t,o['t'],sg);R=rot(a+er,rx=-5*l);x+=ex;y+=ey;z+=ez
            V.append(box((x,y,z),W_+.42*p,h+.42*p,.34*p,None,R=R,r=.78*p,tr=lin('#2a2a2e'),gl=2.2));V.append(box((x,y,z+.34*p),W_,h,.014,o['n'],R=R,r=.60*p,tr=NOIR,gl=1.4,em=.82));continue
        l,ex,ey,ez,er=entree(t,o['t'],sg);f=1.;c=o['c']
        if 'rentre' in o:
            e=S5(ph(t,o['rentre']+.10,.62))
            if e>=.985:continue
            f=1-.62*e;x+=(c[0]-x)*e;y+=(c[1]-.6-y)*e;a=a*(1-e);z=z*(1-e)+.17*e
        R=rot(a+er,rx=-5*l,ry=4*l*sg);V.append(box((x+ex,y+ey,z+ez),W_*f,W_*AS[o['n']]*f,.03,o['n'],R=R,r=o['r'],tr=CREM,gl=.7,cb=(.030*sg,.024)))
def prep(t):
    for f,a in zip(FI,(T1,T2,T3)):
        if a-1<t<a+6:f.aller(t-a-DT-.55)
H_=[None];_old=Chemin.__init__
def _ini(s):_old(s);H_[0]=s
Chemin.__init__=_ini
H=Histoire('outils',1080*k,0.,Y(843.5),scn,lambda t:VUE(H_[0],t),FIN,prep=prep,zs=.35,bouge=lambda t:any(o['t']-.02<=t<o['t']+.35 for o in OB))
DUR=H.DUR;rendu=H.rendu
if __name__=='__main__':H.outil(sys.argv)
