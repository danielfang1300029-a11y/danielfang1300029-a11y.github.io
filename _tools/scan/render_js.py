import sys,json
from playwright.sync_api import sync_playwright
out=open(sys.argv[1],'w'); pages=sys.argv[2:]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    ctx=b.new_context(viewport={'width':1000,'height':800})
    ctx.route('**/fonts.googleapis.com/**',lambda r:r.abort()); ctx.route('**/fonts.gstatic.com/**',lambda r:r.abort())
    ctx.route('**/*youtube*/**',lambda r:r.abort())
    pg=ctx.new_page()
    ev={'err':[],'bad':[],'con':[]}
    pg.on('pageerror',lambda e:ev['err'].append(str(e)[:160]))
    pg.on('response',lambda r: ev['bad'].append(f"{r.status} {r.url[-70:]}") if r.status>=400 else None)
    pg.on('console',lambda m: ev['con'].append(m.text[:160]) if m.type=='error' and 'net::ERR_FAILED' not in m.text else None)
    for u in pages:
        for k in ev: ev[k].clear()
        try:
            pg.goto('http://localhost:8765/'+u,wait_until='load',timeout=30000)
            has=pg.evaluate("!!document.querySelector('script[src*=tex-svg]')")
            if has:
                pg.wait_for_function('window.MathJax&&MathJax.startup&&MathJax.startup.promise',timeout=20000)
                pg.evaluate('MathJax.startup.promise')
            pg.wait_for_timeout(400)
            r=pg.evaluate(r"""(()=>{
              const t=document.body.innerText; 
              const raw=(t.match(/\\\(|\\\)|\\\[|\\\]/g)||[]).length;
              const merr=[...document.querySelectorAll('[data-mml-node="merror"]')].map(e=>e.getAttribute('data-mjx-error')||e.textContent).slice(0,5);
              const red=[...document.querySelectorAll('mjx-container [fill="red"], mjx-container [stroke="red"]')].length;
              const undef=[...document.querySelectorAll('mjx-container [data-mml-node="mtext"][fill="red"], mjx-container g[fill="red"] [data-c]')].length;
              const redtxt=[...document.querySelectorAll('mjx-container')].filter(c=>c.querySelector('[fill="red"]')).map(c=>{const m=c.querySelector('mjx-assistive-mml');return (m?m.textContent:'').slice(0,40)}).slice(0,4);
              return {raw,merr,red,redtxt,n:document.querySelectorAll('mjx-container').length}
            })()""")
        except Exception as e:
            r={'fail':str(e)[:150]}
        r.update({k:list(v) for k,v in ev.items()}); r['p']=u
        out.write(json.dumps(r)+'\n'); out.flush()
    b.close()
