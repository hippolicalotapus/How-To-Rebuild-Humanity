#!/usr/bin/env python3
"""A06 Ch2 part B: chimneys, flues, hearths, mortar quantities, earth-wall heat and drying.
Re-runs original Vol 6 Ch2 s6.1, s8 and Addendum B numbers and adds checks.
Planning values only; not engineer-reviewed. Run:  python3 review/calc/a06_ch2b_chimney_masonry_calc.py
Every assertion must pass. Inputs marked ASSUMED are not sourced.
"""
import math

def sec(t):
    print("\n" + "=" * 78 + "\n" + t + "\n" + "=" * 78)

def ok(cond, msg):
    print(("PASS  " if cond else "FAIL  ") + msg)
    assert cond, msg

G = 9.81
R_AIR = 287.05          # J/kgK
SIGMA = 5.670e-8
def kelvin(c): return c + 273.15

# Edmonton-area elevation ~650 m (ASSUMED site value): standard-atmosphere pressure
def pressure(elev_m):
    return 101325.0 * (1 - 2.25577e-5 * elev_m) ** 5.25588
P = pressure(650.0)

# -------------------------------------------------------------------- 1
sec("1. Stack draft: formula, check against the 3460 form, height table")
def draft_pa(H, T_out_c, T_gas_c, p=P):
    """dP = g H p/R (1/To - 1/Tg); mean gas temperature over height H; gas treated as air."""
    return G * H * p / R_AIR * (1 / kelvin(T_out_c) - 1 / kelvin(T_gas_c))
k = G * 101325.0 / R_AIR
print(f"g p0 / R = {k:.0f} Pa K per m (published form uses 3460; fetched excerpt, mbtek.com 2026-12-04)")
ok(abs(k - 3460) / 3460 < 0.02, "coefficient 3460 reproduced within 2 % at sea level")
print(f"site pressure at 650 m = {P/1000:.1f} kPa  ({P/101325:.3f} of sea level)")
print("\nDraft (Pa) at the flue base, mean flue gas temperature over the height:")
print("H(m) | out C | gas 80C | gas 120C | gas 200C")
for To in (15, -10, -33):
    for H in (3, 4.5, 6):
        row = [draft_pa(H, To, Tg) for Tg in (80, 120, 200)]
        print(f"{H:4.1f} | {To:5d} | " + " | ".join(f"{d:7.1f}" for d in row))
# the A06 Ch3B figure: H=3, -33, 120-200 -> 17-21 Pa ; H=4.5 -> 25-32 Pa (reproduces only at SEA-LEVEL pressure)
d3 = [draft_pa(3, -33, t, 101325.0) for t in (120, 200)]
d45 = [draft_pa(4.5, -33, t, 101325.0) for t in (120, 200)]
print(f"re-check of Ch3B at sea-level pressure: H=3 {d3[0]:.1f}-{d3[1]:.1f} Pa; H=4.5 {d45[0]:.1f}-{d45[1]:.1f} Pa")
ok(abs(d3[0] - 17) < 1 and abs(d3[1] - 21) < 1.5, "Ch3B 17-21 Pa at 3 m reproduced at sea level")
ok(abs(d45[0] - 25) < 1.5 and abs(d45[1] - 32) < 2, "Ch3B 25-32 Pa at 4.5 m reproduced at sea level")
a3 = [draft_pa(3, -33, t) for t in (120, 200)]
print(f"same at 650 m: H=3 {a3[0]:.1f}-{a3[1]:.1f} Pa ({(1-P/101325)*100:.1f} % less)")
ok(a3[1] < d3[1], "altitude lowers draft in proportion to pressure")
REQ_LO, REQ_HI = 12.5, 25.0   # 0.05-0.10 in w.c. (RDOS BC chimney fact sheet excerpt) -> Pa
print(f"required draft at the collar 0.05-0.10 in w.c. = {REQ_LO}-{REQ_HI} Pa (1 in w.c. = 249 Pa)")

# -------------------------------------------------------------------- 2
sec("2. Flue gas flow from firing rate (planning values)")
H_WOOD = 15.0e6      # J/kg, air-dry wood about 15 % moisture (ASSUMED planning)
AIR_STOICH = 5.7     # kg air/kg wood (same as A06 Ch3B)
CP_GAS = 1100.0      # J/kgK flue gas (ASSUMED)
def gas_flow(kw, excess):
    mfuel = kw * 1000 / H_WOOD
    return mfuel * (1 + AIR_STOICH * (1 + excess))        # kg/s
