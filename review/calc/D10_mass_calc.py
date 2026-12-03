"""D10 Ch1 calculations: water density, air density, buoyancy, balance sensitivity, water-volume weight calibration, density by weighing.
Run from repo root: python3 review/calc/D10_mass_calc.py > review/calc/D10_mass_calc.out.txt"""
import math
def rho_w(T):  # Tanaka et al. 2001, kg/m3, air-free VSMOW, 0-40 C
    a1,a2,a3,a4,a5=-3.983035,301.797,522528.9,69.34881,999.974950
    return a5*(1-(T+a1)**2*(T+a2)/(a3*(T+a4)))
def rho_air(p_hPa,t,h):  # simplified CIPM, kg/m3; h in % RH
    return (0.34848*p_hPa-0.009*h*math.exp(0.061*t))/(273.15+t)
def rho_air_npl(p,t,h): # NPL note form
    return (0.348444*p-h*(0.00252*t-0.020582))/(273.15+t)
assert abs(rho_w(1)-999.9017)<0.001, rho_w(1)       # axotek table value read 2026-12-04
assert abs(rho_w(4)-999.9720)<0.003
assert abs(rho_w(20)-998.2071)<0.002, rho_w(20)      # widely published 998.2071
print("Water density (Tanaka 2001) kg/m3")
for T in (0,4,10,15,20,25,30,35,40): print(f"  {T:2d} C  {rho_w(T):9.4f}")
print("Air density kg/m3 (simplified CIPM vs NPL form), p hPa, t C, h %RH")
for p,t,h in ((1013.25,20,50),(900,20,50),(1013.25,-20,50),(900,-20,50),(1013.25,30,80),(930,15,60)):
    print(f"  p={p:7.2f} t={t:3d} h={h:2d}  {rho_air(p,t,h):.4f}  {rho_air_npl(p,t,h):.4f}")
# buoyancy: true mass of object m_o with density rho_o, balanced by reference mass m_r density rho_r: m_o = m_r*(1-ra/rr)/(1-ra/ro)
ra=rho_air(1013.25,20,50)
print(f"\nrho_air std = {ra:.4f}")
def corr(ro,rr=8000.0,ra=ra): return (1-ra/rr)/(1-ra/ro)
print("Factor m_true/m_reading, reference weight 8000 kg/m3 (steel/brass),  ra=%.4f"%ra)
for name,ro in (("water",998.2),("wood 600",600.0),("flour 500 (bulk)",500.0),("grain 800",800.0),("brass 8500",8500.0),("iron 7870",7870.0),("lead 11340",11340.0),("seawater 1025",1025.0)):
    f=corr(ro); print(f"  {name:18s} f={f:.6f}  err on 1000 g = {1000*(f-1):+.3f} g")
# worked example: 1000 g of water on a brass-weight balance
print("  worked: 1000.00 g reading water -> true", round(1000*corr(998.2),4))
# low pressure Banff-like 880 hPa, 5 C, 40%
ra2=rho_air(880,5,40); print("  880 hPa 5C 40%%: ra=%.4f water factor %.6f"%(ra2,corr(998.2,ra=ra2)))
# balance: sensitivity of equal-arm balance, deflection angle tan(theta)= m*L / (M_beam*d) ... (with load M_total, beam centre of gravity below pivot by d, beam mass Mb)
# tan(theta)= dm*L / (Mb*d + 2*? ) ; if three knife-edges colinear loaded: tan th = dm*L/(Mb*d)
print("\nBalance sensitivity (knife-edge colinear, loaded): theta = atan(dm*L/(Mb*d))")
L=0.150; Mb=0.200; d=0.003  # m, kg, m
for dm in (1e-3,1e-4):  # kg
    th=math.atan(dm*L/(Mb*d)); print(f"  dm={dm*1000:.1f} g L={L*1000:.0f} mm Mb={Mb*1000:.0f} g d={d*1000:.1f} mm -> {math.degrees(th):.3f} deg; pointer 200 mm: {200*math.tan(th):.2f} mm")
