"""Réel 3 : « Une affiche en trois lignes ». Les mots du message s'envolent un par un et deviennent l'affiche (même démonstration que l'accueil du site)."""
from outils_reel import *
P=O.Presse().__enter__()
JA='#FFD98A';RS='#F4B8BE';VE='#12382C';RG='#E2412A';CREM='#FBF6EC'
# ---------- l'affiche : les vrais éléments du site (Serres Rouvel, exemple fictif), en % de sa largeur et de sa hauteur
AW=7.3;AH=AW*1.4142
PC={'tete':(5.29,3.94,15.29),'t1':(4.57,43.59,70.29),'t2':(4.71,59.36,91.29),'tom':(42.57,-1.2,56.07),'date':(5,75.52,62.71),'h':(5.2,84.6,20.4),'l1':(5.21,92.3,30.64),'lib':(75.79,92.34,19.21)}
RT={n:piece('m_'+n,SITE+f'm-{n}.webp') for n in PC}
CAF="<style>@font-face{font-family:CA;src:url(file://%s../f/ca.woff2)}</style>"%SITE
def heure(n,t):
    a=P.plat(CAF+f'<div class="x" style="left:4px;top:4px;font:400 120px/1 CA;letter-spacing:-.035em;word-spacing:0;color:{RG}">{t}</div>',320,130,True,z=3)
    y,x=np.where(a[...,3]>20);a=a[y.min():y.max()+1,x.min():x.max()+1];cv2.imwrite(f'/tmp/w/{n}.png',a);RT[n]=piece('m_'+n,f'/tmp/w/{n}.png')
heure('v17','17'+NB+'h');heure('v18','18'+NB+'h')
PC['v17']=(26.9,84.6,0);H_H=PC['h'][2]*RT['h']                                  # même hauteur de chiffres que « 10 h à »
def larg(n):return 15.2 if n in('v17','v18') else PC[n][2]
PC['v18']=PC['v17']
def compose(w,h,items,fond=RS):
    a=np.zeros((h,w,3),'f4');a[:]=[int(fond[i:i+2],16) for i in(5,3,1)]
    for n,x,y,l in items:
        c,m=TX['m_'+n],MQ['m_'+n];q=(int(l),int(l*c.shape[0]/c.shape[1]));c=cv2.resize(c,q,interpolation=cv2.INTER_AREA).astype('f4');m=cv2.resize(m,q,interpolation=cv2.INTER_AREA).astype('f4')[...,None]/255
        x,y=int(x),int(y);x0,y0=max(0,x),max(0,y);x1,y1=min(w,x+q[0]),min(h,y+q[1]);s=(slice(y0-y,y1-y),slice(x0-x,x1-x));a[y0:y1,x0:x1]=a[y0:y1,x0:x1]*(1-m[s])+c[s]*m[s]
    return np.clip(a,0,255).astype('u1')
def pose_tx(n,a):TX[n]=a;st(n,a);cv2.imwrite(os.environ.get('CACHE','/tmp/w/tx/')+n+'.png',a)
W_,Hh=1400,1980
ITEMS=lambda v:[(n,PC[n][0]*W_/100,PC[n][1]*Hh/100,larg(n)*W_/100) for n in('tete','tom','t1','t2','date','h',v,'l1','lib')]
tx(P,'vide',bloc(0,0,900,1273,RS),900,1273,z=1)
pose_tx('affiche',compose(W_,Hh,ITEMS('v18')))
pose_tx('d_post',compose(1080,1350,[('tete',60,60,170),('tom',455,-20,590),('t1',52,640,760),('t2',52,838,985),('date',56,1080,700),]))
for a,b in(('d_story','ro-dstory'),('d_band','ro-dbandeau')):TX[a]=tximg(a,b)
def bandeau():
    z=cv2.cvtColor(cv2.imread(SITE+'ro-dbandeau.webp'),cv2.COLOR_BGR2BGRA);f=P.plat(bloc(0,0,1100,74,'#1D1A20')+''.join(bloc(30+i*42,26,22,22,c,11) for i,c in enumerate((CO,CREM,LA)))+f'<img src="file://{SITE}ro-dbandeau.webp" style="position:absolute;left:0;top:74px;width:1100px">'+''.join(bloc(48+i*350,570,300,170,'#EDE8DF',18)+bloc(48+i*350,764,240-i*30,22,'#CFC7B9',11)+bloc(48+i*350,802,180+i*20,22,'#E0D9CC',11) for i in range(3)),1100,870,z=1.6);f=f if f is not None else z;pose_tx('d_site',f)
