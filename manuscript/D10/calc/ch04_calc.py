# D10 ch04 calculations: length, volume and time standards. Run: python3 ch04_calc.py
# Constants from the author's recall unless the chapter says otherwise: [UNVERIFIED].
import math

# --- 1. Gravity and the seconds pendulum ----------------------------------------------
def g_local(lat_deg,h):
    phi=math.radians(lat_deg)
    g0=9.780327*(1+0.0053024*math.sin(phi)**2-0.0000058*math.sin(2*phi)**2)
    return g0-3.086e-6*h     # free-air correction, no Bouguer term
print("Section 1: local gravity (international gravity formula, free-air correction) and pendulum length L = g T^2/(4 pi^2)")
for name,lat,h in (("Edmonton",53.55,668),("Red Deer",52.27,855),("Calgary",51.05,1045),("Sea level 45N",45.0,0),("Equator",0.0,0)):
    g=g_local(lat,h)
    Ls=g*4.0/(4*math.pi**2)      # T = 2 s
    Lh=g*1.0/(4*math.pi**2)      # T = 1 s (half-second beat)
    print(f" {name:14s} lat {lat:5.2f} h {h:5d} m: g = {g:.4f} m/s2 -> L(T=2 s) = {Ls:.4f} m ; L(T=1 s) = {Lh*1000:.1f} mm")
# amplitude
print(" amplitude correction T = T0 (1 + th^2/16):")
for deg in (2,5,10,15,20):
    th=math.radians(deg); print(f"  {deg:2d} deg: +{th**2/16*100:.3f} % (exact series next term adds 11 th^4/3072: +{(th**2/16+11*th**4/3072)*100:.3f} %)")
# bob size: sphere radius r, thread l_t to top of sphere: pivot-to-centre l = l_t + r
print(" bob correction: effective length = l + (2/5) r^2 / l for a solid sphere (pivot to centre l)")
for r,l in ((10,994.0),(25,994.0),(50,994.0)):
    print(f"  sphere r={r} mm, l={l} mm: effective length {l+0.4*r*r/l:.3f} mm ({0.4*r*r/l:.3f} mm longer; period +{0.5*0.4*r*r/l/l*100:.4f} %)")
# timing precision
print(" timing: clock error from a length error (period error is half the length error); 1 min/day needs L within %.2f %%"%(60/86400*2*100))
T=2.0
beats_day=86400/T
for dLL in (1e-3,5e-4,3.5e-4,1e-4):
    err=0.5*dLL*86400
    print(f"  length error {dLL*100:.3f} % ({dLL*994:.2f} mm in 994 mm) -> clock error {err:.0f} s/day")
print(f" cycles per day for T = 2 s: {86400/2:.0f}; swings (one-way) per day: {86400/1:.0f}")
# count timing: 100 cycles by hand
print(" hand timing 100 cycles of T=2 s = 200 s; start/stop error 0.3 s each gives period error:")
for e in (0.2,0.4,0.6):
    print(f"  total timing uncertainty {e} s -> {e/200*100:.2f} % of period -> length error {2*e/200*100:.2f} %  ({2*e/200*994:.1f} mm)")
# thermal expansion rod
print(" thermal growth of rod 0.994 m (alpha per K UNVERIFIED): period change = half of length change")
for mat,a in (("steel",12e-6),("brass",19e-6),("dry pine along grain",5e-6)):
    for dT in (10,30):
        dL=a*dT*994.0
        print(f"  {mat:22s} dT {dT:2d} C: dL {dL:.3f} mm, clock error {0.5*a*dT*86400:.1f} s/day")
# Kater-style reversible: not needed. Pendulum for 0.5 s (T=1)
# gravity from pendulum: g = 4pi^2 L / T^2
Lm=0.9940; Tm=200.0/100
print(f" gravity check: L={Lm} m, 100 cycles in 200.0 s -> g = {4*math.pi**2*Lm/Tm**2:.4f} m/s2")
print(f" if 100 cycles take 200.4 s: g = {4*math.pi**2*Lm/(200.4/100)**2:.4f}  ({(4*math.pi**2*Lm/(200.4/100)**2/9.8118-1)*100:+.2f} %)")

