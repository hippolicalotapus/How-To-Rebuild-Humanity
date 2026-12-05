"""D05 Ch1 calculations: ISO 286 tolerance unit and IT grades, shaft/hole limits, thermal growth, shrink-fit heating,
screw/vernier least counts, cosine and Abbe errors, stack-up, pitch by thread counting, change-gear ratios.
Run from repo root: python3 review/calc/D05_fits_calc.py > review/calc/D05_fits_calc.out.txt"""
import math
from fractions import Fraction
RANGES=[(1,3),(3,6),(6,10),(10,18),(18,30),(30,50),(50,80),(80,120),(120,180),(180,250),(250,315),(315,400),(400,500)]
def Dg(r): return math.sqrt(r[0]*r[1])
def unit_i(D): return 0.45*D**(1/3)+0.001*D          # micrometres, D in mm
def IT(D,k): return k*unit_i(D)
print("T1 ISO 286 tolerance unit i and IT6/IT7/IT8 (um); D = geometric mean of range; k = 10, 16, 25")
print("  range mm      D      i     IT6    IT7    IT8")
for r in RANGES:
    D=Dg(r); i=unit_i(D)
    print(f"  {r[0]:>3}-{r[1]:<3}   {D:7.3f} {i:6.3f} {IT(D,10):6.1f} {IT(D,16):6.1f} {IT(D,25):6.1f}")
# NOTE: ISO tables round these to the standard series (e.g. 18-30: 13, 21, 33). Computed values are within 1 um of that.
def fund_dev(letter,D):
    return {"h":0.0,"g":-2.5*D**0.34,"f":-5.5*D**0.41,"e":-11*D**0.41,"d":-16*D**0.44}[letter]
def fit(nominal,rng,hole_k,shaft_letter,shaft_k):
    D=Dg(rng); Th=round(IT(D,hole_k)); Ts=round(IT(D,shaft_k)); es=round(fund_dev(shaft_letter,D)); ei=es-Ts
    hmin,hmax=nominal,nominal+Th/1000; smax,smin=nominal+es/1000,nominal+ei/1000
    return Th,Ts,es,ei,hmin,hmax,smax,smin,hmin-smax,hmax-smin
print("T2 Hole-basis fits at 25 mm (range 18-30):")
for name,L,kh,ks in (("H7/g6","g",16,10),("H7/f6","f",16,10),("H7/h6","h",16,10)):
    Th,Ts,es,ei,hmin,hmax,smax,smin,cmin,cmax=fit(25.0,(18,30),kh,L,ks)
    print(f"  {name}: hole 25.000..{hmax:.3f}  shaft {smax:.3f}..{smin:.3f}  (es={es}, ei={ei} um)  clearance min {cmin*1000:.0f} max {cmax*1000:.0f} um")
