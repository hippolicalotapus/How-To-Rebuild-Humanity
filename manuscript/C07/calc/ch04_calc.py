# C07 ch04 arithmetic. Inputs from Table A (dev draft C07 ch2) and Table B (MontGuide). Run: python3 -I ch04_calc.py
A = {0:(137,1840),0.5:(131,1721),1:(127,1621),1.5:(123,1524),2:(116,1404),2.5:(108,1278),3:(101,1165),4:(88,957)}
B = {"barley":(1269,1522),"wheat":(1538,1665),"oat":(1483,1738),"flax":(1603,1801)}
def G(dT):
    ks=sorted(A)
    for a,b in zip(ks,ks[1:]):
        if a<=dT<=b: return A[a][1]+(A[b][1]-A[a][1])*(dT-a)/(b-a)
def dTmax(req):
    ks=sorted(A)
    for a,b in zip(ks,ks[1:]):
        if A[a][1]>=req>=A[b][1]: return a+(A[a][1]-req)/(A[a][1]-A[b][1])*(b-a)
print("crop margins (GDD0 available - required), low end / high end")
for dT in (0,1,2):
    for c,(lo,hi) in B.items(): print(dT,c,round(G(dT)-lo),round(G(dT)-hi))
print("largest cooling absorbed (low end, high end)")
for c,(lo,hi) in B.items(): print(c,round(dTmax(lo),2),round(dTmax(hi),2))
# germination sowing rate: sow rate multiplier = 1/(g/100)
for g in (95,90,80,70,60,50): print("germ",g,"sow multiplier",round(100/g,2))
# 50-seed test: each seed = 2 percent
print("50 seeds, 41 sprouts =",41/50*100,"%")
# seed reserve: land L ha, seeding rate r kg/ha, failed years n
L,r=2.0,100.0   # invented example: 2 ha barley, 100 kg/ha
germ=0.85
one=L*r/germ
print("one sowing kg",round(one,1))
for n in (1,2,3): print("seed for",n,"sowings kg",round(one*n,1))
# trial land: 4 varieties x 2 sites x 4 m2
print("trial m2 per crop",4*2*4)
# trial plot seed: 100 seeds per m2 example
print("trial seeds per plot of 4 m2 at 300 seeds/m2:",4*300)
# split reserve across 3 places, one lost
tot=3*one
print("split in 3, one lost leaves",round(tot*2/3,1),"of",round(tot,1))
