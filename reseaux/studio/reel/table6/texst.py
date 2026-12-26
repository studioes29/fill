s=open('/home/claude/r4/tex4.py').read().split("only=sys.argv[1:]\nwith")
exec(s[0])
C.clear()
# versos : le travail devant, la reponse au dos
def verso(n,m,titre,detail,prix,av='',ap='',t=390,url=False):
    lav=m=='fill';sy='' if lav else f"<i class=sy style=\"background-image:url(src/sy_{m}.png)\"></i>"
    css=("i.sy{position:absolute;right:14px;top:10px;width:330px;height:330px;background-size:cover;mix-blend-mode:lighten}h2{position:absolute;margin:0;left:80px;top:88px;font:800 142px/.98 B;letter-spacing:-.05em}"
     ".bas{position:absolute;left:80px;bottom:96px;right:60px}.bas b{display:block;font:800 %dpx/.80 B;letter-spacing:-.065em;margin-left:-.035em;white-space:nowrap}.bas small{display:block;font:600 84px/1 I;letter-spacing:-.035em;margin:0 0 44px}.bas small.ap{margin:52px 0 0}p{margin:0 0 84px;font:500 72px/1.2 I;letter-spacing:-.03em}"%t)
    if lav:css+=".k{color:#171413!important}"
    carte(n,f"{sy}<h2>{titre}</h2><div class=bas><p>{detail}</p>{f'<small>{av}</small>' if av else ''}<b>{prix}</b>{f'<small class=ap>{ap}</small>' if ap else ''}</div>",css,'#B9A6F5' if lav else '#1f1b19')
def fin(n,m,l1,l2='Devis<br>sous 48 heures',url='studioes.fr'):
    lav=m=='fill';sy='' if lav else f"<i class=sy style=\"background-image:url(src/sy_{m}.png)\"></i>"
    css="i.sy{position:absolute;right:20px;top:16px;width:400px;height:400px;background-size:cover;mix-blend-mode:lighten}.bas{position:absolute;left:80px;bottom:112px;right:40px}h2{margin:0 0 70px -8px;font:800 250px/.9 B;letter-spacing:-.06em}p{margin:0 0 150px;font:600 92px/1.14 I;letter-spacing:-.035em}b{display:block;font:800 %dpx/.8 B;letter-spacing:-.05em}"%(150 if not lav else 136)
    if lav:css+=".k{color:#171413!important}"
    carte(n,f"{sy}<div class=bas><h2>{l1}</h2><p>{l2}</p><b>{url}</b></div>",css,'#B9A6F5' if lav else '#1f1b19')
def fiche(n,m,grille,titre,detail,prix,av='',ap='',t=300,hi=800):
    """grille : [(image, x, y, l, h en %, position)] en haut, puis titre, detail, prix"""
    lav=m=='fill';g=''.join(f'<i style="left:{x}%;top:{y}%;width:calc({l}% - 10px);height:calc({h}% - 10px);background-image:url({f});background-position:{q}"></i>' for f,x,y,l,h,q in grille)
    css=(".im{position:absolute;left:22px;right:22px;top:22px;height:%dpx;border-radius:54px;overflow:hidden}.im div{position:absolute;left:0;top:0;width:calc(100%% + 10px);height:calc(100%% + 10px)}.im i{position:absolute;background-size:cover;border-radius:10px}.ht{position:absolute;left:80px;top:%dpx}h2{margin:0 0 38px -6px;font:800 146px/.96 B;letter-spacing:-.05em}"%(hi,hi+82)
     +".bas{position:absolute;left:80px;bottom:92px;right:50px}.lg{display:flex;align-items:flex-end;gap:34px}.lg b{font:800 %dpx/.76 B;letter-spacing:-.065em;margin-left:-.035em;white-space:nowrap}.lg small{font:600 74px/.9 I;letter-spacing:-.035em}p{margin:0;font:500 68px/1.22 I;letter-spacing:-.03em}"%t)
    if lav:css+=".k{color:#171413!important}"
    carte(n,f"<div class=im><div>{g}</div></div><div class=ht><h2>{titre}</h2><p>{detail}</p></div><div class=bas><div class=lg>{f'<small>{av}</small>' if av else ''}<b>{prix}</b>{f'<small>{ap}</small>' if ap else ''}</div></div>",css,'#B9A6F5' if lav else '#1f1b19')
Q=lambda n:'file:///home/claude/repos/site/p/'+n+'.jpg'
fiche('v_ph1','photo',[(Q('fatal-bazooka-4'),0,0,100,100,'60% 60%')],'Soirée','Un concert ou une<br>demi-journée sur place','350 €')
fiche('v_ph2','photo',[(Q('pub-petites-folies-8'),0,0,100,56,'50% 60%'),(Q('pub-festidreuz-4'),0,56,33.33,44,'50% 60%'),(Q('pub-eucalyptus-11'),33.33,56,33.33,44,'40% 50%'),(Q('pub-petites-folies-17'),66.66,56,33.34,44,'50% 45%')],'Festival','Prise de vue, traitement<br>et trajet compris','550 €',ap='par jour')
fiche('v_ph3','photo',[(Q(f'matmatah-{k}'),25*(a%4),50*(a//4),25,50,'50% 35%') for a,k in enumerate((1,7,2,10,5,8,9,4))],'Livraison','Le soir même en option,<br>pour vos réseaux','3 jours',av='sous',t=280)
fin('v_ph0','photo','Votre<br>date')
exec("only=sys.argv[1:]\nwith sync_playwright"+open("tex4.py").read().rsplit("with sync_playwright",1)[1])
