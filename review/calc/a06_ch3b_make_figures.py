#!/usr/bin/env python3
"""Generate A06 plates P08-P10 (monochrome SVG). Values taken from a06_ch3b_envelope_calc.py output."""
import math, os
OUT = "development/illustrations/A06"
TS = "20261203T233632Z"
HEAD = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 560" width="960" height="560" font-family="sans-serif" font-size="12">\n<rect width="960" height="560" fill="#fff"/>\n'
def w(name, title, body):
    path = f"{OUT}/{name}-{TS}.svg"
    open(path, "w").write(HEAD + f"<title>{title}</title>\n" + body + "</svg>\n")
    print(path)

# ---------------------------------------------------------------- P08 wall profiles
b = []
b.append('<text x="20" y="24" font-size="14" font-weight="bold">A06-P08  Wall sections and temperatures at design cold (15 C in, -33 C out) (NOT TO SCALE; thicknesses in mm)</text>')
b.append('<text x="20" y="42" font-size="11">Heat flow q = dT / RSI. Temperatures from review/calc/a06_ch3b_envelope_calc.py s12. Planning values only; not engineer-reviewed.</text>')
# Panel B large: double stud
x0, y0, h = 60, 90, 300
# scale: 1 mm = 1.0 px for B total 340
b.append('<g stroke="#000" stroke-width="1.5">')
def rect(x, wd, fill, y=y0, hh=h): return f'<rect x="{x}" y="{y}" width="{wd}" height="{hh}" fill="{fill}"/>'
b.append(rect(x0, 20, "#bbb"))                          # inner boards 20
b.append(rect(x0 + 20, 300 * 0.6, "url(#hatch)"))       # fill 300 drawn at 0.6 px/mm = 180
b.append(rect(x0 + 20 + 180, 20, "#bbb"))               # outer boards
b.append('</g>')
b.insert(0, '')
defs = '<defs><pattern id="hatch" width="8" height="8" patternUnits="userSpaceOnUse"><path d="M0 8 L8 0" stroke="#000" stroke-width="0.6"/></pattern></defs>\n'
# labels
b.append(f'<text x="{x0}" y="{y0-12}" font-weight="bold">B  Double-stud wall, shavings fill 300 mm (R-26.5; R-22.9 if 15 % settles)</text>')
b.append(f'<text x="{x0-10}" y="{y0+h+22}">room side</text><text x="{x0+170}" y="{y0+h+22}">outdoor side</text>')
b.append(f'<text x="{x0-40}" y="{y0+h+44}" font-size="11">1 inner boards 20   2 fill 300 (drawn at 0.6 scale)   3 outer boards 20</text>')
b.append(f'<text x="{x0-40}" y="{y0+h+60}" font-size="11">Put the air barrier (clay plaster, tarred paper) on the room side of 2.</text>')
# temperature markers (room-surface 13.7, after inner board 11.9, after fill -30.9, after outer -32.6)
pts = [(x0, 13.7), (x0 + 20, 11.9), (x0 + 200, -30.9), (x0 + 220, -32.6)]
ytemp = lambda T: y0 + h - (T + 40) / 60.0 * h     # -40..20 C -> bottom..top
poly = " ".join(f"{x},{ytemp(T):.0f}" for x, T in pts)
b.append(f'<polyline points="{poly}" fill="none" stroke="#000" stroke-width="2.5"/>')
for x, T in pts:
    b.append(f'<circle cx="{x}" cy="{ytemp(T):.0f}" r="3.5" fill="#000"/>')
b.append(f'<text x="{x0-52}" y="{ytemp(13.7)+4:.0f}">13.7 C</text>')
b.append(f'<text x="{x0+112}" y="{ytemp(-5):.0f}" font-size="11">temperature line</text>')
b.append(f'<text x="{x0+112}" y="{ytemp(-30.9)+4:.0f}">-30.9 C</text>')
# 0 C plane at 84 mm into fill -> x = x0+20+84*0.6 = 
xz = x0 + 20 + 84 * 0.6
b.append(f'<line x1="{xz:.0f}" y1="{y0-4}" x2="{xz:.0f}" y2="{y0+h+4}" stroke="#000" stroke-width="2" stroke-dasharray="6 4"/>')
b.append(f'<text x="{xz+6:.0f}" y="{y0+60}" font-size="11">0 C plane, 84 mm</text><text x="{xz+6:.0f}" y="{y0+74}" font-size="11">into the fill</text>')
b.append(f'<text x="{xz+6:.0f}" y="{y0+92}" font-size="11">beyond it: frost</text>')
b.append(f'<line x1="{x0}" y1="{ytemp(0):.0f}" x2="{x0+240}" y2="{ytemp(0):.0f}" stroke="#000" stroke-width="0.8" stroke-dasharray="2 3"/><text x="{x0+244}" y="{ytemp(0)+4:.0f}" font-size="11">0 C</text>')
# settled void drawn at top
b.append(f'<rect x="{x0+20}" y="{y0}" width="180" height="26" fill="#fff" stroke="#000" stroke-width="1.5" stroke-dasharray="4 3"/>')
b.append(f'<text x="{x0+232}" y="{y0+14}" font-size="11">settling void 30-60 mm:</text><text x="{x0+232}" y="{y0+28}" font-size="11">top strip passes 8-15 % of heat</text>')
# Panel A log wall
xa = 560
b.append(f'<text x="{xa}" y="{y0-12}" font-weight="bold">A  Log wall 250 mm (R-12.8, chinking leaks)</text>')
b.append(f'<g stroke="#000" stroke-width="1.5"><rect x="{xa}" y="{y0}" width="125" height="130" fill="#ddd"/></g>')
for i in range(4):
    yy = y0 + 16 + i * 32
    b.append(f'<circle cx="{xa+62}" cy="{yy}" r="15" fill="none" stroke="#000"/>')
