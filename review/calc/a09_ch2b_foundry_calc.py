"""A09 Vol09 Ch2 Part 3 and R6 (foundry: patterns, moulds, melting, casting) calculations.
Run: python3 a09_ch2b_foundry_calc.py  (output saved as a09_ch2b_foundry_calc.out.txt)
STATUS: no outside page fetched this run. Densities, specific heats, latent heats, shrinkage,
Chvorinov B, wood movement and emissivity are RECALLED textbook-type values (labelled) or ASSUMED.
Nothing here was tested on a real mould or melt.
"""
import math
P=print
g=9.81
def chk(name,val,lo,hi):
    ok=lo<=val<=hi
    P(f"   CHECK {name}: {val:.4g} in [{lo},{hi}] -> {'ok' if ok else 'FAIL'}")
    assert ok,name

P("== 1. PATTERN ALLOWANCES (Original Part 3.2, R6.1, R6.2)")
shr={"aluminium":1.3,"bronze":1.5,"brass":1.5,"grey iron":1.0,"cast steel":2.0}
P("A. Pattern size for a 200 mm finished dimension (add shrink %), and shrink-rule length for a nominal 1000 mm")
for m,s in shr.items():
    P(f"   {m:11s} shrink {s:.1f} %  200 mm -> {200*(1+s/100):.2f} mm   rule: 1000 nominal marked at {1000*(1+s/100):.1f} mm")
P("   NOTE 1/100 vs 1/99: a rule long by 1 %% (x1.01) differs from dividing by 0.99 by %.3f mm on 200 mm" % (200/0.99-200*1.01))
P("B. Draft: offset per 100 mm height = 100*tan(angle)")
for a in (1,1.5,2,3):
    P(f"   {a} deg -> {100*math.tan(math.radians(a)):.2f} mm per 100 mm")
P("   rim 32 mm deep at 2 deg: %.2f mm at the parting plane (Original: about 1.1)"%(32*math.tan(math.radians(2))))
P("C. Pulley 200 x 60 x 25 (R6.1)")
rimOD=200+2*3; width=60+2*2
P(f"   machined OD {rimOD} mm -> pattern {rimOD*1.01:.2f} mm; width {width} (2 mm each face) -> pattern {width*1.01:.2f} mm; hub OD 50+2*0? Original 50 -> {50*1.01:.2f}")
core=19*1.01
P(f"   bore: cast 19 mm leaves {(25-19)/2:.1f} mm per side to bore; core diameter {core:.2f} mm")
chk("pattern rim",rimOD*1.01,208.0,208.2); chk("pattern width",width*1.01,64.6,64.7); chk("core",core,19.19,19.2)
P("D. Handwheel 150 (R6.2)")
P(f"   rim OD 150+6 = 156 -> {156*1.01:.2f} mm; bore cast 14 mm core {14*1.01:.2f} mm; finish bore 20: {(20-14)/2:.1f} mm per side")

P("\n== 2. WEIGHT CHECKS (cast iron 7.2 g/cm3, RECALLED; Original R6.1 'total about 3.1 kg')")
rho_i=7.2e-3 # kg/cm3 -> use g/cm3*1e-3 per cm3 = kg
def annulus(Do,Di,L): return math.pi/4*(Do**2-Di**2)*L/1000  # cm3 (mm^3/1000)
rim=annulus(200,184,60); hub=annulus(50,25,60)
# spokes: elliptical 20x10 at hub, 16x8 at rim, length from hub OD radius 25 to rim inner radius 92
Lsp=92-25; a_h=math.pi/4*20*10; a_r=math.pi/4*16*8
spokes=4*(a_h+a_r)/2*Lsp/1000
P(f"   rim {rim:.0f} cm3 = {rim*rho_i:.2f} kg; hub {hub:.0f} cm3 = {hub*rho_i:.2f} kg; spokes (avg section, length {Lsp} mm) {spokes:.0f} cm3 = {spokes*rho_i:.2f} kg")
tot=(rim+hub+spokes)*rho_i
P(f"   finished (machined bore 25) total {tot:.2f} kg (crown ignored); Original 3.1 kg")
# as-cast with 19 bore and allowances
hub_c=annulus(50,19,64); rim_c=annulus(206,184,64)
P(f"   as-cast (machining allowance 3 mm on the rim OD only, so the as-cast rim wall is 8+3 = 11 mm; rim ID stays 184; width 64; hub 50 x 64; bore 19): rim {rim_c*rho_i:.2f}, hub {hub_c*rho_i:.2f}")
tot_c=(rim_c+hub_c+spokes)*rho_i
P(f"   as-cast casting weight about {tot_c:.2f} kg")
chk("pulley finished kg",tot,2.8,3.2)
for y in (0.55,0.65,0.70):
    pass
