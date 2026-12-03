"""A10 Vol10 Ch2 independent re-run: s1 conversions, s5 fuel/wood, s6.1/6.3 numbers.
Exact definitions used: 1 in=2.54 cm, 1 ft=0.3048 m, 1 yd=0.9144 m, 1 lb=0.45359237 kg,
1 US gal=3.785411784 L, 1 imp gal=4.54609 L, 1 acre=4046.8564224 m2 (international acre, 43560 ft2),
1 mi=1609.344 m, 1 psi=6.894757 kPa, 1 kcal(th)=4.184 kJ. Run: python3 review/calc/a10_ch2_conversion_fuel_recheck.py"""
ft=0.3048; lb=0.45359237; acre=43560*ft*ft; mi=5280*ft; ha=1e4
print("== s1.1 length/area/mass")
print("yd m", 3*ft, "| mile km", mi/1000, "| km in mi", 1000/mi)
print("acres/ha", ha/acre, "| acre m2", acre, "| acre ha", acre/ha)
sec=mi*mi/ha; print("section ha", sec, "acres", mi*mi/acre, "| quarter ha", sec/4, "| township ha", 36*sec)
print("US gal L 3.785411784 | imp gal 4.54609 | US qt", 3.785411784/4)
print("kg->lb", 1/lb, "| oz g", lb/16*1000)
for crop,w in (("wheat",60),("barley",48),("oats",34),("peas",60),("rye",56)):
    print(crop,"bu kg",w*lb, "| 1 bu/ac kg/ha", w*lb/(acre/ha))
for y in (15,20,30): print(y,"bu/ac wheat kg/ha", y*60*lb/(acre/ha))
print("US bu L", 2150.42*0.016387064, "| imp bu L", 8*4.54609)
cord=4*4*8*ft**3; print("cord ft3 128 -> m3", cord, "| 1.2x1.2x2.4 =",1.2*1.2*2.4,"| 4x4x8 ft in m", 4*ft,8*ft)
print("face cord 1/3 cord m3", cord/3)
print("== s1.2 temp/pressure/energy")
print("psi15 kPa", 15*6.894757, "| 14.7 psi kPa", 14.7*6.894757, "| 101.325 kPa psi", 101.325/6.894757)
print("MJ->kcal", 1000/4.184, "| kWh MJ 3.6 | slope 1/30 %", 100/30)
print("R->RSI divisor", 5.678263)
for c in (-40,0,37,71,74,100): print(c,"C ->F", c*9/5+32)
print("== s5.1 fuel")
for mj in (15,16.5,18): print(mj,"MJ/kg ->kWh/kg",mj/3.6)
print("fat 37 MJ/kg vs wood 15-18:",37/18,37/15, "| 8840 kcal/kg->MJ", 8840*4.184/1000)
print("boiling 1 kg from 10C: sensible", 4.186*90,"kJ + latent 2257 =",4.186*90+2257,"kJ")
print("wood 15-18 MJ/kg -> kg per kWh at 100% heat->elec impossible; engine eff 10-20%:")
for eff in (0.10,0.15,0.20): print(eff, "kg dry wood per kWh_e", 3.6/(16.5*eff*0.7))  # 0.7 gasifier cold-gas eff
print("== s5.2 cord heat = mass x MJ/kg (15-18) in GJ")
for n,(a,b) in {"birch":(1000,1200),"tamarack":(900,1100),"pine":(700,850),"spruce":(650,800),"aspen":(650,800),"b.poplar":(600,700)}.items():
    print(n, round(a*15/1000,1), round(b*18/1000,1), "| at 17 MJ/kg", round(a*17/1000,1), round(b*17/1000,1))
print("birch/aspen heat ratio mid", (1100*17)/(725*17), "low-high", 17/14, 20/11)
print("monthly burn sum", 8+14+19+22+17+13+7)
print("Jan1 cumulative burned (Oct-Dec)", 8+14+19, "% -> remaining", 100-41)
print("woodlot 6 cords at 1-2 cords/ha/yr ha", 6/2, 6/1)
print("charcoal 1.5 cord ~5.4 m3 stacked; 800 kg/cord x1.5 =",1.5*800,"kg wood; yield 10-30% ->",120,"-",360,"kg; at ~200-250 kg/m3 bulk ->",120/250,"-",360/200,"m3 (bulk density UNVERIFIED)")
print("== s6.1 metals/thermal")
print("pattern 200 mm +1% =",200*1.01, "| 1.5% of 200",200*1.015)
print("iron 100 mm bar over dT=100K expands mm", 100*12e-6*100)
print("quartz inversion 573 C; Curie iron 770 C (reference value ~770)")
print("== s6.3 beam rules (rectangle b x d)")
def flat_vs_edge(b,d):
    return (d/b), (d/b)**3   # strength ratio S edge/S flat = (b d^2)/(d b^2)=d/b ; stiffness I ratio=(d/b)^2 ... computed below
for b,d,name in ((38,89,"2x4 nominal"),(38,140,"2x6"),(38,184,"2x8"),(38,235,"2x10"),(38,286,"2x12"),(25,150,"1x6 board"),(50,150,"2x6 metric")):
    S_edge=b*d*d/6; S_flat=d*b*b/6; I_edge=b*d**3/12; I_flat=d*b**3/12
    print(f"{name:12s} d/b={d/b:5.2f} strength x{S_edge/S_flat:5.2f} stiffness x{I_edge/I_flat:6.2f}")
print("3:1 section: strength x3, stiffness x9 (claim holds only when d/b=3)")
print("== s6.3 rope")
print("knot loss 20-50% -> retained 50-80%; splice 10-15% -> retained 85-90%")
print("working loads 1/5 and 1/10 of breaking: 1 t breaking ->",1000/5,1000/10,"kgf")
print("density check: 700 kg/cord birch? cord solid 2.0-2.3 m3 -> kg/m3", 1000/2.3, 1200/2.0, "| aspen", 650/2.3, 800/2.0)
print("stacked-volume check: 3.62 m3 cord / solid 2.0-2.3 = solid fraction", 2.0/3.62, 2.3/3.62)
