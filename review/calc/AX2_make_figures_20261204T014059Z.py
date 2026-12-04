"""Task X2 (illustrations, A-series) figure generator, run 2026-12-04T014059Z.
Run from the repo root:  python3 review/calc/AX2_make_figures_20261204T014059Z.py
Makes four monochrome SVGs from numbers that already appear in the chapters, recomputing every plotted
value here from the chapter's own formula (stdlib only) and asserting it equals the chapter's stated value.
  A07-F11  inaccessible-base height by two sightings (A07 ch1B s.4, formula H = D/(cot a1 - cot a2))
  A10-P10  safe internal temperatures: Vol10 vs Health Canada (A10 ch2 supplement B, Table 9.1)
  A10-P11  dew-point rule minus Magnus vs RH (A10 ch2 supplement B, Table 8.4)
  A10-P12  cropland per person vs wheat yield (A10 ch2 supplement B, s.7.2)
"""
import math, os
TS = "20261204T014059Z"
OUT7 = "development/illustrations/A07"
OUT10 = "development/illustrations/A10"
os.makedirs(OUT7, exist_ok=True); os.makedirs(OUT10, exist_ok=True)
FONT = 'font-family="serif"'


def head(w, h, title, desc):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" %s font-size="13">\n'
            '<title>%s</title>\n<desc>%s</desc>\n<rect x="0" y="0" width="%d" height="%d" fill="#fff"/>\n'
            % (w, h, w, h, FONT, title, desc, w, h))


def t(x, y, s, size=13, anchor="start", weight="normal", extra="", halo=False):
    s = s.replace("&", "&amp;").replace("<", "&lt;")
    if halo:
        extra += ' stroke="#fff" stroke-width="4" paint-order="stroke" stroke-linejoin="round"'
    return '<text x="%.1f" y="%.1f" font-size="%d" text-anchor="%s" font-weight="%s" %s>%s</text>\n' % (x, y, size, anchor, weight, extra, s)


def line(x1, y1, x2, y2, w=1, dash="", col="#000"):
    d = ' stroke-dasharray="%s"' % dash if dash else ""
    return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"%s/>\n' % (x1, y1, x2, y2, col, w, d)


def poly(pts, w=2, dash=""):
    d = ' stroke-dasharray="%s"' % dash if dash else ""
    return '<polyline points="%s" fill="none" stroke="#000" stroke-width="%s"%s/>\n' % (" ".join("%.1f,%.1f" % p for p in pts), w, d)


