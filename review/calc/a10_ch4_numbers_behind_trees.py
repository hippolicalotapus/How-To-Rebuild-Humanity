"""A10 Ch4 supplement: numbers behind Vol10 Ch4 trees s1 (water), s17 (cold house), s19 (frost), s25 (hay, grain).
Run: python3 a10_ch4_numbers_behind_trees.py   (stdlib only; writes two SVG plates to the path given by OUT env or default)
Every table in development/A10/A10-ch4-20261204T100000Z-numbers-behind-the-trees.md is printed here."""
import math, os
OUT = os.environ.get("OUT", "development/illustrations/A10")
TSP = 4.92892  # mL per US teaspoon (exact: 1 tsp = 1/3 tbsp = 4.92892159375 mL)

print("== T1 Chlorine dose: C (mg/L) = drops x v_drop(mL) x S(mg/mL) / V(L); S = percent x 10 mg/mL (w/v taken = w/w)")
def dose(drops, vd, pct, V=1.0):
    return drops * vd * pct * 10 / V
print("Table 1.1 dose in mg/L for 2 drops per litre (Vol10 clear water) and 4 drops (Vol10 cloudy/cold)")
print("drop mL | pct | 2 drops | 4 drops")
for vd in (0.03, 0.05, 0.10):
    for pct in (3.0, 5.0, 5.25, 6.0, 8.25):
        print(f"{vd:5.2f} | {pct:5.2f} | {dose(2,vd,pct):6.2f} | {dose(4,vd,pct):6.2f}")
print("CDC: 2 drops = 0.1 mL per L at 5-9 %:", dose(2, 0.05, 5.0), "to", dose(2, 0.05, 9.0), "mg/L")
print("Health Canada: 2 drops = 0.2 mL per L at 5.25 %:", round(0.2*5.25*10,2), "mg/L")
print("Table 1.2 drops needed per litre for 5 mg/L target = 5 / (v_drop x pct x 10)")
print("pct | v=0.03 | v=0.05 | v=0.10")
for pct in (5.0, 5.25, 6.0, 8.25):
    print(pct, *[round(5/(vd*pct*10), 2) for vd in (0.03, 0.05, 0.10)])
print("Table 1.3 volume of 5 % bleach for 5 mg/L (mL) and 10 mg/L; tsp = 4.929 mL")
for V in (1, 4, 20, 200, 1000):
    m5 = 5*V/50; m10 = 10*V/50
    print(f"{V:5d} L: {m5:7.2f} mL ({m5/TSP:6.2f} tsp)  | 10 mg/L {m10:7.2f} mL ({m10/TSP:6.2f} tsp)")
print("Dilutions of 5 % bleach: to 0.5 % = 1 part + 9 parts water ->", 5/10, "%; to 0.05 % = 1 + 99 ->", round(5/100, 3), "%")
for pct in (5.0, 6.0, 8.25):
    print(f"  from {pct} %: parts water per 1 part bleach for 0.5 % = {pct/0.5-1:.2f}; for 0.05 % = {pct/0.05-1:.1f}")
print("0.5 % = ", 0.5*10000, "mg/L; 0.05 % =", 0.05*10000, "mg/L")
print("Health Canada surface mix 5 mL in 750 mL of 5.25 %: ", round(5*52.5*1000/755), "mg/L (", round(5*5.25/755, 4), "% )")
print("Dropper calibration: drops per mL n -> v_drop = 1/n; Vol10 2 drops needs n >= 20 for 0.1 mL; n=10 gives", dose(2, 0.1, 5.0), "mg/L")

print("== T1b Boiling point vs altitude (standard atmosphere + Antoine eq. water 1-100 C, mmHg; constants from textbook, not fetched)")
def pres(h):  # kPa
    return 101.325*(1-2.25577e-5*h)**5.25588
def tb(pkpa):
    p = pkpa*7.50062
    A, B, C = 8.07131, 1730.63, 233.426
    return B/(A-math.log10(p)) - C
for h in (0, 650, 1000, 1500, 1981, 2500):
    print(f"h={h:5d} m  P={pres(h):6.2f} kPa  boil={tb(pres(h)):5.1f} C")
print("6,500 ft =", 6500*0.3048, "m (CDC 3 min boil threshold)")

print("== T2 Alum: dose mg/L = tsp x 4.929 mL x bulk density (g/mL) x 1000 / V(L); bulk density UNVERIFIED")
print("tsp per 10 L | rho 0.7 | rho 0.9 | rho 1.1  (mg/L)")
for t in (1/32, 1/16, 1/8, 1/4, 1/2):
    print(f"{t:6.4f} | " + " | ".join(f"{t*TSP*r*1000/10:6.1f}" for r in (0.7, 0.9, 1.1)))
