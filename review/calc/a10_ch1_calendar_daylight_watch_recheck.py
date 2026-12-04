"""A10 Ch1 supplement B: calendar arithmetic of Vol10 Ch1 Parts 22, 28, 35-37, 40 (stdlib only).
Run: python3 a10_ch1_calendar_daylight_watch_recheck.py [svg_outdir timestamp]
Daylight uses the standard solar-declination approximation (Cooper) with -0.833 deg horizon; accuracy about +-10 min.
Latitude 53.5 N (central Alberta, Edmonton about 53.55). No outside data were opened."""
import math, sys, datetime as dt
D = dt.date
LAT = 53.5

def daylen(date, lat=LAT):
    n = date.timetuple().tm_yday
    decl = math.radians(23.44) * math.sin(2*math.pi*(284+n)/365)
    la = math.radians(lat)
    c = (math.sin(math.radians(-0.833)) - math.sin(la)*math.sin(decl)) / (math.cos(la)*math.cos(decl))
    c = max(-1, min(1, c))
    return 24*math.acos(c)/math.pi

print("== T1 Day length at 53.5 N (hours), 1st and 15th of each month ==")
rows = []
for m in range(1, 13):
    a, b = daylen(D(2027, m, 1)), daylen(D(2027, m, 15))
    rows.append((m, a, b))
    print(f" {D(2027,m,1):%b}: 1st {a:5.2f} h (night {24-a:5.2f})   15th {b:5.2f} h (night {24-b:5.2f})")
print(f" solstices: 21 Dec {daylen(D(2027,12,21)):.2f} h; 21 Jun {daylen(D(2027,6,21)):.2f} h")

print("== T2 Deadline arithmetic (Part 22) ==")
def span(a, b): return (b - a).days
print(f" adobe: last bricks 15 Jul + 28 d = {D(2027,7,15)+dt.timedelta(28):%d %b}; for walls by 15 Aug last bricks by {D(2027,8,15)-dt.timedelta(28):%d %b}")
print(f" 1 Sep to 15 Oct = {span(D(2027,9,1),D(2027,10,15))} d; 15 Oct to 1 Jun = {span(D(2026,10,15),D(2027,6,1))} d; 1 Sep to 1 Jan = {span(D(2026,9,1),D(2027,1,1))} d")
for start in (D(2026,10,1), D(2026,10,15)):
    print(f" winter of 160 / 180 d from {start:%d %b}: ends {start+dt.timedelta(160):%d %b} / {start+dt.timedelta(180):%d %b}")
print(f" 1 Jun stock check to 1 Sep = {span(D(2027,6,1),D(2027,9,1))} d; seeding danger span 25 Apr-15 May = {span(D(2027,4,25),D(2027,5,15))+1} d; harvest span 15 Aug-15 Sep = {span(D(2027,8,15),D(2027,9,15))+1} d")

print("== T3 Tender-crop margin: planting date + days to maturity vs first fall frost (Vol02: first frost early to mid Sept) ==")
print(" claim 'about 1 June plant, 100 frost-free days':")
print(f"  1 Jun + 100 d = {D(2027,6,1)+dt.timedelta(100):%d %b}")
for f in (D(2027,9,1), D(2027,9,15)):
    print(f"  days from 1 Jun to frost on {f:%d %b} = {span(D(2027,6,1),f)}")
print(" harvest-ready date (planting + maturity days); '*' = after 1 Sep (early frost), '**' = after 15 Sep (late frost):")
mats = (55, 65, 75, 85, 95, 105)
print("  plant      " + "".join(f"{m:>9d}d" for m in mats))
for p in (D(2027,5,25), D(2027,6,1), D(2027,6,8), D(2027,6,15)):
    cells = []
    for m in mats:
        e = p + dt.timedelta(m)
        flag = "**" if e > D(2027,9,15) else ("*" if e > D(2027,9,1) else "")
        cells.append(f"{e:%d %b}{flag}".rjust(10))
    print(f"  {p:%d %b}   " + "".join(cells))
print(" latest planting date for maturity M so that harvest is ready by 1 Sep / 15 Sep:")
for m in mats:
    print(f"  M={m:3d}: plant by {D(2027,9,1)-dt.timedelta(m):%d %b} / {D(2027,9,15)-dt.timedelta(m):%d %b}")
