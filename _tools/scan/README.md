# Site scans
- `python3 links.py` (run from the repo root): every local file, link and #anchor on every page, outside hosts, maths without MathJax. Tech-tree anchors are handled by JS and show as false alarms.
- `render.py OUT.json page1.html page2.html ...` (serve the repo on localhost:8765 with a threaded server first): opens each page in Chrome, waits for MathJax, records raw LaTeX left over, MathJax errors, red (unknown-command) text, script errors and 404s. Run at most two at once on a 2-CPU machine. It reads the page-check code from `render_js.py`.
