# la conversation de l'Espace Fill : memes regles que client.css (.mgc, .bu.mo0, .ec)
import asyncio,json
from playwright.async_api import async_playwright
D='/home/claude/v7/tc/'
LOGO2='<svg viewBox="500 20 860 720"><g fill="none" stroke-width="104" stroke-linecap="round" stroke-linejoin="round"><path stroke="#B8A4FF" d="M560 655C590 540 672 260 732 144C762 74 854 59 860 120C866 234 800 400 660 570C630 620 640 668 710 664C750 662 763 640 788 600"/><path stroke="#FF8A6B" d="M788 600C818 540 900 260 960 144C990 74 1082 59 1088 120C1094 234 1028 400 888 570C858 620 868 668 938 664C1038 660 1088 615 1188 612C1258 610 1288 600 1318 575"/></g></svg>'
ic=lambda p:f'<svg class="i" viewBox="0 0 24 24">{p}</svg>'
CSS='''@font-face{font-family:Br;font-weight:200 800;src:url(file:///home/claude/v7/tc/br.woff2)}@font-face{font-family:It;font-weight:100 900;src:url(file:///home/claude/v7/tc/it.woff2)}
*{margin:0;padding:0;box-sizing:border-box}:root{--e:#1A1A1A;--s:#F8F5F2;--l:#B8A4FF}body{width:292px;font:17px/1.42 It;color:var(--e);-webkit-font-smoothing:antialiased;background:#fff}
.i{width:1.2em;height:1.2em;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round;display:block}
.mgc{display:flex;align-items:flex-end;background:#fff;padding:6px;width:292px}.mgc>button{width:48px;height:48px;border-radius:50%;display:grid;place-items:center;flex:none;font-size:20px;border:0;background:none;color:inherit}
.mgc .rd{background:var(--e);color:var(--s)}.gd0{flex:1;min-width:0;padding:12px 4px;line-height:24px;white-space:pre-wrap;min-height:48px}.ph{opacity:.6}.c{display:inline-block;width:1.4px;height:19px;margin:0 -1.4px 0 0;vertical-align:-4px;background:var(--e)}
.bu{display:block;width:248px;background:var(--e);color:var(--s);padding:18px 20px 20px;}.bu header{display:flex;gap:12px;align-items:center;margin-bottom:12px}.bu header>i{width:42px;height:42px;border-radius:50%;background:var(--l);color:var(--e);display:grid;place-items:center;font:800 18px/1 Br;flex:none}
.bu header b{display:block;font-weight:700;line-height:1.2}.bu header small{display:block;font-size:15px;opacity:.68}
.ec{display:inline-flex;gap:12px;align-items:center;padding:14px 20px 14px 14px;background:#fff}.ec>i{width:38px;height:38px;border-radius:50%;background:var(--e);display:grid;place-items:center}.ec>i svg{width:62%;display:block}.ec>span{display:flex;gap:6px}.ec span i{width:9px;height:9px;border-radius:50%;background:var(--e)}'''
MS={'1':('Nolwenn','Mairie de Lanvizec','La fête du port, c’est|les 17 et 18 juillet.|Il faut l’annoncer.','#B8A4FF'),'2':('Anne','Serres Rouvel','On ouvre nos portes|samedi 22 mai.|Il faut le faire savoir.','#FF8A6B')}
TR=ic('<path d="M20 11.5l-8.2 8.2a5 5 0 0 1-7.1-7.1l8.7-8.7a3.4 3.4 0 0 1 4.8 4.8l-8.700 8.700a1.700 1.700 0 0 1-2.400-2.400l7.900-7.900"/>');FL=ic('<path d="M5 12h14M13 6l6 6-6 6"/>')
async def go():
    async with async_playwright() as pw:
        b=await pw.chromium.launch();p=await b.new_page(viewport={'width':292,'height':400},device_scale_factor=5);await p.set_content(f'<style>{CSS}</style><div id=x></div>');await p.goto('file:///home/claude/v7/tc/vide.html')
        await p.set_content(f'<style>{CSS}</style><div id=x></div>');inf={}
        async def pr(h,sel,n):
            await p.evaluate('h=>{document.getElementById("x").innerHTML=h}',h);await p.evaluate('document.fonts.ready');await p.locator(sel).screenshot(path=D+n+'.png')
        for k,(nom,org,t,c) in MS.items():
            await pr(f'<div class="bu"><header><i style="background:{c}">{nom[0]}</i><p><b>{nom}</b><small>{org}</small></p></header><p>{t.replace('|','<br>')}</p></div>','.bu',f'b{k}')
            # coupes naturelles, comme les ferait la largeur du champ
            for n in range(len(t)+1):
                for cu in(1,0) if n in(0,len(t)) else (1,):
                    # le mot en cours passe a la ligne des son debut : on reserve sa largeur
                    r=t[n:].replace('|',' ').split(' ')[0] if n and t[n-1] not in' |' else ''
                    x=f'{t[:n].replace('|',chr(10))}{"<i class=c></i>" if cu else ""}<span style="visibility:hidden">{r}</span>' if n else f'{"<i class=c></i>" if cu else ""}<span class="ph">Votre demande</span>'
                    await pr(f'<div class="mgc"><button>{TR}</button><div class="gd0">{x}</div><button class="rd">{FL}</button></div>','.mgc',f'c{k}_{n:02d}_{cu}')
            await pr(f'<div class="mgc"><button>{TR}</button><div class="gd0">{t.replace('|',chr(10))}</div><button class="rd" style="transform:scale(.88)">{FL}</button></div>','.mgc',f'c{k}_ap')
            open(D+f't{k}.txt','w').write(t)
        import math
        for i in range(24):      # keyframes ec : 1 s, alternate, decales de .2 s
            h=''.join(f'<i style="opacity:{.25+.75*(.5-.5*math.cos(2*math.pi*(i/24-j*.14))):.3f};transform:translateY({-2.5*(.5-.5*math.cos(2*math.pi*(i/24-j*.14))):.2f}px)"></i>' for j in range(3));await pr(f'<div class="ec"><i>{LOGO2}</i><span>{h}</span></div>','.ec',f'e_{i:02d}')
        json.dump({k:len(v[2]) for k,v in MS.items()},open(D+'n.json','w'));await b.close()
asyncio.run(go())
