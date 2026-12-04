"""X3 independent spot checks of headline numbers in the reviewer packets (run 2026-12-04).
Plain arithmetic only; each line re-derives a number quoted in a chapter or packet.
Run: python3 -I review/calc/X3_packet_spotchecks_20261204.py   (prints, writes nothing)"""
import math
fails = 0
def chk(name, got, want, tol):
    global fails
    ok = abs(got - want) <= tol
    fails += (not ok)
    print(("OK   " if ok else "FAIL ") + f"{name}: got {got:.4g}, chapter {want}")

# RP-1 water
chk("well shock, L of 5% bleach per 1000 L at 100 mg/L", 100e-3*1000/50, 2.0, 1e-9)       # 100 g needed / 50 g/L
chk("well shock, L of 5.25% bleach per 1000 L at 100 mg/L", 100/52.5, 1.9, 0.01)
chk("DECISION-002 original 4.8 L in 1000 L gives mg/L", 4.8*50/1000*1000/1.0, 240, 1e-9)
chk("AHS 50 mg/L, mL of 5.25% bleach per 1000 L (B08 Ch2 s11)", 1000*50/52500*1000, 952, 1)
v = 1e-4*0.02/0.30                                   # m/s, clean sand, natural gradient
chk("A06 Ch6 sand seepage m/day", v*86400, 0.58, 0.01)
chk("A06 Ch6 sand 30 m travel days", 30/(v*86400), 52, 1)
chk("A06 Ch6 sand pumped gradient 30 m days", 30/(1e-4*0.10/0.30*86400), 10, 0.5)
chk("A06 Ch6 gravel 100 m days", 100/(1e-2*0.02/0.30*86400), 1.7, 0.05)
# RP-2 first aid, doses
chk("A03 Ch4B 4 g of 50% Mg sulfate, mL", 4000/500, 8, 1e-9)
chk("A03 Ch4B diluted to 20 mL, mg/mL", 4000/20, 200, 1e-9)
chk("A03 Ch5 lidocaine 70 kg 4.5 mg/kg cartridges (36 mg each)", 4.5*70/36, 8.75, 0.01)
chk("A03 Ch5 amoxicillin cap weight kg (500 mg x3 / 40)", 500*3/40, 37.5, 1e-9)
chk("A03 Ch5 ibuprofen 400 mg q6h daily total", 400*4, 1600, 0)
chk("A03 Ch5 acetaminophen 1000 mg q6h daily total", 1000*4, 4000, 0)
for rate, T, L in [(100,1.2,35.8),(110,1.0909,29.6),(120,1.0,24.8)]:
    chk(f"A01 Ch4B pendulum {rate}/min length cm", 9.81*(120/rate)**2/(4*math.pi**2)*100, L, 0.1)
# RP-3 chimney and CO
dP = 9.81*4.5*(93800/287.05)*(1/240.15-1/393.15)
chk("A06 Ch2B draft, 4.5 m, -33 C outside, 120 C gas, Pa", dP, 23.4, 0.1)
chk("A06 Ch3B 36 in in cm", 36*2.54, 91.4, 0.05)
chk("A06 Ch2B 2 in in mm (chapter rounds 50.8 to 51)", 2*25.4, 51, 0.25)
# RP-4: the structural numbers are re-run by the chapters' own scripts (see packet); no independent line here
# RP-6 electrical
chk("A05 Ch3 600 W at 12 V amps", 600/12, 50, 0)
chk("A05 Ch3 1500 W 120 V element ohm", 120**2/1500, 9.6, 0.01)
chk("A05 Ch3 element power at 12 V W", 12**2/9.6, 15, 0.01)
print("X3 spot checks: FAILS:", fails)
