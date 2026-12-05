# D10 ch05 calculations: uncertainty, calibration, repeat tests, notebook. Run: python3 ch05_calc.py
# Standard library only. Constants and t values recalled/copied from A07 ch1 Table 1 unless noted [UNVERIFIED].
import math, statistics as st
T = {2:12.71,3:4.30,4:3.18,5:2.78,6:2.57,7:2.45,8:2.37,10:2.26,12:2.20,15:2.14,20:2.09,30:2.05,50:2.01}  # A07 ch1 Table 1

print("Section 1: A07 ch1 worked example 1 (friction readings) and the half-width table")
r=[0.38,0.41,0.40,0.37,0.43,0.39,0.42]
m=st.mean(r); s=st.stdev(r); H=T[7]*s/math.sqrt(7)
print(f" mean {m:.3f} s {s:.4f} H {H:.4f}")
print(" H/s by n:", {n:round(t/math.sqrt(n),2) for n,t in T.items()})

print("Section 2: resolution (rectangular) and reading uncertainty")
for name,d in (("ruler 1 mm div, read to half-division 0.5 mm",0.5),("balance pointer 0.1 g",0.1),("thermometer 0.5 C",0.5),("stopwatch 0.2 s",0.2)):
    # a reading rounded to nearest division d: half-width d/2 rectangular -> standard u = (d/2)/sqrt(3)
    print(f" {name}: division {d}: u = {d/2/math.sqrt(3):.4f} (half-width {d/2})")

print("Section 3: combined standard uncertainty by quadrature (independent), and expanded k=2")
def quad(*u): return math.sqrt(sum(x*x for x in u))
# Example A: mass of 100 mL water poured from a cylinder: balance reading u 0.05 g, tare 0.05, repeat s/sqrt(n)
uA=quad(0.05/math.sqrt(3)*1, 0.05/math.sqrt(3), 0.04)  # reading, tare reading, repeat scatter
print(f" Example A (mass 99.7 g): u_reading 0.029, u_tare 0.029, u_repeat 0.04 -> u_c = {uA:.3f} g, U(k=2) = {2*uA:.3f} g, relative {2*uA/99.7*100:.3f} %")
# Example B: density by weighing rho = m/V
m,um=99.70,0.07; V,uV=100.0,0.5   # g, mL
rho=m/V; ur=rho*quad(um/m,uV/V)
print(f" Example B: rho = {rho:.4f} g/mL, relative u {quad(um/m,uV/V)*100:.3f} % (mass {um/m*100:.3f} %, volume {uV/V*100:.3f} %), u = {ur:.4f}, U(k=2) = {2*ur:.4f}")
# Example C: area of rectangle a*b
a,ua,b,ub=20.0,0.2,10.0,0.1
print(f" Example C: area {a*b:.1f} m2, relative u {quad(ua/a,ub/b)*100:.2f} % (quadrature) versus {(ua/a+ub/b)*100:.2f} % (linear sum, worst case)")
# Example D: powers: cube side L, volume L^3
for dL in (0.02,0.05,0.1):
    print(f" Example D: cube side u {dL} mm of 100 mm -> volume u {3*dL/100*100:.2f} % = {3*dL/100*1000:.2f} mL")
# Example E: pendulum g from L and T: g=4 pi^2 L/T^2
L,uL,Tt,uT=0.994,0.0005,2.000,0.002
g=4*math.pi**2*L/Tt**2; ug=g*quad(uL/L,2*uT/Tt)
print(f" Example E: g = {g:.4f}, relative u {quad(uL/L,2*uT/Tt)*100:.3f} % (L {uL/L*100:.3f} %, 2T {2*uT/Tt*100:.3f} %), u = {ug:.4f} m/s2")

print("Section 4: how many repeats to reach a target half-width (A07 ch1 rule) - s of 0.0216 on mean 0.40")
s=0.0216
for target in (0.03,0.02,0.01,0.005):
    for n in sorted(T):
        if T[n]*s/math.sqrt(n)<=target: print(f"  target H <= {target}: n = {n} (H = {T[n]*s/math.sqrt(n):.4f})"); break
    else: print(f"  target {target}: more than 50 readings")

