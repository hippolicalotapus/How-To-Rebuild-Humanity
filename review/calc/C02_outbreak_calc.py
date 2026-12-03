"""C02 Ch1 calculations: outbreak growth, R, final size, peak load, extinction probability.
Run: python3 review/calc/C02_outbreak_calc.py   (standard library only)
"""
import math

def doubling_from_r(r): return math.log(2)/r
def r_from_doubling(td): return math.log(2)/td

def R_point(r, Tg):            # all generation intervals equal to the mean (upper bound)
    return math.exp(r*Tg)
def R_seir(r, Tlat, Tinf):     # exponential latent (mean Tlat) and infectious (mean Tinf) periods
    return (1+r*Tlat)*(1+r*Tinf)
def r_seir(R, Tlat, Tinf):     # positive root of (1+r a)(1+r b)=R
    a,b=Tlat,Tinf
    # a*b r^2 + (a+b) r + (1-R)=0
    return (-(a+b)+math.sqrt((a+b)**2-4*a*b*(1-R)))/(2*a*b)

def final_size(R, tol=1e-14):  # z = 1 - exp(-R z), largest root
    if R<=1: return 0.0
    z=1.0
    for _ in range(100000):
        zn=1-math.exp(-R*z)
        if abs(zn-z)<tol: break
        z=zn
    return z

def extinction_prob(R):        # Poisson offspring branching process, q = exp(R(q-1)), smallest root
    if R<=1: return 1.0
    q=0.0
    for _ in range(200000):
        qn=math.exp(R*(q-1))
        if abs(qn-q)<1e-15: break
        q=qn
    return q

def seir(R0, Tlat, Tinf, N, I0=1.0, dt=0.01, days=400):
    s,e,i,r_=N-I0,0.0,I0,0.0
    sig,gam=1/Tlat,1/Tinf; beta=R0*gam
    peak_i=0; peak_ei=0; t_peak=0; t=0; traj=[]
    steps=int(days/dt)
    for k in range(steps):
        inf=beta*s*i/N*dt
        s-=inf; e+=inf-sig*e*dt; i+=sig*e*dt-gam*i*dt; r_+=gam*i*dt
        t+=dt
        if i>peak_i: peak_i=i; t_peak=t
        peak_ei=max(peak_ei,e+i)
        if k%100==0: traj.append((t,i))
    return dict(final_attack=(N-s)/N, peak_i=peak_i, peak_ei=peak_ei, t_peak=t_peak, traj=traj)

def measure_r(R0,Tlat,Tinf,N=1e9,I0=1.0):
    # fit growth of (e+i) between the times it first passes 1e3 and 1e5 (<0.01% of N: depletion negligible)
    s,e,i=N-I0,0.0,I0; sig,gam=1/Tlat,1/Tinf; beta=R0*gam; dt=0.001
    t=0; t1=t2=None; v1=v2=None
    while t2 is None:
        inf=beta*s*i/N*dt
        s-=inf; e+=inf-sig*e*dt; i+=sig*e*dt-gam*i*dt; t+=dt
        v=e+i
        if t1 is None and v>=1e3: t1,v1=t,v
        if t1 is not None and v>=1e5: t2,v2=t,v
    return math.log(v2/v1)/(t2-t1)

if __name__=="__main__":
    print("== Table 1: doubling time <-> growth rate")
    for td in (2,3,4,5,7,10,14):
        print(f"Td={td:>2} d  r={r_from_doubling(td):.4f}/d  daily growth={100*(math.exp(r_from_doubling(td))-1):.1f}%")
    print("== Table 2: R from r, Tlat=3 d (mean latent), Tinf=4 d (mean infectious)  [ASSUMED example]")
    print("  Tg(mean)=Tlat+Tinf=7 d")
    for td in (3,5,7,10,14,21):
        r=r_from_doubling(td)
        print(f"Td={td:>2} r={r:.4f} R_seir={R_seir(r,3,4):.2f} R_point(upper)={R_point(r,7):.2f}")
    print("== Check: formula vs simulation (Tlat=3, Tinf=4)")
    for R0 in (1.5,2,3):
        rf=r_seir(R0,3,4); rs=measure_r(R0,3,4)
        print(f"R0={R0}: r formula={rf:.5f} simulated={rs:.5f} diff={abs(rf-rs):.5f}")
    print("== Table 3: threshold, final size, extinction prob")
    for R in (1.2,1.5,2,2.5,3,4,6):
        print(f"R={R}: threshold 1-1/R={100*(1-1/R):.1f}%  final size z={100*final_size(R):.1f}%  P(introduction fizzles, Poisson)={100*extinction_prob(R):.1f}%")
    print("== Table 4: SEIR peak, N=300 (and N=1000), Tlat=3, Tinf=4, I0=1")
    for N in (300,1000):
        for R in (1.5,2,3,4):
            o=seir(R,3,4,N)
            print(f"N={N} R={R}: attack={100*o['final_attack']:.1f}% peak infectious={o['peak_i']:.1f} ({100*o['peak_i']/N:.1f}%) peak E+I={o['peak_ei']:.1f} day of peak={o['t_peak']:.0f}")
    print("== Worked example care load: N=300, R=2.5, fraction needing bed care f=0.20 [ASSUMED], bed-care duration 7 d [ASSUMED]")
    o=seir(2.5,3,4,300); z=o['final_attack']; 
    print(f"attack={z:.3f} total ill={300*z:.1f} need bed care={300*z*0.20:.1f} person-days of bed care={300*z*0.20*7:.0f}; nurse-hours at 3 h/patient/day={300*z*0.20*7*3:.0f}")
    print("== Intervention needed: contact reduction c so that R(1-c)<1")
    for R in (1.5,2,2.5,3,4):
        print(f"R={R}: c>{100*(1-1/R):.1f}%  ; if achieved c=40% -> Reff={R*0.6:.2f}")
    print("== Hand-iteration check z for R=2: ", [round(1-math.exp(-2*z0),4) for z0 in (1.0,)] )
    z=1.0
    for k in range(6):
        z=1-math.exp(-2*z); print(f"  iter {k+1}: {z:.4f}")
    print("== Check scale: 1 case, Td=5 d, cases after 30 d (no depletion):", 2**(30/5))
