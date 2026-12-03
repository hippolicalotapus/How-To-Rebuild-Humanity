#!/usr/bin/env python3
"""A06 Ch5 supplement: roads, culverts, log stringer bridges, stone arch thrust, ice, reaction ferry.
Stdlib only. Every assertion must pass. Strengths, coefficients and soil values are ASSUMED unless marked."""
import math
G = 9.81
def sec(t): print("\n=== %s ===" % t)

# --- 1 grade and crown -------------------------------------------------
sec("1 Grade board and crown")
for g in (5, 8, 10, 12, 15):
    print("grade %2d%%: rise over 3 m board = %5.1f cm; over 100 m = %d m" % (g, 3*g, g))
assert abs(3.0*0.05 - 0.15) < 1e-9          # original 5% = 15 cm over 3 m
for half in (2.0, 3.0):
    print("half-width %.1f m crown rise at 3,4,5%%: %s cm" % (half, [round(half*p*100,1) for p in (.03,.04,.05)]))
# original: 4 m road centre 8-10 cm higher: needs 4-5 %, 3 % gives only 6 cm
assert round(2.0*0.03*100) == 6 and round(2.0*0.05*100) == 10
# spring grade check: wagon rolling resistance vs grade (assumed)
print("pull per tonne gross at grade g (rolling c=0.04 gravel, 0.10 soft earth, assumed): kN")
for g in (0.05, 0.08, 0.10, 0.15):
    for c in (0.04, 0.10):
        print("  grade %.2f c %.2f: %.2f kN/t" % (g, c, G*(c+g)))

# --- 2 culvert capacity (Manning, full-flow, inlet control not checked) ---
sec("2 Culvert capacity and flood-mark rule")
def manning_Q(A, P, S, n): return (1.0/n)*A*(A/P)**(2/3)*math.sqrt(S)
for n_name, n in (("planed/unplaned wood 0.013", 0.013), ("rubble masonry 0.022", 0.022)):
    for S in (0.02, 0.04):
        A = 0.45*0.45; P = 4*0.45
        Q = manning_Q(A, P, S, n)
        print("45x45 box, %s, S=%.0f%%: Q=%.0f L/s, V=%.2f m/s" % (n_name, S*100, Q*1000, Q/A))
Qmin = manning_Q(0.45*0.45, 1.8, 0.02, 0.022)
# flood-mark rule: natural channel
w, d, S, n = 1.2, 0.40, 0.01, 0.035
A = w*d; P = w+2*d
Qc = manning_Q(A, P, S, n)
print("creek flood mark %.1f x %.2f m, S=1%%, n=0.035: Q=%.2f m3/s, V=%.2f m/s" % (w, d, Qc, Qc/A))
Aneed = 1.33*A
print("culvert opening area by '+ a third' rule: %.3f m2 (original); by Addendum C 1.3x: %.3f m2" % (Aneed, 1.3*A))
# square box of area Aneed, side b, S 3%, n 0.022, full flow
b = math.sqrt(Aneed); Qb = manning_Q(b*b, 4*b, 0.03, 0.022)
print("square box side %.2f m full flow at 3%%, n 0.022: %.2f m3/s (creek flood %.2f m3/s)" % (b, Qb, Qc))
# Full-flow culvert at 3% steeper than channel carries more than channel => ok on capacity; inlet control still limits
# inlet (orifice) check, head H over centre of opening
def orifice(A, H, Cd=0.6): return Cd*A*math.sqrt(2*G*H)
for H in (0.3, 0.6, 0.9):
    print("45x45 inlet orifice, head %.1f m above centre, Cd 0.6 (assumed): %.0f L/s" % (H, orifice(0.2025, H)*1000))
# rational method capacity
def rational_Q(C, i_mm_h, A_ha): return C*i_mm_h*A_ha/360.0   # m3/s
print("Rational Q=C*i*A/360 (i mm/h, A ha). Catchment area a 45x45 stone box (Q=%.0f L/s at 2%%) can serve:" % (Qmin*1000))
for C, i in ((0.3, 50), (0.5, 50), (0.5, 100)):
    Aha = Qmin*360/(C*i)
    print("  C=%.1f i=%d mm/h: %.1f ha (%.2f km2)" % (C, i, Aha, Aha/100))