# ---------------------------------------------------------------- A07-F11
def fig_a07_f11():
    D, a1, a2 = 30.0, 30.0, 45.0
    cot = lambda a: 1 / math.tan(math.radians(a))
    H = D / (cot(a1) - cot(a2))
    x_near = H / math.tan(math.radians(a2))      # near point to foot
    x_far = x_near + D
    assert round(H, 2) == 40.98 and round(x_near, 2) == 40.98 and round(cot(a1), 4) == 1.7321
    assert abs(H - x_far * math.tan(math.radians(a1))) < 1e-9   # second sighting line closes
    s = 7.0                                  # px per metre
    W, Hh = 760, 650
    gy = 400.0                               # ground line
    eye = 1.6 * s                            # eye height drawn at an assumed 1.6 m, for drawing only
    ey = gy - eye
    x0 = 60.0
    xn = x0 + D * s
    xb = x0 + x_far * s
    ytop = ey - H * s
    o = head(W, Hh, "A07-F11 Height of an object whose base cannot be reached (to scale)",
             "Two sightings 30 m apart on a line toward the object, at 30 and 45 degrees; height above eye level 40.98 m.")
    o += t(W / 2, 24, "Figure A07-F11. Height when the foot cannot be reached: two sightings (drawn to scale)", 15, "middle", "bold")
    o += t(W / 2, 42, "Worked example of A07 Ch1B formula H = D / (cot a1 - cot a2). Scale 1 m = 7 px; scale bar below.", 12, "middle")
    # ground, object, stations
    o += line(30, gy, 730, gy, 2)
    for k in range(0, 700, 12):
        o += line(30 + k, gy, 24 + k, gy + 8, 1)
    o += line(xb, gy, xb, ytop, 3)                       # object
    o += line(xb - 8, ytop, xb + 8, ytop, 3)
    o += t(xb + 12, ytop + 4, "top of object (1)", 13)
    o += t(xb - 10, gy + 20, "foot (2), cannot be reached", 12, "end")
    # eye-level line, horizontal
    o += line(x0, ey, xb + 30, ey, 1, "7,4")
    o += t(xb + 34, ey + 4, "eye level", 12)
    # stations
    for (xs, lab) in ((x0, "far point (3)"), (xn, "near point (4)")):
        o += line(xs, gy, xs, ey, 3)
        o += '<circle cx="%.1f" cy="%.1f" r="3.5" fill="#fff" stroke="#000" stroke-width="1.5"/>\n' % (xs, ey)
        o += t(xs, gy + 20, lab, 13, "middle", "bold")
    # sight lines
    o += line(x0, ey, xb, ytop, 2)
    o += line(xn, ey, xb, ytop, 2, "9,4")
    # angle arcs
    r1, r2 = 70, 55
    o += '<path d="M %.1f %.1f A %d %d 0 0 0 %.1f %.1f" fill="none" stroke="#000"/>\n' % (
        x0 + r1, ey, r1, r1, x0 + r1 * math.cos(math.radians(a1)), ey - r1 * math.sin(math.radians(a1)))
    o += t(x0 + r1 + 6, ey - 12, "a1 = 30°", 13)
    o += '<path d="M %.1f %.1f A %d %d 0 0 0 %.1f %.1f" fill="none" stroke="#000"/>\n' % (
        xn + r2, ey, r2, r2, xn + r2 * math.cos(math.radians(a2)), ey - r2 * math.sin(math.radians(a2)))
    o += t(xn + r2 + 4, ey - 30, "a2 = 45°", 13)
    # dimension lines under ground
    def dim(xa, xb_, y, label):
        r = line(xa, y, xb_, y, 1)
        r += line(xa, y - 5, xa, y + 5, 1) + line(xb_, y - 5, xb_, y + 5, 1)
        r += t((xa + xb_) / 2, y - 5, label, 13, "middle")
        return r
    o += dim(x0, xn, gy + 48, "D = 30 m (measured, level)")
    o += dim(xn, xb, gy + 48, "x = H / tan 45° = 40.98 m")
    o += dim(x0, xb, gy + 72, "x + D = 70.98 m = H / tan 30°")
    # height dimension
    hx = xb + 125
    o += line(hx, ey, hx, ytop, 1) + line(hx - 5, ey, hx + 5, ey, 1) + line(hx - 5, ytop, hx + 5, ytop, 1)
    o += t(hx + 8, (ey + ytop) / 2 - 4, "H above", 13) + t(hx + 8, (ey + ytop) / 2 + 12, "eye level", 13)
    o += t(hx + 8, (ey + ytop) / 2 + 28, "= 40.98 m", 13, weight="bold")
    # scale bar
    sb_y = gy + 104
    o += line(40, sb_y, 40 + 10 * s, sb_y, 3) + t(40 + 10 * s + 8, sb_y + 4, "scale bar: 10 m", 12)
    # parts / notes block
    ny = gy + 140
    notes = ["Parts: (1) top of object   (2) foot, hidden or across water or a ditch   (3) far point   (4) near point",
             "Method: stand at (3), read a1; walk D toward the object on level ground; stand at (4), read a2.",
             "cot 30° = 1.7321, cot 45° = 1.0000;  H = 30 / (1.7321 - 1.0000) = 30 / 0.7321 = 40.98 m above the eye.",
             "Total height = H + your eye height above the ground (the 1.6 m eye height drawn here is for the picture only).",
             "Check: a1 and a2 should differ by 10° or more (here 15°); if they are nearly equal the answer is wild. Lengthen D."]
    for i, n in enumerate(notes):
        o += t(30, ny + i * 17, n, 12)
    o += t(W - 14, Hh - 10, "Status: draft; formula checked in code only (review/calc/A07_trig_calc.py T9 and X2 script); not field-tested; no print proof.", 10, "end")
    o += "</svg>\n"
    p = "%s/A07-F11-inaccessible-base-two-sightings-%s.svg" % (OUT7, TS)
    open(p, "w").write(o)
    return p


