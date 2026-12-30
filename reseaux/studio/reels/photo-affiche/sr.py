# Agrandit x4 un morceau de photo (Real-ESRGAN, modele dans /tmp/sr) : python3 sr.py photo x0 y0 x1 y1 sortie.png
import torch,torch.nn as nn,torch.nn.functional as F,cv2,numpy as np,sys
class RDB(nn.Module):
    def __init__(s,n=64,g=32):
        super().__init__();s.conv1=nn.Conv2d(n,g,3,1,1);s.conv2=nn.Conv2d(n+g,g,3,1,1);s.conv3=nn.Conv2d(n+2*g,g,3,1,1);s.conv4=nn.Conv2d(n+3*g,g,3,1,1);s.conv5=nn.Conv2d(n+4*g,n,3,1,1)
    def forward(s,x):
        l=lambda y:F.leaky_relu(y,.2);a=l(s.conv1(x));b=l(s.conv2(torch.cat((x,a),1)));c=l(s.conv3(torch.cat((x,a,b),1)));d=l(s.conv4(torch.cat((x,a,b,c),1)));return s.conv5(torch.cat((x,a,b,c,d),1))*.2+x
class RR(nn.Module):
    def __init__(s):super().__init__();s.rdb1=RDB();s.rdb2=RDB();s.rdb3=RDB()
    def forward(s,x):return s.rdb3(s.rdb2(s.rdb1(x)))*.2+x
class Net(nn.Module):
    def __init__(s):
        super().__init__();c=lambda a,b:nn.Conv2d(a,b,3,1,1);s.conv_first=c(3,64);s.body=nn.Sequential(*[RR() for _ in range(23)]);s.conv_body=c(64,64);s.conv_up1=c(64,64);s.conv_up2=c(64,64);s.conv_hr=c(64,64);s.conv_last=c(64,3)
    def forward(s,x):
        l=lambda y:F.leaky_relu(y,.2);f=s.conv_first(x);f=f+s.conv_body(s.body(f));f=l(s.conv_up1(F.interpolate(f,scale_factor=2)));f=l(s.conv_up2(F.interpolate(f,scale_factor=2)));return s.conv_last(l(s.conv_hr(f)))
N=Net();N.load_state_dict(torch.load('/tmp/sr/RealESRGAN_x4plus.pth',weights_only=True)['params_ema']);N.eval()
f,x0,y0,x1,y1,o=sys.argv[1:];b=cv2.imread(f)[int(y0):int(y1),int(x0):int(x1)]
with torch.inference_mode():y=N(torch.from_numpy(b[...,::-1].astype(np.float32).transpose(2,0,1).copy()/255)[None])[0].clamp(0,1).numpy()
cv2.imwrite(o,(y.transpose(1,2,0)[...,::-1]*255).astype(np.uint8))
