# Mains du public, trait au crayon gras, affiches du Contrepoids (repris du duo Saison + Photo)
import cv2,numpy as np,os
from PIL import Image,ImageDraw,ImageFont
from scipy.interpolate import BSpline
W,H=1800,2400;P_=os.environ.get('PHOTOS','/home/claude/site/p/');ICI=os.path.dirname(os.path.abspath(__file__))+'/';rg=np.random.default_rng(3)
OR=np.array([48,86,255.]);NO=np.array([13,13,13.]);CR=np.array([226,236,241.])
def gr(s,k):n=rg.normal(0,1,(int(H/s)+2,int(W/s)+2)).astype(np.float32);n=cv2.resize(n,(W,H),interpolation=cv2.INTER_CUBIC);n=cv2.GaussianBlur(n,(0,0),k);return n/n.std()
G=.6*gr(1.6,.8)+.4*gr(3.2,1.2);T=.55*gr(2.2,1.)+.45*gr(6,2.5)
yy,xx=np.mgrid[:H,:W].astype(np.float32)
def F(n,z,wg):f=ImageFont.truetype(ICI+n+'.ttf',z);f.set_variation_by_axes([wg]);return f
def cr(P,n=60):
    P=np.array(P,float);k=3;m=len(P);t=np.r_[[0]*k,np.arange(m-k+1),[m-k]*k];return BSpline(t,P,k)(np.linspace(0,m-k,m*n))
def main(f,S,X0,Y0,poly=None,noir=0,gam=.86,lo=14,am=205.):
    M=np.float32([[S,0,-X0*S],[0,S,-Y0*S]]);im=cv2.warpAffine(cv2.imread(P_+f+'.jpg').astype(np.float32),M,(W,H),flags=cv2.INTER_CUBIC)
    g=im[...,2]*.40+im[...,1]*.45+im[...,0]*.15;g=g+.9*(g-cv2.GaussianBlur(g,(0,0),7));m=np.ones((H,W),np.float32)
    if poly is not None:
        m[:]=0;q=(np.array(poly,float)-(X0,Y0))*S;cv2.fillPoly(m,[np.round(q*16).astype(np.int32)],1.,cv2.LINE_AA,4);m=cv2.GaussianBlur(m,(0,0),S*.9);m=np.clip((m-.5)*1.6+.5,0,1)
    if noir:a=cv2.GaussianBlur(g,(0,0),4);a=np.clip((a-16)/22,0,1);a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13)));m=m*a
    v=np.clip((g-lo)/am,0,1)**gam;v=v*v*(3-2*v)*.55+v*.45;v=v+G*(.03+.16*np.sqrt(np.clip(v*(1-v),0,1)));return np.clip(v,0,1)*.93+.035,m
def trait(gestes,r=12.4,ap=2.6,w=W,h=H):
    L=np.zeros((h,w),np.float32);C=[]
    for K in gestes:
        c=cr(K);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))];s=np.arange(0,d[-1],2.);c=np.c_[np.interp(s,d,c[:,0]),np.interp(s,d,c[:,1])]
        dy=np.convolve(np.gradient(c[:,1]),np.ones(60)/60,'same')/2 if len(c)>60 else 0*c[:,0];C.append(np.c_[c,dy])
    C=np.vstack(C);O=np.ones((h,w),np.float32)*9
    for (x,y,v) in C:cv2.circle(L,(int(x*16),int(y*16)),int((r+ap*v)*16),1.,-1,cv2.LINE_AA,4)
    for i in range(len(C)-1,-1,-3):cv2.circle(O,(int(C[i,0]),int(C[i,1])),int(r+12),i/len(C),-1)
    t=np.tile(T,(2,2))[:h,:w];soft=cv2.GaussianBlur(L,(0,0),5);a=np.clip((soft-.5+.16*t)*6+.5,0,1);return a*(1-.8*np.clip((t-1.25)*2.2,0,1)),O
def pose(P,a,c):t=T[:P.shape[0],:P.shape[1],None];return P*(1-a[...,None])+np.clip(c*(1+.045*t),0,255)*a[...,None]
def fond(c,v=None,m=None):
    P=np.ones((H,W,3))*c+(G*1.6)[...,None]
    if v is not None:P=P*(1-m[...,None])+v[...,None]*np.array([244,248,250.])*m[...,None]
    return P
