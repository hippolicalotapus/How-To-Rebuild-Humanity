# C09 Ch1 flood calculations. Run: python3 review/calc/C09_flood_calc.py
import math
g=9.80665; rho=1000.0; rho_sea=1025.0
def DF(d): return 0.5 if d<=0.25 else 1.0          # FD2320 default debris factor (as read in Table 4 of the note)
def HR(d,v,df=None): return d*(v+0.5)+(DF(d) if df is None else df)
def cls(h): return "low" if h<0.75 else "some" if h<=1.25 else "most" if h<=2.0 else "all"
print("H1 hazard rating HR=d(v+0.5)+DF ; check against FD2320 Table 4 entries")
# (d, v, value printed in FD2320 Table 4 as extracted 2026-12-04). Note: the table's row labelled 0.3 m/s
# reproduces only if v=0.25 (0.25*(0.25+0.5)=0.1875 -> 0.69); logged as C-C09-1.
for d,v,src in ((0.5,1.0,1.75),(1.0,1.0,2.50),(0.25,0.25,0.69),(0.3,0.0,1.15),(1.5,2.0,4.75),(2.0,0.0,2.0),(2.0,2.0,6.0),(0.05,0.0,0.53),(0.1,0.1,0.56),(0.8,1.5,2.60)):
    h=HR(d,v); assert abs(h-src)<0.0051 or abs(h-src)<0.01, (d,v,h,src)
    print(" d",d,"v",v,"HR",round(h,3),"table",src,"OK",cls(h))
print("\nH2 table HR rows v=velocity, cols d (m)")
ds=[0.1,0.25,0.3,0.5,0.75,1.0,1.5,2.0]
print(" v\\d",ds)
for v in (0,0.5,1,1.5,2,3):
    print(" ",v,[round(HR(d,v),2) for d in ds])
print("\nH3 depth at which HR reaches 0.75, 1.25, 2.0 for v (DF by depth rule)")
for v in (0,0.5,1,2):
    row=[]
    for lim in (0.75,1.25,2.0):
        sol=None
        for i in range(1,3001):
            d=i/1000
            if HR(d,v)>=lim: sol=d;break
        row.append(sol)
    print(" v",v,row)
print("\nV1 float velocity: surface v 1.2 m/s, mean factor 0.85 ASSUMED ->",round(1.2*.85,3),"m/s; 10 m in 8.3 s ->",round(10/8.3,3),"m/s")
print("\nM1 Manning Q=(1/n)A R^(2/3) S^(1/2); channel trapezoid b=8 m, side slope 2H:1V, depth y")
def manning(n,b,z,y,S):
    A=(b+z*y)*y; P=b+2*y*math.sqrt(1+z*z); R=A/P; v=(1/n)*R**(2/3)*S**0.5; return A,P,R,v,v*A
for y in (1.0,2.0,3.0):
    A,P,R,v,Q=manning(0.035,8,2,y,0.001)
    print(" y",y,"A %.2f P %.2f R %.3f v %.3f Q %.2f"%(A,P,R,v,Q), "HR(v) at that depth:",round(HR(y,v),2))
print(" n sensitivity at y=2: n 0.025/0.035/0.05 ->",[round(manning(n,8,2,2,0.001)[4],1) for n in (0.025,0.035,0.05)])
print("\nT1 rise warning: stage 1.20 m at 06:00, 1.56 m at 09:00 -> rate",round((1.56-1.20)/3,3),"m/h ; bank/threshold 2.40 m reached in",round((2.40-1.56)/((1.56-1.20)/3),1),"h after 09:00")
print("\nF1 hydrostatic force per m width F=0.5 rho g h^2 ; centre at h/3 from base")
for h in (0.3,0.6,0.9,1.2,1.5):
    print(" h",h,"F/m = %.0f N/m"%(0.5*rho*g*h*h)," door 0.9 m wide: %.0f N (= %.0f kgf)"%(0.5*rho*g*h*h*0.9,0.5*rho*g*h*h*0.9/g)," at",round(h/3,2),"m")
print(" seawater h=0.6, door 0.9: %.0f N"%(0.5*rho_sea*g*0.36*0.9))
print(" pressure at depth 1 m:",round(rho*g*1/1000,2),"kPa; FEMA table 62.4 lb/ft2 per ft = 9.80 kPa per m? ->",round(62.4*47.88026/1000/0.3048,3),"kPa per m")
print("\nB1 buoyancy: empty 1000 L tank (1.0x1.0x1.0 m outer, mass 60 kg) in 0.7 m of water")
V=1.0*1.0*0.7; up=rho*g*V; w=60*g
print(" uplift %.0f N, weight %.0f N, net up %.0f N; ballast water needed to hold: %.0f kg"%(up,w,up-w,(up-w)/g))
print(" fills with water to depth h_in: stable once inside level >= (rho V - m)/(rho A) =",round((rho*V-60)/(rho*1.0),3),"m")
print("\nB2 car float depth, sealed box lower bound: m 1400 kg, plan 4.4x1.8 m ->",round(1400/(rho*4.4*1.8),3),"m")
print("\nD1 drag on standing person F=0.5 rho Cd A v^2, Cd 1.2 ASSUMED, width 0.5 m, d 0.5 m, v 2 ->",round(0.5*rho*1.2*0.5*0.5*4),"N ; HR",HR(.5,2))
print("\nS1 sandbag wall stability, height h, top width 0.35 m, base 3h (USACE: width 3x height) -> trapezoid")
mu=0.3; rho_b=1600.0
for h in (0.3,0.45,0.6,0.9):
    base=max(3*h,0.35); area=(0.35+base)/2*h; W=rho_b*g*area; F=0.5*rho*g*h*h
    # overturn about toe: resisting moment = W*x_cg ; approximate cg of trapezoid from toe (water on the 'heel' side)
    top=0.35; # centroid from the water-side face of trapezoid with vertical water face? use symmetric -> base/2
    M_res=W*base/2; M_over=F*h/3
    U=0.5*rho*g*h*base   # worst-case uplift: full-head triangular pressure under the whole base (no cut-off)
    print(" h",h,"base %.2f area %.3f m2 W %.0f N/m F %.0f N/m  slide FS(mu0.3) no uplift %.2f ; with full uplift U=%.0f N/m -> %.2f"%(base,area,W,F,mu*W/F,U,mu*(W-U)/F))
print(" bags per m run, h=0.6 (bag 0.60x0.35x0.12 m when two-thirds full, ASSUMED):")
area=(0.35+3*0.6)/2*0.6; bag_v=0.6*0.35*0.12*(2/3)  # two-thirds full ASSUMED
print("  wall volume per m",round(area,3),"m3; bag fill volume",round(bag_v,4),"m3 -> bags/m ~",round(area/bag_v,1),"; mass per bag at 1600 kg/m3:",round(bag_v*1600,1),"kg ; USACE bag 24x14 in = 0.61x0.36 m")
print("\nR1 sea-level geometry: inundation distance = rise / slope")
for slope in (1/50,1/200,1/1000):
    print(" slope 1:%d  1 m rise -> %.0f m horizontal; 0.3 m -> %.0f m"%(1/slope,1/slope,0.3/slope))
print("\nR2 surge+tide: HAT 0.0 datum, surge 1.5 m, rise 0.5 m -> water level",1.5+0.5,"m above old HAT (sum of levels, no wave setup)")
print("\nQ1 pump: dewater basement 40 m2 x 0.8 m =",40*0.8,"m3; 2 L/s hand pump ->",round(40*0.8*1000/2/3600,1),"h")
