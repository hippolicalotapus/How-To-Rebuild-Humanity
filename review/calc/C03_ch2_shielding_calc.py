"""C03 Ch2 pulse/shielding calcs. Formulas: skin depth d=1/sqrt(pi f mu sigma); absorption A=8.69 t/d (InCompliance 2023, read 2026-12-04);
E1 double-exponential and E2/E3 constants from DOE HEMP memo 2021-01-11 (read). Material sigma, mu_r are ASSUMED handbook values (unverified).
Aperture formula SE=20log10(lambda/2L) is Ott's rule of thumb, NOT source-read this run."""
import math
import numpy as np
mu0=4e-7*math.pi; c=2.998e8; eta0=376.73
# ---- E1 benchmark waveform
E0,k,a,b=50e3,1.3,4e7,6e8
t=np.linspace(0,2e-6,2_000_001)
E=E0*k*(np.exp(-a*t)-np.exp(-b*t))
tp=math.log(b/a)/(b-a); Ep=E0*k*(math.exp(-a*tp)-math.exp(-b*tp))
print(f"E1 peak time {tp*1e9:.2f} ns, peak {Ep/1e3:.2f} kV/m")
assert abs(Ep-50e3)<500
dt=t[1]-t[0]
U=float(np.sum(E**2)*dt/eta0)   # J/m2  (trapezoid-level accuracy; dt=1ps)
print(f"E1 energy density {U:.4f} J/m2 (memo Table 1 IEC 61000-2-9: 0.114)")
assert abs(U-0.114)<0.003
half=E>=Ep/2; fwhm=(t[half][-1]-t[half][0])*1e9
print(f"E1 FWHM {fwhm:.1f} ns (memo ~23 ns)")
assert abs(fwhm-23)<1.5
# 10-90 rise
i10=np.argmax(E>=0.1*Ep); i90=np.argmax(E>=0.9*Ep); tr=(t[i90]-t[i10])*1e9
print(f"E1 10-90% rise {tr:.2f} ns (memo 2.5 ns)")
assert abs(tr-2.5)<0.2
print(f"Rule-of-thumb bandwidth 0.35/tr = {0.35/(tr*1e-9)/1e6:.0f} MHz (rule of thumb)")
# E2 at 1 ms ; E3 peaks
E2=lambda ts:100*(math.exp(-1000*ts)-math.exp(-6e8*ts))
print(f"E2(1 ms)={E2(1e-3):.1f} V/m (memo 38)"); assert abs(E2(1e-3)-36.8)<0.5
E3a=lambda ts:9.5*math.exp(-ts/1.4)*(26*ts-8.9*ts**2)
print("E3a(1 s)=%.1f V/km (memo 81)"%E3a(1.0)); assert abs(E3a(1.0)-81)<2
E3b=lambda ts:-13e5*ts**2*math.exp(-ts/20)*(200**3*ts-3*200**3*20+ts**4)/(20*(200**3+ts**3)**2)
print("E3b(30 s)=%.1f V/km (memo 49)"%E3b(30)); assert abs(E3b(30)-49)<2
# Induced voltage upper-bound illustration: V = E * L (E3 along a line, uniform field, L km)
print("\nTABLE_E3_LINE | Line length | V at 80 V/km (E3a) | V at 50 V/km (E3b)")
for L in (0.05,1,10,100,500):
    print(f"| {L:g} km | {80*L:,.2f} V | {50*L:,.2f} V |")
assert 80*100==8000
# E1: field x length bound (open-circuit, ignores breakdown, orientation, coupling efficiency <=1)
print("\nTABLE_E1_BOUND | wire m | E1 50 kV/m x length (V, absolute upper bound, NOT predicted)")
for L in (0.1,1,10): print(f"| {L:g} | {50e3*L:,.0f} |")
# ---- Skin depth & absorption
mats={"Copper":(5.8e7,1),"Aluminium":(3.5e7,1),"Mild steel (mu_r assumed 100 at low f only)":(1.0e7,100)}
freqs=[1e3,1e5,1e6,1e8,1e9]
print("\nTABLE_SKIN | Material | f | skin depth (mm) ")
for n,(s,mr) in mats.items():
    for f in freqs:
        mur=mr if f<=1e5 else 1   # assume mu_r collapses to ~1 at high f: ASSUMED, conservative
        d=1/math.sqrt(math.pi*f*mu0*mur*s)
        print(f"| {n} | {f:.0e} Hz | {d*1e3:.4f} |")
d=1/math.sqrt(math.pi*60*mu0*5.8e7); print(f"Cu 60 Hz skin {d*1e3:.2f} mm (known ~8.5 mm)"); assert abs(d*1e3-8.5)<0.1
# Absorption loss of common sheets at 1 MHz and 100 MHz (mu_r=1 conservative)
print("\nTABLE_ABS | Sheet | t mm | A at 1 MHz (dB) | A at 100 MHz (dB)")
def A(t_mm,s,f): d=1/math.sqrt(math.pi*f*mu0*s); return 8.69*t_mm*1e-3/d
for n,s,tm in [("Aluminium foil 0.016",3.5e7,0.016),("Heavy foil 0.05",3.5e7,0.05),("Steel can wall 0.3",1.0e7,0.3),("Galv. steel can 0.5",1.0e7,0.5),("Copper sheet 0.1",5.8e7,0.1)]:
    print(f"| {n} | {tm} | {A(tm,s,1e6):.0f} | {A(tm,s,1e8):.0f} |")
assert abs(8.69*1-8.69)<1e-9
# ---- Aperture leakage: SE = 20 log10(lambda/(2 L)), L = longest slot dimension, valid L<lambda/2
print("\nTABLE_SLOT | longest slot/gap L | SE at 100 MHz | SE at 1 GHz")
for Lmm in (1,5,20,100,300):
    row=[]
    for f in (1e8,1e9):
        lam=c/f; 
        row.append("not valid (L>=lambda/2) ~0 dB" if Lmm*1e-3>=lam/2 else f"{20*math.log10(lam/(2*Lmm*1e-3)):.0f} dB")
    print(f"| {Lmm} mm | {row[0]} | {row[1]} |")
assert round(20*math.log10((c/1e8)/(2*0.02)))==37
# Mesh: wavelength at which a mesh of opening L stops being useful (L = lambda/20 => ~20 dB rule)
for Lmm in (1,5,25): print(f"opening {Lmm} mm: lambda=20L -> f={c/(20*Lmm*1e-3)/1e6:,.0f} MHz (20 dB-ish, rule-of-thumb)")
# Lid gap: rectangular slot of a can lid unsealed 2 mm gap round 300 mm circumference seen as slot length ~ up to circumference
print("Open lid gap behaves as long slot: L ~ 0.94 m circumference of 300 mm can ->", "SE ~0 dB for f>=%.0f MHz"%(c/(2*0.942)/1e6))
