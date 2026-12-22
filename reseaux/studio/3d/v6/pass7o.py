import sys;exec(open("sc7.py").read())
p=int(sys.argv[1])
sc.render.resolution_x=1108;sc.render.use_motion_blur=False;sc.render.resolution_x=1108;PH.default_value=.15;h=f'h{p+1}'
for s in 'nb':
    q=[i for i in INFO if i[0]==h][0]
    if s=='n':R=page(p,skip=(h,));o=place(h+s,*q[1:],p)
    else:o.data.materials[0]=m_front(h+s)
    render(1,f'p8/{p+1}{s}.exr');print('TP',p,s,flush=True)
