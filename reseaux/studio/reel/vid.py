import cv2,numpy as np,subprocess
B='/home/claude/repos/fill/assets/reseaux/studio/2026-12-30-studio-bilan-2026/'; W,H,F=1080,1920,24
def vid(p):
    c=cv2.VideoCapture(B+p); o=[]
    while True:
        ok,f=c.read()
        if not ok: return o
        o.append(f)
I=lambda p:[cv2.imread(B+p)]
# image(s), debut, cx (centre horizontal dans la source), decalage vertical (px sortie), vitesse, premiere image
C=[(vid('p01.mp4'),0,540,-70,1.,0),(I('p02.jpg'),2,535,40,0,0),(I('p04c.jpg'),4,555,0,0,0),(vid('p03c.mp4'),6,540,0,2.6,6),(vid('p05c.mp4'),10,540,0,2.2,4),(I('p07b.jpg'),14,510,-100,0,0),(I('p06c.jpg'),16,540,-70,0,0),(vid('p08c.mp4'),18,540,0,1.,24)]
NOIR=tuple(int(q) for q in np.median(C[7][0][-1][2:14,60:1020].reshape(-1,3),0))
ez=lambda x:x*x*(3-2*x); cl=lambda x:min(1.,max(0.,x)); FULL=H/1350
def vue(k,t):
    im,t0,cx,dy,v,a=C[k]; u=t-t0; d=(C[k+1][1] if k<7 else 24)-t0
    if v: q=a+max(0,u)*F*v; i=int(q); f=im[min(i,len(im)-1)]
    else: f=im[0]
    s=FULL*(1+.045*cl(u/d)); y=H/2+dy*(s/FULL)
    if k==7:
        z=ez(cl((u-1.88)/.5)); s=FULL+(1.0-FULL)*z; s*=1+.018*ez(cl((u-2.1)/3.6)); y=H/2-60*z
    if dy>0: pass
    M=np.float32([[s,0,W/2-cx*s],[0,s,y-675*s]])
    if k==7:
        g=cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_CUBIC if s>=1 else cv2.INTER_AREA,borderMode=cv2.BORDER_CONSTANT,borderValue=NOIR)
        h=int(round(y-675*s)),int(round(y+675*s))
        for e,sg in((h[0],1),(h[1],-1)):   # raccord : la carte noire se fond dans l'aplat
            if 0<e<H:
                for q in range(26):
                    r=e+sg*q; w=q/26; g[r]=(g[r]*w+np.array(NOIR)*(1-w)).astype(np.uint8)
        return g
    return cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101)
DIR=[(0,1),(1,0),(0,1),(-1,0),(0,1),(1,0),(0,1)]; TR=.25
def image(t):
    k=max(i for i in range(8) if C[i][1]<=t+1e-6)
    a=vue(k,t)
    if k<7 and t>C[k+1][1]-TR+1e-6:
        n=vue(k+1,C[k+1][1]); dx,dy=DIR[k]; acc=None; m=12
        L=[]
        for j in range(m):
            p=cl((t+(j-m+1)/m/F*.8-(C[k+1][1]-TR))/TR); e=1-(1-p)**3
            ox,oy=int(round(dx*W*(1-e))),int(round(dy*H*(1-e))); g=cv2.warpAffine(a,np.float32([[1,0,-dx*W*.12*e],[0,1,-dy*H*.12*e]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
            if abs(ox)<W and abs(oy)<H:
                x0,x1=max(0,ox),min(W,W+ox); y0,y1=max(0,oy),min(H,H+oy); g[y0:y1,x0:x1]=n[y0-oy:y1-oy,x0-ox:x1-ox]
            L.append(g)
        r=np.zeros((H,W,3),np.uint16)
        for g in L: r=cv2.add(r,g,dtype=cv2.CV_16U)
        a=(r//m).astype(np.uint8)
    return a
if __name__=='__main__':
    import sys
    if len(sys.argv)>1:
        T=[float(x) for x in sys.argv[1].split(',')]; cv2.imwrite('pl.jpg',np.hstack([cv2.resize(image(t),(270,480),interpolation=cv2.INTER_AREA) for t in T]))
    else:
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(F),'-i','-','-i','mus.wav','-map','0:v','-map','1:a','-vf','format=yuv420p','-c:v','libx264','-preset','medium','-crf','18','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest','reel-bilan-2026-essai.mp4'],stdin=subprocess.PIPE)
        for i in range(24*F): p.stdin.write(image(i/F).tobytes())
        p.stdin.close(); p.wait()
