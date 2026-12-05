"""D07 ch05 winter transport arithmetic. Ice formulas: Gold P=A h^2 (A06 recheck). Stefan growth: physical constants from memory -> UNVERIFIED."""
import math
g=9.81
def th(x): return math.atan(x/100)
print("A. sled pull N per 1000 kg total, level and grades (F=m g (mu cos+sin))")
for mu in (0.02,0.05,0.10,0.30):
    print("mu",mu,[round(g*1000*(mu*math.cos(th(x))+math.sin(th(x)))) for x in (0,2,5,10)])
print("\nB. self-running grade for a sled = 100 mu %: ",{mu:100*mu for mu in (0.02,0.05,0.10,0.30)})
print("\nC. payload for one 500 kg animal, k=0.10, sled tare 300 kg: by mu and grade 0,2,5,8")
Fs=0.10*500*g
for mu in (0.02,0.05,0.10,0.30):
    print(mu,[max(round(Fs/(g*(mu*math.cos(th(x))+math.sin(th(x))))-300),0) for x in (0,2,5,8)])
print("\nD. same with 700 kg animal (Fs 686 N), tare 300")
Fs7=0.10*700*g
for mu in (0.02,0.05,0.10):
    print(mu,[max(round(Fs7/(g*(mu*math.cos(th(x))+math.sin(th(x))))-300),0) for x in (0,2,5,8)])
print("\nE. hold-back for 2500 kg sled+load, mu .05 (packed snow), .02 (iced): grades 3,5,8,10")
for mu in (0.05,0.02):
    print(mu,[round(g*2500*(math.sin(th(x))-mu*math.cos(th(x)))) for x in (3,5,8,10)])
print("\nF. rough-lock/chain: locked runner mu on snow ~0.15 (S3 value for locked tyre; UNVERIFIED), ice 0.07: holding force of locked runner carrying fraction f of weight")
for mu,l in ((0.15,'snow'),(0.07,'ice')):
    print(l,"max grade where a fully locked sled can hold at all:",100*mu,"%")
print(" rough-lock on ONE runner bearing half the weight: hold = mu*0.5*W")
for mu,l in ((0.15,'snow'),(0.07,'ice')):
    print(l,"hold 2500kg:",round(mu*0.5*2500*g),"N")
print("\nG. ice: Gold P(kg)=A h^2 ; required h = sqrt(P/A), A=4,5")
for n,P in (("person+pack 100",100),("horse+light sleigh+driver 930",930),("loaded team + sled 3180",3180),("small car 1200",1200),("3 t truck",3000),("6 t truck",6000)):
    print(n,"A4 h=",round(math.sqrt(P/4),1),"cm; A5",round(math.sqrt(P/5),1),"; white ice x2:",round(2*math.sqrt(P/4),1))
print("gold table A=4:",{h:4*h*h for h in (10,15,20,25,30,40,50)})
print("\nH. collection thresholds vs formula margin on load (A=4): thickness^2*4/load")
for n,h,P in (("person 15cm/100kg",15,100),("group 20cm/ 4x100",20,400),("horse+sleigh 25cm",25,930),("horse+sleigh 30",30,930),("team 40cm",40,3180)):
    print(n,round(4*h*h/P,2))
print("\nI. Stefan growth h^2 = 2 k dT t/(rho L); k 2.2, rho 917, L 334e3 (UNVERIFIED from memory) -- bare-ice upper bound; real with snow slower")
k,rho,L=2.2,917,334e3
for dT in (5,10,15,20):
    h1=math.sqrt(2*k*dT*86400/(rho*L)); print("mean -%dC: day1 %.1f cm"%(dT,h1*100),"days to 15cm",round((.15/h1)**2,1),"20",round((.20/h1)**2,1),"30",round((.30/h1)**2,1),"40",round((.40/h1)**2,1))
print("\nJ. icing water: 2 ruts x width 0.15 m x film 3 mm x 1000 m")
V=2*0.15*0.003*1000; print(round(V,2),"m3 =",round(V*1000),"L = ",round(V*100),"buckets of 10 L per km; film 5 mm:",round(2*.15*.005*1000*100),"buckets")
print("\nK. runner contact pressure: 2500 kg on 2 runners each 2.4 m long x 0.05 m wide (shoe)")
print(round(2500*g/(2*2.4*0.05)/1000,1),"kPa, vs horse hoof ~?? skip")
print("\nL. wheel vs sled comparison per 1000 kg: wheel Crr .05",round(.05*1000*g),"N; sled iced",round(.02*1000*g),"; packed snow .05",round(.05*1000*g),"; waxed wet snow .1",round(.1*1000*g))
print("\nM. pulk: load 1/3-1/2 of 70 kg body (A01); implied pull at mu .05 and .10:",[round(m*g*mu) for m in (23.3,35) for mu in (.05,.10)],"N; 2-5 % of body weight 686 N")
print("\nN. load spacing: 30 m between sleds; sled 4 m long: team+sled ~ 8 m; at 4 km/h passing a point every 30 m => interval",round(30/(4/3.6)),"s")
print("\nO. ice measure: holes every 20 m on a 1.2 km lake crossing:",1200//20+1,"holes; 10 min each?")
print("\nP. daily wind/cold? none computed.")