# ---------------------------------------------------------------- A10-P10
def fig_a10_p10():
    c2f = lambda c: c * 9 / 5 + 32
    # (label, Vol10 value or None, Vol10 text, Health Canada value)   source: A10 ch2 supp B Table 9.1
    rows = [("Whole poultry, whole game birds", 74, "", 82),
            ("Fish", 63, "", 70),
            ("Whole cuts of game (deer, moose, bison, small game)", 71, "", 74),
            ("Poultry pieces, ground poultry, stuffing", 74, "", 74),
            ("Ground meat, sausage (beef, pork)", 71, "", 71),
            ("Ground game (wild)", 74, "", 74),
            ("Bear and other large game", 74, "", 74),
            ("Pork pieces and whole cuts", None, "not given", 71),
            ("Leftovers", None, "'steaming hot'", 74),
            ("Egg dishes", None, "not given", 74)]
    assert round(c2f(82)) == 180 and round(c2f(70)) == 158 and round(c2f(74), 1) == 165.2 and round(c2f(71), 1) == 159.8
    W, H = 980, 620
    px0, px1 = 400.0, 720.0
    lo, hi = 60.0, 85.0
    X = lambda c: px0 + (c - lo) / (hi - lo) * (px1 - px0)
    top, rowh = 118.0, 36.0
    o = head(W, H, "A10-P10 Safe internal cooking temperatures: Vol10 against Health Canada",
             "Dot plot per food: Vol10 Ch2 value (open circle) and Health Canada 2024-06-04 value (filled circle) in degrees C, with degrees F.")
    o += t(W / 2, 24, "Figure A10-P10. Safe internal temperature: Vol10 Ch2 4.1 against the Health Canada chart", 15, "middle", "bold")
    o += t(W / 2, 43, "Read the thickest part, not touching bone. Where the open circle is left of the filled one, use the filled value.", 12, "middle")
    # top axis F, bottom axis C
    o += line(px0, top - 14, px1, top - 14, 1)
    for c in range(60, 86, 5):
        o += line(X(c), top - 14, X(c), top - 8, 1) + t(X(c), top - 20, "%d °F" % round(c2f(c)), 11, "middle")
    ybot = top + len(rows) * rowh + 6
    o += line(px0, ybot, px1, ybot, 1)
    for c in range(60, 86, 5):
        o += line(X(c), ybot, X(c), ybot + 6, 1) + t(X(c), ybot + 21, "%d" % c, 12, "middle")
        o += line(X(c), top - 14, X(c), ybot, 0.6, "1,5")
    o += t((px0 + px1) / 2, ybot + 40, "Internal temperature, °C (scale along the top: °F, converted from the °C tick)", 12, "middle")
    for i, (lab, v, vt, hc) in enumerate(rows):
        y = top + i * rowh + rowh / 2 - 4
        if i % 2 == 0:
            o += '<rect x="20" y="%.1f" width="%d" height="%.1f" fill="#f0f0f0"/>\n' % (y - rowh / 2 + 4, W - 40, rowh)
        o += t(30, y + 4, "%d  %s" % (i + 1, lab), 12)
        if v is not None and v != hc:
            o += line(X(v), y, X(hc), y, 2.5)
        if v is not None:
            o += '<circle cx="%.1f" cy="%.1f" r="6" fill="#fff" stroke="#000" stroke-width="2"/>\n' % (X(v), y)
        o += '<circle cx="%.1f" cy="%.1f" r="6" fill="#000" stroke="#000"/>\n' % (X(hc), y)
        lbl = "%d °C (%d °F)" % (hc, round(c2f(hc)))
        o += t(X(hc) + 12, y + 4, lbl, 11, "start", "bold" if (v is not None and v != hc) or v is None else "normal", halo=True)
        if v is not None and v != hc:
            o += t(px1 + 80, y + 4, "Vol10 low by %d °C" % (hc - v), 12, weight="bold")
        elif v is None:
            o += t(px1 + 80, y + 4, "Vol10: %s" % vt, 11)
        else:
            o += t(px1 + 80, y + 4, "agrees", 11)
    ly = ybot + 64
    o += '<circle cx="40" cy="%.1f" r="6" fill="#fff" stroke="#000" stroke-width="2"/>\n' % ly + t(54, ly + 4, "Vol10 Ch2 section 4.1 as written", 12)
    o += '<circle cx="40" cy="%.1f" r="6" fill="#000"/>\n' % (ly + 24) + t(54, ly + 28, "Health Canada, Safe cooking temperatures, 2024-06-04 (read 2026-12-03)", 12)
    o += t(W - 14, H - 10, "Status: draft; values from A10 Ch2 supplement B Table 9.1 and its script; no specialist review; no print proof. Colour does not prove a safe temperature.", 10, "end")
    o += "</svg>\n"
    p = "%s/A10-P10-safe-temperatures-vol10-vs-health-canada-%s.svg" % (OUT10, TS)
    open(p, "w").write(o)
    return p


