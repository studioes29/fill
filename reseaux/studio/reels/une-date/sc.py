# Film « Une date » : le mur de cartes du réel 2026, au service d'un seul propos.
# Une date. Cinq visuels. Douze dates, soixante visuels. Qui les fait, chez vous ? On conçoit la saison, et chacune de ses dates.
import ctypes as C,numpy as np,cv2,math,sys,os,time
D0=os.path.dirname(os.path.abspath(__file__))+'/'
L=C.CDLL(D0+'r.so');fp=np.ctypeslib.ndpointer(np.float32,flags='C');L.start()
L.passe.argtypes=[C.c_int]*3+[fp]*4+[C.c_int,C.c_int,C.c_uint32]+[fp]*4;L.lisse.argtypes=[C.c_int,C.c_int,fp,fp,fp,C.c_int,C.c_float]
F=24;ID={};AR={}
def st(n,im):
    i=ID.setdefault(n,len(ID));AR[n]=im.shape[0]/im.shape[1];im=np.ascontiguousarray(im[...,::-1]);L.set_tex(i,im.shape[1],im.shape[0],im.ctypes.data_as(C.c_void_p));return i
for f in sorted(os.listdir(D0+'t')):
    if f.endswith('.png'):st(f[:-4],cv2.imread(D0+'t/'+f))
for f in sorted(os.listdir(D0+'a')):
    if f[:2] in('af','pu','st') and f.endswith('.jpg'):st(f[:-4],cv2.imread(D0+'a/'+f))
lin=lambda h:[((int(h[i:i+2],16)/255+.055)/1.055)**2.4 for i in(1,3,5)]
S0=open('/home/claude/photos/reseaux/studio/reel/table3/sc2.py').read()
exec(S0[S0.index("def rot("):S0.index("# ---------- plateau")])
# ---------- le mur
N=12;E=1                      # douze dates ; la nôtre est la quatrième (Oust, le loup !)
AFF=['af1','af2','af3','af4','af5','af6','af7','af27','af9','af29','af30','af31'];PUB=['pu1','pu2','pu3','pu4','pu5','pu6']+[f'pu{i+20}' for i in range(6,12)];STO=['st1','st2','st3','st4','st5','st6']+[f'st{i+20}' for i in range(6,12)]
CX=6.4;AS=489/313;CY=CX*AS
# une date = un bloc : bannière en haut, affiche, publication et écran, puis la carte noire (sa date) et la story
wa=4.2;ha=wa*AR['af4'];wp=3.1;hp=wp*AR['pu4'];G=.42;BW=wa+G+wp;wb=BW;hb=wb*AR['ba3'];we=wp;he=we*AR['ec3'];ws=wp;hs=ws*AR['st4'];wc=BW-ws-G;hc=hs;BH=hb+G+ha+G+hs
def pos():
    y=BH/2;P={};w5=hs/AS;P['da']=(-BW/2+wa/2,y-hs/2,w5,hs);P['st']=(BW/2-ws/2,y-hs/2,ws,hs);y-=hs+G
    P['af']=(-BW/2+wa/2,y-ha/2,wa,ha);P['pu']=(BW/2-wp/2,y-hp/2,wp,hp);P['ec']=(BW/2-we/2,y-ha+he/2,we,he);y-=ha+G;P['ba']=(0,y-hb/2,wb,hb);return P
PO=pos();PX,PY=BW+1.5,BH+1.5
LOI=[(c,r) for r in range(3) for c in range(4)];IC=[LOI.index((1,1))]  # la date du film est au milieu du mur
ordre=[0,1,2,4,5,3,6,7,8,9,10,11];XY={}
for k,(c,r) in enumerate(LOI):XY[ordre[k]]=((c-1.5)*PX,-(r-1)*PY)
ox,oy=XY[3]
for k in XY:XY[k]=(XY[k][0]-ox,XY[k][1]-oy)
rg=np.random.default_rng(4);JR=rg.uniform(-1,1,(12,8))
def T(s):return s
# ---------- le temps (s)
t1=1.15;t2=2.7;t3=4.55;t4=6.75;t45=9.15;t5=11.35;t6=13.6;DUR=16.6
DF=.52
def carte(V,x,y,z,w,h,f,v=None,R=None,noir=True,gl=1.,r=None,e=.05,**k):V.append(box((x,y,z),w,h,e,f,v,R=R,r=w*.066 if r is None else r,tr=NOIR if noir else BL,gl=gl,gr=.16,**k))
def papier(V,x,y,w,h,f,a,rz,v='dos'):   # a : 0 face cachée, 1 visible
    z=.02+math.sin(math.pi*a)*w*.5;carte(V,x,y,z,w,h,f,v,R=rot(rz,ry=180*(1-a)),noir=False,r=.05,e=.03,gl=.8)
