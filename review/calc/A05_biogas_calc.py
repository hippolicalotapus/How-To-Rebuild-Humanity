"""A05 Ch2C: biogas planning calculations (household digester, central Alberta).
Planning model only. Inputs labelled ASSUMED are not measurements.
Run: python3 review/calc/A05_biogas_calc.py > review/calc/A05_biogas_calc.out.txt
"""
import math
fails = []
def check(name, cond):
    print(("PASS  " if cond else "FAIL  ") + name)
    if not cond: fails.append(name)

# ------------------------------------------------------------ 1. gas energy
print("== 1. Energy in the gas ==")
LHV_CH4 = 35.8     # MJ/m3 (IEA gives biomethane ~36 MJ/m3; methane LHV ~35.8 near 0-15 C)
for f in (0.55, 0.60, 0.65):
    print(f"CH4 {f*100:.0f} % -> {f*LHV_CH4:.1f} MJ/m3")
HV = 0.60*LHV_CH4
check("60 % methane gives 20-25 MJ/m3 (original range)", 20 <= HV <= 25)
print(f"Ratio to natural gas (~38 MJ/m3 assumed): {HV/38:.2f} (original: about 3/5)")
check("ratio near 0.6", 0.5 <= HV/38 <= 0.65)
print(f"1 m3 gas = {HV/3.6:.2f} kWh gross")

# ------------------------------------------------------------ 2. manure to gas
print("\n== 2. Manure to gas: cross-check of the original per-kg figures ==")
TS, VSf = 0.12, 0.85           # ASSUMED fresh cattle manure total solids, VS share of TS
VS = TS*VSf
print(f"VS per kg fresh cattle manure = {TS}*{VSf} = {VS:.3f} kg (ASSUMED)")
for g in (0.025, 0.04):
    print(f"Original {g} m3 gas per kg fresh -> {g/VS:.2f} m3 per kg VS fed")
check("implied specific yield 0.2-0.4 m3/kg VS (typical literature order)", 0.2 <= 0.025/VS <= 0.45 and 0.2 <= 0.04/VS <= 0.45)
# slurry solids
for m_man in (40, 50, 60):
    ts_slurry = m_man*TS/(2*m_man)
    print(f"{m_man} kg manure + {m_man} L water: slurry solids {ts_slurry*100:.1f} % (original: 6-10 %)")
check("1:1 mix gives about 6 % solids", abs(50*TS/100-0.06) < 1e-9)
print("Gas from 40-60 kg/day at 0.025-0.04:")
for m_man in (40, 50, 60):
    print(f"  {m_man} kg: {m_man*0.025:.2f} to {m_man*0.04:.2f} m3/day")
check("50 kg/day cattle manure supplies 1.5-2 m3/day at the mid yield 0.03-0.04", 1.5 <= 50*0.03 and 50*0.04 >= 1.5)

# ------------------------------------------------------------ 3. cooking demand
print("\n== 3. Cooking demand ==")
persons = 5
gas_pp = 0.3
print(f"Gas need: {persons}*{gas_pp} = {persons*gas_pp:.2f} m3/day (original 1.5-2); design value used below = midpoint")
Q_day = 1.75
E_gross = Q_day*HV
eta_gas, eta_wood = 0.55, 0.15   # ASSUMED burner and open-fire/stove cooking efficiencies
HW = 14.3                        # MJ/kg air-dry wood (A01/Ch2B)
print(f"Gross {E_gross:.1f} MJ/day; useful at {eta_gas:.0%}: {E_gross*eta_gas:.1f} MJ/day = {E_gross*eta_gas/persons:.2f} MJ per person-day")
for ew in (0.10, 0.15, 0.25):
    kg = E_gross*eta_gas/(HW*ew)
    print(f"  wood displaced at cooking efficiency {ew:.0%}: {kg:.1f} kg/day air-dry wood")
wood_dis = E_gross*eta_gas/(HW*eta_wood)

# ------------------------------------------------------------ 4. volume
print("\n== 4. Digester volume ==")
slurry = 100.0   # L/day (50 kg manure + 50 L water)
for hrt in (40, 60, 90):
    v = slurry*hrt/1000
    print(f"HRT {hrt} d: liquid {v:.1f} m3; with 20 % gas headspace (tube: one third) {v*1.2:.1f} / {v*1.5:.1f} m3")
