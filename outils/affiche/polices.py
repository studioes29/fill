import os,glob,shutil,base64
from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
U="U+20-7E,U+A0-FF,U+152,U+153,U+178,U+2019,U+20AC,U+2026,U+201C,U+201D"
def sub(src,dst,axes=None):
    f=TTFont(src);f.flavor=None
    if axes:f=instancer.instantiateVariableFont(f,axes)
    o=subset.Options();o.flavor='woff2';o.layout_features=['kern','liga','ccmp','locl','mark','mkmk'];s=subset.Subsetter(o);s.populate(unicodes=subset.parse_unicodes(U));s.subset(f);f.flavor='woff2';f.save(dst);return os.path.getsize(dst)
N='node_modules/@fontsource/';V='node_modules/@fontsource-variable/'
L={'Dela':'dela-gothic-one/files/dela-gothic-one-latin-400-normal','Capra':'caprasimo/files/caprasimo-latin-400-normal','Bowl':'bowlby-one/files/bowlby-one-latin-400-normal','Shrik':'shrikhand/files/shrikhand-latin-400-normal','Chango':'chango/files/chango-latin-400-normal','Abril':'abril-fatface/files/abril-fatface-latin-400-normal','Bagel':'bagel-fat-one/files/bagel-fat-one-latin-400-normal','Rub':'rubik/files/rubik-latin-900-normal','Anton':'anton/files/anton-latin-400-normal','Lime':'limelight/files/limelight-latin-400-normal','Gas':'gasoek-one/files/gasoek-one-latin-400-normal','Alfa':'alfa-slab-one/files/alfa-slab-one-latin-400-normal','Titan':'titan-one/files/titan-one-latin-400-normal'}
c=''
for k,p in L.items():
    n=sub(N+p+'.woff2',f'f/{k}.woff2');print(k,n);c+=f"@font-face{{font-family:{k};src:url(f/{k}.woff2)}}\n"
a=V+'archivo/files/archivo-latin-standard-normal.woff2'
for k,ax in(('T5',{'wdth':100,'wght':520}),('T7',{'wdth':100,'wght':700}),('X8',{'wdth':125,'wght':800}),('C8',{'wdth':75,'wght':800})):
    n=sub(a,f'f/{k}.woff2',ax);print(k,n);c+=f"@font-face{{font-family:{k};src:url(f/{k}.woff2)}}\n"
b=V+'anybody/files/anybody-latin-standard-normal.woff2'
for w in(50,75,100,125,150):
    n=sub(b,f'f/N{w}.woff2',{'wdth':w,'wght':900});print(w,n);c+=f"@font-face{{font-family:N{w};src:url(f/N{w}.woff2)}}\n"
open('f.css','w').write(c)
