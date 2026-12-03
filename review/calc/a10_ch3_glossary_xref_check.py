#!/usr/bin/env python3
"""A10 Ch3 check: do the section references in Vol10 Ch3 (Glossary & Master Index)
resolve to real headings in Vol01-Vol09?  Reads the starter zip directly (read-only).
Levels: OK_CHAPTER (label in named chapter's heading span), OK_VOLUME (label exists in the
same volume file but not in the named chapter span: attribution doubtful or chapter
heading missing), MISSING (label not found in any heading of that volume).
Usage: python3 review/calc/a10_ch3_glossary_xref_check.py [zip] """
import re, sys, zipfile, collections, json
Z = sys.argv[1] if len(sys.argv) > 1 else "How-To-Rebuild-Humanity-starter.zip"
zf = zipfile.ZipFile(Z)
def rd(n):
    m = [x for x in zf.namelist() if x.endswith("originals/Vol%02d.md" % n)][0]
    return zf.read(m).decode("utf-8").split("\n")
v10 = rd(10)
# locate Ch3 span
s = next(i for i, l in enumerate(v10) if l.startswith("# Volume 10, Chapter 3"))
e = next(i for i, l in enumerate(v10) if l.startswith("# Volume 10, Chapter 4"))
ch3 = v10[s:e]
print("Vol10 Ch3 span: lines %d-%d (%d lines)" % (s + 1, e, len(ch3)))
HEAD = re.compile(r"^(#{1,6})\s+(.*)")
def label(t):
    t = t.strip().strip("*")
    m = re.match(r"(?:Part|PART|Section|§)\s*(\d+(?:\.\d+)*)", t)
    if m: return m.group(1)
    m = re.match(r"(\d+(?:\.\d+)*)[\.\)\s:—–-]", t + " ")
    return m.group(1) if m else None
heads = {}   # vol -> list of (line, chapter, label)
for v in range(1, 10):
    L = rd(v); cur = None; out = []
    for i, l in enumerate(L):
        m = HEAD.match(l)
        if not m: continue
        if m.group(1) == "#":
            c = re.match(r"(?:Volume|Vol)\s+%d,?\s*(?:Chapter|Ch)\s+(\d+)" % v, m.group(2))
            if c: cur = int(c.group(1))
            elif re.match(r"Volume\s+%d\b" % v, m.group(2)): cur = cur  # volume-level title, chapter unknown
            continue
        lab = label(m.group(2))
        if lab: out.append((i + 1, cur, lab))
    heads[v] = out
REF = re.compile(r"V(\d+)-C(\d+)(w?)((?:[^|;\n]*?))(?=V\d+-C\d|[;|\n]|$)")
SEC = re.compile(r"(?:§§?|Parts?)\s*(\d+(?:\.\d+)*)(?:\s*[–-]\s*(\d+(?:\.\d+)*))?")
res = collections.Counter(); bad = []; total = 0
for off, line in enumerate(ch3):
    if re.match(r"\s*\|?\s*(\*\*)?V\d+-C\d+w?(\*\*)?\s*\|", line): continue   # chapter-key table rows
    for m in REF.finditer(line):
        v, c, w, tail = int(m.group(1)), int(m.group(2)), m.group(3), m.group(4)
        if v > 9: continue
        for sm in SEC.finditer(tail):
            labs = [sm.group(1)]
            total += 1
            lab = sm.group(1)
            inch = [h for h in heads[v] if h[1] == c and h[2] == lab]
            inv = [h for h in heads[v] if h[2] == lab]
            if inch and not w: res["OK_CHAPTER"] += 1
            elif inv: res["OK_VOLUME"] += 1
            else:
                res["MISSING"] += 1; bad.append((s + off + 1, "V%d-C%d%s" % (v, c, w), lab, line.strip()[:110]))
print("references checked:", total); print(dict(res))
print("\nMISSING (label not a heading anywhere in that volume file):")
for b in bad: print("  Vol10 line %d  %s §%s   | %s" % b)

# --- breakdown of OK_VOLUME by chapter code, and the one MISSING item traced to Vol01 ---
brk = collections.Counter()
for off, line in enumerate(ch3):
    if re.match(r"\s*\|?\s*(\*\*)?V\d+-C\d+w?(\*\*)?\s*\|", line): continue
    for m in REF.finditer(line):
        v, c, w, tail = int(m.group(1)), int(m.group(2)), m.group(3), m.group(4)
        if v > 9: continue
        for sm in SEC.finditer(tail):
            lab = sm.group(1)
            if (w or not [h for h in heads[v] if h[1] == c and h[2] == lab]) and [h for h in heads[v] if h[2] == lab]:
                brk["V%d-C%d%s" % (v, c, w)] += 1
print("\nOK_VOLUME by chapter code (chapter heading span differs, or chapter has no own heading, or the w-suffix water chapter):")
for k, n in sorted(brk.items()): print("  %-8s %d" % (k, n))
print("\nVol01 headings labelled 1.9.2:", [h for h in heads[1] if h[2] == "1.9.2"])
print("Vol01 water-chapter span begins line", next(i + 1 for i, l in enumerate(rd(1)) if l.startswith("# Volume 1, Chapter 1 (Water)")))
