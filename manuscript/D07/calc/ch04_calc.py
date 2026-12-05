"""D07 ch04 animals and harness arithmetic. Sustained draft k=0.10-0.12 (A02). Pack fractions UNVERIFIED."""
import math
g=9.81
print("A. sustained draft by animal mass (N) k .10 .12 ; kgf")
for m in (190,300,400,500,600,700,800,1000):
    print(m,round(.10*m*g),round(.12*m*g),"kgf",round(.10*m),round(.12*m))
print("\nB. evener bars: arm ratio for unequal shares: a = L*FB/(FA+FB) (A02 8.5). Equal groups:")
def arm(L,nA,nB): return L*nB/(nA+nB)
print("single vs pair (1:2), L=1.2 m, arm of the single side a (to single's hook):", round(arm(1.2,1,2),3),"; pair side b",round(1.2-arm(1.2,1,2),3))
print("pair vs triple (2:3) L=1.5:",round(arm(1.5,2,3),3),round(1.5-arm(1.5,2,3),3))
print("pair/pair equal L=1.2: ",0.6)
print("A02 table: FA:FB 1.25 -> a",round(1.2/(1+1.25),3),"1.5 ->",round(1.2/2.5,3),"2.0 ->",round(1.2/3,3))
print("A05 off-centre pin: bar 100, pin shifted 10 cm -> arms 40/60: share of animal on 40 cm side",60,"%")
print("\nC. line of draft: hame/trace hook height hA, vehicle hitch hP, trace length Lt")
for hA,hP,Lt in ((1.40,0.80,2.2),(1.40,0.60,2.2),(1.40,1.00,2.2),(1.35,0.45,2.2)):
    s=(hA-hP)/Lt; th=math.asin(s)
    F=686
    print("hA",hA,"hP",hP,"Lt",Lt,"angle",round(math.degrees(th),1),"deg; horizontal",round(F*math.cos(th)),"N vertical",round(F*s),"N (lifts vehicle front, presses shoulder)")
print("\nD. breeching/hold-back: team of 2 x 500 kg, 2000 kg wagon Crr .05 grades 6 8 10 12: Fb, per animal, share of Fs(490.5)")
for gr in (6,8,10,12):
    t=math.atan(gr/100); Fb=g*2000*(math.sin(t)-.05*math.cos(t)); print(gr,"%",round(Fb),"N per animal",round(Fb/2),"= ",round(Fb/2/490.5,2),"x Fs")
print("\nE. pack animal load = fraction of body mass: horse/mule 20-25 % (UNVERIFIED), donkey 20 %, dog 20-35 kg (A05 [VERIFY]), person 20-25 % body wt (A01)")
for m,n in ((450,'horse 450'),(400,'mule 400'),(200,'donkey 200'),(700,'draft 700')):
    print(n,[round(m*f) for f in (0.15,0.20,0.25)],"kg at 15 20 25 %")
print("A05 pack horse 80-120 kg; person 70 kg 20-25 %:",round(70*.20),round(70*.25),"kg")
print("\nF. feed per working day and per t-km (14 kg/d, A08/ch1) at 24 km")
for n,tkm in (("unpaved level 850 kg",20.4),("unpaved 5% 351 kg",8.4),("gravel level 2350",56.4),("sled iced 2200 kg",2.2*24)):
    print(n,"t-km/day",round(tkm,1),"kg feed per t-km",round(14/tkm,2),"(loaded day only; empty return doubles)", round(28/tkm,2))
print("\nG. annual feed per horse (A08 17): hay 11 kg x 180 d =",11*180,"kg ; oats 3 kg x 200 d =",3*200,"kg; land .43 + .8 ha")
print("oats ha: 600/1390 =",round(600/1390,2),"; hay 2.0/2.5 =",round(2.0/2.5,2))
print("\nH. ox vs horse: ox pace 60-80% of horse (A08): horse 24 km/day -> ox",round(24*.6,1),"-",round(24*.8,1),"km; t-km ratio")
print("\nI. team spring bottleneck (A08 32): teams needed 28*(0.4+2.5p)/window days")
for p in (0.3,0.5,0.7,1.0):
    st=28*(0.4+2.5*p); print(p,round(st),round(st/10.8,1),round(st/18.5,1))
print("\nJ. working day: 24 km in 7 h incl 2 h rest => 5 h moving, speed",round(24/5,1),"km/h ; at 4 km/h walk 6 h")
print("\nK. water: horse 30-50 L/day working (UNVERIFIED); 4 animals x 40 =",4*40,"L/day")
print("\nL. collar sizing check numbers: none; shoe: trim 6-8 weeks")
print("\nM. dogs: 20-35 kg per dog x 6 dogs:",6*20,6*35,"kg; at 25 km/day")
print("\nN. feed carried: fodder fraction (ch1): horse 14 kg/d, payload 850, 24 km/d, D km one way; limit 30 % ->days",round(.30*850/14,1),"km each way",round(.30*850/14*24/2))
