"""D09 ch02 calculations: layout, flow, handling, stores. All inputs invented or
assumed; every assumption is marked A# and is [UNVERIFIED] in the chapter."""
import itertools, math
g = 9.81
print("== A. Distance-weighted layout (invented flows, 6 departments, 2 x 3 grid of 15 m cells)")
names = ["Stores", "Forge", "Machine", "Assembly", "Finish", "Dispatch"]
# loads per day moved between departments (from-to, summed both directions); invented
flow = {("Stores","Forge"):12, ("Stores","Machine"):10, ("Forge","Machine"):14,
        ("Machine","Assembly"):16, ("Assembly","Finish"):12, ("Finish","Dispatch"):12,
        ("Stores","Assembly"):4, ("Machine","Finish"):3}
cells = [(0,0),(0,1),(0,2),(1,0),(1,1),(1,2)]   # (row, col)
cell = 15.0
def dist(a,b):  # rectilinear centre-to-centre, metres
    return cell*(abs(cells[a][0]-cells[b][0])+abs(cells[a][1]-cells[b][1]))
def cost(perm):  # perm[i] = cell index of department i
    return sum(f*dist(perm[names.index(a)],perm[names.index(b)]) for (a,b),f in flow.items())
as_built = (0,1,2,3,4,5)           # order listed, row by row
as_built_alt = (0,3,2,1,4,5)       # a deliberately poor "history" layout
print("total loads/day:", sum(flow.values()))
print("as listed (S F M / A Fi D):", cost(as_built), "load-metres per day")
best = min(itertools.permutations(range(6)), key=cost)
worst = max(itertools.permutations(range(6)), key=cost)
print("poor 'history' layout (Stores/Assembly swapped positions):", cost((3,1,2,0,4,5)))
print("best of all 720 layouts:", cost(best), "->", {names[i]:cells[best[i]] for i in range(6)})
print("worst of all 720:", cost(worst))
print("saving best vs as listed: %.1f %%" % (100*(1-cost(best)/cost(as_built))))
# number of distinct layouts after symmetry (mirror in both axes -> 4): 720/4
print("distinct layouts up to mirror symmetry:", 720//4)
ph = cost(as_built)/ (1.0*3600)
print("walking-time of load-metres per day at 1.0 m/s loaded (person-hours):", round(ph,2))
print("same for best layout:", round(cost(best)/3600,2))

print("== B. Handling cycle: carry, barrow, hand cart, tram truck (assumptions A1-A6)")
# A1 loaded speed 1.0 m/s barrow/carry, empty 1.4; A2 cart/tram loaded 1.0 / empty 1.2
# A3 load+unload s; A4 rest allowance factor 0.75 of an hour is working
methods = {            # payload kg, v_loaded, v_empty, load+unload seconds, people
 "carry sack (25 kg)":   (25, 0.9, 1.4, 20, 1),
 "wheelbarrow (80 kg)":  (80, 1.0, 1.4, 60, 1),
 "hand cart (250 kg)":   (250, 0.9, 1.2, 150, 1),
 "tram truck (400 kg)":  (400, 1.0, 1.2, 180, 1),
}
for dist_m in (30, 100, 300):
    print(f"-- one-way distance {dist_m} m")
    for k,(pay,vl,ve,tl,ppl) in methods.items():
        cyc = dist_m/vl + dist_m/ve + tl
        trips_h = 3600/cyc*0.75
        t_h = trips_h*pay/1000
        ph_per_t = 1/t_h*ppl
        print(f"  {k:22s} cycle {cyc:6.0f} s  {trips_h:5.1f} trips/h  {t_h:5.2f} t/h  {ph_per_t:5.2f} person-h/t")
print("== C. Push force, barrow / cart / tram (rolling coefficients A5: assumed)")
crr = {"barrow on dirt":0.10, "barrow on plank":0.04, "hand cart on packed earth":0.05, "iron-tyred truck on wooden rail":0.015, "truck on iron-strap rail":0.010}
for k,c in crr.items():
    m = 400+150 if "truck" in k else (330 if "cart" in k else 100)  # kg total mass on wheels
    wheel_share = 0.4 if "barrow" in k else 1.0
    F = c*m*g*wheel_share
    print(f"  {k:34s} mass {m} kg: level push {F:6.1f} N; added by 1 % grade {0.01*m*g*wheel_share:5.1f} N")
print("  A sustained push by one person is taken as 150 N (A6); breakaway 250 N (A6).")
m=550
for grade in (0.005,0.01,0.02,0.04):
    F = 0.015*m*g + grade*m*g
    print(f"  loaded truck 550 kg on wooden rail, grade {grade*100:.1f} %: {F:6.1f} N ->", "ok" if F<=150 else "needs 2 people/animal")
print("== D. Payback of a tramway (A7: laying 2.0 person-h per metre, invented)")
for L in (100, 300):
    lay = 2.0*L
    # saving per tonne vs barrow at same distance
    def pht(pay,vl,ve,tl):
        cyc=L/vl+L/ve+tl; return 3600/cyc*0.75*pay/1000
    b = 1/pht(80,1.0,1.4,60); t = 1/pht(400,1.0,1.2,180)
    print(f"  L={L} m: barrow {b:.2f} person-h/t, tram {t:.2f} person-h/t; laying {lay:.0f} person-h; payback {lay/(b-t):.0f} t")
print("== E. Jib crane and tackle (SWL 500 kg, FS 5, A8 efficiency)")
W = 500*g
for FS in (5,):
    print("  load weight %.0f N" % W)
for parts in (1,2,3,4,6):
    eta = {1:0.95,2:0.90,3:0.87,4:0.85,6:0.80}[parts]   # A8 assumed
    pull = W/(parts*eta)
    print(f"  {parts} part tackle eta {eta:.2f}: line pull {pull:7.0f} N = {pull/g:5.1f} kgf; rope travel {parts*3} m for 3 m lift; 150 N sustained -> {'ok' if pull<=150 else 'too hard by hand'}")
print("  work lifting 500 kg through 3 m (ideal): %.0f J = %.0f s of 75 W" % (500*g*3, 500*g*3/75))
for ang in (30,45):
    a=math.radians(ang)
    T = W/math.sin(a); C = W/math.tan(a)
    print(f"  jib with tie at {ang} deg to horizontal, load at tip: tie tension {T:7.0f} N, jib compression {C:7.0f} N")
print("  rope breaking load needed, 4-part tackle, FS 5 on the line pull:", round(5*W/(4*0.85)), "N")
print("  block and hook carry the full load W =",round(W),"N; with FS 5 each must be rated for",round(5*W),"N")
print("== F. Bulk stores and floors (A9 bulk densities; all assumed)")
dens = {"wheat/grain":750, "coal":850, "charcoal":220, "sand":1600, "iron bar stock (stacked)":3500, "split firewood (stacked)":400}
for k,rho in dens.items():
    print(f"  {k:28s} {rho:5d} kg/m3; 1 m deep on floor = {rho*g/1000:5.2f} kPa; 2 m deep = {2*rho*g/1000:5.2f} kPa")
print("  Floor allowance for a timber upper floor (A10): 2.5 kPa domestic, 5 kPa works; check with A06 ch 1")
print("  1 m of grain 7.36 kPa vs 5 kPa limit -> max depth", round(5000/(750*g),2), "m")
phi=35.0
def cone(h,phi=35.0):
    r=h/math.tan(math.radians(phi)); return math.pi*r*r*h/3, r
V,r = cone(3.0)
print(f"  conical pile, angle of repose {phi} deg (A11), height 3.0 m: base radius {r:.2f} m, volume {V:.1f} m3, mass of coal {V*850/1000:.1f} t")
V,r = cone(2.0)
print(f"  same pile at 2.0 m: base radius {r:.2f} m, volume {V:.1f} m3, mass of coal {V*850/1000:.1f} t")
print("  Store area for 30 days of firewood at 4 stacked m3/day-equivalent: 120 m3 / 2.0 m stack height / 0.6 fill ->", round(120/2.0/0.6,1), "m2")
print("  Aisle: barrow 0.7 m wide + 0.3 m each side =", round(0.7+0.6,1), "m minimum one-way; two-way 2.0 m ;  tram truck 0.9 m + 0.5 each side =", round(0.9+1.0,1))
print("== G. Turning circle of a hand cart or truck (A12 inside radius 2 m)")
print("  turntable for tram (A13): a 0.9 m wheelbase truck on a 1.2 m turntable; curve radius >= 10 x wheelbase =", 10*0.9, "m")
