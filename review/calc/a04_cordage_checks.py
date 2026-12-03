"""A04 cordage, rope, yarn and cloth checks (Vol04 Ch5 s3-4 and Ch4 Parts C-E).
Run: python3 review/calc/a04_cordage_checks.py   Output saved to a04_cordage_checks.out.txt
SOURCED (consulted 2026-12-03, excerpt/table level):
 - Manila 3-strand rope minimum breaking strength and mass per metre, 20 diameters 5-48 mm, and a "safe load" at safety factor 12:
   Engineering ToolBox, engineeringtoolbox.com/manila-rope-strength-d_1512.html (secondary table; the NIST Circular 324 specification
   for manila rope is the primary lineage, not read here).
 - Single flax/hemp fibre tensile strength: flax 345-1035 MPa (Senwitz et al. summary, literatur.thuenen.de dn066738);
   Romanian samples hemp 412-566 MPa, flax 502-599 MPa at 10-25 mm gauge, CV 39-77 % (PMC11477633); flax density 1.5 g/cm3 (Goodfellow).
 - Knot retention in modern synthetic rope: bowline 63 %, sheet bend 51 %, figure-eight 69-77 %, overhand loop 46-61 %
   (mountainguides.com knot test; Acta Physica Polonica A 138 knot-efficiency review). NOT natural-fibre cord.
 - Capstan (Euler-Eytelwein) T_load = T_hold * exp(mu*theta); example mu = 0.25 rope-on-post (lemma.org.uk problem 219).
 - Fibre-flax crop: 6.6 t straw/ha and 1.3 t long fibre/ha (Alliance Flax-Linen-Hemp 2025 observatory; European 2024 crop);
   long textile fibre 17-25 % of straw (Freudenberger data sheet).
 - Wool clean yield 40-70 % (secondary excerpts), 65 % called ideal for Merino (Zenda et al. 2024 excerpt).
ASSUMED (unverified): rope-on-wood and rope-on-rope friction coefficients 0.15-0.35; pitch of laid rope 3-6 diameters; fibre packing in hand
 cord 0.45-0.6; fibre extension at break 8 %; spruce beam bending strength 40 MPa; spinning and cord-making rates; wool take-up 10 %; loom waste;
 greasy fleece mass; sample breaking loads in section 7 (INVENTED to show arithmetic, not measurements).
Each check compares the script with an independently re-derived expected value (hand arithmetic or a different route)."""
import math
import numpy as np

fails = 0
def chk(n, g, w, t):
    global fails
    ok = abs(g - w) <= t
    print(("PASS " if ok else "FAIL ") + f"{n}: got {g:.5g}, want {w:.5g} +/- {t}")
    if not ok:
        fails += 1

g0 = 9.80665
# ---------------------------------------------------------------- 1 manila benchmark
man = [(5,1.8,0.020),(6,2.4,0.027),(8,4.0,0.039),(10,5.4,0.056),(11,7.0,0.072),(12,10.6,0.104),(14,13.8,0.143),
       (16,17.6,0.189),(18,21.6,0.237),(20,26.0,0.277),(22,30.8,0.318),(24,36.0,0.382),(26,42.0,0.443),(28,48.0,0.510),
       (30,54.0,0.591),(32,60.1,0.679),(36,74.1,0.848),(40,90.1,1.06),(44,110.0,1.26),(48,120.0,1.52)]
print("== 1 Manila 3-strand benchmark (Engineering ToolBox table) ==")
print(" d_mm  MBS_kN  nominal_MPa  kg/m  rope_density  fill_vs_circle  fibre_stress_MPa")
rho_f = 1500.0
for d, F, m in man:
    A = math.pi*d*d/4
    s = F*1e3/A
    rho = m/(A*1e-6)
    fill = rho/rho_f
    print(f" {d:3d}   {F:6.1f}   {s:7.1f}     {m:.3f}   {rho:7.0f}      {fill:.3f}        {s/fill:7.1f}")
