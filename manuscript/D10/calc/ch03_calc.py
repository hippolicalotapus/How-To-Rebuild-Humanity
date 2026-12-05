# D10 ch03 calculations: temperature and heat measurement. Run: python3 ch03_calc.py
# Every constant is from the author's recall unless the chapter says otherwise: [UNVERIFIED].
import math

# --- 1. Pressure with altitude (ISA troposphere form) and boiling point -----------------
def p_alt(h):             # Pa, standard atmosphere, h in m
    return 101325.0*(1-2.25577e-5*h)**5.25588
# Antoine (water, 1-100 C, mmHg, log10): A=8.07131 B=1730.63 C=233.426
def p_sat_mmHg(t): return 10**(8.07131-1730.63/(233.426+t))
def t_boil(p_pa):
    pm = p_pa/133.322368
    return 1730.63/(8.07131-math.log10(pm))-233.426
print("Section 1: boiling point of water against altitude (ISA pressure, Antoine inversion)")
print(" check: Antoine at 101325 Pa ->", round(t_boil(101325),2), "C (should be about 100)")
print(" h (m)   p (hPa)   Tboil (C)   rule 100-h/300 (C)   diff")
for h in (0,300,600,668,750,855,900,1000,1045,1500,2000):
    p=p_alt(h); T=t_boil(p); r=100-h/300
    print(f" {h:5d}  {p/100:8.1f}  {T:9.2f}  {r:12.2f}  {T-r:9.2f}")
# sensitivity to weather
for p in (900e2,920e2,940e2):
    print(f" weather: p={p/100:.0f} hPa -> boil {t_boil(p):.2f} C")
dTdp=(t_boil(93000)-t_boil(91000))/20
print(f" slope near 920 hPa: {dTdp:.4f} C per hPa; a 20 hPa weather swing = {20*dTdp:.2f} C")
# ice point depends little on pressure: ~ -0.0075 C per atm... (UNVERIFIED) ; use 0.0098 C/ MPa? skip: state negligible
print(" ice point: pressure effect about -0.0075 C per 1000 hPa (UNVERIFIED value) -> negligible at the bench")

# --- 2. Two-point calibration ---------------------------------------------------------
print("\nSection 2: two-point calibration of a home scale")
x0,x100=12.0,187.0   # mm marks on stem at ice and at boiling
Tb=t_boil(p_alt(750))
print(f" boiling point at 750 m = {Tb:.2f} C")
print(f" marks at ice {x0} mm and at boiling {x100} mm -> {(x100-x0)/Tb:.4f} mm per C")
print(f" the true 100 C mark would sit {(x100-x0)/Tb*100+x0:.1f} mm; marking 187 mm as 100 C instead puts the top of the scale {100-Tb:.2f} C wrong")
# uncorrected assumption: treat the boiling mark as 100 C
x=x0+(x100-x0)*0.5
print(f" mid-scale (x={x:.1f} mm): true T = {(x-x0)*Tb/(x100-x0):.2f} C; if boiling mark taken as 100 C reads {(x-x0)*100/(x100-x0):.2f} C (error {(x-x0)*100/(x100-x0)-(x-x0)*Tb/(x100-x0):+.2f} C)")

# --- 3. Liquid-in-glass thermometer design --------------------------------------------
print("\nSection 3: design of a liquid-in-glass thermometer")
beta=0.00109   # apparent expansion of ethanol in glass per K (volume expansion ~1.1e-3) [UNVERIFIED]
gam=0.00002    # glass volume expansion per K, soda glass ~2.5e-5 -> subtract [UNVERIFIED]
beta_app=beta-gam
print(f" apparent expansion coefficient used {beta_app:.5f} /K")
for Vb_mL,d_mm in ((2.0,0.5),(2.0,1.0),(5.0,1.0),(1.0,0.3)):
    A=math.pi*(d_mm/2)**2          # mm2
    Vb=Vb_mL*1000.0                # mm3
    per=Vb*beta_app/A              # mm per K
    print(f" bulb {Vb_mL} mL, bore {d_mm} mm: column moves {per:.1f} mm per C -> 0..100 C needs a stem of {per*100:.0f} mm")
