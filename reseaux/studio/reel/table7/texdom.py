# faces des dominos de la story Saisons : une petite chaise, puis toute la saison
import re,os,cv2,sys
from playwright.sync_api import sync_playwright
s=open('/home/claude/r4/tex4.py').read();FF=re.search(r"^FF=.*$",s,re.M);exec("_=1;src=open('/home/claude/bilan/v5/cards.py').read()\n"+FF[0]) if FF else None
I='file:///home/claude/ps/s_bat/img/';PH='file:///home/claude/ps/s_liv/ph/'
Y,V,B_,R_,K='#F9BE3C','#0E3B32','#A6D5EA','#E2322B','#F6EAD2'
CSS=FF_=FF.replace('url(','url(../')+"@font-face{font-family:T;src:url(file:///home/claude/ps/s_bat/fonts/sansita-latin-900-normal.woff2)}*{margin:0;box-sizing:border-box}.k{position:relative;width:1080px;height:1687px;overflow:hidden}.k>*{position:absolute}img{display:block}.t{font:900 220px/.9 T;letter-spacing:-.012em;white-space:nowrap}.h{font:900 420px/.8 T;letter-spacing:-.02em}"
G,P=1565/2568,1040/1745
def im(f,x,y,h,r,st=''):return f'<img src="{I}{f}.png" style="left:{x}px;top:{y}px;height:{h}px;width:{h*r:.0f}px;{st}">'
def om(cx,y,w):return f'<img src="{I}ombre.png" style="left:{cx-w/2}px;top:{y-w*.07}px;width:{w}px;height:{w*.14}px;opacity:.55">'
def t(txt,x,y,c,fs=220):return f'<div class=t style="left:{x}px;top:{y}px;color:{c};font-size:{fs}px">{txt}</div>'
def h15(x,y,c,fs=430,n='15'):return f'<div class=h style="left:{x}px;top:{y}px;color:{c};font-size:{fs}px">{n}</div>'
M=84
F={
# la carte du studio ouvre et ferme
'd00':('#1b1816',"<div class=w data-x=1 style=\"white-space:nowrap;left:80px;top:92px;font:800 268px/.92 B;letter-spacing:-.02em;font-variant-ligatures:none;color:#F3E9DA\">Il su<span style=\"letter-spacing:.035em\">ff</span>it<br>d’une<br>idée.</div>"),
'd01':(Y,om(560,1010,640)+im('petite',330,170,860,P)),
'd02':(B_,h15(76,262,V,560)+im('petite',748,262,440,P)),
'd03':(V,h15(60,340,K,470,'20')+im('grande',575,150,740,G)+f'<div class=h style="left:735px;top:245px;color:{K};font-size:235px">30</div>'),
'd04':(Y,''.join(im('petite',68+171*c,70+258*r,205,P) for r in range(7) for c in range(6))),
'd05':(B_,t('Oust,<br>le loup !',M,84,V,214)+im('petite',170,790,1080,P)+im('loup',395,520,850,834/1250)),
'd06':(V,t('Les Marées<br>basses',M,84,K,198)+im('grande',110,520,600,G,'transform:rotate(-14deg)')+im('grande',370,470,600,G,'transform:rotate(2deg)')+im('grande',640,540,600,G,'transform:rotate(15deg)')+im('canot',-60,930,660,2120/1168)),
'd07':(B_,t('Le Bal<br>des moufles',M,84,V,190)+im('moufle-rose',-90,640,760,1197/950,'transform:rotate(-62deg)')+im('moufle-fleurs',210,930,620,2004/1049,'transform:rotate(-90deg)')),
'd08':(V,t('Dernier car<br>pour Kerlaouen',M,84,K,140)+im('car',-70,470,930,1963/1503)+''.join(im('grande',66+164*i,1430,230,G) for i in range(6))),
'd09':(B_,t('Petit Phare',M,84,V,192)+im('phare',60,350,1400,1849/2460)+im('petite',690,1000,600,P)),
'd10':(V,t('Madame<br>Personne',M,84,K,222)+om(520,1660,900)+im('grande',130,560,1110,G)+im('tel',345,750,350,1568/899)),
'd11':(Y,t('La Petite<br>Scène',M,84,V,250)+om(560,1650,950)+im('grande',190,560,1090,G)+im('petite',545,765,335,P)),
'd12':('#1b1816',"<div class=w data-x=1 style=\"white-space:nowrap;left:80px;top:92px;font:800 318px/.92 B;letter-spacing:-.045em;color:#F3E9DA\">Le reste<br>suit.</div><div style=\"left:88px;top:760px;font:700 84px/1 B;letter-spacing:-.045em;color:#F3E9DA\">Studio ES</div>"),
}
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1080,'height':1687})
    for n,(bg,h) in F.items():
        if sys.argv[1:] and n not in sys.argv[1:]:continue
        open('dom/_.html','w').write(f'<!doctype html><meta charset=utf-8><style>{CSS}</style><div class=k style="background:{bg};z-index:0">{h}</div>');pg.goto('file:///home/claude/r4/dom/_.html');pg.evaluate('document.fonts.ready');pg.wait_for_timeout(250);pg.evaluate('''()=>{for(const e of document.querySelectorAll(".t,.w")){const f=parseFloat(getComputedStyle(e).fontSize),w=e.offsetWidth;e.style.fontSize=(f*Math.min(e.dataset.x?9:1.0,912/w))+"px"}}''');pg.screenshot(path=f'dom/{n}.png')