P("   pour weight with gating+risers adding 40-70 %%: %.1f to %.1f kg (Original: about 5 kg, taken from the FINISHED 3.1 kg)"%(tot_c*1.4,tot_c*1.7))
pour_mid=tot_c*1.55
P(f"   as-cast / finished weight = {tot_c/tot:.2f}; Original pour weight low by {100*(1-5.0/(tot_c*1.4)):.0f} to {100*(1-5.0/(tot_c*1.7)):.0f} % ; working pour weight used below {pour_mid:.1f} kg")
chk("as-cast kg",tot_c,3.9,4.3)
yield_lo,yield_hi=1/1.7,1/1.4
P(f"   casting yield (casting/poured) {yield_lo:.2f} to {yield_hi:.2f}")
# handwheel
hw_rim=annulus(156,140,12); hw_hub=annulus(30+2,14,25); hw_sp=3*10*6*(78-16)/1000*0.8 # elliptic-ish 0.785
hw_sp=3*(math.pi/4*10*6)*(70-16)/1000
hwt=(hw_rim+hw_hub+hw_sp)*rho_i
P(f"   handwheel (as cast approx): rim {hw_rim*rho_i:.2f} + hub {hw_hub*rho_i:.2f} + spokes {hw_sp*rho_i:.2f} = {hwt:.2f} kg; poured at +40..70 %: {hwt*1.4:.2f} to {hwt*1.7:.2f} kg (Original: 0.7)")
chk("handwheel pour kg lo",hwt*1.4,0.4,0.9)
P("   melt loss and charge: iron melt loss 3-5 %% (ASSUMED): charge for %.1f kg poured = %.2f to %.2f kg"%(pour_mid,pour_mid/0.97,pour_mid/0.95))

P("\n== 3. WOOD PATTERN MOVEMENT (pine, tangential, RECALLED ~0.20-0.25 % per 1 % moisture change)")
for beta in (0.20,0.25):
    for dm in (2,4,6):
        d=208*beta/100*dm
        P(f"   board 208 mm wide, beta {beta} %/%MC, MC swing {dm} %: {d:.2f} mm  = {100*d/208:.2f} % of the width (iron shrink allowance is 1 %)")
P("   conclusion: a pattern that swings 4-6 %MC across the width can move more than the whole shrink allowance; season, seal, laminate")

P("\n== 4. MELTING ENERGY (ideal, per kg metal; RECALLED cp, latent, melt points) and fuel")
metals={ # name: (cp_solid, Tm, latent kJ/kg, cp_liquid, Tpour)
 "aluminium":(0.95,660,397,1.08,740),
 "bronze 88/12":(0.38,1000,190,0.42,1150),
 "brass 65/35":(0.39,920,160,0.42,1000),
 "grey iron":(0.75,1180,230,0.85,1370)}
Ech=29.0  # MJ/kg charcoal ASSUMED recalled
rows={}
for n,(cs,Tm,L,cl,Tp) in metals.items():
    e=(cs*(Tm-20)+L+cl*(Tp-Tm))/1000
    rows[n]=e
    P(f"   {n:13s} ideal {e:.2f} MJ/kg (heat {cs*(Tm-20):.0f} + latent {L} + superheat {cl*(Tp-Tm):.0f} kJ/kg)")
    for eta in (0.04,0.08,0.15):
        P(f"       furnace efficiency {eta*100:4.0f} %: {e/eta/Ech:.2f} kg charcoal per kg metal")
chk("Al ideal",rows["aluminium"],1.0,1.3); chk("iron ideal",rows["grey iron"],1.2,1.5)
P("   batch: %.1f kg of iron poured (+ melt loss 4 %%) = %.1f kg; at 8 %% efficiency: %.1f kg charcoal; at 4 %%: %.1f kg"%(pour_mid,pour_mid/0.96,pour_mid/0.96*rows['grey iron']/0.08/Ech,pour_mid/0.96*rows['grey iron']/0.04/Ech))
P("   batch: 3 kg aluminium at 8 %%: %.1f kg charcoal; 10 kg bronze at 8 %%: %.1f kg"%(3*rows['aluminium']/0.08/Ech,10*rows['bronze 88/12']/0.08/Ech))