d = np.array([x[0] for x in man], float); F = np.array([x[1] for x in man])
n_fit = np.polyfit(np.log(d), np.log(F), 1)[0]
lx = np.log(d); ly = np.log(F)
n_hand = ((lx-lx.mean())*(ly-ly.mean())).sum()/((lx-lx.mean())**2).sum()
chk("exponent of break load vs diameter (two routes)", n_fit, n_hand, 1e-9)
print(f"   fitted exponent n = {n_fit:.3f} (strength ~ d^n; ideal 2.0)")
chk("exponent between 1.8 and 2.2", n_fit, 2.0, 0.2)
chk("12 mm nominal stress MPa", 10.6e3/(math.pi*144/4), 93.72, 0.01)
chk("12 mm rope density kg/m3", 0.104/(math.pi*144/4*1e-6), 919.6, 0.2)
fill12 = 0.104/(math.pi*144/4*1e-6)/rho_f
chk("12 mm fill fraction", fill12, 0.6131, 0.0005)
chk("12 mm fibre stress MPa (nominal / fill)", 93.72/fill12, 152.9, 0.2)
chk("fibre-stress ratio to 500 MPa single fibre", 93.72/fill12/500, 0.3058, 0.001)
chk("6 mm: 2.4 kN is kgf", 2.4e3/g0, 244.7, 0.1)
chk("safe load at factor 12: 12 mm", 10.6/12, 0.883, 0.001)
chk("original 1/5 rule vs table 1/12: ratio", (1/5)/(1/12), 2.4, 1e-9)
# scaling 3 mm
F6 = 2.4
chk("3 mm at manila quality, by d^2 from 6 mm (kN)", F6*(3/6)**2, 0.60, 1e-9)
chk("3 mm at manila quality in kgf", 0.60e3/g0, 61.18, 0.02)
print("   hand-made cord at 40-100 pct of manila quality, 3 mm: %.0f - %.0f kgf" % (0.4*61.18, 61.18))

# ---------------------------------------------------------------- 2 twist geometry
print("\n== 2 Twist geometry: surface helix angle, turns per metre, fibre length, ideal strength factor ==")
print(" angle  cos^2(a)  1/cos(a)   turns/m at d=3mm   d=6mm   d=12mm")
for a in (10, 15, 20, 25, 30, 35, 40):
    ar = math.radians(a)
    t = [math.tan(ar)/(math.pi*dd/1000) for dd in (3, 6, 12)]
    print(f"  {a:2d}    {math.cos(ar)**2:.3f}     {1/math.cos(ar):.3f}        {t[0]:6.1f}        {t[1]:6.1f}  {t[2]:6.1f}")
chk("cos^2 25 deg", math.cos(math.radians(25))**2, 0.8214, 1e-4)
chk("1-cos^2 identity at 30 deg", 1-math.sin(math.radians(30))**2, 0.75, 1e-12)
chk("turns/m for d=3 mm at 25 deg", math.tan(math.radians(25))/(math.pi*0.003), 49.48, 0.01)
chk("turns per 10 cm for d=3 mm at 25 deg", 0.1*math.tan(math.radians(25))/(math.pi*0.003), 4.948, 0.001)
chk("angle from counted turns: 5 turns per 10 cm, d=3 mm", math.degrees(math.atan(math.pi*0.003*50)), 25.2, 0.05)
chk("pitch (mm) of 25 deg helix at 3 mm", math.pi*3/math.tan(math.radians(25)), 20.21, 0.01)
chk("surface fibre length per cord length at 25 deg", 1/math.cos(math.radians(25)), 1.1034, 1e-3)