print("ratio Vol10 high end (1/2 tsp) to jar-test optimum 20 mg/L at rho 0.9:", round(0.5*TSP*0.9*100/20, 1), "x; low end (1/4):", round(0.25*TSP*0.9*100/20, 1), "x")
print("mass for 20 mg/L in 10 L =", 20*10, "mg; volume at rho 0.9 =", round(200/900, 3), "mL =", round(200/900/TSP, 3), "tsp")
# molar masses from standard atomic weights
Al, S, O, H, K = 26.982, 32.06, 15.999, 1.008, 39.098
mw_sulf = 2*Al + 3*(S+4*O) + 14*(2*H+O)
mw_kalum = K + Al + 2*(S+4*O) + 12*(2*H+O)
print("Al2(SO4)3.14H2O M =", round(mw_sulf, 1), "Al % =", round(2*Al/mw_sulf*100, 2))
print("KAl(SO4)2.12H2O  M =", round(mw_kalum, 1), "Al % =", round(Al/mw_kalum*100, 2))
print("mass of potassium alum for same Al as 1 g aluminium sulfate =", round((mw_kalum/Al)/(mw_sulf/(2*Al)), 3), "g")
print("Jar-test stock: 1 g alum in 1 L = 1 mg/mL, so mL of stock added to a 1 L jar = dose in mg/L; jars at 5, 10, 20, 40, 80 mL of stock (mg/L)")

print("== T3 Slow sand filter: area = Q / v; sand volume = area x depth")
print("Table 3.1 area (m2) and diameter (m) for N people at 20 L/person/day, continuous 24 h")
print("N | Q m3/h | v=0.1: A d | v=0.2: A d | v=0.4: A d | sand m3 at 0.8 m, v=0.1")
for N in (4, 10, 30, 100, 300):
    Q = N*20/1000/24
    cells = []
    for v in (0.1, 0.2, 0.4):
        A = Q/v; d = math.sqrt(4*A/math.pi); cells.append(f"{A:6.3f} {d:5.2f}")
    print(N, f"{Q:7.4f}", " | ".join(cells), f"| {Q/0.1*0.8:5.2f}")
dbar = 0.57; Abar = math.pi*dbar**2/4
print("200 L barrel dia 0.57 m: area", round(Abar, 3), "m2; at 0.1 m/h =", round(Abar*0.1*1000, 1), "L/h =", round(Abar*0.1*24*1000), "L/day (24 h) ->", round(Abar*0.1*24*1000/20, 1), "people at 20 L; at 10 h/day:", round(Abar*0.1*10*1000))
print("Level-drop check: rate v m/h = fall of standing water cm/h /100 with NO inflow; 0.1-0.4 m/h = 10-40 cm per h")
print("Vol10 standing water 5-10 cm drains in", 5/40, "to", 10/10, "h at 0.4 to 0.1 m/h if not fed")
print("Vol10 stack: sand 60-100, gravel 10-15 + 10-15 =", 20, "-", 30, "cm; literature (excerpts) sand 0.6-1.0 m, gravel 0.3-0.5 m, supernatant 0.5-1.0 m")

print("== T4 Cold house")
g = 9.80665
print("2.0 kPa snow design load =", round(2000/g, 1), "kg/m2")
print("depth for 2.0 kPa at density 100/200/250/300 kg/m3 (m):", [round(2000/g/r, 2) for r in (100, 200, 250, 300)])
print("60 cm at 250 kg/m3 =", 0.6*250, "kg/m2 =", round(0.6*250*g/1000, 2), "kPa =", round(0.6*250/(2000/g)*100), "% of design; drift x2-3 ->", 0.6*250*2, "-", 0.6*250*3, "kg/m2")
print("60 cm at 100/300 kg/m3:", 0.6*100, 0.6*300)
def es(t): return 6.112*math.exp(17.62*t/(243.12+t))  # hPa, Magnus (WMO form)
def rho_v(t, rh): return es(t)*rh*100/(461.5*(t+273.15))*1000  # g/m3
print("Vapour density g/m3: 20 C 40 %:", round(rho_v(20, .4), 2), "| -20 C 70 %:", round(rho_v(-20, .7), 2), "| -33 C 70 %:", round(rho_v(-33, .7), 2))
cp, rho = 1005, 1.2
for out_t, rh_o in ((-20, .7), (-33, .7)):
    for L in (5, 10):
        dv = rho_v(20, .4)-rho_v(out_t, rh_o)
        Q = L*1000/dv/24  # m3/h
        P = rho*cp*Q/3600*(20-out_t)
        print(f"out {out_t} C: {L} L/day of vapour needs {Q:5.1f} m3/h ({Q*1000/3600:5.1f} L/s) of fresh air; heat to warm it = {P:5.0f} W; room 60 m3 -> {Q/60:4.2f} air changes/h")
