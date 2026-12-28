import cv2,numpy as np,glob
S='/home/claude/w/site/p/';A='/home/claude/repos/site/p/';O='/mnt/user-data/outputs/'
def cov(x,w,h):
    k=max(w/x.shape[1],h/x.shape[0]);x=cv2.resize(x,None,fx=k*1.0005,fy=k*1.0005,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC);X=int((x.shape[1]-w)*.5);Y=int((x.shape[0]-h)*.5);return x[Y:Y+h,X:X+w]
def hd(site,grand):     # meme cadrage que sur le site, en haute definition
    s=cv2.imread(S+site+'.jpg');g=cv2.imread(grand);q=cv2.resize(s,(206,275),interpolation=cv2.INTER_AREA);b=None
    for c in np.arange(.70,1.001,.01):          # largeur du cadre / largeur max possible
        W=min(g.shape[1],g.shape[0]*.75)*c;k=206/W;t=cv2.resize(g,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
        if t.shape[0]<275 or t.shape[1]<206:t=cv2.resize(t,(max(206,t.shape[1]),max(275,t.shape[0])))
        r=cv2.minMaxLoc(cv2.matchTemplate(t,q,cv2.TM_CCOEFF_NORMED))
        if b is None or r[1]>b[0]:b=(r[1],k,r[3])
    k=1/b[1];x,y=[round(v*k) for v in b[2]];print(site,round(b[0],4),x,y,round(206*k));return g[y:y+round(275*k),x:x+round(206*k)] if b[0]>.97 else s
N={'h_fouine':hd('la-fouine-12','/home/claude/w/g6/W.jpg'),'h_gael':hd('axel-bauer-2',O+'serie_v14/Axel-Bauer_EUC0315.jpg'),'h_genez':hd('genezio-9',O+'genezio-v7/Genezio_EUC0105.jpg'),'h_ramo':hd('franglish-8','/home/claude/w/g8/site34.jpg'),'h_main':cv2.imread(S+'gael-faye-1.jpg')}
P={'f30':cv2.imread(A+'bekar-4.jpg'),'f32':cv2.imread(A+'ramoneurs-2.jpg'),'f35':cv2.imread(A+'gael-faye-5.jpg'),'f34':cv2.imread(S+'la-fouine-6.jpg')}
for n,x in N.items():cv2.imwrite(f'tn/{n}.jpg',cov(x,930,1240),[1,95])
for n,x in P.items():cv2.imwrite(f'tn/{n}.jpg',cov(x,540,720),[1,93])
f=lambda L,d:np.hstack([cv2.resize(cv2.imread(f'{d}/{n}.jpg'),(210,280),interpolation=cv2.INTER_AREA) for n in L]);K=[*N,*P];cv2.imwrite('tn.png',np.vstack([f(K,'tp'),f(K,'tn')]))
