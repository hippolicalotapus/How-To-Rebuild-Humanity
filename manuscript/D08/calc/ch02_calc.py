"""D08 ch02 calculations: sound, beacons, relay-line operation. Plain python 3, no libraries. Run: python3 ch02_calc.py > ch02_calc.out.txt"""
import math, random, itertools
random.seed(20261205)

print("== A. Speed of sound c = 331.3*sqrt(T_K/273.15) m/s (ideal-gas dry-air form; 331.3 assumed [UNVERIFIED])")
def c_of(tc): return 331.3*math.sqrt((tc+273.15)/273.15)
for tc in (20,10,0,-10,-20,-30):
    c=c_of(tc); print(f"T={tc:4d} C  c={c:6.1f} m/s  delay per km={1000/c:5.2f} s  per 3 km={3000/c:5.2f} s")

print("== B. Spreading loss for a point source in open air: level drop = 20*log10(d2/d1) dB (no absorption, no wind)")
for d1,d2 in ((10,100),(100,1000),(1000,2000),(1000,3000)):
    print(f"from {d1} m to {d2} m: {20*math.log10(d2/d1):5.1f} dB")
print("doubling distance: ",round(20*math.log10(2),2),"dB")
# bell example: if a bell is 100 dB at 1 m (ASSUMED figure, not measured), level at 2 km spreading only:
L1=100.0
for d in (100,500,1000,2000,5000):
    print(f"assumed 100 dB at 1 m -> {L1-20*math.log10(d):5.1f} dB at {d} m (spreading only)")

print("== C. Sound alarm code durations (ch02 Table 4.1). short=0.5 s, long=1.5 s, gap=0.5 s between pulses, pause=3 s between repeats")
S,L,G,P=0.5,1.5,0.5,3.0
def dur(pulses,pause=P):
    t=sum(S if p=='s' else L for p in pulses)+G*(len(pulses)-1)
    return t, t+pause
codes={"assemble (1 long)":"l","help (3 short)":"sss","fire (3 long)":"lll","flood (2 short 1 long)":"ssl","stranger (2 long 1 short)":"lls","all clear (4 long)":"llll"}
for k,v in codes.items():
    a,b=dur(v); print(f"{k:28s} one burst {a:4.1f} s, burst+pause {b:4.1f} s, bursts in 60 s: {int(60//b)}")
# drum relay: village A to village F with relays every 2 km, each relay needs a reaction time r
print("== D. Sound relay chain: relay posts hear, recognise, repeat. N posts, spacing s, reaction r")
for N,s,r in ((5,2.0,20),(10,2.0,20),(10,2.0,45)):
    c=c_of(-10)
    t=N*(s*1000/c + r)
    print(f"N={N} posts, spacing {s} km, reaction {r} s, c at -10 C={c:.0f} m/s -> first burst reaches the end after {t:.0f} s = {t/60:.1f} min over {N*s:.0f} km")

print("== E. Beacon chain (one signal, fire or smoke). hop spacing and time")
for total,s in ((60,12),(120,15),(360,15)):
    hops=math.ceil(total/s); stns=hops+1
    for wait in (120,300):
        print(f"line {total} km, spacing {s} km -> {hops} hops, {stns} stations; watcher reaction+lighting {wait} s per station -> first signal at far end after {hops*wait/60:.0f} min")
print("one-bit chain, 12 stations at 5 min each:",12*5,"min")
print("two-state signalling (1 fire vs 2 fires) = 1 bit; three meanings 1,2,3 fires -> log2(3) =",round(math.log2(3),2),"bits but needs a count at every relay")
print("time to burn: a fire must be seen -- minimum lit time for a watcher scan period W=60 s and two scans:",2*60,"s")

