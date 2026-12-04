#!/usr/bin/env python3
"""A05 Ch1E mechanisms: shafts, bearings, belts and lineshaft, sash saw, trip hammer.
Run: python3 review/calc/A05_mechanisms_calc.py   (output saved to A05_mechanisms_calc.out.txt)
Every number quoted in development/A05/A05-ch1-*mechanisms*.md comes from this output.
ASSUMED items are planning guesses, not measurements. SOURCE items were read as excerpts
(Khurmi-type machine-design lecture notes on flat belts, read 2026-12-04) and are secondary."""
import math
g = 9.81
checks = []
def hdr(t): print("\n=== %s ===" % t)
def chk(n, got, want, tol):
    ok = abs(got - want) <= tol; checks.append(ok)
    print("CHECK %-62s got %.4g want %.4g tol %.3g %s" % (n, got, want, tol, "OK" if ok else "FAIL"))

# ---------------------------------------------------------------- 1 shaft rules
hdr("1 Original shaft rules (Vol05 Ch1 s5.4) reproduced")
def d_bend(W, L): return 10 * (W * L) ** (1 / 3)         # mm, W kg, L m
def d_twist(Td): return 5.5 * Td ** (1 / 3)                # mm, Td N m (design = 3 x working)
chk("bending 1000 kg, 1.0 m span -> 100 mm", d_bend(1000, 1.0), 100, 0.1)
chk("bending 1000 kg, 0.5 m span -> about 80 mm", d_bend(1000, 0.5), 80, 1.0)
chk("twist 3 x 830 N m -> about 75 mm", d_twist(3 * 830), 75, 1.0)
Tmax45 = (45 / 5.5) ** 3 / 3
chk("45 mm shaft passes to about 180 N m working", Tmax45, 180, 3)
print("bending rule table (mm): rows W kg, columns span m")
print("  W\\L   " + "  ".join("%5.1f" % L for L in (0.4, 0.6, 0.8, 1.0, 1.5, 2.0)))
for W in (100, 250, 500, 1000, 2000):
    print("  %5d " % W + "  ".join("%5.0f" % d_bend(W, L) for L in (0.4, 0.6, 0.8, 1.0, 1.5, 2.0)))
print("twist rule table (mm): working torque N m -> diameter")
for T in (25, 50, 100, 200, 400, 830, 1500):
    print("  T %5d N m -> %5.1f mm" % (T, d_twist(3 * T)))

hdr("1b Stress the rule actually leaves in the steel (ASSUMED: mild steel yield 250, ultimate 400 MPa)")
Sy, Su = 250.0, 400.0
def sig_bend(W, L, d):      # centre point load on simply supported round bar, MPa
    M = W * g * L / 4.0
    return 32 * M / (math.pi * (d / 1000) ** 3) / 1e6
def tau_tors(T, d): return 16 * T / (math.pi * (d / 1000) ** 3) / 1e6
sb = sig_bend(1000, 1.0, 100)
print("1000 kg, 1.0 m, 100 mm: bending stress %.1f MPa -> yield factor %.1f" % (sb, Sy / sb))
chk("bending stress left by the rule, 1000 kg 1 m 100 mm (MPa)", sb, 25.0, 0.2)
sb2 = sig_bend(1000, 0.5, d_bend(1000, 0.5))
print("1000 kg, 0.5 m, %.1f mm: bending stress %.1f MPa" % (d_bend(1000, 0.5), sb2))
tw = tau_tors(830, 75)
print("830 N m working on 75 mm: shear %.1f MPa; shear yield (0.577 Sy) %.0f MPa -> factor %.1f" % (tw, 0.577 * Sy, 0.577 * Sy / tw))
chk("working shear on 75 mm at 830 N m (MPa)", tw, 10.0, 0.2)
Kt = 2.0; Se = 0.25 * Su       # keyway Kt and endurance (surface, size, reliability) both ASSUMED
print("fatigue (rotating, fully reversed): Se %.0f MPa (0.25 Su, assumed), Kt %.1f -> bending factor %.1f" % (Se, Kt, Se / (sb * Kt)))
cycles = 9 * 60 * 24 * 365 * 20
print("revolutions in 20 years at 9 rpm continuous: %.3g" % cycles)
chk("20 years at 9 rpm (million revs)", cycles / 1e6, 94.6, 0.2)
print("a 45 mm shaft at the same 1000 kg / 1.0 m would see %.0f MPa (yield factor %.1f)" % (sig_bend(1000, 1.0, 45), Sy / sig_bend(1000, 1.0, 45)))
# Wooden axle
hdr("1c Wooden axle (ASSUMED allowable bending 10 MPa for dry ash, about one tenth of modulus of rupture)")
sw = sig_bend(1000, 1.0, 300)
print("300 mm axle, 1000 kg over 1.0 m: bending stress %.2f MPa" % sw)
dreq = (32 * (1000 * g * 1.0 / 4) / (math.pi * 10e6)) ** (1 / 3) * 1000
print("diameter needed for 10 MPa allowable: %.0f mm" % dreq)
print("after 50 mm of rot all round (200 mm sound core): %.2f MPa" % sig_bend(1000, 1.0, 200))
print("torque 2490 N m design on 300 mm: shear %.2f MPa" % tau_tors(2490, 300))
chk("wooden axle needs about 136 mm for 10 MPa", dreq, 136, 2)

