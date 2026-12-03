#!/usr/bin/env python3
"""A06 Ch3 part B: walls, windows, doors, moisture, air leakage, sun and stove placement.
Re-runs original Vol 6 Ch3 s2, s4-s9 numbers and adds checks. Every assertion must pass.
Planning values only; not engineer-reviewed. Run:  python3 review/calc/a06_ch3b_envelope_calc.py
"""
import math

def sec(t):
    print("\n" + "=" * 78 + "\n" + t + "\n" + "=" * 78)

def ok(cond, msg):
    print(("PASS  " if cond else "FAIL  ") + msg)
    assert cond, msg

R_PER_RSI = 5.68             # imperial R = 5.68 x RSI (as original Vol 1 Ch 2 and A06 Ch3 supplement)
IN = 0.0254
DT = 48.0                    # indoor 15 C, outdoor -33 C
TI, TO = 15.0, -33.0
RSI_IN, RSI_OUT = 0.13, 0.04  # surface films, ISO 6946 / BRE BR443 (fetched 2026-12-03)
RSI_GAP = 0.18               # unventilated air layer, 15-25 mm (same sources)
K_WOOD = 0.12                # W/mK, pine 0.1213 measured (Thermtest, fetched 2026-12-03); AWC about R1.1/in = 0.131
CP_AIR = 0.34                # Wh/m3K, original value (exact 1.2 x 1005 / 3600 = 0.335; 1.5 % difference)

# ---------------------------------------------------------------- 1
sec("1. R per inch to RSI per 10 cm: original s4.1 parentheses")
def rsi_per_10cm(rin): return rin * (0.1 / IN) / R_PER_RSI
orig = {  # name: (R/in low, high, orig RSI low, high)
    "straw bale": (1.5, 2.4, 1.0, 1.7),
    "loose straw/hay": (1.5, 1.5, 1.0, 1.0),
    "shavings": (2.0, 3.0, 1.4, 2.1),
    "wool": (3.0, 4.0, 2.1, 2.8),
    "straw-clay": (1.0, 1.5, 0.7, 1.0),
}
for n, (lo, hi, olo, ohi) in orig.items():
    a, b = rsi_per_10cm(lo), rsi_per_10cm(hi)
    print(f"{n:18s} R/in {lo}-{hi}  RSI/10cm {a:.2f}-{b:.2f}  (original {olo}-{ohi})")
    ok(abs(a - olo) <= 0.06 and abs(b - ohi) <= 0.06, f"{n} parenthesis reproduces")
print(f"wood k {K_WOOD}: R/in = {K_WOOD and (IN/K_WOOD)*R_PER_RSI:.2f};  k 0.1213 -> {(IN/0.1213)*R_PER_RSI:.2f}; AWC ~1.1")

sec("2. Thickness (cm) of fill needed for RSI target (fill only, no boards, no films)")
print("RSI target 3.52 (R-20), 5.28 (R-30); settlement allowance 15 % (add)")
mats = {"straw bale (1.5)": 1.5, "straw bale (2.4)": 2.4, "loose straw 1.5": 1.5, "shavings 2.0": 2.0,
        "shavings 3.0": 3.0, "wool 3.0": 3.0, "wool 4.0": 4.0, "straw-clay 1.0": 1.0, "straw-clay 1.5": 1.5,
        "moss 2.0": 2.0}
for name, rin in mats.items():
    per10 = rsi_per_10cm(rin)
    t20 = 3.52 / per10 * 10
    t30 = 5.28 / per10 * 10
    print(f"{name:20s} RSI/10cm {per10:.2f}  R-20 {t20:5.1f} cm  R-30 {t30:5.1f} cm  (+15 % settle: {t20*1.15:5.1f} / {t30*1.15:5.1f})")
ok(abs(3.52 / rsi_per_10cm(2.0) * 10 - 25.4) < 0.3, "R-20 of 2.0 R/in shavings needs 25.4 cm")

# ---------------------------------------------------------------- 3
sec("3. Wall assemblies (original s4.2, s4.3, s4.6), series layers + films")
def rsi_total(layers):  # layers: list of RSI values
    return RSI_IN + RSI_OUT + sum(layers)
def R(x): return x * R_PER_RSI
# A. log wall: solid wood thickness t (cm), chinking ignored (it leaks, see s7)
for t in (20, 25, 30):
    r_wood = t / 100 / K_WOOD
    tot = rsi_total([r_wood])
    print(f"A log {t} cm: wood RSI {r_wood:.2f} (R-{R(r_wood):.1f}); with films RSI {tot:.2f} (R-{R(tot):.1f})")
r20 = 0.20 / K_WOOD; r30 = 0.30 / K_WOOD
ok(8.5 <= R(r20) <= 10.5 and 13 <= R(r30) <= 15.5, "log wall 20-30 cm gives R-9.5 to R-14 (original R-10 to R-14)")
# round logs: thickness at the narrowest point governs the joint; mean thickness is 0.79 x diameter for circle area
print(f"round log of diameter D: mean wood path = pi/4 D = {math.pi/4:.3f} D; D = 25 cm -> {math.pi/4*25:.1f} cm mean (hewn flat faces avoid this)")

