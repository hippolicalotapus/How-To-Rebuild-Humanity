"""A01 Ch5 food procurement: arithmetic behind the chapter.
Run: python3 review/calc/a01_food_procurement_checks.py > review/calc/a01_food_procurement_checks.out.txt
Every input is labelled SRC (read from a named source this run), ORIG (stated in original Vol 1 Ch 5),
or ASSUMED (author's planning value, unverified).  Nothing here is physically tested.
"""
import math
import numpy as np
from scipy.special import j0, j1
from scipy.optimize import brentq

FAILS = []
def chk(name, got, want, tol=0.01, rel=True):
    ok = abs(got - want) <= (tol * abs(want) if rel else tol)
    print(f"  [{'ok' if ok else 'FAIL'}] {name}: got {got:.4g}, expected {want:.4g}")
    if not ok:
        FAILS.append(name)
def head(s):
    print("\n" + s)

# ---------------------------------------------------------------- inputs
# SRC: Canadian Nutrient File (Health Canada, CNF 2015 online), read 2026-12-04 via Firecrawl/Alexandria
CNF = {  # per 100 g: moisture, protein, fat, listed kcal
    "rabbit_wild_raw": dict(h2o=75.5, p=21.5, f=1.05, kcal=64),
    "moose_raw":       dict(h2o=73.0, p=22.0, f=3.0,  kcal=124),
    "moose_dried":     dict(h2o=8.0,  p=79.5, f=4.7,  kcal=375),
    "pike_raw":        dict(h2o=78.5),            # refuse 65 % (whole fish)
    "whitefish_raw":   dict(h2o=75.5),            # refuse 65 %
    "walleye_raw":     dict(h2o=79.31, p=19.14),  # refuse 65 %
    "whitefish_dried": dict(h2o=15.0, p=67.0),
}
FISH_REFUSE = 0.65          # SRC CNF total refuse for raw whole native pike/whitefish/walleye
atwater = lambda d: 4 * d["p"] + 9 * d["f"]   # kcal/100 g, general 4/4/9 (carbohydrate 0 here)

# ---------------------------------------------------------------- T1 original ledger worked example
head("T1  Original 5.22 worked example (6 adults, 120 d)")
need = 6 * 2500 * 120
have = 80 * 3500 + 20 * 3000 + 10 * 8500 + 15 * 2750
chk("need kcal", need, 1_800_000)
chk("have kcal (orig lists 280k+60k+85k+40k=465k)", have, 80*3500 + 60_000 + 85_000 + 41_250, 0.001)
print(f"  have = {have:,}  ({100*have/need:.1f} % of need);  gap = {need-have:,}")
chk("percent of need", 100 * have / need, 25.8, 0.01)
gap = need - have
for label, kcal in (("original table moose 200,000", 200_000),
                    ("CNF moose raw 124 kcal/kg*10 x 150-250 kg midpoint", 1240 * 200)):
    print(f"  moose-equivalents to close gap, {label}: {gap/kcal:.1f}")
chk("moose to close gap at 200,000 each (orig says 'roughly 4')", gap / 200_000, 6.7, 0.02)
moose_lo, moose_hi = 1240 * 150, 1240 * 250
print(f"  CNF moose raw 124 kcal/100 g x 150-250 kg edible = {moose_lo:,.0f}-{moose_hi:,.0f} kcal per animal")
assert 186_000 <= moose_lo <= 186_100 and moose_hi == 310_000

head("T2  First-winter target (orig 5.16.3) and effect of activity level")
per_adult = 2500 * 180
chk("per adult 180 d at 2,500", per_adult, 450_000)
for kc in (2500, 3000, 3500, 4000):
    print(f"  {kc} kcal/d x 180 d = {kc*180:,} kcal per adult; {kc*180/450_000:.2f} x orig target")
chk("3,500 kcal/d target relative to 450k", 3500 * 180 / 450_000, 1.4, 0.001)

