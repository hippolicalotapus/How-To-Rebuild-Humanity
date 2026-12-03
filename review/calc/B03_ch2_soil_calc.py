"""B03 Ch2 calculations (soil jar test, bulk density, moisture, infiltration, sod-breaking).
Run: python3 -I review/calc/B03_ch2_soil_calc.py
Physics only; no external data tables except constants stated below. Soil inputs are ILLUSTRATIVE worked examples."""
import math
fails=[]
def chk(n,got,want,tol):
    ok=abs(got-want)<=tol; print(("PASS " if ok else "FAIL ")+f"{n}: {got:.4f} vs {want:.4f}")
    if not ok: fails.append(n)
g=9.81
# water at 20 C: rho 998.2 kg/m3, dynamic viscosity 1.002e-3 Pa s (standard handbook values; stated, not re-fetched)
rw=998.2; mu=1.002e-3; rs=2650.0   # rs: quartz-like mineral grain density, standard assumed value
def stokes(d_mm):
    d=d_mm/1000
    return g*(rs-rw)*d*d/(18*mu)   # m/s
print("== T1 settling time through 10 cm of water, 20 C ==")
for name,d in (("sand 0.05 mm",0.05),("silt 0.02",0.02),("clay edge 0.002 mm",0.002)):
    v=stokes(d); t=0.10/v
    print(f"{name}: v={v*1000:.4f} mm/s, t(10 cm)={t:.0f} s = {t/60:.1f} min = {t/3600:.2f} h")
t_sand=0.10/stokes(0.05); t_clay=0.10/stokes(0.002)
chk("sand 0.05 mm time s",t_sand,43,3)          # about 40-45 s
chk("clay 0.002 mm time h",t_clay/3600,8.0,0.6)   # about 8 h at 20 C
# temperature: viscosity at 10 C 1.306e-3 -> time scales with mu
t10=0.10/(g*(rs-999.7)*(0.002e-3)**2/(18*1.307e-3))/3600
print("time at 10 C (mu 1.307e-3, rho 999.7): clay h =",round(t10,1)); chk("clay h at 10 C",t10,10.1,0.3)
d2h=math.sqrt(18*mu*0.10/(g*(rs-rw)*7200))*1000
print("grain diameter (mm) still suspended after 2 h at 20 C:",round(d2h,4)); chk("d at 2h mm",d2h,0.0039,0.0002)
# --- T2 jar test worked example (readings: sand 1 min, sand+silt at 8 h reading boundary ~0.002 mm)
print("== T2 jar test fractions ==")
total=60.0   # mm total settled depth after 48 h (all fractions)
sand=24.0    # mm after 1 min
sand_silt=51.0 # mm after 2 h  (illustrative)
# clay = total - (depth at 2 h)  ; silt = (depth at 2h)-(sand)
clay=total-sand_silt; silt=sand_silt-sand
fs,fi,fc=[100*x/total for x in (sand,silt,clay)]
print(f"sand {fs:.1f}% silt {fi:.1f}% clay {fc:.1f}% sum {fs+fi+fc:.1f}")
chk("sum 100",fs+fi+fc,100,1e-9)
chk("clay %",fc,15.0,1e-9)
# --- T3 bulk density, porosity
print("== T3 core bulk density ==")
D=7.5; H=10.0   # cm tin core
V=math.pi*(D/2)**2*H
dry=560.0       # g oven/sun dried to constant mass (illustrative)
wet=715.0
BD=dry/V; por=1-BD/2.65; theta_m=(wet-dry)/dry; theta_v=theta_m*BD
print(f"V={V:.1f} cm3 BD={BD:.3f} g/cm3 porosity={100*por:.1f}% grav={100*theta_m:.1f}% vol={100*theta_v:.1f}%")
chk("V cm3",V,441.8,0.1); chk("BD",BD,1.267,0.002); chk("vol water %",100*theta_v,35.1,0.2)
# --- T4 water in root zone
print("== T4 mm of water in a layer ==")
# mm = theta_v(fraction) * depth mm
for th,dep in ((0.351,300),(0.12,300)):
    print(th,dep,"->",round(th*dep,1),"mm")
fc_v,pw_v,root=0.32,0.14,600.0  # illustrative volumetric FC and PWP
AW=(fc_v-pw_v)*root
print("available water capacity of 600 mm root zone =",AW,"mm")
chk("AW mm",AW,108.0,1e-9)
# stored mm at theta 0.20 and days of ET at 4.5 mm/d to reach 50 % depletion
th_now=0.24
dep=(fc_v-th_now)*root; allow=0.5*AW
print(f"depleted {dep:.1f} mm, allowable {allow:.1f} mm, remaining before 50% = {allow-dep:.1f} mm = {(allow-dep)/4.5:.1f} days at 4.5 mm/d")
chk("remaining mm",allow-dep,6.0,1e-9)
chk("remaining days",(allow-dep)/4.5,1.333,0.001)
# --- T5 ring infiltration
print("== T5 ring infiltration ==")
# 150 mm drop in readings (mm) at times (min)
readings=[(0,0),(5,22),(10,38),(20,63),(30,84),(60,134)]
for (t1,d1),(t2,d2) in zip(readings,readings[1:]):
    print(f"{t1}-{t2} min rate {60*(d2-d1)/(t2-t1):.1f} mm/h")
final=60*(134-84)/(60-30); chk("final rate mm/h",final,100.0,1e-9)
# litres for field-scale: mm over area m2 = L
chk("L for 5 mm on 1000 m2",5*1000,5000,0)
# time to infiltrate 40 mm at 25 mm/h
print("time for 40 mm at 25 mm/h =",40/25,"h")
# --- T6 sod-breaking (uses A02 constants k_s: coarse 3.1, medium 4.7, fine 7.1 N/cm2; sod = high end, +40%)
print("== T6 sod-breaking draft and area ==")
ks={'coarse':3.1,'medium':4.7,'fine':7.1}
w=30.5
for soil,k in ks.items():
    for d in (7.5,10,12):
        F=k*w*d; Fhi=1.4*F
        print(f"{soil} d={d} cm F={F:.0f} N (hi +40% {Fhi:.0f} N)")
# team limit: pair of oxen 2*600 kg at 10 % and 12 %
for m in (1000,1200,1400):
    print(f"team {m} kg: 10%={0.10*m*g:.0f} N 12%={0.12*m*g:.0f} N")
F=4.7*30.5*10; chk("F medium 10 cm",F,1433.5,0.1)
# depth that a 1200 kg team at 10 % can pull on medium soil sod with +40% allowance
Fmax=0.10*1200*g
dmax=Fmax/(1.4*4.7*30.5)
print(f"max depth (medium sod, +40%, team 1200 kg, 10%): {dmax:.1f} cm")
chk("dmax",dmax,5.87,0.02)
# area per day: A = w(m)*v(km/h)*t(h)*FE/10 ha ; FE 0.6, v 3.2, t 6, w 0.305
A=0.305*3.2*6*0.6/10
chk("area ha/day",A,0.3513,0.0005)
# hand spading: not computed (no source)
# sod block volume per 10 m2 of walls? out of scope
# rotting: sod turned at 10 cm over 1 ha = 1000 m3
chk("sod volume m3/ha at 10 cm",10000*0.10,1000,0)
print("FAILS:",fails)
assert not fails
