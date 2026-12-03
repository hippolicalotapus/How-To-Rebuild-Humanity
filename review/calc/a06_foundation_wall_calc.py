"""A06 Ch2 supplement: foundation line loads, bearing width, kern check, free-standing wall stability.
Units: kN, m, kPa (=kN/m^2), kN/m^3. 1 t (tonne-force) = 9.80665 kN. 1 psf = 0.04788026 kPa.
Run: python3 review/calc/a06_foundation_wall_calc.py
"""
import math
G = 9.80665
PSF = 0.04788026

print("== 1. IBC 2021 Table 1806.2 vertical presumptive values, psf -> kPa (source-verified values in psf)")
for name, psf in [("Crystalline bedrock",12000),("Sedimentary/foliated rock",4000),("Sandy gravel/gravel GW GP",3000),
                  ("Sand, silty/clayey sand, silty/clayey gravel",2000),("Clay, silt classes CL ML MH CH",1500)]:
    print(f"  {name:48s} {psf:6d} psf = {psf*PSF:6.1f} kPa")

print("\n== 2. Wall line weight w = t*h*gamma (kN/m); assumed unit weights (MEASURE locally)")
gam = {"cob/adobe 17": 17.0, "rammed earth 19": 19.0, "brick (ASCE medium 18.1)": 18.1, "rubble stone masonry 23": 23.0}
h = 2.4
print("  h=2.4 m")
for t in (0.30, 0.45, 0.60):
    row = "  t=%.2f m: " % t
    for k, g in gam.items():
        w = t*h*g
        row += f"{k}: {w:5.1f} kN/m ({w/G:4.2f} t/m); "
    print(row)
# original check: 45 cm cob, 2.4 m
for g in (16, 17, 18, 19):
    w = 0.45*2.4*g
    print(f"  original 3.7 check cob 0.45x2.4 at {g} kN/m3 = {w:.1f} kN/m = {w/G:.2f} t/m")

print("\n== 3. Roof line load on one bearing wall: R = (D + Cb*Ss) * (span/2 + overhang)")
Cb = 0.8
cases = {"light board+shingle roof D=0.5": 0.5, "thatch/bark roof D=1.0": 1.0, "heavy sod roof D=3.0 (wet)": 3.0}
span, over = 5.0, 0.6
for nm, D in cases.items():
    for Ss in (1.0, 1.5, 2.0):
        R = (D + Cb*Ss)*(span/2+over)
        print(f"  {nm:34s} Ss={Ss:.1f}: R={R:5.1f} kN/m = {R/G:4.2f} t/m")
print("  (original 3.7 says roof+snow 0.5-1 t/m = 4.9-9.8 kN/m)")

print("\n== 4. Bearing: B_req = N / q_allow; N = wall + roof (net pressure: footing/backfill weight offsets excavated soil)")
for N in (20, 30, 40, 50, 60):
    row = f"  N={N:3d} kN/m: "
    for q in (50, 75, 96, 144):
        row += f"q={q:3d}: B={N/q:5.2f} m  "
    print(row)
# original 3.7: 2 t/m wall + 0.5-1 t/m roof on 0.60 m
for tot_t in (2.5, 3.0):
    N = tot_t*G
    print(f"  original 3.7 check: {tot_t} t/m = {N:.1f} kN/m on 0.60 m -> {N/0.6:.1f} kPa")
# net pressure for rubble trench: gravel 19 vs soil 18 over 1.8 m deep, 0.6 wide
print("  rubble trench net extra = (19-18)*1.8*0.6 = %.2f kN/m" % ((19-18)*1.8*0.6))

print("\n== 5. Eccentric load: e <= B/6 ; qmax = N/B*(1+6e/B), qmin = N/B*(1-6e/B)")
def ecc(N, B, e):
    qa = N/B; return qa*(1+6*e/B), qa*(1-6*e/B)
for (N,B,e) in [(40,0.6,0.05),(40,0.6,0.10),(40,0.6,0.15)]:
    print(f"  N={N} B={B} e={e} (B/6={B/6:.3f}): qmax,qmin = %.1f, %.1f kPa" % ecc(N,B,e))
# e from wind on wall: M = p*h^2/2 about base per m ... inside floor-roof frame: e = M/N
p, hh, N = 0.6, 2.4, 30.0
M = p*hh**2/2
print(f"  wind p={p} kPa on h={hh}: M={M:.2f} kN.m/m; e=M/N={M/N:.3f} m at N={N}")

print("\n== 6. Free-standing wall (garden/fence/gable) under wind p: height h, thickness t, unit weight g (per metre run)")
print("   FS_overturn = g*t^2/(p*h^2) (about toe, no tension credit); middle-third no-tension: t >= sqrt(3*p*h/g)")
for g in (17.0, 23.0):
    for p in (0.4, 0.6, 1.0):
        for hw in (1.2, 1.8, 2.4):
            t_fs = math.sqrt(1.5*p*hw**2/g)   # from FS=1.5
            t_k = math.sqrt(3*p*hw/g)         # kern
            print(f"  g={g:4.1f} p={p:.1f} h={hw:.1f}: t(FS1.5)={t_fs:.2f} m; t(kern)={t_k:.2f} m; governing {max(t_fs,t_k):.2f} m; ratio h/t={hw/max(t_fs,t_k):.1f}")
print("\n   Sliding of free-standing wall: H=p*h vs mu*W; mu=0.25 sand,0.35 gravel (IBC 1806.2 col.)")
for (g,t,hw,p,mu) in [(17,0.45,2.0,0.6,0.25),(17,0.45,2.0,0.6,0.35)]:
    W=g*t*hw; H=p*hw; print(f"  W={W:.1f} kN/m H={H:.2f} kN/m mu={mu}: FS_slide={mu*W/H:.2f}")

print("\n== 7. Re-check original quantities (Vol 6 Ch2 s3.3, s4.1)")
per=18; v=per*0.6*1.8
print(f"  trench 18 m x0.6x1.8 = {v:.1f} m3 (orig ~19); at 1.5-2 m3/person-day = {v/2:.1f}-{v/1.5:.1f} person-days (orig 10-13)")
print(f"  gravel mass 15-17 m3 x 1.6-1.8 t/m3 = {15*1.6:.0f}-{17*1.8:.1f} t (orig 25-30)")
cl = 2*(4-0.45)+2*(5-0.45); vol=cl*0.45*2.4; op=(0.9*2.0+2*0.9*0.9)*0.45
print(f"  cabin wall centreline {cl:.2f} m, gross vol {vol:.1f} m3, openings {op:.1f} m3, net {vol-op:.1f} m3")
print(f"  loose stone 1.2-1.4x net: {1.2*(vol-op):.1f}-{1.4*(vol-op):.1f} m3 (orig ~20); mortar 0.25-0.35x: {0.25*(vol-op):.1f}-{0.35*(vol-op):.1f} m3 (orig 4-6)")
print("  3-4-5: 3^2+4^2=%d=5^2=%d" % (25,25))