# B. double-stud, 30 cm fill between two stud lines, two board layers 20 mm each (k wood)
boards = 2 * 0.02 / K_WOOD
for name, rin in (("loose straw 1.5", 1.5), ("shavings 2.0", 2.0), ("shavings 3.0", 3.0), ("wool 3.5", 3.5)):
    fill = 0.30 / IN * rin / R_PER_RSI
    tot = rsi_total([boards, fill])
    fill_s = fill * 0.85  # 15 % settlement loses the top
    tot_s = rsi_total([boards, fill_s])
    print(f"B double stud, fill {name}: fill RSI {fill:.2f}  total RSI {tot:.2f} (R-{R(tot):.1f}); with 15 % thickness lost to settling total R-{R(tot_s):.1f}")
ok(R(rsi_total([boards, 0.30 / IN * 2.0 / R_PER_RSI * 0.85])) >= 20, "30 cm shavings, settled 15 %, still gives R-20 (original R-20 to R-30)")

# settlement void strip: gap of s cm at the top of a wall of height 2.4 m, strip RSI = boards + films only
H = 2.4
fill_rsi = 0.30 / IN * 2.0 / R_PER_RSI
tot_ok = rsi_total([boards, fill_rsi])
for s in (3, 5, 6):
    f = s / 100 / H
    strip = rsi_total([boards]) + RSI_GAP    # air gap only (still air) in the void
    U = (1 - f) / tot_ok + f / strip
    print(f"top void {s} cm ({f*100:.1f} % of wall area): strip RSI {strip:.2f}; wall RSI falls {tot_ok:.2f} -> {1/U:.2f} ({(1-(1/U)/tot_ok)*100:.0f} % worse); strip conducts {f/strip/U*100:.0f} % of the heat")
f5 = 0.05 / H
U5 = (1 - f5) / tot_ok + f5 / (rsi_total([boards]) + RSI_GAP)
ok((1 - (1 / U5) / tot_ok) > 0.10, "a 5 cm settled void at the top costs over 10 % of the wall's resistance (area 2 %)")

# C. bale 45 cm on flat
for rin in (1.5, 2.4):
    rb = 0.45 / IN * rin / R_PER_RSI
    print(f"C bale 45 cm at {rin} R/in: RSI {rb:.2f} = R-{R(rb):.1f}; plus plaster 2 x 2.5 cm clay k assumed 0.8 -> {rsi_total([rb, 2*0.025/0.8]):.2f}")
ok(abs(R(0.45 / IN * 1.5 / R_PER_RSI) - 26.6) < 0.5 and abs(R(0.45 / IN * 2.4 / R_PER_RSI) - 42.5) < 0.5, "45 cm bale = R-27 to R-43 reproduces")

# straw-clay 25-35 cm
lo = 25 / 2.54 * 1.0; hi = 35 / 2.54 * 1.5
print(f"straw-clay 25 cm at 1.0 R/in = R-{lo:.1f}; 35 cm at 1.5 R/in = R-{hi:.1f} (original R-10 to R-20)")
ok(abs(lo - 9.8) < 0.1 and abs(hi - 20.7) < 0.1, "straw-clay range reproduces; R-20 needs the thickest, lightest-in-clay case")

# ---------------------------------------------------------------- 4
sec("4. Room heat budget (original s2.2) and the effect of each upgrade; fuel by corrected method")
A_WALL, A_CEIL, A_FLOOR, A_WIN, A_DOOR, VOL = 49.0, 30.0, 30.0, 2.0, 1.6, 72.0
def budget(rsi_wall=20/5.68, rsi_ceil=50/5.68, rsi_floor=2.6, rsi_win=0.35, rsi_door=0.5, ach=0.5, shutter_rsi=0.0):
    w = A_WALL * DT / rsi_wall
    c = A_CEIL * DT / rsi_ceil
    fl = A_FLOOR * 13.0 / rsi_floor
    wi = A_WIN * DT / (rsi_win + shutter_rsi)
    d = A_DOOR * DT / rsi_door
    a = ach * VOL * CP_AIR * DT
    return dict(walls=w, ceil=c, floor=fl, win=wi, door=d, air=a, total=w + c + fl + wi + d + a)
base = budget()
print({k: round(v) for k, v in base.items()})
ok(abs(base["total"] - 1997) < 4, "base total 1,997 W (script ch3 value; original ~2,000)")
DD, KWH_KG, EFF = 5200.0, 4.0, 0.6
def fuel(b):
    ua = (b["walls"] + b["ceil"] + b["win"] + b["door"] + b["air"]) / DT + b["floor"] / 13.0 * 13.0 / DT  # floor term: W per K of room-air dT
    # floor loss at its own dT 13 K: UA_floor = floor_W / 13
    ua = (b["walls"] + b["ceil"] + b["win"] + b["door"] + b["air"]) / DT + b["floor"] / 13.0
    kwh = ua * DD * 24 / 1000
    return ua, kwh, kwh / (KWH_KG * EFF)
