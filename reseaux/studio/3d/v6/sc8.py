exec(open('sc7.py').read())
T=.030
sm=lambda x:x*x*x*(x*(6*x-15)+10);cl=lambda x:min(1.,max(0.,x))
OB=[]
for i in range(20):
    o=card(f'r{i+1}',CW,CH,CW*22/313,T,m_front(f'r{i+1}'),divmod(i,5));o.rotation_mode='QUATERNION';OB.append(o)
from mathutils import Quaternion
T0,DUR=.85,1.05;LAST=T0+4*.17+3*.075+DUR
def pose(i,t):
    r,c=divmod(i,5);d=T0+c*.17+r*.075+JIT[i,0]*.05;q=(t-d)/DUR;p=cl(q);x,y,a=LO[i];X0,Y0=PXY(x,y);X1,Y1=(c+.5)*CW-5.4,6.75-(r+.5)*CH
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
EX=[0]*20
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
    for f in fs:
        a=time.time();render(f,f'e8/{f:04d}.exr');print('T8',f,time.time()-a,flush=True)
