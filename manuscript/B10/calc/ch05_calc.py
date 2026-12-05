"""B10 ch 5 arithmetic. Run: python3 ch05_calc.py > ch05_calc.out.txt
Textbook relations entered from memory; none checked against a source in this run."""
import math
g=9.81; rho=1025.0
print("1. Pressure term, 0.00995 m per hPa; reference 1013.25")
for p in (1013,1000,990,980,970,960,940,920):
    print(f"   {p} hPa: +{(1013.25-p)*100/(rho*g):.2f} m")
print("2. Wind set-up eta = tau*L/(rho g d), tau = rho_air*Cd*U^2, rho_air 1.2, Cd 0.0025 (assumed)")
for U_kn in (30,40,50,60,70):
    U=U_kn*0.5144
    tau=1.2*0.0025*U*U
    row=f"   wind {U_kn} kn = {U:.1f} m/s, tau {tau:.2f} Pa:"
    for L_km,d in ((10,10),(30,15),(50,20),(100,20),(50,5)):
        eta=tau*L_km*1000/(rho*g*d)
        row+=f" fetch {L_km} km depth {d} m -> {eta:.2f} m;"
    print(row)
print("3. Sum for a worked example (invented): pressure 970 hPa +0.43, wind 50kn over 50 km of 20 m shelf, spring high water")
U=50*0.5144; tau=1.2*0.0025*U*U; eta=tau*50000/(rho*g*20)
print(f"   wind set-up {eta:.2f} m; pressure {(1013.25-970)*100/(rho*g):.2f} m; sum {eta+(1013.25-970)*100/(rho*g):.2f} m")
print("   waves on top: significant wave height Hs; breaking depth about Hs/0.78 (assumed index); run-up above still water about 1 to 2 Hs on a steep beach (assumed)")
for H in (2,4,6):
    print(f"   Hs {H} m: breaks in about {H/0.78:.1f} m of water; run-up 1 to 2 Hs = {H} to {2*H} m above still level")
print("4. Total water level: tide above the datum + surge + wave run-up. Example datum, range 3.6 m, spring HW 3.2 m above own zero (invented)")
spring=3.2; storm=eta+(1013.25-970)*100/(rho*g)
print(f"   spring high {spring} + surge {storm:.2f} = {spring+storm:.2f} m; with run-up Hs 3 m x 1.5 = 4.5: {spring+storm+4.5:.2f} m above own zero")
print("   safety margin: storm line mark + 3 m camp (ch 2) ; permanent site higher: debris line + 2 x ? see chapter")
print("5. Swell outruns storm: deep-water period T s; wavelength 1.56 T^2; phase speed 1.56 T m/s; group speed half")
for T in (8,10,12,14,16,18):
    cg=1.56*T/2
    print(f"   T {T} s: wavelength {1.56*T*T:.0f} m; group speed {cg:.1f} m/s = {cg*3.6:.0f} km/h; 500 km takes {500/(cg*3.6):.1f} h; 1000 km {1000/(cg*3.6):.1f} h")
print("   storm moving 25 km/h from 500 km: arrives in", 500/25, "h; swell T 14 s gives lead", round(500/25-500/(1.56*14/2*3.6),1), "h")
print("   wave period by count: crests per minute 60/T: T 14 -> ", round(60/14,1), "per min; T 8 ->", round(60/8,1))
print("6. Tsunami: c = sqrt(g d), time = distance / c (lower bound)")
for d in (4000,2000,500,100,50,10):
    print(f"   depth {d} m: {math.sqrt(g*d):.1f} m/s = {math.sqrt(g*d)*3.6:.0f} km/h")
for dist in (50,100,200,500,1000,3000):
    print(f"   {dist} km at 700 km/h: {dist/700*60:.0f} min")
print("   wavelength of tsunami ~ speed x period (period 10-60 min assumed), e.g. 200 m/s x 20 min =", 200*1200/1000, "km")
print("7. Getting out: time to safe ground")
for dist,v,label in ((1000,3,"adult"),(1000,1.5,"carrying child/injured"),(1000,0.7,"stretcher/ elderly")):
    print(f"   {label}: {dist} m at {v} km/h: {dist/1000/v*60:.0f} min")
print("   rise: 30 m at slope 1:5 -> path", 150, "m; 1:10 -> 300 m; 1:20 -> 600 m; 1:30 -> 900 m")
for s in (5,10,20,30):
    path=30*s; print(f"   slope 1:{s}: path {path} m, at 3 km/h {path/3000*60:.0f} min, at 1.5 km/h {path/1500*60:.0f} min")
print("   flat inland 3 km at 3 km/h:", 60, "min; at 1.5 km/h:", 120)
print("8. Levelling a safe-height line with eye-height staff (eye 1.55 m): steps for 10 m, 20 m, 30 m")
for H in (3,6,10,20,30):
    print(f"   {H} m = {H/1.55:.1f} eye-heights")
print("   with a hand-level on a 1:5 slope, 30 m needs 150 m of path and about", round(30/1.55), "eye-height sightings")
print("9. Hydrostatic force on a wall per metre width F = 0.5 rho g h^2 (kN/m)")
for h in (0.5,1,1.5,2,3):
    print(f"   depth {h} m: {0.5*rho*g*h*h/1000:.1f} kN/m ~ {0.5*rho*g*h*h/g:.0f} kgf per m")
print("   dynamic: water speed v pressure 0.5 rho v^2 N/m2: ")
for v in (1,2,3,5):
    print(f"   {v} m/s: {0.5*rho*v*v:.0f} Pa")
print("   buoyancy: 1 m3 of displaced sea water lifts", round(rho), "kg: a closed 200 L drum lifts", round(0.2*rho)-0, "kg minus its own mass")
print("10. Watch and muster arithmetic: people p, carry load")
for p in (20,50,100):
    print(f"   {p} people, 1 stretcher per 40: carriers needed {math.ceil(p/40)*4}; supplies 1 L water + 0.5 kg food each: {p} L, {p*0.5} kg")
print("   go-bag mass target 5 kg adult; 3 days at 3 L water is 9 kg: do not carry; water from a place above")
print("11. Boat on a mooring: scope. Rode length = 5 x depth at HW + height of bow chock; storm scope 7 to 10 (assumed)")
for d in (2,4,6):
    print(f"   depth at high water {d} m: normal 5:1 -> {5*d} m; storm 8:1 -> {8*d} m")
print("12. Sea level: mean rise 3 mm/yr -> in 30 years", 30*3, "mm; tide pole error 0.05 m means 17 years to see 3 mm/yr:", round(50/3))