hdr("1d Lineshaft: diameter, twist, sag and critical speed (steel, E 200 GPa, G 79 GPa)")
E = 200e9; G = 79e9; rho_s = 7850.0
def lineshaft(P, n, d):
    T = P * 1000 / (2 * math.pi * n / 60)
    return T
print("   P kW   n rpm   T N m   rule d mm   (twist rule on 3 x T)")
for P in (0.25, 0.5, 1.0, 1.5):
    for n in (36, 60, 90, 120):
        T = lineshaft(P, n, 0)
        print("   %4.2f   %4d   %6.1f   %6.1f" % (P, n, T, d_twist(3 * T)))
T05 = lineshaft(0.5, 90, 0)
chk("0.5 kW at 90 rpm torque (N m)", T05, 53.05, 0.1)
d = 40.0; Ia = math.pi * (d / 1000) ** 4 / 64; J = 2 * Ia
twist_deg = T05 / (G * J) * 180 / math.pi
print("40 mm shaft carrying %.1f N m: twist %.3f deg per metre" % (T05, twist_deg))
# belt pull on lineshaft (from section 3)
def sag(Pload, L, d):                      # central load, simply supported
    I = math.pi * (d / 1000) ** 4 / 64
    return Pload * L ** 3 / (48 * E * I)
def crit_rpm(delta): return 30 / math.pi * math.sqrt(g / delta)
Pload = 191 + 30 * g                       # belt pull (section 3) + 30 kg pulley, ASSUMED
for L in (1.0, 1.5, 2.0):
    de = sag(Pload, L, 40)
    print("40 mm shaft, span %.1f m, central load %.0f N: sag %.2f mm (%.2f mm/m), critical speed %.0f rpm = %.1f x 90 rpm" % (L, Pload, de * 1000, de * 1000 / L, crit_rpm(de), crit_rpm(de) / 90))
dU = 40
Iu = math.pi * (dU / 1000) ** 4 / 64
for L in (2.0,):
    wn = (math.pi / L) ** 2 * math.sqrt(E * Iu / (rho_s * math.pi * (dU / 1000) ** 2 / 4))
    print("bare 40 mm shaft, 2 m span: first critical speed %.0f rpm (no pulleys)" % (wn * 60 / (2 * math.pi)))

# ---------------------------------------------------------------- 2 bearings
hdr("2 Bearings: pressure, rubbing speed, friction loss")
chk("750 kg on 100 x 150 mm journal pressure (MPa)", 750 * g / (100 * 150), 0.49, 0.01)
def brg(W, d, L, n, mu):
    p = W * g / (d * L)
    v = math.pi * d / 1000 * n / 60
    return p, v, p * v, mu * W * g * v
