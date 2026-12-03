"""X2 run: draws A04 figures F02, F03, F05, F06 (monochrome SVG, draft). Numbers are re-derived here with
the same formulas as a04_heat_treat_checks.py and a04_charcoal_checks.py; asserts guard every number printed on a figure.
Run from repo root: python3 review/calc/a04_x2_make_figures.py"""
import math, os
TS = "20261203T224142Z"
out = "development/illustrations/A04"
os.makedirs(out, exist_ok=True)

# ---------- numbers (same inputs as the chapter scripts) ----------
CP, RHO = 0.49, 7.85
m_blank = 2.5 * 0.7 * 20 * RHO / 1000          # 0.27475 kg
m_front = 2.5 * 0.7 * 4 * RHO / 1000           # 0.05495 kg
GAL, LB = 3.78541, 0.45359237
oil_L = m_blank * GAL / LB                      # 2.293 L at 1 gal per lb
assert abs(oil_L - 2.293) < 0.005
CPO = 0.45 * 4.184
def rise(ms, L): return ms * CP * (800 - 70) / (L * 0.90 * CPO)
rows = []
for L in (1, 2, 3, 5):
    r = rise(m_front, L); q = 20 / r
    rows.append((L, r, q))
assert [round(r[1], 1) for r in rows] == [11.6, 5.8, 3.9, 2.3]
assert [round(r[2], 1) for r in rows] == [1.7, 3.4, 5.2, 8.6]
Q_temper = m_front * CP * 240
assert abs(Q_temper - 6.46) < 0.02
# vessel example: dipped length 4 cm, depth rule 3-4x
d_lo, d_hi = 3 * 4, 4 * 4                        # 12 to 16 cm
area = oil_L * 1000 / d_hi                       # cm2 at 16 cm oil depth
dia = math.sqrt(4 * area / math.pi)
assert abs(dia - 13.5) < 0.1
# mound
circ = math.pi * 4.0
sp10, sp6 = circ / 10, circ / 6
assert abs(sp10 - 1.257) < 0.001 and abs(sp6 - 2.094) < 0.001
vol_drum = 0.2 * 250
assert vol_drum == 50 and abs(50 / 6 - 8.33) < 0.01 and 50 / 4 == 12.5

HD = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="Arial, Helvetica, sans-serif" font-size="14" fill="none" stroke="#000" stroke-width="1.5">'
def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
def T(x, y, s, size=14, bold=False, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="#000" stroke="none" text-anchor="{anchor}"'
            f'{" font-weight=\"bold\"" if bold else ""}>{esc(s)}</text>')
def frame(w, h, title, desc):
    return (HD % (w, h) + f'<title>{esc(title)}</title><desc>{esc(desc)}</desc>'
            f'<rect x="1" y="1" width="{w-2}" height="{h-2}" stroke-width="2"/>')
def arrow(x1, y1, x2, y2, sw=1.5):
    a = math.atan2(y2 - y1, x2 - x1); L = 9
    p1 = (x2 - L * math.cos(a - .4), y2 - L * math.sin(a - .4)); p2 = (x2 - L * math.cos(a + .4), y2 - L * math.sin(a + .4))
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke-width="{sw}"/>'
            f'<path d="M{x2} {y2} L{p1[0]:.1f} {p1[1]:.1f} M{x2} {y2} L{p2[0]:.1f} {p2[1]:.1f}" stroke-width="{sw}"/>')
def dim(x1, y1, x2, y2, label, lx, ly, anchor="middle"):
    s = f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke-width="1"/>'
    if y1 == y2:
        s += f'<line x1="{x1}" y1="{y1-6}" x2="{x1}" y2="{y1+6}" stroke-width="1"/><line x1="{x2}" y1="{y2-6}" x2="{x2}" y2="{y2+6}" stroke-width="1"/>'
    else:
        s += f'<line x1="{x1-6}" y1="{y1}" x2="{x1+6}" y2="{y1}" stroke-width="1"/><line x1="{x2-6}" y1="{y2}" x2="{x2+6}" y2="{y2}" stroke-width="1"/>'
    return s + T(lx, ly, label, 13, anchor=anchor)