print("== F. Beacon fuel (ASSUMED figures [UNVERIFIED]): burning rate 20 kg dry wood/h for a large visible signal fire, hours lit per alarm 2, alarms stocked 3, spare factor 1.5")
rate=20.0; hours=2.0; alarms=3; spare=1.5
kg=rate*hours*alarms*spare; print("fuel per station:",kg,"kg dry wood")
dens=450.0 # kg/m3 assumed seasoned softwood/mixed; stacked solid fraction 0.6
vol=kg/(dens*0.6); print(f"stacked volume at 450 kg/m3 solid, 60% stack fill: {vol:.3f} m3")
print("pile 1.0 m x 1.0 m x h -> height",round(vol/1.0,3),"m")
print("= about",round(kg/ (rate*hours),1),"two-hour fires")
print("firebreak: 30 m radius cleared round the fire -> cleared area",round(math.pi*30**2),"m2 =",round(math.pi*30**2/10000,2),"ha")

print("== G. Night lamp: shutter lamp Morse at 5 WPM. Message units from ch01 rule unit=1.2/WPM; 'ALL WELL' and a short query")
M={'A':'.-','B':'-...','C':'-.-.','D':'-..','E':'.','F':'..-.','G':'--.','H':'....','I':'..','J':'.---','K':'-.-','L':'.-..','M':'--','N':'-.','O':'---','P':'.--.','Q':'--.-','R':'.-.','S':'...','T':'-','U':'..-','V':'...-','W':'.--','X':'-..-','Y':'-.--','Z':'--..','0':'-----','1':'.----','2':'..---','3':'...--','4':'....-','5':'.....','6':'-....','7':'--...','8':'---..','9':'----.'}
def units(msg):
    tot=0; ws=msg.split()
    for wi,w in enumerate(ws):
        for ci,ch in enumerate(w):
            c=M[ch]; tot+=sum(1 if x=='.' else 3 for x in c)+len(c)-1
            if ci<len(w)-1: tot+=3
        if wi<len(ws)-1: tot+=7
    return tot
for m in ("OK","ALL WELL","R","N 07 OK","STN 3 DOWN USE RIDER","HOLD"):
    u=units(m); print(f"{m:24s} {u:3d} units  5 WPM {u*1.2/5:5.1f} s   8 WPM {u*1.2/8:5.1f} s")