print("wheel journal 750 kg, 8.8 rpm (the Ch1B example wheel); friction coefficient ASSUMED")
print("   d mm   L mm   p MPa  v m/s   PV MPa m/s   loss W at mu 0.05 / 0.10 / 0.15")
for d, L in ((60, 90), (80, 120), (100, 150), (100, 100), (150, 225)):
    p, v, pv, f1 = brg(750, d, L, 8.8, 0.05)
    f2 = brg(750, d, L, 8.8, 0.10)[3]; f3 = brg(750, d, L, 8.8, 0.15)[3]
    print("   %4d   %4d   %5.2f  %6.3f  %8.4f     %5.1f / %5.1f / %5.1f %s" % (d, L, p, v, pv, f1, f2, f3, "<-- over 1 MPa" if p > 1.0 else ""))
p, v, pv, f = brg(750, 100, 150, 8.8, 0.10)
tot = 2 * f
print("two journals at mu 0.10: %.1f W of the example wheel's 760 W = %.1f percent" % (tot, tot / 760 * 100))
chk("two 100 mm journals, mu 0.10, loss percent of 760 W", tot / 760 * 100, 8.0, 1.0)
print("lineshaft 40 mm journals: load 245 N each, 60 mm long, 90 rpm")
p, v, pv, f = brg(245 / g, 40, 60, 90, 0.10)
print("  p %.3f MPa, v %.3f m/s, PV %.4f, loss %.2f W each" % (p, v, pv, f))
print("gudgeon on a wood axle: 80 mm iron journal 120 mm long, 750 kg: p %.2f MPa" % (750 * g / (80 * 120)))

# ---------------------------------------------------------------- 3 belts
hdr("3 Flat leather belts (SOURCE excerpt: allowable stress 1.75 MPa about 15 y life, 2.8 MPa reasonable; density 1000;")
print("  mu oak-tanned on cast iron dry 0.25, wet 0.20, greasy 0.15; on wood 0.30; raw-hide lace joint 60-70 %, metal hooks 35-40 %,")
print("  cemented in shop 80-90 %; standard thickness 5 mm for widths 35-63, 6.5 mm for 50-140; centre distance >= 3.5 x big pulley)")
RHO = 1000.0
def wrap(D, d, C): return math.pi - 2 * math.asin((D - d) / (2 * C))
def blen(D, d, C): return 2 * C + math.pi * (D + d) / 2 + (D - d) ** 2 / (4 * C)
def Tcent(b, t, v): return RHO * (b * t * 1e-6) * v * v           # N, b and t in mm
def Te_max(b, t, v, mu, th, sigma=1.75, eta=0.65):
    T1 = sigma * eta * b * t - Tcent(b, t, v)                   # N (MPa x mm2)
    return T1 * (1 - math.exp(-mu * th)), T1
# pulley example of the original
D, dd, C = 0.600, 0.180, 1.800
th = wrap(D, dd, C)
print("original example: 600 mm and 180 mm pulleys, centre distance 3 x 600 = 1800 mm")
print("  wrap on small pulley %.1f deg, belt length %.0f mm" % (math.degrees(th), blen(D * 1000, dd * 1000, C * 1000)))
chk("wrap angle (deg)", math.degrees(th), 166.6, 0.2)
chk("belt length (mm)", blen(600, 180, 1800), 4849.7, 0.5)
th35 = wrap(D, dd, 3.5 * D)
print("  at the 3.5 x 600 = 2100 mm of the source: wrap %.1f deg, length %.0f mm" % (math.degrees(th35), blen(600, 180, 2100)))
v_ex = math.pi * D * 90 / 60
print("  belt speed of the original example (lineshaft 90 rpm, 600 mm pulley): %.2f m/s" % v_ex)
chk("belt speed of original example (m/s)", v_ex, 2.83, 0.01)
chk("grindstone side speed 180 mm at 300 rpm (m/s)", math.pi * 0.18 * 300 / 60, 2.83, 0.01)
chk("ratio 600/180", 600 / 180, 3.33, 0.01)
print("what 600 mm pulley rpm gives 5, 7.5, 10 m/s: %s" % ", ".join("%.0f rpm" % (v * 60 / (math.pi * D)) for v in (5, 7.5, 10)))
print("pulley diameter at 90 rpm for 5, 7.5, 10 m/s: %s" % ", ".join("%.2f m" % (v * 60 / (math.pi * 90)) for v in (5, 7.5, 10)))