st('dos',np.full((64,64,3),(27,25,31)[::-1],np.uint8))
def date(i,V,ap,dep):
    """ap(j) : ouverture du j-ième visuel"""
    X,Y=XY[i];K=dict(ba=f'ba{i}',af=AFF[i],pu=PUB[i],ec=f'ec{i}',st=STO[i])
    for j,n in enumerate(('af','pu','st','ba','ec')):
        x,y,w,h=PO[n];papier(V,X+x,Y+y,w,h,K[n],ap(j),JR[i,j]*.9)
    x,y,w,h=PO['da'];a=ap(5);carte(V,X+x,Y+y,.02+math.sin(math.pi*a)*w*.5,w,h,f'da{i}','dos',R=rot(JR[i,6]*1.2,ry=180*(1-a)))
CC=(XY[3][0]+PO['af'][0],XY[3][1]+PO['af'][1])
# la grande carte du studio flotte au-dessus du mur, au bout du trajet
FX,FY=(1.5*PX-PX*2-0,0)
MIL=((max(x for x,_ in XY.values())+min(x for x,_ in XY.values()))/2,(max(y for _,y in XY.values())+min(y for _,y in XY.values()))/2)
Z60=4.2
def scene(t):
    V=[]
    # 1. la carte « Une date. » se retourne : c'est l'affiche
    a=S5(ph(t,t1,.62));x,y=CC;w=wa;h=ha
    if a<1:
        ww=wa*1.0;hh=ww*AS;k=S5(ph(t,t1+.1,.5));h1=hh+(ha-hh)*k
        carte(V,x,y,.02+math.sin(math.pi*a)*ww*.5,ww,h1,'ouv','af4',R=rot(ry=180*a),r=ww*.066*(1-k)+.05*k)
    # 2. autour, les quatre autres
    X,Y=XY[3];nm=dict(pu='pu4',st='st4',ba='ba3',ec='ec3')
    for j,n in enumerate(('af','pu','ec','ba','st')):
        px,py,pw,ph_=PO[n]
        if n=='af':
            if a>=1:papier(V,X+px,Y+py,pw,ph_,'af4',1,0)
            continue
        q=S5(ph(t,t2+.30*(j-1),DF));papier(V,X+px,Y+py,pw,ph_,nm[n],q,JR[3,j]*.7*(q if t<t3 else 1))
    # 3. la carte « 5 » prend sa place dans la grille ; au recul, elle dit la date
    x,y,w,h=PO['da'];a=S5(ph(t,t3-.12,.6));q=S5(ph(t,t4+.12,.6))
    if q>0:carte(V,X+x,Y+y,.02+math.sin(math.pi*q)*w*.5,w,h,'da3','n5',R=rot(JR[3,6]*1.2,ry=180*(1-q)))
    else:carte(V,X+x,Y+y,.02+math.sin(math.pi*a)*w*.5,w,h,'n5','dos',R=rot(JR[3,6]*1.2+ressort(t,t3+.5)*.8,ry=180*(1-a)))
    # 4. les onze autres dates se découvrent en onde
    for i in range(12):
        if i==3:continue
        X2,Y2=XY[i];d=math.hypot(X2,Y2*.8);tb=t4+.05+d*.030
        date(i,V,lambda j:S5(ph(t,tb+.07*j,.50)),0)
    # 5. « 60 », puis la question, puis la réponse : une même carte, qui se retourne
    if t>t45-.55:
        u=S5(ph(t,t45-.55,.85));sz=17.5
        r1=S5(ph(t,t5,.62));r2=S5(ph(t,t6,.62));an=180*(r1+r2);A=['n60','qui','fin'];k=0 if r1<.5 else 1 if r2<.5 else 2
        rec,ver=('n60','qui') if r2<=0 else ('fin','qui')
        base=.5+(1-u)*66+(math.sin(math.pi*r1)+math.sin(math.pi*r2))*sz*.5
        if u>0:carte(V,MIL[0],MIL[1]+.6,base,sz,sz*AS,rec,ver,R=rot(-1.5+ressort(t,t45+.28,7,3)*.6+1.5*r1,ry=an,rx=7*(1-u)),e=.18)
    return np.stack(V).astype(np.float32)
# ---------- caméra
BM=min(BW*1.17,BH*1.10*9/16)
BM=max(BW*1.13,BH*1.08*9/16)
Kc=[(0,(CC[0],CC[1],5.15,5,-3,-.6)),(t1+.05,(CC[0],CC[1],4.95,2,0,0)),(t1+.95,(CC[0],CC[1],5.5,3,3,.6)),(t2-.1,(CC[0],CC[1],5.35,2,2,.3)),
    (t2+1.25,(0,-.75,BM*1.07,6,-3,-.4)),(t4-.25,(0,-.75,BM*1.03,3,2,.2)),(t4+1.45,(MIL[0],MIL[1]-.6,37.4,6,-3,0)),(t45+.3,(MIL[0],MIL[1]-.6,36.4,4,0,0)),(t5-.05,(MIL[0],MIL[1]-.3,35.6,3,1,0)),(t5+.75,(MIL[0],MIL[1],22.8,3,2,0)),(t6,(MIL[0],MIL[1],22.1,2,0,0)),(t6+.8,(MIL[0],MIL[1],21.8,0,0,0)),(DUR,(MIL[0],MIL[1],21.2,0,0,0))]
