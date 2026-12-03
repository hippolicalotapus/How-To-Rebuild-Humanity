"""A09 Vol09 Ch1 Parts 9-10 calculations: roasting stoichiometry, ore per kg iron, settling and
sluice (Ferguson-Church settling velocity, Manning flow, Shields threshold), crushing energy (Bond),
two-product washing balance, density sorting of scrap, lead melt energy, bog-iron area, SO2 dose and clearance.
Run: python3 a09_ore_prep_calc.py > a09_ore_prep_calc.out.txt
SOURCES: NIOSH IDLH page for SO2 (100 ppm; REL 2 ppm TWA, 5 ppm STEL; OSHA PEL 5 ppm), read 2026-12-03.
 Bond work index values (hematite 12.8 kWh/short ton; magnetite 10.0; quartz 13.6) from 911metallurgist.com table
 (secondary), read 2026-12-03. Atomic masses, mineral densities, Fe/Cu/Pb/Al densities, lead melt data and
 Ferguson-Church (2004) / Shields 0.05 / Manning n are RECALLED values, not re-read: marked UNVERIFIED.
No ore, sluice, crusher or room was tested."""
import math
P=print
Fe,O,C,H,S=55.845,15.999,12.011,1.008,32.06
M_FeOOH=Fe+2*O+H; M_Fe2O3=2*Fe+3*O; M_FeCO3=Fe+C+3*O; M_Fe3O4=3*Fe+4*O
checks=[]
def chk(name,ok):
    checks.append(ok); P(f"  CHECK {name}: {'PASS' if ok else 'FAIL'}")

P("== 1. Roasting stoichiometry (per kg of pure mineral)")
fe_goe=Fe/M_FeOOH; fe_sid=Fe/M_FeCO3; fe_hem=2*Fe/M_Fe2O3; fe_mag=3*Fe/M_Fe3O4
ret_goe=0.5*M_Fe2O3/M_FeOOH; ret_sid=0.5*M_Fe2O3/M_FeCO3
P(f"Fe fraction: goethite {fe_goe:.4f}, siderite {fe_sid:.4f}, hematite {fe_hem:.4f}, magnetite {fe_mag:.4f}")
P(f"mass left after roasting to Fe2O3: goethite {ret_goe:.4f} (loss {100*(1-ret_goe):.1f} %), siderite {ret_sid:.4f} (loss {100*(1-ret_sid):.1f} %)")
P("Dried bog iron nodule at 30 % Fe, rest inert silica/clay (ASSUMED), implied goethite content and roasted grade:")
for g in (0.25,0.30,0.40):
    x=g/fe_goe; mass_after=(1-x)+x*ret_goe; fe_after=g/mass_after
    P(f"  dried grade {g*100:.0f} % Fe -> {x*100:.1f} % goethite -> roasted mass {mass_after:.3f} per kg dried, roasted grade {fe_after*100:.1f} % Fe")
chk("goethite Fe 62.9 %",abs(fe_goe-0.6285)<0.001)
chk("hematite Fe 69.9 %",abs(fe_hem-0.6994)<0.001)

P("\n== 2. Prepared ore per kg of iron: ore = 1/(grade x recovery)  (bloomery recovery ASSUMED, 0.2-0.5)")
P("grade(Fe) | recovery 0.20 | 0.33 | 0.50   (kg ore per kg iron)")
for g in (0.25,0.30,0.40,0.55):
    P(f"  {g*100:.0f} %      | "+" | ".join(f"{1/(g*r):.1f}" for r in (0.20,0.33,0.50)))
P(f"Original Part 9.6 '10 kg ore per kg iron' is reproduced at 30 % Fe and recovery {1/(0.30*10):.2f}")
chk("10 kg ore/kg iron at 30 % Fe needs recovery 0.33",abs(1/(0.30*10)-0.3333)<1e-3)

P("\n== 3. Settling velocity (Ferguson-Church 2004 form, RECALLED, UNVERIFIED): w = R g D^2 / (C1 nu + sqrt(0.75 C2 R g D^3)), C1=18, C2=0.4 (sphere-like grains)")
g=9.81; rho_w=999.0; nu=1.14e-6   # water about 15 C
def w_fc(D,rs):
    R=(rs-rho_w)/rho_w
    return R*g*D*D/(18*nu+math.sqrt(0.75*0.4*R*g*D**3))
