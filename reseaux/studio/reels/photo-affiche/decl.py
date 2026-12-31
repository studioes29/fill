# Fabrique dans t/ : la photo agrandie, l'affiche de saison, les affiches de soiree, la brochure (nu, encre, ordre du trait)
from main import *
import main as M_,math
import os
Z4={};ORIG={'pub-festidreuz-7':'/tmp/w/orig.jpg'}
def x4(f,morceaux):
    if f in ORIG and os.path.exists(ORIG[f]):Z4[f]=cv2.resize(cv2.imread(ORIG[f]),(3300,4400),interpolation=cv2.INTER_CUBIC).astype(np.float32);return Z4[f]          # le vrai fichier d'Ewen, plus besoin d'agrandir
    x=cv2.imread(P_+f+'.jpg');y=cv2.resize(x,None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC).astype(np.float32)
    for n,a,b in morceaux:
        s=cv2.imread(f'/tmp/w/{n}.png').astype(np.float32);h,w=s.shape[:2];m=np.zeros((h,w),np.float32);m[24:-24 if b*4+h<y.shape[0] else h,(24 if a else 0):(-24 if a*4+w<y.shape[1] else w)]=1
        if not b:m[:24]=m[24]
        m=cv2.GaussianBlur(m,(0,0),8)[...,None]*.86;r=y[b*4:b*4+h,a*4:a*4+w];r[:]=r*(1-m)+s*m
    Z4[f]=y;return y
def main(f,S,X0,Y0,poly=None,noir=0,gam=.86,lo=14,am=205.):
    k=S/4;im=cv2.warpAffine(Z4[f],np.float32([[k,0,-X0*S],[0,k,-Y0*S]]),(W,H),flags=cv2.INTER_CUBIC)
    g=im[...,2]*.40+im[...,1]*.45+im[...,0]*.15;g=g+.7*(g-cv2.GaussianBlur(g,(0,0),7));m=np.ones((H,W),np.float32)
    if poly is not None:
        m[:]=0;q=(np.array(poly,float)-(X0,Y0))*S;cv2.fillPoly(m,[np.round(q*16).astype(np.int32)],1.,cv2.LINE_AA,4);m=cv2.GaussianBlur(m,(0,0),S*.9);m=np.clip((m-.5)*1.6+.5,0,1)
    if noir:a=cv2.GaussianBlur(g,(0,0),4);a=np.clip((a-16)/22,0,1);a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13)));m=m*a
    v=np.clip((g-lo)/am,0,1)**gam;v=v*v*(3-2*v)*.55+v*.45;v=v+G*(.03+.16*np.sqrt(np.clip(v*(1-v),0,1)));return np.clip(v,0,1)*.93+.035,m
def P2(ox,oy,k,pts):return [(ox+x/k,oy+y/k) for x,y in pts]
p1=P2(780,120,2.353,[(190,90),(240,76),(270,100),(288,150),(275,230),(285,350),(292,380),(290,420),(300,440),(325,550),(350,650),(390,780),(215,780),(205,600),(193,440),(205,420),(200,385),(205,350),(192,250),(195,190),(165,165),(165,140)])
p2=P2(170,200,3.2,[(150,90),(290,100),(400,250),(400,420),(300,560),(290,640),(285,800),(105,800),(130,600),(170,350)])
p3=P2(270,250,2.286,[(48,280),(60,262),(100,195),(130,150),(160,108),(180,101),(195,115),(190,140),(165,170),(140,215),(130,260),(160,245),(200,240),(225,255),(260,225),(290,200),(310,208),(312,230),(290,265),(250,310),(245,370),(230,430),(205,500),(197,545),(200,600),(205,640),(222,660),(218,700),(220,800),(60,800),(55,730),(48,690),(50,640),(60,600),(55,550),(62,500),(58,400),(55,330)])
p4=P2(400,250,1.702,[(300,45),(312,50),(310,90),(318,108),(325,80),(335,78),(332,100),(370,78),(380,88),(355,108),(383,120),(380,132),(340,130),(318,133),(310,165),(290,215),(292,225),(290,255),(282,265),(282,300),(270,380),(250,440),(225,495),(195,560),(150,660),(90,750),(85,700),(45,600),(90,565),(150,465),(165,430),(185,350),(212,265),(205,245),(207,205),(230,205),(235,165),(262,125),(275,115),(285,85),(292,50)])
def sombre(v):          # le meme noir partout, la photo seulement la ou il y a de la lumiere
    w=np.clip((cv2.GaussianBlur(v,(0,0),5)-.085)/.07,0,1);return (.035+G*.03)*(1-w)+v*w