assert Qmin > 0.1
# frost-heave / cover: slab and pole checks
sec("3 Culvert cover: stone cap slab and pole cover")
wheel = 10.0     # kN incl. impact (original B.1 basis)
fill = 0.30; gam_fill = 18.0
patch_w, patch_l = 0.20, 0.25
spread_w = patch_w + 2*fill*1.0; spread_l = patch_l + 2*fill*1.0   # 1:1 spread (assumed)
p_wheel = wheel/(spread_w*spread_l)
Lspan = 0.60; t = 0.12; gam_stone = 26.0
w_tot = p_wheel + fill*gam_fill + t*gam_stone     # kPa on 1 m strip
M = w_tot*Lspan**2/8; S = 1.0*t**2/6
sigma = M/S/1000.0
print("slab %.2f m span x %.2f m thick, 0.30 m fill: wheel %.1f kPa + fill %.1f + self %.1f = %.1f kPa; bending stress %.2f MPa" % (Lspan, t, p_wheel, fill*gam_fill, t*gam_stone, w_tot, sigma))
# stone tensile (flexural) assumed 3 MPa for sound slab, factor
print("factor vs assumed flexural strength 3 MPa (cracked, flawed): %.1f" % (3.0/sigma))
assert sigma < 1.0
# slab at 0.80 m span, 0.10 thick (loose reading of original)
for L2, t2 in ((0.60, 0.10), (0.80, 0.10), (0.80, 0.15), (1.00, 0.15)):
    w2 = p_wheel + fill*gam_fill + t2*gam_stone
    s2 = (w2*L2**2/8)/(t2**2/6)/1000
    print("  slab span %.2f t %.2f: %.2f MPa" % (L2, t2, s2))
# pole cover: 20 cm round poles laid across a 0.60 m gap, wheel on one pole
D = 0.20; Sp = math.pi*D**3/32
Mp = wheel*Lspan/4 + (fill*gam_fill*D + math.pi*D*D/4*7.0)*Lspan**2/8
print("20 cm pole across 0.60 m gap, whole wheel on one pole: %.2f MPa (planning Fb 5 MPa)" % (Mp/Sp/1000))
assert Mp/Sp/1000 < 5.0

# --- 4 log stringer bridge --------------------------------------------
sec("4 Log stringer bridge")
Fb_orig = 4.5; E = 8000.0; P = 10000.0  # N
def round_S(d): return math.pi*d**3/32
def round_I(d): return math.pi*d**4/64
def bend_wheel(L, d): return (P*L*1000/4)/round_S(d)
# original worked example reproduction
s30 = bend_wheel(4.0, 300)
d30 = P*(4000**3)/(48*E*round_I(300))
print("original 4 m, 30 cm: stress %.2f MPa (orig 3.8), deflection %.1f mm (orig ~4), S=%.0f" % (s30, d30, round_S(300)))
assert abs(s30-3.8) < 0.1 and abs(d30-4.0) < 0.5
s25 = bend_wheel(4.0, 250); print("25 cm: %.2f MPa (orig 6.5)" % s25); assert abs(s25-6.5) < 0.1
print("Addendum B.1 round-log table re-run (wheel only, no dead load, 1 stringer takes whole wheel):")
for L, dcm in ((2,23),(3,26),(4,29),(5,31),(6,33)):
    s = bend_wheel(L, dcm*10)
    print("  L=%d m D=%d cm: %.2f MPa  %s" % (L, dcm, s, "OK<=4.5" if s <= 4.5 else "OVER"))
    assert s <= 4.5
print("Hewn square table re-run:")
for L, a in ((2,19),(3,22),(4,24),(5,26),(6,28)):
    S_ = (a*10)**3/6; s = (P*L*1000/4)/S_; dl = P*(L*1000)**3/(48*E*(a*10)**4/12)
    print("  L=%d side %d cm: %.2f MPa  defl %.1f mm (orig %s)" % (L, a, s, dl, {2:2,3:4,4:6,5:9,6:12}[L]))
# dead load (original omits)
gam_wood = 7.0   # kN/m3 green spruce assumed
def dead_line(d_m, spacing, deck_t):
    return (math.pi*d_m**2/4*gam_wood) + deck_t*spacing*gam_wood + 0.10*spacing*gam_wood*0   # kN/m