ua, kwh, kg = fuel(base)
print(f"base: UA {ua:.1f} W/K, {kwh:.0f} kWh, {kg:.0f} kg dry wood (original method 41.7 W/K -> 2,160 kg)")
ok(abs(ua - 50.0) < 0.5, "UA 50.0 W/K with floor at own dT (as C-A06-9)")
SHUT_FRAC = 0.6   # fraction of the heating season hours the shutters are closed (assumed, 14 h/day)
sc = {
    "0 base": base,
    "1 air 0.25 ACH": budget(ach=0.25),
    "2 shutters R-4 (RSI 0.70)": budget(shutter_rsi=0.70),
    "3 walls R-30": budget(rsi_wall=5.28),
    "4 door RSI 1.1": budget(rsi_door=1.1),
    "5 ceiling R-50 -> R-60": budget(rsi_ceil=10.6),
    "ALL (1+2+3+4)": budget(ach=0.25, shutter_rsi=0.70, rsi_wall=5.28, rsi_door=1.1),
}
print(f"{'scenario':28s}{'design W':>10s}{'saving W':>10s}{'fuel kg/season':>16s}")
for k, b in sc.items():
    if k.startswith("2") or "ALL" in k:
        # seasonal: shutters closed only SHUT_FRAC of the hours
        b0 = dict(b)
        b_open = budget(**({"ach": 0.25} if "ALL" in k else {}), **({"rsi_wall": 5.28, "rsi_door": 1.1} if "ALL" in k else {}))
        ua_c = fuel(b0)[0]; ua_o = fuel(b_open)[0]
        ua_s = SHUT_FRAC * ua_c + (1 - SHUT_FRAC) * ua_o
        kg_s = ua_s * DD * 24 / 1000 / (KWH_KG * EFF)
    else:
        kg_s = fuel(b)[2]
    print(f"{k:28s}{b['total']:10.0f}{base['total']-b['total']:10.0f}{kg_s:16.0f}")
ok(abs((base["total"] - sc["1 air 0.25 ACH"]["total"]) - 294) < 3, "halving air leakage saves 294 W (original ~295)")
ok(abs((base["total"] - sc["2 shutters R-4 (RSI 0.70)"]["total"]) - 183) < 3, "R-4 shutters save 183 W (original ~185)")
ok(abs((base["total"] - sc["3 walls R-30"]["total"]) - 223) < 3, "walls R-20 to R-30 save 223 W (original ~225)")
allb = sc["ALL (1+2+3+4)"]
print(f"ALL four upgrades: {allb['total']:.0f} W design cold ({allb['total']/base['total']*100:.0f} % of base)")

# ---------------------------------------------------------------- 5
sec("5. Surface temperatures, frost on glass, mould limit (Magnus formulae)")
def es(T):  # saturation vapour pressure, hPa; over water T>=0, over ice T<0 (Magnus-type, Sonntag/Alduchov-Eskridge constants)
    if T >= 0:
        return 6.112 * math.exp(17.62 * T / (243.12 + T))
    return 6.112 * math.exp(22.46 * T / (272.62 + T))
def dewpoint(T, rh):
    e = es(T) * rh
    lo, hi = -80.0, T
    for _ in range(100):
        mid = (lo + hi) / 2
        if es(mid) < e: lo = mid
        else: hi = mid
    return (lo + hi) / 2
def rv(T, rh):  # vapour density g/m3
    return es(T) * rh * 100 / (461.5 * (T + 273.15)) * 1000
print(f"es(15)={es(15):.2f} hPa (expect 17.0), es(-33)={es(-33):.3f} hPa; vapour density sat 15C {rv(15,1):.2f} g/m3, sat -33C {rv(-33,1):.3f}")
ok(abs(es(15) - 17.04) < 0.1, "es(15 C) = 17.04 hPa")
ok(abs(es(0) - 6.112) < 1e-6, "es(0 C) = 6.112 hPa")
for rh in (0.25, 0.30, 0.35, 0.40, 0.50, 0.60):
    print(f"indoor 15 C, RH {rh*100:.0f} %: dew/frost point {dewpoint(15, rh):6.1f} C, vapour {rv(15, rh):5.2f} g/m3")
def surf_T(rsi_assembly):  # indoor surface of an assembly of total RSI (incl. films) in this budget
    return TI - DT * RSI_IN / rsi_assembly
