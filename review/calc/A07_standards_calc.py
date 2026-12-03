"""A07 Ch1A standards calculations. Run: python3 review/calc/A07_standards_calc.py
All tables in development/A07/A07-ch1A-*.md come from here. Assertions guard the claims."""
from math import pi, sin, cos, tan, atan, radians, degrees, sqrt
T1={}
def L(g,T=2.0): return g*T*T/(4*pi*pi)
print("T1 seconds pendulum (T=2 s) length vs g")
g_std=9.80665
for name,g in (("standard",g_std),("equator sea level",9.7803),("pole",9.8322),("g=9.81",9.81)):
    print(" %-18s g=%.4f L=%.4f m"%(name,g,L(g)))
assert abs(L(9.81)-0.9940)<5e-4
# Somigliana (WGS84): g0=9.7803267715*(1+0.00193185138639 sin^2)/sqrt(1-0.00669437999013 sin^2)
def g_lat(phi,h=0):
    s=sin(radians(phi))**2
    g0=9.7803267715*(1+0.00193185138639*s)/sqrt(1-0.00669437999013*s)
    return g0-3.086e-6*h
print("\nT2 latitude/altitude table (free-air correction only; local anomalies ~ +-0.0005 m/s2 ignored)")
print("lat  h(m)   g        L(m)    L-1m(mm)")
for lat,h in ((0,0),(30,0),(45,0),(49,0),(53.5,0),(53.5,700),(60,0),(90,0)):
    g=g_lat(lat,h); print("%5.1f %5d %.4f %.4f %+.1f"%(lat,h,g,L(g),(L(g)-1)*1000))
assert abs(L(g_lat(53.5,700))-0.9941)<3e-4
# T3 amplitude correction, exact via AGM: T=T0/AGM(1,cos(th/2))
def agm(a,b):
    for _ in range(30): a,b=(a+b)/2,sqrt(a*b)
    return a
print("\nT3 amplitude: series 1+th^2/16 vs exact (AGM)")
for d in (2,3,5,8,10,15,20,30):
    th=radians(d); ser=th*th/16; ex=1/agm(1,cos(th/2))-1
    print("%2d deg series %.4f%% exact %.4f%%  length error if uncorrected %.3f%%"%(d,ser*100,ex*100,2*ex*100))
assert abs((radians(5)**2/16)*100-0.0476)<0.001
assert abs((1/agm(1,cos(radians(5)/2))-1)*100-0.0476)<0.002
# T4 bob radius correction for sphere on thin cord: L_eff = l + (2/5) r^2/l ; l from pivot to bob centre
print("\nT4 sphere bob: extra effective length (2/5)r^2/l, l=0.994 m")
for r in (0.01,0.025,0.04,0.05,0.075):
    ex=0.4*r*r/0.994; print(" r=%.3f m: +%.2f mm = %.3f %% of L"%(r,ex*1000,ex/0.994*100))
# T5 timing error budget: L ~ T^2 -> dL/L = 2 dT/T
print("\nT5 timing: reaction error e s at start and end (combined sqrt2*e random), N cycles of T=2.0 s")
for e in (0.1,0.2,0.3):
    for N in (50,100,300,1000):
        dT=sqrt(2)*e/(N*2.0)   # relative error of T
        print(" e=%.1f N=%4d: dT/T=%.3f%% dL/L=%.3f%%"%(e,N,dT*100,2*dT*100))
n_for_01=sqrt(2)*0.2*2/(2.0*0.001)  # N so that dL/L=0.1% => dT/T=0.05%
print(" N needed for dL/L=0.1%% with e=0.2 s: %.0f cycles"%(sqrt(2)*0.2/(2.0*0.0005)))
# T6 water density (Tanaka et al 2001 fit)
def rho(T):
    a1,a2,a3,a4,a5=-3.983035,301.797,522528.9,69.34881,999.974950
    return a5*(1-(T+a1)**2*(T+a2)/(a3*(T+a4)))
print("\nT6 mass of 1000 cm3 of pure water (g)")
for T in (0,4,10,15,20,25,30,40):
    print(" %2d C %.1f g"%(T,rho(T)))
assert abs(rho(4)-999.97)<0.02 and abs(rho(20)-998.21)<0.03 and abs(rho(10)-999.70)<0.03
print(" cube side error: 1 mm on 100 mm ->",round(((101/100)**3-1)*100,2),"% volume;  0.2 mm ->",round(((100.2/100)**3-1)*100,2),"%")
# T7 balance with unequal arms: double weighing
print("\nT7 double weighing (Gauss): true = sqrt(m1*m2); mean error")
for a,b in ((20,21),(20,20.2),(20,22)):
    m1=b/a; m2=a/b   # goods mass read against a 1 kg weight, each pan
    true=sqrt(m1*m2); mean=(m1+m2)/2
    print(" arms %g:%g single %.4f / %.4f, geometric %.5f, arithmetic mean %.5f (err %.4f%%)"%(a,b,m1,m2,true,mean,(mean-1)*100))
