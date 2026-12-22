from fin7 import *
import fin7
cal=lambda x:x
def src(p):
    if p in(1,8): return cv2.imread('v1/0000.jpg' if p==1 else 'v8/0000.jpg')
    return tone(rd(f'p8/{p}.exr') if p not in(3,5) else rd(f'p8/{p}n.exr')+0*1,p) if p not in (3,5) else tone(rd(f'p8/{p}n.exr'),p)
I={p:src(p) for p in range(1,9)}
def joint(a,b):
    # colonnes de a a gauche du bord comparees a b, decalage en pixels
    A=I[a].astype(np.float32);B=I[b].astype(np.float32);oa=14 if a>1 else 0;ob=14 if b<8 else 0;best=(1e9,0)
    ov=oa+ob
    for d in np.arange(0,ov+.01,1.):   # d : pixels perdus au total
        # x monde : a couvre jusqu'a 1080+oa ; b commence a -ob ; le contenu de b est pousse de d
        n=int(ov-d)
        if n<4: break
        x=A[:,A.shape[1]-n:];y=B[:,:n];g=np.abs(x-y).max(2);w=(x.std(0).mean()+1)
        m=np.minimum(g,60).mean();
        if m<best[0]:best=(m,d)
    return best
J={}
for a in range(1,8): J[a]=joint(a,a+1);print(a,a+1,J[a])
D={p:[0.,0.] for p in range(1,9)}
for a in range(1,8):
    d=J[a][1]
    if a==1: D[2][0]=d
    elif a==7: D[7][1]=9.
    else: D[a][1]=d/2;D[a+1][0]=d/2
X=np.arange(1080,dtype=np.float32);sm=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
def rec(im,p):
    dl,dr=D[p];xs=14+X-dl*sm(1-X/190)+dr*sm((X-889)/190);h=im.shape[0]
    return cv2.remap(im,np.tile(xs[None].astype(np.float32),(h,1)),np.tile(np.arange(h,dtype=np.float32)[:,None],(1,1080)),cv2.INTER_CUBIC)
if __name__=='__main__':
    R={1:cv2.imread('v1/0036.jpg'),8:cv2.imread('v8/0150.jpg')}
    for p in (2,4,6,7): R[p]=rec(I[p],p)
    for p,w,z,N in ((3,640,.507,288),(5,600,.473,240)):
        S=rd(f'p8/{p}n.exr');L=np.maximum(rd(f'p8/{p}b.exr')-S,0);s=27/(27-z);H=w*489/313;q=None
        for i in range(N):
            c=cv2.imread(f'k{p}/{i:04d}.jpg').astype(np.float32)/255;c=np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4).astype(np.float32);q=w*s/c.shape[1]
            c=cv2.warpAffine(cv2.GaussianBlur(c,(0,0),.5),np.float32([[q,0,554-w*s/2],[0,q,675-H*s/2]]),(1108,1350),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
            o=rec(tone(S+L*c,p),p);cv2.imwrite(f'v{p}/{i:04d}.jpg',o,[1,95])
            if i==0:R[p]=o
        enc(f'v{p}',f'out/n{p}.mp4')
    for p in range(1,9): cv2.imwrite(f'out/n{p}.jpg',R[p],[1,94]);cv2.imwrite(f'out/vig/{p}.jpg',cv2.resize(R[p],(432,540),interpolation=cv2.INTER_AREA),[1,88])
    n=[I[1]]+[R[p] for p in range(2,8)]+[I[8]];s=[np.hstack([a[:,-150:],b[:,:150]])[300:1000] for a,b in zip(n,n[1:])]
    cv2.imwrite('/tmp/b.jpg',np.hstack(sum([[x,np.zeros((700,12,3),np.uint8)] for x in s],[])))
    l=np.hstack([cv2.imread(f'v8/{k:04d}.jpg') for k in (0,32,40,46,54,62,84,150)]);r=np.hstack([R[p] for p in range(1,8)]+[I[8]])
    cv2.imwrite('bilan-2026-final.jpg',cv2.resize(np.vstack([r,np.full((60,r.shape[1],3),255,np.uint8),l]),None,fx=.42,fy=.42,interpolation=cv2.INTER_AREA),[1,90])
