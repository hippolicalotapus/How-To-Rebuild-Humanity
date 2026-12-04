#!/usr/bin/env python3
"""X18 run 4, 2026-12-04. Arithmetic behind the corrections to
manuscript/A01/ch01-threat-assessment-first-72-hours.md. Standard library only.
Run: python3 review/calc/X18_A01_ch01_verify_20261204.py   (exit 1 on any failure)
Sources are named in registers/VERIFICATION-LOG.md, V-033 to V-044.
"""
import math, sys

fails = 0
def check(name, got, want, tol):
    global fails
    ok = abs(got - want) <= tol
    if not ok:
        fails += 1
    print(f"{'ok  ' if ok else 'FAIL'} {name}: got {got:.4g}, chapter/source {want:g} (tol {tol:g})")

print("== 1. Fallout shielding (section 6.5) ==")
# Kearny, Nuclear War Survival Skills (1987 ed.), ch 1: halving-thickness of packed earth
# "about 3.6 inches (9 centimeters)"; concrete "about 2.4 inches (6.1 cm)";
# 5 halving-thicknesses of earth = 18 inches, PF 32; each further one doubles it.
check("3.6 in in cm", 3.6 * 2.54, 9.0, 0.2)
check("2.4 in in cm", 2.4 * 2.54, 6.1, 0.05)
check("5 halvings of earth, cm", 5 * 9.0, 18 * 2.54, 1.0)
check("PF of 5 halvings", 2 ** 5, 32, 0)
check("PF of 10 halvings (90 cm earth)", 2 ** 10, 1024, 0)
# The chapter's rough rule: 140 kg/m2 (14 g/cm2) per halving. Implied densities:
check("density implied for earth, g/cm3", 14 / 9.0, 1.56, 0.01)
check("density implied for concrete, g/cm3", 14 / 6.1, 2.30, 0.01)
print("material | halving cm | cm for factor 10 | factor from 30 cm")
rows = {"Concrete (Kearny)": (6.1, 20, 30), "Brick (rule, 1.8 g/cm3)": (14 / 1.8, 26, 15),
        "Packed earth (Kearny)": (9.0, 30, 10), "Water (rule)": (14.0, 46, 4.4),
        "Dry wood (rule, 0.5 g/cm3)": (28.0, 93, 2.1), "Loose snow (rule, 0.1 g/cm3)": (140.0, 465, 1.2)}
for name, (h, t10, f30) in rows.items():
    g10, g30 = h * math.log2(10), 2 ** (30 / h)
    print(f"  {name}: {h:.1f} | {g10:.0f} | {g30:.1f}")
    check(f"  {name} cm for factor 10", g10, t10, 0.6)
    check(f"  {name} factor from 30 cm", g30, f30, 0.06 * f30)
# worked example: shelter hour 4 to 24 behind 30 cm of packed earth
def dose(a, b):  # integral of t^-1.2
    return (a ** -0.2 - b ** -0.2) / 0.2
share = dose(4, 24) / dose(1, 336)
check("share of hour-1-to-day-14 dose between h4 and h24", share, 0.33, 0.01)
check("received behind factor 10, %", 100 * share / 10, 3.3, 0.1)
# Kearny: 1000 R/h falls to 100 in 7 h and to 10 in 48 h (the 7-10 rule)
check("t^-1.2 at 7 h", 7 ** -1.2, 0.1, 0.005)
check("t^-1.2 at 48 h", 48 ** -1.2, 0.01, 0.001)

print("\n== 2. Wind chill (section 10.1): table and frostbite bands ==")
def wc(T, V):
    return 13.12 + 0.6215 * T - 11.37 * V ** 0.16 + 0.3965 * T * V ** 0.16
table = {-5: (-9, -12, -13, -15, -16), -10: (-15, -18, -20, -22, -23), -15: (-21, -24, -26, -29, -30),
         -20: (-27, -31, -33, -35, -37), -25: (-33, -37, -39, -42, -44), -30: (-39, -43, -46, -49, -51),
         -35: (-45, -49, -52, -56, -59), -40: (-51, -56, -59, -63, -66)}
bad = 0
for T, row in table.items():
    for V, want in zip((10, 20, 30, 50, 70), row):
        if abs(round(wc(T, V)) - want) > 1:
            bad += 1; print("  cell differs", T, V, wc(T, V), want)
check("wind chill cells differing by more than 1", bad, 0, 0)
check("-20 C at 10 km/h", wc(-20, 10), -27, 0.5)
check("-28 C at 20 km/h", wc(-28, 20), -40, 0.6)
# ECCC bands (page modified 2025-12-16): -28..-39 10-30 min; -40..-47 5-10; -48..-54 2-5; <=-55 under 2.
# Winds over 50 km/h: faster than indicated.