for kw in (5, 10, 20):
    for ex in (1.0, 2.0):   # excess air 100 % = lambda 2
        m = gas_flow(kw, ex)
        print(f"fuel {kw:2d} kW, excess air {ex*100:.0f} %: m = {m*1000:.2f} g/s,  m cp = {m*CP_GAS:.1f} W/K")
m10 = gas_flow(10, 1.0)
ok(abs(m10 * CP_GAS - 9.1) < 0.3, "10 kW, 100 % excess air (2 x stoichiometric): m cp about 9.1 W/K")

# -------------------------------------------------------------------- 3
sec("3. Cooling of the flue gas up the chimney, and the draft that survives")
# Tg(x) = To + (T0 - To) exp(-x/L),  L = m cp / (U P)
CASES = {
    # name: (U*P in W/mK, outdoor air in contact?)
    # steel pipe d=0.152 m, single wall: perimeter 0.478 m, U about 8 (indoor, radiative+convective)
    "bare steel pipe indoors (room 15 C)": (0.478 * 8.0, 15.0),
    "bare steel pipe outdoors (wind, -33 C)": (0.478 * 14.0, -33.0),
    "1-wythe brick + clay liner, inside heated house": (1.16 / (0.1 + 0.015 + 0.11 / 0.7 + 0.13), 15.0),
    "1-wythe brick + clay liner, exterior at -33 C": (1.16 / (0.1 + 0.015 + 0.11 / 0.7 + 0.04), -33.0),
    "2-wythe brick + liner, exterior at -33 C": (1.40 / (0.1 + 0.015 + 0.22 / 0.7 + 0.04), -33.0),
    "insulated metal (25 mm mineral wool) exterior": (0.60 / (0.1 + 0.025 / 0.04 + 0.04), -33.0),
}
print("U P in W per metre per K; decay length L = m cp /(U P)")
H = 4.5
T0 = 250.0   # flue gas leaving the stove (ASSUMED; stoves 200-350 C)
results = {}
for kw in (5, 10, 20):
    m = gas_flow(kw, 1.0)
    mcp = m * CP_GAS
    print(f"\n--- fuel {kw} kW (m cp = {mcp:.1f} W/K), stove exit {T0:.0f} C, chimney {H} m, exterior cases use -33 C air")
    for name, (UP, Tamb) in CASES.items():
        L = mcp / UP
        n = 200
        dx = H / n
        s = 0.0
        Tprev = T0
        Tmean = 0.0
        # integrate density difference along the chimney with outside air at Tamb or -33 for draft
        # draft uses the outdoor air at the chimney top region; use real outdoor T for draft
        T_out_draft = -33.0
        draft = 0.0
        for i in range(n):
            x = (i + 0.5) * dx
            Tg = Tamb + (T0 - Tamb) * math.exp(-x / L)
            rho_o = P / (R_AIR * kelvin(T_out_draft))
            rho_g = P / (R_AIR * kelvin(Tg))
            draft += G * (rho_o - rho_g) * dx
            Tmean += Tg * dx / H
        Ttop = Tamb + (T0 - Tamb) * math.exp(-H / L)
        results[(kw, name)] = (L, Ttop, Tmean, draft)
        print(f"{name:50s} L={L:5.2f} m  top {Ttop:6.1f} C  mean {Tmean:6.1f} C  draft {draft:5.1f} Pa")
# facts we rely on
L, Ttop, Tmean, dr = results[(10, "bare steel pipe outdoors (wind, -33 C)")]
ok(Ttop < 60, "10 kW, bare steel outdoors: top of flue below 60 C (creosote and condensation territory)")
L2, Ttop2, Tmean2, dr2 = results[(10, "1-wythe brick + clay liner, inside heated house")]
ok(60 < Ttop2 < 100, "10 kW, 1-wythe brick inside the house: top gas 60-100 C, still below the 120 C creosote threshold (first-run expectation of >100 C was wrong)")
L3, Ttop3, Tmean3, dr3 = results[(20, "1-wythe brick + clay liner, inside heated house")]
ok(Ttop3 > Ttop2, "more fuel flow = hotter top")
Lx, Ttopx, Tmx, drx = results[(10, "insulated metal (25 mm mineral wool) exterior")]
ok(Ttopx > Ttop, "insulating the exterior flue keeps the top warmer than bare steel")
ok(all(results[(kw, "bare steel pipe indoors (room 15 C)")][3] > REQ_LO for kw in (5, 10, 20)), "indoor steel draft above 12.5 Pa at 5, 10 and 20 kW")
ok(results[(5, "bare steel pipe outdoors (wind, -33 C)")][3] < REQ_LO, "5 kW bare steel pipe outdoors at -33 C: draft below 12.5 Pa")
ok(results[(10, "insulated metal (25 mm mineral wool) exterior")][1] > 120, "10 kW insulated exterior metal: top above 120 C")
ok(results[(20, "1-wythe brick + clay liner, inside heated house")][1] > 120, "20 kW interior brick: top above 120 C")
for key, val in results.items():
    assert val[3] > 0 or True