check("40-60 d at 100 L/day = 4-6 m3 (original 4-7)", abs(100*40/1000-4)<1e-9 and abs(100*60/1000-6)<1e-9)
check("60-90 d at 100 L/day = 6-9 m3 (original 5-10)", abs(100*90/1000-9)<1e-9)
print("Rate-limited scaling, original rule (rate halves per 10 C), reference 35 C, V35 = 4.0 m3:")
V35 = 4.0
rows = []
for T in (35, 30, 25, 20, 15):
    v = V35*2**((35-T)/10)
    rows.append((T, v))
    print(f"  {T} C: relative rate {2**((T-35)/10):.2f}, liquid volume for the same gas {v:.1f} m3")
# which temperature do the original cool volumes correspond to?
for v in (5.0, 7.5, 10.0):
    T = 35-10*math.log2(v/V35)
    print(f"  original 'cool' volume {v:.1f} m3 <-> T = {T:.1f} C under that rule")
check("original 5-10 m3 'cool' volumes imply about 22-33 C, not 15 C", 20 < 35-10*math.log2(10/V35) < 25)

# ------------------------------------------------------------ 5. temperature and heat
print("\n== 5. Heat budget through the Alberta year (Red Deer A 1991-2020 normals) ==")
# Environment Canada Climate Normals 1991-2020, Red Deer A (climate ID 3025480), daily average C, Jan..Dec
Tair = [-11.6, -9.8, -4.6, 3.6, 9.7, 13.7, 16.2, 15.2, 10.4, 3.5, -4.7, -10.3]
print("Monthly mean air:", Tair, " annual mean:", round(sum(Tair)/12, 2), "(source page: 2.6)")
check("annual mean of the months is near the stated 2.6", abs(sum(Tair)/12-2.6) < 0.3)
cw = 4.0e3     # J/kg/K slurry (ASSUMED, 6 % solids)
m_feed = 100.0
# Digester geometry: buried cylinder D=2.0 m, H=2.0 m (about 6.3 m3 liquid at 2 m depth). ASSUMED
D, H = 2.0, 2.0
A = math.pi*D*H + 2*math.pi*D**2/4
Vliq = math.pi*D**2/4*H
k_ins, t_ins = 0.06, 0.30    # straw/sawdust W/mK (ASSUMED), 0.30 m
U = 1/(t_ins/k_ins + 0.1)    # plus 0.1 m2K/W film/wall/soil allowance (ASSUMED)
UA = U*A
C = Vliq*1000*cw
tau = C/UA/86400
print(f"Area {A:.1f} m2, volume {Vliq:.2f} m3, U {U:.3f} W/m2K, UA {UA:.2f} W/K, thermal mass {C/1e6:.1f} MJ/K, time constant {tau:.0f} days")
omega = 2*math.pi/365
print(f"Annual-wave damping 1/sqrt(1+(w tau)^2) = {1/math.sqrt(1+(omega*tau)**2):.2f}, lag {math.degrees(math.atan(omega*tau))/360*365:.0f} days")

# environment of a buried tank: ground at depth z follows air with damping and lag (ASSUMED diffusivity 0.5e-6 m2/s)
alpha, z = 0.5e-6, 1.5
w_s = 2*math.pi/(365.25*86400)
dd = math.sqrt(2*alpha/w_s)
amp_air = (max(Tair)-min(Tair))/2
mean_air = sum(Tair)/12
amp_g = amp_air*math.exp(-z/dd)
lag_d = (z/dd)/w_s/86400
snow = 2.0     # K, ASSUMED warmer ground from snow cover
peak_day = 200 # approx mid-July (day of year of the air maximum)
print(f"Damping depth {dd:.2f} m; ground at {z} m: amplitude {amp_g:.1f} K, lag {lag_d:.0f} d, mean {mean_air+snow:.1f} C (snow offset {snow} K assumed)")
def Tenv(day):
    return mean_air + snow + amp_g*math.cos(omega*(day-peak_day-lag_d))
