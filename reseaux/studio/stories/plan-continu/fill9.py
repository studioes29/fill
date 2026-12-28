# Fill : une seule scene, un seul fil. Le logo se remplit de tout ce que Fill cree.
from table7 import *
import corde as CO
T_=Table();CH=Chemin()
# ---------- le trace du logo, a l'echelle de la scene
KS=.072;lx=lambda x:(x-560)*KS;ly=lambda y:-(y-360)*KS
L1="M560 655C590 540 672 260 732 144C762 74 854 59 860 120C866 234 800 400 660 570C630 620 640 668 710 664C750 662 763 640 788 600"
L2="M788 600C818 540 900 260 960 144C990 74 1082 59 1088 120C1094 234 1028 400 888 570C858 620 868 668 938 664C1038 660 1088 615 1188 612C1258 610 1288 600 1318 575"
P_=np.vstack([CO.bez(L1),CO.bez(L2)[1:]]);P_=np.c_[lx(P_[:,0]),ly(P_[:,1])];Q_=CO.pas(P_);SM=float(Q_[-1,2]);S0=float(Q_[np.argmin(np.hypot(Q_[:,0]-lx(788),Q_[:,1]-ly(600))),2])
at=lambda s:np.array([np.interp(s,Q_[:,2],Q_[:,0]),np.interp(s,Q_[:,2],Q_[:,1])])
def tg(s):d=at(min(s+.6,SM))-at(max(s-.6,0));return d/np.hypot(*d)
lis=cv2.GaussianBlur(np.pad(Q_[:,:2],((200,200),(0,0)),mode='edge'),(1,0+301),0,sigmaX=1,sigmaY=48)[200:-200] if 0 else np.stack([np.convolve(np.pad(Q_[:,i],(75,75),mode='edge'),np.ones(151)/151,'valid') for i in(0,1)],1)
ats=lambda s:np.array([np.interp(s,Q_[:,2],lis[:,0]),np.interp(s,Q_[:,2],lis[:,1])])
COU=('#B6A4F8','#FC8E6E');RF=.27
import fil as FI_
Q_=np.c_[FI_.tremble(Q_,.075),Q_[:,2]].astype(np.float32)
X0,Y1_=-4.5,ly(59)+4.5;WR,HR=lx(1318)+9.,Y1_-ly(712)+5.
# le fil : cordelette de coton ecru
PX_=100;Wp,Hp=int(WR*PX_),int(HR*PX_);c_,arc,dd,mp,m0=FI_.fil(Q_,X0,Y1_,Wp,Hp,PX_,RF)
st('corde',c_[...,::-1]);ma('corde',mp);ma('corde_b',((np.abs(dd)<RF*.74)*255).astype(np.uint8));del c_
rnd=RF*np.sqrt(np.maximum(0,1-np.minimum(1,np.abs(dd)/RF)**2));ok_=arc>=0;arP=np.where(ok_,((arc+rnd)*60).astype(np.int32)+1,0).astype(np.uint16);arM=np.where(ok_,(np.maximum(arc-rnd,0)*60).astype(np.int32)+1,0).astype(np.uint16);del rnd,dd,arc,mp,m0
# le logo, imprime a plat sur le papier
PI_=160;hh_,ww_=int(HR*PI_),int(WR*PI_);cl_=lambda c:tuple(int(c[k:k+2],16) for k in(5,3,1));vx=lambda P:np.int32(np.c_[(P[:,0]-X0)*PI_,(Y1_-P[:,1])*PI_]*16)
m_=np.zeros((hh_,ww_),np.uint8);cv2.polylines(m_,[vx(P_)],False,255,int(96*KS*PI_),cv2.LINE_8,4);ma('encre2',m_);del m_
g_=np.zeros((hh_//2,ww_//2,3),np.uint8);iS=int(np.argmin(np.hypot(P_[:,0]-lx(788),P_[:,1]-ly(600))))
for Pq,c in((P_[:iS+1],COU[0]),(P_[iS:],COU[1])):cv2.polylines(g_,[vx(Pq)//2],False,cl_(c),int(96*KS*PI_/2)+9,cv2.LINE_8,4)
g_=cv2.GaussianBlur(g_,(0,0),1.1);st('encre2',g_);del g_
CR_=(X0+WR/2,Y1_-HR/2)
print('trace',SM,S0,Wp,Hp,flush=True)
# ---------- ce que le fil relie : (texture, abscisse, decalage, largeur, angle, percee ?)
im8=lambda n:cv2.imread(D7+'tf/'+n+('.png' if n[:3] in('msg','fi') else '.jpg'))
OB=[('msg1',3.0,(1.3,-1.5),6.6,-2.5,0),('lz-affiche',18.5,(.2,0),6.6,2.2,1),('lz-carre',27.,(-1.9,.3),4.6,-6,0),('tel:lz-story',36.5,(.9,-.6),4.3,3,0),('lz-bandeau',45.5,(-1.2,2.0),6.6,-3,0),('s-affiche-m',55.,(.6,-.2),6.4,-2,1),('lz-horaires',64.,(2.0,-.4),4.8,5,0),('lz-lettre',74.5,(-.2,0),5.2,-2.5,1),('lz-mole',83.5,(-2.4,-.6),4.4,6,0),
 ('msg2',S0-6.,(.6,-1.2),6.6,2.2,0),('ro-affiche',S0+13.5,(.3,0),6.6,-2.2,1),('ro-dcarre',S0+22.5,(2.2,0),4.6,5,0),('tel:ro-story',S0+32.,(.6,-.6),4.3,-3,0),('ro-dbandeau',S0+41,(-.6,2.0),6.6,3,0),('ro-recrute',S0+50.5,(.6,-.2),6.2,2.2,0),('x-voeux',S0+59.5,(2.0,-.2),5.4,-5,0),('ro-lettre',S0+70,(.0,0),5.2,2.5,1),('ro-tomates',S0+79.5,(-2.2,0),4.6,-6,0),('ro-meres',SM-1.2,(.8,-.3),5.4,4,0)]
OBJ=[];FR=[]
for i,(n,s,(dx,dy),w,a,p) in enumerate(OB):
    k=n.split(':')[-1];x=im8(k)
    if n[:4]=='tel:':
        h_=x.shape[0];x=cv2.resize(x,(600,1298),interpolation=cv2.INTER_AREA) if abs(h_/x.shape[1]-1298/600)<.45 else x
    st(k,x);h=w*x.shape[0]/x.shape[1];c=at(s)+(dx,dy);o=dict(n=k,tel=n[:4]=='tel:',s=s,c=c,w=w,h=h,a=a,trou=None)
    if p:      # le fil passe par-dessus le haut de la feuille puis entre dans l'oeillet
        up=1 if tg(s)[1]>0 else -1;R2=rot(a)[:2,:2];XT={'lz-affiche':.2,'ro-affiche':-.55,'s-affiche-m':.0,'lz-lettre':1.72,'ro-lettre':1.78}[k]
        for _ in range(6):
            ss=np.arange(s-14,s+14,.05);q=np.array([R2.T@(at(z)-c) for z in ss]);ih=np.argmin(np.abs(q[:,1]-(h/2-.95))+(np.abs(q[:,0])>w*.9)*9);c=c+R2@np.array([q[ih,0]-XT,0])
        o['c']=c;ss=np.arange(s-14,s+14,.05);q=np.array([R2.T@(at(z)-c) for z in ss]);ih=np.argmin(np.abs(q[:,1]-(h/2-.95))+(np.abs(q[:,0])>w/2)*9);sh=ss[ih];se=sh+up*1.9;o['trou']=at(sh);o['sh']=sh;FR.append((min(sh,se),max(sh,se),i,up))
    OBJ.append(o)
st('fi',im8('fi'));ma('fi',(cv2.resize(cv2.imread(D7+'tf/m_fi.png',0),None,fx=2.4,fy=2.4,interpolation=cv2.INTER_CUBIC)>127).astype(np.uint8)*255);st('encre',np.full((8,8,3),(0x1c,0x1e,0x20),np.uint8));st('papier',np.full((8,8,3),(0xE2,0xEC,0xF1),np.uint8));st('oeillet',cv2.imread(D7+'tf/oeillet.png'));st('metal',np.full((8,8,3),(0xC4,0xCC,0xD2),np.uint8));st('oeil',np.full((8,8,3),(0x22,0x24,0x28),np.uint8));PAP=lin('#F3EEE3')
# ---------- minutage : la camera suit le fil, ralentit sur l'essentiel
A0,B0=2.0,2.0         # plongee dans la carte puis vers le debut du fil
T0A,DLV,PAS=3.3,3.15,1.45      # la demande s'ecrit pendant DLV secondes, puis les livrables s'enchainent
E1=T0A+DLV;E2=E1+1.7+3*PAS;T0B=E2+.62;E3=T0B+DLV
ET=[(3.0,0),(18.5,E1,1.2),(36.5,E1+1.7,1.25),(55.,E1+1.7+PAS,1.2),(74.5,E1+1.7+2*PAS,1.2),(S0-6.,E2,1.3),(S0+13.5,E3,1.2),(S0+32.,E3+1.7,1.25),(S0+50.5,E3+1.7+PAS,1.2),(S0+70,E3+1.7+2*PAS,1.2)]
def scam(t):
    s=ET[0][0];p=s
    for S,a,d in ET[1:]:s+=(S-p)*S5(ph(t,a,d));p=S
    return s
VUE={i:(*(OBJ[j]['c']-ats(ET[i][0])+np.array([dx,dy])),w) for i,(j,dx,dy,w) in enumerate(((0,0.,-.1,9.0),(1,.1,.1,9.0),(3,-.2,.2,9.6),(5,.1,.3,8.9),(7,0,.2,9.2),(9,0.,-.1,9.0),(10,-.1,.1,9.0),(12,.2,.1,9.6),(14,-.1,.3,8.8),(16,0,.2,9.4)))}
def suivi(t):
    s=scam(t);p=0.;q=np.array(VUE[0],float);z=0.
    for i,(S,a,d) in enumerate(ET[1:],1):u=S5(ph(t,a,d));q=q*(1-u)+np.array(VUE[i])*u;z+=math.sin(math.pi*u)**2
    if t<E1+1.5:q[1]-=2.5*(1-S5(ph(t,T0A+2.12,.85)))
    elif E2<t<E3+1.5:q[1]-=2.5*(1-S5(ph(t,T0B+2.12,.85)))*S5(ph(t,E2,1.3))
    x,y=ats(s)+q[:2];w=q[2]*(1+.24*z)*(1-.006*(t-3)%1*0);d=tg(s);r=1.6*math.sin(t*.55);k=z
    return CH.c('S',x,y+.12*math.sin(t*.8),w,2.2*math.cos(t*.5)+k*4*d[1],1.8*math.sin(t*.6)+k*4.5*d[0],.5*math.sin(t*.45)+k*1.2*d[0])
WS=lx(1366)-lx(18)+11.;KA=RW/WS;CXS=(lx(18)+lx(1366))/2;CYS=(ly(59)+ly(712))/2-1.;xs,ys,_=RARES['fill'];CH.monde('S','T',KA,xs,ys,CXS,CYS)
WP=WS*.885            # la carte remplit l'image
FIN=round(E3+1.7+3*PAS-.05,2);DUR=round(FIN+7.75,2);print('duree',DUR,'fin',FIN,'etapes',[round(e[1],2) for e in ET],flush=True)
CH.E=[(CH.g('T',0,LY,LW),CH.v('T',0,.10,-.012),0.),(.45,1.9,CH.g('S',CXS,CYS,WS*1.02),CH.v('S',0,0,-.05),0,.5),(A0,B0,suivi,None,0,.25),
 (FIN,2.3,CH.c('S',CXS,CYS+3.,WS*.93),CH.v('S',0,.0,.012),0,.2),(FIN+3.9,1.9,CH.g('T',0,LY,LW),CH.v('T',0,.06,-.010),0,.35)]
def etap(t):
    # apres la fin du suivi, la position suivie est figee sur sa derive
    return CH.pos(t)
C1=premier(lambda t:CH.loc('S',CH.pos(t))[2]<WP*.965,1.,3.);C2=premier(lambda t:CH.loc('S',CH.pos(t))[2]>WP*.965,FIN+2.6,FIN+6)
BALAI=[(.05,1.5),(FIN+5.3,1.4),(DUR-1.65,1.6)]
def monde(t):return('T',0,C1) if t<C1 else('S',C1,C2) if t<C2 else('T',C2,99)
FORCE=None
def cam(t):
    m=FORCE or monde(t)[0];q=CH.loc(m,CH.pos(t));ZC[0]=.30 if m=='T' else .30*min(1,30/q[2]);LK[:]=[1.,.40,1.,1.] if m=='T' else [.66,.50,.90,.93];balai(t,BALAI);return q
# ---------- arrivee des objets : quand la camera approche
def quand(s):
    for i in range(int(2.6*60),int(FIN*60)):
        if scam(i/60)>s-7.5:return i/60
    return FIN
for i,o in enumerate(OBJ):o['t']=(T0A if i==0 else T0B) if o['n'][:3]=='msg' else quand(o['s'])
OBJ[1]['t']=max(OBJ[1]['t'],E1+.12)
# ---------- la conversation : le message s'ecrit, part, Fill repond
import json
TC=D7+'tc/';U=7.3/292;NC=json.load(open(TC+'n.json'));_im={}
def tc(n):
    if n not in _im:
        if len(_im)>90:_im.pop(next(iter(_im)))
        x=cv2.imread(TC+n+'.png')
        if n[0]=='b':x[-8:]=x[-12:-11]
        _im[n]=x
    return _im[n]
CO=[o for o in OBJ if o['n'][:3]=='msg'];LC=(292*U,30*U);GAP=.30
# rythme de frappe : par mots, avec de courtes reprises
def rythme(k):
    r=np.random.RandomState(7+int(k));t_=open(TC+f't{k}.txt').read();d=np.array([1.+.5*r.rand()+(1.7 if c==' ' else 2.6 if c in'.,|' else 0) for c in t_]);return np.concatenate([[0],np.cumsum(d)/d.sum()])
RY={k:rythme(k) for k in NC};HB={k:tc('b'+k).shape[0]//5*5/5.*U for k in NC};HE=tc('e_00').shape[0]/5*U;WE=tc('e_00').shape[1]/5*U;WB=tc('b1').shape[1]/5*U;_st={}
def pose(n,k):
    if _st.get(n)!=k[0]:_st[n]=k[0];st(n,k[1]())
def conv(t):
    for o in CO:
        k=o['n'][3];u=t-o['t'];n=int(np.searchsorted(RY[k],min(1.,max(0.,(u-.45)/1.48)),side='right')-1) if u>.45 else 0
        if u>=2.12:f=f'c{k}_00_{1 if u<3.2 and (u*1.6)%1<.55 else 0}'
        elif u>=2.0:f=f'c{k}_ap'
        elif n>=NC[k]:f=f'c{k}_{n:02d}_1'
        else:f=f'c{k}_{n:02d}_1'
        h=tc(f).shape[0]/5*U
        if 2.12<=u<2.40:      # le champ se referme sur une ligne
            h1=tc(f'c{k}_ap').shape[0]/5*U;h=h1+(h-h1)*S5((u-2.12)/.28);H_=int(h/U*5);x=np.full((H_,1460,3),255,np.uint8);y=tc(f);m=min(H_,len(y));x[-m:]=y[-m:];pose('C'+k,((f,H_),lambda x=x:x))
        else:pose('C'+k,(f,lambda f=f:tc(f)))
        o['hc']=h;o['n_']=n
        g=S5(cl((u-2.12)/.42));o['g']=g
        if u>=2.12:      # la bulle sort de dessous le champ et monte a sa place
            b=tc('b'+k);hb=1.5+(HB[k]-1.5)*g;H_=max(20,int(hb/U*5));pose('B'+k,(H_,lambda b=b,H_=H_:b[:H_]));o['hb']=hb
        i=int((u-2.6)*24)%24;i=i if u<6 else 8;pose('E'+k,(i,lambda i=i:tc(f'e_{i:02d}')))
def scS(t,V,q):
    w=q[2];V.append(box((CXS,CYS,-.05),WS*1.3,WS*2.1,.06,'papier',r=0,tr=PAP,gl=.35,gr=.5))
    fx0,fx1=lx(0),lx(500);V.append(box(((fx0+fx1)/2,ly(360),.0102),fx1-fx0,720*KS,.002,'encre',mk='fi',r=0,tr=lin('#141618'),gl=.6,gr=.5,ombre=False))
    V.append(box((CR_[0],CR_[1],.0102),WR,HR,.002,'encre2',mk='encre2',r=0,tr=PAP,gl=.55,gr=.5,ombre=False))
    V.append(box((CR_[0],CR_[1],.09),WR,HR,.02,'corde',mk='corde_b',r=0,tr=PAP,gl=.1,gr=0.))
    V.append(box((CR_[0],CR_[1],.27),WR,HR,.02,'corde',mk='corde',r=0,tr=PAP,gl=.15,gr=0.))
    pres=True
    for i,o in enumerate(OBJ):
        if t<o['t']:continue
        if max(abs(o['c'][0]-q[0])/1.0,abs(o['c'][1]-q[1])/1.8)>w*.5+7+w*.06:continue
        sg=1 if i%2 else -1;l,ex,ey,ez,er=entree(t,o['t'],sg);x,y=o['c'];z=(.315 if o['trou'] is not None else .32+.05*(i%3))+ez;fz=1-.16*S5(cl((math.log(w)-math.log(26))/1.1));R=rot(o['a']+er,rx=5*l,ry=4*l*sg);X,Y=x+ex,y+ey
        if o['n'][:3]=='msg':
            k=o['n'][3];u=t-o['t'];M=lambda dx,dy:R[:2,:2]@np.array([dx,dy]);HT=HB[k]+HE+1.5+2*GAP;y0=-HT/2;W0=lin('#EFE9DD')
            if u>=2.12:
                g=o['g'];hb=o['hb'];ya=(y0+1.5)*(1-g)+(HT/2)*g;p=M(LC[0]/2-WB/2,ya-hb/2);V.append(box((X+p[0],Y+p[1],z-.03+.05*g),WB*fz,hb*fz,.05,'B'+k,R=R,r=min(26*U,hb/2*.98)*fz,tr=lin('#17171a'),gl=.7,gr=.12,cb=(.012,.010)))
                e=S5(cl((u-2.62)/.34))
                if 2.62<u<5.2:
                    p=M(-LC[0]/2+WE/2,y0+1.5+GAP+HE/2-1.75*(1-e));V.append(box((X+p[0],Y+p[1],z-.04+.02*e),WE*fz,HE*fz,.05,'E'+k,R=R,r=30*U*fz,tr=W0,gl=.75,gr=.12))
            if u>5.2:continue      # hors champ : seul le message reste accroche au fil
            h=o['hc'];p=M(0,y0+h/2);V.append(box((X+p[0],Y+p[1],z+.03),LC[0]*fz,h*fz,.06,'C'+k,R=R,r=min(LC[1],h/2*.99)*fz,tr=W0,gl=.8,gr=.12,cb=(.010*sg,.010)));continue
        if o['tel']:
            k=o['w']/4.55;h=o['h'];V.append(box((X,Y,z),o['w']+.40*k,h+.40*k,.36*k,None,R=R,r=.74*k,tr=lin('#2a2a2e'),gl=2.2));V.append(box((X,Y,z+.36*k),o['w'],h,.014,o['n'],R=R,r=.56*k,tr=NOIR,gl=1.5,em=.8));continue
        V.append(box((X,Y,z),o['w']*fz,o['h']*fz,.05,o['n'],R=R,r=.03 if o['n'][:3]!='msg' else .42,tr=lin('#EFE9DD'),gl=.75,gr=.14,cb=(.016*sg,.014)))
        if o['trou'] is not None:
            p=np.array([X,Y])+R[:2,:2]@(rot(o['a'])[:2,:2].T@(o['trou']-o['c']));V.append(box((p[0],p[1],z+.05),1.16*fz,1.16*fz,.035,'oeillet',R=rot(0),r=.58*fz*.999,tr=lin('#b9b4aa'),gl=.5,gr=0.))
    if pres and FV[0]:V.append(box((CR_[0],CR_[1],.475),WR,HR,.02,'corde',mk='corde_h',r=0,tr=PAP,gl=.15,gr=0.))
FV=[False];_e=[None]
def scene(t):
    V=[];m=FORCE or monde(t)[0]
    if m=='T':
        a=1.15
        if t<FIN:T_(V,('fill',180*S5(ph(t,.95,1.1)),S5(ph(t,.95,1.0))),'dos1')
        else:
            u=1-S5(ph(t,FIN+5.35,1.2));T_(V,('fill',180*u,S5(cl(u*1.6))),'dos2')
    else:scS(t,V,CH.loc('S',CH.pos(t)))
    return V
def corde_loin(w):pass
_h=[None]
def dessus(t):
    """le fil passe devant le haut des feuilles deja posees"""
    k=tuple((n,round(S5(ph(t,OBJ[i]['t']+.46,.30)),3)) for n,(a,b,i,_) in enumerate(FR) if OBJ[i]['t']+.46<t)
    if k==_h[0]:return
    _h[0]=k;L_=np.zeros((2,65536),np.uint8)
    for n,p in k:      # le brin descend jusqu'a l'oeillet
        a,b,i,u=FR[n]
        if u>0:a=b-(b-a)*p
        else:b=a+(b-a)*p
        L_[0 if u>0 else 1][int(max(a,0)*60)+1:int(b*60)+2]=255
    ma('corde_h',np.maximum(L_[0][arP],L_[1][arM]));FV[0]=bool(k)
dessus(-1)
def prep(t):
    conv(t)
    w=CH.loc('S',CH.pos(t))[2]
    if monde(t)[0]=='S':
        if w>=25.5:corde_loin(w)
        dessus(t)
def dos():
    global FORCE
    FORCE='S'
    for n,t in(('dos1',2.0),('dos2',FIN+5)):
        corde_loin(WS);conv(t);dessus(t);H=1687;ca=lambda u:[CXS,CYS,WS,0,0,0];ZC[0]=.1;LK[:]=[.66,.50,.90,.93]
        def s(u):V=[];scS(t,V,[CXS,CYS,WS]);return V
        x=dev(image(s,ca,0.,1080,H,10),1,0);cv2.imwrite(D7+f'tf/{n}.png',x);dos_carte(n,x)
    FORCE=None
dos()
def vitesse(t):
    m,a,b=monde(t);lo=lambda u:CH.loc(m,CH.pos(min(max(u,a),b-1e-4)));p,q=lo(t-.25/F),lo(t+.25/F);w=(p[2]+q[2])/2;return math.hypot(p[0]-q[0],p[1]-q[1])/w*1080+abs(math.log(q[2]/p[2]))*700
def rendu(t,Wd,H,n=16,ob=.5):
    global FORCE
    if n==0:n=int(min(20,max(15 if any(o['t']-.02<=t<o['t']+.30 for o in OBJ) or any(2.1<t-o['t']<3.0 for o in CO) else 7,5.5+vitesse(t)/4.)))
    prep(t);m,a,b=monde(t);x=image(scene,cam,t,Wd,H,n,ob,it=4 if n>=12 else 3,bornes=(a,b-1e-4))
    for c,g_,d_ in((C1,'T','S'),(C2,'S','T')):
        if c-.12<t<c+.12:
            s=S5((t-c+.12)/.24);FORCE=g_ if t>=c else d_;corde_loin(max(26.,CH.loc('S',CH.pos(t))[2]));y=image(scene,cam,t,Wd,H,n,ob,it=4 if n>=12 else 3);FORCE=None;x=x*s+y*(1-s) if t>=c else y*s+x*(1-s)
    return x
if __name__=='__main__':
    A=sys.argv;print('passages',C1,C2,DUR,[round(o['t'],1) for o in OBJ],flush=True)
    if A[1]=='pl':
        a,b,n,c=float(A[2]),float(A[3]),int(A[4]),int(A[5]);o=[]
        for i in range(n):
            t=a+(b-a)*i/max(1,n-1);z=np.ascontiguousarray(dev(rendu(t,270,480,6),i,0));cv2.putText(z,f'{t:.2f}',(8,465),0,.8,(90,200,255),2);o.append(z)
        while len(o)%c:o.append(o[0]*0)
        cv2.imwrite(A[6],np.vstack([np.hstack(o[r:r+c]) for r in range(0,len(o),c)]),[1,88])
    elif A[1]=='im':
        Wd=int(A[2]);o=[]
        for t in A[4:]:z0=time.time();o.append(dev(rendu(float(t),Wd,Wd*16//9,int(A[3]))));print(t,round(time.time()-z0,1),flush=True)
        cv2.imwrite('e.jpg',np.hstack(o),[1,92])
