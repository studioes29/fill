exec(open('sc7.py').read())
T=.030
sc.render.resolution_y=1920;cam.lens=24*D/19.2;cam.dof.aperture_fstop=.42*cam.lens/50
XT=['c2','a2','s1','a1','k1','a5','s2','a7','o1','a6']
_q=np.random.default_rng(11)
RC=[divmod(i,5) for i in range(20)]+[(-1,c) for c in range(5)]+[(4,c) for c in range(5)]
for r,c in RC[20:]: LO.append((62+c*229+_q.uniform(-9,9)+(5 if r%2 else -5),158+r*340+_q.uniform(-10,10)+(16 if c%2 else -14),_q.uniform(1.8,5)*(1 if (r+c)%2 else -1)))
JIT=np.vstack([JIT,np.random.default_rng(31).uniform(-1,1,(10,6))])
sm=lambda x:x*x*x*(x*(6*x-15)+10);cl=lambda x:min(1.,max(0.,x))
OB=[]
for i in range(30):
    nm=f'r{i+1}' if i<20 else XT[i-20]
    o=card(nm,CW,CH,CW*22/313,T,m_front(nm),RC[i]);o.rotation_mode='QUATERNION';OB.append(o)
from mathutils import Quaternion
T0,DUR=.85,1.05;LAST=T0+4*.17+3*.075+DUR
def pose(i,t):
    r,c=RC[i];d=T0+c*.17+min(r,3.4)*.075+JIT[i,0]*.05;q=(t-d)/DUR;p=cl(q);x,y,a=LO[i];X0,Y0=PXY(x,y);X1,Y1=(c+.5)*CW-5.4,6.75-(r+.5)*CH
    # retournement : depart souple, chute, petit rebond
    e=p**1.9*(1.9-.9*p) if p<1 else 1.;e=sm(p)*.45+e*.55
    phi=math.pi*e
    if q>1: k=(q-1)*DUR;phi=math.pi-math.radians(5.5)*abs(math.sin(k*19))*math.exp(-k*11)
    m=sm(cl(q/.96));s=LS+(.9965-LS)*m
    lk=sm(cl((t-LAST-.05)/.5));s+=.0035*lk
    hop=math.sin(math.pi*cl(p))**1.3*(.62+.25*JIT[i,1])
    ax=math.radians(16*JIT[i,2]+10)*math.sin(phi)
    z=T/2+.014+CW/2*s*abs(math.sin(phi))+CH/2*s*abs(math.sin(ax))*abs(math.sin(phi))*.7+hop*.8
    z+= (.0 if q<=0 else 0)
    A=-math.radians(a)*(1-m)+math.radians(JIT[i,3]*2.2)*math.sin(math.pi*m)
    X=X0+(X1-X0)*m+math.sin(math.pi*m)*.12*JIT[i,4];Y=Y0+(Y1-Y0)*m+math.sin(math.pi*m)*.10*JIT[i,5]
    Q=Quaternion((math.sin(ax),math.cos(ax),0),phi)@Quaternion((0,0,1),A)
    if q>1: # calage final : infime devers, garde les reflets vivants
        Q=Quaternion((1,0,0),math.radians(.10*JIT[i,4]))@Quaternion((0,1,0),math.radians(.12*JIT[i,5]))@Q
    # flexion
    v=math.sin(math.pi*cl(p));bx=.22*(1-m)+1.5*math.sin(2*math.pi*cl(p))*v-.05*m;by=.12*(1-m)+.9*JIT[i,1]*v;tw=.18*JIT[i,2]*(1-m)+1.2*JIT[i,3]*v
    if q>1:k=(q-1)*DUR;bx+=.5*math.sin(k*30)*math.exp(-k*9)
    z+=.1*max(0,bx,by)*0+abs(bx)*.03*v
    return (X,Y,z),Q,s,bx,by,tw,lk
EX=[0]*30
def phase(t): return .07*t+.62*sm(cl((t-2.7)/3.0))
def keys(f0,f1):
    for f in range(f0-1,f1+2):
        t=f/FPS
        for i,o in enumerate(OB):
            L,Q,s,bx,by,tw,lk=pose(i,t);o.location=(L[0],L[1],L[2]+EX[i]*(1-sm(cl((t-T0)/1.6))))
            if f>f0-1 and Q.dot(o.rotation_quaternion)<0:Q=-Q
            o.rotation_quaternion=Q;o.scale=(s,s,1)
            for p in ('location','rotation_quaternion','scale'):o.keyframe_insert(p,frame=f)
            kb=o.data.shape_keys.key_blocks
            for k,v in (('bx',bx),('by',by),('tw',tw),('sq',lk)):kb[k].value=v;kb[k].keyframe_insert('value',frame=f)
        gz=sm(cl((t-T0-.35)/.5))
        for q,(o_,z_) in enumerate(GS):o_.location.z=z_*(1-gz)+(.007+.0*q)*gz;o_.keyframe_insert('location',frame=f)
        PH.default_value=phase(t);PH.keyframe_insert('default_value',frame=f)

Z={q[0]:q for q in INFO};GS=[]
for n in('g7','g8','h7'):
    q=Z[n];o=place(*q,7)
    if n!='h7':GS.append((o,q[6]))
for i in range(20): EX[i]=max(0,Z[f'r{i+1}'][6]-.034)
if __name__=='__main__':
    fs=[int(x) for x in sys.argv[1].split(',')];keys(min(fs),max(fs))
    if len(sys.argv)>2:
        sc.render.use_border=True;sc.render.use_crop_to_border=True;sc.render.border_min_x=0;sc.render.border_max_x=1
    for f in fs:
        a=time.time()
        if len(sys.argv)>2:
            for n,(y0,y1) in (('h',(0,320)),('b',(1600,1920))):
                sc.render.border_max_y=1-y0/1920;sc.render.border_min_y=1-y1/1920;render(f,f'es/{f:04d}{n}.exr')
        else: render(f,f'es/{f:04d}.exr')
        print('TS',f,time.time()-a,flush=True)
