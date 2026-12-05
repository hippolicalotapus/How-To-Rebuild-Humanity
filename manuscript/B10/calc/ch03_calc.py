"""B10 ch 3 arithmetic. Run: python3 ch03_calc.py > ch03_calc.out.txt
Every number printed here is used in ch03-tides.md. Extends review/calc/B10_tide_calc.py
(whose results for sections 1 to 7 are re-derived here, not copied).
Constants are textbook values entered from memory, NOT checked against a source in this run."""
import math, datetime as dt
SYN = 29.530588861      # mean synodic month, d
SID = 27.321661547      # mean sidereal month, d
SIDAY = 23.934469592    # sidereal day, h
g = 9.81; RHO = 1025.0

def hm(t):
    t = t % 24; h = int(t); m = int(round((t-h)*60))
    if m == 60: h = (h+1) % 24; m = 0
    return f"{h:02d}:{m:02d}"
def dur(t):
    h = int(t); m = int(round((t-h)*60))
    if m == 60: h += 1; m = 0
    return f"{h} h {m:02d} min"

L = 24*SYN/(SYN-1); P = L/2; HALF = P/2
print("1. Lunar day and tide period")
print(f"   lunar day {L:.4f} h = 24 h + {(L-24)*60:.2f} min; tide period {P:.4f} h = {dur(P)}; half cycle {HALF:.4f} h = {dur(HALF)}")
print(f"   cross-check by sidereal day and month: {SIDAY/(1-1/SID):.4f} h")
print(f"   one-high-a-day (diurnal) coast: high waters {L:.2f} h apart = {dur(L)}; half cycle {L/2:.2f} h")
print(f"   spring to spring {SYN/2:.2f} d; same tide drifts {7*(L-24)*60:.0f} min in 7 d = {7*(L-24):.2f} h; in 14.77 d {SYN/2*(L-24)*60/60:.2f} h")
print(f"   a day count of 29.53 d: the tide returns to the same clock time after {SYN:.2f} d (one lunation)")

print("2. Next high waters from one observed (14:10 day 0)")
t0 = 14+10/60
for k in range(0, 9):
    t = t0 + k*P
    print(f"   k {k}: day {int(t//24)} {hm(t)}")
print("   half-way low waters (HW + half cycle):", ", ".join(hm(t0 + P*k + HALF) for k in range(0,3)))

print("3. Moon: transit time by age (upper transit 12:00 at new moon, +50.47 min per day)")
for a in (0, 1, 2, 3.7, 7.4, 11.1, 14.8, 18.5, 22.1, 25.8):
    tr = 12 + a*(L-24)
    print(f"   age {a:>4}: upper transit {hm(tr)}, lower {hm(tr+L/2)}")
print("   Moon age by sight: new 0; first quarter", round(SYN/4,1), "; full", round(SYN/2,1), "; last quarter", round(3*SYN/4,1))
REF = dt.datetime(2026,12,9,0,51)
print("   reference new moon 2026-12-09 00:51 UTC (single secondary source, unverified); ages:")
for d in (dt.datetime(2026,12,5,12), dt.datetime(2026,12,17), dt.datetime(2026,12,24), dt.datetime(2027,1,8)):
    print(f"   {d:%Y-%m-%d}: age {((d-REF).total_seconds()/86400)%SYN:.1f} d")
print("   next new moons by count:", ", ".join((REF+dt.timedelta(days=SYN*k)).strftime('%Y-%m-%d') for k in range(1,5)))

print("4. High-water interval I and a prediction (worked example)")
H = 16.5   # HW seen 16:30 at new moon
I = (H - 12) % P
print(f"   HW 16:30 at age 0 (transit 12:00): I = {dur(I)}")
for a in (7.4, 14.8, 3, 10):
    tr = 12 + a*(L-24)
    hw1 = tr + I
    # reduce to the two HWs of the next 24 h starting at the first after 00:00
    hw1 %= 24
    hw2 = hw1 + P
    first = hw1 % P if hw1 > P else hw1
    cand = sorted(set([hm(hw1), hm(hw1+P), hm(hw1-P)]))
    print(f"   age {a}: transit {hm(tr)}; HW at {hm(hw1)} and {hm(hw1+P)} and {hm(hw1-P)}")