# ---------------------------------------------------------------- 3 laid rope geometry
print("\n== 3 Three-strand laid rope: geometry of touching round strands ==")
k3 = 1+2/math.sqrt(3)
chk("D / strand diameter", k3, 2.1547, 1e-4)
chk("D from first principles (equilateral triangle of centres)", 2*(1/math.sqrt(3))+1, k3, 1e-12)
fillgeo = 3/k3**2
chk("strand area / circumscribed circle", fillgeo, 0.6462, 1e-3)
print(" lay pitch P = k D;   strand length / rope length   (strand-axis helix radius R = ds/sqrt3)")
for k in (3, 4, 5, 6):
    ds = 1.0; D = k3*ds; R = ds/math.sqrt(3); P = k*D
    L = math.sqrt(P**2+(2*math.pi*R)**2)/P
    ang = math.degrees(math.atan(2*math.pi*R/P))
    print(f"  k={k}:  strand/rope length {L:.4f}, strand-axis angle {ang:.1f} deg")
ds = 1.0; D = k3; R = ds/math.sqrt(3); P = 4*D
chk("strand/rope length at P=4D", math.sqrt(P**2+(2*math.pi*R)**2)/P, 1.0851, 5e-4)
chk("hand: 2 pi R", 2*math.pi*R, 3.6276, 1e-3)
chk("hand: P at 4D", P, 8.6188, 1e-3)
# rope-walk planning, 20 m rope, strand twist take-up from 1/cos(25 deg)
Lr = 20.0
Ls_geo = Lr*1.0851
Ls_twist = Ls_geo*1.1034
print(f"   20 m rope: strands in the walk before laying, lay take-up only {Ls_geo:.2f} m; with strand twist (25 deg) as well {Ls_twist:.2f} m")
chk("20 m rope, strand length incl. twist take-up", Ls_twist, 23.94, 0.02)
print(f"   plan 25 % extra: {Lr*1.25:.1f} m of strand per 20 m rope; measure and correct after the first rope")

# ---------------------------------------------------------------- 4 fibre budget
print("\n== 4 Fibre mass per metre, plant area ==")
def mpm(dmm, phi):
    return rho_f*phi*math.pi*(dmm/1000)**2/4
for dd in (3, 6, 12):
    print(f"  d={dd} mm, fill 0.6: {mpm(dd, .6)*1000:.2f} g/m;  100 m = {mpm(dd, .6)*100:.2f} kg;  fill 0.45: {mpm(dd, .45)*1000:.2f} g/m")
chk("6 mm cord g/m at fill 0.6", mpm(6, .6)*1000, 25.45, 0.01)
chk("manila table 6 mm g/m vs model", 27.0, mpm(6, .6)*1000, 2.0)
chk("12 mm cord g/m at fill 0.6", mpm(12, .6)*1000, 101.8, 0.05)
long_frac = 1.3/6.6
chk("long-fibre fraction from the 2024 crop figures", long_frac, 0.1970, 5e-4)
straw_100m_6mm = mpm(6, .6)*100/long_frac
chk("straw for 100 m of 6 mm cord at long-fibre share (kg)", straw_100m_6mm, 12.92, 0.02)
area_m2 = straw_100m_6mm/(6.6e3/1e4)
chk("plot area for that straw at 6.6 t/ha (m2)", area_m2, 19.58, 0.05)
chk("hand: 2.545 kg / 0.19697", 2.545/0.19697, 12.92, 0.02)
chk("per 1 km of 6 mm cord: m2 of fibre flax", mpm(6, .6)*1000/long_frac/0.66, 195.8, 0.5)
chk("per ha: metres of 6 mm cord at 1.3 t fibre", 1300/mpm(6, .6), 51080, 100)

# ---------------------------------------------------------------- 5 capstan and hitch
print("\n== 5 Capstan, post turns and the trucker's hitch ==")
print(" holding ratio exp(mu*2*pi*turns):")
print("  turns:    0.5     1       1.5     2       3")
for mu in (0.15, 0.25, 0.35):
    print(f"  mu={mu:.2f}  " + "  ".join(f"{math.exp(mu*2*math.pi*n):7.1f}" for n in (0.5, 1, 1.5, 2, 3)))
