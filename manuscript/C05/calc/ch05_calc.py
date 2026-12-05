"""C05 ch05 calculations: ash load, tables, beam scaling (A06 v06-c01 s7), tray, labour, ladder. Run: python3 -I ch05_calc.py"""
import math
g = 9.80665
def kpa(rho, h_mm): return rho * g * (h_mm / 1000) / 1000
def h_for(P, rho): return P * 1000 / (rho * g) * 1000  # mm

print("== Table 1 dry, kPa")
dry = (400, 700, 1000, 1300, 1600)
for h in (10, 25, 50, 100, 150, 200, 300):
    print(h, [round(kpa(r, h), 2) for r in dry])
print("== Table 2 wet, kPa")
wet = (1000, 1200, 1500, 1800, 2000)
for h in (10, 25, 50, 100, 150, 200, 300):
    print(h, [round(kpa(r, h), 2) for r in wet])
print("== Table 3 depth (mm) to reach P")
for P in (0.5, 1, 2, 3, 7.5):
    print(P, [round(h_for(P, r)) for r in (700, 1000, 1300, 1500, 1800, 2000)])

print("== W1 100 mm dry 1000 vs wet 1800:", round(kpa(1000,100),3), round(kpa(1800,100),3), "ratio", round(1800/1000,2))
print("== W2 USGS cross-check, 100 mm: dry 500-1300:", round(kpa(500,100),2), round(kpa(1300,100),2), " wet 1000-2000:", round(kpa(1000,100),2), round(kpa(2000,100),2))
print("== W3 tray 0.80 kg on 0.25 m2:", 0.8/0.25, "kg/m2 =", round(0.8/0.25*g/1000,4), "kPa; depth equivalent at 1000:", 0.8/0.25/1000*1000, "mm")
print("   tray 12.5 kg/m2? 3.2 kg on 0.25 m2 =", 3.2/0.25, "kg/m2 =", round(3.2/0.25*g/1000,3), "kPa")
print("== W4 time to limit: 2 kPa at 20 mm/h dry1000, wet1500:", round(h_for(2,1000)/20,1), round(h_for(2,1500)/20,1))
print("   1 kPa at 10 mm/h dry 1000:", round(h_for(1,1000)/10,1), " 0.5 kPa wet1500 at 10 mm/h:", round(h_for(0.5,1500)/10,1))

print("== W5 Spence check 200 mm x 1500:", round(kpa(1500,200),2))

print("== Beam scaling (A06 table values at 3.0 kPa total; span proportional to 1/sqrt(load))")
def allow_total(L_table, L, margin=0.8): return 3.0 * (margin * L_table / L) ** 2
# E1: 4.0 x 6.0 m frame house, rafters 7.5x20 at 60 cm, table 3.0 m, run 2.0 m
for dead in (0.5, 1.0):
    Pt = allow_total(3.0, 2.0)
    print("E1 allowable total", round(Pt,2), "dead", dead, "ash allowed", round(Pt-dead,2), "kPa; wet1500 depth mm", round(h_for(Pt-dead,1500)), "dry1000 mm", round(h_for(Pt-dead,1000)))
# with 0.9 factor for long steep roofs
Pt = allow_total(3.0*0.9, 2.0); print("E1 with 0.9 factor total", round(Pt,2), "ash allowed (dead 0.5)", round(Pt-0.5,2), "wet1500 mm", round(h_for(Pt-0.5,1500)))
# E2: light roof, 38x184 at 60 cm: table 2.1 m, actual span 2.4 m (not allowed at 80%)
Pt = allow_total(2.1, 2.4); print("E2 38x184@60 span 2.4:", round(Pt,2), "total; ash allowed (dead 0.3)", round(Pt-0.3,2), "wet1500 mm", round(h_for(Pt-0.3,1500)), "dry1000 mm", round(h_for(Pt-0.3,1000)))
# E3: beam 184x286 trib 2.4 table 3.7 m, actual span 3.0 m
Pt = allow_total(3.7, 3.0); print("E3 184x286 trib2.4 span 3.0:", round(Pt,2))
# E4 round purlin 25 cm trib 2 m table 3.1 m span 3.0
Pt = allow_total(3.1, 3.0); print("E4 round 25cm trib2 span3.0:", round(Pt,2))
# scaling for tributary other than listed
print("trib scaling 184x286 at W=2.0:", round(4.3*math.sqrt(1.8/2.0),2))
# load reduction factor needed: span reduction needed to carry P total with a prop at mid-span
print("mid-span prop halves span -> capacity x4:", (1/0.5)**2)

print("== Snow + ash sum: 1.2 kPa snow (A06 range 1.5-2.0) + 100 mm wet1500 ash", round(1.5+kpa(1500,100),2), round(2.0+kpa(1500,100),2))
print("   snow 0.3 settled + 60 mm dry1000 ash", round(0.3+kpa(1000,60),2))
print("== Pinatubo-like: 100 mm wet 1800 + rain on flat roof ponded 20 mm water =", round(kpa(1800,100)+ 1000*g*0.02/1000/1000,2))

print("== Clearing labour: roof plan area, depth, volume, mass, person-h at 0.5/1/2 m3/h")
for A, h in ((80, 100), (120, 150), (200, 50)):
    V = A * h / 1000
    print(A, "m2", h, "mm", "V m3", V, "dry t", V*1.0, "wet(1800) t", V*1.8, "person-h", [V/r for r in (0.5,1,2)])
print("   shovel load 1 shovel 0.01 m3? (assumed) -> shovels per m3:", 1/0.01)
# crew shifts: 20 min on 10 min off? work-rest assumed
V=8
for crew in (2,4):
    print("crew",crew,"time for 8 m3 at 1 m3/p-h:", V/(crew*1.0), "h on tools; with 1/3 rest", round(V/(crew*1.0)*1.5,1), "h")
print("== Ladder 4:1 rule: height 3.0 m -> base out", 3.0/4, "m; angle", round(math.degrees(math.atan(4)),1))
print("== Ceiling sag limit span/240:", [ (L, round(L*1000/240,1)) for L in (2.0,3.0,4.0)], "mm; span/120:", [ (L, round(L*1000/120,1)) for L in (2.0,3.0,4.0)])
print("== Load per metre of eave strip 0.6 m overhang, wet 1500 100 mm:", round(kpa(1500,100)*0.6,2), "kN/m")
print("== Load on 1 m of gutter, 150 mm wide, 100 mm ash 1500:", round(0.15*0.1*1500,1), "kg per m")
print("== Wall pile: 0.5 m high ash pile at 1000-1500 kg/m3 pressure at base (kPa):", round(kpa(1000,500),2), round(kpa(1500,500),2))
print("== Drift: ash 100 mm falls; valley collects from 2 sides -> 2x?:", round(kpa(1500,200),2), "kPa if 200 mm in valley, wet1500")
print("== Flat roof 6x8 m, 50 mm wet ash 1500, mass t:", 6*8*0.05*1.5)
print("== Roof pitch: plan area = sloped area x cos(angle); 30 deg:", round(math.cos(math.radians(30)),3), " 9:12 ->", round(math.degrees(math.atan(9/12)),1), "deg", round(math.cos(math.atan(9/12)),3))
