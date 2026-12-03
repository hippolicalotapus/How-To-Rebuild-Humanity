"""A04 clay and ceramics checks. Run: python3 review/calc/a04_clay_ceramics_checks.py
SOURCED (consulted 2026-12-03):
 - Lakeside Pottery 'Clay, Drying and Firing Process' (lakesidepottery.com): shrinkage 4-15 % by body; 11 % linear -> ~30 % volume;
   average clay ~20 % water + 9 % organic -> fired ware ~30 % lighter than wet clay; chemically combined water leaves ~350-500 C;
   quartz inversion 573 C (expansion); burn-off of carbon/sulphates to ~900 C; total shrinkage about 8-12 %; red clay hard ~1000 C, melts ~1250 C.
 - Ceramic Arts Network (Zakin & Bartolovic, Electric Kiln Ceramics): quartz alpha->beta at 573 C, 1-2 % expansion on heating, same contraction on cooling;
   cristobalite contraction ~3 % at ~220 C on cooling (only in some bodies fired above cone 3).
 - Original Vol04 Ch3: finished brick 22 x 11 x 7 cm, mould 24 x 12 x 7.8 cm; 3-6 t dry wood per 1,000 bricks (stated UNCERTAIN); shrinkage <6 % brick, 6-10 % pots.
 - Air-dry wood 15.5 MJ/kg gross (FAO T0269E, as used in A04 stage02/stage04).
 - Standard constants: latent heat water 2.257 MJ/kg; melting points Al 660.3, Zn 419.5, Ag 961.8, Cu 1084.6 C (standard handbook values, not re-fetched).
ASSUMPTIONS (UNVERIFIED): cp fired clay/brick 0.9 kJ/kgK; brick mass 2.7 kg for 22x11x7 cm (density ~1,600-1,800 kg/m3 assumed, measure yours);
 combined water 10 % of dry clay mass; plastic clay 22 % water on wet basis; kiln efficiencies; wall average temperature fraction 0.5; loading fraction 0.3;
 grog shrinkage mixing rule (grog does not shrink; body shrinkage = clay volume fraction x clay shrinkage); drying time scales as thickness squared."""
import math
fails = 0
def chk(n, g, w, t):
    global fails
    ok = abs(g - w) <= t
    print(("PASS " if ok else "FAIL ") + f"{n}: got {g:.5g}, want {w:.5g} +/- {t}")
    if not ok: fails += 1

# 1 shrinkage definitions
def lin(l0, l1): return (l0 - l1) / l0
chk("shrinkage bar 100 mm -> 93.5 mm dry+fired is 6.5 %", lin(100, 93.5) * 100, 6.5, 1e-9)
def total(sd, sf): return 1 - (1 - sd) * (1 - sf)
chk("drying 5 % + firing 4 % compound total %", total(.05, .04) * 100, 8.8, 1e-9)
print("  (adding gives 9.0; compounding gives 8.8; use the measured bar, not the sum)")
def volume_loss(s): return 1 - (1 - s) ** 3
chk("11 % linear -> volume loss % (source: ~30)", volume_loss(.11) * 100, 29.5, 0.05)
print("  linear % -> volume loss %:", {s: round(volume_loss(s / 100) * 100, 1) for s in (4, 6, 8, 10, 12, 15)})

# 2 mould sizing
def mould(target, s): return target / (1 - s)
for s in (.06, .08, .10, .12):
    print(f"  s={s*100:.0f}%: mould for 220x110x70 mm brick = {mould(220,s):.1f} x {mould(110,s):.1f} x {mould(70,s):.1f} mm  (naive (1+s): {220*(1+s):.1f})")
chk("mould length at 10 % for 220 mm", mould(220, .10), 244.44, 0.01)
chk("original mould 240 mm implies shrinkage %", (1 - 220 / 240) * 100, 8.333, 0.001)
chk("original mould 78 mm height implies %", (1 - 70 / 78) * 100, 10.256, 0.001)
chk("original mould 120 mm width implies %", (1 - 110 / 120) * 100, 8.333, 0.001)