print("\nInside-surface temperature at design cold (15 C in, -33 C out):")
items = {
    "single glass (RSI 0.17)": 0.17,
    "double glass 15 mm gap (RSI 0.34)": RSI_IN + RSI_OUT + RSI_GAP,
    "storm pair, 40 mm gap (RSI 0.35-0.44; 0.40)": 0.40,
    "double glass + R-4 shutter (glass side)": None,
    "log wall 20 cm": rsi_total([0.20 / K_WOOD]),
    "log wall 30 cm": rsi_total([0.30 / K_WOOD]),
    "R-20 wall (RSI 3.52 + films)": 3.52 + 0.17,
    "R-30 wall": 5.28 + 0.17,
    "door as budget RSI 0.5": 0.5,
    "door with 2.5 cm wool fill": rsi_total([0.044 / K_WOOD + 0.025 * 6.934 * 3.5 / 1.0 / 1.0 * 0.0 + 0.025 / (1 / (3.5 * 39.37 / R_PER_RSI) )]),
}
# fix door: wool RSI per metre = R/in * 39.37 / 5.678
def wool_rsi(t_m, rin): return t_m * rin * 39.37 / R_PER_RSI
door_rsi_lo = rsi_total([0.044 / K_WOOD + wool_rsi(0.025, 3.0)])
door_rsi_hi = rsi_total([0.044 / K_WOOD + wool_rsi(0.025, 4.0)])
items["door with 2.5 cm wool fill"] = (door_rsi_lo + door_rsi_hi) / 2
print(f"door: 44 mm boards RSI {0.044/K_WOOD:.2f} + 2.5 cm wool RSI {wool_rsi(0.025,3.0):.2f}-{wool_rsi(0.025,4.0):.2f} + films -> {door_rsi_lo:.2f}-{door_rsi_hi:.2f} (R-{R(door_rsi_lo):.1f}-{R(door_rsi_hi):.1f}); original asks R-2 to R-3 and budgets RSI 0.5")
for name, r in items.items():
    if r is None: continue
    Ts = surf_T(r)
    # max RH of room air before the surface reaches the dew point of the room air
    if Ts >= 15: maxrh = 1.0
    else:
        e_s = es(Ts); maxrh = min(1.0, e_s / es(15))
    print(f"{name:46s} inside surface {Ts:6.1f} C   frost/condensation above RH {maxrh*100:5.1f} %")
Ts_dbl = surf_T(RSI_IN + RSI_OUT + RSI_GAP)
Ts_single = surf_T(0.17)
ok(Ts_dbl < -2.0, "double glass inside surface is below -2 C at design cold, so it frosts at normal indoor RH")
rh_frost_dbl = es(Ts_dbl) / es(15)
ok(rh_frost_dbl < 0.30, "double glass frosts above about 27 % RH at design cold")
print(f"double glass: frost above {rh_frost_dbl*100:.1f} % RH; single glass surface {Ts_single:.1f} C -> frost above {es(Ts_single)/es(15)*100:.1f} % RH")
# mould criterion: surface RH <= 80 % : need es(Ts) >= RH_i*es(15)/0.8
print("\nMinimum safe surface temperature for surface RH <= 80 % (mould criterion, planning), by indoor RH:")
for rh in (0.30, 0.35, 0.40, 0.50):
    target = rh * es(15) / 0.8
    lo, hi = -40.0, 15.0
    for _ in range(100):
        mid = (lo + hi) / 2
        if es(mid) < target: lo = mid
        else: hi = mid
    print(f"  indoor RH {rh*100:.0f} %: surface must stay above {(lo+hi)/2:5.1f} C")
# thermal-bridge strip: a timber post/sill/beam cutting through insulation: surface T for assembly of RSI r
for name, r in (("solid 15 cm timber post through an R-20 wall", rsi_total([0.15 / K_WOOD])), ("sill/corner joint with only chinking (assume RSI 0.6)", 0.6)):
    Ts = surf_T(r)
    print(f"{name}: inside surface {Ts:.1f} C -> surface RH {min(1.0, 0.35*es(15)/es(Ts))*100:.0f} % at indoor 35 %")

# ---------------------------------------------------------------- 6
sec("6. Moisture balance of the winter room and what ventilation removes")
rho_out = rv(TO, 0.8)   # outdoor air at -33 C, assume 80 % RH (assumed)
print(f"outdoor vapour density at -33 C, 80 % RH: {rho_out:.3f} g/m3 (assumed RH)")
for ach in (0.1, 0.25, 0.5, 1.0):
    Q = ach * VOL
    # moisture removable per day at indoor RH 35 %, 40 %, 50 %
    row = []
    for rh in (0.30, 0.35, 0.40, 0.50):
        row.append(Q * (rv(15, rh) - rho_out) * 24 / 1000)
    print(f"ACH {ach:4.2f} ({Q:5.1f} m3/h): removes L/day at RH 30/35/40/50 % = " + " / ".join(f"{x:.2f}" for x in row))
Q = 0.5 * VOL
cap35 = Q * (rv(15, 0.35) - rho_out) * 24 / 1000
print(f"original room (0.5 ACH, 36 m3/h) removes {cap35:.2f} L/day at RH 35 %")
ok(3.0 < cap35 < 4.5, "about 3.7 L/day at 35 % RH")
print("\nIndoor RH reached at 15 C for a given moisture source G (L/day) and ACH (steady state):")
for G in (2, 4, 5, 10, 15):
    row = []
    for ach in (0.25, 0.5, 1.0):
        Qm = ach * VOL
        rho_in = rho_out + G * 1000 / 24 / Qm
        rh = rho_in / rv(15, 1.0)
        row.append(f"{min(rh,9.99)*100:5.0f} %")
    print(f"  G = {G:2d} L/day: ACH 0.25 / 0.5 / 1.0 -> " + " / ".join(row))
