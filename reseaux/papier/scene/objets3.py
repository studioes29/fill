"""Éphéméride vierge, carton d'invitation, pastilles de papier, affiche sans date pour la porte."""
from objets2 import *
import importlib
if 'eph' in sys.argv:
    os.chdir('/tmp/w/pap');sys.argv=['x'];import cal
    cal.fond=lambda bg:poser_ombre();cal.bloc('/tmp/w/eph/vierge.png','/tmp/w/eph/vierge2.png','B8A4FF','232022',seed=2)
    sauve('ephemeride',lire('eph',1.07),1000,(0,20,1080,1350))
if 'past' in sys.argv:
    r=np.random.default_rng(3);D=R('<circle cx="540" cy="675" r="150" fill="#fff"/>');T=R('<rect x="200" y="335" width="680" height="680" rx="4" fill="#E9E1FF"/>')
    os.chdir('/tmp/w/pap')
    for n,c in(('c','FF8A6B'),('l','B8A4FF'),('e','232126')):
        scene(ciel=.6,angle=5);poser_ombre();nx,ny=90,90;u,v=np.meshgrid(np.linspace(0,1,nx+1),np.linspace(0,2*np.pi,241));x=1.5*u*np.cos(v);y=1.5*u*np.sin(v);z=.05+.10*(x/1.5)**2+.05*(y/1.5)*(x/1.5)+.02*np.sin(x*2+1)
        P=np.stack([x,y,z],-1).reshape(-1,3);I=np.arange(P.shape[0]).reshape(u.shape);F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4)[:, ::1].tolist();obj(P,F,papier(col=c,verso=c,trans=.03,grain=.4,ech=3));sauve('past_'+n,lire('past_'+n,1.07),320,(360,495,740,875))
if 'carton' in sys.argv:
    # l'enveloppe ouverte, vue de dos : fond doublé, carton qui sort, poche devant
    E0='F6F0E4';x0,x1,y0,y1=130,950,640,1190;my=(y0+y1)/2
    dos=R(f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" rx="10" fill="#FF8A6B"/>');rab=R(f'<path d="M{x0+4} {y0+3}L{x0+300} {y0-262}Q540 {y0-330} {x1-300} {y0-262}L{x1-4} {y0+3}z" fill="#FF8A6B"/>');dbl=R(f'<path d="M{x0+34} {y0+4}L{x0+312} {y0-238}Q540 {y0-298} {x1-312} {y0-238}L{x1-34} {y0+4}z" fill="#B8A4FF"/>')
    poche=R(f'<path d="M{x0} {y0+14}Q{x0} {y0} {x0+16} {y0+8}L520 {my+66}Q540 {my+80} 560 {my+66}L{x1-16} {y0+8}Q{x1} {y0} {x1} {y0+14}V{y1-12}Q{x1} {y1} {x1-12} {y1}H{x0+12}Q{x0} {y1} {x0} {y1-12}z" fill="#FF8A6B"/>');cot=R(f'<path d="M{x0} {y1-14}V{y1-10}Q{x0} {y1} {x0+12} {y1}H{x1-12}Q{x1} {y1} {x1} {y1-10}V{y1-14}L570 {my+34}Q540 {my+8} 510 {my+34}z" fill="#FF8A6B"/>')
    os.chdir('/tmp/w/pap');scene(ciel=.6,angle=5);poser_ombre()
    calque(dos,.02,.05,.006,grain=.4);calque(rab,.05,.08,.006,grain=.4);calque(dbl,.081,.09,.002,grain=.5)
    w,h=6.7,7.8
    def fo(x,y):t=np.clip(1-y/3.2,0,1);return x,y,.135+.20*t**2+.02*np.sin(x*1.1+.5)*np.sin(y*.7)
    feuille(X(205),Y(212),w,h,.0,papier(col='FFFDF8',verso='F6F0E4',trans=.04,grain=.35),fo,rot=0)
    calque(poche,.30,.33,.008,grain=.4);calque(cot,.345,.375,.008,grain=.4)
    sauve('carton',lire('carton',1.05),1000,(80,190,1040,1260))