# ---------------------------------------------------------------- A10-P11
def magnus(T, RH):
    a, b = 17.62, 243.12
    g = math.log(RH / 100) + a * T / (b + T)
    return b * g / (a - g)


def fig_a10_p11():
    Ts = (5, 10, 15, 20, 25)
    err = lambda T, RH: (T - (100 - RH) / 5) - magnus(T, RH)
    # chapter Table 8.4 spot values
    chk = {(5, 80): -0.8, (10, 60): -0.6, (15, 60): -0.3, (20, 80): -0.4, (20, 40): 2.0, (25, 40): 2.5}
    for k, v in chk.items():
        assert abs(round(err(*k), 1) - v) < 0.051, (k, err(*k), v)
    worst60 = max(abs(err(T, RH)) for T in (5, 10, 15, 20, 25) for RH in (60, 80, 95))
    print("A10-P11: worst |rule - Magnus| for RH 60-95 at tested T:", round(worst60, 2))
    assert worst60 < 1.0
    W, H = 840, 560
    px0, px1, py0, py1 = 90.0, 640.0, 90.0, 440.0
    xlo, xhi, ylo, yhi = 40.0, 100.0, -1.0, 3.0
    X = lambda r: px0 + (r - xlo) / (xhi - xlo) * (px1 - px0)
    Y = lambda e: py1 - (e - ylo) / (yhi - ylo) * (py1 - py0)
    o = head(W, H, "A10-P11 Dew-point rule minus Magnus formula against relative humidity",
             "Error in degrees C of the rule dew point = T - (100-RH)/5 against the Magnus formula, for T 5 to 25 C and RH 40 to 100 percent.")
    o += t(W / 2, 24, "Figure A10-P11. Error of the dew-point rule T - (100 - RH)/5 against the Magnus formula", 15, "middle", "bold")
    o += t(W / 2, 43, "Positive error = the rule gives a dew point that is too high = a false 'no frost' signal (the unsafe direction).", 12, "middle")
    for e in range(-1, 4):
        o += line(px0, Y(e), px1, Y(e), 0.6, "1,5") + t(px0 - 8, Y(e) + 4, "%+d" % e if e else "0", 12, "end")
    for r in range(40, 101, 10):
        o += line(X(r), py1, X(r), py1 + 6, 1) + t(X(r), py1 + 21, "%d" % r, 12, "middle")
    o += line(px0, py0, px0, py1, 1.5) + line(px0, py1, px1, py1, 1.5)
    o += line(px0, Y(0), px1, Y(0), 1.5)
    o += t((px0 + px1) / 2, py1 + 44, "Relative humidity RH, %", 13, "middle")
    o += '<text transform="translate(30 %.1f) rotate(-90)" font-size="13" text-anchor="middle">Rule minus Magnus, °C</text>\n' % ((py0 + py1) / 2)
    # +-1 C band lines
    o += line(px0, Y(1), px1, Y(1), 1.5, "10,4") + t(px1 - 4, Y(1) - 6, "+1 °C limit", 12, "end")
    o += line(px0, Y(-1), px1, Y(-1), 1.5, "10,4") + t(px1 - 4, Y(-1) - 6, "-1 °C limit", 12, "end")
    # RH 50 line
    o += line(X(50), py0, X(50), py1, 2)
    o += t(X(50) + 6, py0 + 14, "RH 50 %: use the rule only", 12) + t(X(50) + 6, py0 + 29, "at or to the right of here", 12)
    dashes = ["", "9,4", "3,3", "12,3,2,3", "1,4"]
    widths = [2.5, 2.5, 2.5, 2.5, 3.5]
    for T, d, w in zip(Ts, dashes, widths):
        pts = [(X(r), Y(err(T, r))) for r in range(40, 101, 2)]
        o += poly(pts, w, d)
    # direct labels at RH 40 end (left): values
    for T in Ts:
        e = err(T, 54)
        o += t(X(54), Y(e) - 7, "%d °C" % T, 12, halo=True)
    # key
    ky = py0 + 6
    kx = px1 + 24
    o += t(kx, ky + 6, "Air temperature T", 12, weight="bold")
    for i, (T, d, w) in enumerate(zip(Ts, dashes, widths)):
        yy = ky + 28 + i * 22
        o += '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="%s"%s/>\n' % (kx, yy, kx + 44, yy, w, ' stroke-dasharray="%s"' % d if d else "")
        o += t(kx + 52, yy + 4, "%d °C" % T, 12)
    # checked points
    o += t(kx, ky + 160, "Chapter Table 8.4:", 12, weight="bold")
    o += t(kx, ky + 178, "20 °C, RH 40 %: +2.0", 12)
    o += t(kx, ky + 194, "25 °C, RH 40 %: +2.5", 12)
    o += t(kx, ky + 210, "5 °C, RH 80 %: -0.8", 12)
    o += t(30, py1 + 78, "Within ±1 °C for RH 60 % and above at all five temperatures tested (script check). Below RH 50 % subtract 1 to 2 °C from the rule dew point (correction C-A10-8).", 12)
    o += t(30, py1 + 96, "Magnus constants a = 17.62, b = 243.12 (Vol10 rule is the Lawrence 2005 approximation, reported good to 1 °C for 0-30 °C and RH 50-100 %).", 12)
    o += t(W - 14, H - 8, "Status: draft; every plotted point recomputed in code (review/calc/AX2_make_figures_20261204T014059Z.py); no print proof.", 10, "end")
    o += "</svg>\n"
    p = "%s/A10-P11-dew-point-rule-error-vs-humidity-%s.svg" % (OUT10, TS)
    open(p, "w").write(o)
    return p