b.append(f'<text x="{xa+135}" y="{y0+20}" font-size="11">12.2 C inside</text><text x="{xa+135}" y="{y0+110}" font-size="11">-32.1 C outside face</text>')
b.append(f'<text x="{xa}" y="{y0+150}" font-size="11">solid wood only, k 0.12 W/mK (pine 0.121, Thermtest)</text>')
# Panel C bale
yc = y0 + 190
b.append(f'<text x="{xa}" y="{yc-12}" font-weight="bold">C  Straw bale 450 + 2 x 25 plaster (R-27.9 low, R-43 high)</text>')
b.append(f'<g stroke="#000" stroke-width="1.5"><rect x="{xa}" y="{yc}" width="12" height="110" fill="#999"/><rect x="{xa+12}" y="{yc}" width="112" height="110" fill="url(#hatch)"/><rect x="{xa+124}" y="{yc}" width="12" height="110" fill="#999"/></g>')
b.append(f'<text x="{xa+145}" y="{yc+22}" font-size="11">13.7 C inside surface</text><text x="{xa+145}" y="{yc+100}" font-size="11">-32.6 C outside</text>')
b.append(f'<text x="{xa}" y="{yc+128}" font-size="11">clay k 0.8 assumed; outer plaster vapour-open;</text><text x="{xa}" y="{yc+142}" font-size="11">inner plaster is the air barrier</text>')
b.append(f'<text x="20" y="530" font-size="11">Rule: frost point of 35 % RH room air is -0.3 C, 86 mm into the fill of wall B; room air that gets deeper freezes there. Stop the air at the room face.</text>')
w("A06-P08-wall-sections-temperatures-and-frost-plane", "A06-P08 Wall sections and temperature profile", defs + "\n".join(b))

# ---------------------------------------------------------------- P09 stove room section
b = []
b.append('<text x="20" y="24" font-size="14" font-weight="bold">A06-P09  Stove placement: clearances, shield, hearth, pipe pass-through, combustion air (NOT TO SCALE; centimetres)</text>')
b.append('<text x="20" y="42" font-size="11">Cautious figures for an UNLISTED stove (original s9.2 rounded to 46 cm). Factory-listed stove: follow its rating plate. Not specialist-reviewed.</text>')
# floor, wall, ceiling
b.append('<g stroke="#000" stroke-width="2" fill="none">')
b.append('<line x1="60" y1="470" x2="900" y2="470"/>')                 # floor
b.append('<line x1="60" y1="470" x2="60" y2="90"/>')                   # left wall (combustible)
b.append('<line x1="60" y1="90" x2="900" y2="90" stroke-dasharray="10 4"/>')  # ceiling (dashed = ceiling plane)
b.append('</g>')
b.append('<rect x="45" y="90" width="15" height="380" fill="#ddd" stroke="#000"/>')
b.append('<text x="14" y="85" font-size="11">combustible wall</text>')
# shield: sheet metal 25 mm gap -> draw at x=80 to 86, gap to wall at 60..80 (scale 1 cm = 4 px)
b.append('<rect x="88" y="270" width="5" height="200" fill="#000"/>')
b.append('<text x="92" y="262" font-size="11">non-combustible shield</text>')
b.append('<line x1="60" y1="300" x2="88" y2="300" stroke="#000" marker-end="url(#a)"/>')
b.append('<text x="100" y="320" font-size="11">25 mm air gap, open top and bottom</text>')
# stove
b.append('<rect x="260" y="360" width="120" height="110" fill="#bbb" stroke="#000" stroke-width="2"/>')
b.append('<text x="276" y="420" font-size="13" font-weight="bold">STOVE</text>')
# hearth
b.append('<rect x="200" y="462" width="300" height="8" fill="#888" stroke="#000"/>')
b.append('<text x="206" y="500" font-size="11">hearth: 10 cm brick, stone or clay over sheet metal</text>')
# pipe
b.append('<rect x="314" y="90" width="12" height="270" fill="#fff" stroke="#000" stroke-width="2"/>')
b.append('<text x="332" y="150" font-size="11">single-wall pipe: 46 cm to burnables</text>')
b.append('<rect x="296" y="86" width="48" height="12" fill="#999" stroke="#000"/>')
b.append('<text x="350" y="108" font-size="11">thimble / ventilated sleeve; fire-stop; fill kept 46 cm away</text>')
# clearance dimension lines
def dim(x1, y1, x2, y2, t, tx, ty):
    return f'<g stroke="#000" stroke-width="1"><line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/><line x1="{x1}" y1="{y1-5}" x2="{x1}" y2="{y1+5}"/><line x1="{x2}" y1="{y2-5}" x2="{x2}" y2="{y2+5}"/></g><text x="{tx}" y="{ty}" font-size="11">{t}</text>'
