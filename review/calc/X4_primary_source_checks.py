"""X4 checks: arithmetic behind items verified against primary sources (2026-12-04 run)."""
import math
# 1. Bleach for 100 mg/L: 5% bleach = 50 g/L available chlorine
for pct in (5.0, 5.25, 8.25):
    gpl = pct*10
    print(f"{pct}% bleach: {100/gpl*1000/1000:.2f} L per 1000 L for 100 mg/L; {200/gpl:.2f} L for 200 mg/L")
c = 4.8*50/1000*1000  # mg/L if 4.8 L of 5% per 1000 L
print("4.8 L of 5% per 1000 L ->", c, "mg/L (not 100)")
print("4.8 L of 5% gives 100 mg/L in", 4.8*50*1000/100/1000*1000/1000, "m3 ->", 4.8*50e3/100, "L")
# 2. dew point: Magnus (a=17.625,b=243.04) vs T-(100-RH)/5
def td(T,RH,a=17.625,b=243.04):
    g=math.log(RH/100)+a*T/(b+T); return b*g/(a-g)
for T in (0,10,20,30):
    for RH in (100,80,60,50,40,30):
        ap=T-(100-RH)/5; ex=td(T,RH)
        print(f"T={T:2d} RH={RH:3d} exact={ex:6.2f} approx={ap:6.2f} err={ap-ex:+.2f}")
# 3. Sealed refuge CO2: 4 sleepers, 0.0052 L/s each, 5000 ppm limit, outdoor 420 ppm, V=28.8 m3
for out in (400,420):
    Q=4*0.0052/((5000-out)*1e-6)  # L/s
    print(f"outdoor {out}: Q={Q:.2f} L/s, ACH={Q*3.6/28.8:.3f}")
# 4. Bloomery (Wareham 2012 smelts 50,51,52)
for ore,ch,bl in ((43.9,48,12.3),(31.8,49,11.1),(24,50,7.1)):
    print(f"bloom/ore={bl/ore*100:.1f}%  charcoal/bloom={ch/bl:.2f}")
# 5. Tourniquet: 2-3 in in cm
print(2*2.54, 3*2.54)
# 6. Altitude: 5000 ft, 6500 ft in m
print(5000*0.3048, 6500*0.3048)
