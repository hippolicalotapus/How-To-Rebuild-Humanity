#!/usr/bin/env python3
"""A10 Ch5 supplement: how big is the library, and how long does hand-copying the
Section 6.10 priority list take?  Reads the starter zip directly (read-only).
Usage: python3 review/calc/a10_ch5_library_size_copy_time.py [zip]
Chapter spans: a chapter runs from its '# Volume N, Chapter M' heading to the next chapter heading,
so pass addenda that follow a chapter are INCLUDED in that chapter's count (the library binds them there).
Words = whitespace-separated tokens of the markdown text (includes table pipes and markup tokens: slight overcount).
ASSUMPTIONS (not source facts): words per hand-copied page, copyist working days per year."""
import re, sys, zipfile, collections, math
Z = sys.argv[1] if len(sys.argv) > 1 else "How-To-Rebuild-Humanity-starter.zip"
zf = zipfile.ZipFile(Z)
def rd(n):
    m = [x for x in zf.namelist() if x.endswith("originals/Vol%02d.md" % n)][0]
    return zf.read(m).decode("utf-8").split("\n")
CH = re.compile(r"^#\s+(?:Volume|Vol)\s+(\d+)\s*,?\s*(?:Chapter|Ch)\s+(\d+)\b(.*)")
CH8 = re.compile(r"^#{1,2}\s+Chapter\s+(\d+)\s*:")
chap = collections.OrderedDict()      # key -> [words, numeric tokens]
NUM = re.compile(r"\b\d+(?:[.,]\d+)?\s?(?:mg|g|kg|mL|ml|L|litres?|°C|°F|C\b|min(?:utes?)?|h\b|hours?|days?|weeks?|m\b|cm|mm|km|%|percent|tsp|tbsp|cups?|drops?|ppm)", re.I)
for v in range(1, 11):
    L = rd(v); cur = None; seen = set()
    for l in L:
        m = CH.match(l); m8 = CH8.match(l)
        if m and int(m.group(1)) == v:
            c = int(m.group(2)); key = "V%dC%d" % (v, c)
            if key in seen and v == 1 and c == 1 and "Water" in m.group(3): key = "V1C1b"
            if key in seen and key != cur: key = key  # repeated heading (addendum) joins same chapter
            cur = key; seen.add(key)
        elif m8:
            cur = "V%dC%d" % (v, int(m8.group(1))); seen.add(cur)
        if cur is None: continue
        d = chap.setdefault(cur, [0, 0])
        d[0] += len(l.split()); d[1] += len(NUM.findall(l))
tot = sum(d[0] for d in chap.values())
print("CHAPTER WORD COUNTS (addenda included):")
for k, d in chap.items(): print("  %-6s %8d words  %5d unit-numbers" % (k, d[0], d[1]))
print("TOTAL %d words in %d chapter keys" % (tot, len(chap)))
byvol = collections.Counter()
for k, d in chap.items(): byvol[int(re.match(r"V(\d+)", k).group(1))] += d[0]
print("BY VOLUME:", dict(byvol))
# whole-file words for cross-check
whole = sum(len(" ".join(rd(v)).split()) for v in range(1, 11))
print("whole-file words (all ten originals):", whole, " chapter-key sum:", tot, " difference (front matter / unassigned):", whole - tot)
# Section 6.10 priority list, items 1-8 (chapter-level; where the text names sections only, the whole chapter is counted = upper bound)
PRI = [
 ("1 safety tables", ["V1C1", "V1C1b", "V1C4", "V3C1", "V3C2", "V1C3"]),
 ("2 seed/preserve/livestock", ["V2C1", "V2C3", "V2C5"]),
 ("3 quick cards, timeline, glossary, trees", ["V10C2", "V10C1", "V10C3", "V10C4"]),
 ("4 shelter/fire-break/winter house", ["V1C2", "V6C3", "V6C6", "V6C1"]),
 ("5 governance and conflict", ["V8C1", "V8C2"]),
 ("6 maths and teaching", ["V7C1", "V7C6"]),
 ("7 craft", ["V4C1", "V4C2", "V4C3", "V6C2"]),
]
WPP = [250, 350, 500]            # ASSUMED words per hand-copied page
RATE = [2, 3, 4]                 # Vol10 Ch5 s6.5: 2-4 pages/day with checking
cum = 0; rows = []
print("\nPRIORITY LIST (s6.10) cumulative; whole chapters counted (upper bound where only sections are named)")
for name, keys in PRI:
    w = sum(chap[k][0] for k in keys); cum += w
    rows.append((name, w, cum))
    print("  %-42s %8d words  cum %8d (%4.1f %% of library)" % (name, w, cum, 100.0 * cum / tot))
print("\nPAGES = words / words-per-page; ONE copyist days = pages / rate (rate 2,3,4 pages/day, incl. checking)")
for wpp in WPP:
    print(" words/page = %d: whole library %d pages" % (wpp, math.ceil(tot / wpp)))
    for name, w, c in rows:
        p = math.ceil(c / wpp)
        print("   through %-40s %5d pages -> days %4d / %4d / %4d (rate 4/3/2 per day)" % (name, p, math.ceil(p / 4), math.ceil(p / 3), math.ceil(p / 2)))
