import sys;A=sys.argv[1:];exec(open('/home/claude/r3/sc.py').read().split("if __name__")[0])
W,H=270,480;a,b,n,c=float(A[0]),float(A[1]),int(A[2]),int(A[3]);o=[]
for i in range(n):
    m=a+(b-a)*i/n;im=np.ascontiguousarray(dev(rendu(m*BAR,W,H,6),i,0));cv2.putText(im,f'{m:.2f}',(6,470),0,.6,(0,0,255),2);o.append(im)
while len(o)%c:o.append(o[0]*0)
S=np.vstack([np.hstack(o[r:r+c]) for r in range(0,len(o),c)]);k=min(1,2000/S.shape[1]);cv2.imwrite(A[4],cv2.resize(S,None,fx=k,fy=k,interpolation=cv2.INTER_AREA))