print("Dead load added (stringer self + 2 plank layers total thickness t, spacing 0.70 m), green spruce 7 kN/m3 (assumed):")
res = {}
for L, dcm in ((2,23),(3,26),(4,29),(5,31),(6,33),(4,30)):
    d = dcm/100.0
    for tdeck in (0.10, 0.20):
        wd = dead_line(d, 0.70, tdeck)       # kN/m
        Md = wd*L**2/8*1e6                    # N.mm
        sd = Md/round_S(d*1000)
        tot = bend_wheel(L, dcm*10) + sd
        res[(L,dcm,tdeck)] = tot
        print("  L=%d D=%d deck %.0f cm: dead %.2f kN/m -> +%.2f MPa, total %.2f MPa" % (L, dcm, tdeck*100, wd, sd, tot))
assert res[(4,30,0.20)] > 4.5            # finding: 30 cm at 4 m with a 2-layer deck exceeds 4.5 MPa if one stringer takes whole wheel
print("FINDING: 30 cm at 4 m, two-layer 20 cm deck: %.2f MPa total > 4.5 design target (wheel alone 3.77)" % res[(4,30,0.20)])
# required diameter including dead load, single-stringer worst case, target 4.5, two-layer deck 0.20 and one layer 0.10
def need_D(L, tdeck, target):
    for dcm in range(15, 80):
        d = dcm/100.0
        tot = bend_wheel(L, dcm*10) + (dead_line(d, 0.70, tdeck)*L**2/8*1e6)/round_S(d*1000)
        if tot <= target: return dcm
print("Required round D (cm), no load sharing, dead load included, target 4.5 MPa:")
for L in (2,3,4,5,6):
    print("  L=%d: deck 10 cm -> %d cm ; deck 20 cm -> %d cm" % (L, need_D(L,0.10,4.5), need_D(L,0.20,4.5)))
print("Same at Ch1 planning Fb 5.0 MPa, deck 20 cm:", [need_D(L,0.20,5.0) for L in (2,3,4,5,6)])
# load sharing: wheel shared so the worst stringer takes fraction f (assumed 0.6) of the wheel
f = 0.6
print("with sharing factor f=0.6 (assumed, not verified): 4 m 30 cm deck 20: %.2f MPa" % (f*bend_wheel(4,300) + (dead_line(.30,.70,.20)*16/8*1e6)/round_S(300)))
# shear and end notch
V = P + dead_line(.30,.70,.20)*4/2*1000   # N, wheel at the support
A_ = math.pi*300**2/4
tau = 4*V/(3*A_)
print("shear 30 cm, wheel at support, V=%.1f kN: tau=%.2f MPa (Fv assumed 0.5 -> margin %.1f); original 0.19 is for V=P/2" % (V/1000, tau, 0.5/tau))
assert tau < 0.5
print("original 0.19 MPa reproduced:", round(4*10000/(3*70686), 2)); assert round(4*10000/(3*70686),2) == 0.19
# bearing
for width in (80, 100, 150):
    area = width*500
    print("bearing: V=%.1f kN on %d x 500 mm seat: %.2f MPa (assumed cross-grain 1.5)" % (V/1000, width, V/area))
# deck plank
sec("5 Deck plank (Addendum B.2) re-run")
for th, sp, wid in ((100,700,250),(100,900,250),(120,900,250)):
    M_ = P*sp/4; S_ = wid*th**2/6; s = M_/S_
    tau_ = 1.5*(P/2)/(wid*th)
    print("plank %d mm, span %d mm, width %d: bending %.2f MPa, shear %.2f MPa, rule thickness>=span/7: need %.1f mm" % (th, sp, wid, s, tau_, sp/7))
assert abs((P*700/4)/(250*100**2/6) - 4.2) < 0.05
# --- 6 stone arch thrust ----------------------------------------------
sec("6 Stone arch: order-of-magnitude thrust and abutment")
span = 3.0; rise = span/2; ring = max(0.30, span/10)
gam_s = 22.0; gam_f = 19.0
w_ring = ring*gam_s; w_fill = 0.6*gam_f + 0.30*gam_f*0 ; w_surf = 0.30*gam_f
wline = w_ring + w_fill + w_surf     # kN/m2 avg over span, per metre length (crude)
Wtot = wline*span
H = wline*span**2/(8*rise)
print("span %.1f m rise %.2f m ring %.2f m: avg load %.1f kPa, total %.1f kN/m, crown thrust H=%.1f kN/m (uniform load, parabolic-line approx)" % (span, rise, ring, wline, Wtot, H))
Vab = Wtot/2
for wab, hab in ((1.0,1.5),(1.2,1.5),(1.5,1.5)):
    Wab = wab*hab*gam_s
    N = Vab + Wab; mu = 0.5
    slide = mu*N/H
    # overturning about toe: thrust acts at springing height ~hab/2 (assumed), vertical at wab/2 from toe plus arch reaction at wab (outer face approx 0.75 wab)
    Mr = Wab*wab/2 + Vab*(wab - 0.15)
    Mo = H*hab
    print("  abutment %.1f wide x %.1f high: sliding factor %.2f, overturning factor %.2f" % (wab, hab, slide, Mr/Mo))
