# Shared maths tokenizer for the symbols bar (build.py and audit.py)
import re
ACRO = [False]
GREEK = ('alpha beta gamma delta epsilon varepsilon zeta eta theta vartheta iota kappa lambda mu nu xi pi varpi rho '
         'varrho sigma varsigma tau upsilon phi varphi chi psi omega Gamma Delta Theta Lambda Xi Pi Sigma Upsilon Phi '
         'Psi Omega ell').split()
FUN = set('sin cos tan cot sec csc arcsin arccos arctan sinh cosh tanh ln log exp lim max min sup inf det sgn arg '
          'mod gcd Re Im deg dim ker'.split())
UNITS = set('m s N kg g Pa kPa MPa GPa kN mm cm km J kJ W kW MW rad Hz K h min L mL mol V A C eV nm um MN Nm ms'.split())
STRIP = re.compile(r'\\(?:u|mathrm|textrm|text|textbf|textit|operatorname|mbox|hspace|vspace|color|label|tag|'
                   r'begin|end|mathsf|textsf|unit|si)\s*\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\}')
MOD = r'(?:\\(?:Delta|delta|dot|ddot|bar|hat|vec|vb|mathbf|boldsymbol|overline|tilde|widehat|bm)\s*\{?\s*)'
BASE = r'(?:\\(?:' + '|'.join(sorted(GREEK, key=len, reverse=True)) + r')(?![A-Za-z])|[A-Za-z]+)'
TOK = re.compile(r'(' + MOD + r'*)(' + BASE + r')(\s*\})?((?:\s*\'|\^\{?\\prime\}?)*)(_\s*(?:\{[^{}]*\}|\\[A-Za-z]+|[A-Za-z0-9]))?')

