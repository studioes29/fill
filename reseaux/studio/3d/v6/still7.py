import sys;exec(open('sc7.py').read())
p=int(sys.argv[1]);R=page(p);sc.render.use_motion_blur=False;PH.default_value=float(os.environ.get('PHASE',.15))
a=time.time();render(1,f'p7/{p+1}.exr');print('T',p,time.time()-a,flush=True)
