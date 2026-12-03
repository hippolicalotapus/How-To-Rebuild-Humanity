"""A04 charcoal-making checks (earth mound). Run: python3 review/calc/a04_charcoal_checks.py
SOURCED (consulted 2026-12-03): FAO Forestry Paper 63 'Simple technologies for charcoal making' ch.6 (fao.org/4/x5328e/x5328e07.htm):
 typical mound 4 m base dia, 1-1.5 m high, 6-10 base inlets, 10-20 cm earth cover, 1 t charcoal per 4 t air-dry wood (good) to 6 t (common),
 stages: 100-120 C dehydration, exothermic from 270 C reaching 500-700 C, 100 L water on hand at opening, Swedish kiln charcoal bulk 130-160 kg/m3 (conifer).
 Charcoal HHV/heating value 27.5 (eucalyptus brick kiln, PMC10979137), 29.98 earth mound & 32.76 improved kiln (academia.edu paper), 30.8 (Rwanda study) MJ/kg - secondary, basis not stated.
 Air-dry wood 15.5 MJ/kg gross (FAO T0269E, as in A04 stage02). Original Vol04 Ch2 Part 1.2: aspen cord 3.6 m3 = 900-1000 kg.
 Latent heat water 2.257 MJ/kg, cp water 4.186 kJ/kgK (standard values, not re-fetched).
ASSUMPTIONS (unverified): stacked density aspen 250 kg/m3 (from cord figure), birch 350; pile = inner spherical cap; wet-basis moisture 15 % air-dry vs 40 % green;
 carbon 50 % dry wood, 80 % charcoal; retort yield = mound yield (not sourced)."""
import math
fails=0
def chk(n,g,w,t):
    global fails
    ok=abs(g-w)<=t
    print(("PASS " if ok else "FAIL ")+f"{n}: got {g:.5g}, want {w:.5g} +/- {t}")
    if not ok: fails+=1
def cap(a,h): return math.pi*h*(3*a*a+h*h)/6
# 1 geometry
chk("external cap volume 4 m dia, 1.2 m high, m3",cap(2.0,1.2),8.4445,0.001)
chk("inner wood pile (cover 0.15 m: a 1.85, h 1.05), m3",cap(1.85,1.05),6.2511,0.001)
V=cap(1.85,1.05)
print("  mound stacked volume 6.25 m3")
rho={"aspen":250,"birch":350}
for sp,r in rho.items():
    m=V*r
    print(f"  {sp}: wood {m:.0f} kg; charcoal 1:6 {m/6:.0f} kg, 1:4 {m/4:.0f} kg")