mdays = [31,28,31,30,31,30,31,31,30,31,30,31]
starts = [sum(mdays[:i]) for i in range(12)]
def month_of(day):
    d = day % 365
    for i in range(11, -1, -1):
        if d >= starts[i]: return i
Gf = m_feed*cw/86400          # W/K: heat to warm the daily feed, acts like extra conductance
print(f"Feed conductance {Gf:.2f} W/K (100 kg/day x 4.0 kJ/kg K) against wall UA {UA:.2f} W/K: feed heat is {Gf/(UA+Gf):.0%} of the total")
tau_eff = C/(UA+Gf)/86400
print(f"Time constant with daily feeding {tau_eff:.0f} days")
def simulate(G, years=6, feeding=True):
    T = Tenv(0)
    out = None
    for y in range(years):
        sums = [0.0]*12
        for d in range(365):
            Tf = max(Tair[month_of(d)], 0.0)
            gf = Gf if feeding else 0.0
            dT = (UA*(Tenv(d)-T) + gf*(Tf-T) + G)/C*86400
            T += dT
            sums[month_of(d)] += T
        out = [s/md for s, md in zip(sums, mdays)]
    return out
def r_rate(T):
    # planning index of gas output relative to 35 C design (original: halves per 10 C, 'nearly stops' below ~15 C)
    if T < 15: return 0.0
    return min(1.0, 2**((T-35)/10))
mnames = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
print("Passive digester temperature, monthly mean C, by constant free heat gain G (cover, compost jacket; ASSUMED):")
print("G (W) | " + " ".join(f"{m:>5}" for m in mnames) + " | months >=15 C | annual gas index (x365 d, fraction of full)")
sim = {}
for G in (0, 100, 200, 300):
    Ts = simulate(G)
    sim[G] = Ts
    idx = sum(r_rate(t)*md for t, md in zip(Ts, mdays))/365
    print(f"{G:>5} | " + " ".join(f"{t:5.1f}" for t in Ts) + f" | {sum(1 for t in Ts if t>=15):>2}            | {idx:.2f}")
check("buried insulated tank fed daily with no free heat never reaches 15 C", max(sim[0]) < 15)
check("more free heat never lowers any month", all(sim[b][i] >= sim[a][i]-1e-9 for a, b in ((0,100),(100,200),(200,300)) for i in range(12)))

print("\nHeat needed to hold 35 C (W, monthly mean), by month:")
Tfeed_floor = 0.0   # manure feed assumed no colder than 0 C (frozen-feed latent heat ignored; ASSUMED)
need = []
for i in range(12):
    te = Tenv(starts[i]+mdays[i]/2)
    wall = UA*(35-te)
    feed = m_feed*cw*(35-max(Tair[i], Tfeed_floor))/86400
    need.append((wall, feed))
print("month  T_env  wall W  feed W  total W  total MJ/day  share of gross gas")
Qgas_MJ = Q_day*HV
for i in range(12):
    w, f = need[i]
    tot = w+f
    print(f"{mnames[i]:>5} {Tenv(starts[i]+mdays[i]/2):6.1f} {w:7.0f} {f:7.0f} {tot:8.0f} {tot*86400/1e6:11.1f} {tot*86400/1e6/Qgas_MJ:12.0%}")
jan = need[0]; tot_jan = sum(jan)
eta_boil = 0.80    # ASSUMED heat-exchanger/boiler efficiency
gas_share = tot_jan*86400/1e6/eta_boil/Qgas_MJ
print(f"January: heating with the digester's own gas at {eta_boil:.0%} takes {gas_share:.0%} of the gas")
wood_heat = tot_jan*86400/1e6/(HW*0.70)
print(f"January: heating with wood at 70 %: {wood_heat:.1f} kg/day; gas displaces {wood_dis:.1f} kg/day of cooking wood (at {eta_wood:.0%} cooking efficiency)")
for ew in (0.10, 0.15, 0.25):
    print(f"   net wood saved at cooking efficiency {ew:.0%}: {E_gross*eta_gas/(HW*ew)-wood_heat:+.1f} kg/day")
check("own-gas winter heating takes more than half the gas", gas_share > 0.5)