print("   error budget: I wrong by 1 h => predicted HW wrong by 1 h; moon age wrong by 1 d => wrong by", round((L-24)*60), "min")

print("5. Height at any time: cosine model and rule of twelfths, LW 0.5 m HW 4.1 m")
LW, HW = 0.5, 4.1; R = HW-LW
cum = [0,1,3,6,9,11,12]
for k in range(7):
    t = k*HALF/6
    c = LW + R*(1-math.cos(math.pi*k/6))/2
    r = LW + R*cum[k]/12
    print(f"   step {k}: {t:.2f} h after LW  twelfths {r:.2f}  cosine {c:.2f}  diff {r-c:+.2f}")
print("   fraction of range in the middle two intervals (hours 3 and 4):", (3+3)/12)
print("   fastest rise rate pi R/(2 HALF) =", round(math.pi*R/(2*HALF),2), "m/h at R =", round(R,1), "; mean rate R/HALF =", round(R/HALF,2))
for R2 in (1.0, 2.0, 3.6, 6.0, 10.0):
    print(f"   range {R2:>4} m: fastest {math.pi*R2/(2*HALF):.2f} m/h; first interval rises {R2/12:.2f} m; hours 3+4 rise {R2/2:.2f} m")

print("6. Time a level is crossed: t = HALF/pi * acos(1 - 2f)")
for lvl in (0.8, 1.2, 1.5, 2.0, 2.3, 2.8, 3.4):
    f = (lvl-LW)/R
    t = HALF/math.pi*math.acos(1-2*f)
    print(f"   level {lvl} m: f {f:.3f}, {dur(t)} from LW on the rise ({dur(2*t)} wide window about LW)")
print("   inverse check: height after 2 h from LW =", round(LW+R*(1-math.cos(math.pi*2/HALF))/2, 2), "m")

print("7. Causeway window, sill 1.8 m, LW 06:00 0.5 m, HW 4.1 m, walking 2.5 km/h, 1.5 km each way")
def window(sill, margin, LW, HW, tLW, walk_kmh=2.5, dist=1.5, tmargin=1.0):
    limit = sill-margin; f = (limit-LW)/(HW-LW)
    if f <= 0: return None
    if f >= 1: return "never covered"
    half = HALF/math.pi*math.acos(1-2*f)
    return limit, f, half, tLW-half, tLW+half, 2*half
for margin in (0.3, 0.5, 0.8):
    w = window(1.8, margin, 0.5, 4.1, 6.0)
    limit, f, half, a, b, ln = w
    walk = 1.5/2.5
    print(f"   margin {margin} m: limit {limit:.1f} m f {f:.3f} half-window {dur(half)}; open {hm(a)} to {hm(b)} ({dur(ln)}); minus 60 min each end {hm(a+1)} to {hm(b-1)} ({dur(ln-2)}); round trip {dur(2*walk)}; stay time {dur(ln-2-2*walk) if ln-2-2*walk>0 else 'none: do not cross'}")
print("   sill height sensitivity (margin 0.3 m, 60 min each end, walk 72 min):")
for sill in (1.0, 1.4, 1.8, 2.2, 2.6, 3.0):
    w = window(sill, 0.3, 0.5, 4.1, 6.0)
    if w is None: print(f"   sill {sill}: limit {sill-0.3:.1f} m is at or below low water: never usable"); continue
    limit, f, half, a, b, ln = w
    use = ln-2
    print(f"   sill {sill}: limit {limit:.1f} m, open {dur(ln)}, usable {dur(max(use,0))}, stay {dur(max(use-1.2,0))}")
print("   neaps: range 2.0 m, LW 1.5 m, HW 3.5 m (invented). Same sill 1.8 m, margin 0.3 m, limit 1.5 m: f =", round((1.5-1.5)/2.0,2), "-> never usable at neaps")
print("   springs: range 5.0 m, LW 0.0 m, HW 5.0 m. Same limit 1.5 m: f", round(1.5/5.0,2), "half-window", dur(HALF/math.pi*math.acos(1-2*1.5/5.0)))
print("   and with LW 0.5 m but HW 5.5 m: window", dur(2*HALF/math.pi*math.acos(1-2*1.0/5.0)), "(springs open longer if low water is lower)")