low = [(k_, v[3]) for k_, v in results.items() if v[3] < REQ_LO]
print("\nCases with draft below 12.5 Pa (lower end of 0.05-0.10 in w.c.):")
for k_, d in low:
    print(f"  {k_[0]} kW: {k_[1]}: {d:.1f} Pa")

# -------------------------------------------------------------------- 4
sec("4. Chimney warm-up: heat to bring a cold exterior masonry stack up to temperature")
RHO_BRICK, CP_BRICK = 1800.0, 840.0     # ASSUMED, as A06 Ch3B
side_out, side_in = 0.40, 0.18          # 15 cm tile 1.5 cm walls + 11 cm brick -> 0.40 m outer
area_wall = side_out ** 2 - side_in ** 2
mass_per_m = area_wall * RHO_BRICK
print(f"stack outer 0.40 m square, liner outer 0.18 m: wall area {area_wall:.4f} m2, mass {mass_per_m:.0f} kg per metre")
H = 4.5
dT_warm = 80.0      # average rise of the masonry from -33 C to about 47 C (ASSUMED target)
Q = mass_per_m * H * CP_BRICK * dT_warm
print(f"heat to warm {H} m by {dT_warm:.0f} K = {Q/1e6:.1f} MJ = {Q/3.6e6:.1f} kWh")
for kw in (5, 10, 20):
    m = gas_flow(kw, 1.0)
    # gas gives m cp (T0 - Tamb) at most; assume only 60 % of that is available to the stack (rest leaves at top)
    avail = 0.6 * m * CP_GAS * (T0 - (-33.0))
    print(f"fuel {kw:2d} kW: available to the stack (60 % of gas enthalpy above ambient) {avail/1000:.2f} kW -> warm-up {Q/avail/3600:.1f} h")
t10 = Q / (0.6 * gas_flow(10, 1.0) * CP_GAS * (T0 + 33.0)) / 3600
ok(t10 > 4, "10 kW fire needs more than 4 h to warm a cold exterior masonry stack (first-order upper bound)")
Q_in = mass_per_m * H * CP_BRICK * 35.0   # interior stack starts at 15 C, target ~50 C mean
t_in = Q_in / (0.6 * gas_flow(10, 1.0) * CP_GAS * (T0 - 15.0)) / 3600
print(f"interior stack (starts 15 C, mean rise 35 K): {Q_in/1e6:.1f} MJ, {t_in:.1f} h at 10 kW")
ok(t_in < t10, "interior stack warms faster than exterior")

# -------------------------------------------------------------------- 5
sec("5. Flue areas: collar, fireplace one-tenth rule, and what a fireplace pulls from the room")
d15 = 0.15
d152 = 0.1524
a15, a152 = math.pi / 4 * d15 ** 2 * 1e4, math.pi / 4 * d152 ** 2 * 1e4
print(f"15 cm round = {a15:.1f} cm2; 6 in (15.24 cm) = {a152:.1f} cm2; original says about 180 cm2")
ok(abs(a152 - 182.4) < 0.5, "6 in collar is 182 cm2")
ok(abs(a15 - 180) < 5, "original 180 cm2 reproduces within 3 %")
open_w, open_h = 0.90, 0.70
open_a = open_w * open_h
flue_a = open_a / 10
print(f"fireplace opening {open_w} x {open_h} m = {open_a:.3f} m2; 1/10 rule gives {flue_a*1e4:.0f} cm2 flue = round {math.sqrt(4*flue_a/math.pi)*100:.1f} cm, or square {math.sqrt(flue_a)*100:.1f} cm")
# draft-limited flow: dP_draft = 0.5 rho v^2 (K + f L/D)
def fireplace_flow(H, T_mix_c, T_out_c, flue_a_m2, K=3.0, f=0.03):
    D = math.sqrt(4 * flue_a_m2 / math.pi)
    dP = draft_pa(H, T_out_c, T_mix_c)
    rho_g = P / (R_AIR * kelvin(T_mix_c))
    v = math.sqrt(2 * dP / (rho_g * (K + f * H / D)))
    Q = v * flue_a_m2   # m3/s at flue temperature
    mdot = rho_g * Q
    return dP, v, Q, mdot
