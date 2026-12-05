"""Arithmetic for B07 ch02 and ch03. All inputs are planning assumptions, not measured."""
# ch02: days of water in store
print("days of water = litres / (people * L per person per day)")
for p in (2,4,6,10):
    for store in (20,60,100):
        row=[round(store/(p*r),1) for r in (3,5,7)]
        print(p,"people",store,"L ->days at 3,5,7 L/p/d:",row)
# ch02: fire arrival (from D2 Table 3), D = 100 m, walker 1.5 m/s
print("fire arrival D=100")
for r in (0.1,0.5,1.0,2.0,4.0):
    print(r, 100/r, 1.5*100/r)
# ch02: walking-out check. cool-hour walking 4 h/day at 3 km/h loaded
km_day=4*3
need_walk_day=6.0   # L, assumed hard-walk day in heat
print("km per walk day",km_day)
for d in (6,12,24,36):
    days=d/km_day
    print(d,"km one way ->",round(days,1),"days, water carried one way",round(days*need_walk_day,1),"L")
# ch03: daily drinking water by workload, hours at each level
rates={'rest_shade':0.10,'light':0.30,'moderate':0.50,'heavy':0.80}  # L sweat/hour assumed hot dry
base=1.5  # L/day urine+breath+food-water offset, assumed
days={
 'rest day (16 h rest, 4 h light)':{'rest_shade':20,'light':4},
 'light work day (6 h light, 18 rest)':{'rest_shade':18,'light':6},
 'farm day (4 h moderate, 2 h light, 18 rest)':{'moderate':4,'light':2,'rest_shade':18},
 'hard day (4 h heavy, 2 h moderate, 18 rest)':{'heavy':4,'moderate':2,'rest_shade':18},
}
for k,v in days.items():
    s=sum(rates[a]*h for a,h in v.items())
    print(k,"sweat",round(s,1),"drink",round(s+base,1))
# salt lost: 1 g sodium/L sweat assumed ~2.5 g salt/L
for s in (3,5,7):
    print("sweat",s,"L -> salt g",round(s*2.5,1))
# acclimatisation (NIOSH page read 2026-12-05)
d=0.2
print("new workers:",[min(100,20*(i+1)) for i in range(5)])
# ORS recipe sugar/salt per litre; cups per 15-20 min
print("1 cup 240 mL per 17.5 min =",round(240/17.5*60),"mL/h; 6 cups/h cap =",6*240,"mL/h")
# energy to cool a 60 kg adult 41->38.5 (C08 3: 3470 J/kgK)
print("kJ",60*3470*2.5/1000)
