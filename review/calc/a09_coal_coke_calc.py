"""A09 Vol09 Ch1 Parts 5-6 calculations: coal quality tests, as-fired energy, stockpile sizing,
coke mass/energy balance, sulphur and ash concentration bounds, mound and clay volumes.
Run: python3 a09_coal_coke_calc.py   (output saved beside it as a09_coal_coke_calc.out.txt)
Sources: ASTM D388 rank limits (gross CV, moist mineral-matter-free) as tabulated at
 pubs.usgs.gov/circ/c891/table1.htm and a ScienceDirect rank table, read 2026-12-04 (secondary copies).
 Latent heat of vaporisation of water 2.44 MJ/kg at 25 C is a physical constant (standard value).
ASSUMED items are marked. No coal was tested, no mound built."""
import math
P=print
LV=2.44   # MJ/kg latent heat of water at 25 C

P("== 1. Proximate-test arithmetic (Original Part 35), worked example, as-received (ar) sample")
m_wet=200.0; m_dry=150.0; m_ash=12.0; m_vol_lost=48.0   # grams: dried sample; ash residue; lost in lidded-can test (of dried sample)
moist=(m_wet-m_dry)/m_wet*100
ash_dry=m_ash/m_dry*100
vol_dry=m_vol_lost/m_dry*100
fc=100-ash_dry-vol_dry
P(f"moisture {moist:.1f} %  ash(dry basis) {ash_dry:.1f} %  volatile(dry, can test) {vol_dry:.1f} %  fixed C by difference {fc:.1f} %")
# convert dry-basis to as-received
f=1-moist/100
P(f"as-received: ash {ash_dry*f:.1f} %, volatile {vol_dry*f:.1f} %, fixed C {fc*f:.1f} %, moisture {moist:.1f} %  (sum {ash_dry*f+vol_dry*f+fc*f+moist:.1f})")
assert abs(ash_dry*f+vol_dry*f+fc*f+moist-100)<1e-9
# scale-resolution propagation
for r in (1.0,5.0,10.0):   # scale resolution g (half-division reading error ~ r/2 each reading)
    e=lambda m1,m2: math.sqrt(2)*(r/2)/m1*100
    P(f"scale step {r:g} g: moisture error about +/-{math.sqrt((0.5*r/m_wet*100*(m_dry/m_wet))**2+(0.5*r/m_wet*100)**2):.2f} percentage points on a {m_wet:g} g sample")

P("\n== 2. As-fired net energy: CV_net_ar = CV_dry*(1-M) - 2.44*M  (ignores water from burning hydrogen: ASSUMED small, overstates a little)")
P("dry gross CV | M=5% | M=15% | M=25% | M=30%")
for cv in (24.0,28.0,32.0):
    P(f"{cv:5.1f} MJ/kg | "+" | ".join(f"{cv*(1-m)-LV*m:5.2f}" for m in (0.05,0.15,0.25,0.30)))
ex=26.0*(1-0.25)-LV*0.25
P(f"worked: CV_dry 26.0, M 25 % -> {ex:.2f} MJ/kg as fired")
# ASTM D388 conversion MJ/kg
for bt in (8300,9500,10500,11500,13000,14000):
    P(f"  ASTM limit {bt} Btu/lb = {bt*0.0023260:.2f} MJ/kg")

P("\n== 3. Village coal need (Original Example A) cross-check")
for coal_t in (3,4,5):
    for cv in (18,20,22):
        wood=coal_t*cv/15.5
        P(f" {coal_t} t coal at {cv} MJ/kg = {coal_t*cv:.0f} GJ = {wood:.1f} t dry wood (15.5 MJ/kg)")
hh=50; need_lo=hh*3; need_hi=hh*5
P(f"50 households x 3-5 t = {need_lo}-{need_hi} t/yr heat; +20-50 t other = {need_lo+20}-{need_hi+50} t")
crew=5*60
P(f"crew 5 t/d x 60 d = {crew} t")
shortfall_hi=need_hi+50-crew
P(f"upper-demand shortfall {shortfall_hi} t (crew output covers {crew/(need_hi+50)*100:.0f} % of upper demand, {crew/(need_lo+20)*100:.0f} % of lower)")