# pointer deflection per gram at 150 mm arm, beam 200 g, d 3 mm  -> mm at pointer tip 200 mm
for d in (0.001,0.003,0.010):
    print(f"  d={d*1000:.0f} mm: mm per 0.1 g at 200 mm pointer = {200*0.1e-3*L/(0.200*d):.2f}")
# unequal-arm error: arms L1,L2 ; double-weighing (Gauss): m = sqrt(m1*m2)
print("\nUnequal arm: reading m1 (object left), m2 (object right); true m = sqrt(m1*m2); mean error")
for m1,m2 in ((100.00,100.20),(100.00,100.02)):
    m=math.sqrt(m1*m2); print(f"  m1={m1} m2={m2} sqrt={m:.4f} arith={(m1+m2)/2:.4f} diff={(m1+m2)/2-m:.6f}; arm ratio={m1/m2:.5f}")
# Borda substitution weighing note: no arm error
# calibration of a weight from water: mass of water filling a vessel of known volume. 
# Example: cylinder bore: 1000 mL by ... instead, weigh water in a vessel: m_true = V*rho_w ; measure 100 mL? we do reverse: given V (m3) from a measured cube
V=0.1*0.1*0.1  # 1 L cube side 100.0 mm
print("\nWater-cube calibration: inner cube side s mm -> mass of water at T")
for s in (100.0,50.0):
    V=(s/1000)**3
    for T in (15,20,25): print(f"  s={s:.0f} mm T={T} C  V={V*1e6:.1f} mL  m_water={V*rho_w(T)*1000:.2f} g")
# side tolerance effect: dV/V = 3 ds/s
print("  side error 0.1 mm on 100 mm -> volume error %.2f %%"%(100*3*0.1/100.0))
print("  side error 0.1 mm on  50 mm -> volume error %.2f %%"%(100*3*0.1/50.0))
# density by hydrostatic weighing: rho = m_air/(m_air-m_water)*rho_w  (ignoring air)
print("\nHydrostatic weighing: rho_o = m_a*rho_w/(m_a-m_w) (apparent masses, small air correction)")
for ma,mw,T in ((250.0,215.0,20),(100.0,87.3,20),(100.0,12.6,20)):
    r=ma*rho_w(T)/(ma-mw); print(f"  m_a={ma} g m_w={mw} g T={T}: rho={r:.1f} kg/m3  SG={r/rho_w(T):.4f}")
# sensitivity of density to reading error 0.1 g
print("  error sens: m_a=100 m_w=87.3, +-0.1 g on m_w:", [round(100*rho_w(20)/(100-x),1) for x in (87.2,87.3,87.4)])
# solid alloy: gold-like? avoid. Use mixture: two-component volume additivity: wf = (rho_a(rho_o - rho_b))/(rho_o(rho_a-rho_b)) mass fraction of A
def massfrac(ro,ra_,rb): return ra_*(ro-rb)/(ro*(ra_-rb))
print("\nTwo-component mix (volume additive): mass fraction of A (copper 8960) in mixture density 8700 with B (tin 7290):",round(massfrac(8700,8960,7290),4))
# Pycnometer / measuring cylinder: temperature expansion of water 4 C to 40 C relative
print("\nWater volume per kg: 1/rho_w mL/kg at 4C %.3f, 20C %.3f, 40C %.3f"%tuple(1e6/rho_w(T)/1000 for T in (4,20,40)))
# temperature-caused sensitivity: a 1000.0 mL measured at 20C vs 35C : mass
print("Mass of 1000 mL at 5C vs 35C: %.2f g vs %.2f g"%(rho_w(5),rho_w(35)))
# Equal arm pan lever: steelyard. Steelyard: M*a = m*b -> b = M a/m ; graduation spacing per kg = a/m
print("\nSteelyard: load W at distance a from fulcrum, counterweight P at b: b = W a/P")
a=0.05;P=1.0
for W in (1,5,10,20): print(f"  W={W} kg a={a*1000:.0f} mm P={P} kg b={W*a/P*1000:.0f} mm")
print("  reading error from 1 mm in b: %.0f g"%(1e-3*P/a*1000))
print("  beam self-weight shifts zero: balance empty at b0 = Mb*c/P ; correct by zero mark")
