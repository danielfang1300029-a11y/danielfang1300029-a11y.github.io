"""Insert MECH2413 explainer videos into the notes (and their lowercase twins).

Each video goes at the start of the note section it teaches, as a box with an
embedded player and "Jump to" chapter chips. A chip restarts the embedded player
at that chapter; its href is the youtu.be ?t= deep link, so it also works without JS.
A short "Videos for this chapter" list goes under the page header.
Re-running replaces the earlier insertions (marked with data-vid / id="vid-list").

Usage: python3 inject_2413.py VIDEOS_REPO_MECH2413_DIR
"""
import ast, html, json, re, sys
from pathlib import Path

SITE = Path(__file__).resolve().parents[2] / "mech2413"
SRC = Path(sys.argv[1])

# video: (youtube id, note file, section id)
VIDS = {
    "V03": ("vUpDByn04gg", "note-S2.html", "s1"),
    "V04": ("LEUCxXwMi98", "note-S2.html", "s3"),
    "V05": ("k2ND5cKp3Kc", "note-S2.html", "s5"),
    "V07": ("5_YTKBm7U6Q", "note-S3.html", "s1"),
    "V08": ("lqYnrzTp1Qo", "note-S3.html", "s8"),
    "V09": ("vL8qoBb1AuM", "note-S3.html", "s13"),
    "V10": ("oBnBPhjcIRY", "note-S3.html", "s17"),
    "P1": ("0cOelnpVdDQ", "note-D1.html", "p1"),
    "P2": ("g_Bb7uJCkJo", "note-D2.html", "p1"),
}


def literal(src, name):
    i = src.index(name)
    j = src.index("=", i) + 1
    while src[j] in " \t":
        j += 1
    depth = 0
    for k in range(j, len(src)):
        c = src[k]
        if c in "[{(":
            depth += 1
        elif c in "]})":
            depth -= 1
            if depth == 0:
                return ast.literal_eval(src[j:k + 1])


def mmss(t):
    t = int(t)
    return f"{t // 60}:{t % 60:02d}"


def info(v):
    s = (SRC / v / "script.py").read_text()
    video, chapters = literal(s, "VIDEO"), literal(s, "CHAPTERS")
    t = json.loads((SRC / v / "timing_dean.json").read_text())
    first = {}
    for l in t["lines"]:
        first.setdefault(l["ch"], l["start"])
    chaps = []
    for c in chapters:
        if c["id"] in first:
            name = c["title"]
            # pack rule: no references to course materials (handouts, slides)
            name = re.sub(r"\s*\(slide \d+\)", "", name)
            name = re.sub(r"[Tt]he handout's (worked )?example", "A worked example", name)
            name = re.sub(r"the three handout slides", "an overview", name)
            chaps.append((0 if not chaps else int(first[c["id"]]), name))
    title = video["title"][0].upper() + video["title"][1:]
    return title, t["duration"], chaps


def box(v, yid, title, dur, chaps):
    e = html.escape
    chips = "".join(
        f'<a class="vchip" href="https://youtu.be/{yid}?t={s}" data-t="{s}">'
        f'<span class="vt">{mmss(s)}</span> {e(name)}</a>' for s, name in chaps)
    return (
        f'<div class="box video" data-vid="{v}" style="margin:14px 0 10px">'
        f'<span class="tag">Video {v} · {e(title)} · {mmss(dur)}</span>\n'
        f'<div style="position:relative;width:100%;aspect-ratio:16/9;border-radius:6px;overflow:hidden;background:#000;margin-top:6px">'
        f'<iframe data-yid="{yid}" src="https://www.youtube-nocookie.com/embed/{yid}" title="{e(title)}" '
        'style="position:absolute;inset:0;width:100%;height:100%;border:0" '
        'allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" '
        'referrerpolicy="strict-origin-when-cross-origin" allowfullscreen loading="lazy"></iframe></div>\n'
        f'<details class="vchaps"><summary>Jump to a part</summary><div class="vchiplist">{chips}</div></details>\n'
        f'<p style="font-size:.88rem;color:var(--muted);margin:6px 0 0">Can\'t see it? '
        f'<a href="https://youtu.be/{yid}">Watch on YouTube</a>.</p></div>\n')


STYLE = """<style id="vid-css">
.vchaps{margin-top:8px}.vchaps summary{cursor:pointer;font-size:.92rem;color:var(--accent)}
.vchiplist{display:flex;flex-direction:column;gap:2px;margin-top:6px}
.vchip{display:block;padding:5px 8px;border-radius:6px;text-decoration:none;color:var(--ink);font-size:.92rem;line-height:1.35}
.vchip:hover,.vchip:focus{background:var(--accent-soft,rgba(0,0,0,.05))}
.vchip .vt{font-family:var(--mono);font-size:.82rem;color:var(--accent);display:inline-block;min-width:3.2em}
#vid-list{font-size:.95rem}#vid-list ul{margin:4px 0 0;padding-left:1.2em}
</style>
<script id="vid-js">document.addEventListener('click',function(ev){var a=ev.target.closest&&ev.target.closest('a.vchip');if(!a)return;var b=a.closest('.box.video'),f=b&&b.querySelector('iframe[data-yid]');if(!f)return;ev.preventDefault();f.src='https://www.youtube-nocookie.com/embed/'+f.dataset.yid+'?start='+a.dataset.t+'&autoplay=1';f.scrollIntoView({behavior:'smooth',block:'center'});});</script>
"""


def inject(path, items):
    s = path.read_text()
    # remove earlier runs precisely
    s = re.sub(r'<div class="box video" data-vid="\w+"[^\n]*\n<div style="position:relative[^\n]*\n<details class="vchaps">[^\n]*\n<p style[^\n]*\n', "", s)
    s = re.sub(r'<div class="box" id="vid-list".*?</div>\n', "", s, flags=re.S)
    s = re.sub(r'<style id="vid-css">.*?</script>\n', "", s, flags=re.S)
    s = s.replace("</head>", STYLE + "</head>", 1)
    lis = []
    for v, yid, sec, b, title, dur in items:
        m = re.search(rf'(<section id="{sec}"[^>]*>\s*<h2>.*?</h2>\n?)', s, re.S)
        if not m:
            raise SystemExit(f"{path.name}: section {sec} not found")
        s = s[:m.end()] + b + s[m.end():]
        lis.append(f'<li><a href="#{sec}">{v} · {html.escape(title)}</a> ({mmss(dur)})</li>')
    vl = ('<div class="box" id="vid-list"><span class="tag">Videos for this chapter</span>'
          f'<ul>{"".join(lis)}</ul></div>\n')
    i = s.index("</header>") + len("</header>")
    s = s[:i] + "\n" + vl + s[i:]
    path.write_text(s)


by_note = {}
for v, (yid, note, sec) in VIDS.items():
    title, dur, chaps = info(v)
    by_note.setdefault(note, []).append((v, yid, sec, box(v, yid, title, dur, chaps), title, dur))
for note, items in by_note.items():
    for name in (note, note[:5] + note[5:].lower()):
        p = SITE / name
        if p.exists():
            inject(p, items)
            print("injected", name, [i[0] for i in items])
