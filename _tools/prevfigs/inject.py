"""Inject the previous-syllabus figure code into MECH2413 D1/D2/D3 (and lowercase twins). Safe to re-run."""
import re,os,sys
here=os.path.dirname(os.path.abspath(__file__)); root=os.path.dirname(os.path.dirname(here))
for code,pages in [('d1',['note-D1.html','note-d1.html']),('d2',['note-D2.html','note-d2.html']),('d3',['note-D3.html','note-d3.html'])]:
    js=open(os.path.join(here,code+'.js')).read() if os.path.exists(os.path.join(here,code+'.js')) else None
    if js is None: continue
    block='<!--prevfigs--><script>\n'+js+'\n</script><!--/prevfigs-->\n'
    for p in pages:
        f=os.path.join(root,'mech2413',p); s=open(f).read()
        s=re.sub(r'<!--prevfigs-->.*?<!--/prevfigs-->\n?','',s,flags=re.S)
        k=s.find('<script src="/ach.js"'); assert k>0,f
        s=s[:k]+block+s[k:]; open(f,'w').write(s); print('injected',p)
