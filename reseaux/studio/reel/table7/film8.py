import sys;sys.argv=['x'];exec(open('/home/claude/r4/sc6.py').read().split("if __name__=='__main__'")[0])
W,H=1080,1920;os.makedirs('k2',exist_ok=True);NF=int(DUR*F)
def vit(t):
    a,b=[camera(cam(max(0,min(t+d,DUR))),W,H) for d in(-.25/F,.25/F)];m=0
    q=cam(max(0,min(t,DUR)))
    for sx,sy in((-.5,-.8),(.5,-.8),(-.5,.8),(.5,.8),(0,0)):
        p=np.array([q[0]+sx*q[2],q[1]+sy*q[2],0]);r=[]
        for c in(a,b):
            v=p-c[:3];z=v@c[9:12];r.append(np.array([v@c[3:6],v@c[6:9]])/z*c[12])
        m=max(m,np.linalg.norm(r[0]-r[1]))
    A,Bb=scene(t-.25/F),scene(t+.25/F)
    if len(A)==len(Bb):
        k=lambda S:np.concatenate([S[:,9:12]+a*S[:,12:13]*S[:,0:3]+b*S[:,13:14]*S[:,3:6] for a,b in((1,1),(-1,1),(1,-1))])
        P0=k(Bb);d=np.linalg.norm(k(A)-P0,axis=1);vu=(abs(P0[:,0]-q[0])<q[2]*.65)&(abs(P0[:,1]-q[1])<q[2]*1.1)
        if vu.any():m=max(m,d[vu].max()*W/q[2])
    return m
for i in [*range(196,392),*range(0,110)]:
    p=f'k2/{i:04d}.jpg'
    if os.path.exists(p):continue
    t=(i+.5)/F;v=vit(t);n=int(min(32,max(11,11+v/6)));im=dev(rendu(t,W,H,n),i);cv2.imwrite('k2/tmp.jpg',im,[1,97]);os.rename('k2/tmp.jpg',p)
    if i%20==0:print(i,NF,n,round(v),time.strftime('%H:%M:%S'),flush=True)
