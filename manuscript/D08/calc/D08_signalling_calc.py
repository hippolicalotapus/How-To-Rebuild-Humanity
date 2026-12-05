"""D08 Ch1 calculations: line-of-sight range, heliograph beam, Morse timing, check digits. Run from repo root."""
import math, random, itertools
R=6371.0e3  # m, mean Earth radius (assumed standard value)
print("== Horizon distance (geometric) d=sqrt(2Rh+h^2), and optical with refraction R_eff=R/(1-k), k=0.13 (assumed)")
def dgeo(h,Re=R): return math.sqrt(2*Re*h+h*h)
Reff=R/(1-0.13)
print("coef 3.57*sqrt(h): sqrt(2R)=",round(math.sqrt(2*R)/1000,3),"km per sqrt(m); refracted:",round(math.sqrt(2*Reff)/1000,3))
for h in (2,5,10,20,50,100,300):
    print(f"h={h:4d} m  geometric {dgeo(h)/1000:6.2f} km   refracted {dgeo(h,Reff)/1000:6.2f} km")
print("== Eye 2 m to a tower of 10 m (geometric): ",round((dgeo(2)+dgeo(10))/1000,2),"km")
print("== Two equal towers spacing S: height to clear a flat sea-level-smooth earth (grazing) h=(S/2)^2/(2R)")
for S in (10e3,12e3,15e3,30e3):
    print(f"S={S/1000:4.0f} km  h={ (S/2)**2/(2*R):6.2f} m geometric   {(S/2)**2/(2*Reff):6.2f} m refracted")
print("== Midpoint bulge of earth between two points S apart: S^2/(8R)")
for S in (10e3,12e3,15e3,30e3): print(f"S={S/1000:.0f} km bulge {S*S/(8*R):.2f} m")
print("== Heliograph: sun angular diameter 0.533 deg (assumed 0.53)")
sun=math.radians(0.533)
print("beam width per km =",round(1000*math.tan(sun),3),"m/km (flat mirror, plus mirror width)")
mir=0.127
for D in (5,10,25,50):
    w=mir+D*1000*math.tan(sun)
    P=1000*0.85*math.pi*(mir/2)**2   # W, assumes 1000 W/m2 sun normal to mirror, 85% reflectance, mirror facing sun
    # mirror presented to the sun at angle: effective area reduces; ignore, state as upper bound
    E=P/(math.pi/4*w*w)
    print(f"D={D:3d} km beam diameter {w:7.1f} m   reflected power upper bound {P:.1f} W   mean irradiance {E*1000:.3f} mW/m2")
print("mirror turn theta moves beam 2*theta: 0.1 deg mirror -> beam 0.2 deg ->",round(10000*math.tan(math.radians(0.2)),1),"m at 10 km")
print("sight rod: target 2 mm wide at 0.5 m -> angle",round(math.degrees(math.atan(0.002/0.5)),3),"deg;  sun half-width",round(0.533/2,3))
print("== Morse timing")
M={'A':'.-','B':'-...','C':'-.-.','D':'-..','E':'.','F':'..-.','G':'--.','H':'....','I':'..','J':'.---','K':'-.-','L':'.-..','M':'--','N':'-.','O':'---','P':'.--.','Q':'--.-','R':'.-.','S':'...','T':'-','U':'..-','V':'...-','W':'.--','X':'-..-','Y':'-.--','Z':'--..',
'0':'-----','1':'.----','2':'..---','3':'...--','4':'....-','5':'.....','6':'-....','7':'--...','8':'---..','9':'----.'}
def units(text):
    words=text.upper().split(); tot=0
    ws=[]
    for w in words:
        ls=[]
        for ch in w:
            c=M[ch]; ls.append(sum(1 if s=='.' else 3 for s in c)+(len(c)-1))
        ws.append(sum(ls)+3*(len(ls)-1))
    return sum(ws)+7*(len(ws)-1)