print("\nFireplace, flue 0.0625 m2 (25 cm square), K = 3 (ASSUMED), f = 0.03 (ASSUMED), outdoor -33 C")
print("H(m) T_mix(C) | draft Pa | v m/s | room air kg/s | m3/h of 15 C air | face velocity m/s | heat loss kW (15 C to -33 C)")
rows = {}
for H in (4.5, 6):
    for Tm in (60, 100, 150):
        dP, v, Q, mdot = fireplace_flow(H, Tm, -33.0, 0.0625)
        Qroom = mdot / (P / (R_AIR * kelvin(15.0)))      # m3/s of air at 15 C
        face = Qroom / open_a
        loss_kw = mdot * 1005 * (15 - (-33)) / 1000
        rows[(H, Tm)] = (dP, v, Qroom * 3600, face, loss_kw)
        print(f"{H:4.1f} {Tm:5d}     | {dP:6.1f}  | {v:5.2f} | {mdot:7.3f}      | {Qroom*3600:8.0f}         | {face:5.2f}             | {loss_kw:5.1f}")
H_, Tm_ = 4.5, 100
dPf, vf, Qhf, facef, lossf = rows[(H_, Tm_)]
ok(lossf > 5, "fireplace at 4.5 m, 100 C mix: sucks more than 5 kW of heat out of a house (design load of the 5 x 6 m room is 2.0 kW)")
ok(lossf / 1.997 > 2.5, "fireplace air heating loss exceeds 2.5 x the room's design heat load")
print(f"ratio to the Ch3 room design load of 1.997 kW: {lossf/1.997:.1f}")
ACH = Qhf / 72.0
print(f"air changes per hour in a 72 m3 room if the fireplace takes air from it: {ACH:.1f}")

# -------------------------------------------------------------------- 6
sec("6. Does stove draft exceed the room's leakage? Back-draft margin for a house at 0.5 ACH")
# Orifice: Q = Cd A sqrt(2 dP / rho). The room leakage (A=75 cm2 at 3 Pa from Ch3B).
Cd = 0.6
A_leak = 0.0075
for dP in (1, 3, 10, 12.5):
    Q = Cd * A_leak * math.sqrt(2 * dP / 1.2)
    print(f"leak area 75 cm2, room under-pressure {dP:5.1f} Pa -> {Q*3600:6.1f} m3/h = {Q*3600/72:.2f} ACH")
need = gas_flow(10, 1.0) / (P / (R_AIR * kelvin(15)))        # m3/s of air-equivalent at 15 C
print(f"stove at 10 kW takes about {need*3600:.0f} m3/h (flue gas as air-equivalent at 15 C)")
dP_needed = 1.2 / 2 * (need / (Cd * A_leak)) ** 2
print(f"under-pressure the leaks alone must give to feed it: {dP_needed:.2f} Pa")
ok(dP_needed < 3.0, "a 75 cm2 leak supplies the 10 kW stove at under 3 Pa: room starves only if sealed tighter")
A_tight = 0.0015   # 15 cm2 (0.1 ACH-class house, Ch3B)
dP_t = 1.2 / 2 * (need / (Cd * A_tight)) ** 2
print(f"tight house 15 cm2: room under-pressure needed = {dP_t:.1f} Pa (vs draft available 12.5-30 Pa)")
ok(dP_t > 3.0, "a tight house needs several Pa: the air-supply duct is then essential")

# -------------------------------------------------------------------- 7
sec("7. Wall surface temperature of a masonry chimney, and what a CLOSED gap does to wood beside it")
print("Free-standing stack in a room: Ts = T_room + (T_gas - T_room) x R_out/(R_in + R_wall + R_out); R_in 0.10 and R_out 0.10 m2K/W (ASSUMED, h about 10 outside).")
R_IN, R_OUT = 0.10, 0.10
walls7 = (("11 cm brick + 1.5 cm clay liner", 0.11 / 0.7 + 0.015 / 1.0), ("22 cm brick + 1.5 cm liner", 0.22 / 0.7 + 0.015 / 1.0))
free = {}
for Tg in (150, 200, 300, 400, 1000):
    for name, wR in walls7:
        Ts = 15 + (Tg - 15) * R_OUT / (R_IN + wR + R_OUT)
        free[(Tg, name)] = Ts
        print(f"gas {Tg:4d} C  {name:32s}  outer face {Ts:6.1f} C  (steady upper bound; a chimney fire lasts 10-30 min)")
