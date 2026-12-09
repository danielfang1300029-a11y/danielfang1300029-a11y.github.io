import sys,json
from playwright.sync_api import sync_playwright
out=open(sys.argv[1],'a'); pages=sys.argv[2:]
JS=open('/tmp/rscan.py').read().split('r=pg.evaluate(r"""')[1].split('""")')[0]
with sync_playwright() as p:
    def launch():
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-dev-shm-usage'])
        return b
    b=launch()
    for u in pages:
        ev={'err':[],'bad':[],'con':[]}
        try:
            ctx=b.new_context(viewport={'width':1000,'height':800})
        except Exception:
            b=launch(); ctx=b.new_context(viewport={'width':1000,'height':800})
        for h in ['**/fonts.googleapis.com/**','**/fonts.gstatic.com/**','**/*youtube*/**']: ctx.route(h,lambda r:r.abort())
        pg=ctx.new_page()
        pg.on('pageerror',lambda e:ev['err'].append(str(e)[:160]))
        pg.on('response',lambda r: ev['bad'].append(f"{r.status} {r.url[-70:]}") if r.status>=400 else None)
        pg.on('console',lambda m: ev['con'].append(m.text[:160]) if m.type=='error' and 'ERR_FAILED' not in m.text else None)
        try:
            pg.goto('http://localhost:8765/'+u,wait_until='domcontentloaded',timeout=60000)
            if pg.evaluate("!!document.querySelector('script[src*=tex-svg]')"):
                pg.wait_for_function('window.MathJax&&MathJax.startup&&MathJax.startup.promise',timeout=60000)
                pg.evaluate('MathJax.startup.promise')
            pg.wait_for_timeout(500)
            r=pg.evaluate("("+JS.strip()+")")  if False else pg.evaluate(JS)
        except Exception as e:
            r={'fail':str(e)[:150]}
        r.update(ev); r['p']=u
        out.write(json.dumps(r)+'\n'); out.flush()
        try: ctx.close()
        except Exception: pass
    b.close()
