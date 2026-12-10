"""Open pages in Chrome and list graph canvases never drawn and figure slots left empty."""
import sys,json
from playwright.sync_api import sync_playwright
pages=sys.argv[1:]
JS="""()=>{const out=[];
 for(const c of document.querySelectorAll('canvas')){ if(c.closest('mjx-container'))continue;
   let drawn=false; try{const g=c.getContext('2d');const d=g.getImageData(0,0,c.width,c.height).data;for(let i=3;i<d.length;i+=4*37){if(d[i]){drawn=true;break}}}catch(e){drawn=true}
   if(!drawn) out.push('canvas#'+(c.id||'?'));}
 for(const d of document.querySelectorAll('div[id^=fig],div[id^=cv]')){ if(!d.children.length&&!d.textContent.trim()) out.push('div#'+d.id);}
 return out}"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-dev-shm-usage'])
    for u in pages:
        ctx=b.new_context(viewport={'width':1000,'height':900}); pg=ctx.new_page()
        try:
            pg.goto('http://localhost:8765/'+u,wait_until='load',timeout=60000); pg.wait_for_timeout(1500)
            # open all details so lazily drawn figures get a chance
            pg.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)"); pg.wait_for_timeout(800)
            pg.evaluate("dispatchEvent(new Event('resize'))"); pg.wait_for_timeout(600)
            r=pg.evaluate(JS)
        except Exception as e: r=['FAIL '+str(e)[:80]]
        print(u, r if r else 'ok', flush=True); ctx.close()
    b.close()
