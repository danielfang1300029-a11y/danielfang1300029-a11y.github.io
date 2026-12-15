/* Recall cards: tap a cross-chapter reference (a.xref) to open a small card with what that
   section is about, right where you are reading. Data: window.RECALL (recall-data.js). */
(function () {
  var R = window.RECALL; if (!R) return;
  var css = document.createElement('style');
  css.textContent =
    'a.xref{text-decoration:underline dotted;text-underline-offset:3px;cursor:pointer}' +
    'a.xref::after{content:" \\25B8";font-size:.75em;opacity:.7}' +
    'a.xref.open::after{content:" \\25BE"}' +
    '.rcard{margin:.6rem 0 1rem;padding:.75rem .9rem;border-left:3px solid var(--accent,#0b6e8a);background:var(--accent-soft,#e1f0f4);border-radius:0 10px 10px 0;font-size:.95em;line-height:1.5}' +
    '.rcard .rc-k{font-family:var(--mono,monospace);font-size:.72em;letter-spacing:.08em;text-transform:uppercase;color:var(--accent,#0b6e8a);margin-bottom:.2rem}' +
    '.rcard .rc-t{font-weight:600;margin-bottom:.35rem}' +
    '.rcard .rc-eq{overflow-x:auto;margin:.3rem 0}' +
    '.rcard p{margin:.3rem 0}' +
    '.rcard ul{margin:.3rem 0 .3rem 1.1rem;padding:0}' +
    '.rcard .rc-a{display:inline-block;margin-top:.35rem;font-size:.9em}' +
    '@media print{.rcard{display:none}}';
  document.head.appendChild(css);

  function key(a) {
    var h = a.getAttribute('href') || '', i = h.indexOf('#');
    var f = (i < 0 ? h : h.slice(0, i)).toLowerCase(), id = i < 0 ? '' : h.slice(i + 1);
    return R[f + '#' + id] ? f + '#' + id : (R[f] ? f : null);
  }
  function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;'); }
  function build(k, a) {
    var c = R[k], d = document.createElement('div'), h = '';
    d.className = 'rcard';
    if (k.indexOf('#') < 0) {
      h += '<div class="rc-k">Chapter ' + esc(c.ch) + '</div><div class="rc-t">' + esc(c.t) + '</div>';
      if (c.list && c.list.length) h += '<p>Covers:</p><ul>' + c.list.map(function (t) { return '<li>' + esc(t) + '</li>'; }).join('') + '</ul>';
      h += '<a class="rc-a" href="' + a.getAttribute('href') + '">Open chapter ' + esc(c.ch) + ' →</a>';
    } else {
      h += '<div class="rc-k">' + esc(c.ch) + (c.n ? ' · §' + esc(c.n) : '') + '</div><div class="rc-t">' + esc(c.t) + '</div>';
      if (c.i) h += '<p>' + esc(c.i) + '</p>';
      if (c.eq) h += '<div class="rc-eq">\\[' + esc(c.eq) + '\\]</div>';
      if (c.w) h += '<p><b>In words:</b> ' + esc(c.w) + '</p>';
      h += '<a class="rc-a" href="' + a.getAttribute('href') + '">Open the full section →</a>';
    }
    d.innerHTML = h;
    return d;
  }
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a.xref');
    if (!a || e.target.closest('.rcard')) return;
    var k = key(a); if (!k) return;
    e.preventDefault();
    if (a._card) { a._card.remove(); a._card = null; a.classList.remove('open'); return; }
    var host = a.closest('p,li,dd,td,.box,details') || a.parentNode;
    var card = build(k, a);
    if (/^(LI|DD|TD)$/.test(host.tagName)) host.appendChild(card); else host.parentNode.insertBefore(card, host.nextSibling);
    a._card = card; a.classList.add('open');
    if (window.MathJax && MathJax.typesetPromise) MathJax.typesetPromise([card]).catch(function () {});
  });
})();
