import sys,importlib
M=sys.argv[1];A=[float(v) for v in sys.argv[2:]];sys.argv=['x','r'];m=importlib.import_module(M);globals().update({k:v for k,v in vars(m).items() if not k.startswith('__')})
o=[]
for a in A:
    L=[]
    for i in range(10):
        t=(round(a*30)+i*2)/30;L.append(dev(rendu(t,200,356,10),i,0))
    o.append(np.hstack(L))
cv2.imwrite('a_%s.jpg'%M,np.vstack(o))