# --- 2. Metre from the pendulum and the litre cube ---------------------------------------
print("\nSection 2: the metre from a pendulum, the litre and the kilogram chain")
g=g_local(53.0,750)
Ls=g/math.pi**2
print(f" central Alberta (53 N, 750 m): g = {g:.4f} m/s2; seconds pendulum length {Ls:.4f} m")
print(f" if the pendulum length is used AS the unit of length, it is {(1-Ls)*100:.2f} % shorter than the 1 m of the old metric rule: 1 old metre = {1/Ls:.4f} pendulum lengths")
print(" so a community that builds a ruler 'one pendulum long' has a unit 0.59 percent short of the metre; scale volumes (cube of 1/10 of that unit) accordingly: a litre cube from that unit holds %.1f mL"%(1000*Ls**3))
print(" 1 L = 1000 cm3 = cube of 100 mm side; 1 mL = 1 cm3")
for u in (0.02,0.05,0.1):
    print(f"  100 mm cube side uncertainty {u} mm -> volume {3*u/100*100:.2f} % -> {1000*3*u/100:.2f} mL")

# --- 3. Calibrating a flask by weighing water ----------------------------------------------
a=[-3.983035,301.797,522528.9,69.34881,999.974950]
def rw(T): return a[4]*(1-(T+a[0])**2*(T+a[1])/(a[2]*(T+a[3])))
def rho_air(T,p_hPa,h_rel=0.5):
    # simplified CIPM-type: 0.34848 p - 0.009 h exp(0.061 t) / (273.15+t) (kg/m3, p hPa, h %)
    return (0.34848*p_hPa-0.009*h_rel*100*math.exp(0.0612*T))/(273.15+T)
print("\nSection 3: volume of a flask from the mass of water it holds")
T=18.0; p=925.0
rw_T=rw(T); ra=rho_air(T,p)
print(f" water at {T} C: {rw_T:.3f} kg/m3; air at {p} hPa {ra:.4f} kg/m3")
m_app=996.20   # g apparent mass of water in a flask with a brass set (8400) -> illustrative reading
rb=8000.0
Vt=m_app*(1-ra/rb)/(rw_T-ra)*1000.0/1000.0  # mass g, rho kg/m3 -> m3*1e3=L? compute below
V_L=m_app*1e-3*(1-ra/rb)/(rw_T-ra)  # m3
print(f" apparent water mass {m_app} g (weights density {rb:.0f}) -> V({T} C) = {V_L*1e6:.3f} mL")
# glass expansion to 20 C
for name,g_ in (("borosilicate (3x3.3e-6)",3*3.3e-6),("soda-lime (3x9e-6)",3*9e-6)):
    V20=V_L*1e6*(1+g_*(20-T))
    print(f"  at 20 C reference ({name}, gamma {g_:.2e}/K): {V20:.3f} mL")
# quick rule: mass of 1 mL water
print(" mass of 1.000 mL of water in air against 8000 kg/m3 weights, by temperature:")
for T in (5,10,15,18,20,25,30):
    r=rw(T); k=(r-ra)/(1-ra/8000.0)  # kg/m3 apparent
    print(f"  {T:2d} C: {k/1000:.5f} g/mL apparent ({(r)/1000:.5f} true density)")
# meniscus error
print(" meniscus reading error 1 mm in the neck:")
for d in (6,10,14,20,30):
    print(f"  neck {d} mm bore: {math.pi*(d/2)**2*1.0/1000:.3f} mL per mm of height")
