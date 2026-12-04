#!/usr/bin/env python3
"""A10 Ch5 supplement: arithmetic behind the five-year apprenticeship (Vol10 Ch5 s4) and the
copy-error rule (s6.5).  No input files.  All inputs below are either quoted from Vol10 Ch5
(marked Q) or ASSUMED by this supplement (marked A) and can be changed.
"""
import math, datetime
print("1. YEARLY PATTERN (Q: s4.3 table)")
terms = [("Winter Nov-Mar", 20, (25, 30)), ("Spring Apr-Jun", 12, (40, 50)), ("Summer Jul-Aug", 8, (40, 50)), ("Autumn Sep-Oct", 8, (40, 50))]
wk = sum(t[1] for t in terms)
print("   weeks listed:", [t[1] for t in terms], "sum =", wk, "; plus 2-4 rest weeks =", wk + 2, "to", wk + 4, "(a year has 52.18)")
y = 2027
def weeks(m1, m2):    # calendar weeks from 1st of m1 to end of m2 (non-leap year)
    d1 = datetime.date(y, m1, 1); d2 = datetime.date(y + (1 if m2 < m1 else 0), m2, 28) + datetime.timedelta(days=4)
    d2 = d2.replace(day=1)
    return (d2 - d1).days / 7.0
for name, a, b in (("Nov-Mar", 11, 3), ("Apr-Jun", 4, 6), ("Jul-Aug", 7, 8), ("Sep-Oct", 9, 10)):
    print("   calendar %-8s %.1f weeks" % (name, weeks(a, b)))
cal = sum(weeks(a, b) for a, b in ((11, 3), (4, 6), (7, 8), (9, 10)))
print("   calendar total Apr-Oct + Nov-Mar = %.1f weeks. Listed 48 leaves %.1f weeks, matching the 2-4 'rest and review' weeks only if they sit inside the terms." % (cal, cal - 48))
print("   The table's 20/12/8/8 is a round-down of about 4 weeks in all against the calendar months.")
print("\n2. HOURS PER YEAR (Q rates; weeks Q)")
lo = 20 * 25 + 28 * 40; hi = 20 * 30 + 28 * 50
print("   adult/16+ at the table's hours: low %d h, high %d h per year (winter 20 x 25-30 + 28 weeks x 40-50)" % (lo, hi))
u16 = 48 * 30
print("   under-16 cap 30 h/week x 48 weeks = %d h per year (the cap; Q: 'combined school and work')" % u16)
print("   16-17: up to 40 h in PEAK season only; 40 x 28 + 20 x 30 = %d h upper bound" % (40 * 28 + 20 * 30))
print("   five years at the adult figures: %d to %d h; at the under-16 cap: %d h" % (5 * lo, 5 * hi, 5 * u16))
print("   share of a 40-h 'full-time' year (2,000 h): lo %.0f %%, hi %.0f %%" % (100 * lo / 2000.0, 100 * hi / 2000.0))
print("   teaching spine 1 h/week x 48 weeks = 48 h/yr/apprentice (Q s4.6); 3 years = 144 h")
print("   Rest-day check: 7-day week with 1 rest day = 6 working days; at 50 h that is %.1f h/day; at 30 h %.1f h/day" % (50 / 6.0, 30 / 6.0))
print("\n3. HOW MANY APPRENTICES CAN A COMMUNITY CARRY?  Steady-state pipeline (A: model)")
# Q: five-year course, entry from about age 14, at most 2 apprentices per master (track years 3-5), 'two certified per critical skill'.
# A: stationary population, even age spread to life expectancy L; share aged 14-18 = 5/L.
for L in (50, 60, 70):
    print("   stationary population, life expectancy %d: share aged 14-18 = %.1f %%" % (L, 100 * 5.0 / L))