print("\nVOL10 CLAIM: 400 pages at 2-4 pages/day = 100-200 working days:", 400 / 4, "to", 400 / 2, "days")
print("VOL10 CLAIM: six copyists (with checkers) can copy a 400-page set in a winter term (about 20 weeks):")
for rate in RATE:
    for n in (6,):
        print("   rate %d pages/day, %d copyists: %.1f working days for 400 pages" % (rate, n, 400 / (rate * n)))
print("\nCAPACITY of a team in ONE winter term (20 weeks, 5 working days per week = 100 days; 6 days = 120):")
for n in (2, 6, 12):
    for rate in RATE:
        print("   %2d copyists at %d p/day, 100 days: %5d pages (%.0f %% of the s6.10 items 1-3 at 350 w/p)" % (n, rate, n * rate * 100, 100.0 * n * rate * 100 / math.ceil(rows[2][2] / 350)))
print("\nNUMBERS TO TALLY (s6.5 step 3): unit-numbers in the section 6.10 item 1 chapters:", sum(chap[k][1] for k in PRI[0][1]))
for k in PRI[0][1]: print("   ", k, chap[k][1])
print("\nWHOLE LIBRARY BY A TEAM (working days = pages / (copyists x rate)):")
for wpp in WPP:
    P = math.ceil(tot / wpp)
    for n in (6, 12):
        print("   %d w/p, %2d copyists: %d pages -> %.0f to %.0f working days (rate 4 to 2)" % (wpp, n, P, P / (4 * n), P / (2 * n)))
print("   whole library pages vs Vol10's 400-page figure: %.1f to %.1f times" % (math.ceil(tot / 500) / 400, math.ceil(tot / 250) / 400))
# Plate data (350 w/p, rate 3): cumulative pages and days for the priority list
import json
plate = [(n, math.ceil(c / 350), math.ceil(c / 350 / 3)) for n, w, c in rows]
print("PLATE_DATA", json.dumps(plate))
# SVG plate
W, H, ml, mb, mt, mr = 780, 450, 80, 70, 72, 100
xmax = 1200.0; ymax = 600.0
def X(p): return ml + (W - ml - mr) * p / xmax
def Y(d): return H - mb - (H - mb - mt) * d / ymax
s = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" font-family="sans-serif" font-size="12">' % (W, H, W, H),
     '<rect width="100%" height="100%" fill="white"/>',
     '<text x="%d" y="24" font-size="15" font-weight="bold">A10-P08  Hand-copying the s6.10 priority list: pages and copyist-days (one copyist)</text>' % ml,
     '<text x="%d" y="40" font-size="11">Assumed 350 words per page; band = 4 to 2 pages a day with checking (Vol10 Ch5 s6.5). Whole chapters counted (upper bound).</text>' % ml]
for g in range(0, 1201, 200):
    s.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="#bbb" stroke-dasharray="3,3"/><text x="%.1f" y="%d" text-anchor="middle">%d</text>' % (X(g), mt, X(g), H - mb, X(g), H - mb + 16, g))
for g in range(0, 601, 100):
    s.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#bbb" stroke-dasharray="3,3"/><text x="%d" y="%.1f" text-anchor="end">%d</text>' % (ml, Y(g), W - mr, Y(g), ml - 6, Y(g) + 4, g))
s.append('<rect x="%d" y="%d" width="%d" height="%d" fill="none" stroke="black"/>' % (ml, mt, W - ml - mr, H - mt - mb))
s.append('<text x="%d" y="%d" text-anchor="middle">Cumulative pages to copy (items 1 to n of s6.10)</text>' % ((ml + W - mr) // 2, H - 18))
s.append('<text transform="translate(18,%d) rotate(-90)" text-anchor="middle">Working days, one copyist</text>' % ((mt + H - mb) // 2))
for rate, dash in ((4, "none"), (3, "6,3"), (2, "2,3")):
    pts = " ".join("%.1f,%.1f" % (X(p), Y(p / rate)) for _, p, _ in [(0, 0, 0)] + plate)
    s.append('<polyline points="%s" fill="none" stroke="black" stroke-width="1.6" stroke-dasharray="%s"/>' % (pts, dash))
    s.append('<text x="%.1f" y="%.1f">%d pages/day</text>' % (X(plate[-1][1]) + 6, Y(plate[-1][1] / rate) + 4, rate))
for i, (n, p, d) in enumerate(plate):
    s.append('<circle cx="%.1f" cy="%.1f" r="3" fill="black"/>' % (X(p), Y(p / 3.0)))
    s.append('<text x="%.1f" y="%.1f" font-size="10">%d</text>' % (X(p) + 4, Y(p / 3.0) + 14, i + 1))
s.append('<text x="%d" y="%d" font-size="10">Numbers 1 to 7 = s6.10 items (1 safety, 2 seed/food, 3 cards+timeline+glossary+trees, 4 shelter, 5 governance, 6 maths+teaching, 7 craft)</text>' % (ml, 58))
s.append('</svg>')
import os
out = "development/illustrations/A10/A10-P08-copy-days-vs-priority-list-20261207T000000Z.svg"
os.makedirs(os.path.dirname(out), exist_ok=True)
open(out, "w").write("\n".join(s)); print("wrote", out)