# graduated scale: sensible reading
print(" burette of 10 mm bore: 1 mm of column = %.3f mL; reading to 0.5 mm = %.3f mL"%(math.pi*25/1000,math.pi*25/1000*0.5))
# bucket-steps
print(" tapered cup (frustum) volume: V = pi h (R^2 + R r + r^2)/3")
R,r,h=60.0,40.0,100.0
V=math.pi*h*(R*R+R*r+r*r)/3
print(f"  R={R} r={r} h={h} mm: {V/1000:.1f} mL; mark every {V/1000/10:.1f} mL not equally spaced -- calibrate by water in 10 portions")
# error 100 mL from 5 mL pipet jumps
print(" delivery by repeated 20.0 mL scoops, uncertainty 0.3 mL each: 10 scoops random sum %.2f mL, systematic sum %.1f mL"%(0.3*math.sqrt(10),0.3*10))

# --- 4. Length: rulers, Vernier, tape sag, Airy points, thermal --------------------------
print("\nSection 4: length")
print(" Vernier: 10 divisions spanning 9 mm gives 0.1 mm reading; 20 spanning 19 mm gives 0.05 mm")
print(" Airy (end standards, 0.2113 L from each end) and Bessel (line standards, 0.2203 L): values [UNVERIFIED recall]")
for L in (500,1000,2000):
    print(f"  rod {L} mm: Airy supports at {0.2113*L:.1f} mm from each end (spacing {0.5774*L:.0f}); Bessel {0.2203*L:.1f} mm")
# beam sag mid span for steel strip rod, simple supported; E=200e9 steel; wood 10e9
print(" self-weight sag of a simply supported bar: d = 5 w L^4/(384 E I)")
def sag(L,b,t,rho,E):
    w=rho*b*t*9.81; I=b*t**3/12
    return 5*w*L**4/(384*E*I)
for mat,rho,E in (("steel",7850,200e9),("pine",500,10e9),("brass",8500,100e9)):
    for L,b,t in ((1.0,0.020,0.005),(1.0,0.030,0.010)):
        print(f"  {mat:6s} {L} m x {b*1000:.0f} x {t*1000:.0f} mm bar, ends supported: sag {sag(L,b,t,rho,E)*1000:.3f} mm")
# tape sag
print(" steel tape in catenary: shortening correction C = w^2 L^3 / (24 P^2) (L span m, w weight per m in N, P pull in N)")
for L,w,P in ((30.0,0.15,50.0),(30.0,0.15,100.0),(10.0,0.15,50.0)):
    C=w*w*L**3/(24*P*P)
    print(f"  span {L} m, w {w} N/m, pull {P} N: correction {C*1000:.1f} mm ({C/L*100:.3f} %)")
# tape tension stretch
print(" tape stretch: dL = P L /(A E); steel tape 12 mm x 0.2 mm, E 200 GPa")
A=12e-3*0.2e-3
for P in (50,100):
    print(f"  pull {P} N on 30 m: stretch {P*30/(A*200e9)*1000:.1f} mm")
# cosine error
print(" cosine error (ruler tilted by angle): L_read - L_true = L(1/cos-1):")
for ang in (1,2,3,5):
    print(f"  {ang} deg tilt on 1000 mm: {1000*(1/math.cos(math.radians(ang))-1):.3f} mm")
# thermal on rod
print(" length change of a 1 m reference rod per degree:")
for mat,a in (("steel",12e-6),("brass",19e-6),("glass",9e-6),("pine",5e-6)):
    print(f"  {mat}: {a*1e6:.0f} um per m per C -> 20 C swing = {a*20*1000:.3f} mm per m")
# gauge-block wringing, parallelism
sizes=[1.005]+[round(1.01+0.01*k,2) for k in range(0,49)]+[0.5*k for k in range(1,50)]+[25.0,50.0,75.0,100.0]
from itertools import combinations
def stack(target):
    for n in range(1,5):
        for c in combinations(sizes,n):
            if abs(sum(c)-target)<1e-6: return c
    return None
print(" stacks from a standard-pattern 1.005 / 1.01..1.49 / 0.5..24.5 / 25..100 mm set (the pattern is recalled, UNVERIFIED):")
for t in (37.865,29.215,12.5,57.335):
    print(f"  {t} mm -> {stack(t)}")