head("T3  Days of food and rationing (have 465,000 kcal, 6 adults)")
daily = 6 * 2500
for frac in (1.0, 0.75, 0.55):
    print(f"  ration {frac:.2f} of 2,500: {have/(daily*frac):.1f} days")
chk("days at 100 %", have / daily, 31.0, 0.01)
chk("days at 75 %", have / (daily * 0.75), 41.3, 0.01)
# fraction of need that can be met for the whole period D with stock E: E/(P*2500*D)
chk("max whole-period ration fraction = 25.8 %", have / need, 0.2583, 0.005)
print("  Ration at 75 % of 2,500 = 1,875 kcal: below the original's own heavy-labour/cold band 3,000-4,000.")

# ---------------------------------------------------------------- T4 hare and rabbit starvation
head("T4  Energy in a hare; protein share (CNF wild rabbit used as the nearest record)")
r = CNF["rabbit_wild_raw"]
atw = atwater(r)
print(f"  listed {r['kcal']} kcal/100 g;  Atwater from listed macros = {atw:.1f} kcal/100 g (CNF record is internally inconsistent: protein alone 4x21.5 = 86)")
lo_listed, hi_listed = 0.7 * 10 * r["kcal"], 1.0 * 10 * r["kcal"]
lo_atw, hi_atw = 0.7 * 10 * atw, 1.0 * 10 * atw
print(f"  edible 0.7-1.0 kg: listed {lo_listed:.0f}-{hi_listed:.0f} kcal; Atwater {lo_atw:.0f}-{hi_atw:.0f} kcal; original 1,000-1,200")
assert hi_atw < 1000 and hi_listed < 1000
chk("Atwater mid hare (0.85 kg)", 0.85 * 10 * atw, 812, 0.01)
HARE_KCAL = 0.85 * 10 * atw
print(f"  hares per person-day at 2,500 kcal: {2500/HARE_KCAL:.1f} (Atwater) to {2500/(0.85*10*r['kcal']):.1f} (listed); original says 2-3")
protein_share = 4 * r["p"] / atw
chk("protein share of lean rabbit energy", protein_share, 0.90, 0.01)
m = CNF["moose_raw"]
chk("protein share of lean moose energy", 4 * m["p"] / atwater(m), 0.765, 0.01)
for p_cap in (0.30, 0.35):
    lean_share = p_cap / protein_share
    print(f"  protein cap {p_cap:.0%}: lean rabbit may supply at most {lean_share:.0%} of calories (moose {p_cap/(4*m['p']/atwater(m)):.0%})")
chk("lean-rabbit ceiling at 35 % cap", 0.35 / protein_share, 0.39, 0.02)

head("T5  Protein cap in grams: percentage rule vs original '300 g'")
for kc in (2000, 2500, 3000, 4000):
    g30, g35 = 0.30 * kc / 4, 0.35 * kc / 4
    print(f"  {kc} kcal: 30 % = {g30:.0f} g, 35 % = {g35:.0f} g protein; 300 g = {100*300*4/kc:.0f} % of energy")
chk("300 g protein as % of 2,500 kcal", 100 * 300 * 4 / 2500, 48.0, 0.001)
chk("35 % of 2,500 kcal in g", 0.35 * 2500 / 4, 218.75, 0.001)

head("T6  Lean-meat day: what the rest must be (2,500 kcal, lean moose-type meat 124 kcal/100 g)")
for lean_frac in (0.4, 0.6, 1.0):
    lean_kcal = 2500 * lean_frac
    prot_g = lean_kcal * (4 * m["p"] / atwater(m)) / 4
    rest = 2500 - lean_kcal
    print(f"  lean meat {lean_frac:.0%}: {lean_kcal/1.24/1000:.2f} kg meat -> protein {prot_g:.0f} g ({100*prot_g*4/2500:.0f} % of energy); rest {rest:.0f} kcal = {rest/9:.0f} g fat if all fat")
chk("40 % lean day protein %", 100 * (2500 * 0.4 * 0.765 / 4) * 4 / 2500, 30.6, 0.02)