# cool-down after the warm season
for T0, Tcold in ((30.0, 0.0),):
    t_to15 = tau*math.log((T0-Tcold)/(15-Tcold))
    print(f"Insulated tank at {T0:.0f} C, surroundings {Tcold:.0f} C, no heating, no biology: {t_to15:.0f} days to fall to 15 C")
# half-days: feed heat dominates
print(f"Feed heat alone at 0 C feed: {m_feed*cw*35/86400:.0f} W = {m_feed*cw*35/1e6:.1f} MJ/day")

# ------------------------------------------------------------ 6. gas storage and pressure
print("\n== 6. Gas storage and holder pressure ==")
def storage_needed(windows, daily):
    """windows: list of (start_h, end_h, share of daily use). Steady production; return max-min of cumulative store."""
    prod = daily/24.0
    s = 0.0; smin = smax = 0.0
    step = 0.01
    t = 0.0
    # run two days to settle, record on the second
    levels = []
    for k in range(int(48/step)):
        h = (k*step) % 24
        use = 0.0
        for a, b, sh in windows:
            if a <= h < b: use += sh*daily/(b-a)
        s += (prod-use)*step
        if k*step >= 24: levels.append(s)
    return max(levels)-min(levels)
cases = {
 "one 3 h window (17:00-20:00)": [(17, 20, 1.0)],
 "two windows 1.5 h (06:30-08:00, 17:00-18:30), 40/60": [(6.5, 8, 0.4), (17, 18.5, 0.6)],
 "three 1 h windows (07,12,18), equal": [(7, 8, 1/3), (12, 13, 1/3), (18, 19, 1/3)],
}
for name, w in cases.items():
    sn = storage_needed(w, Q_day)
    print(f"  {name}: store needed {sn:.2f} m3 at {Q_day:.2f} m3/day ({sn/Q_day*24:.1f} h of production)")
need_two = storage_needed(cases["two windows 1.5 h (06:30-08:00, 17:00-18:30), 40/60"], Q_day)
print(f"Half a day's production (original Section 8.2) = {0.5*Q_day:.2f} m3")
check("two-window store is within 20 % of the original 'half a day'", abs(need_two-0.5*Q_day)/(0.5*Q_day) < 0.2)
need_one = storage_needed(cases["one 3 h window (17:00-20:00)"], Q_day)
check("one long window needs more than half a day's gas", need_one > 0.5*Q_day)
d_drum, h_drum = 0.57, 0.876      # 200 L drum (as Ch2A)
V_drum = math.pi*d_drum**2/4*h_drum
m_drum = 18.0                      # kg ASSUMED (as Ch2A)
A_d = math.pi*d_drum**2/4
p_d = m_drum*9.81/A_d
print(f"200 L drum: inside volume {V_drum:.3f} m3 (nominal 0.208); mass {m_drum} kg (ASSUMED) -> p = {p_d:.0f} Pa = {p_d/98.07:.1f} cm water")
print(f"  that is {V_drum/Q_day*24:.1f} h of production at {Q_day:.2f} m3/day; it covers {V_drum/need_two:.0%} of the two-window store")
check("200 L drum holds under a quarter of a day at 1.75 m3/day", V_drum < 0.25*Q_day)
print("Floating drum sized for the store (round up), sheet thickness t, p = m g / A:")
for Vs in (1.0, 1.5):
    for t in (1.0, 1.5, 2.0):
        Dd = 1.0 if Vs == 1.0 else 1.2
        Hh = Vs/(math.pi*Dd**2/4)
        area_top = math.pi*Dd**2/4
        sheet = math.pi*Dd*Hh + area_top
        mass = sheet*t/1000*7850
        print(f"  V {Vs} m3: D {Dd:.2f} m, H {Hh:.2f} m, {t} mm steel: mass {mass:.0f} kg, p = {mass*9.81/area_top:.0f} Pa = {mass*9.81/area_top/98.07:.1f} cm water")
# guide-frame stroke: digester water/dome gap  (drum rises by H in use)
# water seal depth for a drum of p Pa:  p/(rho g) metres of water must stay above the drum skirt bottom (ring or digester surface)
print(f"Water height equal to {p_d:.0f} Pa: {p_d/(1000*9.81)*100:.1f} cm (ring or slurry surface must be at least this deep outside the drum)")