rho_in_10 = rho_out + 10 * 1000 / 24 / (0.5 * VOL)
ok(rho_in_10 / rv(15, 1.0) > 0.85, "10 L/day into the 72 m3 room at 0.5 ACH would drive RH above 85 % (the original 5-15 L/day is for a whole household, not this one room unvented)")
# G that keeps 35 % at 0.5 ACH is cap35 (above). typical person: ~0.04 kg/h breathing+skin at rest (assumed, not fetched)
print("planning breathing and perspiration moisture per adult at rest: about 40-50 g/h (ASSUMED, not fetched) -> 4 adults 24 h = 3.8-4.8 L/day")
print(f"vapour carried outward per m3 of indoor air that cools fully to outdoor temp (RH 35 %): {rv(15,0.35)-rv(TO,1.0):.2f} g at -33 C saturated; at -20 C {rv(15,0.35)-rv(-20,1.0):.2f}; at -10 C {rv(15,0.35)-rv(-10,1.0):.2f} g")
per_m3h = {"-33": rv(15, 0.35) - rv(-33, 1.0), "-20": rv(15, 0.35) - rv(-20, 1.0), "-10": rv(15, 0.35) - rv(-10, 1.0)}
for k, v in per_m3h.items():
    print(f"  upper bound, 1 m3/h of room air leaking out through a wall or roof for 3,600 h at {k} C: {v*3600/1000:.1f} kg of water (if all of it condensed inside)")

# ---------------------------------------------------------------- 7
sec("7. Air leakage: equivalent hole, ranking cracks, stack and wind pressure, stove air")
RHO_I, RHO_O = 352.97 / (273.15 + 15), 352.97 / (273.15 - 33)
print(f"air density indoor 15 C {RHO_I:.3f}, outdoor -33 C {RHO_O:.3f} kg/m3")
g = 9.81
dp_stack = (RHO_O - RHO_I) * g * (2.4 / 2)
print(f"stack pressure at ceiling vs neutral plane at mid-height (2.4 m room): +{dp_stack:.2f} Pa out at the ceiling, same inward at the floor")
ok(2.5 < dp_stack < 3.5, "stack pressure at the ceiling about 3 Pa")
for v_kmh in (10, 20, 40, 100):
    v = v_kmh / 3.6
    q = 0.5 * 1.2 * v * v
    print(f"wind {v_kmh:3d} km/h: dynamic pressure {q:7.1f} Pa; windward face about 0.8 q = {0.8*q:7.1f} Pa")
CD = 0.6
def ela_cm2(q_m3h, dp):
    v = CD * math.sqrt(2 * dp / 1.2)
    return q_m3h / 3600 / v * 1e4
print(f"\nequivalent opening for 0.5 ACH (36 m3/h) at 3 Pa: {ela_cm2(36, 3):.0f} cm2; at 0.25 ACH {ela_cm2(18, 3):.0f} cm2; at 0.1 ACH {ela_cm2(7.2, 3):.0f} cm2")
ok(60 < ela_cm2(36, 3) < 90, "0.5 ACH at 3 Pa equals about 74 cm2 of open hole")
print("\nCrack areas (orifice upper bound; real long thin cracks leak less) and the heat they carry at 3 Pa, 48 K:")
cracks = [
    ("door 0.9 x 2.0 m perimeter 5.8 m, 1 mm gap", 5.8, 0.001),
    ("door perimeter 5.8 m, 5 mm gap unsealed", 5.8, 0.005),
    ("window frame 1.0 x 1.2 m perimeter 4.4 m, 1 cm packing gap open", 4.4, 0.01),
    ("window perimeter 4.4 m, 2 mm sash crack", 4.4, 0.002),
    ("sill plate 22 m perimeter, 2 mm gap", 22.0, 0.002),
    ("chinked log joints, 12 courses x 22 m, 1 mm open", 264.0, 0.001),
    ("loft hatch 0.6 x 0.6 perimeter 2.4 m, 3 mm", 2.4, 0.003),
]
for name, L, w in cracks:
    area = L * w * 1e4
    q = area / 1e4 * CD * math.sqrt(2 * 3 / 1.2) * 3600
    watts = q * CP_AIR * DT
    print(f"  {name:66s} {area:6.0f} cm2  {q:6.1f} m3/h  {watts:6.0f} W")
door5 = 5.8 * 0.005 * CD * math.sqrt(2 * 3 / 1.2) * 3600 * CP_AIR * DT
ok(door5 > 1500, "an unsealed 5 mm gap round the door would by itself cost about as much as the whole room budget")
print("(orifice treatment overstates a long, narrow, felted crack: use only to rank, then test by smoke)")

# stove air demand
sec("7b. Stove combustion air versus leakage (original s8.5)")
q_need = base["total"] / 1000 / (KWH_KG * EFF)   # kg/h of dry wood to deliver the design load
print(f"design load {base['total']:.0f} W needs {q_need:.2f} kg/h dry wood at 4 kWh/kg x 0.6")
STOICH = 5.7 / 1.2   # m3 air per kg dry wood (about 5.7 kg air/kg wood stoichiometric; planning, not fetched)
for exc in (1.5, 2.0, 3.0):
    print(f"  excess air {exc}: {q_need*STOICH*exc:5.1f} m3/h")