# ---------------------------------------------------------------- T7 snare line sizing
head("T7  Snare line: size, loop time, energy return (ASSUMED rates, orig 1 hare per 5-10 snares per night)")
def snare_plan(people, share, snares_per_hare, spacing_m=30, speed_kmh=2.0, handle_min=2.0, kcal_h=315):
    hares_day = people * 2500 * share / HARE_KCAL
    n = hares_day * snares_per_hare
    walk_h = n * spacing_m / 1000 / speed_kmh
    tot_h = walk_h + n * handle_min / 60
    return hares_day, n, tot_h, tot_h * kcal_h, hares_day * HARE_KCAL
for ppl, share in ((4, 0.25), (4, 0.40), (6, 0.40)):
    for spn in (5, 10):
        hd, n, th, cost, gain = snare_plan(ppl, share, spn)
        print(f"  {ppl} people, hare {share:.0%} of energy, {spn} snares/hare: {hd:.1f} hares/d, {n:.0f} snares, check loop {th:.1f} h, cost {cost:.0f} kcal, gain {gain:.0f} kcal, ratio {gain/cost:.1f}")
hd, n, th, cost, gain = snare_plan(4, 0.40, 10)
chk("4 people, 40 %, 10 snares/hare: hares/day", hd, 4 * 2500 * 0.4 / HARE_KCAL, 0.001)
assert gain / cost > 1.0
print("  Two checks a day (orig) doubles walking cost; ratio still > 1 but falls with low catch rates (see T8).")
head("T8  Break-even catch rate for a 30-snare loop (2 checks/day)")
loop_h = snare_plan(1, 0, 1)[2]  # zero
n = 30
loop_h = n * 30 / 1000 / 2.0 + n * 2.0 / 60
day_cost = 2 * loop_h * 315
print(f"  loop of 30 snares at 30 m spacing: {loop_h:.2f} h per check, {day_cost:.0f} kcal/day for two checks")
be = day_cost / HARE_KCAL
print(f"  break-even catch = {be:.2f} hares/day = {be/30:.3f} hares per snare-night (1/{30/be:.0f}); original range 1/5-1/10 = {1/5:.2f}-{1/10:.2f}")
assert be < 30 / 10

# ---------------------------------------------------------------- T9 weekly time budget
head("T9  Weekly time budget (orig 5.11 table)")
lo = 8 + 8 + 10 + 8 + 4
hi = 10 + 12 + 14 + 10 + 6
chk("hours/week low", lo, 38, 0.001)
chk("hours/week high", hi, 52, 0.001)
print(f"  {lo}-{hi} h/week per adult = {lo/7:.1f}-{hi/7:.1f} h/day, every day")

# ---------------------------------------------------------------- T10 fish yields
head("T10  Whole fish -> fillet -> dried fish, from moisture (CNF)")
def dried_per_kg(h2o_raw, whole=True, h2o_dry=0.15):
    solids = (1 - FISH_REFUSE if whole else 1.0) * (1 - h2o_raw / 100)
    return solids / (1 - h2o_dry)
for nm in ("pike_raw", "whitefish_raw", "walleye_raw"):
    w = dried_per_kg(CNF[nm]["h2o"], True); f = dried_per_kg(CNF[nm]["h2o"], False)
    print(f"  {nm}: {w:.3f} kg dried per kg whole fish (1:{1/w:.1f});  {f:.3f} kg dried per kg fillet (1:{1/f:.1f})")
chk("pike whole:dried", 1 / dried_per_kg(78.5, True), 11.3, 0.02)
chk("pike fillet:dried", 1 / dried_per_kg(78.5, False), 3.95, 0.02)
chk("whitefish fillet:dried", 1 / dried_per_kg(75.5, False), 3.47, 0.02)
print("  Original 5.21 '4-5 kg fresh makes about 1 kg dried' matches FILLET weight (3.5-4 ideal plus trim and salt loss), not whole fish (10-11).")
# lean fish energy (walleye protein read; fat 1.2 g ASSUMED)
walleye_kcal = 4 * 19.14 + 9 * 1.2
print(f"  walleye fillet energy ~{walleye_kcal:.0f} kcal/100 g (fat ASSUMED 1.2 g); protein share {4*19.14/walleye_kcal:.0%}")
fillet_kg_day = 2500 / (walleye_kcal * 10)
print(f"  lean fish only: {fillet_kg_day:.1f} kg fillet = {fillet_kg_day/(1-FISH_REFUSE):.1f} kg whole fish per person-day; protein {fillet_kg_day*191.4:.0f} g")
assert fillet_kg_day * 191.4 > 400
print("  So lean fish alone breaks the protein cap just as hare does; fatty species or added fat/starch needed.")