print("8. Springs, neaps and the two main tide components (model: M2 + S2, amplitude ratio S2/M2 = 0.46, from memory)")
a_m = 1.0; ratio = 0.46
sp = 2*(a_m+ratio*a_m); nap = 2*(a_m-ratio*a_m)
print(f"   M2 amplitude 1.0 m: spring range {sp:.2f} m, neap range {nap:.2f} m, ratio {sp/nap:.2f}")
print(f"   mean range {2*a_m:.2f} m; spring is {sp/(2*a_m):.2f} x mean and neap {nap/(2*a_m):.2f} x mean")
print(f"   beat period of M2 and S2: 1/(1/12 - 1/12.4206) h -> {1/(1/12-1/P)/24:.2f} d (spring to spring)")
print("   lag of springs after new/full moon: not computed (local, 1 to 2 d typical, unverified)")
for R0 in (2.0, 3.6, 6.0):
    print(f"   mean range {R0} m: springs about {R0*sp/(2*a_m):.1f} m, neaps about {R0*nap/(2*a_m):.1f} m")

print("9. Mixed and daily tides: two components K1 (daily) and M2 (twice daily), model heights over 36 h")
Pk = SIDAY*SYN/ (SYN-1) if False else 23.9345   # K1 period ~ sidereal day h (from memory)
for ratio_k in (0.0, 0.5, 1.0, 2.0):
    # form factor F = (K1+O1)/(M2+S2); here take K1 amplitude only as ratio to M2
    hs = []
    for t in range(0, 37, 1):
        h = math.cos(2*math.pi*t/P) + ratio_k*math.cos(2*math.pi*t/Pk - 1.0)
        hs.append(h)
    peaks = [i for i in range(1, len(hs)-1) if hs[i] > hs[i-1] and hs[i] >= hs[i+1]]
    print(f"   K1/M2 = {ratio_k}: highs per 36 h at hours {peaks}, heights {[round(hs[i],2) for i in peaks]}")
print("   ratio 0: two equal highs a day. Small ratio: two unequal highs. Large ratio: one high a day. (form factor F = (K1+O1)/(M2+S2): not used)")

print("10. Tidal stream and the stream triangle")
for boat, stream in ((4.0, 1.0), (4.0, 2.0), (4.0, 3.0), (4.0, 4.0)):
    if stream < boat:
        a = math.degrees(math.asin(stream/boat))
        along = math.sqrt(boat**2-stream**2)
        print(f"   boat {boat} km/h across a {stream} km/h stream: steer {a:.0f} deg up-stream of the line; speed made good {along:.1f} km/h")
    else:
        print(f"   boat {boat} km/h against a {stream} km/h stream cross-wise: cannot hold the line (stream >= boat speed)")
print("   drift while stopped: stream 2 km/h for 3 h =", 2*3, "km; a rowing boat 4 km/h against 4 km/h stream goes nowhere")
print("   a stream of 2 knots =", round(2*1.852,2), "km/h =", round(2*1852/3600,2), "m/s; 1 knot = 0.514 m/s")
print("   wading: a person is in trouble in water about 1 m deep at about 1 m/s (assumed, unverified); stream 3.6 km/h = 1 m/s")
print("   a stream turns at slack: if the stream sets with the rising tide for H h before HW, set time from LW +/- H; local; log it")
print("   standing-wave coasts: stream is strongest at mid tide, slack near HW and LW; progressive coasts: strongest near HW and LW (stated, unverified)")
print("   channel narrowing: continuity A1 v1 = A2 v2: channel 400 m wide 5 m deep stream 1 km/h into a 100 m wide 5 m deep gap:", round(1*400/100,1), "km/h")
for w1, w2 in ((400,100), (1000,200), (200,100)):
    print(f"   width {w1} m to {w2} m at equal depth: speed x {w1/w2:.1f}")
print("   water volume through a channel in half a tide: bay 2 km2, range 3 m =", 2e6*3/1e6, "million m3 in", round(HALF,1), "h = mean flow", round(2e6*3/(HALF*3600)), "m3/s; through a 100 m x 5 m gap:", round(2e6*3/(HALF*3600)/(100*5),2), "m/s mean")

print("11. Weather: inverse barometer and a surge allowance")
per = 100/(RHO*g)
print(f"   {per*100:.3f} cm per hPa;", ", ".join(f"{1013.25-p:.0f} hPa fall -> {(1013.25-p)*per:.2f} m" for p in (1000, 990, 980, 970, 960, 940)))
print("   high pressure 1030 hPa: ", round((1030-1013.25)*per*-1,2), "m below")
print("   wind set-up and swell: not computed (ch 5)")

