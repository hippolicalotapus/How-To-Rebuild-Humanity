#!/usr/bin/env python3
"""Plate A10-P07 from the output numbers of the two Ch3 check scripts (values typed from the .out.txt files)."""
import sys
out = sys.argv[1]
# panel 1: 1458 references: 1367 in named chapter, 90 same volume other span, 1 parse artefact (resolves on inspection)
p1 = [("in named chapter", 1367), ("same volume, other span", 90), ("parse artefact", 1)]
# panel 2: term-stem search: ticked 208 hit/13 no, unticked 284 hit/43 no
W, H = 700, 385
s = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" font-family="sans-serif" font-size="12">' % (W, H, W, H),
     '<rect width="%d" height="%d" fill="#fff" stroke="#000"/>' % (W, H),
     '<text x="20" y="26" font-size="15" font-weight="bold">Plate A10-P07. Vol10 Ch3 reference checks (script results)</text>',
     '<text x="20" y="48">Panel A: 1,458 section references; bar length 600 px = 1,458</text>']
x = 40; y = 60
for lab, n in p1:
    w = n / 1458.0 * 600
    fill = {"in named chapter": "#555", "same volume, other span": "#bbb", "parse artefact": "#000"}[lab]
    s.append('<rect x="%.1f" y="%d" width="%.1f" height="26" fill="%s" stroke="#000"/>' % (x, y, max(w, 2), fill))
    s.append('<text x="%.1f" y="%d">%s: %d (%.1f %%)</text>' % (40, y + 44, lab, n, 100.0 * n / 1458))
    x += max(w, 2); y_text = y
    y += 0
    # stack horizontally; labels listed below
    s[-1] = s[-1]
# re-place labels as a vertical list
s = [t for t in s if not (t.startswith("<text") and "%)" in t and "Panel" not in t)]
for i, (lab, n) in enumerate(p1):
    s.append('<text x="40" y="%d">%s: %d (%.1f %%)</text>' % (118 + 16 * i, lab, n, 100.0 * n / 1458))
s.append('<text x="20" y="190">Panel B: share of entry-reference pairs whose cited section contains the term stem</text>')
rows = [("ticked (claimed checked)", 208, 13), ("not ticked", 284, 43)]
y = 204
for lab, hit, no in rows:
    tot = hit + no; wh = hit / tot * 400; wn = no / tot * 400
    s.append('<text x="40" y="%d">%s, n=%d</text>' % (y + 12, lab, tot))
    s.append('<rect x="230" y="%d" width="%.1f" height="22" fill="#555" stroke="#000"/>' % (y, wh))
    s.append('<rect x="%.1f" y="%d" width="%.1f" height="22" fill="#fff" stroke="#000"/>' % (230 + wh, y, wn))
    s.append('<text x="%.1f" y="%d" fill="#fff" font-weight="bold">%.1f %% hit</text>' % (240, y + 15, 100.0 * hit / tot))
    s.append('<text x="%.1f" y="%d">%d no-hit</text>' % (230 + wh - 62 if wn < 60 else 230 + wh + 4, y + 40, no))
    y += 56
s.append('<line x1="230" y1="%d" x2="630" y2="%d" stroke="#000"/>' % (y, y))
s.append('<text x="230" y="%d">0</text><text x="620" y="%d">100 %%</text>' % (y + 14, y + 14))
s.append('<text x="20" y="%d" font-size="11">Dark = term stem found in cited section. A no-hit is a flag for a person to read, not proof of error (spelling variants, e.g. graywater/greywater).</text>' % (H - 22))
s.append('<text x="20" y="%d" font-size="11">Source: review/calc/a10_ch3_glossary_xref_check.py and a10_ch3_term_in_section_check.py. Draft; no specialist review.</text>' % (H - 8))
s.append('</svg>')
open(out, "w").write("\n".join(s))
