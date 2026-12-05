"""D06 ch01 arithmetic: moisture, drying, storage life. Standard library only."""
import math

def mc_wet(W, D): return (W - D) / W
def water_to_remove(m, mc1, mc2):
    D = m * (1 - mc1); F = D / (1 - mc2); return m - F, F

print("== Moisture content (wet basis)")
print("100 g -> 88 g:", round(100*mc_wet(100, 88), 2), "%")
print("250 g -> 221.5 g:", round(100*mc_wet(250, 221.5), 2), "%")

print("== Water to remove")
for m, a, b in [(1.0,.12,.06),(1.0,.14,.07),(10.0,.10,.05),(1.0,.14,.10),(0.5,.13,.08),(25.0,.15,.10)]:
    w, F = water_to_remove(m, a, b)
    print(f"m={m} kg {a:.0%}->{b:.0%}: final {F*1000:.1f} g, remove {w*1000:.1f} g")

print("== Dry-basis wet-basis check: 12% wet = ", round(0.12/0.88*100,2), "% dry basis")

print("== Mass of desiccant (capacity c g water/g)")
for rem, c in [(63.8,0.2),(63.8,0.1),(30,0.15)]:
    print(f"remove {rem} g, c={c}: {rem/c:.0f} g desiccant")

print("== Harrington rule: multiplier = 2^dMC * 2^(dT/5.6)")
for dm, dt in [(4,0),(0,10),(3,11.2),(2,5.6),(1,0),(5,20),(2,10)]:
    print(f"dMC={dm}, dT={dt}: x{2**dm*2**(dt/5.6):.2f}")

print("== Ellis-Roberts wheat (secondary-source constants, see chapter)")
sets = {"A": (9.04,5.18,0.0351,0.000475), "B": (9.42,5.86,0.0329,0.000478)}
Ki = 2.326; p85 = 1.036; p50 = 0.0
def sigma(s, m, t):
    KE,CW,CH,CQ = sets[s]; return 10**(KE - CW*math.log10(m) - CH*t - CQ*t*t)
print("hand check B 12%, 20C: sigma =", round(sigma("B",12,20),1), "days; 99->85%:", round((Ki-p85)*sigma("B",12,20)),"days")
print("moist  temp  A:99->85 yr / 99->50 yr   B:99->85 / 99->50")
for m in (10,12,14,16):
    for t in (-18,0,5,10,20,30):
        row=[]
        for s in "AB":
            sg=sigma(s,m,t)
            row += [(Ki-p85)*sg/365.25, (Ki-p50)*sg/365.25]
        print(f"{m:>3}% {t:>4}C  {row[0]:6.1f} / {row[1]:6.1f}   {row[2]:6.1f} / {row[3]:6.1f}")
print("one-point drying gain 12->11%: A", round((12/11)**5.18,2), " B", round((12/11)**5.86,2))
print("5C cooler 10->5C: A", round(10**(0.0351*5+0.000475*(100-25)),2), " B", round(10**(0.0329*5+0.000478*(100-25)),2))

print("== Sealed jar: seed re-wetting from air in jar headspace (mass balance sketch)")
# 1 L jar of humid air at 20C, RH 80%: water vapour 17.3 g/m3 saturated -> 0.0173*0.8 g per L
vap = 17.3*0.8/1000
print("1 L air at 20C, 80% RH holds", round(vap,4), "g water; 500 g seed at 6% MC holds", round(500*0.06,1), "g, so headspace moves MC by", round(100*vap/500,4), "points")
print("But 1 litre of opened-jar exchange per day for 30 days is", round(30*vap,3), "g, i.e.", round(100*30*vap/500,3), "points of MC")
