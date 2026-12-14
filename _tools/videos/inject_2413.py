"""Insert MECH2413 explainer videos into the notes (and their lowercase twins).

Layout (12 Dec 2026, replaces the one-iframe-per-sub-chapter layout):
- At the FIRST sub-chapter a video teaches: a tap-to-play thumbnail card
  ("Video · title · covers §a–§b"). Nothing loads from YouTube until tapped.
- At each LATER sub-chapter the same video teaches: a one-line
  "Continue the video from m:ss" bar that opens a player at that time when tapped.
- Near the top of the note (end of #s0): a short "Prefer watching?" list of the
  videos with the sections each covers, linking to the card.

Usage: python3 inject_2413.py [note-S2.html ...]   (no args = every note in PLACES)
Re-running replaces earlier insertions (all older video layouts are removed first).
"""
import html, re, sys
from pathlib import Path

SITE = Path(__file__).resolve().parents[2] / "mech2413"

TITLES = {
    "V01": "Forces, moments and equilibrium", "V02": "Loads, centroids and supports",
    "V03": "Cutting a beam: N, V and M", "V04": "Couples and Macaulay brackets",
    "V05": "Distributed loads and the q–V–M chain",
    "V06": "Loads in pieces: matching conditions and dual loading",
    "V07": "Stress and strain along one line",
    "V08": "Hooke's law in two and three directions", "V09": "Turning the cube: principal stresses",
    "V10": "Mohr's circle", "V11": "Bending stress and the second moment of area",
    "V12": "How far does it bend? EIw″ = M", "V13": "Macaulay, superposition and one support too many",
    "V18": "Straight-line motion: integrate the acceleration",
    "V19": "Newton's second law and frames of reference", "V20": "Motion on a curve: n–t, polar, banking",
    "V21": "Drag and terminal velocity", "V22": "Rigid bodies and relative velocity",
    "V23": "Linkages and the slider-crank", "V24": "Moment of inertia, M = Iα and flywheels",
    "V25": "The rocket equation", "V26": "Fuels, staging and satellites",
    "V27": "Feedback: open loop and closed loop", "V28": "P, I and D",
    "P1": "Free vibration of a mass on a spring", "P2": "Gears and gear trains",
    "P3": "Orbits", "P4": "Atmospheric re-entry",
}
IDS = {"V01": "1I6RY2p0-YI", "V02": "ahmbbQqWheY", "V03": "vUpDByn04gg", "V04": "LEUCxXwMi98",
       "V05": "k2ND5cKp3Kc", "V06": "EjwiSO73rMY", "V07": "5_YTKBm7U6Q", "V08": "lqYnrzTp1Qo",
       "V09": "vL8qoBb1AuM", "V10": "oBnBPhjcIRY", "V11": "QoYKX8JtglA", "V12": "GstHl_NrwGc",
       "V13": "5Kv1jLwgScA", "V18": "YUcVArfqKxc", "V19": "Z6L3H90HQgs", "V20": "2hLcsoRgnqg",
       "V21": "KHqI6mtNtQ4", "V22": "Ztcap42VYr8", "V23": "iY3ESxCJVTE", "V24": "_-rMkceYQdI",
       "V25": "kzaA24WlJ0A", "V26": "fFlWe1YgvJI", "V27": "H838R5NXa3A", "V28": "w8UDNAv1Xm4",
       "P1": "0cOelnpVdDQ", "P2": "g_Bb7uJCkJo", "P3": "vUHf5YX6Qu8", "P4": "MCZ7Vh8l9IE"}
