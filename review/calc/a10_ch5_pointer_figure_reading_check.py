#!/usr/bin/env python3
"""A10 Ch5 supplement: (1) do Vol10 Ch5's pointers resolve; (2) do quoted figures occur in the cited text;
(3) is the 'common core: about 15-20 hours of reading' claim consistent with the size of the chapters it lists;
(4) internal consistency counts.  Reads the starter zip directly (read-only).
Usage: python3 review/calc/a10_ch5_pointer_figure_reading_check.py [zip]"""
import re, sys, zipfile, collections
Z = sys.argv[1] if len(sys.argv) > 1 else "How-To-Rebuild-Humanity-starter.zip"
zf = zipfile.ZipFile(Z)
def rd(n):
    m = [x for x in zf.namelist() if x.endswith("originals/Vol%02d.md" % n)][0]
    return zf.read(m).decode("utf-8").split("\n")
V = {n: rd(n) for n in range(1, 11)}
CH = re.compile(r"^#\s+(?:Volume|Vol)\s+(\d+)\s*,?\s*(?:Chapter|Ch)\s+(\d+)\b(.*)")
CH8 = re.compile(r"^#{1,2}\s+Chapter\s+(\d+)\s*:")
spans = {}   # key -> (vol, start, end) 0-based
for v, L in V.items():
    cur = None; seen = set(); starts = []
    for i, l in enumerate(L):
        m = CH.match(l); m8 = CH8.match(l); key = None
        if m and int(m.group(1)) == v:
            key = "V%dC%d" % (v, int(m.group(2)))
            if key in seen and v == 1 and key == "V1C1" and "Water" in m.group(3): key = "V1C1b"
        elif m8: key = "V%dC%d" % (v, int(m8.group(1)))
        if key and key != cur:
            starts.append((i, key)); cur = key; seen.add(key)
    for j, (i, key) in enumerate(starts):
        e = starts[j + 1][0] if j + 1 < len(starts) else len(L)
        a = spans.get(key)
        spans[key] = (v, i, e) if a is None else (v, a[1], max(a[2], e))
def words(key): v, s, e = spans[key]; return len(" ".join(V[v][s:e]).split())
# --- chapter 5 text
v10s = spans["V10C5"]; L5 = V[10][v10s[1]:v10s[2]]
print("V10C5 span: file lines %d-%d (%d lines, %d words)" % (v10s[1] + 1, v10s[2], len(L5), words("V10C5")))
HEAD = re.compile(r"^(#{1,6})\s+(.*)")
def hlabel(t):
    t = re.sub(r"[*`_]", "", t).strip()
    m = re.match(r"(?:Part|PART|Section|§|Card)?\s*([A-Z]?\d+(?:\.\d+)*[a-z]?)\b", t)
    return m.group(1) if m else None
# (1a) internal "Section N.N" pointers inside Ch5
own = set(); 
for l in L5:
    m = HEAD.match(l)
    if m:
        lab = hlabel(m.group(2))
        if lab: own.add(lab)
main = L5[: next(i for i, l in enumerate(L5) if l.startswith("# Volume 10, Chapter 5 — How to Use This Library: Revision Pass 3"))] if any(l.startswith("# Volume 10, Chapter 5 — How to Use This Library: Revision Pass 3") for l in L5) else L5
SEC = re.compile(r"\bSections?\s+(\d+(?:\.\d+)*[a-z]?(?:\s*(?:,|and|–|-)\s*\d+(?:\.\d+)*[a-z]?)*)")
tot = 0; bad = collections.Counter(); lines = {}
for i, l in enumerate(main):
    for m in SEC.finditer(l):
        for lab in re.findall(r"\d+(?:\.\d+)*[a-z]?", m.group(1)):
            tot += 1
            if lab not in own:
                bad[lab] += 1; lines.setdefault(lab, []).append(v10s[1] + i + 1)
print("\n(1a) internal 'Section x' pointers in the Ch5 main text: %d; unresolved labels: %d" % (tot, len(bad)))
for lab, n in sorted(bad.items()): print("     Section %-8s not a Ch5 heading label (x%d), lines %s" % (lab, n, lines[lab][:4]))
# (1b) external pointers
HV = {}
for key, (v, s, e) in spans.items():
    out = set()
    for l in V[v][s:e]:
        m = HEAD.match(l)
        if m:
            lab = hlabel(m.group(2))
            if lab: out.add(lab)
    HV[key] = out