print("2 kW room at dT = 20-(-33) = 53 K: UA =", round(2000/53, 1), "W/K")
print("1 R (ft2 F h/Btu) =", 0.17611, "RSI (m2 K/W); R-4 =", round(4*0.17611, 2), "R-8 =", round(8*0.17611, 2), "R-40 =", round(40*.17611, 2), "R-50 =", round(50*.17611, 2))
print("Heat loss W/m2 at dT 50 K: bare window R-1 (assumed), + shutter R-4, R-8 (series)")
for Rs in (0, 4, 8):
    Rt = 1+Rs; U = 5.678/Rt
    print(f"  shutter R-{Rs}: total R-{Rt}  U={U:5.2f} W/m2K  loss={U*50:6.1f} W/m2  saving {100*(1-1/Rt):4.0f} %")
print("Roof vent 1/300 of ceiling: 25 m2 ->", round(25/300*1e4), "cm2 (", round(math.sqrt(25/300*1e4), 1), "cm square )")
print("Stove clearance 18 in =", 18*2.54, "cm; 6 in =", 6*2.54, "cm; shield reduction", round(100*(1-6/18), 1), "% (NFPA 211 values recalled, not opened)")
print("Egress window 50 x 65 cm =", 0.50*0.65, "m2 (recalled NBC minimum 0.35 m2, short side 380 mm: NOT opened)")
print("Vestibule 1.2-1.5 m deep; snow/wood: 2 cords/room at 25-30 m2 (see A10 Ch2 supp A)")

print("== T5 Frost and ice")
print("weep hole depth: frost depth 2.4 + 0.3 =", round(2.4+0.3, 2), "m (Vol10 'about 2.7 m')")
k, rho_i, L = 2.2, 917, 334000
c = math.sqrt(2*k*86400/(rho_i*L))
print("Stefan ideal bare-ice growth h = c sqrt(FDD), c =", round(c, 4), "m per sqrt(C.day)")
for F in (100, 300, 500, 800, 1200, 1800):
    print(f"  FDD {F:5d}: h = {c*math.sqrt(F):5.2f} m")
print("FDD for h=0.6 and 1.0 m:", round((0.6/c)**2), round((1.0/c)**2), "(k, rho, L textbook, not fetched; snow cover reduces growth)")

print("== T6 Hay and grain moisture")
print("F to C: 125", round((125-32)/1.8, 1), "130", round((130-32)/1.8, 1), "170", round((170-32)/1.8, 1))
def mf(m0, w0, wf): return m0*(1-w0)/(1-wf)
print("hay 1000 kg at 25 % -> 15 %:", round(mf(1000, .25, .15), 1), "kg; water", round(1000-mf(1000, .25, .15), 1))
print("grain 1000 kg 17 % -> 13 %:", round(mf(1000, .17, .13), 1), "kg; water", round(1000-mf(1000, .17, .13), 1))
print("grain 1000 kg 17 % -> 14.5 %:", round(mf(1000, .17, .145), 1), "kg; water", round(1000-mf(1000, .17, .145), 1))
print("grain 1000 kg 20 % -> 14 %:", round(mf(1000, .20, .14), 1), "kg; water", round(1000-mf(1000, .20, .14), 1))
print("20 kg bale at 20 % holds", 20*0.20, "kg water; at 15 %:", 20*0.15, "kg; at 12 %", 20*.12)
print("Moisture-meter-free check: weigh sample, oven/stove-dry at low heat to constant mass, w = (m0-md)/m0")
print("  example 500 g -> 435 g dry: w =", round((500-435)/500*100, 1), "%")
print("Bin ventilation time t = n V / Q: tank 10 m3, fan 0.1 m3/s, n=5 changes ->", 5*10/0.1/60, "min; n=3 ->", 3*10/0.1/60)

# ---------- figures ----------
def svg_head(w, h, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="sans-serif" font-size="12">'
            f'<rect width="100%" height="100%" fill="white"/><text x="{w/2}" y="20" text-anchor="middle" font-size="14" font-weight="bold">{title}</text>')
