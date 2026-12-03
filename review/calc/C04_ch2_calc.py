"""C04 Ch2 calculations. Run: python3 review/calc/C04_ch2_calc.py
Sourced formulas: NOAA SWPC D-RAP documentation (read 2026-12-04); NCEI geomagnetic pole (WMM2025, read 2026-12-04).
Anything marked ASSUMED is an input chosen for a worked example, not a measurement."""
import math
d2r = math.radians
print("T1 HAF = 10*log10(flux W/m2) + 65 MHz at sub-solar point (D-RAP doc); NOAA table: M1 15, M5 20, X1 25, X5 30")
for name, f in (("M1",1e-5),("M5",5e-5),("X1",1e-4),("X5",5e-4),("X10",1e-3),("X20",2e-3)):
    print(f"  {name:3} flux={f:.1e} HAF={10*math.log10(f)+65:6.2f} MHz")
print("T2 HAF away from sub-solar point: HAF*cos(chi)^0.75 ; X1 and X5 flares")
for name, haf in (("M5",20.0),("X1",25.0),("X5",30.0)):
    print("  ",name, " ".join(f"chi={c}:{haf*math.cos(d2r(c))**0.75:5.1f}" for c in (0,30,45,60,75,85)))
print("T3 absorption A(f)=(f0/f)^1.5*A(f0); f0=HAF where A=1 dB. X1 flare HAF=25")
for haf in (25.0,):
    for f in (3.5,5,7,10,14,18,21,25,30):
        print(f"  f={f:5.1f} MHz A={(haf/f)**1.5:6.2f} dB")
print("  oblique scaling 1/sin(alpha): at 10 MHz X1 vertical", round((25/10)**1.5,2),"dB; alpha=30 deg ->", round((25/10)**1.5/math.sin(d2r(30)),2),"dB")
print("T4 recovery time formulas (D-RAP), flux X-ray")
def rec(flux, k=None):
    lg=math.log10(flux)
    if -5.0<=lg<=-3.3: return 32.19*lg**2+323.45*lg+837.2
    if lg>-3.3: return 100*lg+450
    return None
for name,f in (("M1",1e-5),("M5",5e-5),("X1",1e-4),("X5",5e-4),("X10",1e-3),("X20",2e-3)):
    print(f"  {name:3} {rec(f):7.1f} min   (NOAA table: M1 25, M5 40, X1 60, X5 120)")
print("T5 SEP: Dur=24.235*log10(J/15) h, J=>10MeV flux pfu; empirical, 30 largest events 1997-2003")
for S,J in (("S2",100),("S3",1000),("S4",10000),("S5",100000)):
    print(f"  {S} J={J} Dur={24.235*math.log10(J/15):5.1f} h")
print("T6 polar cap absorption at 30 MHz daytime Ad=0.115*sqrt(J>5.2MeV); J ASSUMED 100,1000,10000")
for J in (100,1000,10000):
    a30=0.115*math.sqrt(J)
    print(f"  J={J}: A30={a30:.2f} dB; at 10 MHz x(30/10)^1.5={a30*3**1.5:.1f} dB; at 5 MHz {a30*6**1.5:.1f} dB")
print("T7 geomagnetic latitude: sin(phim)=sin(phi)sin(phip)+cos(phi)cos(phip)cos(lam-lamp); pole 80.79N 72.76W geocentric (WMM2025)")
phip, lamp = 80.79, -72.76
def gml(lat, lon):
    s = math.sin(d2r(lat))*math.sin(d2r(phip))+math.cos(d2r(lat))*math.cos(d2r(phip))*math.cos(d2r(lon-lamp))
    return math.degrees(math.asin(s))
places=[("Yellowknife",62.45,-114.37),("Fort McMurray",56.73,-111.38),("Edmonton",53.55,-113.49),("Red Deer",52.27,-113.81),("Calgary",51.05,-114.07),("Lethbridge",49.69,-112.84),("Winnipeg",49.90,-97.14),("Toronto",43.65,-79.38),("Miami",25.76,-80.19),("London UK",51.51,-0.13),("Reykjavik",64.15,-21.94),("Moscow",55.76,37.62)]
for n,la,lo in places:
    print(f"  {n:14} {la:6.2f} {lo:8.2f} -> {gml(la,lo):5.1f} deg")
print("  geodetic vs geocentric latitude difference max about", round(0.1924*1,2),"deg at 45 deg (0.1924 deg=11.5 arcmin, standard)")
print("T8 solar declination: simple cos formula vs Spencer 1971 series (author-remembered coefficients)")
def d_simple(N): return -23.44*math.cos(d2r(360/365*(N+10)))
def d_sp(N):
    B=2*math.pi*(N-1)/365
    return math.degrees(0.006918-0.399912*math.cos(B)+0.070257*math.sin(B)-0.006758*math.cos(2*B)+0.000907*math.sin(2*B)-0.002697*math.cos(3*B)+0.00148*math.sin(3*B))
dates=[("1 Jan",1),("1 Feb",32),("1 Mar",60),("21 Mar",80),("1 Apr",91),("1 May",121),("1 Jun",152),("21 Jun",172),("1 Jul",182),("1 Aug",213),("1 Sep",244),("23 Sep",266),("1 Oct",274),("1 Nov",305),("1 Dec",335),("3 Dec",337),("21 Dec",355)]
mx=0
for n,N in dates:
    a,b=d_simple(N),d_sp(N); mx=max(mx,abs(a-b))
    print(f"  {n:7} N={N:3} simple={a:6.2f} spencer={b:6.2f}")
