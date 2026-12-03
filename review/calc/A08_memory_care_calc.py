"""A08 Ch6A memory, morale and care arithmetic.
Exact / closed-form maths; the only random numbers are seeded Monte Carlo cross-checks (seed 20261204).
Run: python3 review/calc/A08_memory_care_calc.py
Every parameter marked ASSUMED is a planning value, not a measured fact.
"""
import random
from math import ceil, comb, log

random.seed(20261204)
fails = 0
def check(name, cond):
    global fails
    print(("PASS " if cond else "FAIL ") + name)
    if not cond: fails += 1

print("== 1. Copying: errors per page and per-copy clean-page chance (ASSUMED e = 1 per 1,000 characters) ==")
M = 1500   # characters per page (25 lines x 60), ASSUMED
for e in (1/2000, 1/1000, 1/500, 1/200):
    exp_err = e*M
    clean = (1-e)**M
    print(f"e={e:.4f} expected errors/page={exp_err:5.2f} P(page copied with no error)={clean:6.3f}")
check("e=1/1000: 1.5 errors per page", abs(M/1000 - 1.5) < 1e-12)
check("e=1/1000: clean page 22.3%", abs((1-1/1000)**M - 0.2229) < 5e-4)

print("\n== 2. Errors passed down a chain of k copies, each copy proof-read against its source ==")
print("A proof-read catches a fraction c of the new errors of that copy. Residual new-error rate per copy = e(1-c).")
print("Fraction of characters still right after k generations = (1 - e(1-c))^k  (errors independent, never self-reverting; a copy of a copy keeps earlier errors)")
e = 1/1000
print("k,  c=0, c=0.5, c=0.8, c=0.95   (chars wrong per 1,000 characters)")
rows = {}
for k in (1, 3, 5, 10, 20, 40):
    out = []
    for c in (0, .5, .8, .95):
        wrong = 1 - (1 - e*(1-c))**k
        out.append(wrong*1000)
    rows[k] = out
    print(k, " ".join(f"{v:7.2f}" for v in out))
check("k=10 c=0: 9.96 wrong per 1000", abs(rows[10][0] - 9.955) < 0.01)
check("k=10 c=0.8: 1.998 wrong per 1000", abs(rows[10][2] - 1.998) < 0.01)
check("k=40 c=0.95: 1.998 per 1000", abs(rows[40][3] - 1.998) < 0.01)
# pages: expected wrong characters on a 1,500-char page after k=10 generations
print("Wrong characters on one page after 10 unchecked generations:", round(1500*rows[10][0]/1000, 2))
# MC cross-check of chain formula
def mc_chain(e, c, k, n=20000):
    wrong = 0
    for _ in range(n):
        ok = True
        for _ in range(k):
            if random.random() < e and random.random() >= c:
                ok = False  # new error not caught; once wrong stays wrong (ignore re-reverting)
        wrong += (not ok)
    return wrong/n
mc = mc_chain(0.01, 0.8, 10)       # larger e for MC precision
form = 1 - (1 - 0.01*0.2)**10
print(f"MC check e=0.01 c=0.8 k=10: MC {mc:.4f} formula {form:.4f}")
check("MC agrees within 0.006", abs(mc-form) < 0.006)

print("\n== 3. Dangerous numbers: one copy vs two independent copyists who compare ==")
print("p = chance one copyist miscopies one number (ASSUMED). d = chance the comparison notices a mismatch. same wrong digit by both = p^2/9 (ASSUMED all 9 wrong digits equally likely)")
def undetected(p, d):
    one_wrong = 2*p*(1-p)
    both_wrong = p*p
    return one_wrong*(1-d) + both_wrong*(1/9)  + both_wrong*(8/9)*(1-d)
for p in (0.02, 0.01, 0.005):
    for d in (0.9, 0.95, 0.99):
        u = undetected(p, d)
        print(f"p={p:5.3f} d={d:4.2f} single-copy error={p:6.4f} double-check undetected={u:9.6f} improvement x{p/u:6.1f}")
check("p=.01,d=.95 undetected ~0.0010", abs(undetected(.01,.95)-0.001) < 2e-5)
# 20 numbers on a dosage page
p, d = 0.01, 0.95
P_page_single = 1-(1-p)**20
P_page_double = 1-(1-undetected(p,d))**20
print(f"20-number page: P(at least one wrong) single {P_page_single:.3f}, double-checked {P_page_double:.4f}")
check("single page ~18.2%", abs(P_page_single-0.182) < 0.001)
check("double page ~2.0%", abs(P_page_double-0.0198) < 0.001)
# MC
def mc_double(p, d, n=400000):
    bad = 0
    for _ in range(n):
        a = random.random() < p; b = random.random() < p
        if a and b:
            same = random.random() < 1/9
            if same or random.random() >= d: bad += 1
        elif a or b:
            if random.random() >= d: bad += 1
    return bad/n
