"""A06 Ch3 supplement: roof frame, thrust, ceiling joists/fill, raised heel, uplift, sod roof poles, loft floor,
and arithmetic re-check of Vol 6 Ch3 s2.2-2.3 heat budget.
Units: N, mm, MPa inside member checks; kN, m, kPa for loads. Planning values as Vol6 s7.1 / A06 Ch1: Fb 5 MPa, E 6000 MPa, Fv 0.5 MPa (ASSUMED).
Run: python3 review/calc/a06_ch3_roof_frame_calc.py   (every assert must pass)
"""
from math import sqrt, atan, cos, sin, tan, degrees, pi
Fb, E, Fv = 5.0, 6000.0, 0.5
def S_rect(b, d): return b*d*d/6
def I_rect(b, d): return b*d**3/12
def S_rnd(D): return pi*D**3/32
def I_rnd(D): return pi*D**4/64
def L_bend(S, w): return sqrt(8*Fb*S/w)           # mm, w in N/mm (=kN/m)
def L_defl(I, w, n): return (384*E*I/(5*n*w))**(1/3)
def ok(c, m):
    assert c, "FAILED: " + m
    print("  check ok:", m)

print("== 1. Roof geometry (Vol6 s3.1, s3.4)")
th = atan(6/12); print(f"  6:12 pitch = {degrees(th):.1f} deg; slope factor 1/cos = {1/cos(th):.4f}")
ok(abs(1/cos(th)-1.118) < 0.001, "slope factor 1.118")
half, ov = 2.5, 0.35
Ls = (half+ov)*1/cos(th); print(f"  rafter length (2.5 m half-span + 0.35 m overhang) = {Ls:.2f} m")
ok(abs(Ls-3.19) < 0.02, "rafter ~3.2 m")
n_pairs = 6.0/0.6+1; print(f"  pairs at 600 mm over 6 m = {n_pairs:.0f}"); ok(n_pairs == 11, "11 pairs")
area = 2*Ls*6.0; print(f"  roof surface (no gable overhang) = {area:.1f} m2; with 0.3 m gable overhang = {2*Ls*6.6:.1f} m2")
ok(38 < area < 42, "about 40 m2 sheathing")
print(f"  rise at ridge over 2.5 m run = {2.5*tan(th):.3f} m")

print("\n== 2. Rafter check, load measured on horizontal projection: w_h = (S + D/cos) * spacing; M = w_h Lh^2/8 for any pitch")
def raf(b, d, sp, Ss, Dslope, Lh_given=None, cb=1.0, n=180):
    wh = (Ss*cb + Dslope/cos(th))*sp          # kN/m of horizontal span
    S, I = S_rect(b, d), I_rect(b, d)
    Lm = L_bend(S, wh)                         # horizontal span, mm
    # deflection perpendicular to rafter: w_perp = wh cos^2 over slope length Ls_=Lh/cos -> d = 5 wh Lh^4/(384 E I cos^2)
    wd = wh/cos(th)**2
    Ld = L_defl(I, wd, n)
    return wh, Lm/1000, Ld/1000
print("  Original s3.3 table check: Ss 2.0 kPa plus D 0.5 kPa (50 kg/m2 on slope), Cb 1.0. Bending span, deflection span (L/180)")
tab = {(50,150,0.4):2.7,(50,150,0.6):2.2,(50,200,0.4):3.5,(50,200,0.6):2.9,(50,250,0.4):4.4,(50,250,0.6):3.6}
for (b,d,sp),orig in tab.items():
    wh,Lm,Ld = raf(b,d,sp,2.0,0.5)
    print(f"  {b}x{d} @{int(sp*1000)}: w_h {wh:.2f} kN/m  bending {Lm:.2f} m  defl L/180 {Ld:.2f} m  original {orig} m  ratio orig/bending {orig/Lm:.2f}")
    ok(orig <= Lm*1.03, f"{b}x{d}@{sp} original span within 3% of bending span")
print("  Same with Ss 2.5 kPa (top of original 1.5-2.5 range)")
for (b,d,sp),orig in tab.items():
    wh,Lm,Ld = raf(b,d,sp,2.5,0.5)
    print(f"  {b}x{d} @{int(sp*1000)}: bending {Lm:.2f} m   original {orig} m   original/bending {orig/Lm:.2f}")
print("  Fraction of allowable stress used at the original span (stress ~ L^2): ratio^2 at Ss 2.0")
for (b,d,sp),orig in tab.items():
    wh,Lm,Ld = raf(b,d,sp,2.0,0.5)
    print(f"  {b}x{d} @{int(sp*1000)}: f/Fb = {(orig/Lm)**2:.2f}")