chk("ratio 1 turn mu=.25", math.exp(0.25*2*math.pi), 4.810, 5e-3)
chk("ratio 2 turns mu=.25", math.exp(0.25*4*math.pi), 23.14, 0.01)
chk("2 turns equals 1 turn squared", math.exp(0.25*2*math.pi)**2, math.exp(0.25*4*math.pi), 1e-9)
load, hold = 100*g0, 15*g0
turns = math.log(load/hold)/(2*math.pi*0.25)
chk("turns to lower 100 kg with 15 kg hold (mu .25)", turns, 1.208, 0.002)
chk("tension at post side check (hold * ratio = load)", hold*math.exp(0.25*2*math.pi*turns), load, 1e-6)
v = 0.5
chk("heat at the post, W (load - hold) x speed, 100 kg 0.5 m/s", (load-hold)*v, 416.3, 0.5)
for mu in (0.0, 0.15, 0.2, 0.3):
    k = math.exp(-mu*math.pi)
    ma = 1+k+k*k
    print(f"  trucker's hitch model: mu={mu:.2f} per 180-degree bend factor {k:.3f}, mechanical advantage {ma:.2f}")
chk("hitch MA at mu=0 equals 3", 1+1+1, 3, 0)
chk("hitch MA at mu=.2", 1+math.exp(-0.2*math.pi)+math.exp(-0.4*math.pi), 1.8181, 1e-3)
chk("hitch MA at mu=.3", 1+math.exp(-0.3*math.pi)+math.exp(-0.6*math.pi), 1.5415, 1e-3)

# ---------------------------------------------------------------- 6 knots, factors and test statistics
print("\n== 6 Knots, safety factors and a test sample (sample values INVENTED) ==")
breaks = [96.0, 108.0, 87.0, 118.0, 101.0]   # kgf, 6 mm cord, invented
mean = sum(breaks)/5
sd = math.sqrt(sum((b-mean)**2 for b in breaks)/4)
chk("mean", mean, 102.0, 1e-9)
chk("sample SD (hand: squares 36+36+225+256+1=554, /4, root)", sd, math.sqrt(554/4), 1e-9)
chk("sample SD value", sd, 11.769, 0.001)
chk("CV %", 100*sd/mean, 11.54, 0.01)
mn = min(breaks)
chk("min", mn, 87.0, 0)
chk("working (1/5) of min", mn/5, 17.4, 1e-9)
chk("working (1/5) of mean", mean/5, 20.4, 1e-9)
chk("people-rated (1/10) of min", mn/10, 8.7, 1e-9)
chk("retire threshold half of reference mean", mean/2, 51.0, 1e-9)
chk("knot 0.5 then 1/5 of min", mn*0.5/5, 8.7, 1e-9)
chk("knot 0.5 and 1/5 equals 1/10 of min", mn*0.5/5, mn/10, 1e-9)
chk("knot 0.63 (bowline in synthetic) with 1/5 of min", mn*0.63/5, 10.962, 1e-3)
chk("6 mm sample vs manila 6 mm (kgf ratio)", mean/(2.4e3/g0), 0.4168, 5e-4)
# sample-size note: with CV 11 %, standard error of the mean of n=5
chk("standard error of mean n=5", sd/math.sqrt(5), 5.263, 0.001)
# single fibre CV from source: min 39 %, max 77 % => bundle averaging
print("   single-fibre CV 39-77 % (Romanian samples) versus 12 % in the invented rope sample: averaging over many fibres; real value to be measured")
# snap-back energy
Fb = 10.6e3; ext = 0.08; Lrope = 10.0
E = 0.5*Fb*ext*Lrope
print(f"   stored energy at break, 12 mm manila-quality, 10 m, 8 % extension (assumed): {E/1000:.2f} kJ = a 42 kg mass dropped {E/(42*g0):.1f} m")
chk("stored energy at break kJ", E/1000, 4.24, 0.01)
# lever rig
a, b = 0.25, 2.5
R = b/a
chk("lever ratio", R, 10.0, 1e-9)
chk("water mass for 2 kN rope force (kg)", 2000/g0/R, 20.39, 0.01)
Mom = 2000*a
Zmm3 = 50*100**2/6
sig = Mom*1000/Zmm3
chk("pivot bending moment N m", Mom, 500.0, 1e-9)
chk("section modulus mm3 of 50 x 100 on edge", Zmm3, 83333.3, 0.1)
chk("bending stress MPa", sig, 6.0, 0.01)
chk("margin vs 40 MPa assumed", 40/sig, 6.67, 0.01)
chk("water litres per kgf step: 1 L through 10:1 gives kgf", 1*R, 10.0, 1e-9)