print("\ncapacity table: kW through a leather belt, strength 1.75 MPa x joint 0.65, belt speed v, wrap %.0f deg" % math.degrees(th))
for v in (2.83, 5.0, 7.5, 10.0):
    print(" belt speed %.2f m/s" % v)
    print("   width mm  thick  mu 0.25 dry   mu 0.20 wet   mu 0.15 greasy   (kW)")
    for b, t in ((50, 5.0), (63, 5.0), (75, 6.5), (100, 6.5), (140, 6.5), (180, 8.0)):
        row = []
        for mu in (0.25, 0.20, 0.15):
            te, T1 = Te_max(b, t, v, mu, th)
            row.append(te * v / 1000)
        print("   %5d   %5.1f   %8.2f      %8.2f      %8.2f" % (b, t, row[0], row[1], row[2]))
te, T1 = Te_max(50, 5.0, 7.5, 0.25, th)
print("50 x 5 belt at 7.5 m/s: T1 limit %.0f N, effective pull %.0f N, %.2f kW" % (T1, te, te * 7.5 / 1000))
# worked example: 0.5 kW
P = 500.0
for v in (7.5, 2.83):
    Te = P / v
    for mu, thd, lab in ((0.25, th, "dry, 166 deg"), (0.20, th, "wet, 166 deg"), (0.15, th, "greasy, 166 deg"), (0.15, math.radians(120), "greasy, 120 deg")):
        r = math.exp(mu * thd)
        T1 = Te * r / (r - 1); T2 = T1 - Te
        bmin = (T1 + Tcent(1, 1, v) * 0) / (1.75 * 0.65 * 5.0)
        # include centrifugal via iteration on b
        b = 20.0
        for _ in range(50):
            b = (T1 + Tcent(b, 5.0, v)) / (1.75 * 0.65 * 5.0)
        print("0.5 kW at %.2f m/s %-16s Te %.0f N T1 %.0f N T2 %.0f N shaft pull %.0f N -> min width (5 mm, 1.75 MPa, 0.65 joint) %.0f mm" % (v, lab, Te, T1, T2, T1 + T2, b))
Te = 500 / 7.5; r = math.exp(0.25 * th)
chk("0.5 kW at 7.5 m/s effective pull (N)", Te, 66.7, 0.1)
chk("T1 for 0.5 kW, 7.5 m/s, mu 0.25, 166 deg (N)", Te * r / (r - 1), 129.0, 1.5)
print("slack-side spacing: 120 deg wrap only (original minimum) at mu 0.25: capacity factor %.3f vs %.3f at 166 deg" % (1 - math.exp(-0.25 * math.radians(120)), 1 - math.exp(-0.25 * th)))
print("a belt speed of 2.26 m/s (1.2 m pulley at 36 rpm): 0.5 kW needs Te %.0f N" % (500 / 2.26))
print("belt tension share: static (initial) tension is about (T1+T2)/2 = %.0f N for the 7.5 m/s dry case" % ((Te * r / (r - 1) + Te / (r - 1)) / 2))
print("load a belt puts on a bearing is about T1+T2; slipping with a dry belt at 166 deg occurs when Te/T1 > %.3f" % (1 - math.exp(-0.25 * th)))
print("belt-joint efficiency: raw-hide laced 0.65 vs metal hooks 0.375 vs shop-cemented 0.85: capacity ratio %.2f : %.2f : %.2f" % (0.65 / 0.65, 0.375 / 0.65, 0.85 / 0.65))
print("flat belt drive crown: 1-2 percent of width: 50 mm belt = %.1f-%.1f mm, 100 mm belt = %.1f-%.1f mm" % (0.5, 1.0, 1.0, 2.0))

# ---------------------------------------------------------------- 4 sash saw
hdr("4 Sash saw (ASSUMED: kerf 4 mm, cutting energy 10/30/60 MJ per m3 of kerf wood, crank/guide efficiency 0.7, idle drag 100 W)")
S = 0.5
def saw_power(h_mm, feed_mm, spm, esp, kerf=4.0, eta=0.7, idle=100.0, S_=S):
    vol = kerf * h_mm * feed_mm * 1e-9 * spm / 60.0                     # m3 per s
    return idle * spm / 90.0 + vol * esp * 1e6 / eta
