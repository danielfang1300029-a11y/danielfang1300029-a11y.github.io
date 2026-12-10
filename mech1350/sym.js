/* Symbols dock: a bar pinned to the bottom of the screen that lists the symbols used in the
   section you are reading. Tap the bar to show/hide meanings; it follows you as you scroll.
   Data comes from window.SYMS = {secs:{sectionId:[[tex,meaning],...]}, all:[...]} (built by build_syms.py). */
(function () {
  var S = window.SYMS; if (!S || !S.secs) return;
  var KEY = 'pack-sym-open', mode = 'sec';
  var open; try { open = localStorage.getItem(KEY); } catch (e) {}
  open = open === null || open === undefined ? window.innerWidth >= 1000 : open === '1';

  var css = document.createElement('style');
  css.textContent =
    '#symdock{position:fixed;z-index:50;left:max(8px,env(safe-area-inset-left,0px));right:max(8px,env(safe-area-inset-right,0px));bottom:max(8px,env(safe-area-inset-bottom,0px));' +
    'background:var(--card,#fff);color:var(--ink,#17212b);border:1px solid var(--line,#d5dce3);border-radius:14px;box-shadow:0 6px 24px rgba(0,0,0,.18);font-family:var(--body,system-ui);font-size:14px;line-height:1.45;overflow:hidden}' +
    '@media (min-width:1000px){#symdock{left:auto;width:340px;right:16px;bottom:16px}}' +
    '#symdock .sd-bar{display:flex;align-items:center;gap:8px;width:100%;padding:7px 10px;border:0;background:var(--accent-soft,#e1f0f4);color:inherit;font:inherit;cursor:pointer;text-align:left}' +
    '#symdock .sd-t{font-weight:600;color:var(--accent,#0b6e8a);white-space:nowrap;font-size:13px}' +
    '#symdock .sd-chips{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;color:var(--ink);font-size:13px}' +
    '#symdock .sd-chips mjx-container{margin:0 3px!important}' +
    '#symdock .sd-arr{font-size:12px;color:var(--muted,#5b6875);transition:transform .2s}' +
    '#symdock.open .sd-arr{transform:rotate(180deg)}' +
    '#symdock.open .sd-chips{visibility:hidden}' +
    '#symdock .sd-body{display:none;max-height:min(42vh,360px);overflow:auto;padding:4px 12px 10px;overscroll-behavior:contain}' +
    '#symdock.open .sd-body{display:block}' +
    '#symdock .sd-tabs{display:flex;gap:6px;margin:6px 0 4px}' +
    '#symdock .sd-tabs button{font:inherit;font-size:12px;border:1px solid var(--line);background:transparent;color:var(--muted);border-radius:99px;padding:1px 10px;cursor:pointer}' +
    '#symdock .sd-tabs button[aria-pressed="true"]{background:var(--accent);border-color:var(--accent);color:var(--card)}' +
    '#symdock dl{display:grid;grid-template-columns:minmax(52px,max-content) 1fr;gap:5px 12px;margin:4px 0 0}' +
    '#symdock dt{font-weight:600;overflow-x:auto} #symdock dd{margin:0;color:var(--ink)}' +
    '#symdock .sd-none{color:var(--muted);margin:6px 0}' +
    '@media (max-width:999px){body{padding-bottom:64px}}' +
    '@media print{#symdock{display:none}}';
  document.head.appendChild(css);

  var dock = document.createElement('aside');
  dock.id = 'symdock'; dock.setAttribute('aria-label', 'Symbols in this section');
  dock.innerHTML = '<button class="sd-bar" type="button" aria-expanded="false"><span class="sd-t">Symbols</span>' +
    '<span class="sd-chips"></span><span class="sd-arr">▲</span></button>' +
    '<div class="sd-body"><div class="sd-tabs"><button type="button" data-m="sec" aria-pressed="true">This section</button>' +
    '<button type="button" data-m="all" aria-pressed="false">Whole lecture</button></div><div class="sd-list"></div></div>';
  document.body.appendChild(dock);
  var bar = dock.querySelector('.sd-bar'), chips = dock.querySelector('.sd-chips'), list = dock.querySelector('.sd-list');

  var ids = Object.keys(S.secs), secs = ids.map(function (id) { return document.getElementById(id); });
  var cur = null, cache = {};

  function esc(s) { return s.replace(/&/g, '&amp;').replace(/</g, '&lt;'); }
  function typeset(el) {
    if (window.MathJax && MathJax.typesetPromise) {
      (MathJax.startup && MathJax.startup.promise ? MathJax.startup.promise : Promise.resolve())
        .then(function () { return MathJax.typesetPromise([el]); }).catch(function () {});
    }
  }
  function build(key, items) {
    if (cache[key]) return cache[key];
    var c = document.createElement('div'), ch = document.createElement('span');
    if (!items.length) {
      c.innerHTML = '<p class="sd-none">No symbols in this part. Tap “Whole lecture” for the full list.</p>';
      ch.textContent = 'none here';
    } else {
      c.innerHTML = '<dl>' + items.map(function (it) {
        return '<dt>\\(' + esc(it[0]) + '\\)</dt><dd>' + esc(it[1]).replace(/\\\\\(/g, '\\(') + '</dd>';
      }).join('') + '</dl>';
      ch.innerHTML = items.map(function (it) { return '\\(' + esc(it[0]) + '\\)'; }).join(' · ');
    }
    return (cache[key] = { list: c, chips: ch });
  }
  function show() {
    var key = mode === 'all' ? '_all' : cur, items = mode === 'all' ? S.all : (S.secs[cur] || []);
    if (key == null) return;
    var b = build(key, items), cb = build(cur, S.secs[cur] || []);
    list.replaceChildren(b.list); chips.replaceChildren(cb.chips);
    /* typeset only what is on screen: MathJax cannot measure maths inside a hidden panel */
    if (!cb.chips._ts) { cb.chips._ts = 1; typeset(cb.chips); }
    if (open && !b.list._ts) { b.list._ts = 1; typeset(b.list); }
  }
  function pick() {
    var y = window.innerHeight * 0.35, id = ids[0];
    for (var i = 0; i < secs.length; i++) { if (secs[i] && secs[i].getBoundingClientRect().top <= y) id = ids[i]; }
    if (id !== cur) { cur = id; show(); }
  }
  function setOpen(o) {
    open = o; dock.classList.toggle('open', o); bar.setAttribute('aria-expanded', o ? 'true' : 'false');
    if (o) { var cl = list.firstChild; if (cl && !cl._ts) { cl._ts = 1; typeset(cl); } }
    try { localStorage.setItem(KEY, o ? '1' : '0'); } catch (e) {}
  }
  bar.addEventListener('click', function () { setOpen(!open); });
  dock.querySelector('.sd-tabs').addEventListener('click', function (e) {
    var m = e.target.getAttribute && e.target.getAttribute('data-m'); if (!m) return;
    mode = m; dock.querySelectorAll('.sd-tabs button').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-m') === m ? 'true' : 'false'); });
    show();
  });
  var tick = false;
  window.addEventListener('scroll', function () { if (!tick) { tick = true; requestAnimationFrame(function () { tick = false; pick(); }); } }, { passive: true });
  window.addEventListener('resize', pick);
  setOpen(open); pick();
})();