# stem for 0-100 within 250 mm
Vb=2000.0; L=200.0; need=Vb*beta_app*100/L
dd=2*math.sqrt(need/math.pi)
print(f" 2 mL bulb, 200 mm graduated range for 100 C: bore area {need:.2f} mm2 -> bore diameter {dd:.2f} mm")
# reading error: 0.5 mm reading uncertainty
per=200/100
print(f" with 2.0 mm/C, a 0.5 mm reading uncertainty = {0.5/per:.2f} C")
# emergent stem correction
n,t_stem,T=40.0,20.0,70.0
alpha=0.001
print(f" emergent stem: {n:.0f} C of column outside bath, stem at {t_stem} C, bath {T} C: correction {alpha*n*(T-t_stem):+.2f} C (alpha_app {alpha}/K) [UNVERIFIED alpha]")
# time constant of bulb
print(" bulb time constant: thin glass bulb in stirred water about 10-30 s (UNVERIFIED); wait 5 time constants")
for tau in (10,30): print(f"  tau {tau} s: 5 tau = {5*tau} s -> residual error after 5 tau = {100*math.exp(-5):.2f} % of the step")

# --- 4. Bimetal strip -----------------------------------------------------------------
print("\nSection 4: bimetal strip (steel/brass), deflection of free end")
a_brass,a_steel=19e-6,12e-6   # per K [UNVERIFIED]
for L,t,dT in ((100.0,1.0,50.0),(150.0,0.8,50.0),(100.0,1.0,1.0)):
    # Timoshenko simplified, equal thickness layers, equal modulus approx: curvature k = 1.5*(a1-a2)dT/t_total ; deflection = k L^2/2
    k=1.5*(a_brass-a_steel)*dT/t
    dflect=k*L*L/2
    print(f" L {L} mm, total t {t} mm, dT {dT} C: free-end deflection {dflect:.2f} mm ({dflect/dT:.3f} mm per C)")

# --- 5. Constant-volume air thermometer -----------------------------------------------
print("\nSection 5: constant-volume gas (air) thermometer, p proportional to absolute T")
p0=920.0  # hPa at ice point reading (bulb pressure, absolute) example
T0=273.15
for T in (0,20,50,100):
    p=p0*(T+T0)/T0
    print(f" bulb at {T:3d} C: absolute pressure {p:7.1f} hPa; gauge change vs ice {p-p0:+7.1f} hPa = {(p-p0)*10.19716/1:.0f} mm water [1 hPa=10.197 mm water]")
print(f" sensitivity: {p0/T0:.3f} hPa per C = {p0/T0*10.19716:.1f} mm of water per C")
print(" mercury or water gauge: water gauge 34 mm per 3.37 hPa; use coloured water or oil; no mercury (hazard)")
f=0.05; Troom=20.0; Tbath=100.0
ratio=((1-f)*(Tbath+T0)+f*(Troom+T0))/(T0)
Tapp=ratio*T0-T0
print(f" dead space: {f*100:.0f} percent of the gas in a tube at {Troom} C makes a bath at {Tbath} C read about {Tapp:.1f} C (simple model, illustrative)")