# note -> [(section id, video, start seconds)]  (start = first line of the chapter that teaches it,
# timing_dean.json; a section with no new chapter of its own gets no bar)
PLACES = {
    "note-S1.html": [("s1", "V01", 0), ("s4", "V01", 184), ("s5", "V01", 289), ("s6", "V01", 184),
                     ("s7", "V01", 353), ("s9", "V01", 543), ("s12", "V01", 792),
                     ("s13", "V02", 0), ("s15", "V02", 361), ("s17", "V02", 610), ("s18", "V02", 641),
                     ("s19", "V02", 797), ("s20", "V02", 914)],
    "note-S2.html": [("s1", "V03", 0), ("s2", "V03", 324), ("s3", "V04", 0), ("s4", "V04", 675),
                     ("s5", "V05", 0), ("s6", "V05", 361), ("s7", "V05", 713),
                     ("s8", "V06", 0), ("s9", "V06", 88), ("s10", "V06", 592)],
    "note-S3.html": [("s1", "V07", 0), ("s2", "V07", 216), ("s3", "V07", 434), ("s4", "V07", 556),
                     ("s5", "V07", 628), ("s6", "V07", 769), ("s7", "V07", 925),
                     ("s8", "V08", 0), ("s9", "V08", 420), ("s11", "V08", 691), ("s12", "V08", 749),
                     ("s13", "V09", 0), ("s14", "V09", 277), ("s15", "V09", 547), ("s16", "V09", 791),
                     ("s17", "V10", 0)],
    "note-S4.html": [("s1", "V11", 0), ("s3", "V11", 212), ("s6", "V11", 435), ("s9", "V11", 685),
                     ("s12", "V11", 841), ("s15", "V11", 1074)],
    "note-S5.html": [("s1", "V12", 0), ("s5", "V12", 260), ("s6", "V12", 489), ("s7", "V12", 592),
                     ("s8", "V12", 753), ("s9", "V13", 0), ("s10", "V13", 548), ("s11", "V13", 731)],
    "note-D1.html": [("s1", "V18", 0), ("s2", "V18", 172), ("s3", "V18", 269), ("s4", "V18", 403),
                     ("s5", "V18", 564), ("s6", "V19", 0), ("s8", "V19", 360),
                     ("s9", "V20", 0), ("s10", "V20", 344), ("s11", "V20", 467),
                     ("s12", "V21", 0), ("s13", "V21", 275), ("s14", "V21", 555), ("p1", "P1", 0)],
    "note-D2.html": [("s1", "V22", 0), ("s2", "V22", 160), ("s4", "V22", 253), ("s6", "V22", 411),
                     ("s7", "V22", 767), ("s8", "V22", 619),
                     ("s10", "V23", 0), ("s11", "V23", 390), ("s12", "V23", 706),
                     ("s14", "V24", 0), ("s15", "V24", 486), ("s16", "V24", 741), ("s17", "V24", 118),
                     ("s18", "V24", 826), ("p1", "P2", 0)],
    "note-D3.html": [("s1", "V25", 0), ("s2", "V25", 250), ("s3", "V25", 323), ("s4", "V25", 599),
                     ("s7", "V26", 0), ("s8", "V26", 92), ("s9", "V26", 465), ("s10", "V26", 654),
                     ("p1", "P3", 0), ("p2", "P4", 0)],
    "note-C1.html": [("s1", "V27", 0), ("s5", "V27", 217), ("s6", "V27", 282), ("s8", "V27", 449),
                     ("s9", "V27", 557), ("s10", "V27", 752),
                     ("s13", "V28", 0), ("s14", "V28", 257), ("s15", "V28", 442), ("s16", "V28", 561),
                     ("s17", "V28", 678), ("s20", "V28", 974)],
}