print("12. Bores and river mouths: tide period vs river")
print("   if a river flows at 1 m/s against a bore: no formula given; bore speed not computed")
print("   river at a tidal limit: tide arrives later up the river; time lag log required")

print("13. Mean sea level, long record (ch 10) arithmetic")
for mm_yr in (2, 3, 4, 10):
    print(f"   {mm_yr} mm a year = {mm_yr*10/1000:.2f} m in 10 y; {mm_yr*50/1000:.2f} m in 50 y")
print("   pole reading error 0.05 m: a 3 mm/yr trend needs about", round(0.05/0.003), "years to exceed the reading error of one reading (averages shorten this)")

print("14. Log forms: example of three days of readings to find period")
obs = [(0, 14+10/60), (1, 15+0/60), (2, 15+51/60), (3, 16+38/60)]
lags = [ (obs[i+1][1]-obs[i][1])*60 for i in range(3)]
print("   daily lags (min):", [round(x,0) for x in lags], "mean", round(sum(lags)/3,1))
print("   half-day check: 14:10 and 02:35 are", dur((26+35/60+0)-(14+10/60)) if False else dur(12+25/60), "apart by the 12 h 25 min rule")

print("15. Walking speed margins (assumed): 1.5 km each way")
for v in (2.0, 2.5, 3.0, 4.0):
    print(f"   {v} km/h: {dur(1.5/v)} each way; round trip {dur(3/v)}")

print("16. High water on full and change (HWFC) rule (library v07-c05 section 6.2): HW = HWFC + 50.47 min x (days since nearest new or full moon)")
HWFC = 16.5
for days in (0, 1, 2, 3.7, -3.7, 7.4, -7.4):
    t = HWFC + days*(L-24)
    print(f"   {days:+5.1f} d from new or full moon: HW {hm(t)} and {hm(t+P)} and {hm(t-P)} (HWFC 16:30, invented)")
print("   compare with the transit method at age 3.7 (I = 4 h 30):", hm(12+3.7*(L-24)+I), "; HWFC method:", hm(HWFC+3.7*(L-24)))
print("   after 7.4 d the HWFC method moves HW by", dur(7.4*(L-24)), "= about", round(7.4*(L-24)/P, 2), "of a tide period")
print("   at 14.8 d from new moon the nearest full moon is at 0 d: reset. Error from using 29.53/2 = 14.77 d vs 14.8 d: ", round(0.03*(L-24)*60, 1), "min")

print("17. Stream speed from a float over a measured length")
for dist, secs in ((50, 100), (50, 60), (50, 30), (50, 20), (50, 10)):
    v = dist/secs
    print(f"   {dist} m in {secs} s: {v:.2f} m/s = {v*3.6:.1f} km/h = {v*3.6/1.852:.1f} knots")
print("   a rowing boat at 4 km/h =", round(4/3.6,2), "m/s; stream that matches it:", round(4/3.6,2), "m/s, i.e. 50 m in", round(50/(4/3.6)), "s")
print("   a person wading is unsteady in about 1 m/s water; 50 m in 50 s")
print("18. Lag of local low water behind the Moon: example log with three days of high waters at pole")
log = [("day 0", 14+10/60), ("day 1", 15+0/60), ("day 2", 15+51/60), ("day 3", 16+38/60)]
print("   observed HW clock times:", ", ".join(f"{d} {hm(t)}" for d, t in log))
print("   mean lag per day", round(((log[-1][1]-log[0][1])*60)/3, 1), "min vs expected", round((L-24)*60, 1), "min; difference", round(((log[-1][1]-log[0][1])*60)/3-(L-24)*60, 1), "min per day;", "in 14 days that is", round((((log[-1][1]-log[0][1])*60)/3-(L-24)*60)*14, 0), "min")
print("19. Mid-tide and mean-level from a log (ch 1 example) to find the datum offset: HW 4.1, LW 0.7 -> mid", round((4.1+0.7)/2,2), "; range", round(4.1-0.7,2))
print("   if the pole zero is 0.5 m above the lowest level seen, all readings move by 0.5 m; a 0.1 m notch interval reads to +-0.05 m by eye")
