# story a la une : symbole, projets, trois reponses au dos des cartes, puis la table
exec(open('/home/claude/r4/sc6.py').read().split("if __name__=='__main__'")[0])
SRC6=open('/home/claude/r4/sc6.py').read()
STO={'photo':dict(raf=['pb0','pb7','pb6'],off=[('pr0','v_ph1'),('pb1','v_ph2'),('pb2','v_ph3')],fin='v_ph0',aut=['pr5','pb3','pr7','pr3','pr4','pr8','pr10','pr6','pr1','pr11','pr12'])}
ST=STO[os.environ.get('STORY','photo')];NS=os.environ.get('STORY','photo');LAV=NS=='fill'
# trois reponses : gauche, bas, droite ; les autres cartes autour
OF=[(-xs,1.6),(0,-yt),(xs,-1.6)];AU=[a for a in AN if a not in OF]
D0,DR,SL=.55,.43,2.35;TB=D0+.36;TO=TB+DR*len(ST['raf'])+.12;TR=TO+SL*3;DUR=TR+3.0
J2=np.random.default_rng(4).uniform(-1,1,(14,3));sy='sy_'+NS;NO=not LAV
def scene(t):
    V=[];n=len(ST['raf']);c=S5(ph(t,TR+.10,DF));zc=.05*n
    a=S5(ph(t,D0,DF))
    if a<1:carte(V,0,0,.02+math.sin(math.pi*a)*CX*.5,CX,CY,sy,ST['raf'][0],R=rot(ry=180*a),foil=.35,noir=NO)
    else:
        for j,f in enumerate(ST['raf']):
            tb=round((TB+DR*j)*F)/F+.17
            if j and t<tb-.17:continue
            u=ph(t,tb-.17,.17) if j else 1.;h=(1-u*u)*.5;la=j==n-1;rz=(J2[j,0]*1.6*(j>0)+(ressort(t,tb) if j else 0))*(1-c if la else 1)
            carte(V,(1-u)*.18*(1 if j%2 else -1),0,.02+.05*j+h+(math.sin(math.pi*c)*CX*.5 if la else 0),CX,CY,f,ST['fin'] if la else None,R=rot(rz,rx=5*(1-u),ry=180*c if la else 0),e=.045,noir=NO)
    for k,((x,y),(f,v)) in enumerate(zip(OF,ST['off'])):
        a=S5(ph(t,TO+SL*k+.50,DF));carte(V,x,y,.02+math.sin(math.pi*a)*SX*.5,SX,SY,f,v,R=rot(J2[5+k,0]*1.3,ry=180*a),noir=NO)
    for j,(x,y) in enumerate(AU):
        a=S5(ph(t,TR+.05+.030*math.hypot(x,y),DF));carte(V,x,y,.02+math.sin(math.pi*a)*SX*.5,SX,SY,ST['aut'][j],sy,R=rot(J2[j,1]*2.1,ry=180*(1-a)),noir=NO)
    return np.stack(V).astype(np.float32)
def videos(t):pass
Kc=[(0,(0,0,9.0,8,-5,-1.6)),(D0+.05,(0,0,8.55,6,-3,-1.)),(TO-.12,(.05,0,8.15,2,1,.5))]
for k,(x,y) in enumerate(OF):
    s=(1,-1,1)[k];Kc+=[(TO+SL*k+.46,(x,y,5.75,7,-5*s,-1.*s)),(TO+SL*(k+1)-.10,(x,y,5.3,2,2*s,.5*s))]
Kc+=[(TR+.80,(0,.1,18.4,8,3,0)),(DUR,(0,0,17.5,2,-2,0))]
exec(SRC6[SRC6.index("def cam(t):"):SRC6.index("FOC=1.62")])
if __name__=='__main__':
    A=sys.argv
    if A[1]=='pl':
        n,c=int(A[2]),int(A[3]);o=[]
        for i in range(n):
            t=DUR*(i+.5)/n;im=np.ascontiguousarray(dev(rendu(t,270,480,6),i,0));cv2.putText(im,f'{t:.2f}',(6,470),0,.6,(0,0,255),2);o.append(im)
        while len(o)%c:o.append(o[0]*0)
        S=np.vstack([np.hstack(o[r:r+c]) for r in range(0,len(o),c)]);k=min(1,2000/S.shape[1]);cv2.imwrite(A[4],cv2.resize(S,None,fx=k,fy=k,interpolation=cv2.INTER_AREA));print(DUR,TO,TR)
    elif A[1]=='im':
        cv2.imwrite('e.jpg',np.hstack([dev(rendu(float(x),1080,1920,12)) for x in A[2:]]),[1,92])
    else:
        exec(open('/home/claude/r4/film6.py').read().split("for i in range(655")[0].split("exec(",1)[1].split("\n",1)[1].replace("'h'","'s_"+NS+"'"))
        for i in range(int(DUR*F)):
            p=f's_{NS}/{i:04d}.jpg'
            if os.path.exists(p):continue
            t=(i+.5)/F;v=vit(t);n=int(min(32,max(11,11+v/6)));cv2.imwrite('/tmp/st.jpg',dev(rendu(t,W,H,n),i),[1,97]);__import__('shutil').move('/tmp/st.jpg',p)