P("\n== 5. COPE UPLIFT (metallostatic force) = rho_m g h A_projected; plus core buoyancy")
rho_m={"aluminium":2.38e3,"bronze":8.0e3,"grey iron":6.9e3}  # liquid densities, RECALLED approx
Aproj=math.pi/4*0.208**2
P(f"   pulley projected area on parting plane (OD 208): {Aproj*1e4:.0f} cm2")
for m in ("grey iron","bronze","aluminium"):
    for h in (0.10,0.15,0.25):
        F=rho_m[m]*g*h*Aproj
        P(f"   {m:10s} head {h*100:.0f} cm above cavity top: force {F:.0f} N = {F/g:.1f} kgf")
sand=1600.0
cope_sand=0.30*0.30*0.10*sand - (Aproj*0.032*sand)  # cope 300x300x100 less cavity half-depth 32 mm
P(f"   cope 300 x 300 x 100 mm rammed sand {0.3*0.3*0.1*sand:.1f} kg (less cavity share ~{Aproj*0.032*sand:.1f} kg) = {cope_sand:.1f} kg; plus flask wood ~3 kg ASSUMED")
F_iron=rho_m['grey iron']*g*0.15*Aproj
need=F_iron/g-cope_sand-3
P(f"   iron, 15 cm head: extra weight needed about {max(need,0):.1f} kg (with safety factor 1.5 on force: {max(1.5*F_iron/g-cope_sand-3,0):.1f} kg)")
P("   rule: weight (kgf) >= 1.5 x rho_m*h*A/1; run-out gives a mould with a thin fin or a lost pour")
chk("iron cope force kgf",F_iron/g,30,40)
# core buoyancy per core
Vc=math.pi/4*1.92**2*6.46
P(f"   bore core in the casting length: {Vc:.1f} cm3; net buoyancy (iron 6.9 - core 1.5) = {(6900-1500)*g*Vc*1e-6:.2f} N ({(6900-1500)*Vc*1e-6:.3f} kgf): held by the two core prints")
# larger core for a cylinder bore 80 mm dia x 150 mm long
Vc2=math.pi/4*8**2*15
P(f"   80 mm x 150 mm core: {Vc2:.0f} cm3, buoyancy {(6900-1500)*g*Vc2*1e-6:.0f} N = {(6900-1500)*Vc2*1e-6:.1f} kgf; needs prints or chaplets")

P("\n== 6. GATING AND POUR TIME")
def vel(h,cd): return cd*math.sqrt(2*g*h)
Vp=pour_mid/6.9e3   # m3 of iron poured (pour_mid kg)
for cd in (0.5,0.8):
    for A_cm2 in (0.8,1.2,2.0):
        v=vel(0.15,cd); Q=A_cm2*1e-4*v
        P(f"   Cd {cd}  choke {A_cm2} cm2 head 15 cm: v {v:.2f} m/s flow {Q*1e3:.2f} L/s -> pour {pour_mid:.1f} kg iron in {Vp/Q:.1f} s")
P("   sprue bottom (choke) diameter for 1.2 cm2: %.1f mm"%(2*math.sqrt(1.2/math.pi)*10))
P("   rule from Original: runner area about equal to sprue bottom area (1:1:1 ratio is the non-pressurised alternative 1:2:2 with runner and ingate larger)")
# Sprue taper: velocity increases with depth; area for constant flow ratio sqrt(h1/h2)
h1,h2=0.02,0.15
P(f"   sprue taper: top (head 2 cm, in basin) to bottom (head 15 cm): area ratio top/bottom for constant flow = sqrt({h2}/{h1}) = {math.sqrt(h2/h1):.2f}; if the sprue is a straight tube, metal pulls away from the wall (air aspiration)")
P("   Reynolds-free note: free fall of metal over a 15 cm gives v = %.2f m/s without friction"%math.sqrt(2*g*0.15))

P("\n== 7. SOLIDIFICATION TIME (Chvorinov t = B M^2, M = V/A cooling surface, cm) and riser tests")
def mod_plate(t): return t/2/10  # cm; t mm plate cooled both faces
def cyl(D,L,Di=0): # mm, returns V,A in mm
    V=math.pi/4*(D**2-Di**2)*L
    A=math.pi*D*L+2*math.pi/4*(D**2-Di**2)+(math.pi*Di*L if Di else 0)
    return V,A
