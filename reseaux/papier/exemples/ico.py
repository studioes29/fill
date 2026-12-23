from base import *
LG=(lambda t:t[t.index("LG='''")+6:].split("'''")[0])(open('/tmp/w/eph/eph.py').read())
K0,C0,L0,P0='#1B1A1D','#FF8A6B','#B8A4FF','#FBF7EF'
def ic(t,x,y,s=1.,k=K0,c=C0,l=L0,p=P0):
    """les supports, une même famille : boîte de 92"""
    S=lambda q,w:f'stroke="{q}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"'
    D={'site':f'<rect x="0" y="8" width="92" height="76" rx="12" fill="{k}"/><path d="M8 30h76v38a8 8 0 0 1-8 8H16a8 8 0 0 1-8-8z" fill="{p}"/><circle cx="16" cy="19" r="4" fill="{p}"/><circle cx="29" cy="19" r="4" fill="{p}"/><rect x="16" y="38" width="28" height="30" rx="3" fill="{l}"/><path d="M52 42h24M52 53h24M52 64h15" {S(k,5)}/>',
    'post':f'<rect x="4" y="0" width="84" height="92" rx="12" fill="{k}"/><rect x="12" y="8" width="68" height="54" rx="6" fill="{c}"/><path d="M12 56l20-22 15 15 10-10 23 23H18a6 6 0 0 1-6-6z" fill="{k}"/><circle cx="63" cy="24" r="8" fill="{p}"/><path d="M25 84c-7-5-11-9-11-14 0-7 8-8 11-2 3-6 11-5 11 2 0 5-4 9-11 14z" fill="{p}"/><path d="M48 75h26" {S(p,5)}/>',
    'story':f'<rect x="19" y="0" width="54" height="92" rx="12" fill="{k}"/><rect x="26" y="7" width="40" height="78" rx="6" fill="{l}"/><path d="M31 14h12M49 14h12" {S(k,4)}/><circle cx="46" cy="46" r="13" fill="{p}"/><path d="M42 39l12 7-12 7z" fill="{k}"/>',
    'agenda':f'<rect x="4" y="8" width="84" height="80" rx="12" fill="{k}"/><path d="M12 34h68v38a8 8 0 0 1-8 8H20a8 8 0 0 1-8-8z" fill="{p}"/><path d="M26 2v16M66 2v16" {S(k,8)}/>'+''.join(f'<rect x="{20+i*19}" y="{42+j*17}" width="12" height="10" rx="2" fill="{c if (i,j)==(2,1) else k}"/>' for i in range(3) for j in range(2)),
    'mail':f'<rect x="0" y="14" width="92" height="66" rx="12" fill="{k}"/><path d="M12 28l34 26 34-26" {S(p,7)}/><circle cx="80" cy="18" r="13" fill="{c}"/>',
    'lettre':f'<rect x="0" y="14" width="92" height="66" rx="10" fill="{k}"/><rect x="8" y="22" width="76" height="50" rx="5" fill="{p}"/><path d="M8 26l38 26 38-26" {S(k,6)}/>',
    'papier':f'<path d="M14 0h46l22 22v62a8 8 0 0 1-8 8H18a8 8 0 0 1-8-8V8a8 8 0 0 1 4-8z" fill="{k}"/><path d="M24 34h44M24 49h44M24 64h28" {S(p,6)}/><path d="M60 0v14a8 8 0 0 0 8 8h14z" fill="{l}"/>',
    'photo':f'<rect x="0" y="16" width="92" height="66" rx="13" fill="{k}"/><path d="M28 18l7-11h22l7 11z" fill="{k}"/><circle cx="46" cy="49" r="22" fill="{p}"/><circle cx="46" cy="49" r="13" fill="{c}"/><circle cx="78" cy="29" r="4.500" fill="{p}"/>',
    'ecran':f'<rect x="0" y="6" width="92" height="62" rx="10" fill="{k}"/><rect x="8" y="14" width="76" height="46" rx="4" fill="{l}"/><path d="M46 68v10M28 86l18-12 18 12" {S(k,7)}/><path d="M22 46l14-14 12 10 20-18" {S(k,6)}/>',
    'affiche':f'<rect x="12" y="4" width="68" height="88" rx="6" fill="{k}"/><rect x="19" y="11" width="54" height="74" rx="2" fill="{c}"/><circle cx="46" cy="38" r="15" fill="{k}"/><path d="M29 66h34M35 76h22" {S(k,6)}/><rect x="34" y="-3" width="24" height="13" fill="{l}"/>',
    'panneau':f'<rect x="0" y="6" width="92" height="54" rx="9" fill="{k}"/><path d="M18 60v32M74 60v32" {S(k,8)}/><path d="M16 24h60M16 40h38" stroke="{c}" stroke-width="9" stroke-dasharray="7 4"/>',
    'carte':f'<path d="M46 92C24 64 14 50 14 34a32 32 0 0 1 64 0c0 16-10 30-32 58z" fill="{k}"/><circle cx="46" cy="34" r="14" fill="{c}"/>',
    'presse':f'<rect x="0" y="10" width="78" height="76" rx="9" fill="{k}"/><path d="M78 30h14v44a12 12 0 0 1-14 12z" fill="{k}"/><rect x="11" y="22" width="26" height="24" rx="2" fill="{c}"/><path d="M46 26h20M46 41h20M12 59h54M12 73h40" {S(p,5.5)}/>',
    'radio':f'<path d="M16 26L70 2" {S(k,6)}/><rect x="0" y="22" width="92" height="66" rx="12" fill="{k}"/><circle cx="30" cy="55" r="19" fill="{l}"/><circle cx="30" cy="55" r="8" fill="{k}"/><path d="M60 42h20M60 55h20" {S(p,6)}/><circle cx="70" cy="72" r="6" fill="{c}"/>',
    'horaire':f'<circle cx="46" cy="46" r="46" fill="{k}"/><circle cx="46" cy="46" r="35" fill="{p}"/><path d="M46 24v22l15 11" {S(k,8)}/>',
    'plus':f'<circle cx="46" cy="46" r="34" fill="{k}"/><path d="M46 31v30M31 46h30" {S(p,8)}/>'}
    return f'<g transform="translate({x} {y}) scale({s})">{D[t]}</g>'
def rangs(R,x,y,dy=122,k=K0,fs=36,s=1.,mono=None,**pal):
    """[(support, où, phrase)] : un dessin, le nom du support, la phrase à publier"""
    h='';g=''
    for i,r in enumerate(R):
        yy=y+i*dy;g+=ic(r[0],x,yy,s,k=k,**pal);tx=x+92*s+26*s
        h+=f'<b class="x" style="left:{tx}px;top:{yy+2*s}px;font-size:{fs}px;line-height:1.1;letter-spacing:-.04em;color:{k}">{r[1]}</b><p class="x" style="left:{tx}px;top:{yy+2*s+fs*1.17}px;font:500 {fs*1.02:.1f}px/1.2 It;letter-spacing:-.025em;color:{k}">{r[2]}</p>'
    return h,g
SV=lambda x,w=W,h=H:f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}">{x}</svg>'
LOGO=lambda k='#1A1A1A',l='#B8A4FF',c='#FF8A6B':LG.replace('{K}',k).replace('{L}',l).replace('{C}',c)
