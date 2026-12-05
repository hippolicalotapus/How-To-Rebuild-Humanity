"""C06 ch06 arithmetic: evacuation time budget. Run: python3 ch06_calc.py
All speeds, t0, rest fraction and the 25 percent margin are planning ASSUMPTIONS, not measurements."""
SPEEDS = {"walk group with children (3)": 3, "walk adult (5)": 5, "bicycle/hand cart (10)": 10, "vehicle in jam (5)": 5}
MARGIN = 0.25

print("T1 distance covered (km) = speed x hours")
for name, s in SPEEDS.items():
    print(f"  {name:32s}", [round(s*h, 1) for h in (0.5, 1, 2, 4, 8, 24)])

print("T2 hours to cover a distance = km / speed")
for d in (2, 5, 10, 20, 50):
    print(f"  {d:3d} km", [round(d/s, 2) for s in (3, 5, 10, 5)])

def need(R, s, t0): return t0 + R/s
def margin(Tav, Tn): return (Tav-Tn)/Tav*100

print("T3 worked example A: zone 20, U 10, Tav 12 h, t0 1.5 h, margin rule Tneed <= 0.75*Tav")
for name, s in (("walk 3", 3), ("walk 5", 5), ("cart 10", 10)):
    Tn = need(30, s, 1.5)
    print(f"  {name}: Tneed={Tn:.2f} h  margin={margin(12,Tn):.0f}%  passes={Tn <= (1-MARGIN)*12}")

print("T4 farthest planned radius Rmax = s*(0.75*Tav - t0), km (0 if negative)")
for t0 in (0.5, 1.0, 1.5, 3.0):
    print(f" t0={t0} h")
    for Tav in (2, 4, 6, 12, 24):
        row = [round(max(0.0, s*((1-MARGIN)*Tav - t0)), 1) for s in (3, 5, 10)]
        print(f"   Tav={Tav:2d} h  walk3/walk5/cart10 =", row)

print("T5 latest start (hours after now) so that Tneed fits with margin: t_leave_by = 0.75*Tav - R/s - t0 is slack in t0")
for Tav, R, s in ((12, 30, 3), (12, 30, 5), (6, 12, 3), (6, 12, 5), (4, 8, 3)):
    Tn = need(R, s, 1.5)
    print(f"  Tav={Tav} R={R} s={s}: Tneed={Tn:.2f} limit={(1-MARGIN)*Tav:.2f} slack={(1-MARGIN)*Tav-Tn:.2f} h")

print("T6 example B: median warning 7.4 h, zone 8 km, U 5 km, R 13 km, t0 1.5")
for s in (3, 5, 10):
    Tn = need(13, s, 1.5); print(f"  s={s}: Tneed={Tn:.2f} limit={(1-MARGIN)*7.4:.2f} passes={Tn <= (1-MARGIN)*7.4}")

print("T7 example C: 2.0 h warning, zone 10, U 10, R 20, t0 1.0 and 1.5")
for t0 in (1.0, 1.5):
    for s in (5, 10):
        Tn = need(20, s, t0); print(f"  t0={t0} s={s}: Tneed={Tn:.2f} limit={(1-MARGIN)*2:.2f} passes={Tn <= (1-MARGIN)*2}")

print("T8 rest: 50 min moving per 60 min -> effective speed factor", round(50/60, 3))
for s in (3, 5):
    print(f"  moving {s} km/h -> effective {s*50/60:.2f} km/h; 30 km takes {30/(s*50/60):.1f} h (vs {30/s:.1f})")

print("T9 example D: split group, zone 20, U 10, Tav 12; fast walkers 5 km/h, slow group on cart 6 km/h loaded (assumed), t0 slow 2.0 h")
for name, s, t0 in (("fast walkers", 5, 1.5), ("slow group on cart", 6, 2.0), ("slow group walking 3", 3, 2.0)):
    Tn = need(30, s, t0); print(f"  {name}: Tneed={Tn:.2f} limit=9.00 passes={Tn <= 9}")

print("T10 progress check: projected total = elapsed + remaining/actual speed")
planned_s = 3; R = 30; elapsed = 3.0; done = 6.0; t0 = 1.5
actual = done/(elapsed - t0)
print(f"  after {elapsed} h (t0 {t0}) covered {done} km: actual {actual:.2f} km/h; remaining {R-done} km -> projected total {elapsed + (R-done)/actual:.2f} h")
actual2 = 2.0
print(f"  if actual is 2.0 km/h at same point with 5 km covered: remaining 25 km -> {3.0 + 25/actual2:.1f} h total")

print("T11 shelter-now time: stop moving at predicted time minus 30 min (judgment); 12 h warning -> stop by hour", 12-0.5)
print("T12 shuttle: cart carries slow group 10 km out at 6 km/h and returns empty at 10 km/h with 0.5 h loading each end")
d = 10
out = d/6; back = d/10
print(f"  one trip out {out:.2f} h, return {back:.2f} h, loading 1.0 h -> round trip {out+back+1.0:.2f} h; second load arrives after {out+back+1.0+out:.2f} h (excluding t0)")
print("T13 delay table (ch04/ch02 count, 2.94 s/km): 5,10,20,40,80,160,320 km ->", [round(k*2.94) for k in (5,10,20,40,80,160,320)], "s")
print("T14 pack weight at 10 percent of body mass: 60 kg ->", 0.10*60, "kg; 20 kg child ->", 0.10*20, "kg (assumed 10 percent)")
print("T15 water for journey+1 day at 3 L/person/day: 12 people, 11.5 h travel+overnight 1 day")
print("  ", 12*3*1, "L for one day;", 12*3*2, "L for two days")

print("T16 progress check example: Tav 12 h, R 30 km, planned 5 km/h, t0 1.5 h. At hour 4.5 covered 9 km")
el = 4.5; cov = 9.0
act = cov/(el-1.5); proj = el + (30-cov)/act
print(f"  actual {act:.2f} km/h; projected total {proj:.2f} h; limit 9.00 h (0.75 x 12); full time 12.00 h")
print(f"  at that speed the group reaches 30 km at hour {proj:.1f}: inside 12 h but outside the margin")
print("T17 rule: projected > 0.75*Tav -> act (split, lighten, nearer goal):", proj > 9.0, "; projected >= Tav - 0.5 h -> shelter where you are:", proj >= 11.5)