def fig_p04():
    w, h = 720, 460; x0, x1, y0, y1 = 70, 600, 400, 60
    s = svg_head(w, h, "A10-P04 Chlorine dose at 2 drops per litre vs drop size and bleach strength")
    ymax = 20.0
    def Y(v): return y0 - (y0-y1)*v/ymax
    def X(v): return x0 + (x1-x0)*(v-3.0)/(9.0-3.0)
    for v in range(0, 21, 5):
        s += f'<line x1="{x0}" y1="{Y(v)}" x2="{x1}" y2="{Y(v)}" stroke="#bbb"/><text x="{x0-6}" y="{Y(v)+4}" text-anchor="end">{v}</text>'
    for p in (3, 5, 6, 8.25):
        s += f'<line x1="{X(p)}" y1="{y1}" x2="{X(p)}" y2="{y0}" stroke="#eee"/><text x="{X(p)}" y="{y0+16}" text-anchor="middle">{p} %</text>'
    s += f'<text x="{(x0+x1)/2}" y="{y0+36}" text-anchor="middle">bleach strength (sodium hypochlorite, % w/v taken as w/w)</text>'
    s += f'<text transform="translate(18 {(y0+y1)/2}) rotate(-90)" text-anchor="middle">free chlorine dose, mg per litre</text>'
    for i, (vd, dash) in enumerate(((0.03, "2,3"), (0.05, ""), (0.10, "7,3"))):
        pts = " ".join(f"{X(p):.1f},{Y(dose(2, vd, p)):.1f}" for p in (3, 5, 6, 8.25))
        s += f'<polyline points="{pts}" fill="none" stroke="#000" stroke-width="2" stroke-dasharray="{dash}"/>'
        ly = Y(dose(2, vd, 8.25)); s += f'<text x="{X(8.25)+6}" y="{ly+4}" font-size="11">{vd} mL/drop: {dose(2,vd,8.25):.1f}</text>'
    s += f'<rect x="{x0}" y="{Y(5)}" width="{x1-x0}" height="0.5" fill="#000"/><text x="{x0+4}" y="{Y(5)-4}" font-size="11">CDC target about 5 mg/L (0.1 mL of 5 % per litre)</text>'
    s += f'<line x1="{x0}" y1="{Y(10.5)}" x2="{x1}" y2="{Y(10.5)}" stroke="#000" stroke-dasharray="1,4"/><text x="{x0+4}" y="{Y(10.5)-4}" font-size="11">Health Canada 0.2 mL of 5.25 %: 10.5 mg/L</text>'
    s += f'<text x="{w/2}" y="{h-12}" text-anchor="middle" font-size="11">Calibrate the dropper (drops per mL) before trusting any "drops" figure.</text></svg>'
    return s
def fig_p05():
    w, h = 700, 470
    s = svg_head(w, h, "A10-P05 Slow sand filter section: Vol10 layers beside literature ranges (not to scale)")
    # tank
    s += '<rect x="60" y="50" width="210" height="360" fill="none" stroke="#000" stroke-width="2"/>'
    layers = [("standing water 5-10 cm (Vol10)", 50, 80, "none"), ("sand 60-100 cm", 80, 290, "url(#d)"), ("fine gravel 10-15 cm", 290, 340, "none"), ("coarse gravel 10-15 cm", 340, 395, "none")]
    s += '<defs><pattern id="d" width="8" height="8" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="#000"/><circle cx="6" cy="6" r="1" fill="#000"/></pattern></defs>'
    for t, a, b, f in layers:
        s += f'<rect x="60" y="{a}" width="210" height="{b-a}" fill="{f}" stroke="#000"/>'
        s += f'<text x="285" y="{(a+b)/2-4 if a>50 else 62}" font-size="11">{t}</text>'
    s += '<line x1="60" y1="395" x2="20" y2="395" stroke="#000" stroke-width="2"/><rect x="14" y="390" width="8" height="40" fill="none" stroke="#000"/><text x="62" y="428" font-size="11">outlet at base (raised above sand surface)</text>'
    s += '<text x="285" y="76" font-size="10">literature: supernatant 0.5-1.0 m</text><text x="285" y="204" font-size="10">literature: sand 0.6-1.0 m</text><text x="285" y="334" font-size="10">literature: gravel 0.3-0.5 m</text>'
    s += '<line x1="165" y1="30" x2="165" y2="48" stroke="#000"/><polygon points="165,48 161,40 169,40" fill="#000"/><text x="175" y="42" font-size="11">feed: slow, steady</text>'
    s += '<text x="285" y="440" font-size="11">Rate v = Q/A = 0.1-0.4 m/h (excerpts).</text>'
    s += '<text x="285" y="456" font-size="11">Unfed level falls 10-40 cm/h. Area at 0.1 m/h: 0.0083 m2 per person.</text></svg>'
    return s
os.makedirs(OUT, exist_ok=True)
for name, fn in (("A10-P04-chlorine-dose-vs-drop-size-20261204T100000Z.svg", fig_p04), ("A10-P05-slow-sand-filter-section-20261204T100000Z.svg", fig_p05)):
    open(os.path.join(OUT, name), "w").write(fn())
    print("wrote", name)
