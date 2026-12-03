"""A03 Ch1 wound-care chapter arithmetic.
Run: python3 review/calc/A03_wound_care_calc.py > review/calc/A03_wound_care_calc.out.txt
Every number quoted in development/A03/A03-ch1-20261204*-wound-care-*.md comes from here.
Standard library only (plus matplotlib for the two figures when --figs is given).
"""
import math, sys

fails = 0
def chk(name, got, want, tol):
    global fails
    ok = abs(got - want) <= tol
    if not ok:
        fails += 1
    print("  CHECK %-58s got %.4f want %.4f tol %.4f %s" % (name, got, want, tol, "ok" if ok else "FAIL"))

PSI = 6.894757      # kPa per psi
G = 9.80665
RHO = 1000.0        # kg/m3, water

print("=== 1. Irrigation volume per wound (source range 50-100 mL/cm, min 250-500 mL, >=1000 mL if contaminated) ===")
print("length_cm | clean low(50/cm) | clean high(100/cm) | with 250 mL floor | contaminated (>=1000 mL)")
for L in (1, 2, 5, 10, 20):
    lo, hi = 50 * L, 100 * L
    print("  %2d      | %6d mL        | %6d mL          | %6d-%6d mL    | %6d mL" % (L, lo, hi, max(250, lo), max(500, hi), max(1000, hi)))
chk("5 cm clean high = 500 mL", 100 * 5, 500, 0)

print("\nTime to irrigate at a hand rate (assumed 10 mL/s with a 60 mL syringe refilling; 60 mL per 6 s)")
for V in (250, 500, 1000, 3000, 5000):
    fills = math.ceil(V / 60)
    print("  %5d mL: %3d syringe fills of 60 mL, about %.1f min at 10 mL/s" % (V, fills, V / 10 / 60))

print("\n=== 2. Syringe pressure P = F / A (static, upper bound of the jet pressure) ===")
print("Barrel inner diameters are ASSUMED typical values; measure your own barrel with a ruler.")
barrels = [("10 mL", 14.5), ("20 mL", 19.1), ("35 mL", 23.5), ("60 mL", 26.7)]
forces = (5, 10, 20, 30)
print("barrel(ID mm) area cm2 | " + " | ".join("F=%2d N" % f for f in forces) + "  (psi)")
for n, d in barrels:
    A = math.pi * (d / 1000) ** 2 / 4
    row = " | ".join("%5.1f psi" % (f / A / 1000 / PSI) for f in forces)
    print("  %-6s %4.1f mm  %5.2f    | %s" % (n, d, A * 1e4, row))
A60 = math.pi * 0.0267 ** 2 / 4
chk("60 mL @ 10 N, kPa", 10 / A60 / 1000, 17.86, 0.05)
print("  Force needed for 5 psi and 8 psi on each barrel (N): F = P*A")
for n, d in barrels:
    A = math.pi * (d / 1000) ** 2 / 4
    print("  %-6s 5 psi: %5.1f N   8 psi: %5.1f N" % (n, 5 * PSI * 1000 * A, 8 * PSI * 1000 * A))
print("  Rule: a SMALL barrel gives more pressure for the same thumb force; a LARGE barrel gives more volume per stroke.")

print("\n=== 3. Jet range test: pressure inferred from where the stream lands ===")
print("Orifice at height h above a flat floor, horizontal jet. Ideal (Torricelli): v = sqrt(2P/rho); range x = v*sqrt(2h/g) = sqrt(4 h P/(rho g)).")
print("Inverse: P = rho*g*x^2/(4h). Real jets lose speed (velocity coefficient < 1), so the inferred P is a LOWER BOUND.")
h = 1.0
print("h = 1.00 m: range x (m) for pressure:")
for psi in (1, 2, 3, 5, 8, 10, 15):
    P = psi * PSI * 1000
    x = math.sqrt(4 * h * P / (RHO * G))
    print("  %2d psi (%.1f kPa): x = %.2f m" % (psi, psi * PSI, x))