# ------------------------------------------------------------ 7. pipe pressure drop
print("\n== 7. Gas pipe pressure loss (low pressure; incompressible) ==")
rho_g = 0.6*0.678 + 0.4*1.87      # kg/m3 at ~15 C, 1 atm (methane 0.678, CO2 1.87)
mu_g = 1.25e-5                    # Pa.s ASSUMED mixture
rho_air = 1.225
SG = rho_g/rho_air
print(f"Biogas density {rho_g:.3f} kg/m3 -> specific gravity {SG:.2f} (air 1; CO2 alone 1.52)")
check("60/40 biogas is slightly lighter than air", 0.85 < SG < 1.0)
Q_burn = 0.6                      # m3/h one burner at full (about 3.6 kW)
print(f"One burner {Q_burn} m3/h = {Q_burn*HV/3.6:.2f} kW gross")
def dp_pipe(d, L, Q, K=3.0):
    A = math.pi*d**2/4; v = Q/3600/A
    Re = rho_g*v*d/mu_g
    f = 64/Re if Re < 2300 else 0.316*Re**-0.25
    return (f*L/d + K)*0.5*rho_g*v*v, v, Re
print("Inside dia mm | length m | v m/s | Re | loss Pa (K=3 for fittings)")
res = {}
for d in (0.006, 0.008, 0.012, 0.015, 0.020):
    for L in (15, 30):
        dp, v, Re = dp_pipe(d, L, Q_burn)
        res[(d, L)] = dp
        print(f"  {d*1000:4.0f} | {L:3d} | {v:5.2f} | {Re:5.0f} | {dp:6.2f}")
check("12 mm x 15 m loses under 15 % of the holder pressure at 0.6 m3/h", res[(0.012, 15)] < 0.15*p_d)
check("8 mm x 15 m loses most of the holder pressure", res[(0.008, 15)] > 0.5*p_d)
check("6 mm x 30 m loses more than 12 mm x 30 m", res[(0.006, 30)] > res[(0.012, 30)])
print(f"Loss in 12 mm x 15 m as share of {p_d:.0f} Pa holder pressure: {res[(0.012,15)]/p_d:.1%}")
print(f"Three burners at once (1.8 m3/h) in 12 mm x 15 m: {dp_pipe(0.012,15,1.8)[0]:.1f} Pa")

# ------------------------------------------------------------ 8. burner jet
print("\n== 8. Burner jet: why a propane burner will not do ==")
Cd = 0.8   # ASSUMED sharp-edged orifice
def jet_d(Q_m3h, dp, rho):
    Q = Q_m3h/3600; v = math.sqrt(2*dp/rho)
    A = Q/(Cd*v); return math.sqrt(4*A/math.pi), v
P_kW = Q_burn*HV/3.6
dp_burner = 500.0
d_bio, v_bio = jet_d(Q_burn, dp_burner, rho_g)
print(f"Biogas {Q_burn} m3/h at {dp_burner:.0f} Pa at the burner: jet {d_bio*1000:.2f} mm, velocity {v_bio:.1f} m/s")
rho_p, LHV_p = 1.9, 46.3*1.9     # propane gas density kg/m3, MJ/m3 (46.3 MJ/kg)
Qp = P_kW*3.6/LHV_p
d_pr, v_pr = jet_d(Qp, 2740.0, rho_p)
print(f"Propane for the same {P_kW:.2f} kW at 2740 Pa: {Qp:.3f} m3/h, jet {d_pr*1000:.2f} mm")
A_pr = math.pi*d_pr**2/4
Qx = Cd*A_pr*math.sqrt(2*dp_burner/rho_g)*3600
print(f"A {d_pr*1000:.2f} mm propane jet on biogas at {dp_burner:.0f} Pa passes {Qx:.3f} m3/h = {Qx*HV/3.6:.2f} kW, {Qx/Q_burn:.0%} of the need")
check("unmodified propane jet gives under 20 % of the biogas need", Qx/Q_burn < 0.2)
print(f"Jet area ratio biogas/propane = {(d_bio/d_pr)**2:.1f}")
W_b = HV/math.sqrt(SG)
W_ng = 38/math.sqrt(0.6)
print(f"Wobbe index (LHV basis here) biogas {W_b:.1f} MJ/m3; natural gas (38 MJ/m3, SG 0.6, assumed) {W_ng:.1f}; ratio {W_b/W_ng:.2f}")
air_st = 0.6*2/0.21
print(f"Stoichiometric air for 60 % methane: {air_st:.1f} m3 air per m3 gas (methane alone 9.5)")
print(f"Jet momentum rate: {rho_g*Q_burn/3600*v_bio*1000:.1f} mN; little air is drawn in at this pressure, so expect a partly premixed flame")

