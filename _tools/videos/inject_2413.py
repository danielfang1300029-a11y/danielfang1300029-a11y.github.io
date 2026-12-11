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
    "V03": "Cutting a beam: N, V and M", "V04": "Couples and Macaulay brackets",
    "V05": "Distributed loads and the q–V–M chain", "V07": "Stress and strain along one line",
    "V08": "Hooke's law in two and three directions", "V09": "Turning the cube: principal stresses",
    "V10": "Mohr's circle", "P1": "Free vibration of a mass on a spring", "P2": "Gears and gear trains",
}
IDS = {"V03": "vUpDByn04gg", "V04": "LEUCxXwMi98", "V05": "k2ND5cKp3Kc", "V07": "5_YTKBm7U6Q",
       "V08": "lqYnrzTp1Qo", "V09": "vL8qoBb1AuM", "V10": "oBnBPhjcIRY", "P1": "0cOelnpVdDQ",
       "P2": "g_Bb7uJCkJo"}
# note -> [(section id, video, start seconds)]  (start = first line of that part, timing_dean.json)
PLACES = {
    "note-S2.html": [("s1", "V03", 0), ("s2", "V03", 324), ("s3", "V04", 0), ("s4", "V04", 675),
                     ("s5", "V05", 0), ("s6", "V05", 361), ("s7", "V05", 713)],
    "note-S3.html": [("s1", "V07", 0), ("s2", "V07", 216), ("s3", "V07", 434), ("s4", "V07", 556),
                     ("s5", "V07", 628), ("s6", "V07", 769), ("s7", "V07", 925),
                     ("s8", "V08", 0), ("s9", "V08", 420), ("s11", "V08", 691), ("s12", "V08", 749),
                     ("s13", "V09", 0), ("s14", "V09", 277), ("s15", "V09", 547), ("s16", "V09", 791),
                     ("s17", "V10", 0)],
    "note-D1.html": [("p1", "P1", 0)],
    "note-D2.html": [("p1", "P2", 0)],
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


def secnum(sec):
    return re.sub(r"\D", "", sec)


def card(v, secs):
    yid, title, e = IDS[v], TITLES[v], html.escape
    nums = [secnum(s) for s in secs]
    cover = f"§{nums[0]}" if len(nums) == 1 else f"§{nums[0]}–§{nums[-1]}"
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
        nums = [secnum(s) for s in secs[v]]
        cover = f"§{nums[0]}" if len(nums) == 1 else f"§{nums[0]}–§{nums[-1]}"
        rows.append(f'<li><a href="#vid-{v}"><span class="vdot"></span><span class="vt">{html.escape(TITLES[v])}</span>'
                    f'<span class="vs">{cover}</span></a></li>')
    return ('<div class="box" id="vid-strip"><span class="tag">Prefer watching?</span>\n'
            f'<p style="margin:4px 0 0">{len(order)} videos cover §{secnum(places[0][0])}–§{secnum(places[-1][0])}. '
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
                s = s.replace("<!--vid-strip-->", "<!--vid-strip-->\n" + st, 1)
            else:
                m = re.search(r'(<section id="s0".*?)(</section>)', s, re.S)
                if m:
                    s = s[:m.start(2)] + st + s[m.start(2):]
        p.write_text(s)
        print(name, len(places), "videos placed")