assert abs(21/20-1.05)<1e-12 and abs(20/21-0.95238)<1e-5
print(" original Ex5.4: 1 kg weight, arms 20/21 -> %.3f kg and %.3f kg (shortfall %.0f g)"%(21/20,20/21,(1-20/21)*1000))
# T8 equation of time (approximation; verify against almanac)
import datetime
def eot_min(n):  # n day of year; common approximation, +-~0.5 min
    B=radians(360*(n-81)/364)
    return 9.87*sin(2*B)-7.53*cos(B)-1.5*sin(B)
best={}
mx=max(range(1,366),key=eot_min); mn=min(range(1,366),key=eot_min)
print("\nT8 EoT approx: max %.1f min on day %d; min %.1f on day %d"%(eot_min(mx),mx,eot_min(mn),mn))
# local extremes
loc=[n for n in range(2,365) if (eot_min(n)-eot_min(n-1))*(eot_min(n+1)-eot_min(n))<=0]
for n in loc: print("  extreme day",n,datetime.date(2026,1,1)+datetime.timedelta(n-1),"%.1f min"%eot_min(n))
# compare to sundials.co.uk reference values
ref={ (2,15):-14+(-16/60), (11,5):16+22/60, (5,15):3+44/60, (7,25):-(6+24/60)}
for (m,d),v in ref.items():
    n=datetime.date(2026,m,d).timetuple().tm_yday
    print("  ref %2d/%2d  published %+.2f  approx %+.2f  diff %+.2f min"%(m,d,v,eot_min(n),eot_min(n)-v))
    assert abs(eot_min(n)-v)<0.8
# apparent solar day length = 86400 + d(EoT)/dt  (EoT in s, per day)
print("\nT9 apparent solar day length minus 86400 s (approx), by date")
vals=[]
for n in range(1,366):
    d=(eot_min(n+1)-eot_min(n))*60 if n<365 else (eot_min(1)-eot_min(365))*60
    vals.append((n,-d if False else d))
# Sun fast (EoT +) increasing means the day is shorter? Apparent noon time-of-clock = 12:00 - EoT, so day = 86400 - dEoT
vals=[(n,-d) for n,d in vals]
mxn=max(vals,key=lambda t:t[1]); mnn=min(vals,key=lambda t:t[1])
print(" longest day +%.1f s near day %d (%s); shortest %.1f s near day %d (%s)"%(mxn[1],mxn[0],datetime.date(2026,1,1)+datetime.timedelta(mxn[0]-1),mnn[1],mnn[0],datetime.date(2026,1,1)+datetime.timedelta(mnn[0]-1)))
for m,d in ((1,1),(3,21),(6,21),(9,15),(12,22)):
    n=datetime.date(2026,m,d).timetuple().tm_yday; print("  %02d-%02d: %+.1f s"%(m,d,vals[n-1][1]))
# swings per mean day for T=2 s (one cycle) : 43200
print(" cycles per 86400 s at T=2.000 s:",86400/2)
print(" noon-to-noon count over 10 days, mark uncertainty +-60 s -> dT/T = %.4f %% -> dL/L %.4f %%"%(60/(10*86400)*100*1.0,2*60/(10*86400)*100))
# T10 horizontal sundial hour-line angles lat 53.5
print("\nT10 horizontal dial hour angles, lat 53.5 N: tan(a)=sin(lat) tan(15 h)")
for h in range(1,7):
    a=degrees(atan(sin(radians(53.5))*tan(radians(15*h)))) if h<6 else 90.0
    print(" %d h from noon: %.1f deg"%(h,a))
# T11 boiling point vs altitude (standard atmosphere pressure; Antoine, water 1-100C)
def p_kpa(h): return 101.325*(1-2.25577e-5*h)**5.25588
def tb(p):
    pm=p*7.50062
    return 1730.63/(8.07131-__import__('math').log10(pm))-233.426
print("\nT11 boiling point of water vs altitude (ISA pressure; Antoine) ")
for h in (0,300,645,1000,1500,2000,3000):
    print(" %4d m  p=%.1f kPa  Tb=%.1f C"%(h,p_kpa(h),tb(p_kpa(h))))
assert abs(tb(101.325)-100.0)<0.1
# T12 original arithmetic
print("\nT12 original checks: 5 acre=%.2f ha; T=1 s -> %.3f m; 1 acre side %.1f m; 1 km=%.4f mile"%(5/2.471,L(9.81,1),sqrt(4046.86),1/1.609344))
for nm,v in (("fathom",6*0.3048),("rod",16.5*0.3048),("Gunter chain",66*0.3048),("furlong",660*0.3048),("psi kPa",6894.757/1000),("short ton kg",2000*0.45359237),("hp W",745.7)):
    print("  %s %.4f"%(nm,v))
