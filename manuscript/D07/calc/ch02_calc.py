"""D07 ch02 calculations. Run: python3 ch02_calc.py > ch02_calc.out.txt"""
import math
g=9.81
def th(gr): return math.atan(gr/100)
def kr(c,gr): t=th(gr); return c*math.cos(t)+math.sin(t)
surf=[("Rail",0.0065),("Rolled gravel",0.02),("Unpaved road",0.05),("Medium soil",0.08),("Soft sand",0.30)]
print("A. draw force N per 1000 kg total")
for n,c in surf: print(n,c,[round(g*1000*kr(c,x)) for x in (0,2,5,10,15)])
print("\nB. payload kg, 500 kg animal, tare 150, k=0.10 and k=0.12")
for k in (0.10,0.12):
    print("k",k)
    for n,c in surf: print(n,[max(round(k*500*g/(g*kr(c,x))-150),0) for x in (0,1,2,5,10)])
print("\nC. worked: 500 kg horse k=.10 unpaved level, 5%")
Fs=0.10*500*g; print("Fs",Fs, "M level",Fs/(g*kr(.05,0)),"M 5%",Fs/(g*kr(.05,5)))
print("\nD. max grade a given total mass can be pulled at (Fs=490.5 N), unpaved .05, by total mass")
for M in (600,800,1000,1200):
    # solve Crr cos + sin = Fs/(M g)
    r=Fs/(M*g); lo,hi=0,60
    for _ in range(60):
        mid=(lo+hi)/2
        if kr(.05,mid)<r: lo=mid
        else: hi=mid
    print(M,"kg ->",round(lo,2),"% (0 if r<Crr)" if r>=.05 else "cannot move on level")
print("\nE. hold-back force N for 2000 kg wagon Crr .05, grades")
for x in (3,5,8,10,12,15): print(x,round(g*2000*(math.sin(th(x))-.05*math.cos(th(x)))))
print("\nF. stopping distance locked wheel, 4 and 8 km/h, plus 1 s reaction")
for v in (4,8):
    vm=v/3.6
    for mu,l in ((0.65,"dry earth"),(0.40,"wet earth"),(0.15,"hard snow"),(0.07,"ice")):
        row=[]
        for x in (0,5,10,15):
            a=g*(mu*math.cos(th(x))-math.sin(th(x)))
            row.append("-" if a<=0 else round(vm*vm/(2*a)+vm*1.0,2))
        print(v,l,row)
print("\nG. limit grades where locked wheel can just stop: tan = mu")
for mu,l in ((0.65,"dry"),(0.4,"wet"),(0.15,"snow"),(0.07,"ice")): print(l,round(100*mu,1),"%")
print("\nH. block brake force: lever ratio 6:1, hand 300 N, block mu 0.3 (wood on iron, assumed), wheel R .5 m")
Fh=300*6; print("block force",Fh,"retarding at rim",Fh*0.3)
print("\nI. wheelbarrow")
print("hand N", 100*g*.4/1.2, "after 0.1 m shift", 100*g*.3/1.2)
print("\nJ. day: t-km")
for n,c,x in (("unpaved level",.05,0),("unpaved 5%",.05,5),("gravel level",.02,0)):
    p=max(Fs/(g*kr(c,x))-150,0); print(n,round(p),round(p*24/1000,2),"t-km at 24 km")
print("8 t over 24 km at 20.4 t-km/day: animal-days",round(8*24/20.4,1))
print("\nK. mixed route: loaded run of 18 km level (.05) + 2 km at 8% ; limiting pitch sets load")
print("payload at 8% unpaved",round(Fs/(g*kr(.05,8))-150))
print("\nL. field test: pull 245 N total 1000 kg Crr", round(245/(1000*g),4), "; three runs 240 250 245 ->",round(sum((240,250,245))/3/(1000*g),4))
print("\nM. ramp: 600 kg barrel on 1:4 ramp (25%), Crr .03 rolling on skid? use friction mu .3 sliding: pull N")
print(round(g*600*(math.sin(th(25))+.3*math.cos(th(25)))))
print("ideal pull with rollers mu .05:",round(g*600*(math.sin(th(25))+.05*math.cos(th(25)))))
print("\nN. grade gauge 2 m rod: lift for 5, 8, 10, 12 %")
for x in (5,8,10,12): print(x,"% lift",round(2*math.sin(th(x))*100,1),"cm (exact) vs",x*2,"cm simple")
print("\nO. power at 4 km/h with 490.5 N:",round(Fs*4/3.6),"W")
assert abs(Fs-490.5)<.1
print("\nP. worked examples 8.1 and 8.2")
m=1600
print("level",round(.05*m*g),"6%",round(m*g*kr(.05,6)),"2 animals Fs",2*Fs,"ratio",round(m*g*kr(.05,6)/(2*Fs),2))
M=2*Fs/(g*kr(.05,6)); print("M at 6%",round(M),"payload",round(M-400),"Fb 6%",round(m*g*(math.sin(th(6))-.05*math.cos(th(6)))))
print("gravel 3000kg 4% Fb",round(3000*g*(math.sin(th(4))-.02*math.cos(th(4)))),"two blocks",2*540,"margin",round(1080/589,1))
print("2000kg gravel 10% pull",round(2*g*1000*kr(.02,10)))