print("  Round poles at 600 mm: required top diameter (mm) for the original 2.5 m and 3.5 m spans")
for Lh, Dn in ((2.5,140),(3.5,180)):
    wh = (2.0+0.5/cos(th))*0.6
    Sreq = wh*(Lh*1000)**2/(8*Fb); Dreq = (32*Sreq/pi)**(1/3)
    print(f"  span {Lh} m: needed D = {Dreq:.0f} mm (original says {Dn} mm top) ; at 80% rule span/0.8: D = {(32*wh*(Lh/0.8*1000)**2/(8*Fb)/pi)**(1/3):.0f} mm")
wh = (2.0+0.5/cos(th))*0.6
print(f"  pole check: 140 mm round, bending span {L_bend(S_rnd(140),wh)/1000:.2f} m; 180 mm {L_bend(S_rnd(180),wh)/1000:.2f} m")
print("  Original deflection test L/180 over 2.7 m = %.1f mm" % (2700/180))
ok(abs(2700/180-15) < 0.01, "15 mm")
print("  Rafter bending span, aspen cut by one third: 50x200@400 ->", round(raf(50,200,.4,2.0,.5)[1]*2/3,2), "m")

print("\n== 3. Rafter thrust and ceiling-tie force (pair, no ridge beam): V = w a, H = w a^2/(2 h), a = half span, h = rise")
def thrust(a, rise, wpair):
    return wpair*a*a/(2*rise)
for a, sp in ((2.5,0.6),(2.5,0.4),(3.0,0.6)):
    rise = a*0.5; wh = (2.0+0.5/cos(th))*sp
    H = thrust(a, rise, wh); V = wh*a
    print(f"  half-span {a} m, spacing {sp} m: w {wh:.2f} kN/m, V {V:.2f} kN, tie tension H {H:.2f} kN ({H/9.80665*1000:.0f} kgf); per metre of wall H/sp = {H/sp:.2f} kN/m")
    ok(abs(H - wh*a*a/(2*rise)) < 1e-9, "H formula")
print("  H is independent of rise only through a/rise: 6:12 gives H = w a (since rise = a/2). Steeper pitch, smaller H:")
for pitch in (3,6,9,12):
    a=2.5; rise=a*pitch/12; th2=atan(pitch/12); wh=(2.0+0.5/cos(th2))*0.6; print(f"  {pitch}:12  H {thrust(a,rise,wh):.2f} kN")
a=2.5; rise=1.25; wh=(2.0+0.5/cos(th))*0.6; Hm = thrust(a,rise,wh)/0.6
print(f"\n  Wall without ties: rafter pair spacing 0.6 m gives H/m = {Hm:.2f} kN/m acting at wall top, h = 2.4 m")
Mbase = Hm*2.4
for name, t, g in (("45 cm cob, light roof reaction R=5.3",0.45,17.0),):
    N = t*2.4*g + 5.3; e = Mbase/N
    print(f"  {name}: N {N:.1f} kN/m, M at base {Mbase:.1f} kN.m/m, e = {e:.2f} m vs kern B/6 with B=0.60: 0.10 m; vs wall half-thickness {t/2:.3f} m")
    ok(e > 0.6/6, "untied wall: thrust puts resultant outside footing kern")
    ok(e > t/2, "resultant even outside the wall thickness: overturning")
print("  Wall WITH the tie: H is resisted within the roof; wall gets only vertical N (Ch2).")
print("  Tie capacity: joist 38x184 net after lap/notch (assume 60% of area): tension allow 2.0 MPa (ASSUMED) ->",
      round(0.6*38*184*2.0/1000,1), "kN versus H", round(thrust(2.5,1.25,(2.0+0.5/cos(th))*0.6),2), "kN: member is not the limit; the end CONNECTION is.")
print("  Peg shear (assumed 20 mm oak peg, double shear, 8 MPa ASSUMED): capacity per peg =", round(2*pi*10*10*8/1000,2), "kN; pegs for H at factor 2:", round(2*thrust(2.5,1.25,(2.0+0.5/cos(th))*0.6)/(2*pi*10*10*8/1000),1), "(round up; at least 3 recommended; proof test)")

