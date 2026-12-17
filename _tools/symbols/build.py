# Build per-section symbol lists for FINA1310 notes and guides, and inject them into each page.
# Entry: (tex, meaning, regex, scope['m'=maths only,'t'=maths+text], optional sections filter (notes only))
import re, json, glob, os, sys

ROOT = sys.argv[1]
COURSE = sys.argv[2]
W = r'(?<![A-Za-z\\_^])'   # not preceded by a letter or backslash
E = r'(?![A-Za-z])'

def sym(letter, extra=''):
    return W + letter + r'(?![A-Za-z_' + extra + '])'

# ---------- symbol-entry helper (all packs) ----------
def trx(tok):
    """regex matching one symbol exactly as written in TeX (base, optional modifier, optional subscript)"""
    import re as _re
    if '_' in tok:
        b, sub = tok.split('_', 1)
        sub = sub[1:-1] if sub.startswith('{') and sub.endswith('}') else sub
        sb = _re.escape(sub).replace('\\ ', r'\s*')
        tail = r'\s*_\s*(?:\{\s*' + sb + r'\s*\}' + ('|' + sb + r'(?![A-Za-z0-9])' if len(sub) == 1 or sub.startswith('\\') else '') + ')'
    else:
        b, tail = tok, r"(?![A-Za-z_])"
    bb = _re.escape(b).replace('\\ ', r'\s*\{?\s*')
    if b[0].isalpha(): bb = r'(?<![A-Za-z\\_^])' + bb
    elif b.startswith('\\') and ' ' not in b: bb = bb + r'(?![A-Za-z])'
    return bb + (r'\}?' if ' ' in b else '') + tail
def S(tex, meaning, toks=None, n=None, g=None):
    """entry from a list of symbols (space-separated tokens joined by ' | '); n = note sections, g = guide sections"""
    if toks is None:
        parts = [x.strip() for x in re.split(r',\s*(?:\\\s)?', tex) if x.strip()]
        toks = ' | '.join(x for x in parts if x not in ('\\dots', '\\ldots'))
    rx = '|'.join(trx(t.strip()) for t in toks.split(' | '))
    return (tex, meaning, rx, 'm', n, g)


# ---------- shared entries ----------
PV   = (r'PV', 'present value: what a later amount is worth today', r'\bPV', 't')
FV   = (r'FV_t', 'future value: what an amount grows to after \\(t\\) periods', r'\bFV', 't')
r_   = (r'r', 'interest (discount) rate per period, as a decimal', sym('r'), 'm')
t_   = (r't', 'number of periods (or a point in time: \\(t=0\\) is today)', sym('t'), 'm')
CFt  = (r'CF_t', 'cash flow at time \\(t\\) (\\(+\\) in, \\(-\\) out)', r'CF_', 't')
g_   = (r'g', 'growth rate per period', sym('g'), 'm')
AF   = (r'AF(r,t)', 'annuity factor: PV of \\$1 a period for \\(t\\) periods at rate \\(r\\) \\(=\\frac{1-(1+r)^{-t}}{r}\\)', r'AF\s*\(|AF\\!|\bAF\b', 't')
C_   = (r'C', 'the level cash flow paid every period', sym('C', '('), 'm')
NPV  = (r'NPV', 'net present value = PV of all cash flows − cost today', r'\bNPV\b', 't')
IRR  = (r'IRR', 'internal rate of return: the rate that makes NPV = 0', r'\bIRR\b', 't')
Rf   = (r'R_f', 'risk-free rate (e.g. T-bill yield)', r'R_f', 'm')
RM   = (r'R_M', 'return on the whole market portfolio', r'R_M', 'm')
MRP  = (r'E(R_M)-R_f', 'market risk premium: extra return for holding the market', r'E\(R_M\)\s*-\s*R_f', 'm')
beta = (r'\beta', 'beta: how much the asset moves with the market (systematic risk)', r'\\beta(?![_])', 'm')
P0   = (r'P_0', 'price today', r'P_0', 'm')
D0   = (r'D_0', 'dividend just paid (today)', r'D_0', 'm')
D1   = (r'D_1', 'next year\'s dividend \\(=D_0(1+g)\\)', r'D_1', 'm')
OCF  = (r'OCF', 'operating cash flow = cash the project\'s operations bring in each year', r'\bOCF\b', 't')
EBIT = (r'EBIT', 'earnings before interest and taxes', r'\bEBIT\b', 't')
Tt   = (r'T', 'tax rate', sym('T'), 'm')
Dd   = (r'D', 'depreciation for the year', sym('D'), 'm')
DT   = (r'D\,T', 'depreciation tax shield: tax saved because depreciation is deductible', r'D\s*(\\,|\\times)?\s*T\b', 'm')
P_   = (r'P', 'selling price per unit', sym('P', '/'), 'm')
v_   = (r'v', 'variable cost per unit', sym('v'), 'm')
Q_   = (r'Q', 'number of units sold per year', sym('Q'), 'm')
FC   = (r'FC', 'fixed costs per year', r'\bFC\b', 't')
NWC  = (r'NWC', 'net working capital = current assets − current liabilities (inventory, receivables…)', r'\bNWC', 't')
dNWC = (r'\Delta NWC', 'change in net working capital (cash tied up or released)', r'\\Delta\s*NWC', 'm')
TC   = (r'T_C', 'corporate tax rate', r'T_C', 'm')
RE   = (r'R_E', 'cost of equity: return shareholders require', r'R_E', 'm')
RD   = (r'R_D', 'cost of debt: return lenders require (pre-tax, ≈ YTM)', r'R_\{?D', 'm')
WACC = (r'WACC', 'weighted average cost of capital: the firm\'s overall required return', r'\bWACC', 't')
E_   = (r'E', 'market value of equity', sym('E', '('), 'm')
D_   = (r'D', 'market value of debt', sym('D', ','), 'm')
V_   = (r'V', 'value of the whole firm \\(=E+D\\)', sym('V'), 'm')
DE   = (r'D/E', 'debt-to-equity ratio (leverage)', r'D/E', 'm')
DV   = (r'E/V,\ D/V', 'weights: share of the firm financed by equity, by debt', r'[ED]/V|\\frac\{[ED]\}\{V\}', 'm')
CAPM = (r'CAPM', 'capital asset pricing model: \\(E(R)=R_f+\\beta\\,[E(R_M)-R_f]\\)', r'\bCAPM\b', 't')