# live load: 10 kN wheel over crown adds as a point; crude: wheel spread through 0.9 m (fill+ring) -> 10/(0.2+2*0.9)
dist = 0.2+2*0.9*1.0
extra = wheel/(dist*(0.25+2*0.9))      # kPa extra over loaded patch
print("wheel adds about %.1f kPa over a %.1f m patch, versus %.1f kPa dead load (point-load/line-of-thrust check NOT done)" % (extra, dist, wline))
# --- 7 ice ------------------------------------------------------------
sec("7 Ice bearing (Gold, P = A h^2, P kg, h cm); A=4 NWT routine, 5,6 enhanced (Norex guide, fetched 2026-12-03)")
for h in (10, 15, 20, 25, 30, 40):
    print("h=%2d cm: A=4 -> %5d kg ; A=5 -> %5d kg ; white ice (half thickness) A=4 -> %5d kg" % (h, 4*h*h, 5*h*h, 4*(h/2)**2))
# loads
loads = {"person 80 kg + 20 kg pack": 100, "horse + light sleigh + driver": 600+250+80, "loaded team sled (2 horses 1,300 + sled 300 + load 1,500 + driver 80)": 1300+300+1500+80}
for k, m in loads.items():
    hreq = math.sqrt(m/4.0)
    print("%-72s %5d kg -> clear ice >= %.1f cm (A=4)" % (k, m, hreq))
assert math.sqrt(100/4) < 15 and math.sqrt(930/4) < 25 and math.sqrt(3180/4) < 40
print("Original thresholds 15/25-30/40 cm all exceed the A=4 requirement; margin at 40 cm: %.1f" % (4*40*40/3180))
# --- 8 reaction ferry -------------------------------------------------
sec("8 Reaction ferry: hull force, cable tension, rope size, deadman")
rho = 1000.0
A_side = 10.0*0.40
for CN in (0.3, 0.6, 1.0):
    for v in (1.0, 1.5, 2.0):
        F = 0.5*rho*v*v*A_side*CN
        print("CN %.1f v %.1f m/s: hull force %.1f kN" % (CN, v, F/1000))
Lc = 100.0
print("Cable midspan tension T = F L / (4 d), d = lateral deflection (small-angle). Span %.0f m:" % Lc)
tab = {}
for ratio in (15, 20):
    d = Lc/ratio
    for v in (1.0, 1.5, 2.0):
        F = 0.5*rho*v*v*A_side*0.6
        T = F*Lc/(4*d)
        tab[(ratio, v)] = T
        brk = 5*T
        for k, name in ((0.04, "new manila-type k=0.04 kN/mm2"), (0.02, "hand-made/aged fibre k=0.02")):
            Dm = math.sqrt(brk/1000/k)
            print("  sag 1/%d v %.1f: F %.1f kN, T %.1f kN, break load SF5 %.0f kN -> rope dia %.0f mm (%s)" % (ratio, v, F/1000, T/1000, brk/1000, Dm, name))
# deadman
phi = 30; Kp = math.tan(math.radians(45+phi/2))**2
gam = 18.0
for ztop, zbot, wdm in ((1.7, 2.0, 2.0), (1.5, 2.0, 2.0)):
    Fp = 0.5*gam*Kp*(zbot**2-ztop**2)*wdm
    print("deadman log top %.1f m bottom %.1f m, length %.1f m: passive resistance %.0f kN (phi 30, Kp %.1f, dry); half for saturated = %.0f kN" % (ztop, zbot, wdm, Fp, Kp, Fp/2))
T_design = tab[(20, 1.5)]/1000
print("T at 1.5 m/s, sag 1/20: %.1f kN; deadman factor (saturated half value): %.1f" % (T_design, (0.5*0.5*gam*Kp*(2.0**2-1.7**2)*2.0)/T_design))
print("\nALL CHECKS PASSED")