print("\n== 4. Ceiling joists carrying ceiling + fill (Vol6 s3.3: 50x200 @400-600 'about 5 m' with 60 kg/m2 fill)")
for fill in (0.6, 1.2):
    for sp in (0.4, 0.6):
        q = 0.2 + fill + 0.25            # ceiling boards 0.2, fill, 0.25 kPa maintenance/attic allowance (ASSUMED)
        w = q*sp; S, I = S_rect(50,200), I_rect(50,200)
        Lm = L_bend(S,w)/1000; Ld = L_defl(I,w,240)/1000; Ld3 = L_defl(I,w,360)/1000
        Ls_ = 4*Fv*50*200/(3*w)/1000
        print(f"  fill {fill*100/9.80665*1000/100:.0f} kg/m2 ({fill} kPa), spacing {sp}: q {q:.2f} kPa  bending {Lm:.2f} m  L/240 {Ld:.2f} m  L/360 {Ld3:.2f} m  shear {Ls_:.2f} m")
print("  Fill needing depth: 40 cm shavings 40-60 kg/m2 (Vol6); ceiling joist 200 mm holds 20 cm; cross layer needed (s3.9).")
print("  Min joist depth for 5 m at 400 mm, q=1.05 kPa+0 (bending): d =", round(sqrt(6*(1.05*0.4*5000**2/8)/(Fb*50)),0), "mm; for L/240:",
      round(((5*240*1.05*0.4*5000**3)/(384*E)*12/50)**(1/3),0), "mm")

print("\n== 5. Raised heel: space under rafters, fill depth and R along the eaves strip (Vol6 s3.9)")
heel = 100.0; vent = 50.0; pitch = 0.5
print("  distance in from wall (cm) where 45 cm clear height is reached with 10 cm heel:", (450-heel)/pitch/10)
ok(abs((450-heel)/pitch/10-70) < 1e-9, "original 70 cm")
Rin = 2.0  # R per inch for dry shavings, Vol6 s4.1 range 2-3 (low end used)
def Rfill(depth_mm): return max(depth_mm,0)/25.4*Rin
def strip_loss(heel_mm, area_strip=2*6.0*0.7, dT=48.0, ceiling_R=None):
    xs = [i*10 for i in range(0,71)]   # mm per 10 mm steps  -> 0..700 mm
    # average conductance over strip width
    U = 0
    for x in xs:
        depth = min(400.0, heel_mm + pitch*x - vent)
        R = Rfill(depth)+1.0           # +1 for ceiling boards and air films (ASSUMED)
        U += 5.678/(R)                  # W/m2K per R imperial
    return U/len(xs)
Rfull = Rfill(400)+1.0
Ufull = 5.678/Rfull
print(f"  Full-depth: 40 cm at R {Rin}/in = R-{Rfill(400):.0f} (+1) -> U {Ufull:.3f} W/m2K")
dT = 48.0
for hl in (100, 250, 300, 450):
    U = strip_loss(hl)
    A = 2*6.0*0.7
    extra = A*(U-Ufull)*dT
    print(f"  heel {hl/10:.0f} cm: mean U over outer 70 cm strip = {U:.3f} W/m2K ({U/Ufull:.1f}x full); extra loss on 2 x 6 m x 0.7 m = {extra:.0f} W at dT 48 K")
ok(strip_loss(100) > strip_loss(300) >= strip_loss(450)-1e-12, "taller heel gives smaller loss")
print("  Loss of whole ceiling at full depth (30 m2, R-50 original) = ", round(30*48/8.8), "W (original table: 165 W)")

print("\n== 6. Wind uplift on the roof (planning): q = 0.5 rho v^2, suction p = q Cp (Cp ASSUMED), dead load resists")
rho = 1.2
for kmh in (100, 130):
    v = kmh/3.6; q = 0.5*rho*v*v
    for cp in (1.0, 1.5):
        p = q*cp/1000
        print(f"  v {kmh} km/h = {v:.1f} m/s: q {q:.0f} Pa; suction coeff {cp}: p {p:.2f} kPa")
v = 100/3.6; q = 0.5*rho*v*v/1000
for D in (0.5, 0.3):
    for cp in (1.0, 1.5):
        net = q*cp - 0.6*D      # 0.6 of dead load counted
        trib = 0.6*Ls
        print(f"  roof D {D} kPa, Cp {cp}, 100 km/h: net uplift {net:.2f} kPa; per rafter (trib {trib:.2f} m2) {net*trib:.2f} kN ({net*trib/9.80665*1000:.0f} kgf)")