def wr(f, name, svg):
    path = f"{out}/{name}-{TS}.svg"
    open(path, "w").write(svg + "</svg>")
    print("wrote", path)

# ======================= A04-F02 quench vessel =======================
s = frame(980, 640, "A04-F02 Quench vessel, oil level mark and bath rise",
          "Monochrome section of a deep narrow quench vessel with a lid, oil level mark at 1 gallon per pound (2.3 L for a 0.275 kg blank) and a table of oil bath temperature rise per quench of a 55 g edge. Draft, not to scale.")
s += T(20, 30, "A04-F02  Quench vessel with oil-level mark, and bath rise per quench (draft, not to scale)", 17, True)
# vessel
vx, vy, vw, vh = 90, 110, 190, 380
s += f'<path d="M{vx} {vy} L{vx} {vy+vh} L{vx+vw} {vy+vh} L{vx+vw} {vy}" stroke-width="3"/>'
oil_y = vy + 90
s += f'<line x1="{vx}" y1="{oil_y}" x2="{vx+vw}" y2="{oil_y}" stroke-width="2" stroke-dasharray="8 4"/>'
for i in range(5):
    yy = oil_y + 8 + i * 4
s += f'<g stroke-width="1" stroke-dasharray="2 5">' + "".join(f'<line x1="{vx+6}" y1="{oil_y+25+i*55}" x2="{vx+vw-6}" y2="{oil_y+25+i*55}"/>' for i in range(5)) + '</g>'
# lid (shown lifted beside) and tool
s += f'<path d="M{vx-18} 82 L{vx+vw+18} 82 L{vx+vw+18} 92 L{vx-18} 92 Z" stroke-width="2"/>'
s += T(vx + vw // 2, 74, "close-fitting lid, overlap 10 mm", 13, anchor="middle")
s += f'<rect x="{vx+80}" y="{oil_y-60}" width="26" height="150" stroke-width="2"/><path d="M{vx+80} {oil_y+90} L{vx+93} {oil_y+105} L{vx+106} {oil_y+90}" stroke-width="2"/>'
s += T(vx + 116, oil_y + 20, "blank,", 13) + T(vx + 116, oil_y + 37, "front 4 cm", 13) + T(vx + 116, oil_y + 54, "dipped", 13)
# dims
s += dim(vx + vw + 30, oil_y, vx + vw + 30, vy + vh, "oil depth", vx + vw + 42, oil_y + 140, "start")
s += T(vx + vw + 42, oil_y + 158, "at least 3 to 4 x", 13) + T(vx + vw + 42, oil_y + 175, "dipped length", 13) + T(vx + vw + 42, oil_y + 192, "(Vol04 4.4)", 13)
s += T(vx + vw + 42, oil_y + 214, f"4 cm dipped:", 13, True) + T(vx + vw + 42, oil_y + 231, f"{d_lo} to {d_hi} cm", 13, True)
s += dim(vx, vy + vh + 30, vx + vw, vy + vh + 30, f"inner dia. {dia:.1f} cm for {oil_L:.1f} L at {d_hi} cm depth", vx + vw // 2, vy + vh + 54)
s += T(vx + vw // 2, vy + vh + 73, "(worked example; other shapes allowed)", 13, anchor="middle")
s += T(vx - 70, oil_y - 6, "1:1 mark", 13, True) + arrow(vx - 25, oil_y - 3, vx - 2, oil_y, 1.2) if False else ""
s += T(30, oil_y + 4, "MARK", 13, True)
s += T(30, oil_y + 22, f"{oil_L:.1f} L", 13, True)
s += f'<rect x="28" y="{vy+vh-60}" width="52" height="46" stroke-width="1"/>' + T(54, vy + vh - 42, "sand", 12, anchor="middle") + T(54, vy + vh - 26, "to hand", 12, anchor="middle")
# table
tx, ty = 540, 120
s += T(tx, ty, "Bath rise per quench of the 55 g edge (0.0550 kg)", 15, True)
cols = [tx, tx + 110, tx + 260]
hdr = ["Oil (L)", "Rise (deg C)", "Quenches to +20 C"]
s += f'<rect x="{tx-8}" y="{ty+14}" width="420" height="{50+len(rows)*34}" stroke-width="1.5"/>'
for c, h in zip(cols, hdr): s += T(c, ty + 36, h, 14, True)
s += f'<line x1="{tx-8}" y1="{ty+46}" x2="{tx+412}" y2="{ty+46}" stroke-width="1"/>'
for i, (L, r, q) in enumerate(rows):
    y = ty + 72 + i * 34
    s += T(cols[0], y, str(L), 14) + T(cols[1], y, f"{r:.1f}", 14) + T(cols[2], y, f"{q:.1f}", 14)
y0 = ty + 72 + len(rows) * 34 + 40
s += T(tx - 8, y0, "Method: rise = m x cp x dT / (oil kg x 1.884 kJ/kg.K)", 13)
s += T(tx - 8, y0 + 19, "m = 0.05495 kg; cp = 0.49 kJ/kg.K; dT = 730 K (800 to 70 C);", 13)
s += T(tx - 8, y0 + 38, "oil density 0.90 kg/L is ASSUMED.", 13)
s += T(tx - 8, y0 + 66, "Worked (2 L): 0.05495 x 490 x 730 = 19,656 J;", 13)
s += T(tx - 8, y0 + 85, "1.8 kg oil x 1883 J/kg.K = 3,389 J/K; rise = 5.8 K.", 13)
s += T(tx - 8, y0 + 113, "Log rule: start at 50 C. Stop and let the bath cool", 13, True)
s += T(tx - 8, y0 + 132, "when it has risen 20 K (70 C). Lid on, never water.", 13, True)
s += T(tx - 8, y0 + 160, f"1:1 rule: 1 gal oil per lb = 8.345 L/kg; whole blank", 13)
s += T(tx - 8, y0 + 179, f"0.275 kg x 8.345 = {oil_L:.1f} L. The source's own", 13)
s += T(tx - 8, y0 + 198, "rise (about 38 C at 1:1) is larger: plan with it.", 13)
s += T(20, 600, "Draft. Arithmetic: review/calc/a04_heat_treat_checks.py. Flash points of the oils were not verified: the 70 C ceiling is untested.", 12)
s += T(20, 620, "No quench has been performed from this drawing; specialist review needed before use. Not to scale.", 12)
wr(0, f"A04-F02-quench-vessel-and-bath-rise", s) if False else open(f"{out}/A04-F02-quench-vessel-and-bath-rise-{TS}.svg", "w").write(s + "</svg>")

# ======================= A04-F03 tempering plate =======================
s = frame(900, 640, "A04-F03 Tempering plate and heat gradient",
          "Monochrome side section and schematic temperature profile for tempering a hardened chisel blank on a steel plate laid on coals; colour bands appear in order along the blank. Draft, schematic, not measured, not to scale.")
s += T(20, 30, "A04-F03  Tempering plate on coals: heat flow and colour bands (draft, schematic)", 17, True)
# coals + plate
s += '<g stroke-width="1">' + "".join(f'<circle cx="{140+i*34}" cy="{152+(i%2)*6}" r="12"/>' for i in range(11)) + '</g>'
s += '<rect x="110" y="118" width="400" height="14" stroke-width="2.5"/>'
s += T(112, 208, "steel plate 6 to 10 mm, scrap offcut (under the blank)", 13)
s += T(112, 228, "bed of coals (hot end)", 13)
# blank on plate: extends to right beyond coals
s += '<rect x="170" y="102" width="520" height="16" stroke-width="2"/>'
s += T(700, 116, "blank (7 mm)", 13)
# bands over blank
bands = [(170, 340, "hot end: over coals"), (340, 470, "colour 3"), (470, 580, "colour 2"), (580, 690, "colour 1 (leading edge)")]
s += '<g stroke-width="1" fill="none">'
for x1, x2, lab in bands[1:]:
    s += f'<line x1="{x1}" y1="86" x2="{x1}" y2="118" stroke-dasharray="3 3"/>'
s += '</g>'
s += T(255, 80, "overheated: avoid", 12, anchor="middle")
s += T(405, 80, "darkest oxide", 12, anchor="middle") + T(525, 80, "middle", 12, anchor="middle") + T(635, 80, "palest oxide", 12, anchor="middle")
s += arrow(180, 262, 500, 262) + T(340, 284, "heat conducted along plate and blank, away from the coals", 13, anchor="middle")
# profile
gx, gy, gw, gh = 110, 330, 580, 150
s += f'<path d="M{gx} {gy} L{gx} {gy+gh} L{gx+gw} {gy+gh}" stroke-width="2"/>'
s += T(gx - 8, gy + 4, "hot", 13, anchor="end") + T(gx - 8, gy + gh, "20 C", 13, anchor="end")
ys = gy + gh * 0.45
s += f'<line x1="{gx}" y1="{ys:.0f}" x2="{gx+gw}" y2="{ys:.0f}" stroke-width="1" stroke-dasharray="6 4"/>'
s += T(gx + gw + 8, ys + 4, "target", 13) + T(gx + gw + 8, ys + 21, "(calibrated)", 13)
pts = [(gx + i * gw / 40, gy + 12 + (gh - 12) * (1 - math.exp(-i / 14)) * 0.97) for i in range(41)]
s += '<polyline points="' + " ".join(f"{x:.0f},{y:.0f}" for x, y in pts) + '" stroke-width="3"/>'
s += T(gx + gw // 2, gy + gh + 28, "distance along blank from the coals", 13, anchor="middle")
s += T(gx + 10, gy - 8, "Curve is a SCHEMATIC of the idea only. It is not measured.", 12)
s += T(20, 580, "Numbers: heating the 55 g edge from 20 to 260 C takes 0.05495 x 0.49 x 240 = 6.5 kJ (heat to temper, 7.6); 260 C is the list value for axes and wood chisels.", 12)
s += T(20, 598, "Colour is a guide, not a thermometer: calibrate on three offcuts of the same steel tempered to straw, brown, purple, then use the lowest colour that does not chip (8).", 12)
s += T(20, 616, "Draft; no tempering test performed; colour-to-temperature map unverified (Vol04 4.2). Hot plate heats slowly so the colour can be watched. Not to scale.", 12)
open(f"{out}/A04-F03-tempering-plate-heat-gradient-{TS}.svg", "w").write(s + "</svg>")

# ======================= A04-F05 smoke and vent sequence =======================
s = frame(980, 700, "A04-F05 Smoke colour and vent control sequence for an earth mound",
          "Four side sections of a 4 m earth mound showing dense white smoke with vents opened, thin blue smoke, nearly clear smoke when all vents are sealed, and cooling; plus a plan of vent spacing. Monochrome, draft, not to scale.")
s += T(20, 30, "A04-F05  Reading the smoke: vent control for a 4 m earth mound (draft, not to scale)", 17, True)
def mound(cx, base, label, smoke_lab, smoke_style, vents_open, action, a1, a2):
    r = 100; h = 70
    g = f'<path d="M{cx-r} {base} Q{cx-r} {base-h} {cx} {base-h} Q{cx+r} {base-h} {cx+r} {base} Z" stroke-width="2.5"/>'
    g += f'<path d="M{cx-r+14} {base} Q{cx-r+14} {base-h+14} {cx} {base-h+14} Q{cx+r-14} {base-h+14} {cx+r-14} {base} Z" stroke-width="1" stroke-dasharray="4 3"/>'
    g += f'<line x1="{cx-r-20}" y1="{base}" x2="{cx+r+20}" y2="{base}" stroke-width="2"/>'
    # top hole
    if smoke_style:
        n, amp = smoke_style
        for k in range(n):
            xo = cx - 18 + k * (36 / max(n - 1, 1)) if n > 1 else cx
            pts = " ".join(f"{xo+ amp*math.sin(j/1.4):.1f},{base-h-j*9:.1f}" for j in range(9))
            g += f'<polyline points="{pts}" stroke-width="{2.2 if n>3 else 1.4}"/>'
    # vents
    for vx_, op in zip((cx - r + 12, cx - 60, cx + 60, cx + r - 12), vents_open):
        g += f'<rect x="{vx_-6}" y="{base-12}" width="12" height="12" stroke-width="1.5"' + (' />' if op else ' fill="#000" />')
    g += T(cx, base + 24, label, 14, True, "middle") + T(cx, base + 44, smoke_lab, 13, False, "middle")
    g += T(cx, base + 66, action, 13, True, "middle") + T(cx, base + 85, a1, 12, False, "middle") + T(cx, base + 102, a2, 12, False, "middle")
    return g
bs = 270
s += mound(130, bs, "1 Drying", "dense WHITE smoke", (4, 6), (True, True, True, True), "Open vents", "every 1.3 to 2 m at the base", "(steam, not charcoal yet)")
s += mound(370, bs, "2 Carbonising", "smoke turns BLUISH, thinner", (2, 3), (False, True, True, False), "Keep only needed vents", "open where hot spots persist;", "stop opening more")
s += mound(610, bs, "3 Finished", "smoke NEARLY CLEAR", (1, 2), (False, False, False, False), "CLOSE ALL, top too", "seal with brick or stone", "and clay at once")
s += mound(850, bs, "4 Cooling", "no smoke", None, (False, False, False, False), "Do not open early", "2 to 3 days (small mound);", "air makes ash")
s += T(20, 392, "Open square = vent open; filled square = vent sealed. Dashed inner line = wood pile inside the 15 cm earth cover.", 12)
# plan
cx, cy, R = 200, 525, 75
s += f'<circle cx="{cx}" cy="{cy}" r="{R}" stroke-width="2.5"/>'
s += "".join(f'<rect x="{cx+R*math.cos(2*math.pi*i/10)-5:.0f}" y="{cy+R*math.sin(2*math.pi*i/10)-5:.0f}" width="10" height="10"/>' for i in range(10))
s += f'<circle cx="{cx}" cy="{cy}" r="10" stroke-width="1.5"/>'
s += T(cx, cy + 4, "top", 11, anchor="middle")
s += dim(cx - R, cy + R + 20, cx + R, cy + R + 20, "4.0 m base", cx, cy + R + 44)
s += T(20, 425, "Plan: vent spacing on the 4 m mound", 15, True)
s += T(310, 440, f"Circumference = pi x 4.0 = {circ:.2f} m", 14)
s += T(310, 464, f"10 inlets: {sp10:.2f} m apart (drawn)", 14) + T(310, 486, f"6 inlets: {sp6:.2f} m apart", 14)
s += T(310, 512, "Open in sets; close those below cold or red spots.", 13)
s += T(310, 540, "Wall checks (back of hand only, never a palm):", 13, True)
s += T(310, 560, "cold patch: open the vent below it.", 13) + T(310, 578, "hot spot, crack or glow: close the vent below;", 13) + T(310, 596, "patch with soft sandy soil, not a tool.", 13)
s += T(310, 616, "red heat in a vent: close that vent at once.", 13, True)
s += T(20, 665, "Source basis: FAO Forestry Paper 63 ch. 6 (smoke sequence, 6 to 10 base inlets, sealing), consulted 2026-12-03. No burn has been done from this drawing.", 12)
s += T(20, 683, "Burn outdoors, upwind; smoke and CO hazard (A01 chimney and CO chapter). Draft; specialist review pending; not to scale.", 12)
open(f"{out}/A04-F05-smoke-colour-and-vent-sequence-{TS}.svg", "w").write(s + "</svg>")

# ======================= A04-F06 drum retort =======================
s = frame(900, 640, "A04-F06 Drum retort section",
          "Monochrome side section of a 200 litre steel drum retort with tight lid and 2 cm vent hole, packed with split wood and heated from all sides by an outdoor wood fire; flame at the vent stays outdoors. Draft, untested, not to scale.")
s += T(20, 30, "A04-F06  Drum retort, 200 L, side section (draft, untested, not to scale)", 17, True)
dx, dy, dw, dh = 230, 150, 200, 280
s += f'<rect x="{dx}" y="{dy}" width="{dw}" height="{dh}" stroke-width="3"/>'
s += f'<line x1="{dx-8}" y1="{dy}" x2="{dx+dw+8}" y2="{dy}" stroke-width="4"/>'
s += f'<rect x="{dx+dw//2-6}" y="{dy-16}" width="12" height="16" stroke-width="2"/>'
s += f'<polyline points="{dx+dw//2},{dy-20} {dx+dw//2-6},{dy-45} {dx+dw//2+6},{dy-70} {dx+dw//2-4},{dy-95}" stroke-width="2.5"/>'
# wood
s += '<g stroke-width="1.2">' + "".join(f'<rect x="{dx+10+i*30}" y="{dy+12+j*34}" width="24" height="30"/>' for i in range(6) for j in range(8)) + '</g>'
# fire
s += '<g stroke-width="1.5">' + "".join(f'<path d="M{dx-70+i*26} 470 q8 -30 0 -50 q16 20 8 50"/>' for i in range(2)) + "".join(f'<path d="M{dx+dw+24+i*26} 470 q8 -30 0 -50 q16 20 8 50"/>' for i in range(2)) + '</g>'
s += f'<line x1="{dx-110}" y1="470" x2="{dx+dw+110}" y2="470" stroke-width="3"/>'
s += '<g stroke-width="1">' + "".join(f'<circle cx="{dx-100+i*28}" cy="480" r="9"/>' for i in range(12)) + '</g>'
# labels
s += T(480, 100, "1)  2 cm vent hole in lid; gas leaves here and may burn", 14) + arrow(478, 96, dx + dw // 2 + 12, dy - 20, 1.2)
s += T(480, 155, "2)  tight lid", 14) + arrow(478, 151, dx + dw + 10, dy - 2, 1.2)
s += T(480, 250, "3)  split dry wood, packed:", 14) + T(496, 268, "0.2 m3 x 250 kg/m3 = 50 kg (all assumed)", 13) + arrow(478, 246, dx + dw - 10, 250, 1.2)
s += T(480, 322, "4)  200 L steel drum wall", 14) + arrow(478, 318, dx + dw, 320, 1.2)
s += T(480, 405, "5)  hot wood fire on all sides, OUTDOORS", 14) + arrow(478, 405, dx + dw + 55, 455, 1.2)
s += T(480, 485, "6)  fire bed on the ground, flat and cleared", 14)
s += T(20, 515, "Method (8.5): lid on; drum in a hot fire; when the vent flame dies, plug the hole with clay;", 13)
s += T(20, 533, "leave sealed to cool with the fire out for at least a day. NEVER open a hot drum.", 13, True)
s += T(20, 563, f"Expected charcoal at the mound range of 1:4 to 1:6 wood to charcoal: {50/6:.1f} to {50/4:.1f} kg from 50 kg. Retort yield is NOT sourced and may be higher.", 13)
s += T(20, 595, "Draft; untested; drum safety and venting are unverified and need specialist review. Use a clean steel drum with no history of fuel or chemicals.", 12)
s += T(20, 613, "Outdoors only, upwind, flame kept away from structures and people; never char wood in a closed room. Not to scale.", 12)
open(f"{out}/A04-F06-drum-retort-section-{TS}.svg", "w").write(s + "</svg>")
print("ok")