vol_labels = {v: set().union(*[HV[k] for k in HV if k.startswith("V%dC" % v)]) for v in range(1, 11)}
REF = re.compile(r"\b(V(\d+)C(\d+)(b?)(?:-p\d)?)\s*(?:,\s*)?(?:§|Part\s|Parts\s|Sections?\s|s\s)\s*([A-Z]?\d+(?:\.\d+)*)")
ok = okv = miss = 0; missing = []; okp = 0; okmain_elsewhere = []
for i, l in enumerate(main):
    for m in REF.finditer(l):
        tok, v, c, b, lab = m.group(1), int(m.group(2)), int(m.group(3)), m.group(4), m.group(5)
        key = "V%dC%d%s" % (v, c, b)
        if v > 10 or key not in HV: miss += 1; missing.append((v10s[1] + i + 1, tok, lab, "no chapter key")); continue
        if "-p" in tok:
            if lab in vol_labels[v]: okv += 1; okp += 1
            else: miss += 1; missing.append((v10s[1] + i + 1, tok, lab, "label not in volume"))
        else:
            if lab in HV[key]: ok += 1
            elif lab in vol_labels[v]: okv += 1; okmain_elsewhere.append((v10s[1] + i + 1, tok, lab))
            else: miss += 1; missing.append((v10s[1] + i + 1, tok, lab, "label not in volume"))
print("\n(1b) external 'V#C# §x' pointers in the Ch5 main text: %d; in named chapter %d; elsewhere in same volume %d; not found %d" % (ok + okv + miss, ok, okv, miss))
for mm in missing[:25]: print("     line %d: %s §%s (%s)" % mm)
print("     of the %d 'elsewhere in volume' hits, %d point at an addendum (-pN; label found somewhere in the volume, not checked against the addendum's own span) and %d point at a main chapter whose own span lacks the label:" % (okv, okp, len(okmain_elsewhere)))
for mm in okmain_elsewhere[:20]: print("       line %d: %s §%s" % mm)
# (2) figure presence checks   (key, pattern, claim)
CLAIMS = [
 ("V8C4", r"79\.9|about 80 days|80 days", "reserve about 80 days (V8C4-p3 s25.1)"),
 ("V8C4", r"\b93\s?%", "band of 30 needs about 93 % of labour (s27.3)"),
 ("V8C4", r"\b82\s?%", "communal cooking about 82 % (s27)"),
 ("V8C4", r"\b15\s?%", "famine shelf about 15 % of annual energy (s27.5)"),
 ("V8C4", r"450.{0,6}500", "450-500 spare person-days a month Nov-Apr, 100-person village (s29)"),
 ("V1C4", r"6\.6", "CPR at V1C4 s6.6"),
 ("V7C6", r"twelve months|12 months", "scribe course about twelve months (V7C6-p3)"),
 ("V7C6", r"2.{0,3}3 hours|two to three hours", "copying stretch 2-3 hours (V7C6-p3 s D)"),
 ("V10C2", r"20 May", "last spring frost 20 May on the V10C2 card"),
 ("V10C2", r"1 June", "tender crops 1 June"),
 ("V1C6", r"\b15 cm", "ice 15 cm on foot in V1C6"),
 ("V1C6", r"\b10 cm", "ice 10 cm in V1C6 (QA says wrong)"),
 ("V6C5", r"\b10 cm", "ice 10 cm in V6C5 (QA says wrong)"),
 ("V1C1b", r"\b10 cm", "ice 10 cm in V1C1b"),
]
print("\n(2) FIGURE PRESENCE (does the quoted figure occur anywhere in the named chapter span, addenda included?)")
for key, pat, claim in CLAIMS:
    v, s, e = spans[key]; txt = "\n".join(V[v][s:e]); hits = re.findall(pat, txt)
    print("   %-6s %3d hit(s)  %s" % (key, len(hits), claim))
# (3) reading time for the 'common core'
CORE = [("V1C1", 1.0), ("V1C1b", 1.0), ("V10C1", 1.0), ("V1C2", 1.0), ("V1C3", 1.0), ("V1C4", 1.0), ("V3C1", 1.0), ("V3C2", 1.0), ("V1C6", 1.0), ("V3C6", 1.0), ("V10C2", 1.0), ("V10C3", 1.0)]
print("\n(3) COMMON CORE s3.1 (12 items; whole chapter counted, addenda included = upper bound; Ch5 says about 15-20 h)")
W = {k: words(k) for k, _ in CORE}
# V10C1 s0-s5 only: count words from chapter start to heading of part 6 (if found)
v, s, e = spans["V10C1"]; cut = None
for i in range(s, e):
    m = HEAD.match(V[10][i])
    if m and re.match(r"(?:Part\s+)?(6|7)\b", re.sub(r"[*]", "", m.group(2)).strip()): cut = i; break
