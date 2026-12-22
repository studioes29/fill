exec(open('lib7.py').read())
sc.render.resolution_y=1920;cam.lens=24*D/19.2;cam.dof.aperture_fstop=.42*cam.lens/50;sc.render.use_motion_blur=False
k=sys.argv[1];PH.default_value=float(os.environ.get('PHV',.1));R=489/313
def pose(n,x,y,w,a,z=.05,t=.034,edge=None,tx=0,ty=0):
    w/=U;o=card(n,w,w*R,w*22/313,t,m_front(n,1.9,1.) if n[0]=='h' else m_front(n),None,edge or EDGE);o.location=((x-540)/U,-(y-960)/U,z);o.rotation_euler=(math.radians(tx),math.radians(ty),-math.radians(a))
    q=np.random.default_rng(sum(map(ord,n))).uniform(-1,1,2);kb=o.data.shape_keys.key_blocks;kb['bx'].value=.10+.08*q[0];kb['tw'].value=.10*q[1]
S={
'photo1':[('q13',60,250,430,-7),('q14',1010,180,430,6),('q15',70,1690,430,5),('q16',1030,1720,430,-6)],
'photo2':[(f'q{i+1}',168+c*372+(6 if r%2 else -6),120+r*566+(26 if c==1 else 0),338,(-1)**(r+c)*(2.2+((r*5+c*3)%4)*.7)) for i,(r,c) in enumerate((r,c) for r in range(4) for c in range(3))],
'photo3':[('u1',275,545,480,-4),('u4',815,650,480,3.5),('u3',285,1310,480,3),('u2',820,1420,480,-4)],
'photo4':[('w1',287,570,452,-3.5),('w2',798,640,452,3),('w3',330,1310,452,2)]}
for i,(n,x,y,w,a) in enumerate(S[k]): pose(n,x,y,w,a,.05)
if k=='photo1': pose('hs1',540,935,800,-2.5,1.0,.055,EDGEL,1.5,-3)
sc.render.filepath=f'/home/claude/profil/s_{k}.exr';bpy.ops.render.render(write_still=True)
