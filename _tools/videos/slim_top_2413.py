"""Slim the top of each MECH2413 note (12 Dec 2026) so learning starts sooner.

Header: one-line lede + pills (exam weight, minutes, prerequisite).
Section 0 keeps: the hook paragraph, a <!--vid-strip--> marker (filled by
inject_2413.py), syllabus warnings, the "You need / In the exam" line, and any
real teaching (D1's Newton's laws). Moved or collapsed:
  - Chapter on one page            -> collapsed <details>
  - course admin / context / formula-sheet notes -> collapsed <details>
  - definition boxes                -> top of section 1
  - sign convention (+ its figure, flag and notation boxes) -> end of section 1
Idempotent: a page that already has the marker is skipped.
Usage: python3 slim_top_2413.py S1 S3 ...   (both the upper- and lower-case files)
"""
import re, sys
from pathlib import Path

SITE = Path(__file__).resolve().parents[2] / "mech2413"

HEAD = {
    "S1": ("How hard each support must push, pull or twist to keep a body still: forces, moments, free-body diagrams, centroids and supports.",
           "Opening parts of A1", "Needs vectors"),
    "S3": ("What the material feels on any cut through a loaded part: stress, strain, Hooke's law and Mohr's circle.",
           "Every paper since 2022 · A1", "Needs S2"),
    "S4": ("How hard each layer of a bent beam is squeezed or stretched, and which property of the cross-section controls it.",
           "3–5 marks · A1/A2", "Needs S2, S3"),
    "S5": ("How far a loaded beam sags and how much it tilts, point by point along its length.",
           "6–10 marks · A2/A3", "Needs S2, S4"),
    "S6": ("Round shafts twisted about their own axis: the torque they carry, the shear stress it causes and how far they twist.",
           "Past papers: often A3", "Needs S3, S4"),
    "S7": ("Thin-walled pressure vessels: cut the vessel in half and balance the pressure against the pull of the wall.",
           "Past papers: very predictable", "Needs S3"),
    "D1": ("How bodies treated as points move when forces act: speeding up, braking, cornering and banking.",
           "Every paper · B1", "Needs calculus"),
    "D2": ("Bodies that turn as well as move: linkages, rolling wheels, flywheels and moments of inertia.",
           "B2 · 20 marks", "Needs D1"),
    "D3": ("Newton's law for a body that loses mass, and the rocket equation that comes out of it.",
           "Section B rocket question", "Needs D1"),
    "C1": ("Making a machine do what you want: feedback, open- versus closed-loop control, and the PID controller.",
           "New in 2026/27", "Needs MATH1851"),
    "C2": (None, "New in 2026/27", "Needs C1"),
}
REST_LABEL = {"S1": "About the course · parts, lecturers, assessment", "D1": "About the course · parts and schedule",
              "D3": "Some context · rockets today"}


def blocks(s):
    """Split an HTML fragment into its top-level elements (strings)."""
    out, i = [], 0
    tag_re = re.compile(r"<(/?)(\w+)[^>]*?(/?)>")
    while True:
        m = re.compile(r"<(\w+)").search(s, i)
        if not m:
            break
        name = m.group(1)
        if s.startswith("<!--", m.start()):
            j = s.index("-->", m.start()) + 3; i = j; continue
        depth, j = 0, m.start()
        for t in tag_re.finditer(s, m.start()):
            if t.group(2) != name:
                continue
            if t.group(1):
                depth -= 1
            elif not t.group(3):
                depth += 1
            if depth == 0:
                j = t.end(); break
        out.append(s[m.start():j]); i = j
    return out


def cls(b):
    m = re.match(r'<(\w+)([^>]*)>', b)
    return m.group(1), m.group(2)


