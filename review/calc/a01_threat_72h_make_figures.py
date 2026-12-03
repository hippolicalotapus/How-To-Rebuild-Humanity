"""Generates A01-F10..F13 (monochrome SVG). Run: python3 review/calc/a01_threat_72h_make_figures.py"""
import math, os
OUT = "development/illustrations/A01"
os.makedirs(OUT, exist_ok=True)
H = '<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Helvetica,Arial,sans-serif" font-size="13">\n<rect width="100%%" height="100%%" fill="#fff"/>\n'
def w(name, W, Hh, body, title):
    open(f"{OUT}/{name}", "w").write(H % (W, Hh, W, Hh) + f'<title>{title}</title>\n' + body + "</svg>\n")
def t(x, y, s, size=13, anchor="start", bold=False, rot=None):
    s = s.replace("&", "&amp;")
    r = f' transform="rotate({rot} {x} {y})"' if rot else ""
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}"{" font-weight=\"bold\"" if bold else ""}{r}>{s}</text>\n'
def box(x, y, wd, h, lines, bold_first=True, dash=False):
    s = f'<rect x="{x}" y="{y}" width="{wd}" height="{h}" fill="#fff" stroke="#000" stroke-width="1.5"{" stroke-dasharray=\"6 4\"" if dash else ""}/>\n'
    for i, l in enumerate(lines):
        s += t(x + wd / 2, y + 20 + 16 * i, l, anchor="middle", bold=(bold_first and i == 0))
    return s
def arrow(x1, y1, x2, y2):
    a = math.atan2(y2 - y1, x2 - x1); h = 8
    p = f"{x2},{y2} {x2-h*math.cos(a-0.4):.1f},{y2-h*math.sin(a-0.4):.1f} {x2-h*math.cos(a+0.4):.1f},{y2-h*math.sin(a+0.4):.1f}"
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#000" stroke-width="1.5"/><polygon points="{p}" fill="#000"/>\n'
def line(x1, y1, x2, y2, sw=1, dash=None):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#000" stroke-width="{sw}"{f" stroke-dasharray=\"{dash}\"" if dash else ""}/>\n'

# F10 first-hour triage
b = t(450, 26, "A01-F10  First hour: stop, scan, rank, act (read top to bottom)", 15, "middle", True)
b += box(275, 42, 350, 62, ["1  S.T.O.P. (about 2 minutes)", "Stop. Think: 5 slow breaths (70 s).", "Observe. Plan the next 30 minutes aloud."])
b += arrow(450, 104, 450, 124)
b += box(215, 124, 470, 78, ["2  SCAN: look, listen, smell, ask (8 questions)", "fire/smoke  structure  water  air", "radiation  disease  people  weather", "write every YES on paper"])
b += arrow(450, 202, 450, 222)
b += box(215, 222, 470, 62, ["3  RANK by time to harm, then severity", "band 5: within 1 hour   band 4: within 6 hours", "band 3: 24 h   band 2: 3 days   band 1: longer"])
b += arrow(450, 284, 450, 304)
b += box(20, 304, 270, 118, ["BAND 5 (do now, in parallel)", "fire / gas smell: leave, do not switch", "anything on; CO: all to fresh air;", "bleeding: pressure/tourniquet (F06)", "count heads; write names"])
b += box(315, 304, 270, 118, ["BANDS 4-3 (first 6-24 h)", "heat one small room (A01 Ch2, F01)", "water: fill every container", "dry clothes; ground insulation", "watch rota begins at dusk"])
b += box(610, 304, 270, 118, ["BANDS 2-1 (day 2-3)", "water treatment, latrine, food", "inventory and days of supply", "neighbours; logbook;", "stay-or-go review (section 9.6)"])
b += arrow(450, 284, 155, 304); b += arrow(450, 284, 450, 304); b += arrow(450, 284, 745, 304)
b += box(215, 450, 470, 60, ["4  RE-SCAN every 6 hours and after any change", "Has the weather, the fire, the water or the group changed?"])
b += arrow(450, 422, 450, 450)
b += t(450, 536, "Not specialist-reviewed. Draft. Original Vol 1 Ch 1 s2-3; this chapter s6, s9. Band limits are this chapter's teaching rule (unverified).", 11, "middle")
w("A01-F10-first-hour-triage-flow.svg", 900, 556, b, "A01-F10 First hour triage flow")