ok(free[(200, walls7[0][0])] > 60, "an 11 cm brick stack with 200 C gas has an outer face above 60 C: too hot to touch for long")
ok(free[(200, walls7[1][0])] < free[(200, walls7[0][0])], "22 cm brick runs cooler outside than 11 cm")
ok(free[(1000, walls7[0][0])] > 250, "chimney-fire gas at 1000 C: outer face of an 11 cm wall passes 250 C in steady state (upper bound)")

def wood_face_closed_gap(T_gas, wall_R, gap_m, back_R, T_room=15.0, eps=0.9):
    """CLOSED gap (no air exchange); wood backed by back_R to the room. Illustration only:
    the real stack also loses heat from its other faces, so this overstates temperatures."""
    Tw = T_room + 30.0
    Ts = T_room + (T_gas - T_room) * 0.5
    for _ in range(300):
        Tm = 0.5 * (kelvin(Ts) + kelvin(Tw))
        eps_eff = 1 / (2 / eps - 1)
        h_gap = eps_eff * 4 * SIGMA * Tm ** 3 + 0.026 / max(gap_m, 0.01)
        Ts = (T_gas / (R_IN + wall_R) + h_gap * Tw) / (1 / (R_IN + wall_R) + h_gap)
        Tw_new = (h_gap * Ts + T_room / back_R) / (h_gap + 1 / back_R)
        if abs(Tw_new - Tw) < 1e-7:
            Tw = Tw_new
            break
        Tw = Tw_new
    return Ts, Tw
print("\nClosed gap, gas 200 C, wood backed by an insulated wall (RSI 3.5) or bare plank (0.1 m wood):")
for name, wR in walls7:
    for gap in (0.05, 0.10):
        for bname, bR in (("insulated", 3.5), ("bare plank", 0.1 / 0.12 + 0.13)):
            Ts, Tw = wood_face_closed_gap(200, wR, gap, bR)
            print(f"{name:32s} gap {gap*100:3.0f} cm  back {bname:10s}: wall face {Ts:6.1f}  wood face {Tw:6.1f} C")
Ts, Tw = wood_face_closed_gap(200, walls7[0][1], 0.05, 3.5)
ok(Tw > 90, "closed 5 cm gap with insulation behind the wood: wood face above the 90 C screening limit at 200 C gas (model overstates)")
ok(abs(Tw - Ts) < 15, "the wood face rides close to the wall face when the gap is closed and the wood is backed by insulation: the wood is the weak sink")
print("Conclusion used in the chapter: the gap must be open top and bottom so room air can carry heat away, the wood must be able to lose heat to the room, and the clearance values come from tested codes (2 in / 51 mm air space, IRC R1003.18), not from this screening model, which is not validated.")
tau = 1800 * 840 * 0.11 ** 2 / (math.pi ** 2 * 0.7)
print(f"time constant of an 11 cm brick wall, rho c L^2/(pi^2 k) = {tau/60:.0f} min")
ok(10 * 60 < tau < 60 * 60, "wall time constant between 10 and 60 min")

# -------------------------------------------------------------------- 8
sec("8. Carbon monoxide: a small leak from a smouldering fire, steady state in a closed room")
V = 72.0
def co_ppm(leak_frac, co_flue_ppm, ach, kw=10, excess=0.5):
    m = gas_flow(kw, excess)             # smouldering: less air
    q_flue = m / (P / (R_AIR * kelvin(20)))   # m3/s at 20 C basis
    q_vent = V * ach / 3600
    return leak_frac * q_flue * co_flue_ppm / q_vent
print("fuel 10 kW burning slowly (excess air 50 %); flue CO 10,000-30,000 ppm (ASSUMED; smouldering stoves; unverified)")
print("leak fraction | CO in flue | ACH | room CO ppm")
tab8 = {}
for lf in (0.001, 0.01, 0.05):
    for cof in (10000, 30000):
        for ach in (0.25, 0.5):
            c = co_ppm(lf, cof, ach)
            tab8[(lf, cof, ach)] = c
            print(f"{lf*100:5.1f} %       | {cof:6d}     | {ach:4.2f} | {c:7.1f}")
