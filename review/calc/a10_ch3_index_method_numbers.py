#!/usr/bin/env python3
"""A10 Ch3 numbers for the hand-made glossary/index method. Counts come from the starter zip
(Vol10 Ch3 text); effort and sampling numbers are formulas with stated assumptions."""
import re, zipfile, math
zf = zipfile.ZipFile("How-To-Rebuild-Humanity-starter.zip")
m = [x for x in zf.namelist() if x.endswith("originals/Vol10.md")][0]
L = zf.read(m).decode().split("\n")
s = next(i for i, l in enumerate(L) if l.startswith("# Volume 10, Chapter 3"))
e = next(i for i, l in enumerate(L) if l.startswith("# Volume 10, Chapter 4"))
ch = L[s:e]
ent = [l for l in ch if re.match(r"\s*-\s+\*\*.+?\*\*\s*[—-]", l)]
rows = [l for l in ch if l.startswith("|") and not re.match(r"\|[\s\-|]+\|?$", l) and "Topic" not in l and "Code" not in l]
refs = sum(len(re.findall(r"V\d+-C\d+", l)) for l in ch)
print("Ch3 glossary entries (lines '- **term** - ...'):", len(ent))
print("Ch3 table rows (index, key, materials, etc.):", len(rows))
print("Chapter-code mentions in Ch3:", refs)
print("Ch3 words:", sum(len(l.split()) for l in ch))
# 1. sampling: clean checks needed to claim error rate < p at confidence c (zero errors found)
print("\nT1 clean samples needed (zero errors seen): n = ln(1-c)/ln(1-p)")
for p in (0.10, 0.05, 0.02, 0.01):
    for c in (0.90, 0.95):
        print("  p<%.2f c=%.2f  n=%d   (rule of three approx 3/p = %d)" % (p, c, math.ceil(math.log(1 - c) / math.log(1 - p)), math.ceil(3 / p)))
# 2. two independent checkers
print("\nT2 residual miss rate with k independent checks, each catching q of errors")
for q in (0.7, 0.8, 0.9):
    print("  q=%.1f  " % q + "  ".join("k=%d -> %.3f" % (k, (1 - q) ** k) for k in (1, 2, 3)))
# 3. observed audit error rates with Wilson interval
def wilson(k, n, z=1.96):
    ph = k / n; d = 1 + z * z / n
    c = (ph + z * z / (2 * n)) / d; h = z * math.sqrt(ph * (1 - ph) / n + z * z / (4 * n * n)) / d
    return max(0.0, c - h), c + h
print("\nT3 Wilson 95 % interval for observed rates (this run's script outputs)")
for name, k, n in (("section label not found (ref check)", 0, 1458), ("tick-marked entries with no term-stem hit", 13, 221),
                   ("unticked entries with no term-stem hit", 43, 327), ("confirmed wrong cited chapter (tourniquet)", 1, 221)):
    lo, hi = wilson(k, n); print("  %-46s %d/%d = %.1f %%  [%.1f, %.1f] %%" % (name, k, n, 100 * k / n, 100 * lo, 100 * hi))
# 4. hand-index effort: bucket by first letter (26 boxes) then insert within box
print("\nT4 hand sorting of N slips into 26 letter boxes then within-box insertion")
for N in (200, 500, 800, 1500):
    per = N / 26.0
    cmp_ = N * (0.5 * per)            # average linear scan of half the box
    cmp_bin = N * math.log2(max(per, 2))
    print("  N=%5d slips: avg %.1f per box; linear-scan comparisons ~%d; binary-search comparisons ~%d" % (N, per, cmp_, cmp_bin))
print("  assumption: 3 s per comparison, 20 s to write a slip, 60 s to look up and verify a reference")
for N in (200, 500, 800, 1500):
    per = N / 26.0
    t = N * (20 + 60) + N * 0.5 * per * 3
    print("  N=%5d: about %.1f person-hours (write+verify %.1f h, sort %.1f h)" % (N, t / 3600, N * 80 / 3600, N * 0.5 * per * 3 / 3600))
# 5. page budget: lines of index per page and pages
print("\nT5 index pages: entries per column-page 60, two columns")
for N in (500, 800, 1500):
    print("  N=%d -> %.1f pages" % (N, N / 120))