print("   -> in a hamlet of 40 only about %.1f to %.1f people are aged 14-18 (L=70..50); Example B's 8 apprentices (%.0f %%) therefore need adult entrants" % (40 * 5 / 70.0, 40 * 5 / 50.0, 100 * 8 / 40.0))
print("   cohort c per year, five years: apprentices at once = 5c; masters needed for years 3-5 (2:1 cap, Q) = ceil(3c/2)")
print("   %-10s %-5s %-12s %-14s %-s" % ("community", "c", "apprentices", "masters(Y3-5)", "apprentices as share of community"))
for N in (15, 30, 40, 100, 300):
    for c in (1, 2, 4, 8):
        a = 5 * c; m = math.ceil(3 * c / 2.0)
        if a <= N:
            print("   %-10d %-5d %-12d %-14d %.0f %%  (+ masters %.0f %%)" % (N, c, a, m, 100.0 * a / N, 100.0 * m / N))
print("   Example B (40 people, Q: 8 in common core, 2 begin tracks in Y2): 8 per year steady state = 40 apprentices = 100 % of the hamlet. Not sustainable: choose c = 1 or 2 (12-25 % of the hamlet).")
print("\n4. TRACKS vs 'TWO PER CRITICAL SKILL' (Q s4.1 item 7)")
for tracks in (2, 4, 5):
    print("   %d tracks x 2 certified each = %d journeymen needed; at one journeyman per track per year (c per track = 1): first journeyman at the end of Y5, second at the end of Y6, so full two-per-skill cover not before the end of year 6" % (tracks, 2 * tracks))
print("   A band of 30 using about 93 %% of its labour on survival work (V8C4-p3 s27, quoted, not re-run) has %.1f person-equivalents of slack in a year-average" % (30 * 0.07))
print("\n5. COPY-ERROR MODEL (A: illustrative)  s6.5 rule: copy from the master, never from the latest working copy")
# per-generation error probability for ONE marked number after reader + checker (independent):
raw = 1 / 200.0       # A: raw slip rate per marked number when copying
for det in (0.0, 0.7, 0.9):
    resid = raw * (1 - det) ** 2     # reader catches with det; checker re-reads with det
    print("   raw slip %.3f, each of 2 reads catches %.0f %% -> residual per copy e = %.2e" % (raw, 100 * det, resid))
print("   Chain (copy of a copy) after g generations: P(wrong) = 1-(1-e)^g.   Master-only: each copy has P = e, independent of g.")
N = 1097
print("   The s6.10 item-1 chapters carry about %d unit-numbers (script a10_ch5_library_size_copy_time.py)." % N)
print("   %-8s %-5s %-24s %-24s" % ("e", "g", "chain: expected wrong", "master: expected wrong"))
for det in (0.0, 0.7, 0.9):
    e = raw * (1 - det) ** 2
    for g in (1, 3, 5, 10):
        chain = N * (1 - (1 - e) ** g); master = N * e
        print("   %-8.1e %-5d %-24.3f %-24.3f" % (e, g, chain, master))
print("   Tally rule (s6.5 step 4): a second person counts marked numbers per page. If the tally matches, a swapped or substituted digit can still pass; the tally catches only dropped or added numbers.")
print("   Digit-sum check (casting out nines, V7C1) detects a single wrong digit and many but not all swaps: adjacent transposition changes the digit sum by 0 -> NOT detected by casting out nines.")
for a, b in ((36, 63), (12, 21), (47, 74)):
    print("      %d vs %d: digit-sum mod 9 %d vs %d (transposition undetected)" % (a, b, a % 9, b % 9))
print("\n6. APPRENTICE AGE / HOURS CROSS-CHECK between s4.2 and s14.4")
print("   s14.4 13-15 band: 90 min a day school + apprenticeship under 30 h total. 90 min x 6 days = 9 h; so apprenticeship work <= 21 h in that band")
print("   s4.2: under-16 cap 30 h combined -> consistent. Under-16 cap also applies to the 14-15 formal apprentices (s4.2 start age 14).")
print("\n7. FIRST-TEN-SKILLS TABLE (s5.3): title says ten, table rows = 12 (see check script)")