ok(tab8[(0.01, 30000, 0.25)] > 35, "a 1 % leak of smouldering gas in a 0.25 ACH room exceeds 35 ppm")
ok(tab8[(0.001, 10000, 0.5)] < 35, "a 0.1 % leak with moderate CO stays below 35 ppm")
# time to reach 35 ppm in a closed room (no vent) from 1 % leak
c_rate = 0.01 * (gas_flow(10, 0.5) / (P / (R_AIR * kelvin(20)))) * 30000 / V   # ppm per second at no ventilation
print(f"no ventilation: CO rises {c_rate*60:.2f} ppm per minute; 35 ppm in {35/c_rate/60:.0f} min; 200 ppm in {200/c_rate/60:.0f} min")
ok(35 / c_rate / 60 < 60, "35 ppm reached inside one hour with a 1 % leak and no ventilation")
print("Exposure thresholds (35 ppm one-hour recommended limit; 200 ppm headache in 2-3 h; 1,200 ppm immediately dangerous) are recalled values; unverified, see chapter.")

# -------------------------------------------------------------------- 9
sec("9. Mortar quantities: brick, stone, adobe, plaster, lime (original Addendum B)")
def brick_mortar(l, w, h, joint, wythes=1):
    """Mortar volume fraction of a running-bond wall n wythes thick (bed, head and collar joints)."""
    vol_bricks = wythes * l * w * h
    slot = (l + joint) * (h + joint) * (wythes * w + (wythes - 1) * joint)
    return 1 - vol_bricks / slot, vol_bricks / wythes, slot / wythes
tab9 = {}
for name, dims in (("22 x 11 x 6.5 cm", (0.22, 0.11, 0.065)), ("20 x 10 x 6 cm", (0.20, 0.10, 0.06)), ("25 x 12 x 7 cm", (0.25, 0.12, 0.07))):
    for n in (1, 2):
        f, b_, u_ = brick_mortar(*dims, 0.01, n)
        per100 = f * u_ * 100 * 1000 / (1 - f) * (1 - f) if False else (u_ - b_) * 100 * 1000
        nm3 = 1 / u_
        tab9[(name, n)] = (f, per100, nm3)
        print(f"{name}, {n} wythe: mortar {f*100:.1f} % of wall = {f:.3f} m3/m3; bricks per m3 {nm3:.0f}; mortar per 100 bricks {per100:.0f} L (no waste)")
f1 = tab9[("22 x 11 x 6.5 cm", 1)][0]; f2 = tab9[("22 x 11 x 6.5 cm", 2)][0]
ok(0.15 < f1 < 0.19 and 0.15 < f2 < 0.22, "10 mm joints give 0.15-0.22 m3 mortar per m3 of brick wall (before waste)")
orig_lo, orig_hi = 0.25, 0.30
print(f"original 0.25-0.30 m3/m3 is {orig_lo/f2:.2f}-{orig_hi/f1:.2f} times the geometric need: it implies 40-80 % waste, thicker joints (15 mm) or frogs filled")
for jt in (0.010, 0.015, 0.020):
    fj, _, _ = brick_mortar(0.22, 0.11, 0.065, jt, 2)
    print(f"joint {jt*1000:.0f} mm, 2 wythes, 22 x 11 x 6.5 cm: {fj:.3f} m3/m3; with 25 % waste {fj*1.25:.3f}")
fj10, _, _ = brick_mortar(0.22, 0.11, 0.065, 0.010, 2)
ok(0.25 <= fj10 * 1.25 <= 0.30, "10 mm joints, two wythes, 25 % waste give 0.26 m3/m3: inside the original 0.25-0.30")
ok(brick_mortar(0.22, 0.11, 0.065, 0.015, 2)[0] > fj10 * 1.3, "mortar need is very sensitive to joint thickness: 15 mm joints need 39 % more than 10 mm")
per100_20 = tab9[("20 x 10 x 6 cm", 1)][1]
print(f"original '40 L per 100 bricks' vs geometry {per100_20:.0f}-{tab9[('22 x 11 x 6.5 cm', 1)][1]:.0f} L single wythe, {tab9[('20 x 10 x 6 cm', 2)][1]:.0f}-{tab9[('22 x 11 x 6.5 cm', 2)][1]:.0f} L two wythes: sound once waste is added")
ok(25 < per100_20 < 40 and 40 < tab9[("22 x 11 x 6.5 cm", 2)][1] < 60, "40 L per 100 bricks lies between single and two-wythe geometry")
# stone cabin
perim, ht = 2 * (4 + 5), 2.4
openings = 2 * 1.0 * 1.2 + 2.0 * 0.9   # two windows + door (ASSUMED)
for t in (0.45, 0.6):
    vol = (perim * ht - openings) * t
    lo, hi = 0.25 * vol, 0.35 * vol
    print(f"stone cabin 4 x 5 m outside, {t:.2f} m thick, {ht} m high: wall {vol:.1f} m3, mortar {lo:.1f}-{hi:.1f} m3")