print(f" potatoes planted 10-20 May: 100-120 d to maturity -> {D(2027,5,10)+dt.timedelta(100):%d %b} to {D(2027,5,20)+dt.timedelta(120):%d %b}")
print(f" cereals sown 25 Apr-15 May, 90-110 d -> {D(2027,4,25)+dt.timedelta(90):%d %b} to {D(2027,5,15)+dt.timedelta(110):%d %b}")

print("== T4 Starting-date table: ration fraction with 122 d of food (Part 21.1 example) ==")
food_days = 29.3e6/(100*2400)
print(f" days of food = {food_days:.1f}")
print(" start      d to 1 Sep  d to 15 Sep  d to 1 Nov    fraction@1Sep  @15Sep  @1Nov   (335 d fraction = %.1f%%)" % (food_days/335*100))
for s in (D(2026,10,1), D(2026,11,1), D(2026,12,1), D(2027,1,1), D(2027,2,1), D(2027,3,1), D(2027,4,1)):
    t = [span(s, D(s.year if s.month < 9 else s.year+1, mm, dd)) for mm, dd in ((9,1),(9,15),(11,1))]
    fr = [food_days/x*100 for x in t]
    print(f" {s:%d %b %Y}  {t[0]:6d}  {t[1]:9d}  {t[2]:9d}    {fr[0]:8.1f}%  {fr[1]:6.1f}%  {fr[2]:6.1f}%")
print(f" 1 Dec + 9 months = 1 Sep ({span(D(2026,12,1),D(2027,9,1))} d); + 10 months = 1 Oct ({span(D(2026,12,1),D(2027,10,1))} d); 1 Dec + 335 d = {D(2026,12,1)+dt.timedelta(335):%d %b %Y}")
print(" food days needed for 40% floor: T*0.40:", {s: round(0.40*t) for s, t in (("1 Dec->1 Sep", 274), ("1 Dec->15 Sep", 288), ("1 Oct->1 Sep", 335))})

print("== T5 Hay left on 1 March for feeding seasons (uniform use) ==")
for a, b in ((D(2026,10,15), D(2027,4,30)), (D(2026,11,1), D(2027,4,30)), (D(2026,11,1), D(2027,5,15)), (D(2026,10,15), D(2027,5,15))):
    tot = span(a, b); el = span(a, D(2027,3,1))
    print(f" feed {a:%d %b}-{b:%d %b} ({tot} d): used by 1 Mar {el/tot*100:.1f}%, left {100-el/tot*100:.1f}%")

print("== T6 Fire-watch rota: two on watch, 4-hour shifts, sunset to sunrise ==")
print(" month  night h  shifts  watchers/night  group of adults:  8   12   20   30  (nights between turns)")
for m, a, b in rows:
    d = daylen(D(2027, m, 15)); night = 24 - d
    sh = math.ceil(night/4); w = 2*sh
    print(f" {D(2027,m,1):%b}   {night:6.1f}  {sh:6d}  {w:14d}               " + "  ".join(f"{A/w:4.1f}" for A in (8,12,20,30)))
print(" person-hours of watch per night in December at 2 watchers:", 2*math.ceil((24-daylen(D(2026,12,15)))/4)*4)

print("== T7 Bakery (Part 40) ==")
flour = 100*0.363; bread = flour*1.35
print(f" 100 people x 0.363 kg flour = {flour:.1f} kg; x1.35 = {bread:.1f} kg; loaves of 0.8 kg = {bread/0.8:.1f}")
for per in (20, 25):
    print(f" firings at {per} loaves per firing = {61/per:.2f} -> {math.ceil(61/per)}")
print(" loaves per person per day:", round(61/100, 2), "; people fed per firing at 20/25 loaves:", round(20/0.61), round(25/0.61))

print("== T8 Wall-chart burn-down (Part 37) ==")
rate = (100 - 8)/span(D(2026,10,1), D(2027,9,1))
print(f" 100% on 1 Oct to 8% on 1 Sep: {span(D(2026,10,1),D(2027,9,1))} d, {rate:.3f} %/d = {rate*30.4:.1f} %/month straight line")
for d in (D(2026,11,1), D(2027,1,1), D(2027,3,1), D(2027,5,1), D(2027,6,1), D(2027,8,1)):
    print(f"  {d:%d %b}: {100-rate*span(D(2026,10,1),d):.1f}% left on the straight line")