CSS_JS = """<style id="vid-css">
.vlite{position:relative;display:block;width:100%;aspect-ratio:16/9;border:0;padding:0;border-radius:6px;overflow:hidden;background:#000;cursor:pointer;margin-top:6px}
.vlite img{width:100%;height:100%;object-fit:cover;display:block}
.vlite .vplay{position:absolute;left:50%;top:50%;width:68px;height:48px;margin:-24px 0 0 -34px;border-radius:12px;background:rgba(230,33,23,.92);box-shadow:0 2px 10px rgba(0,0,0,.35)}
.vlite .vplay::after{content:"";position:absolute;left:27px;top:14px;border-style:solid;border-width:10px 0 10px 17px;border-color:transparent transparent transparent #fff}
.vlite:hover .vplay,.vlite:focus-visible .vplay{background:#e62117}
.vframe{position:relative;width:100%;aspect-ratio:16/9;border-radius:6px;overflow:hidden;background:#000;margin-top:6px}
.vframe iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.vcont{display:flex;align-items:center;gap:10px;width:100%;margin:14px 0 6px;padding:9px 12px;background:var(--card);border:1px solid var(--line);border-radius:6px;font:inherit;color:var(--ink);text-align:left;cursor:pointer}
.vcont:hover,.vcont:focus-visible{border-color:var(--accent)}
.vcont .vdot{flex:none;width:28px;height:28px;border-radius:50%;background:#e62117;position:relative}
.vcont .vdot::after{content:"";position:absolute;left:11px;top:8px;border-style:solid;border-width:6px 0 6px 9px;border-color:transparent transparent transparent #fff}
.vcont .vt{display:block;font-weight:600;font-size:.95rem;line-height:1.3}
.vcont .vs{display:block;font-size:.82rem;color:var(--muted);line-height:1.3}
.box.video .vmeta{font-size:.85rem;color:var(--muted);margin:6px 0 0}
.vlist{list-style:none;margin:8px 0 0;padding:0;display:grid;gap:6px}
.vlist a{display:flex;align-items:center;gap:10px;padding:7px 10px;border:1px solid var(--line);border-radius:6px;background:var(--paper);color:var(--ink);text-decoration:none}
.vlist a:hover,.vlist a:focus-visible{border-color:var(--accent)}
.vlist .vdot{flex:none;width:22px;height:22px;border-radius:50%;background:#e62117;position:relative}
.vlist .vdot::after{content:"";position:absolute;left:8px;top:6px;border-style:solid;border-width:5px 0 5px 8px;border-color:transparent transparent transparent #fff}
.vlist .vt{flex:1;font-size:.93rem;line-height:1.3}
.vlist .vs{font-family:var(--mono);font-size:11.5px;color:var(--muted);white-space:nowrap}
</style>
<script id="vid-js">
document.addEventListener('click',function(e){
  var b=e.target.closest('[data-yt]'); if(!b) return;
  var id=b.getAttribute('data-yt'), t=b.getAttribute('data-t')||'0', ti=b.getAttribute('data-title')||'Video';
  var w=document.createElement('div'); w.className='vframe';
  var f=document.createElement('iframe');
  f.src='https://www.youtube-nocookie.com/embed/'+id+'?autoplay=1&rel=0&start='+t;
  f.title=ti; f.allow='accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share';
  f.referrerPolicy='strict-origin-when-cross-origin'; f.allowFullscreen=true;
  w.appendChild(f); b.replaceWith(w);
});
</script>
"""


def mmss(t):
    return f"{t // 60}:{t % 60:02d}"


def lab(sec):
    n = re.sub(r"\D", "", sec)
    return f"P{n}" if sec.startswith("p") else f"§{n}"


def span(secs):
    return lab(secs[0]) if len(secs) == 1 else f"{lab(secs[0])}–{lab(secs[-1])}"


def cover_all(places):
    items = []
    ss = [p[0] for p in places if p[0].startswith("s")]
    if ss:
        items.append(span([ss[0], ss[-1]]))
    items += [lab(p[0]) for p in places if p[0].startswith("p")]
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


def secnum(sec):
    return re.sub(r"\D", "", sec)


