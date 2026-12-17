# Audit: list every maths symbol shown in a section that the symbols bar does not define.
# Usage: python3 audit.py ROOT CODE [--json out.json]
# Exempt: a symbol inside a worked example / question block that the block's own question statement uses
# (the question defines it). Everything else shown in maths must match an entry the bar lists for that section.
import re, sys, os, json, glob, importlib.util as _u
from bs4 import BeautifulSoup

ROOT, COURSE = sys.argv[1], sys.argv[2]
OUT = sys.argv[sys.argv.index('--json') + 1] if '--json' in sys.argv else None
W = r'(?<![A-Za-z\\_^])'
E = r'(?![A-Za-z])'
def sym(letter, extra=''):
    return W + letter + r'(?![A-Za-z_' + extra + '])'
MATH = re.compile(r'\\\((.*?)\\\)|\\\[(.*?)\\\]', re.S)
MATHRAW = MATH

# load build.py shared names (finance entries etc.) without running it
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build.py')).read()
shared = src[src.index('# ---------- symbol-entry helper'):src.index('import importlib.util')]
exec(shared)
_s = _u.spec_from_file_location('p', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'packs', COURSE + '.py'))
_m = _u.module_from_spec(_s)
_m.__dict__.update({k: v for k, v in globals().items() if not k.startswith('_')})
_s.loader.exec_module(_m); D = _m.D; LEC = _m.LEC
if hasattr(_m, '_patch'): _m._patch()

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import symtok
from symtok import tokens
symtok.ACRO[0] = {'fina1310': 'fin', 'mech2422': True}.get(COURSE, False)
def covered(tok, ents):
    if symtok.ACRO[0] and len(tok) > 1 and tok.isalpha() and tok.isupper() and not any(re.search(e[2], ' ' + tok + ' ') for e in ents):
        return all(covered(c, ents) for c in tok)
    hay = ' ' + tok + ' '
    for ent in ents:
        if re.search(ent[2], hay):
            return True
    # strip modifiers/subscript and retry only for pure-letter structure? no: a subscripted symbol needs its own
    return False

def keep(e, sid, is_note):
    if is_note: return not (len(e) > 4 and e[4] is not None and sid not in e[4])
    return not (len(e) > 5 and e[5] is not None and sid not in e[5])

def statement(block):
    cls = block.get('class', [])
    if 'wx' in cls:
        q = block.select('.wx-q')
        return ' '.join(str(x) for x in q)
    q = block.select('.qtext')
    if q: return ' '.join(str(x) for x in q)
    parts = []
    for ch in block.children:
        if getattr(ch, 'name', None) in ('ol', 'details', 'ul') or (getattr(ch, 'get', None) and
                set(ch.get('class') or []) & {'steps', 'sol', 'hint', 'wx-steps', 'pair', 'opts'}):
            break
        parts.append(str(ch))
    return ' '.join(parts)

BLOCK_SEL = '.wx, .q, .box.eg, .card'

import html as _html
def toks_of(h):
    out = []
    for a, b in MATHRAW.findall(h): out += tokens(_html.unescape(a or b))
    return out

def maths_of(h):
    return ' '.join(_html.unescape(a or b) for a, b in MATHRAW.findall(h))

def audit_page(path):
    name = os.path.basename(path)
    lec = LEC(name)
    if lec is None or lec not in D: return None
    is_note = name.startswith('note')
    soup = BeautifulSoup(open(path, encoding='utf-8').read(), 'lxml')
    res = {}
    SECRAW = {}
    for sec in soup.find_all('section', id=True):
        sid = sec['id']
        for x in sec.find_all(["script","style","svg"]): x.decompose()
        SECRAW[sid] = str(sec)
        for x in sec.find_all(['script', 'style', 'svg']): x.decompose()
        ents = [e for e in D[lec] if keep(e, sid, is_note)]
        blocks = sec.select(BLOCK_SEL)
        # outermost blocks only
        blocks = [b for b in blocks if not any(p in blocks for p in b.parents)]
        exempt_html = []
        for b in blocks:
            stm = set(toks_of(statement(b)))
            body = maths_of(str(b))
            for tk in toks_of(str(b)):
                if tk not in stm: exempt_html.append(tk)  # needs cover
            b.extract()
        need = toks_of(str(sec)) + exempt_html
        if WHY:
            for piece in [str(sec)] + [str(b) for b in blocks]:
                for a, b2 in MATHRAW.findall(piece):
                    mm_ = _html.unescape(a or b2)
                    if WHY[1] in tokens(mm_) and lec == WHY[0]: print('WHY', name, sid, repr(mm_[:200]))
        miss = {}
        for tk in need:
            if not covered(tk, ents): miss[tk] = miss.get(tk, 0) + 1
        if miss: res[sid] = miss
        for tk in miss:
            key = (lec, tk)
            if len(CTX.setdefault(key, [])) >= 2: continue
            raw = SECRAW[sid]
            for mm in MATHRAW.finditer(raw):
                if tk in tokens(_html.unescape(mm.group(1) or mm.group(2))):
                    a = re.sub(r'<[^>]+>', ' ', raw[max(0, mm.start() - 260):mm.start()])
                    b = re.sub(r'<[^>]+>', ' ', raw[mm.end():mm.end() + 120])
                    ctx = re.sub(r'\s+', ' ', a[-140:] + ' ⟦' + (mm.group(1) or mm.group(2))[:110] + '⟧ ' + b[:80])
                    CTX[key].append(name + '#' + sid + ': ' + ctx); break
    return lec, res