print(" note: 8% 'plus reserve' on 1 Sep means a straight line cannot hold in June (tightest month) if stores are eaten early.")

print("== T9 Noon sun height and 1 m stick shadow at 53.5 N; 15 Dec night at other latitudes ==")
for lab, n in (("21 Jun", 172), ("equinox", None), ("21 Dec", 355)):
    dec = 0.0 if n is None else 23.44*math.sin(2*math.pi*(284+n)/365)
    a = 90 - LAT + dec
    print(f" {lab}: noon height {a:.1f} deg, shadow of 1 m stick {100/math.tan(math.radians(a)):.0f} cm")
for lat in (49, 53.5, 58):
    print(f" night on 15 Dec at {lat} N: {24-daylen(D(2026,12,15), lat):.1f} h; day {daylen(D(2026,12,15), lat):.1f} h")

if len(sys.argv) > 2:
    out, ts = sys.argv[1], sys.argv[2]
    W, H, L, R, T, B = 700, 460, 60, 670, 50, 380
    X = lambda doy: L + (R-L)*doy/365
    Y = lambda h: B - (B-T)*(h-6)/(20-6)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="sans-serif" font-size="12"><rect width="100%" height="100%" fill="white"/>',
         f'<text x="{W/2}" y="22" text-anchor="middle" font-size="14" font-weight="bold">A10-P09 Day length at 53.5 N with the Vol10 hard deadlines</text>']
    for h in range(6, 21, 2):
        s.append(f'<line x1="{L}" y1="{Y(h):.1f}" x2="{R}" y2="{Y(h):.1f}" stroke="#ccc"/><text x="{L-6}" y="{Y(h)+4:.1f}" text-anchor="end">{h}</text>')
    d1, d2 = D(2027,9,1).timetuple().tm_yday, D(2027,9,15).timetuple().tm_yday
    s.append(f'<rect x="{X(d1):.1f}" y="{T}" width="{X(d2)-X(d1):.1f}" height="{B-T}" fill="#ddd"/><text x="{X(d1)+2:.1f}" y="{T+12}" font-size="10">first-frost range</text>')
    pts = " ".join(f"{X(i):.1f},{Y(daylen(D(2027,1,1)+dt.timedelta(i))):.1f}" for i in range(0, 365, 5))
    s.append(f'<polyline fill="none" stroke="#000" stroke-width="2" points="{pts}"/>')
    marks = [("1 Jun", D(2027,6,1)), ("1 Sep", D(2027,9,1)), ("15 Oct", D(2027,10,15)), ("1 Dec", D(2027,12,1)), ("1 Jan", D(2027,1,1)), ("15 Apr", D(2027,4,15))]
    for k, (lab, d) in enumerate(marks):
        n = d.timetuple().tm_yday; h = daylen(d)
        s.append(f'<line x1="{X(n):.1f}" y1="{Y(h):.1f}" x2="{X(n):.1f}" y2="{B}" stroke="#000" stroke-dasharray="4,3"/><circle cx="{X(n):.1f}" cy="{Y(h):.1f}" r="3.5"/>')
        s.append(f'<text x="{X(n):.1f}" y="{B+14+ (k%2)*13}" text-anchor="middle" font-size="11">{lab}</text><text x="{X(n)+(14 if lab=='1 Jan' else 0):.1f}" y="{Y(h)-8:.1f}" text-anchor="middle" font-size="11">{h:.1f} h</text>')
    for m in range(12):
        n = D(2027, m+1, 15).timetuple().tm_yday
        s.append(f'<text x="{X(n):.1f}" y="{B+44}" text-anchor="middle" font-size="10" fill="#555">{D(2027,m+1,1):%b}</text>')
    s.append(f'<text x="{W/2}" y="{H-12}" text-anchor="middle" font-size="11">Hours of daylight (sunrise to sunset); sun-formula estimate, about +-10 min. Shaded: 1-15 Sep first-frost range (Vol02). Draft.</text></svg>')
    open(f"{out}/A10-P09-daylength-and-deadlines-{ts}.svg", "w").write("\n".join(s))
    print("wrote svg")
