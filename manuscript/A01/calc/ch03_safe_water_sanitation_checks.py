"""A01 ch 3 (safe water, hand-washing, emergency sanitation): arithmetic behind the chapter's tables and examples.
Run: python3 manuscript/A01/calc/ch03_safe_water_sanitation_checks.py   (exit 1 if any check fails)
Checks arithmetic only. Inputs (drop size, bleach density taken as 1 g/mL so 5 % = 50 mg chlorine per mL,
wood energy, stove efficiency, filter rate, body-waste volumes) are planning assumptions; see chapter section 27."""
import math, sys
fails = 0
def chk(name, got, want, tol):
    global fails
    ok = abs(got - want) <= tol
    print(("PASS " if ok else "FAIL ") + f"{name}: got {got:.5g}, chapter prints {want:.5g} (tol {tol})")
    fails += (not ok)
def rng(name, got, lo, hi):
    global fails
    ok = lo <= got <= hi
    print(("PASS " if ok else "FAIL ") + f"{name}: got {got:.5g}, chapter range {lo:.5g} to {hi:.5g}")
    fails += (not ok)

# --- bleach dose: 0.1 mL per litre (2 drops of 0.05 mL)
mgml = lambda pct: pct*10.0            # mg available chlorine per mL, taking 1 % = 10 mg/mL
dose = lambda pct, ml_per_l: mgml(pct)*ml_per_l
chk("5 % at 0.1 mL/L, mg/L", dose(5, .1), 5, 0); chk("6 %", dose(6, .1), 6, 0)
chk("8.25 %", dose(8.25, .1), 8.3, 0.06); chk("9 %", dose(9, .1), 9, 0)
chk("double dose 5 %", dose(5, .2), 10, 0); chk("double dose 9 %", dose(9, .2), 18, 0)
chk("1 % bleach at 0.5 mL/L", dose(1, .5), 5, 0)
chk("12 % at 1 drop (0.05 mL)/L", dose(12, .05), 6, 0); chk("10 % at 1 drop/L", dose(10, .05), 5, 0)
# volume table (mL of bleach), clear water 0.1 mL/L
for litres, ml in ((1, .1), (2, .2), (10, 1), (20, 2), (200, 20), (1000, 100)): chk(f"clear {litres} L", litres*.1, ml, 1e-9)
chk("200 L in 5 mL teaspoons", 20/5, 4, 0); chk("200 L doubled, teaspoons", 40/5, 8, 0)
chk("1000 L clear in mL", 1000*.1, 100, 0)
chk("quarter teaspoon mL", 5/4, 1.25, 0); chk("quarter tsp in 10 L of 5 %, mg/L", mgml(5)*1.25/10, 6.25, 0.01)
chk("half tsp in 20 L of 9 %, mg/L", mgml(9)*2.5/20, 11.25, 0.01)
# drop calibration
chk("drops per 5 mL teaspoon at 0.05 mL", 5/.05, 100, 0)
chk("drops per teaspoon at 0.09 mL", 5/.09, 56, 0.5)
rng("mg/L from 2 big drops (0.09 mL) of 9 %", mgml(9)*.18, 16, 16.5)
# US guidance cross-check: 8 drops of 6 % per US gallon
chk("8 drops 6 % per 3.785 L, mg/L", mgml(6)*8*.05/3.785, 6.3, 0.05)
chk("6 drops 8.25 % per gallon, mg/L", mgml(8.25)*6*.05/3.785, 6.5, 0.05)
# jug capacity
cl_g = 3.8*1000*mgml(5)/1000
chk("chlorine in 3.8 L jug of 5 %, g", cl_g, 190, 0)
chk("litres treated at 0.1 mL/L", 3800/.1, 38000, 0); chk("at 0.2 mL/L", 3800/.2, 19000, 0)
chk("family of 4, 12 L/day, litres a year", 12*365, 4380, 0)
chk("mL of bleach a year, clear", 4380*.1, 438, 0); chk("doubled", 4380*.2, 876, 0)
# --- calcium hypochlorite
for pct, lo in ((65, 4.55), (70, 4.9)): chk(f"chlorine in 7 g of {pct} %", 7*pct/100, lo, 0.001)
rng("weak stock 7 g in 7.5 L, mg/L (65 %)", 4.55/7.5*1000, 600, 660); rng("weak stock (70 %)", 4.9/7.5*1000, 600, 660)
rng("weak stock dosed 1:100, mg/L", 4.55/7.5*1000/100, 6.0, 6.6); rng("70 %", 4.9/7.5*1000/100, 6.0, 6.6)
chk("weak stock per 10 L, mL", 10000/100, 100, 0); chk("per 1 L, mL (2 tsp)", 1000/100, 10, 0)
chk("7.5 L of weak stock treats, L", 7.5*100, 750, 0)
rng("strong stock 7 g in 1 L, mg/L", 4550, 4500, 4900); rng("strong 70 %", 4900, 4500, 4900)
rng("strong stock 10 mL per 10 L, mg/L", 4550*10/10000, 4.5, 4.9); rng("70 %", 4900*10/10000, 4.5, 4.9)
chk("1 kg of 65 % at 5 mg/L, litres", 1000*.65*1000/5, 130000, 0)
chk("1 kg at 6.5 mg/L", 1000*.65*1000/6.5, 100000, 0)
# --- container sanitising
chk("5 mL of 5 % per litre, mg/L", mgml(5)*5/1.005, 249, 1); chk("5 mL of 9 %", mgml(9)*5/1.005, 448, 1)
chk("20 mL of 5 % per litre, %", 5*20/1020, 0.098, 0.001)
# --- boiling fuel (same constants as ch 1 section 10.6 and ch 2 section 9.2)
e = 10*4.19*(100-5)/1000  # MJ for 10 L from 5 C
chk("MJ to heat 10 L from 5 C", e, 4.0, 0.03)
for eff, kg in ((.30, 0.9), (.15, 1.8), (.10, 2.7)): chk(f"wood per 10 L at {int(eff*100)} %", e/(15*eff), kg, 0.05)
chk("12 L/day closed stove", 1.2*e/(15*.30), 1.1, 0.05); chk("12 L/day open fire 10 %", 1.2*e/(15*.10), 3.2, 0.05)
chk("year of boiling, stove, kg", 1.2*e/(15*.30)*365, 390, 10); chk("open fire, kg", 1.2*e/(15*.10)*365, 1160, 15)
# boiling point with height (about 1 C per 300 m)
for h, t in ((700, 97.7), (1000, 96.7), (1500, 95.0), (2000, 93.3)): chk(f"boiling point at {h} m", 100-h/300, t, 0.05)
# --- slow sand filter
area = math.pi*(0.57/2)**2
chk("drum surface m2 (0.57 m across)", area, 0.25, 0.006)
chk("flow at 0.1 m/h, L/h", 0.25*0.1*1000, 25, 0); chk("0.2 m/h", 0.25*0.2*1000, 50, 0)
chk("10 L pail at 25 L/h, min", 10/25*60, 24, 0); chk("at 50 L/h, min", 10/50*60, 12, 0)
chk("bed height cm", 10+5+60, 75, 0); chk("with 10 cm water", 85, 85, 0)
chk("sand volume, L", 0.25*0.60*1000, 150, 0); chk("sand mass at 1.6 kg/L, kg", 150*1.6, 240, 0)
chk("day's output at 25 L/h for 24 h", 25*24, 600, 0)
# --- alum jar test, grams
tsp_g = 5.0  # g of alum per level teaspoon, rough
for frac, mg in ((1/16, 31), (1/8, 63), (1/4, 125), (1/2, 250)): chk(f"alum {frac} tsp per 10 L, mg/L", tsp_g*frac/10*1000, mg, 1)
chk("1 L jar test: pinch of 1/8 tsp in 10 jars' worth", 10/1, 10, 0)
# --- three-pot line
chk("three 20 L pots, one batch a day, L/day (leave 5 cm ~ 3 L)", 20-3, 17, 0)
# --- hand-washing water
chk("wash water 4 people", 24*0.75+3, 21, 0); chk("left from 30 L", 30-21, 9, 0)
for per, l in ((.5, 12), (.75, 18), (1.0, 24)): chk(f"24 washes at {per} L", 24*per, l, 0)
chk("tippy-tap 3 L jug at 0.25 L a wash", 3/.25, 12, 0)
chk("two refills cover 24 washes", 24*.25, 6, 0)
# --- toilet arithmetic
chk("4 people urine + faeces L/day (1.5 L per person)", 4*1.5, 6, 0)
chk("cover material, 4 people x 1 solid use x 0.25 L", 4*.25, 1, 0)
chk("bucket half full 10 L, faeces only 4 x 0.3 + 1 cover = L/day", 4*.3+1, 2.2, 0.01)
chk("days to 10 L, faeces only", 10/2.2, 4.5, 0.1); chk("days to 10 L, urine mixed in", 10/(6+1), 1.4, 0.05)
chk("liners a week, changed every 2 days, double", math.ceil(7/2)*2, 8, 0)
chk("liners 12 - 4", 12-4, 8, 0)
# trench: 30 cm wide, 75 cm deep, use to within 30 cm of top
vol = 0.30*(0.75-0.30)*1.0*1000
chk("usable litres per metre of trench", vol, 135, 0)
chk("person-days per metre at 0.3 L faeces + 0.25 L cover (urine soaks away)", vol/(0.3+0.25), 245, 1)
chk("days for 10 people per metre", vol/(0.55)/10, 24.5, 0.1)
# --- ORS spoon ranges (correction C-A03-1)
for salt_g, mmol in ((2.5, 43), (3.0, 51)): chk(f"sodium mmol/L for {salt_g} g salt", salt_g/58.44*1000, mmol, 0.5)
# --- nitrate
chk("45 mg/L nitrate as nitrate-N", 45*14.007/62.005, 10.2, 0.05)
# --- outbreak look-back and recovery
chk("two weeks in days", 14, 14, 0)
# --- additions: alum test solution, worked example, trench for four
for frac, ml in ((1/16, 6), (1/8, 12), (1/4, 25), (1/2, 50)): chk(f"alum test solution mL per 1 L jar for {frac} tsp/10 L", (5*frac/10)/5*1000, ml, 0.6)
chk("example: 20 L cans from a 3.8 L jug at 4 mL", 3800/4, 950, 0); chk("litres", 950*20, 19000, 0)
chk("example: 6 % double dose mg/L", mgml(6)*.2, 12, 0)
chk("trench days per metre, 4 people, arithmetic", 135/(4*.55), 61, 0.5)
chk("winter trench metres, 180 d at 30 d/m", 180/30, 6, 0)
chk("10 people per metre, halved, days", 24.5/2, 12, 0.3)
chk("flush water 4 x 5 L", 4*5, 20, 0); chk("6 flushes x 7 L", 6*7, 42, 2)
chk("30 m in 0.75 m paces", 30/.75, 40, 0)
chk("US quart litres", 0.946, 0.95, 0.005)
print(f"\n{fails} failure(s)")
sys.exit(1 if fails else 0)
