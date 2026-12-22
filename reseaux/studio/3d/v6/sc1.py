exec(open('sc7.py').read())
R=page(0,skip=('h1',));q=[i for i in INFO if i[0]=='h1'][0]
o=card('h1',6.4,6.4*489/313,6.4*22/313,.05,m_front('h1',1.9,1.),None,EDGEL)
def key(f):
    u=f/72;c=-math.cos(math.pi*u);s=math.sin(math.pi*u)
    o.location=(0,0,1.0+.08*s);o.rotation_euler=(math.radians(-1-3.4*c+2*s),math.radians(8*c),math.radians(1.6-.9*c));o.keyframe_insert('location',frame=f);o.keyframe_insert('rotation_euler',frame=f)
    PH.default_value=.10+.10*c;PH.keyframe_insert('default_value',frame=f)
for f in range(-1,75):key(f)
for f in [int(x) for x in sys.argv[1].split(',')]:
    a=time.time();render(f,f'e1/{f:04d}.exr');print('T1',f,time.time()-a,flush=True)
