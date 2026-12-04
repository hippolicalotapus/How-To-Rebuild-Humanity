#!/usr/bin/env python3
"""Draw A06 plates P11-P14 (monochrome SVG). Values recomputed here with the same formulas as a06_ch6_settlement_fire_calc.py."""
import math, os
OUT = "development/illustrations/A06"
TS = "20261204T120000Z"
SIG = 5.670e-8
def F_corner(a, b, c):
    X, Y = a/c, b/c; r = math.sqrt(1+X*X); s = math.sqrt(1+Y*Y)
    return (1/(2*math.pi))*(X/r*math.atan(Y/r) + Y/s*math.atan(X/s))
def flux(T, c, W=8.0, H=2.5): return 0.9*SIG*T**4/1000*4*F_corner(W/2, H/2, c)
HEAD = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 %d" font-family="sans-serif" font-size="12" fill="none" stroke="#000" stroke-width="1.5">\n<title>%s</title>\n<rect width="800" height="%d" fill="#fff" stroke="none"/>\n'
def T(x, y, s, size=12, bold=False, anchor="start"):
    return '<text x="%s" y="%s" font-size="%d" fill="#000" stroke="none"%s text-anchor="%s">%s</text>\n' % (x, y, size, ' font-weight="bold"' if bold else '', anchor, s)
def write(name, h, title, body):
    p = os.path.join(OUT, "%s-%s.svg" % (name, TS))
    open(p, "w").write(HEAD % (h, title, h) + body + "</svg>\n"); print(p)

# ---- P11 village plan A (schematic)
b = T(20, 22, "A06-P11  Plan A, about 50 people: zones, separations and fire-break ring (schematic, scale bar below)", 14, True)
# scale: 1 px = 0.5 m ... core radius 53 m -> 106 px ; ring inner 83 m -> 166 px
cx, cy = 500, 285
b += '<circle cx="%d" cy="%d" r="166" stroke-dasharray="6 4"/>\n' % (cx, cy)          # ring inner 83 m
b += '<circle cx="%d" cy="%d" r="182" />\n' % (cx, cy)                                  # bare strip outer 91 m
b += '<circle cx="%d" cy="%d" r="232" stroke-dasharray="2 4"/>\n' % (cx, cy)            # mown outer 116 m
b += '<circle cx="%d" cy="%d" r="106"/>\n' % (cx, cy)                                   # core 53 m
b += T(cx-60, 36+0, "N / NW winter wind  ↓", 12)
b += '<g transform="translate(100,50)">'
for (x, y) in ((340, 190), (372, 178), (404, 176), (436, 182), (462, 196)):
    b += '<rect x="%d" y="%d" width="22" height="16"/>\n' % (x, y)
for (x, y) in ((340, 238), (372, 250), (404, 252), (436, 246), (462, 232)):
    b += '<rect x="%d" y="%d" width="22" height="16"/>\n' % (x, y)
b += '<rect x="395" y="213" width="26" height="20" stroke-width="2.5"/>' + T(398, 226, "HALL", 10)
b += '<circle cx="360" cy="222" r="5" stroke-width="2.5"/>' + T(310, 218, "WELL", 11, True)
b += '<rect x="500" y="300" width="40" height="22"/>' + T(504, 315, "barn", 10)
b += '<rect x="480" y="262" width="22" height="16"/>' + T(440, 286, "smithy", 10) + '</g>'
b += '<rect x="540" y="375" width="60" height="14" stroke-dasharray="3 2"/>' + T(606, 402, "latrine field (SE)", 11)
b += T(20, 60, "1 well uphill of all waste", 11) + T(20, 75, "2 house to house 6-10 m", 11) + T(20, 90, "3 houses 5 per group, 4 m lane", 11)
b += T(20, 105, "4 barn 30 m; smithy 20 m (SE)", 11) + T(20, 120, "5 latrine field 40+ m from well", 11)
b += T(20, 135, "6 barrels 7 (2 per group + 3)", 11) + T(20, 150, "7 fire reserve 22,500 L (cistern)", 11)
b += '<line x1="%d" y1="%d" x2="%d" y2="%d"/>' % (cx, cy+60, cx+106, cy+60) + T(cx+30, cy+75, "r 53 m", 11)
b += T(20, 195, "8 core circle r 53 m (solid, inner)", 11) + T(20, 210, "9 dashed circle r 83 m = ring inner edge", 11) + T(20, 225, "10 solid outer circle r 91 m = bare strip 8 m", 11) + T(20, 240, "11 dotted circle r 116 m = mown 25 m", 11)
b += '<line x1="40" y1="500" x2="140" y2="500" stroke-width="3"/>' + T(40, 518, "50 m (1 px = 0.5 m)", 11)
b += T(20, 536, "Source: review/calc/a06_ch6_settlement_fire_calc.py s6 (800 m2 gross per house ASSUMED). Core, ring and lanes are schematic; fit to the real slope.", 10)
write("A06-P11-plan-A-zones-separations-and-fire-break-ring", 548, "A06-P11 Plan A village schematic", b)

