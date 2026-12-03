"""A02 livestock winter feed budget arithmetic. Run: python3 -I review/calc/a02_livestock_winter_checks.py > review/calc/a02_livestock_winter_checks.out.txt
Sources read 2026-12-03 (page text via scraper, not primary PDFs):
 BeefResearch Canada 'Winter Management of Beef Cattle' (LCT table, +2 %/degree C, intake +2-25 %, windbreak porosity 25-33 % and 8-10 x height, grain rule 0.45 kg per 5 C below -20 C);
 NDSU release reprinted by Alberta Farmer Express (LCT -8 C dry heavy coat; 1 % TDN per degree; worked example -15 C at 30 km/h = -26 C);
 Government of Saskatchewan 'Snow as a Water Source' (cattle 22-75 L/day, sheep 9-13, horses 35-50; horses need 6-10 x the snow volume);
 Oklahoma State fact sheet (hay waste 5-21 % by feeder, DMI 2.18-2.50 % of cow body weight); WVU Extension (1 gal per 100 lb per day in winter).
Constants marked ASSUMED are typical values NOT checked against a primary source this run.  All assertions must pass."""
import math
fails = []
def chk(name, got, want, tol):
    ok = abs(got - want) <= tol
    print(("PASS " if ok else "FAIL ") + f"{name}: got {got:.4f} want {want:.4f} tol {tol}")
    if not ok: fails.append(name)

# ---- L1 effective temperature: Environment Canada wind-chill formula (humans; used as a rough proxy) ----
def windchill(T, v):  # T deg C, v km/h
    p = v**0.16
    return 13.12 + 0.6215*T - 11.37*p + 0.3965*T*p
print("== L1 effective (wind-chill) temperature ==")
for T, v in ((-15,30),(-20,10),(-25,20),(-30,30),(-5,40)):
    print(f"air {T} C, wind {v} km/h -> {windchill(T,v):.1f} C")
chk("NDSU example -15 C / 30 km/h", windchill(-15,30), -26.0, 0.2)   # source states -26 C
chk("calm: wind chill at 5 km/h and 0 C", windchill(0,5), 13.12-11.37*5**0.16, 1e-9)

# ---- L2 energy requirement multiplier below the lower critical temperature ----
LCT = {"dry heavy winter coat":-8.0, "dry winter coat":0.0, "dry fall coat":7.0, "wet coat":15.0}
def f_mult(Teff, lct, k=0.02, m=1.0):
    d = max(0.0, lct - Teff)
    return 1 + m*k*d
print("== L2 energy multiplier f = 1 + m*k*(LCT - Teff) ==")
print("k=0.020/C (BeefResearch), 0.018/C (NDSU 1 %/F x 1.8 F/C); m = maintenance share of total need (1.0 = whole need scaled, conservative)")
for Teff in (-10,-15,-20,-26,-30,-35):
    print(f"Teff {Teff:>4} C  heavy coat: k.02 {f_mult(Teff,-8):.3f} k.018 {f_mult(Teff,-8,0.018):.3f} m=0.8 {f_mult(Teff,-8,0.02,0.8):.3f}  |  wet coat {f_mult(Teff,15):.3f}")
chk("f at -26.04, heavy coat, k .02", f_mult(-26.04,-8), 1+0.02*18.04, 1e-9)
chk("f value", f_mult(-26.04,-8), 1.3608, 1e-4)
chk("NDSU units: 5 C = 9 F", 5*1.8, 9.0, 1e-9)
chk("wet coat at -5 C equals dry heavy coat at", 1+0.02*(15-(-5)), 1+0.02*(-8-(-28)), 1e-9)
print("A wet coat at -5 C costs the same extra energy (+40 %) as a dry heavy coat at -28 C.")
Tdef = -8 - 0.25/0.02
print(f"Intake ceiling +25 % reached at effective T = {Tdef:.1f} C (k .02) and {-8-0.25/0.018:.1f} C (k .018); below that hay alone cannot meet the need")
chk("deficit onset", Tdef, -20.5, 1e-9)