print("  Overhang soffit adds: suction 1.5 q on 0.35 m overhang, per rafter (0.6 m):", round(1.5*q*0.35*0.6,2), "kN (100 km/h)")
for kmh in (100,130):
    qq = 0.5*rho*(kmh/3.6)**2/1000
    for D in (0.5,):
        net = qq*1.5 - 0.6*D
        perr = net*trib
        print(f"  {kmh} km/h, Cp 1.5, D {D}: per rafter uplift {perr:.2f} kN ({perr/9.80665*1000:.0f} kgf); per metre of eave wall (rafters at 0.6 m) {perr/0.6:.2f} kN/m")
print("\n== 7. Sod roof poles (Vol6 s3.2.4: sod 150-250 dry, 300+ wet kg/m2, spans under 2.5 m)")
g=9.80665
for sod_kgm2 in (250, 350, 450):
    for Ss in (2.0,):
        for sp in (0.3,0.5):
            q = sod_kgm2*g/1000/cos(th) + Ss                # kPa on horizontal projection (sod on slope)
            w = q*sp
            Lh = 2.5
            Sreq = w*(Lh*1000)**2/(8*Fb); Dreq = (32*Sreq/pi)**(1/3)
            print(f"  sod {sod_kgm2} kg/m2 + snow {Ss} kPa, pole spacing {sp} m, span {Lh} m: load {q:.2f} kPa, w {w:.2f} kN/m, min top dia {Dreq:.0f} mm; with 80% rule {(32*w*((Lh/0.8)*1000)**2/(8*Fb)/pi)**(1/3):.0f} mm")
# ground pressure from the sod roof on the wall already in Ch2

print("\n== 8. Sleeping-loft floor joists 50x200 @400, load 2.0 kPa + 0.5 dead (Vol6 s3.10: up to about 3 m)")
w = 2.5*0.4; S,I = S_rect(50,200), I_rect(50,200)
Lm=L_bend(S,w)/1000; Ld=L_defl(I,w,240)/1000; Lsh=4*Fv*50*200/(3*w)/1000
print(f"  bending {Lm:.2f} m, L/240 {Ld:.2f} m, shear {Lsh:.2f} m; 80% rule {0.8*Lm:.2f} m")
ok(Lm > 3.0, "3 m below bending limit"); ok(0.8*Lm < 3.0, "but 3 m is more than 80% of bending span (marginal)")

print("\n== 9. Re-check of Vol6 s2.2 / 2.3 heat budget")
dT=48.0; RSI=lambda R: R/5.68
walls = 49*dT/RSI(20); ceil = 30*dT/RSI(50); floor = 30*13/2.6; win = 2*dT/0.35; door=1.6*dT/0.5
air = 0.5*72*0.34*dT
tot = walls+ceil+floor+win+door+air
print(f"  walls {walls:.0f}, ceiling {ceil:.0f}, floor {floor:.0f}, windows {win:.0f}, door {door:.0f}, air {air:.0f}, total {tot:.0f} W")
ok(abs(tot-2000) < 15, "total ~2,000 W")
print("  Gross wall area 22 m x 2.4 =", 22*2.4, "less openings 2 + 1.6 =", 22*2.4-3.6, "(original 49)")
print("  air leakage share:", round(100*air/tot), "%")
print("  rho*cp/3600 =", round(1.2*1005/3600,4), "Wh/m3K (original 0.34)")
UA_bare = walls/dT+ceil/dT+win/dT+door/dT+air/dT + floor/13
print(f"  UA with floor at its own dT 13 K: {UA_bare:.1f} W/K ; original quoted 2000/48 = {tot/48:.1f} W/K")
for label, ua in (("original 41.7 W/K", tot/48), ("floor at own dT (50.0 W/K)", UA_bare)):
    kWh = ua*5200*24/1000
    wood = kWh/(4.0*0.6)
    print(f"  {label}: {kWh:.0f} kWh/yr, {wood:.0f} kg dry wood at 4 kWh/kg x 0.6 = {wood/1000:.2f} t")
print("  Saving checks: halve leakage", round(air/2), "W; shutters R-4 on 2 m2", round(win-2*dT/(0.35+4/5.68)), "W; walls R-20->R-30", round(49*dT*(5.68/20-5.68/30)), "W; ceiling R-30->R-50", round(30*dT*(5.68/30-5.68/50)), "W")
print("  Ceiling R-30 -> R-50 vs original 105 W: arithmetic gives", round(30*dT*(5.68/30-5.68/50)), "W")
print("  Window vs wall per area:", round((1/0.35)/(1/3.5),1), "x (original 'about ten times')")
print("\nALL CHECKS PASSED")