def sor(P):return Image.fromarray(np.clip(P,0,255).astype(np.uint8)[...,::-1])
rgb=lambda c:tuple(int(v) for v in c[::-1])
S=4.5;X0,Y0=270,-215;tip=((577-X0)*S,(98-Y0)*S)
def titre():
    global rg;rg=np.random.default_rng(11)
    A=[(0,.05),(.34,.34),(.66,.80),(.84,1.0),(.62,1.12),(.26,.98),(.05,.50),(.14,.02),(.44,-.05),(.72,.30),(.90,.98),(.90,.98),(.88,.50),(.90,.10),(1.06,-.02),(1.24,.14)]
    MM=[(0,.12),(.16,.62),(.28,.98),(.33,.90),(.30,.45),(.27,-.02),(.27,-.02),(.32,.45),(.50,.90),(.68,1.0),(.76,.80),(.73,.35),(.70,-.02),(.70,-.02),(.75,.45),(.93,.90),(1.11,1.0),(1.19,.80),(1.16,.30),(1.22,.02),(1.36,-.02),(1.50,.14)]
    NN=MM[:11]+[(.74,.30),(.80,.02),(.94,-.02),(1.10,.14)]
    I=[(0,.14),(.16,.58),(.27,1.0),(.27,1.0),(.25,.50),(.28,.08),(.42,-.03),(.58,.14)]
    Lx=[(0,.12),(.26,.62),(.44,1.15),(.44,1.42),(.32,1.56),(.20,1.38),(.17,.95),(.18,.30),(.32,-.02),(.52,.12)]
    E_=[(0,.12),(.26,.36),(.50,.66),(.50,.94),(.33,1.04),(.14,.80),(.12,.34),(.30,-.02),(.56,.02),(.76,.20)]
    VV=[(0,.14),(.10,.70),(.22,1.0),(.32,.80),(.42,.30),(.50,-.03),(.60,.25),(.74,.80),(.84,1.02),(.92,.84),(1.06,.80)]
    E2=[(0,.62),(.22,.50),(.46,.66),(.48,.94),(.31,1.04),(.12,.80),(.10,.34),(.28,-.02),(.54,.02),(.74,.20)]
    INC=-.045
    def mot(ls,x,yb,h,kx,pas):
        o=[];pos=[]
        for n,(l,wd) in enumerate(ls):
            pos.append(x)
            for (a_,b_) in l[(1 if n else 0):]:
                b2=b_*h*(1+(.0 if b_>1.2 else rg.uniform(-.03,.03)));o.append((x+a_*kx+b2*.20,yb-b2+pas*(x-900)))
            x+=wd*kx
        return o,pos
    l1,p1=mot([(A,1.62),(MM,1.42),(A,1.16),(I,.50),(NN,1.0)],84,640,276,272,INC)
    l2,p2=mot([(Lx,.46),(E_,.68),(VV,.96),(E2,.66),(E_,.7)],196,1130,282,326,INC)
    xe,ye=l1[-1];s1=l1+[(xe+70,ye-10),(xe+150,ye-70),(xe+330,ye-190)]
    xf,yf=l2[-1];s2=[(-220,1300),(-60,1268),(90,1215)]+l2[1:]+[(xf+70,yf+5),(xf+95,yf+80),(tip[0]+50,tip[1]-110),tip]
    yl=lambda y,x:y+INC*(x-900)
    ax=p1[0]+.62*272+70;ix=p1[3]+.27*272+86;ex=p2[3]+.35*326+80
    aa=[(ax-85,yl(200,ax)),(ax-50,yl(220,ax)),(ax,yl(250,ax)),(ax+30,yl(270,ax))]
    ii=[(ix-3,yl(270,ix)),(ix,yl(274,ix)),(ix+5,yl(280,ix)),(ix+7,yl(283,ix))]
    ee=[(ex-35,yl(778,ex)),(ex-10,yl(756,ex)),(ex+35,yl(714,ex)),(ex+60,yl(696,ex))]
    return [s1,aa,ii,s2,ee]