# ---------------------------------------------------------------- 7 yarn and cloth
print("\n== 7 Yarn count, spinning hours, cloth areal mass ==")
def length_per_kg(tex):
    return 1e6/tex
chk("length per kg at 400 tex (m)", length_per_kg(400), 2500.0, 1e-9)
chk("tex from length: 1 kg over 2500 m", 1000/2.5, 400.0, 1e-9)
print(" hours per kg of yarn at speed (m/min), 100 % of time spinning:")
print("   tex    m/kg    0.5 m/min   1 m/min   2 m/min   4 m/min")
for tex in (100, 200, 400, 800):
    Lk = length_per_kg(tex)
    print(f"  {tex:4d}  {Lk:7.0f}   " + "   ".join(f"{Lk/s/60:7.1f}" for s in (0.5, 1, 2, 4)))
chk("400 tex at 1 m/min hours per kg", 2500/1/60, 41.67, 0.01)
chk("400 tex at 2.08 m/min is 20 h", 2500/(20*60), 2.083, 0.001)
chk("400 tex at 0.417 m/min is 100 h", 2500/(100*60), 0.4167, 0.001)
def areal(e, p, tex, takeup):
    return (e+p)*100*(1+takeup)*tex/1000.0
chk("areal mass e=p=3/cm tex 400 takeup 10 %", areal(3, 3, 400, .10), 264.0, 1e-9)
chk("areal mass e=p=4/cm tex 570 takeup 10 %", areal(4, 4, 570, .10), 501.6, 1e-9)
tex_need = 500/((4+4)*100*1.10/1000)
chk("tex for 500 g/m2 at 4+4 /cm", tex_need, 568.2, 0.1)
yarn_blanket = areal(4, 4, 570, .10)*2.0
chk("yarn for 1 x 2 m (2 m2) at 500 g/m2", yarn_blanket/1000, 1.003, 0.001)
waste = 0.15
chk("with 15 % loom and cut waste (kg)", yarn_blanket/1000*(1+waste), 1.154, 0.001)
chk("length of yarn at 570 tex for 1.154 kg (m)", 1.154e3/0.570, 2024.6, 0.5)
chk("hours at 1 m/min for that", 2024.6/60, 33.74, 0.01)
for cy in (0.5, 0.65):
    fl = 1.154*1.10/cy
    print(f"   greasy fleece for 1.154 kg yarn at clean yield {cy:.2f} and 10 % card/spin loss: {fl:.2f} kg")
chk("greasy fleece at 0.65 yield", 1.154*1.10/0.65, 1.953, 0.001)
chk("greasy fleece at 0.50 yield", 1.154*1.10/0.50, 2.539, 0.001)
chk("warp ends across 1 m at 4/cm", 4*100, 400, 0)
chk("warp length per end for 2 m cloth with 10 % take-up plus 0.4 m loom waste", 2.0*1.10+0.4, 2.6, 1e-9)
chk("warp yarn for 1 m wide, 2 m cloth (kg, 570 tex)", 400*2.6*0.570/1000, 0.5928, 0.001)
chk("weft yarn for 2 m cloth, 1 m wide (kg)", 4*100*2.0*1.10*0.570/1000, 0.5016, 0.001)

print("\nTOTAL FAILS:", fails)
if fails:
    raise SystemExit(1)