for B in (2.0,4.0):
    P(f" B = {B} min/cm2 (ASSUMED range for iron in green sand, RECALLED)")
    for nm,M in (("thin 8 mm plate/spoke",mod_plate(8)),("pulley rim AS CAST 11 mm",mod_plate(11)),("handwheel rim 8 mm",mod_plate(8)),("spoke 16x8 section (4 faces)",(16*8/(2*(16+8)))/10),("wall 12 mm",mod_plate(12)),("bed web 25 mm",mod_plate(25))):
        P(f"   {nm:22s} M={M:.2f} cm  t_solid = {B*M*M*60:.0f} s")
Vh,Ah=cyl(50,60,19); Vs,As=cyl(50,60,0)
Mh=Vh/Ah/10; Ms=Vs/As/10
P(f"   hub (50 x 60, bore 19): V {Vh/1000:.1f} cm3, A {Ah/100:.1f} cm2, M = {Mh:.2f} cm ; solid hub M = {Ms:.2f} cm")
for B in (2.0,4.0):
    P(f"   hub t_solid B {B}: {B*Mh*Mh*60:.0f} s ({B*Mh*Mh:.1f} min)")
P("   Riser test 1 (modulus): riser must freeze later: M_riser >= 1.2 M_section. Cylinder riser H = D (top and side cooled; neck contact ignored): M_r = D/5")
for D in (33,35,40,50):
    Mr=D/5/10
    P(f"   riser D=H={D} mm: M_r {Mr:.2f} cm ; ratio to hub {Mr/Mh:.2f} (need >= 1.2)")
D_need=1.2*Mh*10*5
P(f"   riser diameter for modulus rule: {D_need:.1f} mm = {D_need/50:.2f} x hub OD (Original: 2/3 = 0.67 x)")
P("   Riser test 2 (feed volume): feed need = volumetric shrink x V_section; sand riser delivers about 14 % of its volume (RECALLED)")
shrinkV={"aluminium":6.6,"bronze":6.0,"brass":5.5,"grey iron":1.0}
for m,s in shrinkV.items():
    need=Vh/1000*s/100
    Vr=need/0.14
    Dr=(4*Vr/math.pi)**(1/3)*10 # H=D
    P(f"   {m:10s} shrink {s} %: feed {need:.1f} cm3 -> riser volume {Vr:.0f} cm3 -> D=H {Dr:.0f} mm ({Dr/50:.2f} x hub OD)")
P("   grey iron: graphite forms on freezing and offsets most shrink, so a small riser or a hot-spot pad is enough; non-ferrous hubs need the larger riser or the rim and spokes must feed them (RECALLED)")
chk("hub modulus",Mh,0.5,0.7)

P("\n== 8. MOULDING SAND")
flask=(0.30,0.30,0.20)
Vf=flask[0]*flask[1]*flask[2]
P(f"   flask 300 x 300 x (100+100) mm: {Vf*1e3:.0f} L, rammed sand {Vf*sand:.1f} kg less cavity")
P(f"   minimum sand wall around the cavity 30-40 mm: a 208 mm pulley needs a flask >= {208+2*30} to {208+2*40} mm inside; 300 mm gives {(300-208)/2:.0f} mm")
mix=100.0
for clay,w in ((8,3),(10,4),(12,5)):
    P(f"   per {mix:.0f} kg: sand {mix*(100-clay-0)/100:.0f} kg + clay {clay} kg (dry basis) + water {w} kg (3-5 %) ; plus coal-dust facing for iron 2-5 %")
P("   moisture check by drying: 200 g green sand dried to 190 g -> %.1f %% water (wet basis); to dry basis %.1f %%"%(100*(200-190)/200,100*(200-190)/190))
# steam in the face skin
A_cav=2*Aproj+math.pi*0.208*0.064
skin=A_cav*0.005*sand
water=skin*0.04
steam=water*1.696 # m3 per kg at 100 C, 1 atm
P(f"   cavity face area ~{A_cav*1e4:.0f} cm2; 5 mm skin sand {skin:.2f} kg holds {water*1000:.0f} g water at 4 %; at 100 C that is {steam*1000:.0f} L of steam (1.70 m3/kg)")
P("   vent: that gas (and air in the cavity, %.1f L plus core gas) must leave in seconds; a 3 mm vent wire hole is 7 mm2: vent about every 25 mm over the cavity top"%(Aproj*0.064*1e3))
P("   gas out of cavity per hole, 20 holes of 3 mm = %.0f mm2; velocity for 60 L over 10 s = %.1f m/s"%(20*7.07,0.06/10/(20*7.07e-6)))