chk("5 psi range at h=1 m", math.sqrt(4 * 1.0 * 5 * PSI * 1000 / (RHO * G)), 3.75, 0.01)
chk("8 psi range at h=1 m", math.sqrt(4 * 1.0 * 8 * PSI * 1000 / (RHO * G)), 4.74, 0.01)
x_test = 1.5
print("  Example: stream lands 1.50 m away from a hole 1.00 m high: P >= %.2f kPa = %.2f psi (too weak for irrigation)" % (RHO * G * x_test ** 2 / (4 * h) / 1000, RHO * G * x_test ** 2 / (4 * h) / 1000 / PSI))
print("  Range at h = 0.5 m (hole at table-edge height) for pressure:")
for psi in (5, 8):
    P = psi * PSI * 1000
    print("   %d psi: x = %.2f m" % (psi, math.sqrt(4 * 0.5 * P / (RHO * G))))

print("\n=== 4. Squeeze-bottle orifice flow: Q = Cd * A * sqrt(2 dP / rho), Cd = 0.6 ASSUMED ===")
Cd = 0.6
print("hole dia | dP=2 psi | dP=5 psi | dP=8 psi (mL/s per hole) ; time for 500 mL with ONE hole at 5 psi")
for dmm in (1.0, 1.5, 2.0, 3.0):
    A = math.pi * (dmm / 1000) ** 2 / 4
    qs = []
    for psi in (2, 5, 8):
        dP = psi * PSI * 1000
        qs.append(Cd * A * math.sqrt(2 * dP / RHO) * 1e6)
    t500 = 500 / qs[1]
    print("  %.1f mm  | %6.1f   | %6.1f   | %6.1f   ; 500 mL in %.0f s" % (dmm, qs[0], qs[1], qs[2], t500))
A15 = math.pi * 0.0015 ** 2 / 4
chk("1.5 mm hole at 5 psi, mL/s", Cd * A15 * math.sqrt(2 * 5 * PSI * 1000 / RHO) * 1e6, 8.83, 0.05)
print("  Meaning: a 1.5 mm hole at 5 psi gives about 8.8 mL/s, so 1 L takes about %.1f min of steady squeezing; more holes lower the pressure you can hold." % (1000 / 8.83 / 60))

print("\n=== 5. Steam sterilising: saturation temperature vs gauge pressure at altitude ===")
n = [0.11670521452767e4, -0.72421316703206e6, -0.17073846940092e2, 0.12020824702470e5,
     -0.32325550322333e7, 0.14915108613530e2, -0.48232657361591e4, 0.40511340542057e6,
     -0.23855557567849, 0.65017534844798e3]
def psat_kpa(TC):
    T = TC + 273.15
    th = T + n[8] / (T - n[9])
    A = th * th + n[0] * th + n[1]
    B = n[2] * th * th + n[3] * th + n[4]
    C = n[5] * th * th + n[6] * th + n[7]
    return (2 * C / (-B + math.sqrt(B * B - 4 * A * C))) ** 4 * 1000.0
def tsat_c(pkpa):
    lo, hi = 50.0, 200.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if psat_kpa(mid) < pkpa: lo = mid
        else: hi = mid
    return (lo + hi) / 2
def antoine_kpa(TC):  # 99-374 C, mmHg constants (NIST); independent cross-check
    return 10 ** (8.14019 - 1810.94 / (244.485 + TC)) * 0.133322
def patm_kpa(hm):    # ISA barometric formula
    return 101.325 * (1 - 2.25577e-5 * hm) ** 5.25588