if cut: W["V10C1"] = len(" ".join(V[10][s:cut]).split()); print("   V10C1 s0-s5 counted to line %d: %d words (whole chapter %d)" % (cut + 1, W["V10C1"], words("V10C1")))
for k in W: print("   %-6s %7d words" % (k, W[k]))
T = sum(W.values()); T2 = T - W["V10C3"] - W["V10C2"]
print("   total all 12 (V10C3 as a read-through) %d words; excluding V10C2/V10C3 (look-up cards) %d words" % (T, T2))
for wpm in (150, 200, 238, 300):
    print("   at %3d wpm: all 12 = %5.1f h;  ten read-through chapters = %5.1f h" % (wpm, T / wpm / 60.0, T2 / wpm / 60.0))
print("   a 15-20 h budget at 238 wpm covers %d to %d words (%.0f %% to %.0f %% of the ten read-through chapters)" % (15 * 60 * 238, 20 * 60 * 238, 100.0 * 15 * 60 * 238 / T2, 100.0 * 20 * 60 * 238 / T2))
print("   NOTE 238 wpm = recalled mean adult silent-reading rate for non-fiction (Brysbaert 2019 meta-analysis, remembered, NOT re-opened; unverified). 150 wpm is the usual slow rate for study reading.")
# (4) internal counts
print("\n(4) INTERNAL COUNTS")
i0 = next(i for i, l in enumerate(L5) if l.startswith("### 5.3"))
rows = []
for l in L5[i0 + 1:]:
    if l.startswith("###"): break
    m = re.match(r"\|\s*(\d+)\s*\|", l)
    if m: rows.append(int(m.group(1)))
print("   s5.3 titled 'first ten skills': table rows numbered", rows[0], "to", rows[-1], "=", len(rows), "rows")
i1 = next(i for i, l in enumerate(L5) if l.startswith("### 5.4"))
wk = []
for l in L5[i1 + 1:]:
    if l.startswith("###"): break
    m = re.match(r"\|\s*(\d+)(?:–(\d+))?\s*\|", l)
    if m: wk.append((int(m.group(1)), int(m.group(2) or m.group(1))))
print("   s5.4 teacher's course weeks covered:", wk, "-> covers 1 to", wk[-1][1], "with no gap:", all(wk[j][0] == wk[j - 1][1] + 1 for j in range(1, len(wk))))
print("   s7 case count: ", len(re.findall(r"^#{3,4}\s+(?:7\.\d+:?\s*)?Case\s+\d+|^###\s+7\.\d+\s+Case\s+\d+", "\n".join(L5), re.M)), "headed cases (script pattern; check by hand)")
i8 = next(i for i, l in enumerate(L5) if l.startswith("### 8.1")); j8 = next(i for i, l in enumerate(L5) if l.startswith("### 8.2"))
nums = [int(re.match(r"\|\s*(\d+)\s*\|", l).group(1)) for l in L5[i8:j8] if re.match(r"\|\s*\d+\s*\|", l)]
print("   s8.1 failure-mode table: %d numbered rows, numbers %d to %d, sequential: %s" % (len(nums), nums[0], nums[-1], nums == list(range(1, len(nums) + 1))))
print("   numbered ## headings in the Ch5 main text:", [re.match(r"## (\d+)\.", l).group(1) for l in L5 if re.match(r"## \d+\.", l)], "(11-13 absent; s14 intro says 'Sections 1-13')")
print("\n(3b) PER-ITEM READING HOURS (whole chapter, addenda included; V10C1 = s0-s5 only)")
print("   %-6s %7s %8s %8s %8s" % ("item", "words", "150 wpm", "238 wpm", "300 wpm"))
for k in W: print("   %-6s %7d %7.2f h %7.2f h %7.2f h" % (k, W[k], W[k] / 150 / 60.0, W[k] / 238 / 60.0, W[k] / 300 / 60.0))
print("   sum    %7d %7.1f h %7.1f h %7.1f h" % (T, T / 150 / 60.0, T / 238 / 60.0, T / 300 / 60.0))
print("   30-day plan at 1 h a day of reading: %d h of the 150 wpm total fits in 30 days" % 30)
print("   unit-numbers per 1,000 words, s6.10 item 1 chapters (from the library-size script; regex count):")
for k, n in (("V1C1", 53), ("V1C1b", 286), ("V1C3", 84), ("V1C4", 152), ("V3C1", 184), ("V3C2", 338)):
    print("     %-6s %5.1f" % (k, 1000.0 * n / words(k)))