def cam(t):
    i=max(j for j in range(len(Kc)) if Kc[j][0]<=max(t,0));i=min(i,len(Kc)-2);a,b=Kc[i],Kc[i+1];x=cl((t-a[0])/(b[0]-a[0]));A,Bb=a[1],b[1];d=math.hypot(A[0]-Bb[0],A[1]-Bb[1]);rp=max(A[2],Bb[2])/min(A[2],Bb[2]);lent=rp<1.12 and d<1
    e=.5*x+.5*(x*x*(3-2*x)) if lent else S5(x);w=math.exp(math.log(A[2])*(1-e)+math.log(Bb[2])*e)
    g=(w-A[2])/(Bb[2]-A[2]) if rp>1.5 else e
    q=[A[j]+(Bb[j]-A[j])*(g if j<2 else e) for j in range(6)];q[2]=w;return q
FOC=1.62
def videos(t):pass
exec(S0[S0.index("def camera("):S0.index("if __name__")])
def lum(q):
    x,y,w,p,l,r=q;w=max(w,6.2);k=cl((w-8)/17);ex,ey=-13-3*k,17+3*k
    li=np.zeros(28,np.float32);li[0:3]=(x+ex,y+ey,20+8*k);li[3:6]=(2.6,1.9,0);li[6:9]=(-.9,1.6,1.6);li[9:12]=np.array([1.00,.95,.875])*1.58*(1+.75*k);li[12:15]=np.array([.80,.88,1.0])*.30;li[15:18]=(x-.08*w,y+.16*w,w*1.15);li[18]=.55+.2*k;li[19]=.42;li[20:22]=(1.5,-1.);li[22:25]=(x-.2*w+4,y+16+w*.4,7+w*.25);li[25]=1.3-.6*k;return li
def vit(t,W=1080,H=1920):
    a,b=[camera(cam(max(0,min(t+d,DUR))),W,H) for d in(-.25/F,.25/F)];m=0;q=cam(max(0,min(t,DUR)))
    for sx,sy in((-.5,-.8),(.5,-.8),(-.5,.8),(.5,.8),(0,0)):
        p=np.array([q[0]+sx*q[2],q[1]+sy*q[2],0]);r=[]
        for c in(a,b):v=p-c[:3];z=v@c[9:12];r.append(np.array([v@c[3:6],v@c[6:9]])/z*c[12])
        m=max(m,np.linalg.norm(r[0]-r[1]))
    A,Bb=scene(t-.25/F),scene(t+.25/F)
    if len(A)==len(Bb):
        k=lambda S:np.concatenate([S[:,9:12]+a*S[:,12:13]*S[:,0:3]+b*S[:,13:14]*S[:,3:6] for a,b in((1,1),(-1,1),(1,-1))])
        P0=k(Bb);d=np.linalg.norm(k(A)-P0,axis=1);vu=(abs(P0[:,0]-q[0])<q[2]*.65)&(abs(P0[:,1]-q[1])<q[2]*1.1)
        if vu.any():m=max(m,d[vu].max()*W/q[2])
    return m
if __name__=='__main__':
    A=sys.argv
    if A[1]=='pl':
        n,c=int(A[2]),int(A[3]);a,b=(float(A[5]),float(A[6])) if len(A)>5 else (0,DUR);o=[]
        for i in range(n):
            m=a+(b-a)*(i+.5)/n;im=np.ascontiguousarray(dev(rendu(m,270,480,6),i,0));cv2.putText(im,f'{m:.2f}',(6,470),0,.6,(0,0,255),2);o.append(im)
        while len(o)%c:o.append(o[0]*0)
        S=np.vstack([np.hstack(o[r:r+c]) for r in range(0,len(o),c)]);k=min(1,2000/S.shape[1]);cv2.imwrite(A[4],cv2.resize(S,None,fx=k,fy=k,interpolation=cv2.INTER_AREA))
    elif A[1]=='im':
        o=[]
        for q_ in A[2:]:a=time.time();o.append(dev(rendu(float(q_),1080,1920,14)));print(q_,round(time.time()-a,1),flush=True)
        cv2.imwrite('e.jpg',np.hstack(o),[1,92])
    else:
        W,H=1080,1920;d=A[2];os.makedirs(d,exist_ok=True);NF=int(DUR*F);p0,pas=int(A[3]) if len(A)>3 else 0,int(A[4]) if len(A)>4 else 1
        for i in range(p0,NF,pas):
            p=f'{d}/{i:04d}.jpg'
            if os.path.exists(p):continue
            t=(i+.5)/F;v=vit(t);n=int(min(32,max(11,11+v/6)));im=dev(rendu(t,W,H,n),i);tmp=f'{d}/tmp{p0}.jpg';cv2.imwrite(tmp,im,[1,97]);os.rename(tmp,p)
            if i%20<pas:print(i,NF,n,round(v),time.strftime('%H:%M:%S'),flush=True)
