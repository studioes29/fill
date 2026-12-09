import sys
from outil import *
JS_CLIC = """(c)=>{const L=[...document.querySelectorAll('main *, [role=dialog] *, body *')].filter(e=>{const r=e.getBoundingClientRect();return r.width>30&&getComputedStyle(e).cursor==='pointer'&&(e.innerText||e.getAttribute('aria-label')||'').trim().replace(/\\s+/g,' ').startsWith(c)});const e=L[L.length-1];if(!e)return null;e.scrollIntoView({block:'center'});const r=e.getBoundingClientRect();e.click();return [Math.round(r.left+r.width/2),Math.round(r.top+r.height/2)]}"""
PT = """[...document.querySelectorAll('body *')].filter(e=>{const r=e.getBoundingClientRect();return r.width>40&&r.height>10&&r.top>40&&r.top<2600&&getComputedStyle(e).cursor==='pointer'&&e.children.length<4}).map(e=>(e.innerText||e.getAttribute('aria-label')||'').trim().replace(/\\s+/g,' ').slice(0,30)).filter(Boolean).filter((v,i,a)=>a.indexOf(v)===i).slice(0,45).join(' | ')"""
def run(nom, url, etapes, port):
    s = serveur('/home/claude/fill', port); F = []; taps = {}
    try:
        with sync_playwright() as p:
            b = navigateur(p); cx = mobile(b); pg = cx.new_page()
            for h in ['**/*goatcounter*', '**/gc.zgo.at/**', '**/*supabase.co/**']: pg.route(h, lambda r: r.abort())
            pg.goto('http://localhost:%d%s' % (port, url)); pg.wait_for_timeout(2500); pg.add_style_tag(content='.hd-prog,.toast,.haut{display:none!important}')
            def cap(n):
                f = 'cap/%s-%s.png' % (nom, n); pg.screenshot(path=f); F.append(f)
            cap('00')
            for k, e in enumerate(etapes):
                if e.startswith('y='): pg.evaluate("window.scrollTo(0,%s)" % e[2:]); pg.evaluate("document.querySelectorAll('*').forEach(x=>{if(x.scrollHeight>x.clientHeight+80&&getComputedStyle(x).overflowY!='visible'&&x!==document.documentElement&&x!==document.body)x.scrollTop=%s})" % e[2:])
                elif e.startswith('dy='): pg.mouse.wheel(0, int(e[3:]))
                else: taps['%02d' % (k + 1)] = pg.evaluate(JS_CLIC, e); print('clic', e, taps['%02d' % (k + 1)])
                pg.wait_for_timeout(900); cap('%02d' % (k + 1))
            print('OPTIONS', pg.evaluate(PT)[:1100])
            planche(F, 'cap/x-%s.jpg' % nom, larg=190, col=10); b.close()
    finally: s.terminate()
    import json; json.dump(taps, open('cap/%s-taps.json' % nom, 'w'))
if __name__ == '__main__':
    run(sys.argv[1], sys.argv[2], sys.argv[3].split('|') if len(sys.argv) > 3 and sys.argv[3] else [], int(sys.argv[4]) if len(sys.argv) > 4 else 8810)