print("MC undetected p=.05,d=.9:", round(mc_double(.05,.9),5), "formula", round(undetected(.05,.9),5))
check("MC double within 10% rel", abs(mc_double(.05,.9)-undetected(.05,.9))/undetected(.05,.9) < 0.10)

print("\n== 4. What the cheap structural checks catch ==")
print("Line count at page foot: catches any dropped or added line (100%), catches NO within-line change (substituted digit).")
print("Catchword (first word of next page at foot): catches a missing or misordered page (100% if the check is made); no within-page error.")
print("Read-aloud comparison: detection fraction c is ASSUMED 0.8 for plain text, lower for tables of numbers (use section 3).")
pages = 300
print("Book of 300 pages, ASSUMED line-drop chance 1% per page: expected dropped lines =", pages*0.01, "; P(none) =", round(0.99**pages,4))
check("P(no dropped line in 300 pages) = 4.9%", abs(0.99**300-0.0490) < 5e-4)

print("\n== 5. Copies and sites: chance every copy is lost ==")
print("Per period (ASSUMED 10 years) each SITE is lost with chance q (fire, flood, neglect, loss). Copies in different sites fail independently.")
print("Library survives a period if at least one site survives, and then is re-copied back to n sites at the next copy day.")
def p_all_lost_period(q, n, r=0.0):
    return r + (1-r)*q**n
def survive_T(q, n, T, r=0.0):
    return (1-p_all_lost_period(q, n, r))**T
print("T = 10 periods (100 years). Table: P(library survives 100 years), common-cause floor r=0")
print("q\\n   1      2      3      4      5")
for q in (0.05, 0.10, 0.15, 0.25):
    print(q, " ".join(f"{survive_T(q,n,10):6.4f}" for n in (1,2,3,4,5)))
check("q=.15 n=1 T=10 survive 19.7%", abs(survive_T(.15,1,10)-0.1969) < 5e-4)
check("q=.15 n=3 T=10 survive 96.7%", abs(survive_T(.15,3,10)-0.9668) < 5e-4)
print("\nMinimum sites n for 99% survival over 100 years (r=0):")
def need_n(q, T, target, r=0.0):
    for n in range(1, 30):
        if survive_T(q, n, T, r) >= target: return n
    return None
for q in (0.05, 0.10, 0.15, 0.25, 0.40):
    print(f"q={q}: n={need_n(q,10,0.99)}")
check("q=.15 needs 4 sites for 99%", need_n(.15,10,.99) == 4)
check("q=.25 needs 5 sites", need_n(.25,10,.99) == 5)
print("\nCommon-cause floor r per period (one event hits all sites: war, region-wide fire, one keeper's policy). q=0.15, n=5:")
for r in (0, 0.005, 0.01, 0.02, 0.05):
    print(f"r={r}: P(survive 100y)={survive_T(.15,5,10,r):.4f}")
check("floor r=.02 caps survival below 82%", survive_T(.15,50,10,.02) < 0.82)
print("(the r floor is why the cornerstone copy is a different medium in a different, unrelated place)")
def mc_survive(q, n, T, N=40000):
    s = 0
    for _ in range(N):
        ok = True
        for _ in range(T):
            if all(random.random() < q for _ in range(n)):
                ok = False; break
        s += ok
    return s/N
mcs = mc_survive(.25, 3, 10)
print("MC q=.25 n=3 T=10:", mcs, "formula", round(survive_T(.25,3,10),4))
check("MC survive agrees within .01", abs(mcs - survive_T(.25,3,10)) < 0.01)

print("\n== 6. Copy-day labour ==")
print("ASSUMED: one careful copyist writes 4 pages a day; checking costs half again as much time (read-aloud with a second person counts both).")
pages_per_day = 4.0
check_factor = 1.5
for book_pages, copies in ((300, 1), (300, 3), (1500, 3), (1500, 2)):
    days = book_pages*copies/pages_per_day*check_factor
    print(f"{book_pages} pages x {copies} copies = {book_pages*copies} pages -> {days:.1f} copyist-days (with checking)")
