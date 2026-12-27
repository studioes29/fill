# story Saisons : « Il suffit d'une idée. » les cartes tombent, de plus en plus grandes. « Le reste suit. »
exec(open('/home/claude/r4/sc6.py').read().split("if __name__=='__main__'")[0].split("# ---------- cartes animees")[0].split("for f in sorted(os.listdir(HD+'t')):")[0])
ID={};N=13
for i in range(N):st(f'd{i:02d}',cv2.imread(HD+f'dom/d{i:02d}.png'))
AS=489/313;RA=1.21;h=[.95*RA**i for i in range(N)];w=[a/AS for a in h];e=[.016*a+.012 for a in h];d=[.62*a for a in h[:-1]];d[0]=.72*h[0];d[-1]=.60*h[-2]
y0=np.concatenate([[0],np.cumsum(d)]);rg=np.random.default_rng(8);JX=rg.uniform(-1,1,N)*.035;JZ=rg.uniform(-1,1,N)*1.5;JX[0]=JZ[0]=JX[-1]=0;JZ[-1]=0
CREME=lin('#f3eee4')
# instants : premier basculement, puis un choc apres l'autre
T0=1.25;tau=[.62]+[.36]*3+[.34]*4+[.36,.38,.42];tau=tau[:N-2]+[.46];TC=[T0]+list(T0+np.cumsum(tau));TF=TC[-1]+.88;DUR=TF+2.5   # TC[i] : la carte i commence a tomber
def angles(t):
    th=np.zeros(N);j=max([i for i in range(N) if TC[i]<=t],default=-1)
    if j<0:
        th[0]=0;return th
    if j==N-1:
        u=cl((t-TC[j])/(TF-TC[j]));a=math.radians(90)*(.22*u+.78*u**2.6)
        if t>TF:a-=math.radians(3.2)*abs(math.sin(math.pi*(t-TF)/.17))*math.exp(-9*(t-TF))*(t-TF<.51)
        th[j]=a
    else:
        ac=math.asin(min(.999,(d[j]-e[j])/h[j]));u=(t-TC[j])/(TC[j+1]-TC[j]);k=.12 if j==0 else .42;th[j]=ac*(k*u+(1-k)*u**(2.4 if j==0 else 1.9))
    for i in range(j-1,-1,-1):th[i]=th[i+1]+math.asin((d[i]*math.cos(th[i+1])-e[i])/h[i])
    return th
def scene(t):
    V=[];th=angles(t)
    for i in range(N):
        a=th[i];R=rot(rz=JZ[i],rx=90-math.degrees(a));c=np.array([JX[i]*w[i],y0[i],0.])+R[:,1]*h[i]/2+R[:,2]*e[i]/2;c[2]-=e[i]/2   # pivot : arete arriere du bas
        V.append(box(tuple(c),w[i],h[i],e[i],f'd{i:02d}',None,R=R,r=w[i]*.055,tr=CREME if 0<i<N-1 else NOIR,gl=.8,gr=.12))
    return np.stack(V).astype(np.float32)
def videos(t):pass
TELE=-1
# camera : suit la vague, recule a la mesure des cartes, finit au-dessus de la derniere
def tete(t):return float(np.interp(t,TC+[TF],list(range(N))+[N-.4]))
def cam(t):
    k=tete(t);g=S5((t-T0-.2)/1.0);m=max(0,k);yy=float(np.interp(m,range(N),[y0[i]+.45*h[i] for i in range(N)]));ww=w[0]*RA**m;hh=h[0]*RA**m
    W_=ww*(1.56-.06*cl(t/T0)+.60*g);p=64-9*g;y=yy*g+(1-g)*0;z=hh*(.40*(1-g)+.30*g)
    f=S5((t-TC[-1]+.45)/1.45);W2=w[-1]*1.34
    y=y*(1-f)+(y0[-1]+h[-1]*.40)*f;z*=1-f;W_=math.exp(math.log(W_)*(1-f)+math.log(W2)*f)*(1-.025*cl((t-TF)/2.5))*(1+.20*math.sin(math.pi*cl((t-TC[-1]+.1)/1.0))**2);p=p*(1-f)+4*f
    y+=w[-1]*.012*ressort(t,TF,9,7.);global ZC;ZC=z;return [0.,y,W_,p,(-7+13*S5(t/TF))*(1-f),(-1.2+2.*cl(t/TF))*(1-f)]
FOC=1.62;S0=open('/home/claude/r3/sc2.py').read();exec(S0[S0.index("def camera("):S0.index("if __name__")])
_c=camera
def camera(q,W,H):c=_c(q,W,H);c[2]+=ZC;return c
def lum(q):
    x,y,w,p,l,r=q;li=np.zeros(28,np.float32);D=1.45;li[0:3]=(x-15,y-20,23);li[3:6]=(2.6,-1.9,0);li[6:9]=(.9,1.6,1.6);k=D*1.05;li[9:12]=np.array([1.00,.95,.875])*k;li[12:15]=np.array([.80,.88,1.0])*.50;li[15:18]=(x,y+.1*w,w*1.9);li[18]=.62;li[19]=0;li[20:22]=(1.5,-1.);li[22:25]=(x-.2*w+4,y+16+w*.4,7+w*.25);li[25]=1.0;return li
TAB=np.array(lin(os.environ.get('SOL','#F08A72')),np.float32)
if __name__=='__main__':
    A=sys.argv
    if A[1]=='pl':
        n,c=int(A[2]),int(A[3]);o=[];a,b=(float(A[5]),float(A[6])) if len(A)>5 else (0,DUR)
        for i in range(n):
            t=a+(b-a)*(i+.5)/n;im=np.ascontiguousarray(dev(rendu(t,270,480,6),i,0));cv2.putText(im,f'{t:.2f}',(6,470),0,.6,(255,255,255),2);o.append(im)
        while len(o)%c:o.append(o[0]*0)
        S=np.vstack([np.hstack(o[r:r+c]) for r in range(0,len(o),c)]);k=min(1,2000/S.shape[1]);cv2.imwrite(A[4],cv2.resize(S,None,fx=k,fy=k,interpolation=cv2.INTER_AREA));print(DUR,TF)
    elif A[1]=='im':
        cv2.imwrite('e.jpg',np.hstack([dev(rendu(float(x),1080,1920,12)) for x in A[2:]]),[1,92])
    else:
        exec(open('/home/claude/r4/film6.py').read().split("for i in range(655")[0].split("exec(",1)[1].split("\n",1)[1].replace("'h'","'s_saisons'"))
        for i in range(int(DUR*F)):
            p=f's_saisons/{i:04d}.jpg'
            if os.path.exists(p):continue
            t=(i+.5)/F;v=vit(t);n=int(min(32,max(11,11+v/6)));cv2.imwrite('/tmp/st2.jpg',dev(rendu(t,W,H,n),i),[1,97]);__import__('shutil').move('/tmp/st2.jpg',p)