# ---- P12 wildfire timing chart
b = T(20, 22, "A06-P12  Time to arrival and the stay-or-go distance for a grass fire (6 and 12 km/h)", 14, True)
x0, y0, w, h = 70, 380, 680, 320
b += '<line x1="%d" y1="%d" x2="%d" y2="%d"/><line x1="%d" y1="%d" x2="%d" y2="%d"/>\n' % (x0, y0, x0+w, y0, x0, y0, x0, y0-h)
for d in range(0, 13, 2):
    x = x0 + d/12*w
    b += '<line x1="%.1f" y1="%d" x2="%.1f" y2="%d"/>' % (x, y0, x, y0+5) + T("%.0f" % x, y0+20, str(d), 11, anchor="middle")
for m in range(0, 121, 20):
    y = y0 - m/120*h
    b += '<line x1="%d" y1="%.1f" x2="%d" y2="%.1f"/>' % (x0-5, y, x0, y) + T(x0-8, y+4, str(m), 11, anchor="end")
b += T(x0+w/2, y0+40, "distance of fire front upwind (km)", 12, anchor="middle") + T(18, y0-h/2, "min", 12)
for R, lab in ((6, "6 km/h"), (12, "12 km/h")):
    pts = " ".join("%.1f,%.1f" % (x0 + d/12*w, y0 - (d/R*60)/120*h) for d in (0, 12 if R == 6 else 10))
    b += '<polyline points="%s" stroke-width="2.5"%s/>\n' % (pts, ' stroke-dasharray="7 4"' if R == 6 else "")
b += T(x0+w*0.70, y0-h*0.97, "6 km/h: 10 min per km (dashed)", 11) + T(500, 238, "12 km/h: 5 min per km (solid)", 11)
# thresholds at 30 min and 50 min
for m, lab in ((30, "30 min = go now"), (50, "50 min: gather 10 + prepare 20 + move 15 + margin 5")):
    y = y0 - m/120*h
    b += '<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke-dasharray="2 3"/>' % (x0, y, x0+w, y) + T(x0+8, y-4, lab, 11)
b += T(450, 335, "go now needs 6 km (12 km/h) or 3 km (6 km/h)", 11) + T(450, 350, "prepare first needs 10 km (12 km/h), 5 km (6 km/h)", 11)
b += '<circle cx="%.1f" cy="%.1f" r="4" fill="#000"/>' % (x0+2/12*w, y0-10/120*h) + T(200, 374, "original go radius 2 km (dot): only 10 min at 12 km/h", 11)
b += T(20, 470, "Source: review/calc/a06_ch6_settlement_fire_calc.py s5. Rates from the original (1 km in 5-10 min); times for gathering and moving ASSUMED.", 10)
write("A06-P12-fire-front-time-to-arrival-and-go-distance", 482, "A06-P12 Time to arrival chart", b)

# ---- P13 radiant flux versus separation
b = T(20, 22, "A06-P13  Radiant flux on a facing wall from a fully burning 8 x 2.5 m wall (view-factor method)", 14, True)
x0, y0, w, h = 70, 380, 680, 320
b += '<line x1="%d" y1="%d" x2="%d" y2="%d"/><line x1="%d" y1="%d" x2="%d" y2="%d"/>\n' % (x0, y0, x0+w, y0, x0, y0, x0, y0-h)
for d in range(0, 21, 2):
    x = x0 + d/20*w
    b += '<line x1="%.1f" y1="%d" x2="%.1f" y2="%d"/>' % (x, y0, x, y0+5) + T("%.0f" % x, y0+20, str(d), 11, anchor="middle")
for q in range(0, 41, 5):
    y = y0 - q/40*h
    b += '<line x1="%d" y1="%.1f" x2="%d" y2="%.1f"/>' % (x0-5, y, x0, y) + T(x0-8, y+4, str(q), 11, anchor="end")
b += T(x0+w/2, y0+40, "separation between walls (m)", 12, anchor="middle") + T(8, y0-h/2, "kW/m2", 12)
for Tk, dash in ((1000, "2 4"), (1100, ""), (1200, "7 4")):
    pts = " ".join("%.1f,%.1f" % (x0 + d/20*w, y0 - min(40, flux(Tk, d))/40*h) for d in [x/4 for x in range(8, 81)])
    b += '<polyline points="%s" stroke-width="2"%s/>\n' % (pts, (' stroke-dasharray="%s"' % dash) if dash else "")
