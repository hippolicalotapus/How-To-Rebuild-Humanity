"""D05 ch 1 calculations: rim speed, centrifugal hoop stress, stored energy, coast-down, belt speed, noise, guard lever.
Run: python3 ch01_shop_safety_calc.py > ch01_shop_safety_calc.out.txt"""
import math
print("T1 Rim speed v = pi*D*n/60 (D in m, n in rpm)")
for name,D,n in (("grinding wheel 200 mm at 2800 rpm",0.200,2800),("grindstone 1.0 m at 60 rpm",1.0,60),
                 ("cast flywheel 0.6 m at 800 rpm",0.6,800),("flat-belt pulley 0.15 m at 1200 rpm",0.15,1200),
                 ("cast pulley 0.45 m at 400 rpm",0.45,400)):
    print(f"  {name}: v = {math.pi*D*n/60:.1f} m/s")
print("T2 Hoop stress of a thin spinning ring: sigma = rho*v^2 (independent of ring size)")
for mat,rho in (("cast iron",7200),("mild steel",7850)):
    for v in (25,40,60,100):
        print(f"  {mat} rho={rho}: v={v:3d} m/s -> sigma = {rho*v*v/1e6:6.2f} MPa")
print("  ratio of stress at 2x speed:", 2**2)
print("T3 Stored energy of a flywheel rim, E = 0.5*m*v^2 (thin rim)")
m=50; v=25; E=0.5*m*v*v
print(f"  m={m} kg rim at v={v} m/s: E = {E:.0f} J; equal to dropping the same mass from h = E/(m g) = {E/(m*9.81):.1f} m")
print("T4 Coast-down: constant retarding torque -> t = I*w/T ; I = m r^2 for a thin rim")
r=0.3; w=800*2*math.pi/60; I=m*r*r
for T in (2,10,50):
    print(f"  rim 50 kg r=0.3 m at 800 rpm, friction torque {T} N m: I={I:.2f} kg m2, w={w:.1f} rad/s, coast time {I*w/T:.0f} s")
print("T5 Grinding wheel: wheel mass energy at 2800 rpm, 200 mm x 25 mm, bore 32 mm, rho 2500 (assumed)")
D=0.2;b=0.025;d=0.032;rho=2500
mw=rho*math.pi*b*(D*D-d*d)/4; I=0.5*mw*((D/2)**2+(d/2)**2); w=2800*2*math.pi/60
print(f"  mass {mw:.2f} kg, I {I:.5f} kg m2, E = {0.5*I*w*w:.0f} J")
print("T6 Noise: adding two equal sources raises level 3.0 dB; level falls 6 dB per doubling of distance (free field)")
print(f"  10*log10(2) = {10*math.log10(2):.2f} dB ; 20*log10(2) = {20*math.log10(2):.2f} dB")
print("  10 sources of 90 dB: ", round(10*math.log10(10*10**9),1),"dB")
print("T7 Lever on a guard / stop: hand force F at arm L1 gives F*L1/L2 at the belt-shifter fork arm")
print(f"  250 N at 0.6 m to fork at 0.1 m: {250*0.6/0.1:.0f} N")
print("T10 Safe lift for one person [UNVERIFIED planning figure 25 kg], team of n with 0.8 efficiency:")
for n in (2,3,4): print(f"   team of {n}: {25*n*0.8:.0f} kg")
print("T11 Belt nip: belt speed v=9.4 m/s; a hand dragged in covers 1 m in", round(1/9.4,2), "s")
