"""Full phone-width debug pass. Serve the repo on localhost:8765 (threaded), then:
   python3 debug.py OUT.json page1.html page2.html ...   (at most 2 at once on 2 CPUs)"""
import sys,json
from playwright.sync_api import sync_playwright
out=open(sys.argv[1],'a'); pages=sys.argv[2:]
CHECK=r"""(()=>{
 const W=innerWidth, R={};
 const t=document.body.innerText;
 R.raw=(t.match(/\\\(|\\\)|\\\[|\\\]/g)||[]).length;
 R.merr=[...document.querySelectorAll('[data-mml-node="merror"]')].map(e=>e.getAttribute('data-mjx-error')||e.textContent).slice(0,4);
 R.red=[...document.querySelectorAll('mjx-container')].filter(c=>c.querySelector('[fill="red"]')).map(c=>(c.querySelector('mjx-assistive-mml')?.textContent||'').slice(0,40)).slice(0,4);
 R.n=document.querySelectorAll('mjx-container').length;
 R.pageW=document.documentElement.scrollWidth;
 const scrollable=e=>{for(let p=e.parentElement;p;p=p.parentElement){const o=getComputedStyle(p).overflowX;if(o==='auto'||o==='scroll'||o==='hidden')return true}return false};
 const over=[];
 for(const e of document.querySelectorAll('body *')){
   if(e.closest('mjx-container')&&e.tagName!=='MJX-CONTAINER')continue;
   const r=e.getBoundingClientRect(); if(!r.width||r.right<=W+2)continue;
   if(getComputedStyle(e).position==='fixed')continue;
   if(scrollable(e))continue;
   over.push((e.tagName+'.'+(e.className&&e.className.baseVal===undefined?e.className:'')).slice(0,40)+' '+Math.round(r.right)+' '+(e.innerText||'').slice(0,40).replace(/\s+/g,' '));
   if(over.length>5)break;}
 R.over=over;
 R.brokenImg=[...document.images].filter(i=>i.complete&&!i.naturalWidth).map(i=>i.src.slice(-50));
 R.emptyFig=[...document.querySelectorAll('[id^="fig"]')].filter(d=>d.tagName==='DIV'&&!d.children.length&&!d.textContent.trim()).map(d=>d.id).slice(0,6);
 R.font=document.fonts.check('16px Inter');
 return R})()"""
with sync_playwright() as p:
    launch=lambda: p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-dev-shm-usage'])
    b=launch()
    for u in pages:
        ev={'err':[],'bad':[],'con':[]}
        try: ctx=b.new_context(viewport={'width':392,'height':800},device_scale_factor=1)
        except Exception: b=launch(); ctx=b.new_context(viewport={'width':392,'height':800})
        ctx.route('**/*youtube*/**',lambda r:r.abort())
        ctx.route(lambda url: 'googleapis' in url or 'gstatic' in url, lambda r:(ev['bad'].append('GOOGLE '+r.request.url[-50:]),r.abort()))
        pg=ctx.new_page()
        pg.on('pageerror',lambda e:ev['err'].append(str(e)[:160]))
        pg.on('response',lambda r: ev['bad'].append(f"{r.status} {r.url[-70:]}") if r.status>=400 else None)
        pg.on('console',lambda m: ev['con'].append(m.text[:160]) if m.type=='error' and 'ERR_FAILED' not in m.text else None)
        try:
            pg.goto('http://localhost:8765/'+u,wait_until='load',timeout=60000)
            if pg.evaluate("!!document.querySelector('script[src*=tex-svg]')"):
                pg.wait_for_function('window.MathJax&&MathJax.startup&&MathJax.startup.promise',timeout=60000)
                pg.evaluate('MathJax.startup.promise')
            pg.wait_for_timeout(500)
            r=pg.evaluate(CHECK)
            # interactions
            x=pg.query_selector('a.xref')
            if x:
                x.scroll_into_view_if_needed(); x.click(); pg.wait_for_timeout(700)
                r['recall']=pg.evaluate("(()=>{const c=document.querySelector('.rcard');if(!c)return 'no card';return c.innerText.length>20?'ok':'empty card'})()")
                pg.evaluate("history.replaceState(null,'',location.pathname)")
            tg=pg.query_selector('button.sd-bar')
            if tg:
                try:
                    tg.click(timeout=3000); pg.wait_for_timeout(800)
                    pg.click('.sd-tabs button[data-m=all]',timeout=3000); pg.wait_for_timeout(800)
                    r['symbar']=pg.evaluate("(()=>{const l=document.querySelector('.sd-list');const n=l.querySelectorAll('mjx-container').length;const red=l.querySelectorAll('[fill=red],[data-mml-node=merror]').length;const raw=l.innerText.split('\\\\(').length-1;const b=document.querySelector('.sd-body').getBoundingClientRect();return (n?'ok':'EMPTY')+(red?' RED':'')+(raw?' RAW':'')+(b.height<20?' HIDDEN':'')+(b.right>innerWidth+2?' OVERFLOW':'')})()")
                except Exception as e: r['symbar']='click failed '+str(e)[:60]
            for d in pg.query_selector_all('details:not([open])')[:3]:
                try: d.evaluate('e=>e.open=true')
                except Exception: pass
            pg.wait_for_timeout(200)
        except Exception as e:
            r={'fail':str(e)[:150]}
        r.update(ev); r['p']=u
        out.write(json.dumps(r)+'\n'); out.flush()
        try: ctx.close()
        except Exception: pass
    b.close()