def w_stokes(D,rs): return (rs-rho_w)*g*D*D/(18*nu*rho_w)
dens={'quartz':2650.,'siderite':3960.,'goethite':3800.,'hematite':5260.,'magnetite':5170.,'pyrite':5010.,'gold':19300.}
P("D (mm) | "+" | ".join(f"{k} m/s" for k in ('quartz','siderite','hematite','magnetite','gold')))
for Dmm in (0.1,0.2,0.5,1,2,5,10):
    D=Dmm/1000
    P(f"  {Dmm:>4} | "+" | ".join(f"{w_fc(D,dens[k]):.3f}" for k in ('quartz','siderite','hematite','magnetite','gold')))
# consistency: at D=0.05 mm Stokes and FC agree within 15 %
chk("F-C ~ Stokes at 0.02 mm (quartz)",abs(w_fc(2e-5,2650)/w_stokes(2e-5,2650)-1)<0.05)
# equal-settling ratios
def esr(rh,rl,D_h):
    w=w_fc(D_h,rh)
    lo,hi=D_h,D_h*10
    for _ in range(80):
        mid=(lo+hi)/2
        (lo,hi)=(mid,hi) if w_fc(mid,rl)<w else (lo,mid)
    return lo/D_h
P("Equal-settling ratio (diameter of quartz that settles like a 0.2 mm / 1 mm grain of the heavy mineral):")
for k in ('hematite','magnetite','pyrite'):
    P(f"  {k}: 0.2 mm -> quartz {esr(dens[k],2650,2e-4):.2f}x ; 1 mm -> quartz {esr(dens[k],2650,1e-3):.2f}x   (Stokes limit {math.sqrt((dens[k]-1000)/(2650-1000)):.2f}x, Newton limit {(dens[k]-1000)/(2650-1000):.2f}x)")
P("Gold 0.2 mm vs quartz: {:.2f}x".format(esr(19300,2650,2e-4)))
chk("magnetite/quartz ratio between Stokes and Newton limits",1.58<esr(5170,2650,5e-4)<2.54)

P("\n== 4. Sluice: Manning flow, bed shear, Shields threshold (n 0.020 smooth wood, 0.040 with cleats: ASSUMED; Shields 0.05: RECALLED)")
b=0.35; slope=1/12
P(f"width {b} m, slope 1 in 12 = {slope:.4f}")
P("depth cm | n | V m/s | Q L/s | Q L/min | shear Pa | d_crit quartz mm | d_crit magnetite mm")
rows=[]
for n in (0.020,0.040):
    for hcm in (1,2,3,5):
        h=hcm/100; A=b*h; Pw=b+2*h; R=A/Pw
        V=R**(2/3)*slope**0.5/n; Q=V*A*1000; tau=rho_w*g*R*slope
        dq=tau/(0.05*g*(2650-rho_w))*1000; dm=tau/(0.05*g*(5170-rho_w))*1000
        rows.append((n,hcm,V,Q,tau,dq,dm))
        P(f"  {hcm:>3}    | {n:.3f} | {V:.2f} | {Q:.1f} | {Q*60:.0f} | {tau:.1f} | {dq:.1f} | {dm:.1f}")
r=[x for x in rows if x[0]==0.020 and x[1]==2][0]
chk("2 cm, n 0.02: V about 1.0 m/s",abs(r[2]-0.99)<0.03)
P("Slope 1 in 15 and 1 in 10, 2 cm depth, n 0.04 (cleated):")
for s_ in (1/15,1/12,1/10):
    h=0.02; A=b*h; R=A/(b+2*h); V=R**(2/3)*s_**0.5/0.04; tau=rho_w*g*R*s_
    P(f"  1 in {1/s_:.0f}: V {V:.2f} m/s, Q {V*A*1000:.1f} L/s, shear {tau:.1f} Pa, d_crit quartz {tau/(0.05*g*(2650-rho_w))*1000:.1f} mm, magnetite {tau/(0.05*g*(5170-rho_w))*1000:.1f} mm")