need2 = q_need * STOICH * 2.0
need3 = q_need * STOICH * 3.0
for ach in (0.1, 0.25, 0.5):
    print(f"  room at {ach} ACH supplies {ach*VOL:5.1f} m3/h vs stove need {need2:.1f}-{need3:.1f} m3/h at design cold")
ok(0.1 * VOL < need2, "at 0.1 ACH (7 m3/h) the leakage is below the stove's need at design cold (original s8.5 warning)")
ok(0.25 * VOL > need2, "at 0.25 ACH the leakage covers the stove at 2x excess air but not at 3x with margin: provide the duct")
# combustion air duct
for d_mm in (75, 100, 150):
    A = math.pi / 4 * (d_mm / 1000) ** 2
    for dp in (1.0, 2.0, 3.0):
        q = A * CD * math.sqrt(2 * dp / 1.2) * 3600
        print(f"  duct {d_mm} mm ({A*1e4:5.1f} cm2) at {dp} Pa, orifice upper bound: {q:5.1f} m3/h")
q100 = math.pi / 4 * 0.1 ** 2 * CD * math.sqrt(2 * 2 / 1.2) * 3600
ok(q100 > 20, "100 mm duct passes over 20 m3/h at 2 Pa (upper bound; friction and bends reduce it)")
print(f"a slot 2 cm wide must be {math.pi/4*100**2/20/10:.0f} cm long to equal a 100 mm duct in area")
# chimney draft
print("\nchimney draft, dp = (rho_out - rho_flue) g h, flue gas mean temperature assumed")
for Tout in (-33, 0, 15):
    for Tf in (120, 200):
        rho_o = 352.97 / (273.15 + Tout); rho_f = 352.97 / (273.15 + Tf)
        for h in (3.0, 4.5):
            print(f"  outdoor {Tout:4d} C flue {Tf} C h {h} m: {(rho_o-rho_f)*g*h:5.1f} Pa")

# vent gap 1:300
sec("7c. Roof vent area (original s5.3, 1 part in 300)")
ceil_a = 30.0
tot_vent = ceil_a / 300 * 1e4
print(f"ceiling 30 m2 / 300 = {ceil_a/300:.3f} m2 = {tot_vent:.0f} cm2 total, half low {tot_vent/2:.0f}, half high {tot_vent/2:.0f} cm2")
print(f"a 5 cm continuous eave slot on two 6 m eaves = {2*6*0.05*1e4:.0f} cm2: eight times the low-vent need; a 5 cm channel above the insulation is the limiting depth, not the opening")

# ---------------------------------------------------------------- 8
sec("8. Sun: noon altitude, eave shadow, beam reach into the room, solar break-even")
def alt(lat, decl): return 90 - lat + decl
for city, lat in (("Red Deer", 52.27), ("Edmonton", 53.55), ("original 53 N", 53.0)):
    print(f"{city:14s} noon altitude: Dec 21 {alt(lat,-23.44):5.1f}  equinox {alt(lat,0):5.1f}  Jun 21 {alt(lat,23.44):5.1f}")
a_dec = alt(53.0, -23.44); a_jun = alt(53.0, 23.44); a_eq = alt(53.0, 0)
ok(abs(a_dec - 13.56) < 0.05, "noon altitude 13.6 deg at 53 N, Dec 21")
print("\neave projection e: shadow depth below the eave line = e x tan(altitude)")
for e in (0.5, 0.6, 1.0):
    print(f"  e = {e:.2f} m: Dec {e*math.tan(math.radians(a_dec))*100:5.1f} cm   equinox {e*math.tan(math.radians(a_eq))*100:5.1f} cm   Jun {e*math.tan(math.radians(a_jun))*100:5.1f} cm")
ok(abs(0.5 * math.tan(math.radians(a_dec)) * 100 - 12.1) < 0.2, "50 cm eave casts a 12 cm shadow in December (original 12 cm)")
ok(abs(1.0 * math.tan(math.radians(a_dec)) * 100 - 24.2) < 0.3, "1 m eave shades about 24 cm (original ~25)")
sh_jun = 0.5 * math.tan(math.radians(a_jun)) * 100
win_h, head = 120.0, 30.0
print(f"June noon: 50 cm eave shadow {sh_jun:.0f} cm below the eave; window head 30 cm below the eave, 120 cm tall -> shaded {max(0,min(win_h,sh_jun-head)):.0f} cm = {max(0,min(win_h,sh_jun-head))/win_h*100:.0f} % of the height")
# beam reach into the room
sill, headz = 0.9, 2.1
for a in (a_dec, a_eq):
    t = math.tan(math.radians(a))
    r1 = sill / t; r2 = headz / t
    far = 5.0
    print(f"altitude {a:4.1f} deg: beam through the sill reaches the floor {r1:4.1f} m from the south wall; through the head {r2:4.1f} m; at 5 m (north wall) the lit patch spans floor to {max(0, headz-far*t):.2f} m high (top), sill ray {sill-far*t:+.2f}")