print("\n== 3. Stove clearances (section 7) ==")
for name, inch, cm in (("unlisted radiant stove", 36, 90), ("single-wall stovepipe", 18, 45),
                       ("stove behind spaced sheet-metal shield", 12, 30),
                       ("pipe behind shield, NFPA 89M 1976 table", 9, 23),
                       ("air gap behind shield", 1, 2.5), ("floor pad, loading side", 18, 45),
                       ("floor pad, other sides (Purdue)", 12, 30)):
    check(name + " cm", inch * 2.54, cm, 1.5)
# Maine Fire Marshal 2008 (NFPA 211, 2006): 24-gauge sheet metal with ventilated air space, 66 % reduction,
# never less than 12 in to walls
check("36 in less 66 %, in", 36 * (1 - 0.66), 12, 0.3)
check("18 in less 66 %, in (pipe: chapter prints the larger 9 in = 23 cm)", 18 * (1 - 0.66), 6, 0.2)

print("\n== 4. Lightning (section 10.2) ==")
check("30 s of sound at 20 C, km", 30 * 343 / 1000, 10.3, 0.05)
check("12 s at 20 C, km", 12 * 343 / 1000, 4.1, 0.05)

print("\n== 5. Wildfire (section 10.9) ==")
# NRCan Fire behaviour page (modified 2025-11-18): crown fire up to 6 km/h; grass, shrub, slash up to 12 km/h;
# forest surface fire typically under 0.3 km/h.
for d_fire, v_fire, d_safe, v_me, want in ((4, 3, 3, 4, 1.8), (4, 6, 3, 4, 0.9), (2, 3, 3, 2.5, 0.6),
                                           (8, 5, 3, 4, 2.1), (4, 12, 1, 4, 1.3), (6, 12, 1, 4, 2.0)):
    check(f"margin fire {d_fire} km at {v_fire}, refuge {d_safe} km at {v_me}", (d_fire / v_fire) / (d_safe / v_me), want, 0.06)
check("grass fire 4 km away at 12 km/h, minutes", 4 / 12 * 60, 20, 0.1)

print("\n== 6. Idling fuel (section 10.10) ==")
check("Argonne 0.3 US gal/h in L/h", 0.3 * 3.785, 1.1, 0.05)
check("NRCan over 0.25 L per 10 min, L/h", 0.25 * 6, 1.5, 0)
hours = 24 * 10 / 60
check("idling hours a day at 10 min per hour", hours, 4, 0)
check("L a day at 1 L/h", hours * 1, 4, 0); check("L a day at 2 L/h", hours * 2, 8, 0)
usable = 40 * 0.75
check("days at 2 L/h", usable / 8, 3.75, 0.01); check("days at 1 L/h", usable / 4, 7.5, 0.01)

print("\n== 7. Ice for horses (section 10.11): Gold's formula only, not a horse chart ==")
# Minnesota DNR (Gold 1971): P lb = 50 h^2 (h inches), i.e. kg = 3.5 x cm^2, clear solid ice, "a starting point".
for cm, kg in ((25, 2190), (30, 3150), (40, 5600)):
    check(f"Gold load at {cm} cm, kg", 3.5 * cm ** 2, kg, 5)
# ASSUMED loads (not from a source): horse 700 kg + sled, driver and light load 400 kg = 1,100 kg;
# team 1,500 kg + sleigh and load 2,000 kg = 3,500 kg.
check("margin, horse and light sled at 25 cm", 3.5 * 25 ** 2 / 1100, 2.0, 0.05)
check("margin, loaded team at 40 cm", 3.5 * 40 ** 2 / 3500, 1.6, 0.05)

print("\n== 8. Wood for melting snow (section 10.6) ==")
# FAO: air-dried wood, 12 to 20 % moisture, roughly 13 to 16 MJ/kg net.
e_boil = 2.09 * 20 + 334 + 4.186 * 100   # kJ per kg, snow at -20 C to water at 100 C
check("kJ per kg snow to boiling", e_boil, 794, 1)
for eff, want in ((0.10, 0.53), (0.15, 0.35), (0.30, 0.18)):
    check(f"kg wood per litre at 15 MJ/kg, {eff:.0%}", e_boil / (15000 * eff), want, 0.005)
print(f"  at 13 MJ/kg: {e_boil/(13000*0.10):.2f}, {e_boil/(13000*0.15):.2f}, {e_boil/(13000*0.30):.2f} kg;"
      f" at 16 MJ/kg: {e_boil/(16000*0.10):.2f}, {e_boil/(16000*0.15):.2f}, {e_boil/(16000*0.30):.2f} kg")

print("\n== 9. Food temperatures (sections 2 and 7) ==")
check("40 F in C", (40 - 32) / 1.8, 4.4, 0.05)

print(f"\n{'ALL CHECKS PASS' if fails == 0 else str(fails) + ' FAILURES'}")
sys.exit(1 if fails else 0)
