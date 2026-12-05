"""C02 ch04 arithmetic: line-list summaries. All inputs invented for illustration."""
from datetime import date, timedelta
# Worked line list: (id, household, onset day)
cases=[(1,'H3',2),(2,'H3',4),(3,'H7',4),(4,'H3',5),(5,'H9',6),(6,'H7',7),(7,'H12',7),(8,'H9',8),(9,'H3',9),(10,'H15',9)]
hh_size={'H3':6,'H7':4,'H9':5,'H12':3,'H15':4}
n_pop=60; n_hh=14
print("cases",len(cases),"of",n_pop,"attack rate %.1f%%"%(100*len(cases)/n_pop))
from collections import Counter
c=Counter(h for _,h,_ in cases)
for h,k in sorted(c.items()):
    print(h,"cases",k,"of",hh_size[h],"household attack %.0f%%"%(100*k/hh_size[h]))
print("households affected",len(c),"of",n_hh)
# gap between first case in a household and later cases (serial-interval-like)
first={}
for _,h,d in sorted(cases,key=lambda x:x[2]): first.setdefault(h,d)
gaps=sorted(d-first[h] for _,h,d in cases if d>first[h])
print("gaps from first household case:",gaps,"median",gaps[len(gaps)//2])
# exposure window: onset day minus incubation range (planning 1-14 d, UNVERIFIED)
for d in (7,):
    print("case onset day",d,"exposure window days",d-14,"to",d-1)
# daily-check workload
people=60; per_min=0.5  # minutes per person (invented)
print("door check minutes/day",people*per_min)
# delay penalty: cases doubling every 4 d, detect at 10 vs 20 cases
for t in (10,20):
    print("detected at",t,"cases; at doubling 4 d, cases after 8 more days",t*2**2)
# reporting completeness: log shows 10, true fraction recognised 70% (invented)
print("true cases if 70%% recognised: %.0f"%(10/0.7))