y125 = y0 - 12.5/40*h
b += '<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke-width="2.5"/>' % (x0, y125, x0+w, y125) + T(x0+w-250, y125-6, "12.5 kW/m2 piloted ignition of wood (assumed)", 11)
b += T(x0+330, y0-h*0.60, "dotted 1000 K, solid 1100 K, dashed 1200 K", 11)
b += '<line x1="%.1f" y1="%d" x2="%.1f" y2="%.1f" stroke-dasharray="3 3"/>' % (x0+6/20*w, y0, x0+6/20*w, y0-14.4/40*h) + T(x0+6/20*w+4, y0-8, "6 m", 11)
b += '<line x1="%.1f" y1="%d" x2="%.1f" y2="%.1f" stroke-dasharray="3 3"/>' % (x0+8/20*w, y0, x0+8/20*w, y0-9.0/40*h) + T(x0+8/20*w+4, y0-8, "8 m", 11)
b += T(20, 470, "6 m: 6.9 / 10.1 / 14.4 kW/m2 at 1000 / 1100 / 1200 K. 8 m: 4.3 / 6.3 / 9.0. Radiation only: embers and wind-tilted flame are not included.", 10)
b += T(20, 484, "Source: review/calc/a06_ch6_settlement_fire_calc.py s4; view factor checked against numerical integration. Not engineer or fire-service reviewed.", 10)
write("A06-P13-radiant-flux-versus-house-separation", 496, "A06-P13 Radiant flux chart", b)

# ---- P14 latrine trench section and well plan
b = T(20, 22, "A06-P14  Yearly latrine trench (section) and well-to-latrine groundwater travel (schematic)", 14, True)
# section: ground line y=80, trench 0.8 m wide x 1.5 deep ; scale 100 px = 1 m
g = 90
b += '<line x1="40" y1="%d" x2="400" y2="%d" stroke-width="2"/>' % (g, g)
b += '<path d="M200 %d L200 %d L280 %d L280 %d"/>' % (g, g+150, g+150, g)
b += '<path d="M200 %d L280 %d" stroke-dasharray="4 3"/>' % (g+50, g+50) + T(290, g+54, "cap 0.5 m", 11)
b += '<path d="M205 %d L275 %d L275 %d L205 %d Z" stroke-dasharray="1 3"/>' % (g+55, g+55, g+148, g+148) + T(290, g+110, "fill zone 1.0 m (waste + ash/soil)", 11)
b += '<line x1="195" y1="%d" x2="195" y2="%d"/>' % (g, g+150) + T(100, g+80, "1.5 m deep", 11)
b += '<line x1="200" y1="%d" x2="280" y2="%d"/>' % (g-12, g-12) + T(205, g-18, "0.8 m", 11)
b += T(40, g+190, "water table must be deeper than 3.0 m (1.5 m clearance under the base)", 11)
# plan: well, latrine at distance, groundwater flow arrow
b += '<circle cx="480" cy="200" r="7" stroke-width="2.5"/>' + T(468, 224, "WELL", 11, True)
b += '<rect x="640" y="190" width="60" height="22" stroke-dasharray="3 2"/>' + T(640, 182, "latrine field", 11)
b += '<line x1="480" y1="245" x2="700" y2="245"/>' + T(560, 262, "30 m (original) -> sand: 52 d; gravel: 0.5 d", 11)
b += T(430, 100, "groundwater flow this way  → (do not assume it follows the surface slope)", 11) + T(430, 116, "latrine must be DOWN-gradient of the well", 11)
b += T(430, 140, "gravel: even 100 m is 1.7 days, so no distance protects a gravel well", 11)
# table
rows = [("ground", "30 m", "50 m", "100 m"), ("clean gravel", "0.5 d", "0.9 d", "1.7 d"), ("clean sand", "52 d", "87 d", "174 d"), ("silty sand", "608 d", "1,013 d", "2,026 d")]
for i, r in enumerate(rows):
    for j, c in enumerate(r):
        b += T(430 + j*95, 310 + i*20, c, 11, bold=(i == 0))
b += T(430, 400, "Darcy v = K i / n; i = 0.02, K 1e-2, 1e-4, 1e-5 m/s, n 0.30-0.35 (all ASSUMED)", 10)
b += T(20, 440, "Trench: 4.5 m per year for 50 people at 0.06 m3/person/yr + 20 % cover (script s2). Source: review/calc/a06_ch6_settlement_fire_calc.py s1-s2.", 10)
write("A06-P14-latrine-trench-section-and-well-travel-time", 452, "A06-P14 Latrine trench and groundwater travel", b)