b.append(dim(93, 520, 260, 520, "stove to shield 46 cm (with shield); stove to bare wall 91 cm", 270, 524))
b.append(dim(500, 360, 500, 90, "", 0, 0))
b.append('<text x="508" y="215" font-size="11">stove top to ceiling: 120 cm minimum</text><text x="508" y="229" font-size="11">(about half with a shielded, air-gapped ceiling)</text>')

b.append('<text x="270" y="540" font-size="11">hearth: 45 cm in front of the door, 15-20 cm at the sides</text>')
# combustion air duct
b.append('<rect x="560" y="440" width="150" height="30" fill="#fff" stroke="#000" stroke-width="2" stroke-dasharray="6 3"/>')
b.append('<text x="565" y="424" font-size="11">100 mm combustion-air duct from outdoors,</text><text x="565" y="438" font-size="11">outlet near the stove at floor level, with a damper</text>')
b.append('<text x="560" y="488" font-size="11">78.5 cm2 = a 2 cm slot 39 cm long;</text><text x="560" y="502" font-size="11">22-38 m3/h at 1-3 Pa (upper bound)</text>')
b.append('<text x="20" y="556" font-size="10">Stove air at design cold 8-12 m3/h; room leakage at 0.25 ACH 18 m3/h, at 0.1 ACH 7 m3/h (a tight room starves the stove). Rule: 1 m clear to bedding, curtains, fill.</text>')
b.append('<defs><marker id="a" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0 0 L6 3 L0 6 z" fill="#000"/></marker></defs>')
w("A06-P09-stove-clearances-hearth-pipe-and-combustion-air", "A06-P09 Stove placement clearances and combustion air", "\n".join(b))

# ---------------------------------------------------------------- P10 sun geometry
b = []
b.append('<text x="20" y="24" font-size="14" font-weight="bold">A06-P10  South window, eave and the low winter sun at 53 N (NOT TO SCALE for the room; angles exact)</text>')
b.append('<text x="20" y="42" font-size="11">Noon altitude = 90 - latitude + declination: 13.6 deg Dec 21, 37.0 deg equinox, 60.4 deg Jun 21 (53 N). Edmonton 13.0, Red Deer 14.3 deg on Dec 21.</text>')
# Room section: south wall at left x=100, room 500 px for 5 m => 100 px/m. floor y=430; ceiling 2.4 m -> y=190; sill 0.9 -> y=340; head 2.1 -> y=220
sx = 100; fy = 430
m = 100.0
b.append(f'<g stroke="#000" stroke-width="2.5" fill="none"><line x1="{sx}" y1="{fy}" x2="{sx+500}" y2="{fy}"/><line x1="{sx}" y1="{fy}" x2="{sx}" y2="{fy-240}"/><line x1="{sx+500}" y1="{fy}" x2="{sx+500}" y2="{fy-240}"/><line x1="{sx}" y1="{fy-240}" x2="{sx+500}" y2="{fy-240}"/></g>')
b.append(f'<rect x="{sx-6}" y="{fy-210}" width="12" height="120" fill="#fff" stroke="#000" stroke-width="1.5"/>')
b.append(f'<text x="{sx-90}" y="{fy-150}" font-size="11">window</text><text x="{sx-90}" y="{fy-136}" font-size="11">sill 0.9 m</text><text x="{sx-90}" y="{fy-122}" font-size="11">head 2.1 m</text>')
# eave: 0.5 m projection beyond wall to the left (outside), at roof line y=fy-240-... eave line at 30 cm above head -> 2.4 m
b.append(f'<line x1="{sx-50}" y1="{fy-240}" x2="{sx}" y2="{fy-240}" stroke="#000" stroke-width="4"/>')
b.append(f'<text x="{sx-96}" y="{fy-250}" font-size="11">eave 0.5 m</text>')
# sun rays at 13.6 deg, coming from left (south) going right/down
t = math.tan(math.radians(13.6))
def ray(zstart, label):
    x1 = sx - 120; z0 = zstart + 120 / m * t   # height at x1
    x2 = sx + zstart / t * m if zstart / t * m < 520 else sx + 500
    y1 = fy - z0 * m
    # ends on floor if reach<=5 m else at far wall
    reach = zstart / t
    if reach <= 5.0:
        x2 = sx + reach * m; y2 = fy
    else:
        x2 = sx + 500; y2 = fy - (zstart - 5.0 * t) * m
    return f'<line x1="{x1}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="#000" stroke-width="1.5" stroke-dasharray="7 4"/>', x2, y2
