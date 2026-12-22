import sys;exec(open('sc7.py').read())
p=int(sys.argv[1]);R=page(p);sc.render.use_motion_blur=False;sc.render.resolution_x=1108;PH.default_value=float(os.environ.get('PHASE',.15))
a=time.time();render(1,f'p8/{p+1}.exr');print('T',p,time.time()-a,flush=True)
