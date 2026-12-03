"""A09 Vol09 Ch1 Part 11 salt brine calculations. Run: python3 a09_salt_brine_calc.py
Data: NaCl-solution density at 20 C (brineconsulting.com table, fetched 2026-12-03);
solubility wt% at 100 C = 28.05 (Wikipedia NaCl data page, fetched 2026-12-03);
eutectic -21.12 C at 23.31 wt% (Wikipedia NaCl, fetched 2026-12-03).
ASSUMED items are marked. Pure NaCl; Mg, Ca, sulphate impurities ignored."""
import bisect
D={0:0.998,0.5:1.001,1:1.005,2:1.012,3:1.019,4:1.026,5:1.034,6:1.041,7:1.048,8:1.056,9:1.063,
   10:1.070,12:1.085,14:1.100,16:1.116,18:1.131,20:1.147,22:1.163,24:1.180,26:1.197}
xs=sorted(D)
def dens(c):
    i=bisect.bisect_left(xs,c)
    if xs[i]==c: return D[c]
    a,b=xs[i-1],xs[i]; return D[a]+(D[b]-D[a])*(c-a)/(b-a)
def strength_from_density(r):
    ys=[D[x] for x in xs]
    for j in range(1,len(xs)):
        if ys[j]>=r: return xs[j-1]+(xs[j]-xs[j-1])*(r-ys[j-1])/(ys[j]-ys[j-1])
print("== 1. Egg float thresholds (egg density 1.055-1.104 fresh, 23 bird species, sciencing.com citing a 1982 study; chicken value UNVERIFIED)")
for e in (1.055,1.08,1.104,1.03):
    print(f"egg {e:.3f} g/cm3 floats when brine >= {strength_from_density(e):.1f} % NaCl")
print("\n== 2. Make test brine: X g salt in (100-X) g water; check mass fraction")
for X in (5,10,15,20,26): print(X,100-X, f"density {dens(X):.3f}")
print("21%% check of old '26 g in 100 g water': %.1f %%"%(26/126*100))
print("\n== 3. Home hydrometer (flat-bottom float), depth h = m/(rho*A)")
m=0.050; d=0.020; import math; A=math.pi*d*d/4
print(f"m={m} kg, d={d*1000:.0f} mm, A={A*1e4:.3f} cm2")
for c in (0,5,10,15,20,26):
    h=m/(dens(c)*1000*A); print(f"{c:2d} % rho {dens(c):.3f} depth {h*1000:.1f} mm")
print("\n== 4. Theoretical water per kg salt = (100-X)/X, and realistic recovery")
S100=0.2805/(1-0.2805)  # kg salt per kg water at 100 C saturation
print(f"hot saturation: {S100:.4f} kg salt per kg water")
for X in (3,5,10,15,20,26):
    wps=(100-X)/X
    print(f"X={X:2d} %: water per kg salt (100 % recovery) {wps:.2f} kg")
print("\n== 5. Stopping point: per 100 kg brine X %, water evaporated for first crystals and for 75 % recovery")
for X in (10,15,20,26):
    S=X; W=100-X
    Wcryst=S/S100; ev1=W-Wcryst
    ev1f=ev1/W
    Wr=0.25*S/S100; ev75=W-Wr; rec=0.75*S
    print(f"X={X:2d}: crystals begin after {ev1:.1f} kg evaporated ({100*ev1f:.1f} % of water); 75 % recovery ({rec:.2f} kg salt) needs {ev75:.1f} kg evaporated = {100*ev75/W:.1f} % of water = {ev75/rec:.2f} kg water per kg salt")
print("two-thirds of water gone for 10 %% brine: remaining water %.1f kg dissolves %.2f kg > 10 kg salt -> no crystals"%(30,30*S100))
print("\n== 6. Fuel per kg salt (wood Hu=14.312 MJ/kg at 20 % moisture, A01 Ch3)")
L=2.257; cp=4.186; Hu=14.312
def wood_per_kg_salt(X,eta,rec=0.75,Tin=5,Tb=105):
    S=X; W=100-X; Wr=(1-rec)*S/S100; ev=W-Wr; salt=rec*S
    Q=ev*L + (100)*cp*(Tb-Tin)/1000   # MJ per 100 kg brine; 100 kg treated as water (cp upper estimate ASSUMED)
    return Q/(eta*Hu)/salt, ev/salt
print("X  eta  wood/kg salt  water/kg salt")
for X in (5,10,15,20,26):
    for eta in (0.10,0.15,0.20,0.35):
        w,ws=wood_per_kg_salt(X,eta); print(f"{X:2d} {eta:.2f} {w:6.2f} {ws:6.2f}")
print("\n== 7. Freeze-out mass balance: ice fraction = 1 - c0/c1 (pure ice, no entrained brine)")
for c0,c1 in ((3.5,10),(5,10),(10,15),(10,20),(5,23.3)):
    print(f"{c0} -> {c1} %: remove {100*(1-c0/c1):.0f} % of the mass as ice")
print("\n== 8. Example B (200 people x 10 kg = 2000 kg salt) from 10 % brine, 75 % recovery")
salt=2000; rec=0.75
Sdis=salt/rec; brine=Sdis/0.10
print(f"salt in brine {Sdis:.0f} kg; brine {brine:.0f} kg = {brine/dens(10):.0f} L ({brine/dens(10)/1000:.1f} m3)")
for eta in (0.10,0.15,0.20,0.35):
    w,ws=wood_per_kg_salt(10,eta); print(f"eta {eta}: wood {w*salt/1000:.1f} t; water evap {ws*salt/1000:.1f} t")
print("Original Ex B at 100 %% recovery: brine %.0f kg = %.1f m3; water evap 18,000 kg"%(salt/0.10,salt/0.10/dens(10)/1000))
print("Pre-concentrate 3.5 -> 10 % by freezing then boil: see section 7")