for z, lab in ((0.9, "sill ray"), (2.1, "head ray")):
    s, x2, y2 = ray(z, lab)
    b.append(s)
    b.append(f'<circle cx="{x2:.0f}" cy="{y2:.0f}" r="3.5" fill="#000"/>')
b.append(f'<text x="{sx+3.72*m-30:.0f}" y="{fy+18}" font-size="11">sill ray lands 3.7 m in</text>')
b.append(f'<text x="{sx+500-8}" y="{fy-0.89*m+18:.0f}" font-size="11" text-anchor="end">head ray: far wall at 0.89 m</text>')
b.append(f'<line x1="{sx+3.72*m:.0f}" y1="{fy}" x2="{sx+500}" y2="{fy}" stroke="#000" stroke-width="6"/>')
b.append(f'<text x="{sx+3.72*m+10:.0f}" y="{fy-8}" font-size="11">lit floor: 3.7 to 5 m</text>')
b.append(f'<text x="{sx+150}" y="{fy-212}" font-size="12" font-weight="bold">winter room 5 m wide, 2.4 m high</text>')
b.append(f'<text x="{sx+150}" y="{fy-194}" font-size="11">put heavy mass (brick, water barrels) where the</text><text x="{sx+150}" y="{fy-180}" font-size="11">sun lands: floor and low north wall</text>')
b.append(f'<text x="{sx-90}" y="{fy+20}" font-size="11">south / outside</text><text x="{sx+520}" y="{fy+20}" font-size="11">north</text>')
# eave table
tx = 680
b.append(f'<text x="{tx}" y="90" font-weight="bold">Eave shadow below the eave line (cm)</text>')
rows = [("eave", "Dec 21", "equinox", "Jun 21"), ("0.50 m", "12", "38", "88"), ("0.60 m", "14", "45", "106"), ("1.00 m", "24", "75", "176")]
for i, r in enumerate(rows):
    for j, c in enumerate(r):
        b.append(f'<text x="{tx + j*62}" y="{114 + i*20}" font-size="12"{" font-weight=\"bold\"" if i==0 else ""}>{c}</text>')
b.append(f'<line x1="{tx}" y1="118" x2="{tx+250}" y2="118" stroke="#000"/>')
b.append(f'<text x="{tx}" y="215" font-size="11">shadow = projection x tan(altitude)</text>')
b.append(f'<text x="{tx}" y="235" font-size="11">June, 0.5 m eave, head 30 cm under the eave,</text><text x="{tx}" y="249" font-size="11">window 120 cm tall: 58 cm = 48 % shaded at noon</text>')
b.append(f'<text x="{tx}" y="285" font-weight="bold">Break-even sun on the glass (W/m2)</text>')
b.append(f'<text x="{tx}" y="304" font-size="11">gain = SHGC x I; loss = dT / RSI. Double glass,</text><text x="{tx}" y="318" font-size="11">SHGC 0.75 (assumed): 183 at dT 48 K, 114 at 30 K,</text><text x="{tx}" y="332" font-size="11">57 at 15 K. Single glass: 376 / 235 / 118.</text>')
b.append(f'<text x="{tx}" y="360" font-size="11">Night: shutter shut. A shutter is worth R-4+ only</text><text x="{tx}" y="374" font-size="11">if tight; frost on glass behind it means air leaks.</text>')
b.append('<text x="20" y="548" font-size="11">Window head at least 30 cm under the south eave; glass 7-10 % of floor area (2.1-3.0 m2 of 30 m2), never above 12 % (3.6 m2); at least half facing south.</text>')
w("A06-P10-south-window-eave-and-winter-sun-geometry", "A06-P10 South window, eave and winter sun geometry", "\n".join(b))
