"""A01 cold-weather indoor refuge: heat budget and ventilation checks.
Run: python3 review/calc/a01_cold_refuge_checks.py   (exit 1 on any failed assertion)
Inputs sourced: 1 met = 58.2 W/m2 (ASHRAE 55 usage; LBL Modelica doc); adult surface 1.8 m2;
CO2 generation 0.0052 L/s per adult (ASHRAE 62.1 / ASTM D6245, via PMC5666301);
R-values AHFC table; 1 R(imperial) = 0.17611 RSI. Surface R-values for the house are PLANNING ASSUMPTIONS.
"""
import sys
fails = 0
def chk(name, got, want, tol):
    global fails
    ok = abs(got - want) <= tol
    print(("PASS " if ok else "FAIL ") + f"{name}: got {got:.4g}, want {want:.4g} +/- {tol}")
    if not ok: fails += 1

RSI = 0.17611
RHOCP = 1.2 * 1005 / 3600      # Wh/(m3 K) -> W per (m3/h) per K
chk("air volumetric heat capacity W/(m3/h K)", RHOCP, 0.335, 0.002)
body_total = 58.2 * 1.8
chk("seated resting heat output W", body_total, 104.76, 0.01)

# Room 3 x 4 x 2.4 m
L, W, H = 4.0, 3.0, 2.4
V = L*W*H; chk("room volume m3", V, 28.8, 1e-9)
floor = L*W
ext_wall_gross = L*H            # one 4 m exterior wall
win = 1.2                        # m2
ext_wall = ext_wall_gross - win
part = (2*W + L)*H              # three interior partitions
door = 1.9*0.8
part_net = part - door
chk("exterior wall net m2", ext_wall, 8.4, 1e-9)
chk("partition net m2", part_net, 22.48, 0.005)  # (6+4)*2.4=24 minus door 1.52
def UA(rvals_areas):  # list of (R_imperial, area, temp_fraction)
    return sum(a*f/(r*RSI) for r,a,f in rvals_areas)

def case(name, n, gain_each, dT_out, ach, win_R, wall_R=12, ceil_R=20, floor_R=8, part_f=0.5, extra=0.0):
    surf = [(wall_R, ext_wall, 1.0), (win_R, win, 1.0), (ceil_R, floor, part_f if ceil_R else 0),
            (floor_R, floor, part_f), (4.0, part_net, part_f)]
    ua = UA(surf)
    uv = RHOCP*ach*V
    tot = ua+uv
    gain = n*gain_each + extra
    dT = gain/tot
    return ua, uv, tot, gain, dT

print()
# Case 1: 4 people, 100 W each, ACH 0.5, window with film (R 1.7), outdoors -30
ua, uv, tot, gain, dT = case("base", 4, 100, 30, 0.5, 1.7)
print(f"base: UA={ua:.2f} W/K, vent={uv:.2f} W/K, total={tot:.2f}, gain={gain} W, rise={dT:.2f} K")
chk("base UA W/K", ua, 29.90, 0.02)  # hand sum: 3.975+4.008+1.704+4.259+15.96
# Case 2: bare single glass
ua2, uv2, tot2, g2, dT2 = case("bare", 4, 100, 30, 0.5, 0.9)
print(f"single glass: UA={ua2:.2f}, rise={dT2:.2f}")
# Case 3: 70 W sensible per person conservative
ua3, uv3, tot3, g3, dT3 = case("cons", 4, 70, 30, 0.5, 1.7)
print(f"70 W each: rise={dT3:.2f}")
# Case 4: 1 person
ua4, uv4, tot4, g4, dT4 = case("one", 1, 100, 30, 0.5, 1.7)
print(f"1 person: rise={dT4:.2f}")
# Case 5: tighter room, ACH 0.3 and window blanket R 2.7
ua5, uv5, tot5, g5, dT5 = case("tight", 4, 100, 30, 0.3, 2.7)
print(f"tight: UA={ua5:.2f}, vent={uv5:.2f}, rise={dT5:.2f}")
# Case 6: whole house (200 m3... 100 m2 floor) at same people: scale: UA assumed ~ 4x shell
house_floor = 90.0; house_V = house_floor*2.4
shell = [(12, 2*(9+10)*2.4 - 10, 1.0), (1.7, 10, 1.0), (20, house_floor, 1.0), (8, house_floor, 0.5)]
ua_h = UA(shell); uv_h = RHOCP*0.5*house_V
dT_h = 400/(ua_h+uv_h)
print(f"whole house: UA={ua_h:.1f}, vent={uv_h:.1f}, rise={dT_h:.2f} K for 400 W")
chk("room/house rise ratio >=2", dT/dT_h, 2.0, 100)  # informational: ratio printed below
print(f"ratio room rise / house rise = {dT/dT_h:.2f}")
assert dT > 2*dT_h
# Ventilation for CO2
G = 4*0.0052/1000   # m3/s
for target_total in (1000, 2500, 5000):
    rise = (target_total-420)*1e-6
    q = G/rise                 # m3/s
    ach_req = q*3600/V
    loss_W_per_K = RHOCP*q*3600
    print(f"CO2 target {target_total} ppm (outdoor 420): Q={q*1000:.2f} L/s, ACH={ach_req:.2f}, vent loss {loss_W_per_K:.1f} W/K")
q1000 = G/(580e-6)
chk("flow for 1000 ppm L/s", q1000*1000, 35.86, 0.05)
q5000 = G/(4580e-6)
chk("flow for 5000 ppm L/s", q5000*1000, 4.54, 0.02)
chk("ACH for 5000 ppm", q5000*3600/V, 0.568, 0.005)
chk("ACH for 1000 ppm", q1000*3600/V, 4.48, 0.02)
# Steady-state CO2 at ACH 0.5 with 4 people
q05 = 0.5*V/3600
c_rise = G/q05*1e6
print(f"CO2 rise at ACH 0.5, 4 people: {c_rise:.0f} ppm -> total {420+c_rise:.0f}")
chk("CO2 rise ACH0.5 ppm", c_rise, 5200.0, 1.0)
# Time constant to reach 95 percent of steady CO2
tau_h = 1/0.5
print(f"time constant at ACH 0.5 = {tau_h:.1f} h; 95% in {3*tau_h:.1f} h")
# Required heat to hold +15 K at base conditions
need = 15*tot
print(f"heat needed to hold +15 K in base room: {need:.0f} W")
# Hay-free: temperature of room at -30 outside
print(f"indoor temp base at -30 C outdoor: {-30+dT:.1f} C (if adjacent spaces also near -30; see note)")
# Fuel energy: heat for 12 h at 400 W
kWh = 400*12/1000; print(f"400 W for 12 h = {kWh} kWh = {kWh*3.6:.1f} MJ")
chk("MJ for 4.8 kWh", kWh*3.6, 17.28, 0.01)
print()
print("Heat required (W) to hold indoor 10 C; base (ACH0.5, film window) vs tight (ACH0.3, blanketed window R2.7)")
for t_out in (-10,-20,-30,-40):
    d = 10 - t_out
    print(f"  outdoor {t_out:>4} C: dT={d} K  base {d*tot:6.0f} W   tight {d*tot5:6.0f} W   minus 4 people 400 W: base {d*tot-400:6.0f}  tight {d*tot5-400:6.0f}")
chk("base need at -30 for 10 C (W)", 40*tot, 1389.2, 1.0)
sys.exit(1 if fails else 0)
