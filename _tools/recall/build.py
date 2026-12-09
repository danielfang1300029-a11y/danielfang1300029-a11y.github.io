"""Recall cards for cross-chapter references in notes.

python3 build.py ROOT PACK [PACK ...]

1. Indexes every note section of the pack (title, key formula + "In words" line, or the
   "What is this?" picture / first paragraph) and every chapter (title + section list).
2. In every note (twins too), turns references to another chapter into
   <a class="xref" href="note-X.html#sN">…</a>: existing links to other notes get the class;
   plain-text references ("chapter T4", "Lecture 5", "Ch.3", "(T2)") get a link, pointed at the
   section whose topic best matches the sentence, else at the chapter.
3. Writes <pack>/recall-data.js (window.RECALL) and loads recall.js + the data on every note.
Idempotent: re-run after editing notes.
"""
import re, sys, os, glob, json, html, shutil

ROOT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
STOP = set('the a an of to in and or for is are be as at by on with from this that it its into than then so we you your our which what when where how why not no can each per any all one two three four five use used using same how its their there these those more most less very also only just like been was were has have had do does done see note chapter section lecture ch'.split())

def txt(s):
    s = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', s, flags=re.S)
    s = re.sub(r'<[^>]+>', ' ', s)
    return re.sub(r'\s+', ' ', html.unescape(s)).strip()

def words(s):
    s = re.sub(r'\\\(.*?\\\)|\\\[.*?\\\]', ' ', s, flags=re.S)
    return {w for w in re.findall(r'[a-z][a-z\-]{2,}', s.lower()) if w not in STOP}

def first_sentences(t, n=2, limit=330):
    parts = re.split(r'(?<=[.!?])\s+(?=[A-Z\\(])', t)
    out = ' '.join(parts[:n])
    return out if len(out) <= limit else out[:limit].rsplit(' ', 1)[0] + '…'

def section_card(body):
    h2 = re.search(r'<h2[^>]*>(.*?)</h2>', body, re.S)
    title = txt(re.sub(r'<span class="(n|mins|pill)[^"]*">.*?</span>', '', h2.group(1), flags=re.S)) if h2 else ''
    num = re.search(r'<span class="n">(.*?)</span>', h2.group(1)) if h2 else None
    card = {'t': title, 'n': txt(num.group(1)) if num else ''}
    m = re.search(r'\\\[(.{1,260}?)\\\]\s*(?:</div>\s*)?<p class="word"><b>In words:</b>(.*?)</p>', body, re.S)
    if m:
        card['eq'] = re.sub(r'\s+', ' ', m.group(1)).strip()
        card['w'] = first_sentences(txt(m.group(2)), 2)
    idea = re.search(r'<details class="idea"><summary>[^<]*</summary><div>(.*?)</div></details>', body, re.S)
    if idea:
        card['i'] = first_sentences(txt(idea.group(1)), 2)
    elif 'eq' not in card:
        p = re.search(r'<p(?: [^>]*)?>(.*?)</p>', body, re.S)
        if p: card['i'] = first_sentences(txt(p.group(1)), 2)
    return card

def index_pack(pack):
    idx, secwords = {}, {}
    for f in sorted(glob.glob(os.path.join(ROOT, pack, 'note-*.html'))):
        name = os.path.basename(f)
        s = open(f, encoding='utf-8').read()
        code = name[5:-5]
        h1 = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)
        secs = []
        for m in re.finditer(r'<section id="(s\d+|p\d+)"[^>]*>(.*?)</section>', s, re.S):
            sid, body = m.group(1), m.group(2)
            c = section_card(body)
            if not c['t']: continue
            c['ch'] = code
            idx[f'{name.lower()}#{sid}'] = c
            secs.append((sid, c['t']))
            idea = re.search(r'<details class="idea">.*?</details>', body, re.S)
            secwords[(name.lower(), sid)] = (words(c['t']), words(txt(idea.group(0)) if idea else ''))
        idx[name.lower()] = {'t': txt(h1.group(1)) if h1 else code, 'ch': code,
                             'list': [t for sid, t in secs if sid.startswith('s') and sid != 's0'][:10]}
    return idx, secwords

FORBID = {'a', 'h1', 'h2', 'h3', 'nav', 'header', 'script', 'style', 'summary', 'title', 'button', 'svg', 'figcaption', 'th'}