# ---- L3 one cow, one cold day (500 kg, mid-gestation) ----
BW = 500.0; dmi_frac = 0.022   # observed 2.18-2.50 % of BW in Oklahoma State trials
TDN_hay = 0.55; TDN_grain = 0.80; DM_hay = 0.88; DM_grain = 0.88   # ASSUMED
base = BW*dmi_frac
f = f_mult(-26.04,-8)
need = base*f; ceiling = base*1.25
print("== L3 one cow on a -26 C effective day ==")
print(f"base DMI {base:.2f} kg DM; need at f {f:.4f}: {need:.3f} kg DM-equivalent of the same hay; ceiling (+25 %) {ceiling:.3f}")
short_DM = max(0.0, need-ceiling)
tdn_short = short_DM*TDN_hay
grain_DM = tdn_short/TDN_grain
grain_fed = grain_DM/DM_grain
print(f"shortfall {short_DM:.3f} kg hay DM = {tdn_short:.3f} kg TDN -> barley {grain_DM:.3f} kg DM = {grain_fed:.3f} kg as fed")
chk("base DMI", base, 11.0, 1e-9)
chk("need", need, 14.969, 0.005)
chk("shortfall", short_DM, 1.219, 0.005)
chk("TDN shortfall", tdn_short, 0.670, 0.005)
chk("grain as fed", grain_fed, 0.952, 0.01)
def grain_rule(Tmid):  # BeefResearch: +0.45 kg per 5 C below -20 C at midday
    return 0.45*max(0.0, (-20-Tmid))/5
for T in (-20,-25,-30,-35,-40):
    print(f"midday air {T} C: rule-of-thumb extra grain {grain_rule(T):.2f} kg")
chk("rule at -30 C is 0.9 kg (2 lb)", grain_rule(-30), 0.9, 1e-9)
print("The rule uses midday AIR temperature; my figure uses effective temperature; they agree only loosely - treat both as a start, then watch body condition.")

# ---- L4 season hay budget ----
print("== L4 season budget, 20 cows, 180 feeding days (ILLUSTRATIVE climate mix, not Alberta normals) ==")
bands = [(0.60,0.0),(0.25,-14.0),(0.10,-25.0),(0.05,-34.0)]   # fraction of days, representative effective T
fbar = sum(w*f_mult(T,-8) for w,T in bands)
print(f"mean multiplier {fbar:.4f}")
chk("mean f", fbar, 1.0900, 0.0015)
days = 180; head = 20; waste = 0.15; stor_loss = 0.05; reserve = 0.10
asfed = base*fbar/DM_hay
fed_per_day = asfed/(1-waste)
per_head = fed_per_day*days
print(f"per head: DM {base*fbar:.2f} kg/d, as fed {asfed:.2f}, with {waste*100:.0f}% feeding waste {fed_per_day:.2f} kg/d, season {per_head:.0f} kg")
chk("per head season", per_head, 2885.0, 8.0)
herd = per_head*head
stack = herd*(1+reserve)/(1-stor_loss)
print(f"herd {herd/1000:.1f} t fed; with {reserve*100:.0f}% reserve and {stor_loss*100:.0f}% storage loss, store {stack/1000:.1f} t")
chk("store tonnes", stack/1000, 66.8, 0.4)
for dens, label in ((150,"small square bales or loose stack"),(110,"round bales stacked, ASSUMED"),(80,"loose hay, ASSUMED")):
    print(f"  density {dens} kg/m3 ({label}): {stack/dens:.0f} m3")
print("  Densities are ASSUMED and must be replaced by weighing sample bales and measuring the stack.")
for w in (0.05,0.15,0.20,0.40):
    print(f"  feeding waste {w*100:.0f}%: as fed per head per day {asfed/(1-w):.2f} kg; season for herd {asfed/(1-w)*days*head/1000:.1f} t")