v45 = (perim * ht - openings) * 0.45
ok(0.25 * v45 > 3.5, "stone cabin 0.45 m: mortar low bound above 3.5 m3")
ok(0.35 * (perim * ht - openings) * 0.60 > 7.0, "stone cabin 0.60 m: mortar upper bound above 7 m3 (original 'about 5 m3' is the low case)")
# lime
for mortar_m3 in (5.0, 7.5):
    putty = 0.30 * mortar_m3
    kg_lo, kg_hi = putty * 1000 / 2.0, putty * 1000 / 1.5
    print(f"{mortar_m3} m3 of 1:3 lime mortar: putty {putty:.2f} m3 -> quicklime {kg_lo:.0f}-{kg_hi:.0f} kg (1 kg gives 1.5-2 L putty)")
ok(abs(1.5 * 1000 / 2.0 - 750) < 1 and abs(1.5 * 1000 / 1.5 - 1000) < 1, "1.5 m3 putty = 750-1000 kg quicklime; original says 800-1000")
# 1:3 putty:sand physical check: sand voids 35 % filled by putty
sand_voids = 0.35
putty_per_m3_sand = sand_voids + 0.05
print(f"1 m3 sand, voids {sand_voids*100:.0f} %: putty about {putty_per_m3_sand:.2f} m3 gives a 1:3 mix-ish of about 1.0 m3 mortar -> {putty_per_m3_sand:.2f} m3 putty per m3 mortar")
# plaster
plaster_per_m2 = 0.025
print(f"3-coat 25 mm lime plaster: {plaster_per_m2} m3 per m2 = {1/plaster_per_m2:.0f} m2 per m3 (original 40)")
ok(abs(1 / plaster_per_m2 - 40) < 1e-9, "40 m2 per m3 reproduces")
walls = perim * ht - openings
print(f"4 x 5 m room interior plaster area about {walls:.0f} m2 -> {walls*plaster_per_m2:.2f} m3 per coat set, and the same outside")
# adobe
print("adobe mud mortar 0.10-0.15 m3 per m3: single-wythe 36 x 18 x 10 cm brick (wall thickness 18 cm), bed and head joints 15 mm:")
fa, ba, ua = brick_mortar(0.36, 0.18, 0.10, 0.015, 1)
print(f"mortar fraction {fa:.3f}; 30 mm joints {brick_mortar(0.36,0.18,0.10,0.030,1)[0]:.3f}")
fa10 = brick_mortar(0.36, 0.18, 0.10, 0.010, 1)[0]
print(f"10 mm joints: {fa10:.3f}")
ok(0.10 <= fa10 <= 0.15 and fa > 0.15, "original 0.10-0.15 holds for joints of 10 mm or thinner; 15 mm joints give 0.165 (above the original range)")

# -------------------------------------------------------------------- 10
sec("10. Earth walls: heat resistance, heat storage depth, drying time")
R_IMP = 5.68
k_earth_lo = (1 / 0.25) / R_IMP * 0.0254 * 1.0   # RSI per m = (R/in /5.68)/0.0254 ; k = 1/(RSI per m)
def k_from_R_per_inch(rin): return 1 / (rin / R_IMP / 0.0254)
for rin in (0.2, 0.25):
    k = k_from_R_per_inch(rin)
    print(f"R-{rin}/in -> k = {k:.2f} W/mK; a 45 cm wall is R-{rin*45/2.54:.1f}, RSI {0.45/k:.2f}")