# 3 grog / sand mixing rule
def body_s(s_clay, grog_mass_frac): return s_clay * (1 - grog_mass_frac)
for g in (0, .1, .2, .25, .3):
    print(f"  clay 12 % + grog {g*100:.0f} % by dry mass -> body shrinkage est {body_s(.12,g)*100:.1f} %")
chk("12 % clay + 25 % grog est shrinkage %", body_s(.12, .25) * 100, 9.0, 1e-9)

# 4 clay mass for a pot (wall volume) and water
def pot_wall_vol_L(D_out_mm, H_mm, t_mm):  # cylinder side wall + base, outer dims after firing; planning approx
    ro = D_out_mm / 2; ri = ro - t_mm
    v = math.pi * (ro ** 2 - ri ** 2) * (H_mm - t_mm) + math.pi * ro ** 2 * t_mm
    return v / 1e6  # mm3 -> litres (1 L = 1e6 mm3)
v = pot_wall_vol_L(300, 400, 12)
print(f"  300 mm dia x 400 mm high, 12 mm wall, fired: clay solid volume {v:.2f} L")
chk("pot clay solid volume L", v, 5.0609, 0.001)
cap = math.pi * (300 / 2 - 12) ** 2 * (400 - 12) / 1e6
chk("pot inner capacity L", cap, 23.213, 0.001)
rho_fired = 1.7  # kg/L assumed
m_fired = v * rho_fired
w_wet = 0.22
m_dry = m_fired * 1.0 / (1 - 0.10)  # dry green clay mass before losing 10 % combined water (assumed)
m_wet = m_dry / (1 - w_wet)
print(f"  fired {m_fired:.1f} kg, dry green {m_dry:.1f} kg, plastic {m_wet:.1f} kg, water to dry off {m_wet-m_dry:.1f} kg")
chk("fired mass kg", m_fired, 8.6035, 0.001)
chk("plastic clay needed kg", m_wet, 12.256, 0.001)
# make-size so fired pot is 300 mm at 8 %
chk("make wet diameter for 300 mm fired at 8 %", mould(300, .08), 326.09, 0.01)

# 5 drying time scaling t ~ L^2
def dry_time(t1_days, th1, th2): return t1_days * (th2 / th1) ** 2
chk("10 mm wall 4 days -> 20 mm wall days", dry_time(4, 10, 20), 16, 1e-9)
chk("10 mm wall 4 days -> 15 mm wall days", dry_time(4, 10, 15), 9, 1e-9)

# 6 quartz strain
for q in (.2, .3, .4):
    for e in (.01, .02):
        print(f"  quartz fraction {q:.0%} x inversion {e:.0%} -> body volume change {q*e*100:.2f} % (linear ~{q*e/3*100:.2f} %)")
chk("30 % quartz x 2 % -> volume %", .3 * .02 * 100, 0.6, 1e-9)

# 7 firing energy
cp = 0.9; Lw = 2.257  # kJ/kgK, MJ/kg
def firing_energy_MJ(m_ware_dry, m_free_water, T, wall_mass, wall_frac=0.5, T0=15):
    ware = m_ware_dry * cp * (T - T0) / 1000
    water = m_free_water * (Lw + 4.186 * (100 - T0) / 1000)
    walls = wall_mass * cp * (T - T0) * wall_frac / 1000
    return ware, water, walls
# pottery batch: 20 pots x 8.60 kg fired = 172 kg ware, dried to ~2 % residual moisture
mw = 20 * m_fired
ware, water, walls = firing_energy_MJ(mw / 0.9 * 0.9, 0.02 * mw, 800, 0)
print(f"  20-pot batch: ware {ware:.0f} MJ, residual water {water:.1f} MJ, no walls (pit)")
chk("ware heat 172.07 kg to 800 C MJ (hand: 154.86 x 0.785)", ware, 121.56, 0.05)
tot = ware + water
for eta in (.05, .10, .20):
    print(f"  pit/clamp eff {eta:.0%}: fuel MJ {tot/eta:.0f}, dry wood {tot/eta/15.5:.0f} kg")