# F11 fallout decay (log-log)
X0, Y0, XW, YH = 90, 60, 720, 360   # plot box
def px(th): return X0 + XW * (math.log10(th) - math.log10(0.5)) / (math.log10(400) - math.log10(0.5))
def py(f): return Y0 + YH * (math.log10(1.0) - math.log10(f)) / (math.log10(1.0) - math.log10(0.0005)) if f <= 1 else Y0
b = t(450, 26, "A01-F11  Fallout dose rate after a burst: R(t) = R1 x t^-1.2 (log-log; fraction of the 1-hour rate)", 15, "middle", True)
b += f'<rect x="{X0}" y="{Y0}" width="{XW}" height="{YH}" fill="none" stroke="#000" stroke-width="1.5"/>\n'
for th, lab in ((1, "1 h"), (2, "2 h"), (7, "7 h"), (24, "24 h"), (49, "49 h"), (168, "1 week"), (343, "343 h")):
    b += line(px(th), Y0, px(th), Y0 + YH, 0.5, "2 4") + t(px(th), Y0 + YH + 16, lab, 11, "middle")
for f, lab in ((1, "100 %"), (0.1, "10 %"), (0.01, "1 %"), (0.001, "0.1 %")):
    b += line(X0, py(f), X0 + XW, py(f), 0.5, "2 4") + t(X0 - 6, py(f) + 4, lab, 11, "end")
pts = []
for i in range(0, 241):
    th = 0.5 * (400 / 0.5) ** (i / 240); f = min(1.0, th ** -1.2) if th >= 1 else 1.0
    if th < 1: continue
    pts.append(f"{px(th):.1f},{py(f):.1f}")
b += f'<polyline points="{" ".join(pts)}" fill="none" stroke="#000" stroke-width="2.5"/>\n'
for th in (1, 7, 49, 343):
    f = th ** -1.2
    b += f'<circle cx="{px(th):.1f}" cy="{py(f):.1f}" r="5" fill="#000"/>\n'
b += t(px(7) + 10, py(7 ** -1.2) - 8, "7 h: 9.7 %  (about one tenth)", 12)
b += t(px(49) + 10, py(49 ** -1.2) - 8, "49 h: 0.94 %  (about one hundredth)", 12)
b += t(px(343) - 14, py(343 ** -1.2) - 22, "343 h: 0.09 %", 12, "end")
# shelter band 0-24 h
b += f'<rect x="{px(1):.1f}" y="{Y0 + YH + 28}" width="{px(24)-px(1):.1f}" height="14" fill="#bbb" stroke="#000"/>\n' + t(px(1) + 4, Y0 + YH + 39, "minimum shelter 24 h (original)", 11)
b += f'<rect x="{px(24):.1f}" y="{Y0 + YH + 28}" width="{px(48)-px(24):.1f}" height="14" fill="#ddd" stroke="#000"/>' + t(px(48) + 6, Y0 + YH + 39, "ideal 48 h", 11)
b += t(X0 + XW / 2, Y0 + YH + 70, "time after the burst (hours), logarithmic", 12, "middle")
b += t(30, Y0 + YH / 2, "rate relative to 1 hour", 12, "middle", rot=-90)
b += t(450, Y0 + YH + 96, "Source-supported at excerpt level: HHS REMM / DHS / OSHA statements of the t^-1.2 law and 7-10 rule. Valid for fallout only, roughly 1 h to a few months. Not specialist-reviewed.", 11, "middle")
w("A01-F11-fallout-decay-curve.svg", 900, 520, b, "A01-F11 Fallout decay curve")

# F12 wind chill
def wc(Ta, V):
    v = V ** 0.16; return 13.12 + 0.6215 * Ta - 11.37 * v + 0.3965 * Ta * v
X0, Y0, XW, YH = 90, 60, 720, 380
Tmin, Tmax, Wmin, Wmax = -45, 0, -70, 0
def qx(T): return X0 + XW * (T - Tmin) / (Tmax - Tmin)
def qy(Wc): return Y0 + YH * (Wmax - Wc) / (Wmax - Wmin)
b = t(450, 26, "A01-F12  Wind chill (deg C) against air temperature, for four wind speeds", 15, "middle", True)
b += f'<rect x="{X0}" y="{Y0}" width="{XW}" height="{YH}" fill="none" stroke="#000" stroke-width="1.5"/>\n'
for T in range(-40, 1, 10):
    b += line(qx(T), Y0, qx(T), Y0 + YH, 0.5, "2 4") + t(qx(T), Y0 + YH + 16, str(T), 11, "middle")
for Wc in range(-60, 1, 10):
    b += line(X0, qy(Wc), X0 + XW, qy(Wc), 0.5, "2 4") + t(X0 - 6, qy(Wc) + 4, str(Wc), 11, "end")