check("300 pages x 3 -> 337.5 days", abs(300*3/4*1.5 - 337.5) < 1e-9)
# share of labour
N_adult = 60; work_days = 280  # ASSUMED working days per person-year
share = 337.5/(N_adult*work_days)
print(f"Share of a year's labour of {N_adult} adults ({N_adult*work_days} working days) = {share*100:.2f}%")
check("share 2.01%", abs(share-0.02009) < 5e-4)
# recopy cycle: library of L pages in n_sites copies, recopy every Y years
L, n_s, Y = 1500, 3, 30
per_year_days = (L*n_s/pages_per_day*check_factor)/Y
print(f"Library {L} pages x {n_s} copies re-copied every {Y} years = {per_year_days:.1f} copyist-days per year ({per_year_days/(N_adult*work_days)*100:.2f}% of labour of {N_adult} adults)")
check("recopy 56.25 days/yr", abs(per_year_days-56.25) < 1e-9)
# leaves of paper
leaves = 300/2
area_leaf = 0.15*0.20
mass_g = leaves*area_leaf*80
print(f"Paper for 300 pages (150 leaves of 15x20 cm, ASSUMED 80 g/m2): area {leaves*area_leaf:.2f} m2, mass {mass_g:.0f} g; three copies {3*mass_g/1000:.2f} kg")
check("leaf mass 2.4 g, 150 leaves 360 g", abs(mass_g-360) < 1e-9)