# T3 thermal growth
alpha={"steel":11.7e-6,"cast iron":10.5e-6,"brass":19e-6,"aluminium":23e-6}   # per K (see sources; cast iron, brass approximate)
print("T3 Thermal growth dL = alpha*L*dT")
for m,a in alpha.items(): print(f"  {m:10s} alpha={a*1e6:5.1f}e-6/K: 100 mm part, +5 K -> {a*100*5*1000:6.2f} um ; 25 mm, +100 K -> {a*25*100*1000:7.1f} um")
d=25.0; interf=0.025; assy=0.020
dT=(interf+assy)/(alpha['steel']*d)
print(f"  Shrink-fit: bore {d} mm steel, interference {interf*1000:.0f} um, assembly clearance {assy*1000:.0f} um -> heat bore by {dT:.1f} K (from 20 C to {20+dT:.0f} C)")
# T4 least counts
print("T4 Least counts")
for p,n in ((0.5,50),(1.0,100),(0.5,25)): print(f"  screw pitch {p} mm, {n} thimble divisions -> {p/n*1000:.0f} um; arc spacing on 13 mm diameter thimble {math.pi*13/n:.3f} mm")
for main,n in ((1.0,20),(1.0,50),(1.0,10)): print(f"  vernier main div {main} mm, {n} divisions spanning {n-1} main divisions -> least count {main/n:.3f} mm")
# T5 cosine and Abbe
print("T5 Misalignment errors")
for L,th in ((100,0.5),(100,1),(100,2)): print(f"  cosine: L={L} mm, tilt {th} deg -> reads long by {L*(1-math.cos(math.radians(th)))*1000:.1f} um")
for a,ph in ((50,0.01),(50,0.05),(10,0.05)): print(f"  Abbe: offset {a} mm, angular error {ph} deg -> {a*math.tan(math.radians(ph))*1000:.1f} um")
# T6 stack-up
T=[0.05]*4
print(f"T6 Stack-up of 4 parts each +-0.05 mm: worst case +-{sum(T):.3f}; RSS +-{math.sqrt(sum(t*t for t in T)):.3f}")
# T7 pitch by counting
for N,Lm,eL in ((20,10.0,0.05),(40,20.0,0.05)): print(f"T7 pitch by counting {N} threads over {Lm} mm (+-{eL}): pitch {Lm/N:.4f} +- {eL/N:.4f} mm")
# T8 change gears
ratio=Fraction(5,4)/3
print(f"T8 leadscrew 3 mm, cut 1.25 mm: ratio driver/driven = {ratio} = {float(ratio):.5f}; 20/48 = {20/48:.5f}")
r2=Fraction(127,100)/3
print(f"   20 TPI = {25.4/20:.3f} mm; ratio {r2} = {float(r2):.6f}; 127/100 x 20/60 = {127*20/(100*60):.6f}; check pitch {3*127*20/(100*60):.4f} mm")
# T9 flatness by 3 plates is qualitative; sag of a straightedge: self-weight deflection, simply supported at Bessel points irrelevant here
# T10 straightedge sag: steel bar b x h x L simply supported at ends, UDL: d=5wL^4/(384 E I)
E=200e9; b,h,L=0.030,0.040,1.0; I=b*h**3/12; w=7850*9.81*b*h
print(f"T10 steel straightedge {b*1000:.0f}x{h*1000:.0f}x{L*1000:.0f} mm on end supports: sag {5*w*L**4/(384*E*I)*1e6:.1f} um (E=200 GPa, rho=7850)")
# ---- additions for manuscript ch 3 ----
print("T11 Gauge pin sizes for 25 H7 / g6 (go, no-go)")
Th,Ts,es,ei,hmin,hmax,smax,smin,cmin,cmax=fit(25.0,(18,30),16,"g",10)
print(f"  hole go plug {hmin:.3f}, no-go plug {hmax:.3f}; shaft go gap {smax:.3f}, no-go gap {smin:.3f}")
print("T12 Fits at other sizes, H7/g6 and H7/f6 and H8/f7(k=25 hole, 16 shaft)")
for nom,rng in ((10.0,(6,10)),(50.0,(30,50)),(100.0,(80,120))):
    for nm,L,kh,ks in (("H7/g6","g",16,10),("H7/f6","f",16,10),("H8/f7","f",25,16)):
        Th,Ts,es,ei,hmin,hmax,smax,smin,cmin,cmax=fit(nom,rng,kh,L,ks)
        print(f"  {nom:5.0f} mm {nm}: hole {hmin:.3f}..{hmax:.3f} shaft {smin:.3f}..{smax:.3f} clearance {cmin*1000:.0f}..{cmax*1000:.0f} um")
print("T13 Wear allowance: bearing journal 50 mm, H8/f7, bush wears 0.1 mm clearance gain -> ratio to initial max clearance")
Th,Ts,es,ei,hmin,hmax,smax,smin,cmin,cmax=fit(50.0,(30,50),25,"f",16)
print(f"  initial clearance {cmin*1000:.0f}..{cmax*1000:.0f} um; at +100 um worn max = {cmax*1000+100:.0f} um")
print("T14 Taper measurement: 1:20 taper over 100 mm length changes diameter by", 100/20, "mm; Morse-type taper angle half =", round(math.degrees(math.atan(1/40)),3),"deg")
print("T15 Sine bar: height = L sin(theta); 100 mm bar, 5 deg:", round(100*math.sin(math.radians(5)),3),"mm; error per 0.01 mm height:", round(math.degrees(math.asin(0.01/100))*3600,1),"arc-seconds")
print("T16 Temperature soak: steel 25 mm bar at 20 C vs 35 C measured with a steel micrometer both at 35 C: no error; mic 20 C, part 35 C:", round(11.7e-6*25*15*1000,2),"um")
print("T17 Hand-cut vernier: 20 divisions in 19 mm; each vernier division =", 19/20, "mm; least count", 1-19/20)
print("T18 Lead-screw micrometer: 1 mm pitch, thimble 13 mm dia circumference", round(math.pi*13,2),"mm; 100 divisions -> spacing", round(math.pi*13/100,3),"mm")