b += f'<rect x="{X0}" y="{qy(-27):.1f}" width="{XW}" height="{qy(-40)-qy(-27):.1f}" fill="#e6e6e6" opacity="0.8"/>\n'
b += f'<rect x="{X0}" y="{qy(-40):.1f}" width="{XW}" height="{qy(-70)-qy(-40):.1f}" fill="#c8c8c8" opacity="0.8"/>\n'
b += line(X0, qy(-27), X0 + XW, qy(-27), 1.5, "8 4") + t(X0 + 6, qy(-27) - 5, "-27: risk of frostbite and windburn rises (Health Canada)", 11)
b += line(X0, qy(-40), X0 + XW, qy(-40), 1.5, "8 4") + t(X0 + 6, qy(-40) - 5, "-40: frostbite possible in about 5-10 minutes (band unverified)", 11)
styles = {10: ("none", "10 km/h"), 20: ("10 3", "20 km/h"), 30: ("3 3", "30 km/h"), 50: ("1 3", "50 km/h")}
for V, (dash, lab) in styles.items():
    pts = " ".join(f"{qx(T):.1f},{qy(wc(T,V)):.1f}" for T in range(-45, 1, 5))
    d = f' stroke-dasharray="{dash}"' if dash != "none" else ""
    b += f'<polyline points="{pts}" fill="none" stroke="#000" stroke-width="2"{d}/>\n'
    ly = Y0 + 18 + 18 * list(styles).index(V)
    b += f'<line x1="{X0+380}" y1="{ly-4}" x2="{X0+430}" y2="{ly-4}" stroke="#000" stroke-width="2"{d}/>' + t(X0 + 438, ly, lab + " wind", 11)
b += t(X0 + XW / 2, Y0 + YH + 38, "air temperature (deg C)", 12, "middle") + t(30, Y0 + YH / 2, "wind chill (deg C)", 12, "middle", rot=-90)
b += t(450, Y0 + YH + 62, "Formula: 13.12 + 0.6215 Ta - 11.37 V^0.16 + 0.3965 Ta V^0.16 (V in km/h); matches the NWS imperial form to 0.05 deg C. Valid for wind above about 5 km/h.", 11, "middle")
b += t(450, Y0 + YH + 80, "Example: -20 C with a 30 km/h wind feels like -32.6. Exposed skin only; wind chill does not cool objects below the air temperature. Not specialist-reviewed.", 11, "middle")
w("A01-F12-wind-chill-chart.svg", 900, 545, b, "A01-F12 Wind chill chart")

# F13 72-hour timeline
b = t(450, 26, "A01-F13  The 72-hour plan on one page (winter order; in summer move WATER above SHELTER)", 15, "middle", True)
X0, XW = 200, 660
def hx(h): return X0 + XW * h / 72
rows = [("SAFETY / HEADCOUNT", [(0, 1)]), ("SHELTER + HEAT", [(1, 3), (3, 72)]), ("WATER", [(3, 6), (6, 72)]), ("INVENTORY + DAYS", [(6, 12), (12, 72)]),
        ("WATCH ROTA", [(12, 72)]), ("FOOD (perishables first)", [(12, 24), (24, 72)]), ("SANITATION", [(24, 30), (30, 72)]), ("NEIGHBOURS + SURROUNDINGS", [(24, 48)]),
        ("RE-SCAN THREATS", [(24, 25), (48, 49), (71, 72)]), ("7-DAY PLAN + STAY/GO", [(48, 72)])]
for h in (0, 12, 24, 36, 48, 60, 72):
    b += line(hx(h), 44, hx(h), 44 + 30 * len(rows) + 6, 0.5, "2 4") + t(hx(h), 40, f"{h} h", 11, "middle")
for i, (nm, segs) in enumerate(rows):
    y = 52 + 30 * i
    b += t(X0 - 8, y + 16, nm, 11, "end")
    for k, (a, e) in enumerate(segs):
        fill = "#888" if k == 0 else "#ddd"
        b += f'<rect x="{hx(a):.1f}" y="{y}" width="{max(3, hx(e)-hx(a)):.1f}" height="22" fill="{fill}" stroke="#000"/>\n'
b += t(450, 52 + 30 * len(rows) + 26, "dark grey = set-up task   light grey = keep doing it (maintain, repeat, review)", 11, "middle")
b += t(450, 52 + 30 * len(rows) + 46, "Daylight at 53.5 N is about 7.5 h at the winter solstice: plan outdoor work around midday. Bars are a teaching schedule, not a measured one. Not specialist-reviewed.", 11, "middle")
w("A01-F13-72-hour-plan-timeline.svg", 900, 52 + 30 * len(rows) + 66, b, "A01-F13 72 hour plan timeline")
print("done")
