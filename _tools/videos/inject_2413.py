"""Insert MECH2413 explainer videos into the notes (and their lowercase twins),
in the MECH2407 C3b style: one plain video box under each sub-chapter heading.

A video that teaches several sub-chapters appears under each of them, starting at
the part that teaches that sub-chapter (the first one starts at 0:00 so the cold
open and recap are kept). Re-running replaces earlier insertions (data-vid boxes),
and also removes the older chips/list layout.
"""
import html, re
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


def mmss(t):
    return f"{t // 60}:{t % 60:02d}"


def box(v, start):
    yid, title = IDS[v], TITLES[v]
    e = html.escape
    tag = f"Video · {e(title)}" + (f" · from {mmss(start)}" if start else "")
    q_embed = f"?start={start}" if start else ""
    q_link = f"?t={start}" if start else ""
    return (
        f'<div class="box video" data-vid="{v}" style="margin:18px 0 6px"><span class="tag">{tag}</span>\n'
        '<div style="position:relative;width:100%;aspect-ratio:16/9;border-radius:6px;overflow:hidden;background:#000;margin-top:6px">\n'
        f'<iframe src="https://www.youtube-nocookie.com/embed/{yid}{q_embed}" title="{e(title)}" '
        'style="position:absolute;inset:0;width:100%;height:100%;border:0" '
        'allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" '
        'referrerpolicy="strict-origin-when-cross-origin" allowfullscreen loading="lazy"></iframe></div>\n'
        f'<p style="font-size:.88rem;color:var(--muted);margin:6px 0 0">Can\'t see it? '
        f'<a href="https://youtu.be/{yid}{q_link}">Watch on YouTube</a>.</p></div>\n')


def clean(s):
    # older layout (chips + list + css/js) and earlier runs of this layout
    s = re.sub(r'<div class="box video" data-vid="\w+"[^\n]*\n<div style="position:relative[^\n]*\n<details class="vchaps">[^\n]*\n<p style[^\n]*\n', "", s)
    s = re.sub(r'\n?<div class="box" id="vid-list">.*?</div>\n', "", s, flags=re.S)
    s = re.sub(r'<style id="vid-css">.*?</script>\n', "", s, flags=re.S)
    s = re.sub(r'<div class="box video" data-vid="\w+"[^\n]*\n<div style="position:relative[^\n]*\n<iframe[^\n]*\n<p style[^\n]*\n', "", s)
    return s


for note, places in PLACES.items():
    for name in (note, note[:5] + note[5:].lower()):
        p = SITE / name
        if not p.exists():
            continue
        s = clean(p.read_text())
        for sec, v, start in places:
            m = re.search(rf'<section id="{sec}"[^>]*>\s*<h2>.*?</h2>\n?', s, re.S)
            if not m:
                raise SystemExit(f"{name}: section {sec} not found")
            s = s[:m.end()] + box(v, start) + s[m.end():]
        p.write_text(s)
        print(name, len(places), "boxes")