P("\n== 4. Stockpile geometry: long triangular windrow, height h, side angle phi, bulk density rho (ASSUMED 800 kg/m3, 35 deg)")
rho=800.0; phi=math.radians(35)
for h in (1.0,1.5,2.0):
    base=2*h/math.tan(phi); A=0.5*base*h
    for tons in (40,100,300):
        V=tons*1000/rho; Ls=V/A
        P(f" h {h} m: base {base:.2f} m, section {A:.2f} m2; {tons} t = {V:.0f} m3 -> pile length {Ls:.1f} m, ground {Ls*base:.0f} m2")
P(" monthly rotation: first-in-first-out, a 2 m x 100 t windrow is used within the ~year oldest-coal rule if drawn 1/12 per month: ",round(100/12,1),"t/month")

P("\n== 5. Coke mass and energy balance")
for y in (0.45,0.50,0.55,0.60,0.70):
    coke=1000*y
    # coal dry gross 30, coke 29 (Original table, CHECK)
    e=y*29/30*100
    P(f" yield {y*100:.0f} %: 1000 kg coal -> {coke:.0f} kg coke, {e:.0f} % of dry coal energy kept in coke (coal 30, coke 29 MJ/kg ASSUMED from Original table)")
P(" ash and sulphur concentration bound (all retained in coke): coke% = coal% / y")
for y in (0.45,0.55,0.65):
    P(f" y {y:.2f}: ash 6 % -> {6/y:.1f} % ; ash 10 % -> {10/y:.1f} % ; sulphur 0.5 % -> {0.5/y:.2f} % ; sulphur 1.0 % -> {1.0/y:.2f} %")

P("\n== 6. Mound geometry: spherical cap, base radius a, height h; V = pi*h*(3a^2+h^2)/6, area (curved) = pi*(a^2+h^2)")
def cap(a,h): return math.pi*h*(3*a*a+h*h)/6, math.pi*(a*a+h*h)
V,Sx=cap(1.0,1.0)
P(f" outer 2 m wide x 1 m high: V {V:.2f} m3, curved area {Sx:.2f} m2")
chim=math.pi*0.075**2*1.0
P(f" chimney pole 15 cm x 1 m = {chim:.3f} m3")
for t_c in (0.10,0.125,0.15):
    # inner cap: same height lowered by t_c, base radius reduced so thickness measured normal approx
    a_i=1.0-t_c; h_i=1.0-t_c
    Vi,_=cap(a_i,h_i); Vi-=chim
    clay=Sx*t_c   # clay volume approx outer area x thickness
    P(f" clay {t_c*100:.1f} cm: inner volume {Vi:.2f} m3 -> coal {Vi*rho:.0f} kg at 800 kg/m3 (loose lump, ASSUMED); clay about {clay:.2f} m3 = {clay*1800:.0f} kg wet at 1800 kg/m3 (ASSUMED)")
P(" charge volume per tonne of lump coal: ",round(1000/rho,2),"m3")
P(" charge size for capacity 200,500,1000 kg -> volume m3:",[round(m/rho,2) for m in (200,500,1000)])
P(" smallest cap (a=h) for volume V: a = (6V/(4*pi))^(1/3)  [since a=h gives V=2*pi*a^3/3]")
for m in (200,500,1000):
    Vv=m/rho+chim
    a=(3*Vv/(2*math.pi))**(1/3)
    P(f"   {m} kg charge: inner a=h={a:.2f} m ({2*a:.2f} m inner width); with 12.5 cm clay outer width {2*(a+0.125):.2f} m, outer height {a+0.125:.2f} m")

P("\n== 7. Mass leaving the charge (ORDER OF MAGNITUDE only)")
for y in (0.45,0.55,0.65):
    P(f" 1000 kg charge at yield {y*100:.0f} %: {1000*(1-y):.0f} kg leaves as tar, gas, water vapour and burned coal; any of it burning with limited air can make CO. No plume concentration is claimed.")
