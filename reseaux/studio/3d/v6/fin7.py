from post import *
import os,math,subprocess
os.makedirs('out',exist_ok=True);os.makedirs('out/vig',exist_ok=True)
def tone(im,seed):
    import post
    r=post.rd;post.rd=lambda p:im
    try:return dev(None,seed)
    finally:post.rd=r
def enc(d,o,crf=19): subprocess.run(f'ffmpeg -v error -y -r 24 -i {d}/%04d.jpg -c:v libx264 -crf {crf} -preset slow -pix_fmt yuv420p -movflags +faststart {o}',shell=True,check=True)
def comp(p,w,z,N,k):
    S=rd(f'p7/{p}n.exr');L=np.maximum(rd(f'p7/{p}b.exr')-S,0);s=27/(27-z);H=w*489/313;os.makedirs(f'v{p}',exist_ok=True)
    im=cv2.imread(f'k{k}/0000.jpg');ih,iw=im.shape[:2];q=w*s/iw;M=np.float32([[q,0,540-w*s/2],[0,q,675-H*s/2]])
    for i in range(N):
        c=cv2.imread(f'k{k}/{i:04d}.jpg').astype(np.float32)/255;c=np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4).astype(np.float32)
        c=cv2.warpAffine(cv2.GaussianBlur(c,(0,0),.5),M,(1080,1350),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        cv2.imwrite(f'v{p}/{i:04d}.jpg',tone(S+L*c,p),[1,95])
    enc(f'v{p}',f'out/n{p}.mp4')
def clair(im,k):
    """ombres de la table adoucies : seuls les pixels a la teinte du papier sont releves"""
    T=np.array([.62,.70,.755],np.float32) if TAB is None else TAB
    r=im/T;l=r.mean(2);c=np.abs(r-l[...,None]).max(2)/np.maximum(l,.02)
    m=np.clip(1-(c-.05)/.09,0,1)*np.clip((l-.26)/.14,0,1)*np.clip((1.02-l)/.06,0,1);m=cv2.GaussianBlur(m,(0,0),2.5)
    g=np.power(np.clip(l,.05,1),-k*m);return im*g[...,None]
TAB=np.array([.712,.79,.838],np.float32)
def table():
    global TAB
    a=rd('e8/0000.exr');TAB=np.median(a[330:350,170:190].reshape(-1,3),0);return TAB