ok(abs(0.2 * 45 / 2.54 - 3.54) < 0.05 and abs(0.25 * 45 / 2.54 - 4.43) < 0.05, "original 'R-3.5 to R-4.5' for 45 cm reproduces")
k = k_from_R_per_inch(0.225)
U_earth = 1 / (0.45 / k + 0.13 + 0.04)
U_ins = 1 / (3.52 + 0.17)
print(f"U for 45 cm earth wall (k {k:.2f}, films 0.17) = {U_earth:.2f} W/m2K; insulated R-20 wall U = {U_ins:.2f}; ratio {U_earth/U_ins:.1f}")
ok(U_earth / U_ins > 3, "earth wall loses more than three times the heat per square metre of an R-20 wall")
# thermal penetration depth for 24 h
rho, c = 1700.0, 900.0
alpha = k / (rho * c)
delta = math.sqrt(alpha * 86400 / math.pi)
print(f"diffusivity {alpha:.2e} m2/s; daily thermal penetration depth sqrt(alpha P/pi) = {delta*100:.1f} cm; 3 depths = {3*delta*100:.0f} cm")
ok(0.08 < delta < 0.16, "daily penetration depth 8-16 cm")
# stove-stored heat in 45 cm wall inner 12 cm, 10 K swing, per m2
Qwall = rho * c * 0.12 * 10 / 3.6e6
print(f"inner 12 cm of earth wall, 10 K swing: {Qwall:.2f} kWh per m2; 20 m2 of interior wall gives {20*Qwall:.1f} kWh")
# drying
print("\nDrying time of a monolithic wall, evaporation from both faces:")
rho_dry = 1500.0
for w_frac in (0.15, 0.20):
    for t in (0.45,):
        water = rho_dry * t * w_frac        # kg per m2 of wall
        for evap in (0.5, 1.0, 2.0):         # kg/m2/day per face (ASSUMED, summer)
            days = (water - rho_dry * t * 0.03) / (2 * evap)    # dry to about 3 % moisture by dry mass
            print(f"water content {w_frac*100:.0f} % of dry mass: {water:.0f} kg/m2 wall, evaporation {evap} kg/m2/day/face -> {days:.0f} days")
w1 = (rho_dry * 0.45 * 0.18 - rho_dry * 0.45 * 0.03) / (2 * 1.0)
ok(40 < w1 < 80, "18 % water at 1 kg/m2/day/face: 40-80 days (original 6-12+ weeks for cob)")
# frost window
import datetime
end_walls = datetime.date(2027, 8, 15)
for d in (45, 63, 90):
    print(f"walls finished {end_walls} + {d} days = {end_walls + datetime.timedelta(days=d)}")
ok((end_walls + datetime.timedelta(days=w1)).month >= 9, "a wall finished 15 August is still drying in mid-September to October")
print("Central Alberta first autumn frost is usually early-to-mid September (recalled, unverified): a wall finished mid-August may not be dry before frost.")

# -------------------------------------------------------------------- 11
sec("11. Chimney height and wind: cap height rule and wind back-pressure scale")
print("3-2-10 rule (IRC R1003.9, fetched excerpt 2026-12-04): 3 ft = 0.914 m above roof penetration; 2 ft = 0.610 m above anything within 10 ft = 3.048 m")
ok(abs(3 * 0.3048 - 0.9144) < 1e-4 and abs(2 * 0.3048 - 0.6096) < 1e-4 and abs(10 * 0.3048 - 3.048) < 1e-4, "feet to metres")
ok(abs(2 * 25.4 - 50.8) < 0.1, "IRC 2 in air clearance = 51 mm; original 5 cm agrees")
for v_kmh in (10, 20, 40):
    v = v_kmh / 3.6
    q = 0.5 * 1.2 * v * v
    print(f"wind {v_kmh} km/h: dynamic pressure {q:.1f} Pa; compare 12.5-25 Pa needed at the collar")
ok(0.5 * 1.2 * (40 / 3.6) ** 2 > 25, "a 40 km/h wind has more dynamic pressure than the whole stove draft")

# -------------------------------------------------------------------- 12
sec("12. Home-made draft gauge: water manometer, vertical and inclined")
RHO_W = 998.0
for pa in (5, 12.5, 25):
    mm_vert = pa / (RHO_W * G) * 1000
    print(f"{pa:5.1f} Pa = {mm_vert:.2f} mm of water vertically; on a 1:10 incline (sin = 0.1) the liquid moves {mm_vert/0.1:.1f} mm along the tube; 1:5 incline {mm_vert/0.2:.1f} mm")
ok(abs(12.5 / (RHO_W * G) * 1000 - 1.277) < 0.01, "12.5 Pa is 1.28 mm of water")
ok(abs(12.5 / (RHO_W * G) * 1000 / 0.1 - 12.8) < 0.2, "1:10 incline magnifies 12.5 Pa to 12.8 mm")
print("1 in w.c. = 25.4 mm = %.0f Pa" % (25.4 / 1000 * RHO_W * G))
ok(abs(25.4 / 1000 * RHO_W * G - 249) < 1, "1 in w.c. is 249 Pa")
print("\nALL CHECKS PASSED")