# ------------------------------------------------------------ 9. leaks and flammability
print("\n== 9. Leaks, flammability and the room ==")
LEL_bio = 0.06   # lower bound of original's 6-12 % range, used as the design limit
room = 30.0
for ach in (0.5, 0.25):
    Qv = room*ach
    q_alarm = 0.25*LEL_bio*Qv
    print(f"Room {room:.0f} m3, {ach} air changes/h ({Qv:.1f} m3/h): steady leak that reaches 25 % of LEL: {q_alarm*1000:.0f} L/h")
print(f"Gas needed to reach the LEL in a closed {room:.0f} m3 room, well mixed: {LEL_bio*room:.1f} m3; whole 1.0 m3 holder released: {1.0/room:.1%}")
print(f"Leak of 1 % of burner flow ({Q_burn*0.01*1000:.0f} L/h) in same room at 0.5 ach: {Q_burn*0.01/(room*0.5):.3%} gas in air")
check("a full 1 m3 holder in a 30 m3 closed room is below LEL when mixed", 1.0/room < LEL_bio)
print("Pooling can exceed the mean: LEL reached locally by far smaller volumes. Keep the holder and the gas line outdoors.")

# ------------------------------------------------------------ 10. H2S
print("\n== 10. Hydrogen sulphide ==")
M_H2S = 34.08
rho_h2s = 1.44    # kg/m3 near 15 C (1.54 at 0 C, scaled)  ASSUMED round value
print("Raw H2S, ppm | room H2S at 1 % gas in air, ppm | at LEL 6 % gas, ppm | burn SO2 in a 30 m3 room at 0.5 ach, ppm")
SO2_room = lambda y: Q_burn*y*1e-6/(room*0.5)*1e6
for y in (200, 500, 1000, 2000, 5000):
    print(f"  {y:5d} | {y*0.01:6.1f} | {y*0.06:6.1f} | {SO2_room(y):6.1f}")
print("OSHA hazards table (page read 2026-12-03): odour fatigue 100-150 ppm, 20 ppm possible fatigue/headache, 500-700 ppm collapse in 5 min, 700-1000 knockdown; NIOSH IDLH 100 ppm.")
check("at 1000 ppm raw gas, a room at LEL holds H2S above 20 ppm", 1000*0.06 > 20)
M_Fe2O3 = 159.69
cap_theory = 3*M_H2S/M_Fe2O3
print(f"Fe2O3 + 3 H2S -> Fe2S3 + 3 H2O: theoretical {cap_theory:.3f} g H2S per g Fe2O3")
oxide_frac, prac = 0.30, 0.30    # ASSUMED: oxide share of rusty wool mass; practical share of theory
print("Filter life per kg rusty steel wool (oxide share 30 %, practical 30 % of theory, ASSUMED), gas 1.75 m3/day:")
for y in (200, 500, 1000, 2000):
    gday = Q_day*y*1e-6*rho_h2s*1000
    cap = 1000*oxide_frac*cap_theory*prac
    print(f"  {y:5d} ppm: {gday:.2f} g H2S/day; capacity {cap:.0f} g -> {cap/gday:.0f} days")

# ------------------------------------------------------------ 11. condensate
print("\n== 11. Water in the gas ==")
def psat(Tc): return 133.322*10**(8.07131-1730.63/(233.426+Tc))
def rho_v(Tc): return psat(Tc)*0.018015/(8.314*(Tc+273.15))
for Tc in (35, 20, 5):
    print(f"  saturated vapour at {Tc} C: {rho_v(Tc)*1000:.1f} g/m3 gas-space")