def plain_pattern(pack, files):
    codes = sorted({os.path.basename(f)[5:-5] for f in files}, key=len, reverse=True)
    alt = '|'.join(re.escape(c) for c in codes)
    pats = [rf'\b(?:[Cc]hapter|[Nn]ote|[Ll]ecture|Ch\.)\s?({alt})\b']
    if pack == 'math1851':
        pats.append(r'\b[Ll]ecture\s(\d{1,2})\b')
    if pack == 'econ1210':
        pats.append(r'\b(?:[Cc]hapter|Ch\.)\s?(\d{1,2})\b')
    pats.append(rf'(?<=\()({alt})(?=[\s,)§])')
    if pack == 'fina1310':
        pats.append(r'(?<=\()(L\d{1,2})(?=[\s,)§])')
    return [re.compile(p) for p in pats]

def resolve(pack, token, files_lc):
    z = re.sub(r'^([A-Z]+)(\d)$', lambda m: m.group(1) + m.group(2).zfill(2), token)
    for cand in (token, z, 'L' + token, 'C' + token, 'L' + token.zfill(2)):
        n = f'note-{cand}.html'.lower()
        if n in files_lc: return n
    return None

def best_section(target, sentence, secwords):
    sw = words(sentence)
    best, score = None, 0
    for (f, sid), (tw, iw) in secwords.items():
        if f != target or not sid.startswith('s') or sid == 's0': continue
        sc = 3 * len(sw & tw) / (1 + 0.15 * len(tw)) + 0.5 * len(sw & iw)
        if sc > score: best, score = sid, sc
    return best if score >= 2 else None

def process(pack):
    files = sorted(glob.glob(os.path.join(ROOT, pack, 'note-*.html')))
    files_lc = {os.path.basename(f).lower() for f in files}
    idx, secwords = index_pack(pack)
    pats = plain_pattern(pack, files)
    stats = {'linked': 0, 'plain': 0, 'plain_section': 0}
    for f in files:
        name = os.path.basename(f).lower()
        s = open(f, encoding='utf-8').read()
        s = re.sub(r'<!--recall-->.*?<!--/recall-->\n?', '', s, flags=re.S)
        main_start = s.find('<main')
        if main_start < 0: main_start = s.find('<body')
        head, body = s[:main_start], s[main_start:]
        out, stack, pos = [], [], 0
        for m in re.finditer(r'<(/?)([a-zA-Z0-9]+)([^>]*)>', body):
            text = body[pos:m.start()]
            if text and not any(t in FORBID for t in stack) and 'class="packnav"' not in ''.join(stack):
                def rep(mm):
                    tok = mm.group(1)
                    tgt = resolve(pack, tok, files_lc)
                    if not tgt or tgt == name: return mm.group(0)
                    ctx = text[max(0, mm.start() - 160): mm.end() + 160]
                    sid = best_section(tgt, ctx, secwords)
                    stats['plain'] += 1
                    if sid: stats['plain_section'] += 1
                    href = os.path.basename([x for x in files if os.path.basename(x).lower() == tgt][0]) + (f'#{sid}' if sid else '')
                    return f'<a class="xref" href="{href}">{mm.group(0)}</a>'
                for p in pats:
                    text = p.sub(rep, text)
            out.append(text)
            tag = m.group(0); closing, tn, attrs = m.group(1), m.group(2).lower(), m.group(3)
            if not closing and tn == 'a':
                hm = re.search(r'href="(note-[A-Za-z0-9]+\.html)(#[^"]*)?"', attrs)
                if hm and hm.group(1).lower() != name and not any(t in ('nav', 'header', 'h1', 'h2', 'summary') for t in stack) and 'xref' not in attrs:
                    if 'class="' in attrs: tag = tag.replace('class="', 'class="xref ', 1)
                    else: tag = tag[:-1] + ' class="xref">'
                    stats['linked'] += 1
            if tn in ('br', 'img', 'input', 'meta', 'link', 'hr', 'source', 'wbr') or tag.endswith('/>'):
                pass
            elif closing:
                for i in range(len(stack) - 1, -1, -1):
                    if stack[i] == tn: del stack[i:]; break
            else:
                stack.append(tn if not (tn == 'nav' and 'packnav' in attrs) else 'nav')
            out.append(tag); pos = m.end()
        out.append(body[pos:])
        s = head + ''.join(out)
        block = '<!--recall--><script src="recall-data.js" defer></script><script src="recall.js" defer></script><!--/recall-->\n'
        i = s.rfind('</body>'); s = s[:i] + block + s[i:]
        open(f, 'w', encoding='utf-8').write(s)
    open(os.path.join(ROOT, pack, 'recall-data.js'), 'w', encoding='utf-8').write(
        'window.RECALL=' + json.dumps(idx, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + ';\n')
    shutil.copy(os.path.join(HERE, 'recall.js'), os.path.join(ROOT, pack, 'recall.js'))
    print(pack, stats, 'index', len(idx))

for p in sys.argv[2:]:
    process(p)