CTX = {}
WHY = sys.argv[sys.argv.index('--why') + 1].split('|', 1) if '--why' in sys.argv else None
allres = {}
for f in sorted(glob.glob(os.path.join(ROOT, COURSE, '*.html'))):
    n = os.path.basename(f)
    if n != n.replace('-', '-') or re.match(r'(note|guide)-[a-z]', n) and os.path.exists(os.path.join(os.path.dirname(f), n[:n.index('-') + 1] + n[n.index('-') + 1].upper() + n[n.index('-') + 2:])) and n[n.index('-') + 1].islower():
        continue  # lowercase twin of an uppercase page
    r = audit_page(f)
    if r is None: continue
    lec, res = r
    allres[n] = {'lec': lec, 'miss': res}
tot = sum(sum(v.values()) for p in allres.values() for v in p['miss'].values())
uniq = {}
for n, p in allres.items():
    for sid, m in p['miss'].items():
        for tk in m: uniq.setdefault((p['lec'], tk), set()).add(n + '#' + sid)
print(COURSE, 'pages', len(allres), 'missing occurrences', tot, 'unique (chapter, symbol)', len(uniq))
if OUT:
    json.dump({'pages': allres, 'uniq': {f'{k[0]}|{k[1]}': sorted(v) for k, v in uniq.items()}}, open(OUT, 'w'), indent=1)

if '--ctx' in sys.argv:
    want = sys.argv[sys.argv.index('--ctx') + 1]   # chapter|token
    lec, tk = want.split('|', 1)
    for f in sorted(glob.glob(os.path.join(ROOT, COURSE, '*.html'))):
        n = os.path.basename(f)
        if LEC(n) != lec: continue
        for a, b in MATH.findall(open(f).read()):
            m = a or b
            if tk in tokens(m): print(n, '::', m.strip()[:160].replace('\n', ' '), flush=True)

if '--dump' in sys.argv:
    ch = sys.argv[sys.argv.index('--dump') + 1]
    for (lec, tk), locs in sorted(uniq.items(), key=lambda x: (re.sub(r'^\\\\', '', x[0][1]).lower(), x[0][1])):
        if lec != ch: continue
        L = sorted(l.split('.html')[0].replace('note-', 'n').replace('guide-', 'g') + l.split('.html')[1] for l in locs)
        c = (CTX.get((lec, tk)) or [''])[0]
        c = c.split(': ', 1)[-1]
        i = c.find('⟦')
        c = c[max(0, i - 90):i + 100]
        print('■', tk, '|', ' '.join(L) if len(L) < 7 else ' '.join(L[:6]) + f' +{len(L)-6}', '|', c)

if '--where' in sys.argv:
    lec, tk = sys.argv[sys.argv.index('--where') + 1].split('|', 1)
    for f in sorted(glob.glob(os.path.join(ROOT, COURSE, '*.html'))):
        n = os.path.basename(f)
        if LEC(n) != lec or (n[n.index('-')+1].islower() and os.path.exists(os.path.join(os.path.dirname(f), n[:n.index('-')+1] + n[n.index('-')+1].upper() + n[n.index('-')+2:]))): continue
        soup = BeautifulSoup(open(f, encoding='utf-8').read(), 'lxml')
        for sec in soup.find_all('section', id=True):
            for x in sec.find_all(['script', 'style', 'svg']): x.decompose()
            raw = _html.unescape(str(sec)); shown = 0
            for mm in MATHRAW.finditer(raw):
                if tk in tokens(mm.group(1) or mm.group(2)):
                    a = re.sub(r'<[^>]+>', ' ', raw[max(0, mm.start() - 200):mm.start()])
                    print(n[:-5], sec['id'], '::', re.sub(r'\s+', ' ', a[-70:]), '⟦', (mm.group(1) or mm.group(2))[:70].replace('\n', ' '), '⟧')
                    shown += 1
                    if shown >= 1: break
