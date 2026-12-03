"""B11 Ch2 one-warm-room heat balance, fuel, stack draught, CO unit conversion.
Run: python3 review/calc/B11_ch2_heating_calc.py
Source-read: WHO 2021 CO guideline (15min 100, 1h 35, 8h 10, 24h 4 mg/m3, via UBA pdf), Health Canada (25 ppm 1h, 10 ppm 24h; 28.6/11.5 mg/m3),
WHO Housing & Health 2018 (18 C proposed safe indoor temp). All U-values, body heat, wood values, air changes are ASSUMED.
"""
from math import exp
RHO_CP_WH = 1.2*1005/3600   # Wh/(m3 K), air rho 1.2 kg/m3, cp 1005 J/kgK
print("== T1 air volumetric heat capacity Wh/m3K:", round(RHO_CP_WH,3))
print("== T2 CO ppm<->mg/m3 at 25 C, 101.325 kPa: factor 28.01/24.45 =", round(28.01/24.45,4))
f=28.01/24.45
for ppm in (10,25,50): print("  ",ppm,"ppm =",round(ppm*f,1),"mg/m3")
for name,mg in (("WHO 15min",100),("WHO 1h",35),("WHO 8h",10),("WHO 24h",4)): print("  ",name,mg,"mg/m3 =",round(mg/f,1),"ppm")
# Example room: 3.0 x 4.0 x 2.5 m interior-ish corner room on a mid floor
A_ext_wall=10.0; A_win=1.5; A_wall_net=A_ext_wall-A_win
U={'wall':1.5,'win_single':5.7,'win_film':3.0,'win_film_blanket':1.5}  # ASSUMED W/m2K
V=3*4*2.5
def Q(dT,n,win='win_single',nbody=0,wall_extra=0.0):
    ua=A_wall_net*U['wall']+A_win*U[win]
    vent=RHO_CP_WH*n*V
    return ua*dT+vent*dT, ua, vent
print("== T3 room 3x4x2.5 m =",V,"m3, one exterior wall 10 m2 incl window 1.5 m2; other surfaces adjoin heated neighbours = 0 (ASSUMED, unrealistic if neighbours cold)")
print("  UA wall",A_wall_net*U['wall'],"UA window by option:",{k:round(A_win*U[k],2) for k in ('win_single','win_film','win_film_blanket')})
print(" dT(in-out) n(ach) window  Q_W  body_W(4p x 80)  net_need_W")
for tin,tout in ((18,-5),(12,-5),(18,-15),(12,-15),(18,5)):
  for n in (0.5,1.0):
    for w in ('win_single','win_film_blanket'):
      q,ua,vent=Q(tin-tout,n,w); print(f"  {tin-tout:3d} {n:3.1f} {w:17s} {q:7.0f} {4*80:5d} {q-320:7.0f}")
print("== T4 whole-flat comparison: 60 m2 flat, 3 exterior walls 30 m2 net, 6 m2 glazing single, n=1.0, V=150 m3, dT=23")
ua=30*1.5+6*5.7; q=(ua+RHO_CP_WH*1.0*150)*23; print("  UA",ua,"Q W",round(q))
print("== T5 fuel: wood LHV ASSUMED 15 MJ/kg air-dry; stove eff ASSUMED 0.5,0.3 (open fire)")
for Qw in (500,1000,1500,2000):
  for eff in (0.5,0.3):
    kg_day=Qw*86400/1e6/(15*eff); print(f"  Q {Qw} W eff {eff} -> {kg_day:5.1f} kg/day  (12h: {kg_day/2:4.1f})")
print("== T6 stack draught Pa = g*h*rho0*T0*(1/Tout-1/Tflue), rho0=1.293 at 273.15 K")
g=9.81;rho0=1.293;T0=273.15
for h in (2,3,4,6):
  for tout_c in (-5,10):
    for tf in (100,200):
      dp=g*h*rho0*T0*(1/(tout_c+273.15)-1/(tf+273.15)); print(f"  h {h} m out {tout_c:3d}C flue {tf}C -> {dp:5.2f} Pa")
print("== T7 hours of warmth per kg of wood in the one-room case: 1 kg at 15 MJ x 0.5 =",round(15e6*.5/3600),"Wh; at 1000 W =",round(15e6*.5/3600/1000,2),"h")
print("== T8 adjoining surfaces NOT heated: floor+ceiling 24 m2 + internal walls 2*(3+4)*2.5-... use 25 m2, U 1.5 ASSUMED (concrete/plaster), neighbour air at T_n")
A_int=24+25; U_int=1.5
for tin,tout,tn in ((18,-5,2),(12,-5,2),(18,-15,-5),(12,-15,-5),(12,-5,-5)):
  for w in ('win_single','win_film_blanket'):
    q,ua,vent=Q(tin-tout,0.5,w); qi=A_int*U_int*(tin-tn); print(f"  in {tin} out {tout} neighbours {tn} {w:17s} envelope+vent {q:5.0f} + adjoining {qi:5.0f} = {q+qi:5.0f} W; minus body 320 = {q+qi-320:5.0f} W; wood kg/day at 0.5 eff {(q+qi-320)*86400/1e6/(15*.5):5.1f}")
print("== T9 CO build-up illustration (well-mixed): C(mg/m3) = E/(nV) per hour steady; E needed for 35 mg/m3 at n=0.5/h, V=30 m3:",round(35*0.5*30),"mg/h. CO emission rates of stoves NOT given (unverified)")