import importlib.util as _u
_s=_u.spec_from_file_location('p',os.path.join(os.path.dirname(os.path.abspath(__file__)),'packs',COURSE+'.py')); _m=_u.module_from_spec(_s)
_m.__dict__.update({k:v for k,v in globals().items() if not k.startswith('_')}); _s.loader.exec_module(_m); D=_m.D; LEC=_m.LEC
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import symtok, html as _html
symtok.ACRO[0] = {'fina1310': 'fin', 'mech2422': True}.get(COURSE, False)
MATH = re.compile(r'\\\((.*?)\\\)|\\\[(.*?)\\\]', re.S)
MATHTOK = MATH

def section_lists(html, lec, is_note):
    out = {}
    for sid, body in re.findall(r'<section id="([^"]+)"[^>]*>(.*?)</section>', html, re.S):
        body = re.sub(r'<script.*?</script>|<style.*?</style>', '', body, flags=re.S)
        maths = ' '.join(a or b for a, b in MATH.findall(body))
        maths = re.sub(r'\\(?:u|mathrm|textrm)\s*\{[^{}]*\}', ' ', maths)
        text = re.sub(r'<[^>]+>', ' ', MATH.sub(' ', body))
        toks = [' ' + t + ' ' for t in set(x for a, b in MATHTOK.findall(body) for x in symtok.tokens(_html.unescape(a or b)))]
        ents_here = [e for e in D[lec] if not (is_note and len(e) > 4 and e[4] is not None and sid not in e[4]) and not (not is_note and len(e) > 5 and e[5] is not None and sid not in e[5])]
        for t in list(toks):
            w = t.strip()
            if len(w) > 1 and w.isalpha() and w.isupper() and not any(re.search(e[2], t) for e in ents_here):
                toks += [' ' + c + ' ' for c in w]
        items, seen = [], set()
        for ent in D[lec]:
            tex, meaning, rx, scope = ent[:4]
            if is_note and len(ent) > 4 and ent[4] is not None and sid not in ent[4]:
                continue
            if not is_note and len(ent) > 5 and ent[5] is not None and sid not in ent[5]:
                continue
            hay = maths if scope == 'm' else maths + ' ' + text
            hit = re.search(rx, hay) or (scope in ('m', 't') and any(re.search(rx, t) for t in toks))
            if hit and (tex, meaning) not in seen:
                seen.add((tex, meaning))
                shown = re.sub(r'\b([A-Z]{2,}(?:/[A-Z]+)?)\b', r'\\text{\1}', tex) if not tex.startswith('\\') else tex
                items.append([shown, meaning])
        out[sid] = items
    return out

START, END = '<!--sym-data-->', '<!--/sym-data-->'
for f in sorted(glob.glob(os.path.join(ROOT, COURSE, '*.html'))):
    name = os.path.basename(f)
    lec = LEC(name)
    if lec is None or lec not in D: continue
    html = open(f, encoding='utf-8').read()
    html = re.sub(re.escape(START) + '.*?' + re.escape(END) + r'\n?', '', html, flags=re.S)
    secs = section_lists(html, lec, name.startswith('note'))
    allsyms, seen = [], set()
    for v in secs.values():
        for it in v:
            if tuple(it) not in seen: seen.add(tuple(it)); allsyms.append(it)
    data = {'secs': secs, 'all': allsyms}
    block = (START + '<script>window.SYMS=' + json.dumps(data, ensure_ascii=False).replace('</', '<\\/') +
             ';</script><script src="sym.js" defer></script>' + END + '\n')
    i = html.rfind('</body>')
    html = html[:i] + block + html[i:]
    assert block in html, name
    open(f, 'w', encoding='utf-8').write(html)
    print(name, {k: len(v) for k, v in secs.items()})