ok(abs(sill / math.tan(math.radians(a_dec)) - 3.72) < 0.05, "sill ray lands 3.7 m in at the December noon sun")
print("\nbreak-even irradiance on the glass: gain = SHGC x I x A ; loss = A x dT / RSI")
for rsi, nm in ((0.17, "single"), (0.35, "double")):
    for shgc in (0.6, 0.75):
        for dt in (48.0, 30.0, 15.0):
            print(f"  {nm:6s} RSI {rsi}, SHGC {shgc}, dT {dt:2.0f} K: break-even {dt/(rsi*shgc):6.0f} W/m2 on the glass")
print("(SHGC 0.6-0.75 for clear double and single glass is ASSUMED; no irradiance data fetched. Test: if sun falls on the floor and the pane is warm to the hand, the window is gaining.)")
glass_pct = lambda a: a / 30.0 * 100
print(f"glass 7-10 % of 30 m2 = {0.07*30:.1f}-{0.10*30:.1f} m2; ceiling 12 % = {0.12*30:.1f} m2; original example 2 m2 = {glass_pct(2):.1f} %")

# shutter + glass
print("\nshutter RSI by thickness (original: 5 cm = R-4, 7.5 cm = R-5 to R-6, 10 cm = R-6 to R-8, 2 cm ~ R-2)")
for t_cm in (2, 5, 7.5, 10):
    rb = min(t_cm, 3.0) / 100 / K_WOOD          # two 15 mm board layers (3 cm of wood) once the shutter is thick enough
    core_t = max(0.0, t_cm / 100 - 0.03)
    lo = rb + core_t * 2.0 * 39.37 / R_PER_RSI   # core of shavings, R2/in
    hi = rb + core_t * 3.5 * 39.37 / R_PER_RSI   # core of wool, R3.5/in
    print(f"  {t_cm:4.1f} cm shutter: boards RSI {rb:.2f}; core R2-R3.5/in total RSI {lo:.2f}-{hi:.2f} = R-{R(lo):.1f} to R-{R(hi):.1f}")
r5_hi = min(5, 3.0) / 100 / K_WOOD + 0.02 * 3.5 * 39.37 / R_PER_RSI
ok(R(r5_hi) > 3.9, "a 5 cm shutter reaches R-4 only with wool-grade core (R3.5/in) and thin 15 mm boards; shavings core gives about R-3")
print("note: dead air gap behind the shutter adds about RSI 0.1-0.18 if tight; a gap that connects to the room by cracks adds nothing")
# glass behind shutter
glass_behind = RSI_IN + RSI_OUT + RSI_GAP
# with shutter on the inside, glass-side surface sits close to outdoors
Rtot = glass_behind + 0.70
T_glass_inner = TI - DT * (RSI_IN + 0.70) / Rtot
print(f"with an R-4 shutter shut over double glass: glass inner pane temperature about {T_glass_inner:.1f} C (any room air leaking behind the shutter frosts the glass)")

# ---------------------------------------------------------------- 9
sec("9. Doors and the vestibule (original s7)")
Q_open = 1.5   # m3 room air exchanged per opening without vestibule (ASSUMED)
for n in (10, 20, 50, 100):
    e_wh = Q_open * CP_AIR * DT * n
    print(f"  {n:3d} openings/day, {Q_open} m3 exchanged each: {e_wh:6.0f} Wh/day = {e_wh/24:5.0f} W average")
print("  ~100 W of vestibule saving (original) would need roughly 100 openings a day on this arithmetic; the original figure is flagged UNCERTAIN and may include cold-air draught at the door crack and snow/ice control")
vest = 1.2 * 1.2 * 2.0
print(f"vestibule 1.2 x 1.2 x 2.0 m = {vest:.1f} m3; at 1.2 x 1.5 m = {1.2*1.5*2.0:.1f} m3")
print(f"egress window 50 x 70 cm = {0.5*0.7:.2f} m2 (original minimum 0.35 m2, no side under 40 cm)")
ok(abs(0.5 * 0.7 - 0.35) < 1e-9, "50 x 70 cm exactly meets 0.35 m2")
print(f"door frame leaves 5 mm each side: gap area 5 mm x 5.8 m = {5.8*0.005*1e4:.0f} cm2 unfilled")

# ---------------------------------------------------------------- 10
sec("10. Thermal mass beside the stove (original s9.3)")
def mass_kwh(vol_m3, rho, cp_kj, dT): return vol_m3 * rho * cp_kj * dT / 3600
brick_vol = 0.10 * 1.0 * 1.8     # 10 cm thick, 1 m wide, 1.8 m tall
for dT in (20, 30, 40):
    print(f"  brick wall 10 cm x 1 m x 1.8 m ({brick_vol*1800:.0f} kg at 1,800 kg/m3, 0.84 kJ/kgK): swing {dT} K stores {mass_kwh(brick_vol,1800,0.84,dT):.2f} kWh")
e30 = mass_kwh(brick_vol, 1800, 0.84, 30)
print(f"  at design load {base['total']:.0f} W that is {e30*1000/base['total']*60:.0f} minutes of heat; at a mild-weather load of 600 W {e30*1000/600:.1f} h")
ok(e30 * 1000 / base["total"] < 1.5, "a one-wall brick screen stores about an hour (under 1.5 h) of design-cold load")
for lit in (100, 200):
    print(f"  water barrel {lit} L, swing 20 K: {mass_kwh(lit/1000, 1000, 4.18, 20):.2f} kWh")