P("Water for a 4 h sluicing session at 2 cm / n 0.04 / 1 in 12 (if never recycled):")
rr=[x for x in rows if x[0]==0.040 and x[1]==2][0]
P(f"  {rr[3]:.1f} L/s x 4 h = {rr[3]*3600*4/1000:.0f} m3 ; with 90 % recycled via settling pits, fresh water {0.1*rr[3]*3600*4/1000:.0f} m3")
P("Feed rate (shovelled solids, ASSUMED 2 % by volume of flow at 2 cm): {:.2f} L/s of solids".format(rr[3]*0.02))

P("\n== 5. Crushing energy, Bond: W = 10 Wi (1/sqrt(P80) - 1/sqrt(F80)), P in micrometres, Wi kWh/short ton -> x1.1023 for kWh/tonne")
def bond(Wi,F,Pp): return 10*Wi*(1/math.sqrt(Pp)-1/math.sqrt(F))*1.1023
P("Wi hematite 12.8, magnetite 10.0, quartz 13.6 kWh/short ton (secondary table)")
P("F80 mm -> P80 mm | hematite kWh/t | magnetite kWh/t")
for F,Pp in ((25,6),(25,2),(6,2),(6,0.5)):
    P(f"  {F:>3} -> {Pp:<4} | {bond(12.8,F*1000,Pp*1000):.2f} | {bond(10.0,F*1000,Pp*1000):.2f}")
W=bond(12.8,25000,2000)
P(f"Hand crushing 25 -> 2 mm, hematite: {W:.2f} kWh/t = {W*1000:.0f} Wh/t.")
P("Labour hours per tonne = W(Wh/t) / (hand output W x useful fraction). Hand output 100 W, useful fraction ASSUMED 0.02/0.05/0.10:")
for eta in (0.02,0.05,0.10):
    P(f"  eta {eta:.2f}: {W*1000/(100*eta):.0f} h per tonne  ({W*1000/(100*eta)/8:.0f} eight-hour days)")
W2=bond(12.8,25000,6000)
P(f"Stopping at pea size (P80 6 mm): {W2:.2f} kWh/t -> at eta 0.05, {W2*1000/(100*0.05):.0f} h/t")
P("Stamp: 50 kg, lift 0.25 m, 30 blows/min -> input power = m g h f:")
Pin=50*g*0.25*30/60; P(f"  {Pin:.0f} W input per stamp; useful fraction ASSUMED 0.03-0.10 -> throughput kg/h at 25->2 mm hematite:")
for eta in (0.03,0.10):
    P(f"  eta {eta:.2f}: {Pin*eta/(W*1000)*1000:.1f} kg/h per stamp ({Pin*eta/(W*1000)*1000*8:.0f} kg per 8 h)")
chk("Bond 25->2 mm hematite about 2.26 kWh/t",abs(W-2.26)<0.05)

P("\n== 6. Two-product washing balance (feed f, concentrate c, tails t, % Fe)")
f_,c_,t_=30.0,50.0,12.0
K=(c_-t_)/(f_-t_); Rc=c_*(f_-t_)/(f_*(c_-t_))
P(f"f={f_}, c={c_}, t={t_}: ratio of concentration {K:.2f} (kg feed per kg concentrate), recovery of Fe {Rc*100:.1f} %, mass to concentrate {100/K:.1f} %")
P("per 1000 kg feed: concentrate {:.0f} kg, tails {:.0f} kg, Fe in = {:.0f}, Fe in conc = {:.0f}, Fe in tails = {:.0f}".format(1000/K,1000-1000/K,10*f_,10*c_/K,10*t_*(1-1/K)))
chk("Fe balance closes",abs(10*f_-(10*c_/K+10*t_*(1-1/K)))<1e-9)
P("Sensitivity (conc 50, tails varied):")
for t in (8,12,16,20):
    k=(c_-t)/(f_-t); P(f"  tails {t:>2} % Fe: K {k:.2f}, recovery {c_*(f_-t)/(f_*(c_-t))*100:.1f} %")