print("Section 5: calibration chain - uncertainty accumulates by quadrature at each step (relative, %)")
chain=[("surviving master mass or water-derived mass",0.05),("working weight set compared to master",0.05),("test weight compared to working set",0.05),("object weighed with test weight",0.05)]
tot=0
for i,(name,u) in enumerate(chain,1):
    tot=quad(tot,u); print(f"  step {i}: {name}: +{u}% -> cumulative {tot:.3f} %")
print(" each step three times worse than the one above (rule 'ratio 3'): ", [round(0.01*3**i,3) for i in range(4)])
print(" four steps of 0.05 % each give", round(quad(*[0.05]*4),3), "% vs linear sum", 0.2, "%")
print(" Test-uncertainty-ratio: standard u must be below (1/3) of the tolerance of the instrument checked; 1 g tolerance needs u < 0.33 g")

print("Section 6: drift and the control chart (zero of a balance, 10 daily readings, divisions)")
z=[0.0,0.1,-0.1,0.0,0.2,0.1,0.3,0.2,0.4,0.4]
m=st.mean(z); s=st.stdev(z)
print(f" mean {m:.2f} s {s:.3f}; first-half mean {st.mean(z[:5]):.2f} second-half mean {st.mean(z[5:]):.2f}")
# least-squares slope
n=len(z); xs=list(range(n)); xb=st.mean(xs)
slope=sum((x-xb)*(y-m) for x,y in zip(xs,z))/sum((x-xb)**2 for x in xs)
res=[y-(m+slope*(x-xb)) for x,y in zip(xs,z)]; se=math.sqrt(sum(e*e for e in res)/(n-2)/sum((x-xb)**2 for x in xs))
print(f" slope {slope:.4f} div/day, se {se:.4f}, ratio {slope/se:.1f} (above about 2.3 [t at 8 df, 95%, 2.31 UNVERIFIED] means drift is real)")
print(" warning limit mean +-2s, action limit +-3s from a quiet baseline: for s 0.08 -> 0.16 and 0.24 div")

print("Section 7: two-method comparison (A07 ch1 sec 7 rule 3): agree if |a-b| <= 2*sqrt(ua^2+ub^2)")
def agree(a,ua,b,ub):
    d=abs(a-b); lim=2*quad(ua,ub); return d,lim,d<=lim
for lab,a,ua,b,ub in (("flask by weighing vs by dimension",1000.4,0.6,999.1,1.0),("master rod vs pendulum (mm)",994.0,0.3,994.9,0.4),("g by pendulum vs table",9.8104,0.005,9.8101,0.0005)):
    d,l,ok=agree(a,ua,b,ub); print(f"  {lab}: diff {d:.4f}, limit {l:.4f}, agree {ok}")

print("Section 8: significant figures - result rounding. Give U to 1-2 digits; round the value to the same place.")
for val,U in ((99.7234,0.14),(0.99724,0.0007),(998.207,0.4)):
    # round U to 1 sig fig
    e=math.floor(math.log10(U)); Ur=round(U,-e); vr=round(val,-e)
    print(f"  {val} +- {U} -> {vr} +- {Ur}")

print("Section 9: chance of a wrong entry surviving - transcription check; two independent copiers")
p=0.01
print(f"  one copier error rate {p}: after copy by 2nd person with independent check {p*p:.4f}; three copies in a row (any wrong) {1-(1-p)**3:.4f}")
print(f"  digit-pair transposition detectable by sum check: a 10-digit entry has 9 adjacent pairs -> chance a random slip is a transposition is unknown [UNVERIFIED]")
print("Section 10: weighing-log worked example (from ch02 form): readings, buoyancy-corrected, with U")
rho_air=1.07; rho_w=8000.0 # air density at 920 hPa 15 C about 1.1 kg/m3 [UNVERIFIED], weights 8000
reading=100.00; obj_rho=1000.0
corr=reading*(1-rho_air/rho_w)/(1-rho_air/obj_rho)
print(f"  100.00 g of water-density object vs 8000 kg/m3 weights, air {rho_air} kg/m3: true mass {corr:.4f} g (+{(corr-reading)/reading*100:.4f} %)")
