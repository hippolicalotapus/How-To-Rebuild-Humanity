# Extra worked examples for D08 ch01 (run: python3 D08_ch01_extra.py)
import math
R=6371e3
def stations(total_km, spacing_km): return math.ceil(total_km/spacing_km)+1
print("stations for 60 km at 12 km spacing:", stations(60,12), " hops:", math.ceil(60/12))
# Morse unit counts
M={'A':'.-','B':'-...','C':'-.-.','D':'-..','E':'.','F':'..-.','G':'--.','H':'....','I':'..','J':'.---','K':'-.-','L':'.-..','M':'--','N':'-.','O':'---','P':'.--.','Q':'--.-','R':'.-.','S':'...','T':'-','U':'..-','V':'...-','W':'.--','X':'-..-','Y':'-.--','Z':'--..',
'0':'-----','1':'.----','2':'..---','3':'...--','4':'....-','5':'.....','6':'-....','7':'--...','8':'---..','9':'----.'}
def units(msg):
    words=msg.split(); tot=0
    for wi,w in enumerate(words):
        for ci,c in enumerate(w):
            code=M[c]; tot+=sum(1 if s=='.' else 3 for s in code)+(len(code)-1)
            if ci<len(w)-1: tot+=3
        if wi<len(words)-1: tot+=7
    return tot
for m in ["SEND WATER PUMP PARTS TO NORTH CAMP","PARIS","SOS","BRIDGE OUT AT 4 7 1 9 3 6","471936"]:
    u=units(m); print(m,u,"units;",[round(u*1.2/w,1) for w in (5,10)],"s at 5,10 WPM")
# check digit decoder examples
def chk(d):
    c=sum((i+1)*x for i,x in enumerate(d))%11
    return 'X' if c==10 else str(c)
for n in ["47193","20817","5519"]:
    d=[int(x) for x in n]; print(n,"-> check",chk(d))
# a copy error: 47193 6 copied as 41793 6
print("swap 4 7 1 9 3 -> 4 1 7 9 3 check", chk([4,1,7,9,3]), "(sent 6)")
print("single error 47183 check", chk([4,7,1,8,3]))
# mirror angle: sun elevation and mirror normal bisector
import math
def bisector(sun_az,sun_el,tgt_az,tgt_el):
    def v(a,e): a=math.radians(a);e=math.radians(e);return (math.cos(e)*math.sin(a),math.cos(e)*math.cos(a),math.sin(e))
    s=v(sun_az,sun_el); t=v(tgt_az,tgt_el); n=[s[i]+t[i] for i in range(3)]
    L=math.sqrt(sum(x*x for x in n)); n=[x/L for x in n]
    return math.degrees(math.atan2(n[0],n[1]))%360, math.degrees(math.asin(n[2]))
print("mirror normal az,el for sun az180 el30, target az 90 el 0:", [round(x,1) for x in bisector(180,30,90,0)])
ang=math.degrees(math.acos(sum(a*b for a,b in zip((0,-0.866,0.5),(1,0,0)))))
print("angle between sun ray dir and target dir", round(ang,1))
# pendulum
g=9.81; T=2.0; L=g*T**2/(4*math.pi**2); print("pendulum L for 2.00 s period:",round(L,4)); 
print("pendulum L for 1.00 s period:", round(g/(4*math.pi**2),4))
print("1 s unit -> WPM", 1.2/1.0)
# horizon for hilltop 30 m and 60 m
for h in (30,60):print(h, round(math.sqrt(2*R*h+h*h)/1000,2))
print("two hills 30 and 60:", round((math.sqrt(2*R*30+900)+math.sqrt(2*R*60+3600))/1000,2))
# time at which 100-sign message with 12-char checked group
print("2D parity 5x5: bits",25,"total",35)