print("Polybius (ch02 section 5): letter = row flashes, pause, column flashes. flash=0.5 s on, 0.5 s off; inter-group pause 2 s; letter gap 4 s")
rc={}
sq="ABCDEFGHIKLMNOPQRSTUVWXYZ"
for i,ch in enumerate(sq): rc[ch]=(i//5+1,i%5+1)
rc['J']=rc['I']
def poly(msg):
    t=0
    for ch in msg:
        if ch==' ': t+=4; continue
        r,c=rc[ch]; t+= (r+c)*1.0 + 2 + 4
    return t
for m in ("ALL WELL","HELP"):
    print(m,"Polybius time",poly(m),"s;  Morse 5 WPM",round(units(m)*1.2/5,1),"s")
tot=sum(sum(rc[c]) for c in sq)/25
print("average flashes per letter over the 25 squares:",tot)

print("== H. Station roster arithmetic")
def people(shifts_per_day, per_shift, off_fraction):
    # on-duty slots per day / (duty days available per person) ; person works workdays of the cycle
    return math.ceil(shifts_per_day*per_shift/(1-off_fraction))
print("Person-hours per station per day = persons_on_post * hours_staffed. One person works a duty day of 8 h on watch, 6 of 7 days.")
def need(N,persons_on_post,hours,reserve=0.0):
    ph=N*persons_on_post*hours
    return ph, math.ceil(ph/(8*6/7)*(1+reserve))
for N in (6,12,30):
    for pp,hrs,label in ((2,8,'2 on post, daylight 8 h'),(1,8,'1 on post, daylight 8 h'),(1,24,'1 awake round the clock'),(2,24,'2 on post round the clock')):
        ph,pers=need(N,pp,hrs)
        ph2,pers2=need(N,pp,hrs,0.2)
        print(f"{N:2d} stations, {label:26s}: {ph:5d} person-hours/day -> {pers:3d} people; with 20% reserve {pers2:3d} people")
print("Cold relief (central Alberta): in hard frost swap the person on post every 1 h; a post staffed by 1 on post + 1 warming needs 2 persons for each post-slot.")
for h in (1,2,4,8):
    print(f"post shift {h} h: {24//h} changeovers per 24 h per post")
print("== I. Reliability of a chain with no bypass and with skip-link")
for p in (0.99,0.97,0.95,0.90):
    for N in (6,12,30):
        print(f"each station up with p={p:.2f}, N={N:2d}: whole line up (no bypass) = {p**N:.3f}")
print("with a bypass that lets station i talk to i+2 when i+1 is down (needs spacing short enough; ch01 Table 6.2). Line fails only if two adjacent stations are down at once.")
def bypass_ok(N,p):
    # dynamic programming over stations: state=whether previous station is down. line broken if two adjacent down (ends must be up)
    # ends: first and last must be up; interior any with no two adjacent down
    # count prob that sequence of N with first,last up and no two adjacent down
    a_up=p; a_down=0.0  # prob mass ending in up/down after station 1 (station 1 must be up)
    for i in range(2,N+1):
        nu=(a_up+a_down)*p
        nd=a_up*(1-p) if i<N else 0.0
        a_up,a_down=nu,nd
    return a_up
for p in (0.99,0.97,0.95,0.90):
    print(f"p={p:.2f}: N=12 no bypass {p**12:.3f}  with skip-one bypass {bypass_ok(12,p):.3f};  N=30 no bypass {p**30:.3f} with bypass {bypass_ok(30,p):.3f}")
# Monte Carlo check for N=12,p=0.95
def mc(N,p,n=200000):
    ok=0
    for _ in range(n):
        up=[random.random()<p for _ in range(N)]
        good=up[0] and up[-1] and all(up[i] or up[i+1] for i in range(N-1))
        ok+=good
    return ok/n
print("Monte Carlo check N=12 p=0.95 bypass:",round(mc(12,0.95),3),"(DP:",round(bypass_ok(12,0.95),3),")")

print("== J. Acknowledgement and retry timing on a relay line")
def expected_time(N,t_hop,t_ack,p_hop_loss,max_retry=3):
    # each hop: attempt takes t_hop; if lost (prob q) wait t_ack then retry; expected time per hop with unlimited retry
    q=p_hop_loss
    e=t_hop/(1-q) + t_ack*q/(1-q)
    return N*e
for q in (0.0,0.05,0.10,0.20):
    print(f"N=12, t_hop=60 s, ack timeout 120 s, per-hop loss {q:.2f}: expected end-to-end first-sign time {expected_time(12,60,120,q)/60:.1f} min")
print("probability that a hop needs at least one retry among 12 hops, q=0.05:",round(1-(0.95)**12,3))
print("probability a 3-attempt limit fails on a hop for q=0.10, 0.20:",0.10**3,0.20**3)

print("== K. Queue at a station: arrivals lam messages/hour, service s min each. Utilisation rho=lam*s/60")
for lam,s in ((2,10),(4,10),(5,10),(6,10),(8,5)):
    rho=lam*s/60
    print(f"lam={lam}/h service {s} min: utilisation {rho:.2f}"+("  QUEUE GROWS WITHOUT LIMIT" if rho>=1 else f"  mean wait (M/M/1 form, assumed model) {rho/(1-rho)*s:.1f} min"))
print("a relay line of mirror/lamp at 5 WPM moves about 1 message of 35 characters per ~72 s of sending: capacity per hour per station if only sending:",int(3600/72),"(ignores copying, check, read-back)")
print("with read-back and copying, assume 6 min per 35-char message (ASSUMED): capacity",int(60/6),"messages/hour/station")

print("== L. Test-fire schedule: monthly tests, 12 months, 8 stations -> signals per year; false-alarm risk if no test notice (see warning)")
print("test messages per year if each station sends 1 per week to each neighbour:",8*2*52)
print("drill rate for alarm code: 4 per year, each station 8 signals -> 32 code presentations/yr per person.")