cond = (rho_v(35)-rho_v(5))*Q_day*1000
print(f"Gas leaving at 35 C and cooled to 5 C in the line drops {cond:.0f} g water/day ({cond/ Q_day:.0f} g per m3). The trap must be at the low point and below frost.")
check("condensate at 5 C is about 30 g/m3", 25 < (rho_v(35)-rho_v(5))*1000 < 40)

# ------------------------------------------------------------ 12. fixed dome and tube
print("\n== 12. Fixed dome, tube and structural loads ==")
a, hcap = 1.25, 0.55           # dome base radius, rise (ASSUMED)
Vcap = math.pi*hcap*(3*a*a+hcap**2)/6
Rsph = (a*a+hcap**2)/(2*hcap)
for hcyl in (0.9, 1.2):
    Vcyl = math.pi*a*a*hcyl
    print(f"Dome base r {a} m, rise {hcap} m (sphere radius {Rsph:.2f} m): cap {Vcap:.2f} m3; cylinder {hcyl} m: {Vcyl:.2f} m3; total {Vcap+Vcyl:.1f} m3; cap share {Vcap/(Vcap+Vcyl):.0%}")
print("Gas pressure in a fixed dome = slurry height difference; uplift on the dome footprint:")
Adome = math.pi*a*a
for hw in (0.5, 1.0):
    p = 1000*9.81*hw
    print(f"  {hw*100:.0f} cm water: p {p/1000:.1f} kPa; uplift on {Adome:.1f} m2 = {p*Adome/1000:.0f} kN ({p*Adome/9.81:.0f} kgf); earth cover that balances it at 1800 kg/m3: {p/(1800*9.81):.2f} m")
Aman = math.pi*0.3**2
print(f"  600 mm manhole plug at 1.0 m water: force {1000*9.81*1.0*Aman:.0f} N ({1000*9.81*1.0*Aman/9.81:.0f} kgf)")
check("1 m of gas head needs about 0.55 m of earth to balance", 0.5 < 1000/1800 < 0.6)
# tube digester
W = 1.4     # flat width m (original 1.2-1.5)
circ = 2*W
r_t = circ/(2*math.pi)
A_t = math.pi*r_t**2
Ltube = 9.0
Vt = A_t*Ltube
print(f"Tube: flat width {W} m -> circumference {circ:.1f} m, round radius {r_t:.2f} m, area {A_t:.2f} m2; length {Ltube} m -> {Vt:.1f} m3 total; two-thirds liquid {2/3*Vt:.1f} m3 (original 'fill to about two-thirds')")
print(f"Tube liquid at 100 L/day: retention {2/3*Vt/0.1:.0f} days")
p_relief = 1000*9.81*0.15
T_film = p_relief*r_t
t_film = 0.4e-3   # two layers of 0.2 mm ASSUMED
print(f"Relief jar at 15 cm water = {p_relief:.0f} Pa; film tension T = p r = {T_film:.0f} N/m; stress in 0.4 mm of film {T_film/t_film/1e6:.2f} MPa (poly yield order 8-12 MPa, ASSUMED; weakens with sun and cuts)")
print("Tube range from the original (flat width 1.2-1.5 m, length 8-10 m), two-thirds liquid:")
for Wf, Lt in ((1.2, 8), (1.2, 10), (1.5, 8), (1.5, 10)):
    rr = 2*Wf/(2*math.pi); Vv = math.pi*rr*rr*Lt
    print(f"  {Wf} m x {Lt} m: total {Vv:.1f} m3, liquid {2/3*Vv:.1f} m3, retention at 100 L/day {2/3*Vv/0.1:.0f} d, gas space {Vv/3:.1f} m3")
check("tube holds about two-thirds of 6 m3 at 9 m, 1.4 m flat", 3.5 < 2/3*Vt < 5.5)

# ------------------------------------------------------------ 13. digestate
print("\n== 13. Digestate store ==")
print(f"100 kg/day of slurry for a 60-day hold needs {100*60/1000:.1f} m3 of separate store; year's output {100*365/1000:.1f} m3")
check("a year's slurry is 36.5 m3", abs(100*365/1000-36.5) < 1e-9)

print("\nSummary:", "ALL PASS" if not fails else f"{len(fails)} FAIL: {fails}")
if __name__ == "__main__":
    raise SystemExit(1 if fails else 0)