P("\n== 9. LADLE TEMPERATURE LOSS (radiation from the open surface only)")
sig=5.67e-8
for eps in (0.3,0.5,0.7):
    for T in (1370,):
        Tk=T+273.15
        for mass,Ao in ((5.0,0.010),(20.0,0.025)):
            q=eps*sig*(Tk**4-300**4)*Ao # W
            dTdt=q/(mass*0.85e3)
            P(f"   eps {eps} T {T} C ladle {mass:.0f} kg iron, open area {Ao*1e4:.0f} cm2: loss {q/1000:.2f} kW, {dTdt:.2f} K/s = {dTdt*60:.0f} K/min (surface only; wall losses and skin add)")
P("   a slag cover typically cuts radiation by half or more (ASSUMED); pre-heated ladle adds no wall pull-down (cold ladle wall can take 50-100 K in a few seconds, ASSUMED)")
P("   available superheat for a thin rim: pour 1,370 minus liquidus (grey iron about 1,180-1,200) = %d K" % (1370-1190))
tt=5*0.85e3*0 # placeholder

P("\n== 10. ALLOY CHARGE ARITHMETIC")
def charge(target_frac_minor,loss_minor,melt_kg):
    # need final mass M with minor fraction f: minor in charge = f*M/(1-loss_minor)
    minor=target_frac_minor*melt_kg/(1-loss_minor)
    return minor
# bronze 12 % Sn, tin loss 2 %, 10 kg of finished metal; copper loss 1 %
M=10.0
sn=charge(0.12,0.02,M); cu=0.88*M/(1-0.01)
P(f"   10 kg of 88/12 bronze: charge tin {sn:.2f} kg, copper {cu:.2f} kg (losses 2 % of tin, 1 % of copper, ASSUMED); total charge {sn+cu:.2f} kg")
zn=charge(0.35,0.08,M); cu2=0.65*M/(1-0.01)
P(f"   10 kg of 65/35 brass: charge zinc {zn:.2f} kg (8 % loss ASSUMED), copper {cu2:.2f} kg; total {zn+cu2:.2f} kg; zinc added last at about {1000}C is over its boiling point (907 C): fume")
rho_cu,rho_sn,rho_zn=8.96,7.31,7.14
def ideal(w1,r1,r2): return 1/(w1/r1+(1-w1)/r2)
P(f"   ideal-mix density 88/12 bronze {ideal(0.88,rho_cu,rho_sn):.2f} g/cm3; 65/35 brass {ideal(0.65,rho_cu,rho_zn):.2f} g/cm3 (handbook about 8.4-8.5, so ideal mixing under-reads by about 3 %)")
P("   density sorts families (Al 2.7, brass 8.4-8.5, bronze 8.7-8.9, copper 8.9-9.0, iron 7.2-7.9, lead 11.3) but cannot give a composition to +-1 %")
P("   aluminium: 3 kg casting, gating and risers +50 %%, melt loss 3-5 %% (ASSUMED): charge %.1f to %.1f kg"%(3*1.5/0.97,3*1.5/0.95))

P("\n== 11. PRODUCTION PLAN FOR ONE CUPOLA OR CRUCIBLE HEAT")
for heat in (20,50,100):
    n=heat*0.96/pour_mid
    P(f"   heat of {heat} kg iron (4 pct loss): enough for {n:.1f} pulley moulds of {pour_mid:.1f} kg poured (~4 minutes pour interval = ~{n*4:.0f} min of ladle work)")
P("   moulds must be CLOSED and weighted before the metal is tapped; at 45-90 min of two people's time per mould (ASSUMED) a heat of 20 kg needs 3 moulds = 2-5 person-hours before lighting")
P("   sand per heat: 3 flasks x about %.0f kg = %.0f kg, mostly reused after re-tempering"%(Vf*sand,3*Vf*sand))

P("\nALL CHECKS PASSED")