bandeau()
AUT=[('ro-dcarre',(-1,2),7.4,-4,0),('ro-lettre',(0,3),5.6,3,-.3),('ro-recrute',(1,3),7.2,-3,0),('ro-meres',(-1,3),7.2,5,0),('ro-story',(-1,0),5.8,4,0),('ro-tomates',(1,0),7.2,-5,0)]
for a,*_ in AUT:TX[a]=tximg(a,a)
# ---------- les titres
def ent(n,a,b,fond=CR,k=N,s=136,s2=90):tx(P,n,f'<h1 class="x" style="left:50px;top:34px;font-size:{s}px;line-height:.92;letter-spacing:-.055em;color:{k}">{a}</h1><i class="x" style="left:58px;top:{34+s*.985:.0f}px;font-size:{s2}px;line-height:1.05;color:{k}">{b}</i>',900,310,fond=fond)
tx(P,'hook','<h1 class="x" style="left:52px;top:52px;font-size:168px;line-height:.9;letter-spacing:-.055em">Une affiche</h1><i class="x" style="left:62px;top:212px;font-size:128px;line-height:1.05">en trois lignes</i>',900,400,fond=CR)
ent('e1','Vous écrivez','trois lignes');ent('e2','Fill compose','avec vos mots');ent('e3','Vous relisez','un message suffit');ent('e4','Fill publie','partout où il faut')
# ---------- le message : trois lignes, cinq informations
MOTS=[('Samedi 22 mai',CO),('portes ouvertes',LA),('Plants de tomates',JA),('10'+NB+'h à 17'+NB+'h',LA),('entrée libre',CO)]
LIG=[('<{0}>, <{1}>.',),('<{2}>, <{3}>,',),('<{4}>. Merci'+NB+'!',)]
import re
BRUT=[re.sub(r'<\{(\d)\}>',lambda m:MOTS[int(m[1])][0],l[0]) for l in LIG]
FS,LH,MW_,MH_=59,112,900,560
def message(tape=None,sur=(1,)*5,parti=()):
    """tape : nombre de lettres écrites ; sur : surlignage de chaque information (0 à 1) ; parti : informations envolées"""
    h='';r=1e9 if tape is None else tape
    for l,(g,) in zip(BRUT,LIG):
        o='';i=0
        for q in re.split(r'(<\{\d\}>)',g):
            m=re.match(r'<\{(\d)\}>',q);t=MOTS[int(m[1])][0] if m else q;v=t[:int(max(0,r-i))];i+=len(t)
            if m:
                j=int(m[1]);c=MOTS[j][1];s=sur[j]*100
                st_='color:#D8D1C5' if j in parti else f'background:linear-gradient({c},{c}) no-repeat 0 0/{s:.0f}% 100%'
                o+=f'<span class="m" id="m{j}" style="{st_};padding:4px 10px 8px;margin:0 -10px;border-radius:8px">{v}</span>'
            else:o+=v
        r-=len(l);h+=f'<div class="x" style="left:52px;top:{176+LIG.index((g,))*LH}px;font:640 {FS}px/1.2 It;letter-spacing:-.035em;color:{N}">{o}</div>'
    return bloc(0,0,MW_,104,'#1D1A20')+T(52,28,'Nouveau message',42,CREM,'It',600)+T(640,28,'à Fill',42,'#B8A4FF','It',600)+h
ME={}
def msg(k,**a):ME[k]=P.plat(bloc(0,0,MW_,MH_,CREM)+message(**a),MW_,MH_,z=1.7)
TOT=sum(map(len,BRUT));PAS=list(range(0,TOT+1,2))+[TOT]
for i in PAS:msg(('t',i),tape=i,sur=(0,)*5)
for j in range(5):
    for s in(.25,.5,.75,1):msg(('s',j,s),sur=tuple(1 if k<j else s if k==j else 0 for k in range(5)))