print("  masonry heater: mass of 1,000 kg brick swing 40 K stores", f"{mass_kwh(1000/1800,1800,0.84,40):.1f} kWh; 2 kWh/h demand -> {mass_kwh(1000/1800,1800,0.84,40)/2:.1f} h")

# ---------------------------------------------------------------- 11
sec("11. Stove clearances (original s9.2) cross-checked")
clr = 36 * 2.54
print(f"36 in = {clr:.1f} cm (unlisted stove, to combustible wall; secondary sources, hearth.com forum excerpts); original 90 cm")
for red, nm in ((0.5, "50 % reduction (original 45 cm)"), (0.66, "66 % reduction (spaced sheet metal 25 mm gap, secondary source)")):
    print(f"  with shield, {nm}: {clr*(1-red):.0f} cm")
ok(abs(clr - 91.4) < 0.1, "36 in = 91.4 cm, original 90 cm rounds it down by 1.4 cm")
ok(abs(clr * 0.5 - 45.7) < 0.1, "50 % of 36 in = 45.7 cm: original 45 cm is slightly less (1.2 %), use 46 cm")
print("pipe: single wall 18 in = 45.7 cm in the same sources family; original 45 cm; use 46 cm")
print("ceiling 1.2 m, hearth 10 cm: not independently checked")
# ---------------------------------------------------------------- 12
sec("12. Temperature through the wall at design cold, and where the 0 C and dew-point planes fall")
def profile(layers, label):
    # layers: list of (name, rsi, thickness_mm); films included first and last
    tot = RSI_IN + RSI_OUT + sum(r for _, r, _ in layers)
    q = DT / tot
    T = TI - q * RSI_IN
    print(f"{label}: total RSI {tot:.2f} (R-{R(tot):.1f}), heat flow {q:.2f} W/m2; room-surface {T:.1f} C")
    pos = 0.0
    out = []
    for name, r, t in layers:
        T_in = T
        T = T - q * r
        out.append((name, pos, pos + t, T_in, T))
        print(f"   {name:28s} {pos:6.0f}-{pos+t:6.0f} mm   {T_in:7.1f} C -> {T:7.1f} C")
        pos += t
    return out
board = 0.02 / K_WOOD
fill = 0.30 / IN * 2.0 / R_PER_RSI
outB = profile([("inner boards 20 mm", board, 20), ("shavings fill 300 mm", fill, 300), ("outer boards 20 mm", board, 20)], "B double-stud, shavings R2/in, unsettled")
fill_s = fill * 0.85
outBs = profile([("inner boards 20 mm", board, 20), ("shavings fill 255 mm (settled)", fill_s, 255), ("outer boards 20 mm", board, 20)], "B settled 15 %")
# depth into fill at which T = 0 C and T = dew point of 35 % room air
T_in_fill = outB[1][3]; T_out_fill = outB[1][4]
for lab, Tx in (("0 C plane", 0.0), ("frost point of 35 % RH air", dewpoint(15, 0.35)), ("frost point of 50 % RH air", dewpoint(15, 0.50))):
    frac = (T_in_fill - Tx) / (T_in_fill - T_out_fill)
    print(f"   {lab} ({Tx:.1f} C): {frac*300:.0f} mm into the 300 mm fill from the room side")
ok(70 < (T_in_fill - dewpoint(15, 0.35)) / (T_in_fill - T_out_fill) * 300 < 100, "35 % RH frost point lies about 85 mm into the fill: any moist air that gets past the inner 85 mm freezes in the fill")
outA = profile([("log wood 250 mm", 0.25 / K_WOOD, 250)], "A log wall 25 cm (chinking ignored)")
outC = profile([("clay plaster 25 mm", 0.025 / 0.8, 25), ("bale 450 mm at R1.5/in", 0.45 / IN * 1.5 / R_PER_RSI, 450), ("clay/lime plaster 25 mm", 0.025 / 0.8, 25)], "C straw bale, low R")
print("clay plaster k 0.8 W/mK is ASSUMED, not fetched.")
# ---------------------------------------------------------------- 13
sec("13. Cold-cup dew-point test: room RH from the cup temperature at which dew or frost first forms")
print("RH = es(dew point) / es(air temp). Rows: dew point; columns: room air temperature.")
air_ts = (12, 15, 18, 21)
print("dew pt " + "".join(f"{t:>8d} C" for t in air_ts))
for td in (-10, -5, -2, 0, 2, 4, 6, 8, 10):
    print(f"{td:5d} C" + "".join(f"{es(td)/es(t)*100:9.0f} %" for t in air_ts))
ok(abs(es(-0.3) / es(15) - 0.35) < 0.01, "dew point -0.3 C at 15 C air is 35 % RH")
ok(abs(es(7.3) / es(15) - 0.60) < 0.01, "dew point 7.3 C at 15 C air is 60 % RH")
print("thermometer check before use: ice water slush 0 C, boiling water 100 C minus 1 C per 300 m of altitude (planning)")
print("\nALL CHECKS PASSED")
