"""List figure slots, graph canvases, sliders and readouts that no script on the page ever touches."""
import re,glob,os
tot=0
for f in sorted(glob.glob('*/*.html')):
    d,b=os.path.split(f)
    if b==b.lower() and any(os.path.basename(g).lower()==b and os.path.basename(g)!=b for g in glob.glob(d+'/*.html')): continue
    s=open(f).read()
    code=' '.join(re.findall(r'<script\b[^>]*>(.*?)</script>',s,re.S))
    for x in re.findall(r'<script[^>]*src="([^"]+)"',s):
        p=x.lstrip('/') if x.startswith('/') else os.path.join(d,x)
        if os.path.exists(p) and 'mathjax' not in p: code+=open(p).read()
    dead=[]
    for tag,i in re.findall(r'<(canvas|div|input|select|button|span|output|p|svg)\b[^>]*\bid="([^"]+)"',s):
        if tag=='div' and not (i.startswith('fig') or 'out' in i or i.startswith('cv')): continue
        if tag in('p','span') and 'out' not in i: continue
        if re.search(r"['\"`#]"+re.escape(i)+r"['\"`\s,)]",code): continue
        dead.append(f'{tag}#{i}')
    if dead: tot+=len(dead); print(f,dead)
print('total',tot)
