"""A05 Ch1B overshot wheel, gear train and millstone calcs. Run: python3 review/calc/A05_wheel_gear_calc.py"""
import math
from math import pi, sin, gcd, sqrt
g=9.81
print("== 1. Original overshot example (Q 0.04 m3/s, gross head 3 m)")
H=3.0; Q=0.04; D=H-0.4; d=D/12; v=1.2
n=60*v/(pi*D); print("D",D,"d",round(d,3),"rpm",round(n,2))
w_orig=6*Q/(v*d); print("orig width 6Q/(v d)",round(w_orig,3))
k=0.6; s=0.25; a=k*d*s; print("bucket area k=0.6",round(a,4),"m2 (orig 0.033)")
for f in (0.25,0.278,1/3): print("fill",round(f,3),"width Q/(k f v d)",round(Q/(k*f*v*d),3))
w=0.9; vol=a*w*1000; per_s=v/s; print("bucket vol L",round(vol,1),"buckets/s",per_s,"water/bucket L",round(Q*1000/per_s,2),"fill",round(Q*1000/per_s/vol,3))
print("n buckets",round(pi*D/s,1))
for vj in (1.3,1.4,1.5): print("jet",vj,"v2/2g",round(vj**2/(2*g),3))
print("slot height at jet 1.4, width 0.9:",round(Q/(1.4*0.9)*1000,1),"mm")
print("rim-speed head v2/2g at 1.2:",round(1.2**2/(2*g),3))
print("\n== 2. Design table Q x H (D=H-0.4, v=1.2, f=0.3, k=0.6, s=0.25, e=0.65)")
print("H  Q  D  d  rpm  width(f.3)  buckets  P_W  ratio_to_150rpm")
for H in (2,3,4,5):
    for Q in (0.02,0.04,0.08):
        D=H-0.4; d=D/12; n=60*1.2/(pi*D); wd=Q/(0.6*0.3*1.2*d); nb=pi*D/0.25; P=g*Q*1000*H*0.65
        print(H,Q*1000,round(D,2),round(d,3),round(n,1),round(max(wd,0.3),2),round(nb),round(P),round(150/n,1))
print("\n== 3. Gear train")
for (Np,Nw,pitch) in ((65,16,90),(33,8,80)):
    print(Np,Nw,pitch,"PD",round(Np*pitch/pi,1),round(Nw*pitch/pi,1),"ratio",round(Np/Nw,4),"gcd",gcd(Np,Nw))
r1=65/16; r2=33/8; n1=8.8*r1; n2=n1*r2; print("rpm",round(n1,2),round(n2,2),"total",round(r1*r2,3))
n_exact=60*1.2/(pi*2.6); print("exact wheel rpm",round(n_exact,3),"stone",round(n_exact*r1*r2,1))
print("centre dist stage1",round((65+16)*90/pi/2,1),"mm; stage2",round((33+8)*80/pi/2,1),"mm")
print("chord stone nut",round(8*80/pi*sin(pi/8),1),"mm; wallower chord",round(16*90/pi*sin(pi/16),1))
P=9.81*40*3*0.65; om=8.8*2*pi/60; T=P/om; Rp=65*90/pi/2000
print("P",round(P,1),"T",round(T,1),"F pit",round(T/Rp,1),"N; pitch line speed",round(om*Rp,3),"m/s; F=P/v",round(P/(om*Rp),1))
T2=T/r1; R2=33*80/pi/2000; print("stage2 torque",round(T2,1),"F",round(T2/R2,1))
print("stone torque at 650W, 147.5 rpm",round(650/(147.5*2*pi/60),1),"N m; rim force on 0.45 m radius",round(650/(147.5*2*pi/60)/0.45,1),"N")
# cog bending
b=0.12; t=0.040; h=0.063; Z=b*t**2/6
for F in (891,3*891):
    M=F*h; sg=M/Z/1e6; print("cog F",F,"M",round(M,1),"stress MPa",round(sg,2))
MOR=15200*0.00689476; print("white oak MOR 15200 psi =",round(MOR,1),"MPa; safety on 3x load:",round(MOR/(3*891*h/Z/1e6),1))
print("\n== 4. Stone speed/weight/burst")
for D in (0.6,0.9,1.0,1.2): print(D,"rpm",round(140/D,1),"rim speed",round(pi*D*(140/D)/60,2))
for rho in (2600,2700,2750):
    print("rho",rho,"mass 0.9x0.15",round(rho*pi*0.45**2*0.15), "with 0.12 eye", round(rho*(pi*0.45**2-pi*0.06**2)*0.15))
rho=2700; nu=0.25
def sig(vrim,b,a):
    om=vrim/b; return rho*om**2*(3+nu)/8*(2*b*b+a*a*(2-2*nu)/(3+nu))
b=0.45; a=0.06
for vr in (7.33,15,30,60):
    print("rim",vr,"m/s hoop stress at eye MPa",round(sig(vr,b,a)/1e6,3))
sig_t=4.8e6
vb=7.33*sqrt(sig_t/sig(7.33,b,a)); print("burst rim speed (4.8 MPa)",round(vb,1),"m/s = factor",round(vb/7.33,1),"; rpm",round(vb/b*60/(2*pi)))
vb2=7.33*sqrt(0.5e6/sig(7.33,b,a)); print("flawed stone 0.5 MPa -> ",round(vb2,1),"m/s, factor",round(vb2/7.33,1))
print("\n== 5. Output")
for P in (300,500,650,800,1500):
    print(P,"W:", [round(P/e,1) for e in (100,50)],"kg/h at 100..50 Wh/kg")
print("modern roller mill 65-74 kWh/t => Wh/kg 65-74; ratio to 50-100 band midpoint")
print("40 people * 0.5 kg =",40*0.5,"kg; at 10 kg/h:",40*.5/10,"h")