# --- 5. Time: water clock ----------------------------------------------------------------------
print("\nSection 5: water clock (constant-head outflow clepsydra)")
g_=9.81
for h_mm,d_mm,Cd in ((100,1.0,0.6),(100,2.0,0.6),(50,1.0,0.6)):
    A=math.pi*(d_mm/2)**2*1e-6
    Q=Cd*A*math.sqrt(2*g_*h_mm/1000)
    print(f" head {h_mm} mm, orifice {d_mm} mm, Cd {Cd}: {Q*1e6:.3f} mL/s = {Q*1e6*3600/1000:.2f} L per hour")
# falling head vessel: head drops with time
print(" falling head: vessel area Av, orifice a; h(t) = (sqrt(h0) - Cd a sqrt(g/2) t/Av)^2")
Av=math.pi*(0.1/2)**2    # 100 mm diameter cylinder
a_=math.pi*(0.002/2)**2
Cd=0.6; h0=0.30
k=Cd*a_*math.sqrt(g_/2)/Av
t_empty=math.sqrt(h0)/k
print(f" 100 mm diameter cylinder, 2 mm orifice, h0 {h0*1000:.0f} mm: time to empty {t_empty:.0f} s = {t_empty/60:.1f} min")
for frac in (0.25,0.5,0.75):
    t=(math.sqrt(h0)-math.sqrt(h0*(1-frac)))/k
    print(f"  volume {frac*100:.0f} % out at {t:.0f} s ({t/t_empty*100:.0f} % of total time)")
print(" so marks on a falling-head vessel are NOT evenly spaced in time; make a constant-head overflow or calibrate against the pendulum")
# viscosity temperature
print(" water viscosity changes about 2 percent per C near 20 C (UNVERIFIED): a 10 C swing shifts a laminar-flow water clock by about 20 percent; use a sharp-edged orifice (turbulent) to cut this")
# clock vs sun
print(" solar noon-to-noon day varies from the mean by up to about 30 s over the year (UNVERIFIED); average 10 or more days")
mean=86400.0
for dev in (30,15,0):
    print(f"  a clock check against one noon with solar day off by {dev} s -> {dev/mean*100:.3f} % error")
# sundial / noon error from gnomon
print(" noon shadow of a 2 m pole at 53 N: Sun elevation at noon on Dec 21 = %.1f deg, Jun 21 = %.1f deg, equinox %.1f deg"%(90-53-23.44+0,90-53+23.44,90-53))
for el in (90-53-23.44,90-53,90-53+23.44):
    print(f"  elevation {el:.1f} deg: shadow length {2.0/math.tan(math.radians(el)):.2f} m")
# clock rate record
print(" clock rate: gain/loss per day from two noon checks; fractional rate r = (T_clock - 86400)/86400")
print("  example: clock shows 86460 s between noons -> r = %.3e, gains %.0f s/day"%(60/86400,60))
# half-hour glass: sand not needed
# sand/pendulum time of fall
print(" free fall time check: t = sqrt(2h/g): 1.0 m drop = %.3f s; 2.0 m = %.3f s; 10 m = %.3f s (no air drag)"%(math.sqrt(2/9.81),math.sqrt(4/9.81),math.sqrt(20/9.81)))
# pulse as a time source
print(" resting pulse is not a standard: 60-100 per minute (UNVERIFIED), varies 10-20 percent with exertion")
# --- 6. Combined budget for length of a water-cube vessel ---------------------------------
print("\nSection 6: error budget of a 1 L cube via rod, pendulum")
l_rod=0.05/1000  # rod uncertainty (m) from pendulum scaling 
for ptL in (0.001,0.0005,0.0002):
    print(f" rod scaled from pendulum with {ptL*100:.2f} % length uncertainty: side 100 mm -> {ptL*100:.2f} % ; volume {3*ptL*100:.2f} %; 1 L cube holds {1000*(1+3*ptL):.2f} mL max")
