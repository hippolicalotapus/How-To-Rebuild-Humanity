#!/usr/bin/env python3
"""A10 Ch3 second check: for each glossary entry '- **Term** - definition -> V#-C# Sx [check]' in
Vol10 Ch3 (Parts A and A2), does the cited section's text (heading to next heading of same or
higher level, capped 400 lines) contain the term's stem (first 5 letters of its longest word,
case-insensitive)?  A hit proves only that the word occurs there, not that the definition is right.
Compares entries marked with a tick (claimed checked) with unmarked ones."""
import re, sys, zipfile, collections
Z = sys.argv[1] if len(sys.argv) > 1 else "How-To-Rebuild-Humanity-starter.zip"
zf = zipfile.ZipFile(Z)
def rd(n):
    m = [x for x in zf.namelist() if x.endswith("originals/Vol%02d.md" % n)][0]
    return zf.read(m).decode("utf-8").split("\n")
V = {n: rd(n) for n in range(1, 11)}
v10 = V[10]
s = next(i for i, l in enumerate(v10) if l.startswith("# Volume 10, Chapter 3"))
e = next(i for i, l in enumerate(v10) if l.startswith("# Volume 10, Chapter 4"))
ch3 = v10[s:e]
HEAD = re.compile(r"^(#{1,6})\s+(.*)")
def label(t):
    t = t.strip().strip("*")
    m = re.match(r"(?:Part|PART|Section|§)\s*(\d+(?:\.\d+)*)", t)
    if m: return m.group(1)
    m = re.match(r"(\d+(?:\.\d+)*)[\.\)\s:—–-]", t + " ")
    return m.group(1) if m else None
idx = {}
for v in range(1, 10):
    cur = None; L = V[v]; out = []
    for i, l in enumerate(L):
        m = HEAD.match(l)
        if not m: continue
        lvl = len(m.group(1))
        if lvl == 1:
            c = re.match(r"(?:Volume|Vol)\s+%d,?\s*(?:Chapter|Ch)\s+(\d+)" % v, m.group(2))
            if c: cur = int(c.group(1))
        lab = label(m.group(2)) if lvl > 1 else None
        out.append((i, lvl, cur, lab, m.group(2)))
    idx[v] = out
def section_text(v, c, lab):
    out = idx[v]
    cand = [k for k, h in enumerate(out) if h[3] == lab and (h[2] == c)] or [k for k, h in enumerate(out) if h[3] == lab]
    if not cand: return None
    txt = []
    for k in cand:
        a, lvl = out[k][0], out[k][1]
        b = len(V[v])
        for h in out[k + 1:]:
            if h[1] <= lvl: b = h[0]; break
        txt.append("\n".join(V[v][a:min(b, a + 400)]).lower())
    return "\n".join(txt)
ENT = re.compile(r"^\s*-\s+\*\*(.+?)\*\*\s*[—-]\s*(.*)$")
REF = re.compile(r"V(\d+)-C(\d+)(w?)\s*(?:§|Parts?\s)\s*(\d+(?:\.\d+)*)(\s*✔)?")
st = collections.Counter(); miss = []
for off, line in enumerate(ch3):
    m = ENT.match(line)
    if not m: continue
    term, rest = m.group(1), m.group(2)
    words = [w for w in re.findall(r"[A-Za-z]{4,}", term)] or [term]
    stem = max(words, key=len)[:5].lower()
    for r in REF.finditer(rest):
        v, c, lab, tick = int(r.group(1)), int(r.group(2)), r.group(4), bool(r.group(5))
        if v > 9: continue
        t = section_text(v, c, lab)
        key = ("tick" if tick else "no-tick")
        if t is None: st[key + " unresolved"] += 1; continue
        if stem in t: st[key + " hit"] += 1
        else:
            st[key + " no-hit"] += 1
            # where does the stem occur most in this volume (by chapter heading span)?
            cnt = collections.Counter(); cur = None
            for i, l in enumerate(V[v]):
                mm = re.match(r"#\s+(?:Volume|Vol)\s+%d,?\s*(?:Chapter|Ch)\s+(\d+)" % v, l)
                if mm: cur = int(mm.group(1))
                cnt[cur] += l.lower().count(stem)
            best = cnt.most_common(1)[0]
            miss.append((s + off + 1, term, "V%d-C%d §%s" % (v, c, lab), tick, "stem '%s': cited chapter %d hits, best C%s %d hits" % (stem, cnt[c], best[0], best[1])))
print("entries with section refs, tested by stem search")
for k in sorted(st): print("  %-18s %d" % (k, st[k]))
for kind in ("tick", "no-tick"):
    h, n = st[kind + " hit"], st[kind + " no-hit"]
    if h + n: print("  %s hit rate %.1f %%" % (kind, 100.0 * h / (h + n)))
print("\nNo-hit list (Vol10 line, term, cited section, tick):")
for x in miss: print("  ", x)