chk("aspen wood mass kg",V*250,1562.8,0.2)
chk("aspen charcoal at 1:6 kg",V*250/6,260.5,0.1)
chk("aspen charcoal at 1:4 kg",V*250/4,390.7,0.1)
chk("birch wood mass kg",V*350,2188.0,0.5)
chk("birch charcoal 1:6 kg",V*350/6,364.7,0.1)
chk("birch charcoal 1:4 kg",V*350/4,547.0,0.1)
# cord check of original
chk("original aspen cord kg/stacked m3 (900-1000 kg over 3.62 m3), low",900/3.62,248.6,0.1)
chk("original aspen cord kg/stacked m3, high",1000/3.62,276.2,0.1)
# original 10-20 % vs FAO 16.7-25 %
chk("1:6 as percent",100/6,16.667,0.001); chk("1:4 as percent",100/4,25.0,1e-9)
# Casamance 120 kg per stere implies
for w in (480,600,720): print(f"  120 kg charcoal per stere with {w} kg wood/stere -> {120/w*100:.1f} %")
chk("wood per stere for 1:4 at 120 kg",120*4,480,1e-9)
chk("wood per stere for 1:6 at 120 kg",120*6,720,1e-9)
# 2 vents
C=math.pi*4.0
chk("circumference of 4 m base m",C,12.566,0.001)
chk("vent spacing 10 inlets m",C/10,1.2566,0.001)
chk("vent spacing 6 inlets m",C/6,2.0944,0.001)
# 3 energy retained
def eret(y,lhvc,lhvw=15.5): return y*lhvc/lhvw
chk("energy retained 1:4, 30 MJ/kg",eret(0.25,30),0.4839,0.001)
chk("energy retained 1:6, 27.5 MJ/kg",eret(1/6,27.5),0.2957,0.001)
# 4 moisture penalty
q=0.085*4.186+2.257
chk("MJ per kg water from 15 C to steam",q,2.6128,0.001)
extra_water=400-150
chk("extra water per 1000 kg wet vs air-dry kg",extra_water,250,1e-9)
chk("extra heat MJ",extra_water*q,653.2,0.2)
chk("equivalent kg air-dry wood burnt",extra_water*q/15.5,42.14,0.05)
dry_g=1000*(1-0.40); dry_a=1000*(1-0.15)
chk("dry matter green kg",dry_g,600,1e-9)
y_dry=0.20/0.85
chk("charcoal from 1000 kg air-dry at 20 %",200,200,1e-9)
chk("charcoal from 1000 kg green at same dry-basis yield",dry_g*y_dry,141.2,0.1)
chk("loss versus air-dry percent",(1-dry_g*y_dry/200)*100,29.4,0.1)
# 5 carbon retention
chk("carbon retained at 20 % yield",0.20*0.80/(0.85*0.50),0.3765,0.001)
# 6 planning: bloom targets, 4-7 kg charcoal per kg bloom (stage03), wood x4..x6
print("  bloom planning (charcoal 4-7 kg/kg, wood 4-6 x charcoal):")
for M in (2,5,8,10):
    cmin,cmax=4*M,7*M; print(f"   bloom {M} kg: charcoal {cmin}-{cmax}; wood {cmin*4}-{cmax*6}; aspen mounds at 1563 kg: {cmin*4/1563:.2f}-{cmax*6/1563:.2f}")
chk("8 kg bloom wood min kg",4*8*4,128,1e-9); chk("8 kg bloom wood max kg",7*8*6,336,1e-9)
chk("8 kg bloom mound fraction max",336/(V*250),0.215,0.001)
# forging day
chk("forging 8 h at 1-3 kg/h charcoal low",8*1,8,1e-9); chk("forging 8 h high",8*3,24,1e-9)
chk("wood for 24 kg charcoal at 1:6",24*6,144,1e-9)
# 7 storage
chk("bulk volume 100 kg at 160 kg/m3",100/160,0.625,1e-9); chk("bulk volume 100 kg at 130 kg/m3",100/130,0.7692,0.001)
# 8 drum retort (UNVERIFIED yield)
chk("200 L drum wood at 250 kg/m3 kg",0.2*250,50,1e-9)
chk("drum charcoal 1:6 kg",50/6,8.33,0.01); chk("drum charcoal 1:4 kg",50/4,12.5,1e-9)
# 9 small mound (8.2): external a=1.25,h=0.8 ; inner cover 0.10 -> a=1.15,h=0.70
chk("small mound external m3",cap(1.25,0.8),2.2316,0.001)
chk("small mound inner m3",cap(1.15,0.70),1.6338,0.001)
chk("small mound wood kg at 250",cap(1.15,0.70)*250,408.4,0.2)
chk("small mound charcoal low 1:6 kg",cap(1.15,0.70)*250/6,68.07,0.01)
chk("small mound charcoal high 1:4 kg",cap(1.15,0.70)*250/4,102.11,0.01)
chk("first bloom attempt 120 kg charcoal wood x6",120*6,720,1e-9)
chk("260 kg bulk at 160",260/160,1.625,1e-9); chk("260 kg bulk at 130",260/130,2.0,1e-9)
print("FAILS",fails)
raise SystemExit(1 if fails else 0)