# ---------------------------------------------------------------- T11 jerky strips and drying
head("T11  Jerky: strip count, rack length, water to remove")
strip = dict(t=0.006, w=0.03, l=0.30, rho=1050)
m_strip = strip["t"] * strip["w"] * strip["l"] * strip["rho"]
fresh = 15.0
n_strips = fresh / m_strip
rail_single = n_strips * 0.02
print(f"  strip 6 x 30 x 300 mm = {m_strip*1000:.0f} g; {fresh:.0f} kg fresh = {n_strips:.0f} strips; at 20 mm pitch {rail_single:.1f} m of rail in one row (or {rail_single/3:.1f} m on 3 rails)")
chk("strip mass g", m_strip * 1000, 56.7, 0.01)
final = fresh * (1 - 0.73) / (1 - 0.08)   # moose raw 73 % -> dried 8 % (CNF dried moose)
water = fresh - final
print(f"  dry to 8 % moisture (CNF dried moose): final {final:.2f} kg, water {water:.2f} kg; fresh:dried {fresh/final:.2f}:1")
chk("fresh:dried meat", fresh / final, 3.41, 0.01)
E_evap = water * 2.4  # MJ, latent heat ~2.4 MJ/kg incl. warming (rounded)
for eff in (0.10, 0.25):
    print(f"  fire-only drying at {eff:.0%} heat transfer: {E_evap/14.3/eff:.1f} kg wood (wood 14.3 MJ/kg net, A01 Ch3)")
print("  Sun and wind do this for free; fire only finishes the job. Dry thin, not hot.")

# ---------------------------------------------------------------- T12 pemmican
head("T12  Pemmican 1:1 by weight (dried moose CNF + rendered fat ASSUMED 8,800 kcal/kg)")
dm = CNF["moose_dried"]
kcal_meat = dm["kcal"] * 10
kcal_fat = 8800
kcal_pem = 0.5 * kcal_meat + 0.5 * kcal_fat
prot_pem_g = 0.5 * dm["p"] * 10
share = prot_pem_g * 4 / kcal_pem
print(f"  energy {kcal_pem:,.0f} kcal/kg; protein {prot_pem_g:.0f} g/kg = {share:.0%} of energy")
chk("pemmican kcal/kg", kcal_pem, 6275, 0.001)
chk("pemmican protein share", share, 0.253, 0.02)
assert share < 0.30
kg_day = 2500 / kcal_pem
print(f"  2,500 kcal/day = {kg_day:.2f} kg; 180 days = {kg_day*180:.0f} kg per adult")
fresh_per_kg = 0.5 * (1 - 0.73) ** -1 * (1 - 0.08) ** 1  # not used
fresh_meat_per_kg_pem = 0.5 * (1 - dm["h2o"] / 100) / (1 - 0.73)
print(f"  fresh lean meat per kg pemmican {fresh_meat_per_kg_pem:.2f} kg; fat {0.5:.2f} kg")
chk("fresh meat per kg pemmican", fresh_meat_per_kg_pem, 1.70, 0.01)
season = kg_day * 180
print(f"  180 days per adult: {season*fresh_meat_per_kg_pem:.0f} kg fresh lean meat + {season*0.5:.0f} kg rendered fat")
deer_lean = 30.0
ped = deer_lean / fresh_meat_per_kg_pem / 1  # kg pemmican from lean of one deer
print(f"  one deer (30 kg lean ASSUMED) -> {ped:.1f} kg pemmican, needing {ped*0.5:.1f} kg of rendered fat; a lean deer carries far less (fat per animal ASSUMED 2-4 kg). Fat is the bottleneck.")
assert ped * 0.5 > 4