chk("wood at 10 % eff kg", tot / .10 / 15.5, 84.23, 0.05)
# brick: 1000 bricks x 2.7 kg to 900 C, residual water 2 %, combined water loss already inside 2.7?
mb = 1000 * 2.7
ware_b, water_b, _ = firing_energy_MJ(mb, 0.02 * mb, 900, 0)
useful = ware_b + water_b
print(f"  1000 bricks: ware {ware_b:.0f} MJ + water {water_b:.0f} MJ = {useful:.0f} MJ useful")
chk("brick useful heat GJ", useful / 1000, 2.2916, 0.001)
for t in (3, 6):
    fuel = t * 1000 * 15.5 / 1000  # GJ
    print(f"  original {t} t wood = {fuel:.0f} GJ -> implied overall efficiency {useful/1000/fuel*100:.1f} %")
chk("3 t wood implied efficiency %", useful / 1000 / (3 * 15.5) * 100, 4.928, 0.01)
chk("6 t wood implied efficiency %", useful / 1000 / (6 * 15.5) * 100, 2.4, 0.2)

# 8 updraft kiln (brick walls) first-firing wall load
walls_mass = 1000 * 2.7
w_ware, w_water, w_walls = firing_energy_MJ(172.07, 3.4, 900, walls_mass, 0.5)
print(f"  updraft kiln 900 C: ware {w_ware:.0f} MJ, water {w_water:.0f}, walls {w_walls:.0f} MJ (half the wall mass at peak assumed)")
chk("wall heat MJ (hand: 2700 x 0.9 x 885 x 0.5 / 1000)", w_walls, 1075.275, 0.01)

# 9 heating rate power
def power_kW(m, rate_per_h): return m * cp * rate_per_h / 3600
chk("ware 251 kg at 100 C/h kW into ware", power_kW(172.07, 100), 4.3017, 0.001)
print("  at 10 % efficiency fuel burn rate kg wood/h:", round(power_kW(172.07, 100) / 0.10 * 3.6 / 15.5, 1))
chk("wood kg/h at 100 C/h, 10 %", power_kW(172.07, 100) / 0.10 * 3.6 / 15.5, 9.99, 0.01)

# 10 time to reach schedule
sched = [(15, 120, 50), (120, 120, 0), (120, 350, 60), (350, 650, 80), (650, 800, 100), (800, 800, 0)]
t = 0
for a, b, r in sched:
    if r: t += (b - a) / r
print(f"  ramp time from 15 C to 800 C at schedule rates: {t:.1f} h (plus holds)")
chk("ramp hours", t, 2.1 + 3.833 + 3.75 + 1.5, 0.05)  # (120-15)/50=2.1, (350-120)/60=3.833, (650-350)/80=3.75, 150/100=1.5

# 11 absorption / porosity (Archimedes)
Md, Ms, Msusp = 410.0, 466.0, 262.0  # illustrative numbers, NOT measured
absorb = (Ms - Md) / Md * 100
bulk_vol = Ms - Msusp
P = (Ms - Md) / bulk_vol * 100
bd = Md / bulk_vol
chk("example absorption %", absorb, 13.659, 0.001)
chk("example apparent porosity %", P, 27.451, 0.001)
chk("example bulk density g/cm3", bd, 2.0098, 0.001)
chk("brick 12 % cold soak: wet mass of 2.7 kg brick", 2.7 * 1.12, 3.024, 1e-9)

# 12 fixed points for temperature
fixed = {"Zn": 419.5, "Al": 660.3, "Ag": 961.8, "Cu": 1084.6}
print("  fixed points C:", fixed)
chk("Cu minus Al spacing", fixed['Cu'] - fixed['Al'], 424.3, 1e-9)

# 13 loading
def pots_per_chamber(ch_vol_m3, pot_vol_m3, fill=0.3): return ch_vol_m3 * fill / pot_vol_m3
chamber = 1.0 * 1.0 * 1.0
pot = math.pi * .15 ** 2 * .4
print(f"  1 m3 chamber, 300x400 pot gross vol {pot:.4f} m3 -> {pots_per_chamber(chamber,pot):.1f} pots at 30 % fill")
chk("pots per m3 at 30 %", pots_per_chamber(chamber, pot), 10.6, 0.1)

print("TOTAL FAILS:", fails)
