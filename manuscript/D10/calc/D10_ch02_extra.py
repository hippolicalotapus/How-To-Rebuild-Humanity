import math
a=[-3.983035,301.797,522528.9,69.34881,999.974950]
def rw(T): return a[4]*(1-(T+a[0])**2*(T+a[1])/(a[2]*(T+a[3])))
# vernier-measured cube: error budget
for side,u in ((100.0,0.05),(100.0,0.02),(50.0,0.05)):
    print(f"side {side} mm, length uncertainty {u} mm -> volume uncertainty {3*u/side*100:.2f} %")
# master weight from 100 mm cube at 20 C; fraction splits
m=rw(20)*1e-3*1000/1000*1000/1000
m100=rw(20)*1e-3  # kg per 1 L cube = rho*1e-3 m3
print("water in 100 mm cube at 20 C: %.2f g"%(m100*1000))
# buoyancy-corrected true mass of water in cube when weighed against brass 8400 set
rho_a=1.1993; true=m100*1000
reading=true*(1-rho_a/998.207)/(1-rho_a/8000)  # reading on a balance with 8000 set: m_true*(1-ra/rho_o)=reading*(1-ra/rho_r)
print("a balance with 8000 kg/m3 weights would read %.2f g for %.2f g of true water mass"%(reading,true))
print("and the 8000 vs 8400 set difference on 1000 g (object density 998): %.4f g"%(1000*((1-rho_a/8400)/(1-rho_a/8000)-1)))
# steelyard graduations
a_mm,P=50,1.0
print("steelyard marks (kg:mm):",{w:a_mm*w/P for w in (1,2,5,10,20)})
# sensitivity: pointer travel vs d for a 0.1 g difference
for d in (1,2,3,5,10):
    print("d=%d mm travel for 0.1 g (L150 Mb200 pointer 200): %.1f mm"%(d,200*0.1*150/(200*d)))
# period of beam oscillation approximation: T = 2pi sqrt(I/(M g d)); approx I = Mb L^2/12 (uniform bar of length 2L)
Mb=0.2;L=0.15
for d in (0.001,0.003,0.010):
    I=Mb*(2*L)**2/12
    T=2*math.pi*math.sqrt(I/(Mb*9.81*d))
    print("d=%.0f mm period approx %.1f s (unloaded)"%(d*1000,T))
# density of a stone with thread: thread correction ignore; gold? skip. Wood floating: use sinker method
ma,mw_sink,mw_both=40.0,-15.0,0.0
# sinker method: wood weighs ma in air; wood+sinker in water mw_both(apparent), sinker alone in water ms_w, in air ms_a
ma=40.0; ms_a=60.0; ms_w=52.0; both_w=20.0  # invented
# volume wood = (ma + (ms_w) - both_w)/rho_w  ; buoyancy on wood = ma + ms_w - both_w
buoy=ma+ms_w-both_w; print("sinker method: buoyant mass on wood %.1f g -> volume %.2f cm3, density %.0f kg/m3"%(buoy,buoy/rw(20)*1000,ma/ (buoy/rw(20)*1000)*1000))
# SG of a liquid via bottle: empty, water, liquid
e,w,l=45.0,145.0,125.0
print("bottle SG: (l-e)/(w-e) = %.3f"%((l-e)/(w-e)))
# uncertainty in SG if each weighing +-0.05 g
import itertools
vals=[((l+dl)-(e+de))/((w+dw)-(e+de)) for dl,dw,de in itertools.product((-.05,.05),repeat=3)]
print("SG range with +-0.05 g: %.4f to %.4f"%(min(vals),max(vals)))
# double weighing sample
m1,m2=250.00,250.50
print("double weighing true %.3f arith %.3f ratio %.5f"%(math.sqrt(m1*m2),(m1+m2)/2,m1/m2))