print("PARIS units (no trailing gap):",units("PARIS")," with trailing word gap:",units("PARIS")+7)
assert units("PARIS")+7==50
for wpm in (5,10,15,20): print(f"{wpm} WPM dit={1.2/wpm*1000:.0f} ms dash={3.6/wpm*1000:.0f} ms")
msg="SEND WATER PUMP PARTS TO NORTH CAMP"
u=units(msg); print("msg",msg,"units",u,"chars",len(msg))
for wpm in (5,10,15): print(f"  {wpm} WPM: {u*1.2/wpm:.1f} s")
print("units per character for this message:",round(u/len(msg),2))
print("== Optical relay line")
N=30; S=12; hop=30.0; sign=20.0
print("stations",N,"length",N*S,"km; latency for first sign at 30 s/hop (assumed):",N*hop,"s; 100 signs pipelined add",99*sign,"s -> total",N*hop+99*sign,"s")
for Mx in (2,8,16,64): print("signs",Mx,"bits/sign",math.log2(Mx),"rate at 20 s/sign",round(math.log2(Mx)/20,3),"bit/s")
print("== Weighted mod-11 check digit, detection test")
def chk(ds):  # ds list of digits, weights 1..n
    return sum((i+1)*d for i,d in enumerate(ds))%11
def full(ds):
    c=chk(ds); return ds+[c]   # c may be 10 -> written 'X'
def valid(ds_with): 
    return sum((i+1)*d for i,d in enumerate(ds_with[:-1]))%11==ds_with[-1]
ex=[4,7,1,9,3]; print("example",ex,"check",chk(ex),"(weights 1..5: 4+14+3+36+15=",4+14+3+36+15,")","mod 11 =",(4+14+3+36+15)%11)
miss_single=0; miss_swap=0; tot_s=0; tot_w=0; ten=0
for ds in itertools.product(range(10),repeat=4):
    ds=list(ds); f=full(ds)
    if f[-1]==10: ten+=1
    for i in range(4):
        for v in range(10):
            if v!=f[i]:
                g=f[:]; g[i]=v; tot_s+=1
                if valid(g): miss_single+=1
    for i in range(3):
        if f[i]!=f[i+1]:
            g=f[:]; g[i],g[i+1]=g[i+1],g[i]; tot_w+=1
            if valid(g): miss_swap+=1
print("4-digit messages: check=10 in",ten,"of 10000; single-digit errors tested",tot_s,"missed",miss_single,"; adjacent swaps tested",tot_w,"missed",miss_swap)
# plain sum mod 10 for comparison
def s10(ds): return sum(ds)%10
ms=0;t=0
for ds in itertools.product(range(10),repeat=4):
    ds=list(ds)
    for i in range(3):
        if ds[i]!=ds[i+1]:
            g=ds[:]; g[i],g[i+1]=g[i+1],g[i]; t+=1
            if s10(g)==s10(ds): ms+=1
print("plain sum mod 10 misses adjacent swaps:",ms,"of",t)
print("== 2D parity grid single-error correction test (5x5 data bits + row and column parity)")
random.seed(8)
def enc(b):
    rp=[sum(r)%2 for r in b]; cp=[sum(b[i][j] for i in range(5))%2 for j in range(5)]; return rp,cp
ok=0;N2=5000
for _ in range(N2):
    b=[[random.randint(0,1) for _ in range(5)] for _ in range(5)]; rp,cp=enc(b)
    i,j=random.randrange(5),random.randrange(5); b[i][j]^=1
    br=[k for k in range(5) if sum(b[k])%2!=rp[k]]; bc=[k for k in range(5) if sum(b[x][k] for x in range(5))%2!=cp[k]]
    if br==[i] and bc==[j]: ok+=1
print("single flips located exactly:",ok,"of",N2)
# double errors in same row undetected by row check but caught by columns; count undetected 2-flip patterns
und=0;tot=0
for a,b2 in itertools.combinations(range(25),2):
    g=[[0]*5 for _ in range(5)]
    for p in (a,b2): g[p//5][p%5]^=1
    rp=[sum(r)%2 for r in g]; cp=[sum(g[i][j] for i in range(5))%2 for j in range(5)]
    tot+=1
    if not any(rp) and not any(cp): und+=1
print("two-bit errors undetected:",und,"of",tot)
print("overhead: 10 check bits per 25 data bits =",10/25*100,"%")
