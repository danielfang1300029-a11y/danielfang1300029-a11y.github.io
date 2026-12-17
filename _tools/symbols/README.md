# Symbols bar tooling

Pinned bar at the bottom of every note/guide page listing the symbols used in the section on screen; tap to see meanings, "Whole lecture" tab for all.

- `sym.js` — the bar (copy into the pack folder as `<code>/sym.js`).
- `packs/<code>.py` — the course's dictionary: `LEC(filename)` maps a page to a chapter key; `D[chapter]` is a list of
  `(tex, meaning, regex, scope[, sections])`. scope `'m'` = match in maths only, `'t'` = maths + text.
  `sym(letter, extra)` matches a lone letter (not part of a word, macro or subscript). Optional `sections` limits an entry to those note section ids (for letters whose meaning changes inside a chapter).
- `build.py ROOT CODE` — finds which symbols appear in each `<section id>` and writes `window.SYMS` plus `<script src="sym.js">` between `<!--sym-data-->` markers before `</body>` (idempotent; re-run after editing notes). Covers lowercase twins too.

Check after building: open a few sections and read the lists for wrong meanings (same letter, different meaning per chapter → give the chapter its own entry).

## Audit (17 Dec 2026)
Rule: every maths symbol a section shows must be in its bar, unless it only appears inside a worked example / question block whose own statement uses it.
- `audit.py ROOT CODE` prints the number of undefined symbols (target 0). `--dump CH` lists them with context; `--where CH|sym`, `--why CH|sym` find where one comes from; `--json out` writes all.
- `symtok.py` is the shared tokenizer (one token per symbol, products split, `\text`/`\rm` subscripts kept, units and operators dropped). build.py matches entry regexes against these tokens as well as the raw TeX.
- `S(tex, meaning, toks=None, n=None, g=None)` (in build.py) makes an entry from exact symbols (`'M_1 | M_{ini}'`; if `toks` is omitted it is read from `tex`). `n` = note section ids, `g` = guide section ids where it applies (None = everywhere, [] = nowhere).