chk("IF97 psat(100 C) kPa (101.42 table)", psat_kpa(100), 101.42, 0.05)
chk("IF97 psat(121 C) kPa (about 204.9)", psat_kpa(121), 204.9, 0.5)
chk("Antoine vs IF97 at 121 C, kPa", antoine_kpa(121), psat_kpa(121), 1.0)
chk("Antoine vs IF97 at 115 C, kPa", antoine_kpa(115), psat_kpa(115), 1.0)
print("  psat(121 C) = %.2f kPa absolute; Antoine cross-check %.2f kPa" % (psat_kpa(121), antoine_kpa(121)))
sites = [("sea level", 0), ("Edmonton about 668 m", 668), ("Lethbridge about 929 m", 929), ("Calgary about 1045 m", 1045), ("Banff about 1383 m", 1383)]
print("  Elevations are approximate and ASSUMED from memory; use your own known elevation.")
print("  site | p_atm kPa | boiling point C | gauge needed for 121 C: kPa / psi | extra over sea-level 15 psi-ish")
sea_gauge = psat_kpa(121) - patm_kpa(0)
for name, hm in sites:
    pa = patm_kpa(hm)
    gneed = psat_kpa(121) - pa
    print("  %-22s %6.2f   %6.2f C   %6.1f kPa = %5.2f psi   %+5.2f psi" % (name, pa, tsat_c(pa), gneed, gneed / PSI, (gneed - sea_gauge) / PSI))
print("  sea-level gauge for 121 C = %.1f kPa = %.2f psi" % (sea_gauge, sea_gauge / PSI))
print("  Weighted-gauge canner set to a fixed 15 psi gauge (103.4 kPa) reaches, at each site:")
for name, hm in sites:
    pa = patm_kpa(hm)
    print("   %-22s abs %.1f kPa -> %.2f C" % (name, pa + 15 * PSI, tsat_c(pa + 15 * PSI)))
print("  Electric multicooker at about 70 kPa gauge (original text figure), sea level / Edmonton:")
for name, hm in sites[:2]:
    pa = patm_kpa(hm)
    print("   %-22s -> %.2f C" % (name, tsat_c(pa + 70)))
print("  Pressure-cooker gauge reading needed for several target temperatures at Edmonton (668 m):")
pa = patm_kpa(668)
for T in (115, 118, 121, 124):
    print("   %d C: %.1f kPa gauge = %.2f psi" % (T, psat_kpa(T) - pa, (psat_kpa(T) - pa) / PSI))
chk("Edmonton extra psi over sea level (original says +1.5-2 at 650-900 m)", (psat_kpa(121) - patm_kpa(668) - sea_gauge) / PSI, 1.2, 0.2)

print("\n=== 6. Salt water for soaks and rinses ===")
print("0.9 % w/v 'normal saline' = 9 g per litre. Mass of one LEVEL teaspoon of table salt ASSUMED 5-6 g (measure it; see chapter).")
for g in (5.0, 6.0):
    print(" tsp = %.1f g: 1 tsp per 500 mL = %.2f %% (%.1f g/L); tsp per litre for 9 g = %.2f" % (g, g / 500 * 100, g / 0.5, 9 / g))
chk("1 tsp(5 g)/500 mL in percent", 5 / 500 * 100, 1.0, 0.001)
chk("1 tsp(6 g)/500 mL in percent", 6 / 500 * 100, 1.2, 0.001)
print(" Original soak recipe (1 level tsp per 500 mL) is about 1.0-1.2 %, i.e. 11-33 % stronger than 0.9 %: fine for soaking, no change proposed.")

print("\n=== 7. Mixing hot and cold water to a soak temperature: f_hot = (Tt - Tc)/(Th - Tc) ===")
for Th, Tc in ((90, 10), (90, 5), (70, 10), (60, 10)):
    row = []
    for Tt in (38, 40, 42, 45):
        row.append("%d C: %.0f%% hot" % (Tt, 100 * (Tt - Tc) / (Th - Tc)))
    print("  hot %d C, cold %d C: " % (Th, Tc) + "; ".join(row))
chk("90/10 to 42 C hot fraction", (42 - 10) / (90 - 10), 0.40, 1e-9)
print("  Example: 2 L soak at 42 C from 90 C and 10 C water: %.2f L hot + %.2f L cold." % (2 * 0.40, 2 * 0.60))