def tokens(tex):
    tex = tex.replace('\\\\', ' ')
    tex = re.sub(r'_\s*\{([^{}]*?)\\(?:text|textrm|mathrm)\s*\{([^{}]*)\}([^{}]*)\}', r'_{\1\2\3}', tex)
    tex = re.sub(r'\\(int|iint|oint|sum|prod)\s*_\s*\\text\s*\{[^{}]*\}', r'\\\1', tex)
    tex = re.sub(r'\\(int|iint|iiint|oint|sum|prod)\s*_\s*\{\s*(?:\\text\s*\{)?[A-Za-z][A-Za-z ]{2,}\}?\s*\}', r'\\\1', tex)
    t = re.sub(r'\\mathrm\s*\{\s*d\s*\}|\\mathrm\s*d(?![A-Za-z]{2})|\\(?:,|;|!)\s*d(?=\s*\\?[A-Za-z])', ' ', tex)
    t = re.sub(r'_\s*\\(perp|parallel|max|min|infty|circ|ast|star|text\s*\{[^{}]*\})', lambda m: '_{' + re.sub(r'^text\s*\{|\}$', '', m.group(1)) + '}', t)
    t = re.sub(r'_\s*\{\s*\\(?:rm|mathrm|text|textrm)\s*\{?([^{}]*)\}?\s*\}', r'_{\1}', t)
    t = re.sub(r'\^\s*\{\s*\\(?:rm|mathrm|text)[^{}]*\}', ' ', t)
    t = re.sub(r'\\(?:rm|it|bf)\s*[A-Za-z]+', ' ', t)
    t = re.sub(r'\\e\s*\{\s*([A-Za-z]|\\theta)\s*\}', r'\\vb u_{\1}', t)
    t = re.sub(r'_\s*\{([^{}]*)\}', lambda m: '_{' + re.sub(r'\\(?:rm|text|mathrm|max|min|bar|hat)(?![A-Za-z])', lambda k: k.group(0)[1:] if k.group(0)[1:] in ('max', 'min', 'bar', 'hat') else '', re.sub(r'\\(?:,|;|!| )', ' ', m.group(1))).replace('\\to', ' ').replace('\\infty', 'infty') + '}' if '\\to' not in m.group(1) else ' ', t)
    t = re.sub(r'_\{([^{}]*)\}', lambda m: '_{' + re.sub(r'\\([A-Za-z]+)', lambda k: '\\' + k.group(1) if k.group(1) in GREEK else (k.group(1) if k.group(1) in ('parallel', 'perp', 'infty') else ' '), m.group(1)).strip() + '}' if '\\' in m.group(1) else m.group(0), t)
    t = re.sub(r'\\(?:vb|mathbf|boldsymbol|bm)\s*\{?\s*0\s*\}?', ' ', t)
    t = re.sub(r'\\%\s*[A-Za-z]+', ' ', t)
    t = re.sub(r'\^\s*(?:\{[^{}]*\}|\\circ|[A-Za-z0-9*])(?=\s*_)', '', t)
    t = re.sub(r'\^\s*\{?\s*\\circ\s*\}?', '', t)
    t = re.sub(r'\\mu\s*\\text\s*\{\s*m\s*\}', ' ', t)
    t = re.sub(r'\\mathrm\s*[A-Za-z](?![A-Za-z])', ' ', t)
    t = re.sub(r'\\pi(?![A-Za-z])', ' ', t)
    t = re.sub(r'\|([^|]{1,24})\|_', r'\1_', t)
    t = re.sub(r'(?<=[)\]}])_\s*(?:\{[^{}]*\}|[A-Za-z0-9])', ' ', t)
    t = re.sub(r'\\(?:mathit|mathnormal)\s*\{([^{}]*)\}', r'\1', t)
    t = STRIP.sub(' ', t)
    t = re.sub(r'\\[dt]?frac\s*\{\s*d\s*\}', r'\\frac{}', t)
    t = re.sub(r'(?<![A-Za-z\\])d\^\{?\d\}?', ' ', t)
    t = re.sub(r'\\(?:left|right|big|Big|bigg|Bigg|quad|qquad|cdot|times|frac|dfrac|tfrac|sqrt|approx|le|ge|lt|gt|leq|'
               r'geq|neq|ne|to|infty|int|iint|iiint|oint|sum|prod|partial|nabla|pm|mp|in|ldots|cdots|dots|Rightarrow|'
               r'rightarrow|Leftarrow|implies|iff|quad|displaystyle|textstyle|qquad|mid|propto|equiv|sim|circ|langle|'
               r'rangle|lvert|rvert|vert|Vert|bmatrix|pmatrix|matrix|cases|aligned|array|underbrace|overbrace|'
               r'boxed|phantom|hfill|not|forall|exists|cap|cup|subset|setminus|emptyset|perp|parallel|angle|'
               r'degree|checkmark|ce|pu|mathcal|mathbb|lfloor|rfloor|lceil|rceil|cancel|bcancel|xrightarrow|'
               r'stackrel|overset|underset|limits|nolimits|backslash|prime|ast|star|triangle|square|bullet|odot|'
               r'oplus|otimes|wedge|vee|neg|top|bot|uparrow|downarrow|leftrightarrow|Leftrightarrow|mapsto|'
               r'longrightarrow|rightleftharpoons|leftarrow|hbar|Re|Im|ldotp|colon|lbrace|rbrace|%|,|;|:|!| )(?![A-Za-z])', ' ', t)
    t = re.sub(r'\\(?!(?:' + '|'.join(GREEK) + r'|Delta|delta|dot|ddot|bar|hat|vec|vb|mathbf|boldsymbol|overline|tilde|widehat|bm)(?![A-Za-z]))[A-Za-z]+', ' ', t)
    out = []
    for m in TOK.finditer(t):
        mod, base, close, prime, sub = m.groups()
        if not mod or '{' not in mod: close = None
        if sub and re.fullmatch(r'\s*_\s*\{\s*\}', sub): sub = None
        pre = t[max(0, m.start() - 12):m.start()]
        if base.startswith('\\'):
            core = base
        else:
            if base in FUN: continue
            # number + unit, e.g. 9.81\ m/s or 20\,kN
            if re.search(r'[0-9.]\s*(?:\\[ ,;!]|~)?\s*$', pre) and base in UNITS: continue
            if re.search(r'[0-9.]\s*(?:\\[ ,;!]|~)?\s*[A-Za-z]+\s*/\s*$', pre) and base in UNITS: continue
            core = base
        # differential d in dx, dt, \frac{d...}{d...}
        if not base.startswith('\\') and len(base) >= 2 and base[0] == 'd' and base[1:] not in FUN \
                and len(base) <= 3 and not mod and (base[1:].islower() or len(base) == 2):
            base = core = base[1:]
        if not base.startswith('\\') and base.isalpha() and len(base) > 1:
            if ACRO[0] and ((base.isupper() and (not sub or ACRO[0] == 'fin')) or (base[:-1].isupper() and base[-1] == 's' and len(base) > 2)):
                pieces = [base]           # acronym like NPV, EBIT
            else:
                pieces = list(base)       # implicit product like ab, xy
        else:
            pieces = [base]
        for i, pc in enumerate(pieces):
            last = i == len(pieces) - 1
            if pc == 'e' and t[m.end():m.end() + 1] == '^' and last: continue   # Euler e
            tok = (mod if i == 0 else '') + pc + ((close or '') if i == 0 else '') + (prime if last and prime else '') \
                + ((sub or '').strip() if last else '')
            tok = re.sub(r'\s*_\s*', '_', re.sub(r'\s+', ' ', tok)).strip()
            out.append(tok)
    return out

