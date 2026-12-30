import re,base64,json
b=lambda f:base64.b64encode(open(f,'rb').read()).decode()
c=re.sub(r'url\((f/[^)]+)\)',lambda m:f"url(data:font/woff2;base64,{b(m.group(1))})",open('f.css').read())
c+="@font-face{font-family:BR;font-weight:200 800;src:url(data:font/woff2;base64,%s)}@font-face{font-family:IT;font-weight:100 900;src:url(data:font/woff2;base64,%s)}@font-face{font-family:UR;font-style:italic;font-weight:100 900;src:url(data:font/woff2;base64,%s)}"%(b('f/br.woff2'),b('f/it.woff2'),b('f/ur-i.woff2'))
E=json.load(open('evts.json'));V=json.load(open('var.json'))
E=[E[i]+[v] for i,v in V]
s=open('src.html').read().replace('/*FONTS*/',c).replace('/*MOTEUR*/',open('moteur.js').read()+open('mondes.js').read().replace("</","<\\/")).replace('/*EVTS*/',json.dumps(E,ensure_ascii=False))
open('index.html','w').write(s);print(len(s))