print("\n=== 8. Counting pulse and breaths: resolution and a string pendulum timer ===")
for w in (15, 30, 60):
    print("  count over %2d s: one miscount = %2d per minute; resolution %2d per minute" % (w, 60 // w, 60 // w))
L_half = G * (2.0 / (2 * math.pi)) ** 2
L_full = G * (1.0 / (2 * math.pi)) ** 2
print("  Pendulum (small swings): T = 2*pi*sqrt(L/g). For a 2.00 s full period (out and back), L = %.3f m; for 1.00 s, L = %.3f m." % (L_half, L_full))
chk("L for 2 s", L_half, 0.9936, 0.001)
print("  With L = 0.994 m, 30 full swings = 60 s. Length is from the pivot to the middle of the weight. Error: 1 cm in L changes T by %.2f %% (%.2f s per minute)." % (0.5 * 0.01 / L_half * 100, 0.5 * 0.01 / L_half * 60))
print("  Respiratory-rate screens (sourced): adult >= 22/min (qSOFA); child fast breathing >= 60 (<2 months), >= 50 (2-11 months), >= 40 (12-59 months) per min (WHO IMCI)")
print("  Counting breaths for a full 60 s: adult at 22/min = 22 breaths; child 12-59 months at 40/min = 40 breaths; a 30 s count gives half, doubled, resolution 2/min")

print("\n=== 9. Spread-of-redness rate from two marks ===")
d1, d2, dt = 0.0, 1.5, 4.0
print("  Example: edge marked at 0 cm at 08:00; at 12:00 the edge is 1.5 cm beyond the mark. Rate = %.2f cm/h = %.1f cm/day." % ((d2 - d1) / dt, (d2 - d1) / dt * 24))
print("  Decision in chapter: ANY advance beyond the ink line over a check interval is escalation, not a threshold rate (the rate is only for the record).")

print("\n=== 10. Supply budget for a wound-care group (formulas with a worked example) ===")
patients, changes_per_day, days = 6, 1.5, 10
pads_per_change, outer_per_change = 2, 1
irrig_L = 0.75   # mean irrigation per change, planning value
soaks_L = 2.0
cloth_pieces = patients * changes_per_day * days * (pads_per_change + outer_per_change)
print("  6 patients, 1.5 changes/day average, 10 days, 2 pad pieces + 1 outer wrap per change:")
print("   piece-uses over %d days = %d (6 x 1.5 x 10 x 3)" % (days, cloth_pieces))
working_per_day = patients * changes_per_day * (pads_per_change + outer_per_change)
print("   pieces used per day = %.1f; with a 24 h wash-dry cycle hold at least 2 x %.0f = %.0f pieces (one day in use, one day drying)" % (working_per_day, working_per_day, 2 * working_per_day))
water_L = patients * changes_per_day * irrig_L
print("   irrigation water per day = %.2f L (6 x 1.5 x 0.75); soak water if 2 patients soak 3 times a day at 2 L = %.0f L; total %.1f L/day clean water" % (water_L, 2 * 3 * soaks_L, water_L + 2 * 3 * soaks_L))
m_water = 10.0
E = m_water * 4.186 * (100 - 5) / 1000
print("   energy to heat %.0f L from 5 C to 100 C = %.2f MJ at 100%% efficiency (4.186 kJ/kg/K)" % (m_water, E))
for eta in (0.10, 0.20, 0.30):
    print("   wood at 14.3 MJ/kg (A01 net heat at 20 %% moisture), stove efficiency %d %% -> %.2f kg of wood" % (eta * 100, E / eta / 14.3))
chk("10 L 5->100 C energy MJ", E, 3.977, 0.002)

print("\n=== 11. Tetanus immune globulin dose (Canadian Immunization Guide) ===")
print("  TIg 250 units IM for age >= 7 y. Under 7 y: 4 units/kg, or the whole 250 unit dose. Dose per kg check:")
for kg in (10, 15, 20, 25):
    print("   %2d kg child: 4 u/kg = %3d u (whole vial 250 u is %.1fx)" % (kg, 4 * kg, 250 / (4 * kg)))

print("\nFAILED CHECKS: %d" % fails)
if "--figs" in sys.argv:
    import matplotlib
    matplotlib.use("svg")
    matplotlib.rcParams["svg.fonttype"] = "none"
    import matplotlib.pyplot as plt
    import numpy as np
    out = sys.argv[sys.argv.index("--figs") + 1]
    # Fig 3: jet range vs pressure
    fig, ax = plt.subplots(figsize=(6.4, 4.2))
    p = np.linspace(0.5, 15, 200)
    for hh, ls in ((0.5, "--"), (1.0, "-")):
        x = np.sqrt(4 * hh * p * PSI * 1000 / (RHO * G))
        ax.plot(p, x, "k", linestyle=ls, linewidth=1.6, label="orifice %.1f m above floor" % hh)
    ax.axvspan(5, 8, color="0.85")
    ax.text(6.5, 0.35, "target\n5-8 psi", ha="center", fontsize=9)
    ax.set_xlabel("jet pressure (psi)"); ax.set_ylabel("distance stream lands from the hole (m)")
    ax.set_title("A03-fig3 Jet range test: read your pressure with a tape measure", fontsize=10)
    ax.set_xlim(0, 15); ax.set_ylim(0, 6); ax.grid(True, color="0.7", linewidth=0.5)
    ax.legend(loc="upper left", fontsize=8, frameon=False)
    fig.text(0.5, 0.01, "Ideal flow, lower bound of true pressure. Not clinically validated. Draft.", ha="center", fontsize=7)
    fig.tight_layout(rect=(0, 0.03, 1, 1)); fig.savefig(out + "/A03-fig3-jet-range-pressure-test.svg"); plt.close(fig)
    # Fig 4: gauge needed vs elevation
    fig, ax = plt.subplots(figsize=(6.4, 4.2))
    hs = np.linspace(0, 1500, 100)
    need = np.array([(psat_kpa(121) - patm_kpa(h)) / PSI for h in hs])
    ax.plot(hs, need, "k", linewidth=1.8, label="gauge needed for 121 C (steam, air fully vented)")
    ax.axhline(15, color="k", linestyle="--", linewidth=1.2)
    ax.text(30, 15.12, "fixed 15 psi weight (reaches less than 121 C above sea level)", fontsize=7)
    ax.axhline(70 / PSI, color="k", linestyle=":", linewidth=1.2)
    ax.text(30, 70 / PSI + 0.12, "multicooker about 70 kPa = 10.2 psi (about 115 C at sea level)", fontsize=7)
    for name, hm in sites[1:4]:
        ax.plot([hm], [(psat_kpa(121) - patm_kpa(hm)) / PSI], "ko")
        ax.text(hm, (psat_kpa(121) - patm_kpa(hm)) / PSI - 0.45, name.split(" about")[0], fontsize=7, ha="center")
    ax.set_xlabel("elevation above sea level (m)"); ax.set_ylabel("gauge pressure (psi)")
    ax.set_title("A03-fig4 Pressure-steriliser gauge needed vs elevation", fontsize=10)
    ax.set_ylim(9, 18); ax.set_xlim(0, 1500); ax.grid(True, color="0.7", linewidth=0.5)
    ax.legend(loc="upper left", fontsize=8, frameon=False, bbox_to_anchor=(0, 0.93))
    fig.text(0.5, 0.01, "IF97 saturation curve; ISA pressure; elevations approximate. Draft, not tested.", ha="center", fontsize=7)
    fig.tight_layout(rect=(0, 0.03, 1, 1)); fig.savefig(out + "/A03-fig4-steriliser-gauge-vs-elevation.svg"); plt.close(fig)
    print("figures written to", out)
sys.exit(1 if fails else 0)
