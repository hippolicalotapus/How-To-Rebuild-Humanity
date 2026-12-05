"""C01 ch05 arithmetic: dead time, counting statistics, R1, PF, outside-check dose. Run: python3 -I ch05_calc.py"""
import math
tau=100e-6
print("Dead-time table (non-paralyzable), tau=100 us")
for cpm in (300,3000,30000,100000,300000):
    m=cpm/60
    if m*tau>=1: print(cpm,"over range"); continue
    n=m/(1-m*tau); print(f"{cpm:>7} cpm  m={m:8.1f}/s  n={n:8.1f}/s  loss={100*(1-m/n):5.1f}%")
print("max indicated 1/tau =",1/tau,"/s =",60/tau,"/min")
print("paralyzable peak 1/(e*tau) =",round(1/(math.e*tau),0),"/s =",round(60/(math.e*tau)),"/min")
print("Counting statistics")
for N in (25,100,400,1600): print(N, round(100/math.sqrt(N),1),"% (1 sigma)")
print("R1 from reading: 2.0 R/h at 6 h")
R1=2.0*6**1.2; print("R1=",round(R1,2))
for t in (12,24,48): print(t,"h expect",round(R1*t**-1.2,3))
print("exponent from two readings 4.0@5h,1.5@12h:",round(math.log(4/1.5)/math.log(12/5),2),
      "sigma",round(math.sqrt(2)*0.15/math.log(12/5),2))
print("PF 10/0.05 each +-15%:",10/0.05,"rel unc",round(100*math.sqrt(2)*0.15,1),"%")
print("Outside check 2 min, R1=17.17")
for t in (6,24,48,168): print(t,"h",round(17.17*t**-1.2*2/60,5),"R")
print("Time for a count of 400 at indicated rate m/s: 400/m")
for r in (0.5,5,50): print(r,"counts/s ->",round(400/r),"s")
print("1 R in air = 2.58e-4 C/kg x 33.97 J/C =",round(2.58e-4*33.97*1000,2),"mGy")
print("Pendulum 2 s length:",round(9.81*(2/(2*math.pi))**2,3),"m")
print("Reference-source check: 20% tolerance band around 1.5 mR/h ->",1.2,"to",1.8)
