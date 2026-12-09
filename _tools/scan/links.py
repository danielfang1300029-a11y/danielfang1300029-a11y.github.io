import re,os,glob,html,collections
root='.'
pages=[p for p in glob.glob('*/*.html')+glob.glob('*.html')+glob.glob('*/*/*.html') if not p.startswith('_tools') and '/mathjax/' not in p]
ids={}
for p in pages:
    s=open(p,errors='ignore').read()
    ids[p]=set(re.findall(r'\bid="([^"]+)"',s))|set(re.findall(r'\bname="([^"]+)"',s))
missing=collections.Counter(); badanchor=collections.Counter(); casebad=collections.Counter(); ext=collections.Counter(); nomj=[]; http=[]
ex_missing=collections.defaultdict(list); ex_anchor=collections.defaultdict(list)
for p in pages:
    s=open(p,errors='ignore').read()
    d=os.path.dirname(p)
    s2=re.sub(r'<script\b[^>]*>(?!\s*</script>).*?</script>','',s,flags=re.S)  # ignore inline JS templates
    for attr,u in re.findall(r'\b(src|href)="([^"]+)"',s2):
        u=html.unescape(u)
        if u.startswith(('mailto:','javascript:','data:','tel:')) or '${' in u: continue
        if u.startswith('http://'): http.append((p,u))
        if u.startswith(('http://','https://','//')):
            host=re.sub(r'^(https?:)?//','',u).split('/')[0]
            if 'danielfang1300029' not in host: ext[host]+=1; continue
            u='/'+u.split('github.io/',1)[1] if 'github.io/' in u else '/'
        path,_,frag=u.partition('#'); path=path.split('?')[0]
        if path=='': tgt=p
        else:
            tgt=os.path.normpath(path[1:] if path.startswith('/') else os.path.join(d,path))
            if path.endswith('/') or os.path.isdir(tgt): tgt=os.path.join(tgt,'index.html')
        if not os.path.exists(tgt):
            # case check
            low=[f for f in glob.glob(os.path.join(os.path.dirname(tgt) or '.','*')) if f.lower()==tgt.lower()]
            (casebad if low else missing)[tgt]+=1; ex_missing[tgt].append(p); continue
        if frag and tgt.endswith('.html') and tgt in ids and frag not in ids[tgt]:
            badanchor[tgt+'#'+frag]+=1; ex_anchor[tgt+'#'+frag].append(p)
    if re.search(r'\\\(|\\\[|\$\$',s) and 'tex-svg' not in s and 'tex-chtml' not in s: nomj.append(p)
print('pages',len(pages))
print('MISSING files',len(missing)); [print(' ',k,v,ex_missing[k][:3]) for k,v in missing.most_common(40)]
print('CASE mismatch',len(casebad)); [print(' ',k,v,ex_missing[k][:3]) for k,v in casebad.most_common(20)]
print('BAD anchors',len(badanchor)); [print(' ',k,v,ex_anchor[k][:2]) for k,v in badanchor.most_common(60)]
print('maths but no MathJax',nomj[:20])
print('http:',http[:10])
print('external hosts',ext.most_common())
