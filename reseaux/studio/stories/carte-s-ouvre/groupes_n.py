# compose chaque objet (sur fond transparent, ombre comprise) et mesure sa boite sans l'ombre -> img/o1.png..., boites_n.json
import json,sys,os
from playwright.sync_api import sync_playwright
from PIL import Image
G=836/1372;Pt=2022/3392
def im(k,x,y,h,r,st=''): return f'<img class="a" src="img/{k}.png" style="left:{x}px;top:{y}px;height:{h}px;width:{h*r:.3f}px;{st}">'
def om(x,y,w,h,o=.7): return ''
def ch(k,x,b,h,rot=0,flip=0): return im(k,x,b-h*(.97 if k=='grande' else .985),h,G if k=='grande' else Pt,f'transform-origin:50% 97%;transform:rotate({rot}deg) scaleX({-1 if flip else 1})')
w=140;h=w*1168/2120;x,y=4,107
O={
'1':om(16,y+h-9,116,14,.8)+im('canot',x,y,h,2120/1168)+ch('grande',19,y+27,78,-13)+ch('grande',81,y+18,78,11,1)+ch('grande',49,y+24,84,2)+im('canot-av',x,y,h,2120/1168),
'2':im('phare',0,8,197,1849/2460)+om(107,200,46,8,.75)+ch('petite',112,205,62),
'3':om(4,122,138,18,.9)+im('car',3.5,24,108,1963/1503)+''.join(om(3+i*19.2,174,28,5,.8)+ch('grande',4.5+i*19.2,178,40) for i in range(7)),
'3b':om(4,122,138,18,.9)+im('car',3.5,24,108,1963/1503),
'4':om(18,190,112,13,.7)+ch('petite',28,199,146)+om(44,118,34,6,.75)+om(83,118.5,30,5,.7)+im('loup',37,12.6,111,834/1250,'transform-origin:20% 100%;transform:rotate(9deg)'),
'6':om(18,192,110,13,.9)+ch('grande',14,201,186)+im('tel',55,64,48,1568/899),
'7':im('cartons',0,97.5,117.5,2462/1831)+om(63,109,52,7,.8)+ch('petite',68,113.5,66),
'7w':im('cartons',112,109,106,2462/1831,'transform:scaleX(-1)')+im('cartons',-122,91,124,2462/1831,'transform:scaleX(-1)')+im('cartons',0,97.5,117.5,2462/1831)+om(63,109,52,7,.8)+ch('petite',68,113.5,66),
'11':om(30,182,104,20,.6)+im('micro',27,9,188,1161/2287)+im('noeud',56,96,44,1837/1000,'transform:rotate(-3deg)'),
'duo':om(8,150,80,9,.5)+ch('grande',12,156,124)+om(92,151,44,6,.5)+ch('petite',98,155,56),
}
top=200-150*.97;seat=top+150*(.489+.024)
O['pile']=om(5,193,110,11,.5)+ch('grande',10,200,150)+om(10+150*G*.5-3,seat-2,30,4,.7)+ch('petite',10+150*G*.46,seat,42)
if __name__=='__main__':
    B=json.load(open('boites_n.json')) if os.path.exists('boites_n.json') else {}
    with sync_playwright() as p:
        b=p.chromium.launch();pg=b.new_page(viewport={'width':460,'height':240},device_scale_factor=16)
        import os
        for k,h_ in O.items():
            if len(sys.argv)>1 and k not in sys.argv[1:]: continue
            for v in('mes','fin'):
                open('g.html','w').write('<!doctype html><link rel=stylesheet href=base.css><style>html,body{background:transparent}'+('.om{display:none}' if v=='mes' else '')+f'</style><div class="a" style="left:140px;top:10px">{h_}</div>')
                pg.goto('file://'+os.getcwd()+'/g.html');pg.evaluate('Promise.all([...document.images].map(i=>i.decode()))')
                f=f'/tmp/g-{v}.png';pg.screenshot(path=f,omit_background=True)
            m=Image.open('/tmp/g-mes.png').getchannel('A').point(lambda q:255*(q>40)).getbbox();f=Image.open('/tmp/g-fin.png');t=f.getchannel('A').point(lambda q:255*(q>2)).getbbox()
            f.crop(t).save(f'img/n{k}.png');s=16
            B[k]=dict(w=(m[2]-m[0])/s,h=(m[3]-m[1])/s,dx=(m[0]-t[0])/s,dy=(m[1]-t[1])/s,W=(t[2]-t[0])/s,H=(t[3]-t[1])/s);print(k,B[k])
    json.dump(B,open('boites_n.json','w'))