def card(v, secs):
    yid, title, e = IDS[v], TITLES[v], html.escape
    cover = span(secs)
    return (
        f'<div class="box video" id="vid-{v}" data-vid="{v}" style="margin:18px 0 6px"><span class="tag">Video · {e(title)}</span>\n'
        f'<button type="button" class="vlite" data-yt="{yid}" data-t="0" data-title="{e(title)}" aria-label="Play video: {e(title)}">'
        f'<img src="https://i.ytimg.com/vi/{yid}/hqdefault.jpg" alt="" loading="lazy" decoding="async"><span class="vplay"></span></button>\n'
        f'<p class="vmeta">Covers {cover} · '
        f'<a href="https://youtu.be/{yid}">Open on YouTube</a></p></div>\n')


def cont(v, start):
    yid, title, e = IDS[v], TITLES[v], html.escape
    return (
        f'<button type="button" class="vcont" data-vid="{v}" data-yt="{yid}" data-t="{start}" data-title="{e(title)}">'
        f'<span class="vdot"></span><span><span class="vt">Video for this section · from {mmss(start)}</span>'
        f'<span class="vs">{e(title)} carries on here</span></span></button>\n')


def strip(places):
    order, secs = [], {}
    for sec, v, _ in places:
        if v not in secs:
            order.append(v); secs[v] = []
        secs[v].append(sec)
    if len(order) < 2:
        return ""
    rows = []
    for v in order:
        cover = span(secs[v])
        rows.append(f'<li><a href="#vid-{v}"><span class="vdot"></span><span class="vt">{html.escape(TITLES[v])}</span>'
                    f'<span class="vs">{cover}</span></a></li>')
    return ('<div class="box" id="vid-strip"><span class="tag">Prefer watching?</span>\n'
            f'<p style="margin:4px 0 0">{len(order)} videos cover {cover_all(places)}. '
            'Watch one, then read its sections for the detail.</p>\n'
            f'<ul class="vlist">{"".join(rows)}</ul></div>\n')


def clean(s):
    s = re.sub(r'<div class="box video" data-vid="\w+"[^\n]*\n<div style="position:relative[^\n]*\n<details class="vchaps">[^\n]*\n<p style[^\n]*\n', "", s)
    s = re.sub(r'\n?<div class="box" id="vid-list">.*?</div>\n', "", s, flags=re.S)
    s = re.sub(r'<style id="vid-css">.*?</script>\n', "", s, flags=re.S)
    s = re.sub(r'<div class="box video" data-vid="\w+"[^\n]*\n<div style="position:relative[^\n]*\n<iframe[^\n]*\n<p style[^\n]*\n', "", s)
    # this layout
    s = re.sub(r'<div class="box video" id="vid-\w+"[^\n]*\n<button[^\n]*\n<p class="vmeta">[^\n]*\n', "", s)
    s = re.sub(r'<button type="button" class="vcont"[^\n]*\n', "", s)
    s = re.sub(r'<div class="box" id="vid-strip">.*?</ul></div>\n', "", s, flags=re.S)
    return s


targets = sys.argv[1:] or list(PLACES)
for note in targets:
    places = PLACES[note]
    for name in (note, note[:5] + note[5:].lower()):
        p = SITE / name
        if not p.exists():
            continue
        s = clean(p.read_text())
        s = s.replace("</head>", CSS_JS + "</head>", 1)
        seen = {}
        for sec, v, _ in places:
            seen.setdefault(v, []).append(sec)
        done = set()
        for sec, v, start in places:
            m = re.search(rf'<section id="{sec}"[^>]*>\s*<h2>.*?</h2>\n?', s, re.S)
            if not m:
                raise SystemExit(f"{name}: section {sec} not found")
            ins = cont(v, start) if v in done else card(v, seen[v])
            done.add(v)
            s = s[:m.end()] + ins + s[m.end():]
        st = strip(places)
        if st:
            if "<!--vid-strip-->" in s:
                s = re.sub(r"<!--vid-strip-->\n?", lambda _: "<!--vid-strip-->\n" + st, s, count=1)
            else:
                m = re.search(r'(<section id="s0".*?)(</section>)', s, re.S)
                if m:
                    s = s[:m.start(2)] + st + s[m.start(2):]
        p.write_text(s)
        print(name, len(places), "videos placed")