print("   log height mm  feed mm/stroke  spm   P at 10 / 30 / 60 MJ/m3 (W)    cut speed mm/min   min per 4 m cut")
for h in (200, 300, 400):
    for f in (1, 2, 3, 5):
        spm = 90
        print("   %5d        %4.1f          %3d   %6.0f / %6.0f / %6.0f        %6.0f             %5.1f" % (h, f, spm, saw_power(h, f, spm, 10), saw_power(h, f, spm, 30), saw_power(h, f, spm, 60), f * spm, 4000 / (f * spm)))
avail = 760 * 0.85
print("shaft power available from the 760 W example wheel after 15 percent drivetrain loss: %.0f W" % avail)
for esp in (10, 30, 60):
    fmax = 0
    for f10 in range(1, 200):
        f = f10 / 10
        if saw_power(300, f, 90, esp) <= avail: fmax = f
    print("  300 mm log, 90 spm, %d MJ/m3: largest feed that fits %.1f mm/stroke" % (esp, fmax))
chk("300 mm, 3 mm/stroke, 90 spm, 30 MJ/m3 power (W)", saw_power(300, 3, 90, 30), 100 + 4 * 300 * 3 * 1e-9 * 1.5 * 30e6 / 0.7, 0.5)
chk("heavy cut 400 mm, 5 mm, 100 spm, 30 MJ/m3 (W): low end of original 0.7-1.5 kW", saw_power(400, 5, 100, 30), 700, 40)
print("crank radius %.2f m; mean blade speed at 60/90/120 spm: %.2f / %.2f / %.2f m/s; peak (crank) speed at 90 spm %.2f m/s" % (S / 2, 2 * S * 60 / 60, 2 * S * 90 / 60, 2 * S * 120 / 60, S / 2 * 2 * math.pi * 90 / 60))
for spm in (60, 90, 120):
    w = 2 * math.pi * spm / 60
    a = S / 2 * w * w
    print("  %3d spm: frame 30 kg peak inertia force %.0f N (%.1f x weight), crank pin load; ratio from 9 rpm wheel %.1f : 1" % (spm, 30 * a, 30 * a / (30 * g), spm / 9))
chk("frame inertia at 90 spm, 30 kg (N)", 30 * 0.25 * (2 * math.pi * 1.5) ** 2, 666, 3)
print("two-stage ratio to 90 rpm from 8.8 rpm wheel: %.2f; 4:1 gear stage gives %.1f rpm, then belt step-up %.2f : 1" % (90 / 8.8, 8.8 * 4, 90 / (8.8 * 4)))

# ---------------------------------------------------------------- 5 trip hammer
hdr("5 Trip hammer (original: 20-40 kg, fall 0.3-0.4 m, 72 blows/min, 70-140 J, 80-170 W)")
print("   mass kg  fall m   E per blow J   power at 72/min W   impact speed m/s   fall time s")
for m_ in (20, 30, 40):
    for h in (0.30, 0.35, 0.40):
        E_ = m_ * g * h
        print("   %4d     %4.2f     %7.1f        %7.1f             %5.2f             %5.3f" % (m_, h, E_, E_ * 72 / 60, math.sqrt(2 * g * h), math.sqrt(2 * h / g)))