print("\n== 7. Cornerstone clay tablets: capacity, count, mass ==")
print("ASSUMED fired tablet face 10 cm x 10 cm usable 9 cm x 9 cm, thickness 1.5 cm, fired density 1.8 g/cm3, wet-to-fired shrinkage 10%.")
def tablet_capacity(letter_mm, pitch_mm, width_cm=9, height_cm=9, faces=2, chars_per_letter_mm=1.0):
    lines = int(height_cm*10 // pitch_mm)
    per_line = int(width_cm*10 // (letter_mm*chars_per_letter_mm))
    return lines, per_line, lines*per_line*faces
for letter_mm, pitch_mm in ((5, 8), (4, 6.5), (3, 5)):
    lines, per_line, cap = tablet_capacity(letter_mm, pitch_mm)
    print(f"letter width {letter_mm} mm, line pitch {pitch_mm} mm: {lines} lines x {per_line} letters x 2 faces = {cap} characters per tablet")
lines, per_line, cap5 = tablet_capacity(5, 8)
check("5 mm: 11 lines x 18 x 2 = 396", (lines, per_line, cap5) == (11, 18, 396))
core_words = 10000
chars = core_words*6   # ~6 characters incl. space ASSUMED
for letter_mm, pitch_mm in ((5, 8), (4, 6.5), (3, 5)):
    cap = tablet_capacity(letter_mm, pitch_mm)[2]
    n = ceil(chars/cap)
    mass_each = 10*10*1.5*1.8/1000
    print(f"{core_words} words ({chars} chars): {letter_mm} mm letters -> {n} tablets, {n*mass_each:.1f} kg fired, wet size before 10% shrink = {10/0.9:.1f} cm")
n5 = ceil(chars/396)
check("5 mm core text needs 152 tablets", n5 == 152)
check("tablet mass 270 g", abs(10*10*1.5*1.8/1000-0.27) < 1e-9)
print(f"Per-tablet incision time ASSUMED 1.5 h (writing) + 0.5 h (making) -> {n5*2:.0f} person-hours for {n5} tablets, plus a key page")
print(f"A 5% breakage rate in firing (ASSUMED) means making {ceil(n5/0.95)} to end with {n5}")
check("make 160", ceil(n5/0.95) == 160)

print("36 tablets ('a few dozen'):", 36*396, "chars =", 36*396/6, "words at 5 mm;", 36*1080, "chars =", 36*1080/6, "words at 3 mm")
check("36 tablets 5 mm = 2,376 words", 36*396/6 == 2376)
check("36 tablets 3 mm = 6,480 words", 36*1080/6 == 6480)

print("\n== 8. Oral tradition: transmissions without and with checks ==")
print("A recitation of L lines. At each hand-over each line is distorted with chance d (ASSUMED 0.02).")
print("Without checks, expected lines still right after k hand-overs = L(1-d)^k.")
L = 100; d = 0.02
for k in (1, 5, 10, 20, 40):
    print(f"k={k:3d} lines right of 100: {L*(1-d)**k:6.1f}")
check("k=10: 81.7 lines right", abs(L*(1-d)**10-81.71) < 0.01)
check("k=40: 44.6 lines right", abs(L*(1-d)**40-44.57) < 0.02)
print("\nTwo-teller rule: learner hears two independent tellers. Lines on which they differ are flagged and settled by an elder who is right with chance rr (ASSUMED 0.9).")
print("A line distorted the same way by both tellers, ASSUMED chance s = 0.3 of the same wrong version given both distorted, passes undetected.")
def d_eff(d, rr=0.9, s=0.3):
    # learner gets a wrong line if:
    # both wrong and same version (undetected): d*d*s
    # exactly one wrong or both wrong in different versions: flagged, elder fails with 1-rr
    both_same = d*d*s
    flagged = 2*d*(1-d) + d*d*(1-s)
    return both_same + flagged*(1-rr)
for dd in (0.05, 0.02, 0.01):
    print(f"d={dd}: single-teller {dd:.4f} two-teller+elder {d_eff(dd):.5f}  improvement x{dd/d_eff(dd):.1f}")
# hand: 0.02^2*0.3=0.00012; flagged 2*.02*.98+.0004*.7=0.03948; x0.1=0.003948; total 0.004068 (first expectation 0.002144 was a hand slip)
check("d=.02 two-teller 0.004068", abs(d_eff(.02)-0.004068) < 1e-6)
for k in (10, 20, 40):
    print(f"k={k}: lines right, single {L*(1-d)**k:5.1f}  two-teller {L*(1-d_eff(d))**k:5.1f}")
check("k=40 two-teller about 84.96 lines right", abs(L*(1-d_eff(.02))**40-84.96) < 0.05)
print("\nPublic-recitation check: m listeners present each independently catch a given wrong line with chance q (ASSUMED 0.25). Chance a wrong line is caught =", end=" ")
for m in (1, 3, 5, 8):
    print(f"m={m}: {1-(1-.25)**m:.3f}", end="; ")
print()
check("m=5 -> 76.3%", abs(1-(0.75)**5-0.7627) < 5e-4)

print("\n== 9. Culture hours across a year: the 4 h/week check ==")
table = [("Dec-Jan",2,3.5,4.5),("Feb",1,2.5,3.5),("Mar-Apr",2,2,3),("May",1,2,2),("Jun",1,2,2),("Jul-Aug",2,2,2),("Sep",1,3,3),("Oct-Nov",2,3,3)]
# midpoint low/high per Part G ranges where the original says '~2-3' or '~4'
mid = {"Dec-Jan":4.0,"Feb":3.0,"Mar-Apr":2.5,"May":2.0,"Jun":2.0,"Jul-Aug":2.0,"Sep":3.0,"Oct-Nov":3.0}
low = {"Dec-Jan":4.0,"Feb":3.0,"Mar-Apr":2.0,"May":2.0,"Jun":2.0,"Jul-Aug":2.0,"Sep":3.0,"Oct-Nov":3.0}
high= {"Dec-Jan":4.0,"Feb":3.0,"Mar-Apr":3.0,"May":2.0,"Jun":2.0,"Jul-Aug":2.0,"Sep":3.0,"Oct-Nov":3.0}
months = {"Dec-Jan":2,"Feb":1,"Mar-Apr":2,"May":1,"Jun":1,"Jul-Aug":2,"Sep":1,"Oct-Nov":2}
tot = sum(months.values())
for name, tab in (("low",low),("mid",mid),("high",high)):
    avg = sum(tab[k]*months[k] for k in tab)/tot
    print(f"{name}: average {avg:.3f} h/week over {tot} months; headroom to 4 h = {4-avg:.2f} h")
avg_mid = sum(mid[k]*months[k] for k in mid)/tot
check("12 months", tot == 12)
check("mid average 2.75", abs(avg_mid-2.75) < 1e-9)
for N in (30, 60, 120):
    ph = N*avg_mid*52
    print(f"N={N}: {ph:.0f} person-hours per year at {avg_mid:.2f} h/wk each = {ph/8:.0f} eight-hour person-days = {ph/8/(N*280)*100:.2f}% of {N*280} working days (ASSUMED 280)")
check("N=60 mid person-hours 8580", abs(60*2.75*52-8580) < 1e-9)
print(f"4 h/wk as share of waking time (16 h x 7 = 112 h): {4/112*100:.2f}%; 2.75 h: {2.75/112*100:.2f}%")
check("4/112 = 3.57%", abs(4/112*100-3.571) < 0.001)

print("\n== 10. Noticing a person who is withdrawing: ad hoc vs scheduled check-in ==")
print("Each week each of k regular contacts independently notices and acts with chance q. Chance noticed within w weeks = 1-(1-q)^(k w).  (all ASSUMED; not measured)")
print("w (weeks)  ad hoc (k=3,q=0.10)  buddy pair + weekly check (k=2,q=0.40)  weekly check by a named visitor (k=1,q=0.60)")
def p_notice(k, q, w): return 1-(1-q)**(k*w)
for w in (1, 2, 4, 8, 12):
    print(f"{w:5d}      {p_notice(3,.10,w):.3f}                 {p_notice(2,.40,w):.3f}                                    {p_notice(1,.60,w):.3f}")
check("ad hoc 4 wks 0.718", abs(p_notice(3,.10,4)-0.7176) < 5e-4)
check("buddy 2 wks 0.870", abs(p_notice(2,.40,2)-0.8704) < 5e-4)
check("visitor 2 wks 0.840", abs(p_notice(1,.60,2)-0.84) < 5e-4)
# weeks needed for 90%
def weeks_for(k,q,t=0.90):
    w=1
    while p_notice(k,q,w) < t: w+=1
    return w
print("Weeks to reach 90%:", weeks_for(3,.10), weeks_for(2,.40), weeks_for(1,.60))
check("ad hoc needs 8 weeks", weeks_for(3,.10) == 8)
mcn = sum(any(random.random()<0.10 for _ in range(3*4)) for _ in range(40000))/40000
print("MC ad hoc 4 weeks:", mcn)
check("MC noticing within .01", abs(mcn-p_notice(3,.10,4)) < 0.01)

print("\n== 11. Care capacity: helpers needed for a community ==")
print("N people. A fraction f need extra structured support in a bad stretch (planning scenarios, NOT prevalence figures). Each needs s hours per week of one-to-one contact.")
print("A helper gives at most h hours per week of listening contact (ASSUMED cap 6 h) before rotation. Helpers need their own check-in: one supervisor per 5 helpers (ASSUMED).")
def helpers(N, f, s=2.0, h=6.0):
    need_h = ceil(N*f); hours = need_h*s
    H = ceil(hours/h)
    sup = ceil(H/5)
    return need_h, hours, H, sup
print("N,  f,  people-in-need, contact-hours/wk, helpers, supervisors, helpers as % of N")
for N in (30, 60, 100, 150):
    for f in (0.10, 0.20, 0.30):
        a, b, H, S = helpers(N, f)
        print(f"{N:4d} {f:.2f} {a:4d} {b:6.1f} {H:3d} {S:2d} {H/N*100:5.1f}%")
check("N=60,f=.2: 12 people, 24 h, 4 helpers, 1 sup", helpers(60,.2) == (12,24.0,4,1))
check("N=100,f=.3: 30 people, 60 h, 10 helpers, 2 sup", helpers(100,.3) == (30,60.0,10,2))
check("N=30,f=.1: 3 people, 6 h, 1 helper", helpers(30,.1)[:3] == (3,6.0,1))
print("\nOne person needing company around the clock (a crisis watch): 168 hours a week.")
for shift_h, cap_h in ((4, 12), (4, 16), (2, 8)):
    print(f"shifts of {shift_h} h, each watcher at most {cap_h} h/week -> watchers needed {ceil(168/cap_h)}; shifts per week {168//shift_h}")
check("168/12 = 14 watchers", ceil(168/12) == 14)
print("In a community of 30 adults, 14 watchers is almost half of everyone: a round-the-clock watch cannot be kept up beyond days. Plan the way out (outside help, a change of place, a shared house) in the first 48 hours.")
print("Share of 30 adults:", round(14/30*100,1), "%; of 60:", round(14/60*100,1), "%")
check("watch share 46.7% of 30", abs(14/30*100-46.67) < 0.01)

print("\n== 12. Name book (names of the dead) ==")
print("Entry = 2 lines (name, dates, place, one life note). 25 lines per page -> 12 entries per page (1 line spare).")
epp = 25//2
for N, deaths in ((60, 6), (60, 20), (150, 15), (150, 50)):
    print(f"{deaths} names -> {ceil(deaths/epp)} pages")
check("12 entries per page", epp == 12)
check("50 names -> 5 pages", ceil(50/epp) == 5)

print("\nTOTAL FAILS:", fails)
assert fails == 0
