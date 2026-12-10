"""Phone-width check: diagram labels that stick out of their drawing or the screen, blank graphs, empty figure slots."""
import sys,json
from playwright.sync_api import sync_playwright
JS="""()=>{const W=innerWidth,o=[];
 for(const s of document.querySelectorAll('svg.fbd, .figure svg')){if(s.closest('mjx-container'))continue;const box=(s.closest('[id]')||s).getBoundingClientRect();
   for(const t of s.querySelectorAll('text')){const r=t.getBoundingClientRect();if(!r.width)continue;if(r.right>Math.min(W,box.right)+2||r.left<Math.max(0,box.left)-2)o.push('label:'+(s.closest('[id]')||{}).id+':'+t.textContent.slice(0,24));}}
 for(const c of document.querySelectorAll('canvas')){let d=false;try{const g=c.getContext('2d'),x=g.getImageData(0,0,c.width,c.height).data;for(let i=3;i<x.length;i+=4*37)if(x[i]){d=true;break}}catch(e){d=true}if(!d)o.push('blank canvas:'+c.id);}
 for(const d of document.querySelectorAll('div[id^=fig]'))if(!d.children.length&&!d.textContent.trim())o.push('empty:'+d.id);
 return o}"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-dev-shm-usage'])
    for u in sys.argv[1:]:
        ctx=b.new_context(viewport={'width':392,'height':800});pg=ctx.new_page()
        try:
            pg.goto('http://localhost:8765/'+u,wait_until='load',timeout=60000);pg.wait_for_timeout(1500)
            pg.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)");pg.evaluate("dispatchEvent(new Event('resize'))");pg.wait_for_timeout(700)
            r=pg.evaluate(JS)
        except Exception as e: r=['FAIL '+str(e)[:60]]
        if r: print(u,r[:8],flush=True)
        ctx.close()
    b.close()