ORD=[1,2,0,3,4]                                                                # ordre d'envol
for k in range(6):msg(('p',k),parti=tuple(ORD[:k]))
# où sont les mots dans le message
g=P.b.new_page(viewport={'width':MW_,'height':MH_});open('/tmp/_m.html','w').write(f'<meta charset="utf-8"><style>{PP.CSS}body{{width:{MW_}px;height:{MH_}px}}</style><body>{message()}');g.goto('file:///tmp/_m.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(200)
RC=[g.evaluate(f"(()=>{{const r=document.getElementById('m{j}').getBoundingClientRect();return [r.x,r.y,r.width,r.height]}})()") for j in range(5)];g.close();print(BRUT,[round(r[0]+r[2]) for r in RC])
def etiq(n,t,c,w,h):tx(P,n,f'<div class="x" style="left:10px;top:4px;font:640 {FS}px/1.2 It;letter-spacing:-.035em;color:{N}">{t}</div>',int(w),int(h),z=2.4,fond=c)
for j,(t,c) in enumerate(MOTS):etiq(f'b{j}',t,c,RC[j][2],RC[j][3])
tx(P,'bul',T(52,36,'On ferme à',76,CREM,'It',600,-.035)+T(52,132,'finalement.',76,CREM,'It',600,-.035)+bloc(436,34,196,96,LA,10)+T(452,36,'18'+NB+'h,',76,N,'It',640,-.035),700,262,fond='#1D1B1E')
tx(P,'bul2',T(52,36,'On ferme à',76,CREM,'It',600,-.035)+T(52,132,'finalement.',76,CREM,'It',600,-.035)+T(452,36,'18'+NB+'h,',76,'#6B6570','It',640,-.035),700,262,fond='#1D1B1E')
tx(P,'b18',T(16,2,'18'+NB+'h',76,N,'It',640,-.035),176,96,fond=LA)
for n,t,w,c,k in (('g1','En publication',520,CR,N),('g2','En story',360,NO,CREM),('g3','Sur le site',400,NO,CREM),('g4','En affiche',390,CO,N)):tx(P,n,f'<div class="x" style="left:0;width:{w}px;top:22px;text-align:center;font:800 66px/1 Br;letter-spacing:-.04em;color:{k}">{t}</div>',w,112,fond=c)
tx(P,'ok',f'<div class="x" style="left:0;width:560px;top:34px;text-align:center;font:800 96px/1 Br;letter-spacing:-.05em;color:#1D1A20">D’accord{NB}!</div>',560,170,fond=LA)
tx(P,'fin',SVG(logo(60,40,.86,CREM),1300,1600)+f'<h1 class="x" style="left:92px;top:790px;font-size:150px;line-height:.95;letter-spacing:-.05em;color:{CREM}">Écrivez</h1><i class="x" style="left:100px;top:934px;font-size:140px;line-height:1;color:{CREM}">Fill s’occupe du reste</i>'+B(100,1180,f'Dès 490{NB}€ par mois',74,'#FF8A6B')+B(100,1276,'Premier mois sans engagement',74,CREM)+B(100,1410,'fill.studioes.fr',74,'#B8A4FF'),1300,1600,fond='#1D1B1E')
P.__exit__()
D_=Damier({(-1,-1):SA,(0,-1):NO,(1,-1):LA,(-1,0):NO,(0,0):LA,(1,0):CO,(-1,1):CO,(0,1):SA,(1,1):NO,(-1,2):SA,(0,2):CO,(1,2):LA,(-1,3):LA,(0,3):NO,(1,3):SA,(-1,4):NO,(0,4):SA,(1,4):CO,(-2,0):SA,(2,0):NO,(-2,1):LA,(2,1):SA,(-2,2):NO,(2,2):CO,(-2,3):CO,(2,3):LA})
TAB[:]=lin('#232022')
# ---------- les temps
T1=1.9;TW=2.35;DW=1.75;TS=TW+DW+.10;DS=.17                 # écrire, surligner
TV=TS+5*DS+.10;T2=TV+.10;V0=T2+.75;EC=.76;VD_=.62              # la feuille rose, le titre, les envols
VT=[V0+EC*k for k in range(5)];TP=[v+VD_ for v in VT]           # décollage, arrivée
T3=TP[4]+1.55;TB=T3+.40;TC=TB+1.15;TC2=TC+VD_;TOK=TC2+.65        # la correction
T4=TOK+1.15;FI=T4+4.95;DUR=FI+4.4
X0,Y1=case(0,1);YM=Y1+.35;MWu=8.8;MHu=MWu*MH_/MW_;YT=Y1+4.75;YP=YM-MHu/2-.55-AH/2
AIN={1:('t1','t2'),2:('tom','l1'),0:('date',),3:('h','v17'),4:('lib',)}
def lieu(n):x,y,w=PC[n][0],PC[n][1],larg(n);W=w*AW/100;H=W*RT[n];return X0+(x/100-.5)*AW+W/2,YP+(.5-y/100)*AH-H/2,W,H
CIB={1:lieu('t1'),0:lieu('date'),3:(*[(a+b)/2 for a,b in zip(lieu('h')[:2],lieu('v17')[:2])],3.0,1),4:lieu('lib'),2:(X0+1.2,YP+2.6,4.2,1)}
_e=[None];_d={}
def avant(t):
    if t<TW:k=('t',0)
    elif t<TS:n=min(1,(t-TW)/DW)*TOT;k=('t',max(i for i in PAS if i<=n))
    elif t<VT[0]:
        u=(t-TS)/DS;j=min(4,int(u));k=('s',j,min(1,max(.25,math.ceil((u-j)*4)/4)))
    else:k=('p',sum(t>=v for v in VT))
    if k!=_e[0]:st('mail',ME[k]);_e[0]=k
    for i,j in enumerate(ORD):
        for q,n in enumerate(AIN[j]):
            if n=='tom':continue
            u=round(S5(ph(t,TP[i]+.10*q+(.25 if n=='l1' else 0),.34)),2)
            if _d.get(n)!=u:_d[n]=u;devoile('m_'+n,u)
    u=round(S5(ph(t,TC2,.26)),2)
    if _d.get('v18')!=u:_d['v18']=u;devoile('m_v18',u)
avant(-1)
def el(V,n,z,dx=0,dy=0,R=0,**k):x,y,w,h=lieu(n);V.append(box((x+dx,y+dy,z),w,h,.006,'m_'+n,mk='m_'+n,R=rot(R),r=0,gl=.55,gr=.3,**k))
def vol(V,f,a,b,t,t0,sens,h0):
    """une étiquette quitte le message, vole et se pose sur l'affiche ; elle s'efface en se laissant recouvrir"""
    u=ph(t,t0,VD_);q=S5(u);x0,y0,w0=a;x1,y1,w1=b[:3];w=w0+(w1-w0)*q;x=x0+(x1-x0)*q+sens*1.5*math.sin(math.pi*q);y=y0+(y1-y0)*q;z=.16+3.6*math.sin(math.pi*min(1,u*1.02))*(1-.25*u)
    v=ph(t,t0+VD_+.04,.30)
    if v>=1:return
    e=1-v*v;feuille(V,x+w*(1-e)/2,y,w*e,h0/w0*w,f,sens*9*math.sin(math.pi*q)*(1 if u<1 else 0),z=z,ep=.03,rx=-26*math.sin(math.pi*q),cb=(0,0),r=.05,uv=(1-e,0,1,1))
def affiche(V,x,y,e,a,z):feuille(V,x,y,AW*e,AH*e,'affiche',a,z=z,ep=.045,cb=(.008,.006),r=.02)
DE=[('d_post',(1,2),6.9,6.9*1.25,T4+.30,20,-3,'g1',5.0,(-.8,-5.35)),('tel:d_story',(1,1),5.3,0,T4+1.45,30,4,'g2',3.6,(1.0,-5.4)),('d_site',(-1,1),9.3,9.3*870/1100,T4+2.65,170,-3,'g3',4.0,(-1.6,-4.7))]
def scene(t):
    V=[];D_(V)
    for n,c,w,a,dy in AUT:x,y=case(*c);feuille(V,x,y+dy,w,w*TX[n],n,a,cb=(.01,.01))
    x,y=case(0,0);feuille(V,x,y+3.6,9.0,4.0,'hook',-1.6,cb=(.012,.01));affiche(V,x+.1,y-3.3,.80,3,.05)
    def tete(n,t0,X,Y,z=.05):
        if t>=t0:dx,dy,dz,r,b=arrive(t,t0,80,.42,15,4);feuille(V,X+dx,Y+dy,9.0,3.1,n,-1.4+r*.5,z=z+dz,ep=.05,rx=b*.5)
    if t<T2+.6:tete('e1',T1,X0,YT)
    if t<T3+.6:tete('e2',T2,X0,YT,.11)
    tete('e3',T3,X0,YT,.17)
    if T1+.15<=t<T3+.5:
        dx,dy,dz,r,b=arrive(t,T1+.15,-80,.45,16,4);feuille(V,X0+dx,YM+dy,MWu,MHu,'mail',r*.4,z=.05+dz,ep=.05,cb=(0,.006),r=.35)
    # l'affiche se monte
    if t>=TV:
        g=(1-ph(t,TV,.50))**2.4;feuille(V,X0-15*g,YP-6*g,AW,AH,'vide',-9*g,z=.05+3*g,ep=.045,cb=(.004,.004),r=.02,tr=lin(RS))
        if t>TV+.75:V.append(box((lieu('tete')[0],lieu('tete')[1],.097),*lieu('tete')[2:],.006,'m_tete',mk='m_tete',r=0,gl=.55,gr=.3))
    for i,j in enumerate(ORD):
        if t>=VT[i]:
            r=RC[j];a=(X0+((r[0]+r[2]/2)/MW_-.5)*MWu,YM+(.5-(r[1]+r[3]/2)/MH_)*MHu,r[2]/MW_*MWu);b=list(CIB[j]);b[2]=max(a[2]*1.02,min(b[2],a[2]*1.75));b[0]=min(max(b[0],X0-AW/2+b[2]/2+.1),X0+AW/2-b[2]/2+.5)
            vol(V,f'b{j}',a,b,t,VT[i],[-1,1,1,-1,1][i],r[3]/MW_*MWu)
        for q,n in enumerate(AIN[j]):
            if n=='tom':
                t0=TP[i]-.10
                if t>=t0:
                    u=ph(t,t0,.38);g=(1-u)**2;s=ressort(t,t0+.36,5.5,2.4);x_,y_,w,h=lieu('tom');R=rot(9*g+5*s,ry=0);p=R@np.array([0,-h/2,0]);V.append(box((x_+p[0],y_+h/2+p[1]+13*g,.17+4*g+.05*abs(s)),w,h,.02,'m_tom',mk='m_tom',R=R,r=0,gl=1.1,gr=.2))
            elif t>=TP[i]+.10*q+(.25 if n=='l1' else 0) and not (n=='v17' and t>=TC2+.02):el(V,n,.098)
    # la correction : même geste, un mot du message change l'affiche
    if t>=TB:
        dx,dy,dz,r,b=arrive(t,TB,-50,.42,15,4);bx,by=X0+.2,YM-.55;V_='bul' if t<TC else 'bul2'
        if t<T4+1.2 or True:feuille(V,bx+dx,by+dy,7.6,7.6*262/700,V_,-2+r*.5,z=.18+dz,ep=.06,r=.38,cb=(0,0),tr=lin('#1D1B1E'))
    if t>=TC:
        x_,y_,w,h=lieu('v17');k=7.6/700;a=(X0+.2+(452-16+88-350)*k,YM-.55+(131-82)*k,176*k);vol(V,'b18',a,(x_,y_,w*1.35),t,TC,1,96*k)
        if t>=TC2:el(V,'v18',.099)
    if t>=TOK:
        g=(1-ph(t,TOK,.26))**2;s=ressort(t,TOK+.25,11,6);feuille(V,X0+2.0,YP+AH/2-.05,5.4,1.7,'ok',-5-12*g,z=.36+7*g+.08*abs(s),ep=.08,r=.42,cb=(0,0),tr=lin(LA))
    if t>=T4:xx,yy=case(1,2);tete('e4',T4,xx,yy+4.9)
    for i,(n,c,w,h,t0,sn,a,g_,gw,(ex,ey)) in enumerate(DE):
        if t<t0:continue
        x,y=case(*c);y+=-1.45 if i==0 else .5;dx,dy,dz,r,b=arrive(t,t0,sn,.48,17,5)
        if n[:4]=='tel:':tel(V,x+dx,y+dy,n[4:],a+r,w,z=.05+dz)
        else:feuille(V,x+dx,y+dy,w,h,n,a+r,z=.05+dz,ep=.045,rx=b*.5,cb=(.012,.012))
        if t>=t0+.40:
            g=1-S5(ph(t,t0+.40,.28));feuille(V,x+ex+2.4*g*(-1)**i,y+ey+(1.0 if i==0 else 0),gw,1.12,g_,3*(-1)**i+14*g,z=(.78 if n[:4]=='tel:' else .30)+1.6*g,ep=.05,cb=(0,0),r=.05,tr=lin({'g1':CREM}.get(g_,NO)))
    if t>=FI+.55:
        u=ph(t,FI+.55,.42);l=(1-u)**1.8;s=ressort(t,FI+.97,10,5);feuille(V,0,-CH*1.5-44*l,17.2,17.2*16/13,'fin',-1.6-7*l,z=.75+22*l+.12*abs(s),ep=.12,cb=(.004,.004),tr=lin('#1D1B1E'),gl=.6,r=.5)
    return V
def vue(c,w,dx=0,dy=0,p=0,l=0,r=0):x,y=case(*c);return (x+dx,y+dy-.045*w,w,p,l,r)
def pt(x,y,w,p=0,l=0,r=0):return (x,y,w,p,l,r)
YC=(YT+1.55+YP-AH/2)/2
CAM=[(vue((0,0),9.9,0,.2,-4,6,2),(0,-.1,-.05,2,-4,-1.4),0.),
 (T1-.45,.95,pt(X0,YM+.9,10.4,12,-8,-2.2),(0,0,-.16,-3,3,.8),0.),
 (TS-.15,.60,pt(X0,YM-.25,9.3,-5,4,1),(0,0,-.05,1.5,-1.5,-.3),0.),
 (TV+.02,.95,pt(X0,YC-.55,12.9,9,-6,-1.6),(0,0,-.03,-1.2,1.6,.3),0.),
 (TP[1]-.55,.80,pt(X0+.1,YC-.8,12.8,-7,6,1.4),(0,0,-.05,1.4,-1.6,-.3),0.),
 (TP[4]+.10,1.0,pt(X0,YP+.15,8.9,-13,-10,-2.6),(0,.12,.06,3,3,.8),.05),
 (T3-.22,.90,pt(X0,YC-.6,12.7,10,7,1.8),(0,0,-.08,-2,-2,-.4),0.),
 (TC-.02,.70,pt(X0-.2,YP-AH*.22,8.2,-9,-6,-1.4),(0,0,-.10,2,1.5,.4),0.),
 (TOK-.20,.70,pt(X0,YC-1.2,12.6,8,-7,-1.6),(0,0,-.12,-2,2,.4),0.),
 (T4-.25,.95,vue((1,2),11.4,0,-.1,13,10,2.4),(0,0,-.16,-4,-3,-.9),.10),
 (T4+1.25,.85,vue((1,1),10.4,0,.1,-12,-9,-2.4),(0,0,-.2,4,3,.8),.10),
 (T4+2.45,1.0,vue((-1,1),10.8,0,.1,13,-11,-2.6),(0,0,-.2,-4,3,.8),.16),
 (FI-1.35,1.25,(0,-CH*1.5-.4,30.0,10,4,2),(0,0,-.05,-2,-1,-1),0.,.4),
 (FI+.30,1.2,(0,-CH*1.5-.4,31.4,0,0,0),(0,0,-.012,0,0,0),0.,.3),
 (FI+1.60,1.5,(0,-CH*1.5-1.0,22.5,0,0,0),(0,0,-.02,0,0,0),0.,0.)]
def cam(t):
    q=etapes(t,CAM);b=ressort(t,TOK+.25,9,7)*.10+ressort(t,TC2,10,7)*.08+(ressort(t,FI+.97,8,6)*.25 if t>FI else 0)
    for z in TP:b+=ressort(t,z,11,7)*.06
    b+=ressort(t,TP[1]+.26,9,6)*.12;q[1]+=b;q[5]+=b*1.4;ZC[0]=.1;LK[:]=[1.,.32,1.,1.];return q
if __name__=='__main__':print('durée',DUR,[round(v,2) for v in VT],T3,TC,T4,FI);film(scene,cam,DUR,moments=[T1,T1+.15,TV,T2]+VT+TP+[T3,TB,TC,TC2,TOK,T4]+[d[4] for d in DE]+[d[4]+.4 for d in DE]+[FI+.55],avant=avant)
