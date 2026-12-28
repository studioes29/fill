import numpy as np,cv2
n=768;Y,X=np.mgrid[0:n,0:n];x=(X-n/2+.5)/(n/2);y=-(Y-n/2+.5)/(n/2);r=np.hypot(x,y);t=np.arctan2(y,x);ri=.60
u=np.clip((r-ri)/(1-ri),0,1)*2-1;ph=u*1.15;nx=np.sin(ph)*np.cos(t);ny=np.sin(ph)*np.sin(t);nz=np.cos(ph)
rx,ry,rz=2*nz*nx,2*nz*ny,2*nz*nz-1       # reflet de la piece : fenetre en haut a gauche, table claire, plafond sombre
sm=lambda a,b,v:np.clip((v-a)/(b-a),0,1)**2*(3-2*np.clip((v-a)/(b-a),0,1))
d=rx*-.60+ry*.62+rz*.50;w=sm(.80,.93,d)*(1-.75*sm(-.02,.02,.05-np.abs((rx+.60)*.7+(ry-.62)*.7-.02)));env=.20+.34*sm(-.2,.9,ry*.4-rx*.4+rz*.5)+.95*w+.16*sm(.2,-.7,ry)
rg=np.random.default_rng(1);br=cv2.GaussianBlur(rg.normal(size=(1,n)),(0,0),1.1)[0];env*=1+.05*br[(np.clip(r,0,1)*(n-1)).astype(int)]
c=env[...,None]*np.array([.80,.86,.90]);h=sm(ri-.012,ri+.004,r);trou=np.zeros((n,n,3))+np.array([.030,.034,.040])+.05*(sm(.2,-.55,x*-.6+y*.6))[...,None]*sm(.2,.6,r)[...,None];c=trou*(1-h[...,None])+c*h[...,None];c*=(1-.35*sm(.90,1.,r))[...,None]
c=np.clip(c,0,1);cv2.imwrite('tf/oeillet.png',(np.where(c<.0031308,12.92*c,1.055*c**(1/2.4)-.055)*255).astype(np.uint8))