chk("30 kg x 0.35 m lift energy (J)", 30 * g * 0.35, 103, 0.5)
chk("blows per minute 9 rpm x 8 cams", 9 * 8, 72, 0.001)
chk("power at 72 bpm 30 kg 0.35 m (W)", 30 * g * 0.35 * 72 / 60, 123.6, 0.5)
print("lowest and highest of the original ranges: %.0f J / %.0f W and %.0f J / %.0f W (original says 70-140 J, 80-170 W)" % (20 * g * 0.30, 20 * g * 0.30 * 1.2, 40 * g * 0.40, 40 * g * 0.40 * 1.2))
b, a, hh = 1.5, 0.5, 0.35
tail = hh * a / b
Fs = 30 * g * b / a
print("helve: head at b = %.2f m, cam contact at a = %.2f m from the pivot, head lift %.2f m -> tail travel %.0f mm" % (b, a, hh, tail * 1000))
print("  head lift angle %.1f deg; static cam force to start lifting (helve weight ignored) %.0f N" % (math.degrees(math.asin(hh / b)), Fs))
chk("tail travel (mm)", tail * 1000, 116.7, 0.5)
chk("static cam force 30 kg, b/a 3 (N)", Fs, 883, 2)
rc = 0.40
print("  cam contact radius %.2f m: peak shaft torque while lifting about %.0f N m; mean torque for 124 W / 0.5 efficiency at 9 rpm: %.0f N m" % (rc, Fs * rc, 124 / 0.5 / (9 * 2 * math.pi / 60)))
chk("peak shaft torque in lift (N m)", Fs * rc, 353, 1.5)
print("timing at %d rpm with %d cams: period %.3f s" % (9, 8, 60 / (9 * 8)))
period = 60 / (9 * 8)
tfall = math.sqrt(2 * 0.35 / g)
print("  free fall %.3f s; spare = period - fall - lift time. Lift arc by cam:" % tfall)
for alpha in (15, 20, 25, 30, 35):
    tl = alpha / 360 * 60 / 9
    print("    lift arc %2d deg -> lift %.3f s, spare %+.3f s %s" % (alpha, tl, period - tfall - tl, "OK" if period - tfall - tl > 0.05 else "TOO TIGHT"))
chk("period 8 cams at 9 rpm (s)", period, 0.833, 0.001)
chk("free fall time 0.35 m (s)", tfall, 0.267, 0.001)
print("cams for 6, 8, 10, 12 on 9 rpm: blows/min %s; period %s s" % ("/".join(str(9 * c) for c in (6, 8, 10, 12)), "/".join("%.2f" % (60 / (9 * c)) for c in (6, 8, 10, 12))))
print("tail travel needed for 117 mm over 25 deg arc at 0.40 m radius: arc length %.0f mm (chord) - cam rise %.0f mm needs a gentle spiral, slope %.2f" % (math.radians(25) * 0.40 * 1000, 117, 117 / (math.radians(25) * 0.40 * 1000)))

hdr("6 Substitutes (ASSUMED values marked): wooden lineshaft and canvas belt")
Td = 3 * T05
for tau in (0.7, 1.0, 1.5):
    dw = (16 * Td / (math.pi * tau * 1e6)) ** (1 / 3) * 1000
    print("wooden lineshaft, 0.5 kW at 90 rpm, design torque %.0f N m, allowable shear %.1f MPa (ASSUMED): d = %.0f mm" % (Td, tau, dw))
chk("wooden lineshaft at 1.0 MPa (mm)", (16 * Td / (math.pi * 1.0e6)) ** (1 / 3) * 1000, 93, 1.5)
Ew = 10e9
dwood = 0.10; Iw = math.pi * dwood ** 4 / 64
for L in (1.0, 1.5):
    print("100 mm wooden shaft (E 10 GPa assumed), span %.1f m, central load 485 N: sag %.2f mm (%.2f mm/m)" % (L, 485 * L ** 3 / (48 * Ew * Iw) * 1000, 485 * L ** 3 / (48 * Ew * Iw) * 1000 / L))
f_oak = 1 - math.exp(-0.25 * th); f_can = 1 - math.exp(-0.20 * th)
print("canvas-stitched belt dry on iron mu 0.20 vs oak leather 0.25: friction-limited capacity ratio %.2f (strength not rescaled; canvas strength not read)" % (f_can / f_oak))
chk("canvas / leather friction capacity ratio", f_can / f_oak, 0.85, 0.01)
print("wood pulley raises mu to 0.30 (source): capacity factor %.3f vs %.3f on iron (ratio %.2f)" % (1 - math.exp(-0.30 * th), f_oak, (1 - math.exp(-0.30 * th)) / f_oak))

print("\nSUMMARY: %d checks, %d fail" % (len(checks), checks.count(False)))