chk("40% waste vs 5%", (1/(1-0.40))/(1/(1-0.05)), 1.5833, 1e-3)
# carrying capacity
S = 30000.0
per_head_total = per_head*(1+reserve)/(1-stor_loss)
cap = S/per_head_total
print(f"carrying capacity of {S/1000:.0f} t of stored hay: {cap:.2f} head -> {math.floor(cap)} whole head with the reserve")
chk("capacity", cap, 8.98, 0.05)
print("Shortfall table: stored hay for 20 cows, 180 days:")
for S2 in (20000,30000,45000,60000,67000):
    n = S2/per_head_total
    print(f"  {S2/1000:.0f} t -> carries {n:.1f} cows with the reserve; {max(0,head-math.floor(n))} to sell or eat before winter")
# loss compounding
tot = 1/((1-waste)*(1-stor_loss))
print(f"field-to-mouth: {tot:.3f} kg stored per kg eaten (waste {waste*100:.0f}%, storage loss {stor_loss*100:.0f}%)")
chk("compounding", tot, 1.2383, 0.001)

# ---- L5 water and snow ----
print("== L5 water ==")
Lper100kg = 3.785411784/ (100*0.45359237) * 100
print(f"WVU rule 1 US gal per 100 lb per day = {Lper100kg:.2f} L per 100 kg")
chk("L per 100 kg", Lper100kg, 8.345, 0.005)
cow_L = 5*Lper100kg
print(f"500 kg non-lactating cow: {cow_L:.1f} L/day (inside the 22-75 L range of Saskatchewan)")
chk("cow water", cow_L, 41.7, 0.1)
herdL = cow_L*20
print(f"20 cows: {herdL:.0f} L/day; 3-day tank with 15 % margin: {herdL*3*1.15/1000:.2f} m3")
chk("tank", herdL*3*1.15/1000, 2.88, 0.01)
rho_snow = 100.0  # kg/m3 fresh snow, ASSUMED
snow_vol = cow_L/rho_snow
print(f"fresh snow at {rho_snow:.0f} kg/m3 (ASSUMED): {snow_vol:.2f} m3 per cow-day; 20 cows {snow_vol*20:.1f} m3; at 0.20 m depth {snow_vol*20/0.20:.0f} m2 of snow per day")
chk("snow volume per cow", snow_vol, 0.417, 0.001)
Lf = 334.0; cw = 4.186; Tb = 38.0   # kJ/kg latent, kJ/kg/K, body temperature deg C (textbook; ASSUMED here)
warm_only = cow_L*cw*Tb/1000
melt_add = cow_L*Lf/1000
print(f"heat to bring {cow_L:.1f} L from 0 C to {Tb:.0f} C: {warm_only:.1f} MJ; extra to melt snow first: {melt_add:.1f} MJ (upper bound; fermentation heat offsets part; Alberta studies cited by Saskatchewan found no performance loss in cows)")
chk("warm", warm_only, 6.63, 0.02)
chk("melt", melt_add, 13.93, 0.02)
print(f"horse using snow at 6-10 x volume: {cow_L*0.0 + 40/rho_snow*6:.2f}-{40/rho_snow*10:.2f} m3 of snow for 40 L of water (source: 6-10 x volume)")

# ---- L6 windbreak ----
h = 2.4
print(f"== L6 windbreak == fence height {h} m: protected length {8*h:.1f}-{10*h:.1f} m downwind at porosity 25-33 %")
chk("protected min", 8*h, 19.2, 1e-9); chk("protected max", 10*h, 24.0, 1e-9)

# ---- L7 other classes by metabolic size (Kleiber 0.75 scaling, ASSUMED) ----
print("== L7 relative maintenance by body weight^0.75 (ASSUMED scaling) vs 500 kg cow, and DM intake at assumed % BW ==")
for name, bw, pct in (("cow",500,2.2),("ewe",70,2.5),("horse",500,2.0),("calf 200 kg",200,2.5)):
    rel = (bw/500)**0.75
    print(f"{name:12s} {bw:4d} kg  relative maintenance {rel:.3f}  DM at {pct}% BW {bw*pct/100:.2f} kg/day  hay as fed {bw*pct/100/DM_hay:.2f} kg/day")
chk("ewe relative", (70/500)**0.75, 0.2289, 0.001)
print("Intake percentages for ewe, horse, calf are ASSUMED typical values; no cold multiplier is applied to them because no source was read.")
print("\nFAILS:", fails if fails else "none")
raise SystemExit(1 if fails else 0)