# --- 6. Calorimetry --------------------------------------------------------------------
print("\nSection 6: calorimetry")
cw=4.18  # J/(g K) water, near 20 C [UNVERIFIED value 4.18; read as 4.1819 at 20 C in many tables]
Lf=334.0 # J/g ice fusion [UNVERIFIED]
Lv=2257.0 # J/g vapourisation at 100 C [UNVERIFIED]
print(f" c_water {cw} J/g/K, L_fus {Lf} J/g, L_vap {Lv} J/g (not read from a source)")
# Example A: mixing, find specific heat of an iron/steel sample
mm_,Tm=250.0,98.0     # g metal at boil-ish 98
mw,Tw=300.0,18.0      # g water
mc=60.0               # water-equivalent of calorimeter (g)  find by experiment
Tf=23.6               # final
c_metal=(mw+mc)*cw*(Tf-Tw)/(mm_*(Tm-Tf))
print(f" A. metal {mm_} g at {Tm} C into {mw} g water at {Tw} C (water equivalent of vessel {mc} g), final {Tf} C -> c = {c_metal:.3f} J/g/K")
print(f"    sensitivity: final temperature error 0.2 C changes c by {((mw+mc)*cw*(0.2)/(mm_*(Tm-Tf))):.3f} J/g/K ({100*0.2/(Tf-Tw):.1f} % of the rise)")
# Example B: water equivalent of calorimeter from mixing hot and cold water
mh,Th=200.0,60.0; mc_,Tc=200.0,16.0; Tf2=36.8
W=(mh*(Th-Tf2)-mc_*(Tf2-Tc))/(Tf2-Tc)
print(f" B. water equivalent of vessel: {mh} g at {Th} C into {mc_} g at {Tc} C in the vessel, final {Tf2} C -> W = {W:.1f} g")
# Example C: latent heat of fusion by ice in warm water
mw,Tw,mi,Tf3=400.0,40.0,100.0,17.0
Wv=20.0
L=((mw+Wv)*cw*(Tw-Tf3)-mi*cw*(Tf3-0))/mi
print(f" C. ice: {mi} g at 0 C into {mw} g water at {Tw} C (W={Wv} g), final {Tf3} C -> L_fus = {L:.0f} J/g")
# Example D: steam
ms=10.0
print(f" D. condensing {ms} g steam releases {ms*Lv:.0f} J, plus cooling to 60 C {ms*cw*40:.0f} J; compare 10 g of 100 C water cooled to 60 C: {ms*cw*40:.0f} J; steam burns carry {Lv/(cw*40):.1f} times the cooling heat")
# Newton cooling correction
print(" E. cooling correction: record T every 30 s for 3 min before and 5 min after mixing; extrapolate lines back to the mixing instant")
T_amb=20.0; k=0.002 # per s [illustrative]
dt=30
print(f"    illustrative: vessel at 40 C, room 20 C, k=0.002 /s: loss in 60 s = {(40-T_amb)*(1-math.exp(-k*60)):.2f} C")
# Example F: heat to bring water to boil at altitude
mw=1000.0
Tb750=t_boil(p_alt(750))
Q=mw*cw*(Tb750-10)
print(f" F. 1 kg water from 10 C to boil at 750 m ({Tb750:.1f} C): {Q/1000:.0f} kJ; boiling off 100 g more takes {100*Lv/1000:.0f} kJ")
print(f"    wood at 15 MJ/kg and 10 percent efficiency heating (UNVERIFIED): {Q/(15e6*0.10)*1000:.0f} g wood to reach boil")
# --- 7. Fixed point mid-scale check by equal-mass mixing -------------------------------
print("\nSection 7: mid-scale check by equal mixing of ice water and near-boiling water")
Tc,Th=0.0,Tb750
for loss_g in (0,10):  # vessel water equivalent
    mid=(Tc*(200+0)+Th*200)/(400+loss_g)   # vessel starts at ice temperature
    print(f" 200 g at {Tc} C + 200 g at {Th:.1f} C, vessel water equivalent {loss_g} g at ice temp -> {mid:.2f} C (ideal mean {(Tc+Th)/2:.2f})")
# --- 8. Salt-ice ---------------------------------------------------------------------
print("\nSection 8: ice-salt mixture")
print(" NaCl-water eutectic -21.1 C at about 23.3 percent salt by mass (UNVERIFIED recall); practical mixtures reach -15 to -20 C")
# --- 9. Fahrenheit and Kelvin ---------------------------------------------------------
print("\nSection 9: conversions")
for c in (-40,0,20,37,100): print(f" {c} C = {c*9/5+32:.1f} F = {c+273.15:.2f} K")