print("  max difference", round(mx,2),"deg")
print("T9 equation of time (min) E=9.87 sin2B' -7.53 cosB' -1.5 sinB', B'=360(N-81)/364")
def eot(N):
    B=d2r(360*(N-81)/364); return 9.87*math.sin(2*B)-7.53*math.cos(B)-1.5*math.sin(B)
for n,N in (("11 Feb",42),("15 Apr",105),("14 May",134),("26 Jul",207),("3 Nov",307),("3 Dec",337),("25 Dec",359)):
    print(f"  {n:7} N={N} E={eot(N):6.1f} min")
print("T10 noon altitude method lat = 90 - alt + dec")
N=337; dec=d_sp(N); print(f"  3 Dec dec={dec:.2f}; Edmonton lat 53.55 -> noon alt={90-53.55+dec:.2f}; 1 m stick shadow={1/math.tan(d2r(90-53.55+dec)):.2f} m")
sh=3.94; alt=math.degrees(math.atan(1/sh)); print(f"  measured shadow {sh} m -> alt {alt:.2f}; lat = {90-alt+dec:.2f}")
print("  1 deg altitude error =", round(2*math.pi*6371/360,1),"km")
print("  shadow length table for 1 m stick vs altitude:")
for a in (10,15,20,30,45,60,70):
    print(f"   alt {a:2} -> shadow {1/math.tan(d2r(a)):6.2f} m")
print("T11 longitude from solar noon: lon(deg W)=15*(UTC noon h -12) + 15*E/60 sign check")
print("  1 min time error =", 15/60, "deg; at 53.55 N =", round(0.25*math.cos(d2r(53.55))*2*math.pi*6371/360,1), "km; at equator", round(0.25*2*math.pi*6371/360,1))
print("  EoT 16 min = ", 16*0.25, "deg")
print("T12 line-of-sight d=3.57*sqrt(h) km geometric; 4.12*sqrt(h) with k=4/3")
print("  coefficient geometric", round(math.sqrt(2*6371e3)/1000,3), "k=4/3", round(math.sqrt(2*6371e3*4/3)/1000,3))
for h in (2,10,30,100):
    print(f"  h={h:3} m geom {3.57*h**.5:5.1f} km, refr {4.122*h**.5:5.1f} km")
for h1,h2 in ((2,2),(2,10),(2,30),(30,30),(30,100),(100,100)):
    print(f"  pair {h1}+{h2} m: {4.122*(h1**.5+h2**.5):5.1f} km")
print("T13 longitude from true solar noon: lon_east_deg = 15*(12 - T_UTC_h - E/60)  (E minutes, positive = sun ahead of mean)")
Ed=eot(337)
mean_noon_h = 12 + 113.49/15
print(f"  Edmonton mean noon UTC = {mean_noon_h:.4f} h = {int(mean_noon_h)}:{(mean_noon_h%1)*60:05.2f}; true noon 3 Dec = {(mean_noon_h-Ed/60):.4f} h = {int(mean_noon_h-Ed/60)}:{((mean_noon_h-Ed/60)%1)*60:05.2f}")
T=19+25/60
print(f"  observed 19:25 UTC -> lon = {15*(12-T-Ed/60):.2f} deg (east positive)")
T=19+31/60
print(f"  observed 19:31 UTC (6 min late) -> lon = {15*(12-T-Ed/60):.2f}; error 1.5 deg = {1.5*0.5944*111.19:.0f} km at 53.55N")
print("T14 first-of-month declination (Spencer) and equation of time (non-leap N)")
for n,N in (("1 Jan",1),("1 Feb",32),("1 Mar",60),("1 Apr",91),("1 May",121),("1 Jun",152),("1 Jul",182),("1 Aug",213),("1 Sep",244),("1 Oct",274),("1 Nov",305),("1 Dec",335)):
    print(f"  {n} N={N:3} dec={d_sp(N):6.1f} E={eot(N):6.1f} min")
print("T15 shadow ratio s/H = 1/tan(alt) for altitude 5..80 step 5")
for a in range(5,85,5):
    print(f"  alt {a:2} ratio {1/math.tan(d2r(a)):6.2f}")
print("T16 haf for X-ray at Kp-free zenith: noon zenith angle at 53.55N on 3 Dec chi=",round(53.55+22.0,2),"HAF X1 =",round(25*math.cos(d2r(75.55))**0.75,1))
print("T17 worked: X5 flare at Edmonton local noon 3 Dec: chi=75.55; HAF =", round(30*math.cos(d2r(75.55))**0.75,1), "MHz; A at 5 MHz =", round((30*math.cos(d2r(75.55))**0.75/5)**1.5,1), "dB; at 3.5 MHz", round((30*math.cos(d2r(75.55))**0.75/3.5)**1.5,1))
print("T18 recovery example: X5 -> ", round(rec(5e-4),0), "min from peak (statistical average)")
print("T19 relay chain: 60 km with 30 m masts both ends 4.122*(sqrt30*2)=", round(4.122*2*30**.5,1), "km per hop; hops for 60 km =", math.ceil(60/(4.122*2*30**.5)), " ; for 120 km:", math.ceil(120/(4.122*2*30**.5)))