R=lambda x:cv2.resize(x,(1200,1600),interpolation=cv2.INTER_AREA)
def garde(n,P,a,O,ci,ecrit):
    f=lambda P:R(np.array(ecrit(sor(P)))[...,::-1]);nu=f(P);pl=f(pose(P,a,ci))
    np.savez(f't/{n}.npz',nu=nu,plein=pl,o=O[::2,::2].astype(np.float32) if 0 else cv2.resize(O,(1200,1600),interpolation=cv2.INTER_NEAREST));cv2.imwrite(f't/{n}.jpg',pl)
def aff(n,c,ph,lig,ci,nom,date,ct):
    v,m=ph;P=fond(c,v,m);a,O=trait(lig)
    def e(im):
        D=ImageDraw.Draw(im);D.text((104,236),nom,font=F('darker-grotesque',190,800),fill=rgb(ct),anchor='ls');D.text((110,344),date,font=F('darker-grotesque',72,700),fill=rgb(ct),anchor='ls');D.text((110,2288),'Le Contrepoids',font=F('darker-grotesque',72,800),fill=rgb(ct),anchor='ls');return im
    garde(n,P,a,O,ci,e)
an=lambda P:[q for p in P for q in(p,)*3]
if __name__=='__main__':
    x4('pub-festidreuz-7',[('a1',0,0),('a2',400,0)]);x4('pub-petites-folies-8',[('b1',770,90)]);x4('pub-festidreuz-8',[('c1',140,180)]);x4('pub-eucalyptus-8',[('d1',240,230)]);x4('pub-eucalyptus-2',[('e1',390,240)])
    # la photo, au pas de l'affiche (S=2.7 a l'ecran) ; le public passe dans l'ombre sous les bras : aucun visage
    k=3.24;y=cv2.resize(Z4['pub-festidreuz-7'][:800*4],(int(825*k),int(800*k)),interpolation=cv2.INTER_AREA);h,w=y.shape[:2]
    X,Y=np.meshgrid(np.arange(w)/k,np.arange(h)/k)
    lim=np.interp(X,(0,130,150,230,250,330,380,470,500,560,640,675,700,825),(372,372,395,400,372,372,352,352,362,398,398,352,345,330))
    om=np.clip((lim-Y)/38+.5,0,1);om=om*om*(3-2*om);fl=cv2.GaussianBlur(y,(0,0),19*k)*(.20*np.clip((760-Y)/330,0,1))[...,None];y=y*om[...,None]+fl*(1-om[...,None]);n=np.tile(G,(2,2))[:h,:w].copy();y+=(n*np.sqrt(np.clip(y.mean(2)/255,0,1))*9)[...,None];cv2.imwrite('t/photo.png',np.clip(y,0,255).astype(np.uint8))
    poly=[(372,-10),(666,-10),(666,340),(372,340)];v,m=main('pub-festidreuz-7',S,X0,Y0,poly);z=(yy/S+Y0>215)&(yy/S+Y0<275)&(xx/S+X0<452-(yy/S+Y0-215)*.42)&(xx/S+X0<432);m[z]=0;m=cv2.GaussianBlur(m,(0,0),3)
    def lg(c):
        def e(im):D=ImageDraw.Draw(im);D.text((107,2222),'Le Contrepoids',font=F('darker-grotesque',86,800),fill=rgb(c),anchor='ls');D.text((110,2288),'Saison 2027/2028',font=F('darker-grotesque',56,700),fill=rgb(c),anchor='ls');return im
        return e
    P=fond(NO,sombre(v*m),1+0*m);a,O=trait(titre());garde('main',P,a,O,OR,lg(CR));cv2.imwrite('t/main_sans.png',R(np.clip(P,0,255).astype(np.uint8)))
    vb,mb=main('pub-festidreuz-7',S,X0,Y0+H/S,[(372,300),(666,300),(666,345),(700,372),(700,470),(372,470)]);sx,sy=xx/S+X0,yy/S+Y0+H/S;bas=np.clip((np.interp(sx,(372,380,470,500,560,640,675,700),(372,372,352,352,362,398,398,352))-sy)/38+.5,0,1);mb=mb*bas*bas*(3-2*bas)
    cv2.imwrite('t/bas.png',cv2.resize(np.clip(fond(NO,sombre(vb*mb),1+0*mb)[:480],0,255).astype(np.uint8),(1200,320),interpolation=cv2.INTER_AREA))
    v,m=main('pub-festidreuz-7',S,X0,Y0,poly,noir=1);m[z]=0;m=cv2.GaussianBlur(m,(0,0),3);garde('brochure',fond(OR,v,m),a,O,NO,lg(NO))
    t=[(1000,1300),(1000,1262),(985,1190),(1045,1130),(1030,1070),(1090,1010),(1118,965),(1040,930),(870,800),(850,600),(980,440),(1160,420),(1330,520),(1370,700),(1290,860),(1150,955),(1090,985),(1080,1015),(1150,1020),(1135,975),(1118,962)]
    aff('ballon',CR,main('pub-petites-folies-8',5,680,-100,p1,lo=20,am=165.),[t],OR,'Apesanteur','Vendredi 1er octobre',NO)
    n=5.2;t=[(1000,1345),(1000,1335)]+[(1000+(26+u*470)*math.sin(2*math.pi*n*u)+60*math.sin(u*3),1320-u*830+(8+u*75)*math.cos(2*math.pi*n*u)) for u in np.linspace(0,1,64)]
    aff('spirale',NO,main('pub-festidreuz-8',6.5,85,35,p2,noir=1),[t],OR,'Tournis','Samedi 13 novembre',CR)
    t=[(x+132,y) for x,y in ([(806,1200),(806,1186)]+an([(640,1010),(850,960),(560,640),(900,700),(860,440),(1110,730),(1370,540),(1270,850),(1530,900),(1240,1080),(1330,1240)])+[(1110,1430),(1104,1444)])]
    aff('eclair',OR,main('pub-eucalyptus-8',6,196,98,p3,lo=30,am=190.),[t],NO,'Court-jus','Vendredi 21 janvier',NO)
    # « Averse » : un parapluie. Jamais d'etoile, de croix, de croissant ni d'autre signe lisible comme religieux ou politique
    fe=lambda xa,xb,y,h:[(xa+(xb-xa)*u,y-h*math.sin(math.pi*u)) for u in(.12,.3,.5,.7,.88)]
    ba=930;xs=(520,797,1073,1350,1600)
    dome=[(xs[0]+(xs[4]-xs[0])*(1-math.cos(a))/2,ba-500*math.sin(a)) for a in np.linspace(math.pi,0,15)]
    t=[(1085,1262),(1086,1246),(1080,1140),(1072,1000),(1066,800),(1060,600),(1060,455),(1060,400),(1060,380)]
    q=[]
    for a,b_ in zip(xs,xs[1:]):q+=[(a,ba)]*3+fe(a,b_,ba,74)
    t2=[(1060,430)]*3+dome[6:0:-1]+[(xs[4],ba)]*3+q[::-1]+[(xs[0],ba)]*3+dome[13:7:-1]+[(1060,430)]*3
    aff('averse',NO,main('pub-eucalyptus-2',4,309,-36,p4,lo=26,am=170.),[t,t2],OR,'Averse','Samedi 18 mars',CR)
    cv2.imwrite('/tmp/w/d.jpg',np.vstack([np.hstack([cv2.resize(cv2.imread(f't/{n}.jpg'),(600,800),interpolation=3) for n in g]) for g in(('main','ballon','eclair'),('spirale','averse','brochure'))]));cv2.imwrite('/tmp/w/ph.jpg',cv2.resize(cv2.imread('t/photo.png'),None,fx=.6,fy=.6,interpolation=3))