# ---------------------------------------------------------------- T13 sap syrup fuel
head("T13  Sap to syrup: fuel (latent heat 2.257 MJ/kg SRC physical constant; wood 14.3 MJ/kg A01 Ch3; efficiencies ASSUMED)")
def sap_fuel(ratio, eff):
    water_kg = ratio - 1.0              # kg removed per kg syrup (density ~1)
    q = water_kg * 2.257 + ratio * 4.186 * (100 - 2) / 1000   # evaporate + warm sap from 2 C
    return q, q / 14.3 / eff
for ratio, nm in ((40, "maple/box-elder 40:1"), (100, "birch 100:1")):
    for eff in (0.15, 0.30):
        q, wood = sap_fuel(ratio, eff)
        print(f"  {nm}, eff {eff:.0%}: {q:.0f} MJ per kg syrup; {wood:.1f} kg wood per kg syrup")
q40, w40 = sap_fuel(40, 0.15)
chk("40:1 heat MJ per kg syrup", q40, 39 * 2.257 + 40 * 4.186 * 98 / 1000, 0.001)
syr_kcal = 0.66 * 3870   # 66 % sugar x ~3.87 kcal/g ... kcal per kg syrup
print(f"  1 kg syrup ~{syr_kcal:,.0f} kcal; wood heat per food kcal at 40:1, 15 %: {w40*14.3*239/syr_kcal:.0f} kcal of wood per kcal of syrup" )
assert w40 * 14.3 * 239 / syr_kcal > 15

# ---------------------------------------------------------------- T14 berries
head("T14  Berries: energy per litre and a picking budget (energy per 100 g ASSUMED, no CNF record found for saskatoon)")
for kcal100, nm in ((58, "implied by original 350 kcal/0.6 kg"), (85, "author recollection of serviceberry")):
    per_L = 0.6 * 10 * kcal100
    print(f"  {nm}: {per_L:.0f} kcal per litre")
chk("original implied kcal/100 g", 350 / 6.0, 58.3, 0.01)
for rate in (1.0, 2.0):   # L/h picked, ASSUMED
    for kcal100 in (58, 85):
        gain = rate * 6 * kcal100
        print(f"  picking {rate:.0f} L/h at {kcal100} kcal/100 g: gain {gain:.0f} kcal/h vs cost ~210 kcal/h (3 MET x 70 kg)")
dry = 0.6 * (1 - 0.80) / (1 - 0.15)
print(f"  1 L fresh (0.6 kg, 80 % water) dries to {dry*1000:.0f} g at 15 % moisture; {0.6/dry:.1f}:1")
chk("fresh:dried berries", 0.6 / dry, 4.25, 0.01)

# ---------------------------------------------------------------- T15 carcass cooling
head("T15  Core cooling of a thick cut: infinite cylinder, one-term series (ASSUMED k, rho, c, h)")
k, rho, cp = 0.48, 1060.0, 3500.0
alpha = k / (rho * cp)
print(f"  alpha = {alpha:.3g} m2/s (ASSUMED meat properties)")
def zeta1(Bi):
    f = lambda z: z * j1(z) / j0(z) - Bi
    return brentq(f, 1e-6, 2.404)
def t_core(D_m, h, T0, Ta, Tc):
    R = D_m / 2
    Bi = h * R / k
    z = zeta1(Bi)
    C1 = 2 * j1(z) / (z * (j0(z) ** 2 + j1(z) ** 2))
    theta = (Tc - Ta) / (T0 - Ta)
    if theta >= C1:
        return 0.0, Bi, z
    t = R ** 2 / (alpha * z ** 2) * math.log(C1 / theta)
    Fo = alpha * t / R ** 2
    return t, Bi, z, Fo