P("\n== 7. Density sorting of scrap by water displacement; rho = m/V")
tab={'aluminium':2.70,'zinc':7.14,'tin':7.29,'iron/steel':7.87,'brass (approx)':8.5,'copper':8.96,'lead':11.34}
for k,v in tab.items(): P(f"  {k}: {v} g/cm3 (RECALLED handbook values)")
m,V=200.0,22.3; rho=m/V
P(f"Worked: m {m} g, displacement {V} mL -> {rho:.2f} g/cm3 (copper 8.96)")
for dm,dV in ((2,1.0),(1,0.5),(5,2.0)):
    e=rho*math.sqrt((dm/m)**2+(dV/V)**2)
    P(f"  balance +/-{dm} g and volume +/-{dV} mL: rho = {rho:.2f} +/- {e:.2f}")
chk("copper example 8.97",abs(rho-8.97)<0.01)
P("Smallest piece to separate copper (8.96) from brass (8.5) at 1 sigma each: need error < 0.23 g/cm3 -> volume error 1 mL needs V >= {:.0f} mL".format(rho/0.23*1.0))
P("(brass vs copper at 8.5 vs 8.96 overlap with alloy variation; colour and use are better tests)")

P("\n== 8. Lead melting energy (cp 0.129 kJ/kg/K, latent 23 kJ/kg, melt 327.5 C: RECALLED, UNVERIFIED)")
for mk in (2,5,10):
    E=mk*(0.129*(350-15)+23); P(f"  {mk} kg from 15 to 350 C: {E:.0f} kJ; dry wood 15.5 MJ/kg at 5 % into pot -> {E/1000/(15.5*0.05):.2f} kg wood")
P("(5 % is ASSUMED open-fire efficiency; wet scrap or wet mould adds water-flash risk, not computed.)")

P("\n== 9. Bog iron: area to supply a year of iron (all inputs ASSUMED)")
iron=200.0; grade=0.30; rec=0.33
ore=iron/(grade*rec); P(f"{iron:.0f} kg iron/yr at {grade*100:.0f} % Fe, recovery {rec} -> {ore:.0f} kg dried ore")
dens_layer=600.0; thick=0.10
area=ore/(dens_layer*thick); P(f"layer {thick} m thick holding {dens_layer:.0f} kg dried nodules/m3 -> {area:.0f} m2 stripped per year")
for T in (10,20,50):
    P(f"  regrowth {T} yr (ASSUMED; Original says years to decades) -> {area*T:.0f} m2 of fen needed in rotation")

P("\n== 10. Burning sulphur in a closed room: SO2 concentration and clearance (20 C molar volume 24.04 L/mol)")
Vm=24.04; M_SO2=S+2*O
def ppm(mass_g,room_m3): return mass_g*(M_SO2/S)/M_SO2*Vm/(room_m3*1000)*1e6
P(f"1 g S in 1 m3 -> {ppm(1,1):.0f} ppm SO2 if all burns and none is lost")
room=50.0
P(f"Room {room:.0f} m3 (4 x 5 x 2.5):")
for mg in (1,10,50,100):
    P(f"  {mg:>3} g S -> {ppm(mg,room):.0f} ppm  ({ppm(mg,room)/100:.1f} x IDLH 100 ppm)")
P("Smallest mass of sulphur in this room that stays under NIOSH STEL 5 ppm: {:.2f} g; under REL 2 ppm: {:.2f} g".format(5/ppm(1,room),2/ppm(1,room)))
P("Clearance time t = ln(C0/C)/ACH (well mixed, no sorption; ACH values ASSUMED): hours from 150 ppm (10 g S) to 2 ppm")
for ach in (0.5,2,5,10):
    P(f"  {ach:>4} air changes/h: {math.log(150/2)/ach:.1f} h ; from 750 ppm (50 g): {math.log(750/2)/ach:.1f} h")
chk("1 g S per m3 = 750 ppm",abs(ppm(1,1)-750)<2)
chk("ln(75)/5 = 0.86 h",abs(math.log(75)/5-0.8634)<0.001)
P("\nSUMMARY: {} checks, {} pass, {} fail".format(len(checks),sum(checks),len(checks)-sum(checks)))