def run(code, fn):
    p = SITE / fn
    s = p.read_text()
    if "<!--vid-strip-->" in s:
        print(fn, "already done"); return
    # ---- header
    lede, exam, need = HEAD[code]
    mins = sum(int(x) for x in re.findall(r'<span class="mins">~(\d+) min</span>', s))
    pills = (f'\n  <p style="margin:0"><span class="pill">{exam}</span> '
             f'<span class="pill skip">~{5 * round(mins / 5)} min</span> <span class="pill skip">{need}</span></p>')
    h = s.index('<header class="top">'); he = s.index("</header>", h)
    hdr = s[h:he]
    if lede:
        assert 'class="lede"' not in hdr
        hdr = hdr.replace("</h1>", f'</h1>\n  <p class="lede">{lede}</p>' + pills, 1)
    else:
        e = hdr.index("</p>", hdr.index('class="lede"')) + 4
        hdr = hdr[:e] + pills + hdr[e:]
    s = s[:h] + hdr + s[he:]
    # ---- section 0
    a = s.index('<section id="s0">'); h2e = s.index("</h2>", a) + 5; b = s.index("</section>", a)
    keep, defs, conv, sheet, rest = [], [], [], [], []
    hook_done = False
    onepage = None
    bl = blocks(s[h2e:b])
    k = 0
    while k < len(bl):
        x = bl[k]; tag, attrs = cls(x)
        if tag == "p" and not hook_done and "<b>You need:</b>" not in x:
            keep.append(x); keep.append("<!--vid-strip-->"); hook_done = True
        elif "<b>You need:</b>" in x:
            keep.append(x)
        elif "onepage" in attrs:
            inner = re.sub(r'^<div class="box onepage">\s*<span class="tag">Chapter on one page</span>', "", x)
            inner = re.sub(r"</div>$", "", inner)
            onepage = '<details class="box onepage"><summary>Chapter on one page · for revising later</summary>' + inner + "</details>"
        elif "box def" in attrs:
            defs.append(x)
        elif "box conv" in attrs or 'id="fig-conv"' in attrs or ("class=\"flag\"" in attrs) \
                or (tag == "p" and 'class="word"' in attrs and conv) or ("beyond box" in attrs and "Notation" in x):
            conv.append(x.replace(">Sign convention for this chapter<", ">Sign convention · the whole chapter uses this<")
                         .replace(">Sign convention and units for this chapter<", ">Sign convention and units · the whole chapter uses these<")
                         .replace(">Sign convention and colours for this chapter<", ">Sign convention and colours · the whole chapter uses these<"))
        elif "box ready" in attrs or ("box warn" in attrs and ">Formula sheet<" in x):
            sheet.append(x)
        elif "box warn" in attrs:
            keep.append(x)
        elif code == "D1" and tag == "h3" and "Newton" in x:
            # teaching: keep the h3 and the laws box that follows
            keep.append(x); keep.append(bl[k + 1]); k += 1
        else:
            rest.append(x)
        k += 1
    if onepage:
        keep.append(onepage)
    for x in sheet:
        inner = re.sub(r'^<div class="box (?:ready|warn)">\s*<span class="tag">([^<]*)</span>', "", x)
        title = re.match(r'^<div class="box (?:ready|warn)">\s*<span class="tag">([^<]*)</span>', x).group(1)
        inner = re.sub(r"</div>$", "", inner)
        keep.append(f'<details class="box onepage"><summary>{title}</summary>{inner}</details>')
    if rest:
        label = REST_LABEL[code]
        keep.append(f'<details class="box onepage"><summary>{label}</summary>\n' + "\n".join(rest) + "\n</details>")
    s0 = s[a:h2e] + "\n" + "\n".join(keep) + "\n"
    s = s[:a] + s0 + s[b:]
    # ---- section 1
    m = re.search(r'<section id="s1"[^>]*>\s*<h2>.*?</h2>\n?', s, re.S)
    s1e = s.index("</section>", m.end())
    if conv:
        body = s[m.end():s1e]
        c = body.rfind('<p class="cannow">')
        pos = m.end() + (c if c >= 0 else len(body))
        s = s[:pos] + "\n".join(conv) + "\n" + s[pos:]
    if defs:
        s = s[:m.end()] + "\n".join(defs) + "\n" + s[m.end():]
    # ---- css for collapsed boxes
    css = 'details.box.onepage>summary{cursor:pointer;font-family:var(--mono);font-size:11px;font-weight:500;letter-spacing:.08em;text-transform:uppercase;color:var(--accent)}\n'
    if css not in s:
        s = s.replace("</head>", "<style id=\"slim-css\">" + css + "details.box.onepage[open]>summary{margin-bottom:6px}</style>\n</head>", 1)
    p.write_text(s)
    print(fn, f"kept {len(keep)}, defs {len(defs)}, conv {len(conv)}, sheet {len(sheet)}, rest {len(rest)}, ~{mins} min")


for code in sys.argv[1:]:
    for fn in (f"note-{code}.html", f"note-{code.lower()}.html"):
        if (SITE / fn).exists():
            run(code, fn)