# ---------------------------------------------------------------- A10-P12
def fig_a10_p12():
    E, d = 2400.0, 3400.0
    need = lambda Y, L: E * 365 * L / (Y * d)
    BU = 67.25   # kg/ha per bu/ac for wheat; chapter uses 1345, 2018, 1009 for 20, 30, 15
    for bu, kg in ((20, 1345), (30, 2018), (15, 1009)):
        assert abs(bu * BU - kg) < 1
    assert round(need(1345, 1.0), 3) == 0.192 and round(need(2018, 1.0), 3) == 0.128
    assert round(need(1345, 1.375), 3) == 0.263 and round(need(2018, 1.375), 3) == 0.176 and round(need(1009, 1.375), 3) == 0.351
    y015_1 = E * 365 / (0.15 * d)
    y015_2 = E * 365 * 1.375 / (0.15 * d)
    W, H = 840, 610
    px0, px1, py0, py1 = 90.0, 660.0, 100.0, 450.0
    xlo, xhi, ylo, yhi = 800.0, 2800.0, 0.0, 0.5
    X = lambda y: px0 + (y - xlo) / (xhi - xlo) * (px1 - px0)
    Y = lambda a: py1 - (a - ylo) / (yhi - ylo) * (py1 - py0)
    o = head(W, H, "A10-P12 Staple cropland per person against wheat yield",
             "Hectares of wheat per person for 2400 kcal per day, with and without the 1.375 loss and reserve factor, against the Vol10 band 0.10 to 0.15 ha.")
    o += t(W / 2, 24, "Figure A10-P12. Wheat cropland needed per person against yield (2,400 kcal/day, 3,400 kcal/kg)", 15, "middle", "bold")
    o += t(W / 2, 43, "A = (E x 365 x L) / (Y x d).  L = 1 is a best case; L = 1.375 adds milling, storage loss and carry-over reserve (A10 supp B, 7.2).", 12, "middle")
    # band
    o += '<defs><pattern id="h" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="7" stroke="#000" stroke-width="1"/></pattern></defs>\n'
    o += '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="url(#h)" stroke="#000" stroke-width="1"/>\n' % (px0, Y(0.15), px1 - px0, Y(0.10) - Y(0.15))
    o += '<rect x="%.1f" y="%.1f" width="330" height="22" fill="#fff" stroke="#000"/>\n' % (px0 + 14, Y(0.05) - 15)
    o += t(px0 + 22, Y(0.05), "Hatched band: Vol10 s.2.4 figure, 0.10-0.15 ha", 12)
    for a in (0.0, 0.1, 0.2, 0.3, 0.4, 0.5):
        o += line(px0, Y(a), px1, Y(a), 0.6, "1,5") + t(px0 - 8, Y(a) + 4, "%.1f" % a, 12, "end")
    for y in range(1000, 2801, 400):
        o += line(X(y), py1, X(y), py1 + 6, 1) + t(X(y), py1 + 21, "{:,}".format(y), 12, "middle")
    # bu/ac top axis
    o += line(px0, py0 - 12, px1, py0 - 12, 1)
    for bu in (15, 20, 25, 30, 35, 40):
        xx = X(bu * BU)
        o += line(xx, py0 - 12, xx, py0 - 6, 1) + t(xx, py0 - 18, "%d" % bu, 12, "middle")
    o += t(px0, py0 - 32, "bu/ac", 12)
    o += line(px0, py0, px0, py1, 1.5) + line(px0, py1, px1, py1, 1.5)
    o += t((px0 + px1) / 2, py1 + 44, "Wheat yield Y, kg per hectare (top scale: bushels per acre, 1 bu/ac = 67.25 kg/ha)", 13, "middle")
    o += '<text transform="translate(30 %.1f) rotate(-90)" font-size="13" text-anchor="middle">Cropland per person, hectares</text>\n' % ((py0 + py1) / 2)
    ys = list(range(800, 2801, 25))
    o += poly([(X(y), Y(need(y, 1.375))) for y in ys], 3)
    o += poly([(X(y), Y(need(y, 1.0))) for y in ys], 2.5, "9,4")
    # marked points
    for bu, kg in ((15, 1009), (20, 1345), (30, 2018)):
        a = need(kg, 1.375)
        o += '<circle cx="%.1f" cy="%.1f" r="5" fill="#000"/>\n' % (X(kg), Y(a))
        o += t(X(kg) + 9, Y(a) - 8, "%d bu/ac: %.3f ha" % (bu, a), 12, weight="bold")
    for bu, kg in ((20, 1345), (30, 2018)):
        a = need(kg, 1.0)
        o += '<circle cx="%.1f" cy="%.1f" r="5" fill="#fff" stroke="#000" stroke-width="2"/>\n' % (X(kg), Y(a))
        if bu == 20:
            o += t(X(kg) - 9, Y(a) + 20, "%d bu/ac: %.3f ha" % (bu, a), 12, "end", halo=True)
        else:
            o += line(X(kg), Y(a) + 6, X(kg), Y(0.10) + 8, 1)
            o += t(X(kg) + 4, Y(0.10) + 22, "%d bu/ac: %.3f ha" % (bu, a), 12, halo=True)
    # key
    kx, ky = px1 + 20, py0 + 10
    o += '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="3"/>\n' % (kx, ky + 8, kx + 40, ky + 8) + t(kx + 46, ky + 12, "L = 1.375", 12)
    o += '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="2.5" stroke-dasharray="9,4"/>\n' % (kx, ky + 30, kx + 40, ky + 30) + t(kx + 46, ky + 34, "L = 1.0", 12)
    o += t(30, py1 + 78, "To fit inside 0.15 ha per person a wheat-only plan needs at least %s kg/ha (%.1f bu/ac) with L = 1, or %s kg/ha (%.1f bu/ac) with L = 1.375." % (
        "{:,.0f}".format(y015_1), y015_1 / BU, "{:,.0f}".format(y015_2), y015_2 / BU), 12)
    o += t(30, py1 + 96, "The band is therefore reached only at about %.0f bu/ac or more with no reserve," % (y015_1 / BU), 12)
    o += t(30, py1 + 114, "or %.0f bu/ac or more with the reserve factor (correction C-A10-6). Potato and mixed-crop yields were not checked." % (y015_2 / BU), 12)
    o += t(W - 14, H - 10, "Status: draft; points recomputed in code; yields are the chapter's stated examples, not measurements; no print proof.", 10, "end")
    o += "</svg>\n"
    p = "%s/A10-P12-cropland-per-person-vs-wheat-yield-%s.svg" % (OUT10, TS)
    open(p, "w").write(o)
    return p


if __name__ == "__main__":
    for f in (fig_a07_f11, fig_a10_p10, fig_a10_p11, fig_a10_p12):
        print("wrote", f())