# independent finite-difference check for one case (explicit radial scheme)
def fd_core_time(D_m, h, T0, Ta, Tc, nr=60):
    R = D_m / 2; dr = R / nr
    T = np.full(nr + 1, T0, float)
    r = np.linspace(0, R, nr + 1)
    dt = 0.2 * dr * dr / alpha
    t = 0.0
    while T[0] > Tc and t < 3e5:
        Tn = T.copy()
        Tn[0] = T[0] + 4 * alpha * dt * (T[1] - T[0]) / dr ** 2
        i = slice(1, nr)
        Tn[i] = T[i] + alpha * dt * ((T[2:] - 2 * T[i] + T[:-2]) / dr ** 2 + (T[2:] - T[:-2]) / (2 * dr * r[i]))
        # surface node: heat balance, half cell
        Tn[nr] = T[nr] + dt * (alpha * 2 * (T[nr - 1] - T[nr]) / dr ** 2 - 2 * h / (rho * cp * dr) * (T[nr] - Ta))
        T = Tn; t += dt
    return t
t1, Bi, z, Fo = t_core(0.15, 10, 38, 0, 4)
tfd = fd_core_time(0.15, 10, 38, 0, 4)
print(f"  check D 15 cm, h 10, 0 C air, target 4 C: series {t1/3600:.2f} h (Bi {Bi:.2f}, zeta1 {z:.3f}, Fo {Fo:.2f}); finite difference {tfd/3600:.2f} h")
assert abs(t1 - tfd) / tfd < 0.08, "series and FD disagree by > 8 %"
print("  Hours for a 38 C core to reach 4 C, by thickness (diameter of the thickest part, bone-in) and air temperature:")
print("   D(cm) |  h  |  -10 C |   0 C |   2 C |  4+ C")
rows = {}
for D in (10, 15, 20, 25, 30):
    for h in (10, 25):
        vals = []
        for Ta in (-10, 0, 2):
            tt = t_core(D / 100, h, 38, Ta, 4)[0] / 3600
            vals.append(tt)
        rows[(D, h)] = vals
        print(f"   {D:>4}  | {h:>3} | {vals[0]:6.1f} | {vals[1]:5.1f} | {vals[2]:5.1f} |  never (ambient >= target)")
chk("D=20 cm, 0 C, h=10 hours", rows[(20, 10)][1], t_core(0.20, 10, 38, 0, 4)[0] / 3600, 1e-6)
assert rows[(10, 10)][1] < rows[(20, 10)][1] < rows[(30, 10)][1]
assert rows[(20, 25)][1] < rows[(20, 10)][1]
print("  Quarter 25-30 cm thick in 0 C still air: a day. At or above 4 C ambient the core never gets below 4 C.")
print("  This is why the original orders boning and cutting thin strips as soon as possible.")

# ---------------------------------------------------------------- T16 gill net geometry
head("T16  Gill-net mesh rule (ASSUMED: gill girth = 0.8 x max girth, max girth = 0.42 x length)")
for stretched_cm in (5, 6, 7):
    perimeter = 2 * stretched_cm      # 4 bars, bar = stretched/2
    L = perimeter / (0.8 * 0.42)
    print(f"  stretched {stretched_cm} cm -> mesh perimeter {perimeter} cm -> modal fish length about {L:.0f} cm")
chk("6 cm stretched mesh -> fish length cm", 12 / (0.8 * 0.42), 35.7, 0.01)

# ---------------------------------------------------------------- T17 cooking temperatures (table only)
head("T17  Cooking temperatures: original vs Health Canada chart (SRC read 2026-12-04)")
orig = {"fish": 63, "small game and birds": 74, "bear/large game": 74}
hc = {"fish": 70, "small game and birds": 74, "bear/large game": 74}
for kk in orig:
    d = hc[kk] - orig[kk]
    print(f"  {kk}: original {orig[kk]} C, Health Canada {hc[kk]} C, difference {d:+d} C")
assert hc["fish"] - orig["fish"] == 7

print("\nFAILURES:", FAILS if FAILS else "none")
raise SystemExit(1 if FAILS else 0)
