# C01 Ch2 calculations: detection and measurement. Run: python3 C01_ch2_detection_calc.py
import math
tau=100e-6  # s, assumed GM dead time (typical 'metal' tube ~100 us; source: Dowell dead-time note)
print("== Dead time (non-paralyzable): n = m/(1-m*tau); paralyzable: m = n*exp(-n*tau) ==")
print("max count rate 1/tau =",1/tau,"cps =",60/tau,"cpm")
print("paralyzable peak: n=1/tau, m=1/(e*tau) =",1/(math.e*tau),"cps =",60/(math.e*tau),"cpm")
print("m_cpm  m_cps  n_cps(nonpar)  loss_%")
for mcpm in (300,3000,30000,100000,300000):
    m=mcpm/60; n=m/(1-m*tau); print(mcpm,round(m,1),round(n,1),round(100*(n-m)/n,2))
print("== Statistics: rel 1-sigma = 1/sqrt(N) ==")
for N in (25,100,400,1600): print(N,round(100/math.sqrt(N),1),"% (1 sigma)",round(200/math.sqrt(N),1),"% (~95%)")
print("== Units ==")
R_Ckg=2.58e-4; W=33.97
print("1 R in air = 2.58e-4 C/kg * 33.97 J/C =",R_Ckg*W,"Gy")
print("== Reading to R1 ==")
t=6; R=2.0; R1=R*t**1.2; print("R1=",R1)
for t2 in (12,24,48): print(t2,"h expect",R1*t2**-1.2)
print("== two-reading exponent ==")
r1,t1,r2,t2=4.0,5,1.5,12
n=math.log(r1/r2)/math.log(t2/t1); print("n=",n)
sig=math.sqrt(2)*0.15/math.log(t2/t1); print("n 1-sigma from +-15% readings:",sig)
print("== Measured PF ==")
pf=10/0.05; rel=math.sqrt(0.15**2+0.15**2); print("PF",pf,"+-",round(rel*100,1),"% =",round(pf*rel,1))
print("== Outside check dose ==")
R24=R1*24**-1.2; print("R at 24h",R24,"R/h; 2 min =",R24*2/60,"R")
for tt in (6,24,48,168): print(tt,"h","2-min dose R:",round(R1*tt**-1.2*2/60,5))
print("== KFM range ratio ==", 43/0.030)
print("== CD V-700 range: 0.5 R/h-class? top x1000 =0.5 R/h; ratio to 4 R/h shelter-outside:",4/0.5)
