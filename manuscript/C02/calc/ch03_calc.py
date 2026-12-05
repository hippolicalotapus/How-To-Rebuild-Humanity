"""C02 Ch1 calculations: outbreak growth, R, final size, peak load, extinction probability.
Chapter 3 calc (task T3). Run: python3 -I manuscript/C02/calc/ch03_calc.py   (standard library only)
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


def tally_example():
    # invented daily new cases, days 1-14
    new=[1,0,1,2,1,2,3,2,4,3,5,6,5,8]
    cum=[];c=0
    for n in new: c+=n; cum.append(c)
    return new,cum

if __name__=="__main__":
    print("== Table 1: doubling time <-> growth rate")
    for td in (2,3,4,5,7,10,14):
        r=r_from_doubling(td); print(f"Td={td:>2} d r={r:.4f}/d daily growth={100*(math.exp(r)-1):.1f}% cases after 28 d from 1 (no depletion)={2**(28/td):.0f}")
    print("== Table 2: R from r, Tlat=3, Tinf=4 [ASSUMED]")
    for td in (3,5,7,10,14,21):
        r=r_from_doubling(td); print(f"Td={td:>2} r={r:.4f} R_seir={R_seir(r,3,4):.2f} R_upper={R_point(r,7):.2f}")
    print("== Same, Tlat=2, Tinf=3 (sensitivity)")
    for td in (3,5,7,10,14,21):
        r=r_from_doubling(td); print(f"Td={td:>2} R_seir={R_seir(r,2,3):.2f}")
    print("== Same, Tlat=5, Tinf=7 (sensitivity)")
    for td in (3,5,7,10,14,21):
        r=r_from_doubling(td); print(f"Td={td:>2} R_seir={R_seir(r,5,7):.2f}")
    print("== Table 3")
    for R in (1.2,1.5,2,2.5,3,4,6):
        print(f"R={R}: threshold={100*(1-1/R):.1f}% final size={100*final_size(R):.1f}% fizzle={100*extinction_prob(R):.1f}%")
    print("== Table 4 SEIR")
    for N in (300,1000):
        for R in (1.5,2,3,4):
            o=seir(R,3,4,N); print(f"N={N} R={R}: attack={100*o['final_attack']:.1f}% peak I={o['peak_i']:.1f} ({100*o['peak_i']/N:.1f}%) peak E+I={o['peak_ei']:.1f} day={o['t_peak']:.0f}")
    print("== Worked tally example (invented numbers)")
    new,cum=tally_example()
    print("new:",new); print("cum:",cum)
    w1=sum(new[0:7]); w2=sum(new[7:14]); print("week1 new",w1,"week2 new",w2,"ratio",round(w2/w1,2))
    r=math.log(w2/w1)/7; print(f"r from weekly totals = ln({w2}/{w1})/7 = {r:.4f}/d  Td={math.log(2)/r:.1f} d")
    print(f"R two-stage (3,4) = {R_seir(r,3,4):.2f}; upper = {R_point(r,7):.2f}")
    r2=math.log(cum[13]/cum[6])/7; print(f"r from cumulative day7->day14 = {r2:.4f} (cumulative growth is slower to settle)")
    print("== Required reduction")
    for R in (1.5,2,2.5,3,4):
        print(f"R={R}: c>{100*(1-1/R):.1f}%; at c=40% Reff={R*0.6:.2f}; at c=50% Reff={R*0.5:.2f}")
    print("== Care load, N=300 R=2.5 f=0.20 7 d 3 h/day [ASSUMED]")
    z=final_size(2.5); ill=300*z; bed=ill*0.2
    print(f"z={z:.3f} ill={ill:.1f} bed={bed:.1f} bed-days={bed*7:.0f} nurse-h={bed*7*3:.0f} shifts(8h)={bed*7*3/8:.0f}")
    print("== Peak beds by R, N=300 and 1000, f=0.20 (peak infectious x f)")
    for N in (300,1000):
        for R in (1.5,2,3,4):
            o=seir(R,3,4,N); print(f"N={N} R={R}: peak I={o['peak_i']:.1f} beds={o['peak_i']*0.2:.1f} nurse-h/day at peak={o['peak_i']*0.2*3:.1f}")
    print("== Carers lost: 12 carers, each exposed; chance at least k ill if attack rate z (binomial)")
    from math import comb
    for R in (1.5,2,3):
        z=final_size(R); n=12
        exp=n*z; p0=(1-z)**n
        print(f"R={R}: z={z:.2f} expected carers ill over outbreak={exp:.1f} of {n}; P(none ill)={p0:.4f}")
    print("== Carers needed: shifts per day = beds*3h/8h per shift, plus 1.5 factor for rest [ASSUMED]")
    for beds in (5,10,20,40):
        h=beds*3; print(f"beds={beds} nurse-h/day={h} shifts={h/8:.1f} people on rota (x3 for rest, sickness)={h/8*3:.1f}")
    print("== Weeks of care: bed-days / (beds available)")
    print("== Check scale: Td=5, 30 d ->",2**(30/5))
