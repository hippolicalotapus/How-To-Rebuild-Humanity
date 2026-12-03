"""Generates A01-F06..F09 (monochrome SVG). Run: python3 review/calc/a01_firstaid_make_figures.py"""
import math, os
OUT = "development/illustrations/A01"
os.makedirs(OUT, exist_ok=True)
H = '<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Helvetica,Arial,sans-serif" font-size="13">\n<rect width="100%%" height="100%%" fill="#fff"/>\n'
def w(name, W, Hh, body, title):
    open(f"{OUT}/{name}", "w").write(H % (W, Hh, W, Hh) + f'<title>{title}</title>\n' + body + "</svg>\n")
def t(x, y, s, size=13, anchor="start", bold=False):
    s = s.replace("&", "&amp;")
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}"{" font-weight=\"bold\"" if bold else ""}>{s}</text>\n'
def box(x, y, wd, h, lines, bold_first=True, dash=False):
    s = f'<rect x="{x}" y="{y}" width="{wd}" height="{h}" fill="#fff" stroke="#000" stroke-width="1.5"{" stroke-dasharray=\"6 4\"" if dash else ""}/>\n'
    for i, l in enumerate(lines):
        s += t(x + wd / 2, y + 20 + 16 * i, l, anchor="middle", bold=(bold_first and i == 0))
    return s
def arrow(x1, y1, x2, y2):
    a = math.atan2(y2 - y1, x2 - x1); h = 8
    p = f"{x2},{y2} {x2-h*math.cos(a-0.4):.1f},{y2-h*math.sin(a-0.4):.1f} {x2-h*math.cos(a+0.4):.1f},{y2-h*math.sin(a+0.4):.1f}"
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#000" stroke-width="1.5"/><polygon points="{p}" fill="#000"/>\n'

# F06 bleeding decision flow
b = t(450, 26, "A01-F06  Severe bleeding: what to do, in order (not to scale; read left to right, top to bottom)", 15, "middle", True)
b += box(300, 45, 300, 52, ["1  SEE BLOOD: shout for help", "Wear gloves/bag if possible; do not delay"])
b += arrow(450, 97, 450, 118)
b += box(250, 118, 400, 66, ["2  Spurting, pooling, or limb cut off?", "Or cannot keep pressure on?", "Is the wound on a limb?"])
b += arrow(300, 184, 150, 222); b += t(150, 212, "YES, limb", anchor="end")
b += arrow(600, 184, 750, 222); b += t(660, 212, "NO: neck, groin, armpit, trunk")
b += box(20, 222, 260, 100, ["3A  TOURNIQUET", "5-8 cm above wound, not on a joint", "strap 4 cm or wider; tighten until", "bleeding stops; lock; write the time"])
b += box(620, 222, 270, 100, ["3B  PACK + PRESS", "stuff the wound full of gauze/cloth", "press with body weight, 10 min by", "the clock (3 min if hemostatic gauze)"])
b += arrow(150, 322, 150, 352); b += arrow(755, 322, 755, 352)
b += box(20, 352, 260, 66, ["4  STILL BLEEDING?", "Second tourniquet, hand's width above"])
b += box(620, 352, 270, 66, ["4  STILL SOAKING THROUGH?", "Add cloth on top; never lift the first"])
b += arrow(280, 385, 330, 440); b += arrow(620, 385, 570, 440)
b += box(250, 440, 400, 82, ["5  KEEP WARM, LIE FLAT, RECHECK EVERY 15 MIN", "Insulate underneath. Do not loosen a tourniquet.", "Chart: time of injury, time applied, pulse, colour"])
b += t(450, 552, "Not specialist-reviewed. Draft. Source: original Vol 1 Ch 4 s5; this chapter s5. Practise with winter gloves on.", 11, "middle")
w("A01-F06-severe-bleeding-decision-flow.svg", 940, 570, b, "A01-F06 Severe bleeding decision flow")

# F07 improvised windlass tourniquet (side view of a thigh, not to scale)
b = t(450, 26, "A01-F07  Improvised windlass tourniquet on a thigh (side view; NOT TO SCALE)", 15, "middle", True)
b += '<g transform="translate(0,50)">\n'
b += '<path d="M120 90 L640 70 L660 250 L110 250 Z" fill="#f4f4f4" stroke="#000" stroke-width="2"/>\n'
b += '<rect x="330" y="70" width="76" height="182" fill="#d0d0d0" stroke="#000" stroke-width="1.5"/>\n'
for i in range(0, 182, 12): b += f'<line x1="330" y1="{72+i}" x2="406" y2="{82+i}" stroke="#000" stroke-width="0.6"/>\n'
b += '<circle cx="250" cy="150" r="7" fill="#000"/>' + t(262, 140, "wound")
b += '<line x1="368" y1="40" x2="368" y2="68" stroke="#000"/>' 
b += '<rect x="360" y="12" width="16" height="24" fill="#fff" stroke="#000" stroke-width="1.5" transform="rotate(25 368 24)"/>\n'
b += '<line x1="300" y1="62" x2="430" y2="50" stroke="#000" stroke-width="5" stroke-linecap="round"/>\n'
b += t(450, 56, "(2) windlass rod, turned to tighten")
b += '<line x1="206" y1="150" x2="330" y2="150" stroke="#000" stroke-dasharray="5 3"/>'
b += t(100, 40, "(1) strap, 4 cm or wider", anchor="start")
b += '<line x1="200" y1="46" x2="340" y2="90" stroke="#000"/>\n'
b += '<line x1="206" y1="108" x2="330" y2="108" stroke="#000"/><line x1="206" y1="114" x2="206" y2="102" stroke="#000"/><line x1="330" y1="114" x2="330" y2="102" stroke="#000"/>\n'
b += t(268, 100, "5-8 cm", anchor="middle")
b += '<line x1="330" y1="262" x2="406" y2="262" stroke="#000"/><line x1="330" y1="256" x2="330" y2="268" stroke="#000"/><line x1="406" y1="256" x2="406" y2="268" stroke="#000"/>\n' + t(368, 282, "(3) strap width >= 3.8 cm", anchor="middle")
b += '<rect x="410" y="100" width="46" height="18" fill="#fff" stroke="#000" stroke-width="1.5"/>' + t(464, 114, "(4) clip or tape over rod end", 12)
b += t(660, 300, "(5) time card: T 14:20", anchor="end")
b += '<rect x="580" y="262" width="80" height="22" fill="#fff" stroke="#000"/>' + t(620, 278, "T 14:20", anchor="middle")
b += '</g>\n'
b += t(30, 380, "Steps: wrap strap 5-8 cm above wound, over thin clothing; pull the free end tight and fasten; put rod in the loop;", 12)
b += t(30, 398, "turn until bleeding stops and the pulse below is gone (1.5 turns of a 1.5 cm rod removes about 8 cm of slack, Table 4 of chapter);", 12)
b += t(30, 416, "lock the rod; write the time; do not cover; do not loosen. Never on a joint. Never rope, wire or string.", 12)
b += t(30, 442, "Surface pressure p = F/(w r): same strap tension, a 1 cm band gives 3.8 times the pressure of a 3.8 cm band (tissue damage).", 12)
b += t(30, 464, "Not specialist-reviewed. Draft. Dimensions are teaching figures, not tested.", 11)
w("A01-F07-improvised-windlass-tourniquet.svg", 900, 480, b, "A01-F07 Improvised windlass tourniquet")

# F08 rule of nines (front and back, stylised)
b = t(450, 26, "A01-F08  Adult burn size: rule of nines (percent of body surface; palm with fingers about 1 %)", 15, "middle", True)
def fig(cx, label, front):
    s = f'<circle cx="{cx}" cy="95" r="26" fill="#fff" stroke="#000" stroke-width="1.5"/>' + t(cx, 100, "4.5", anchor="middle", bold=True)
    s += f'<rect x="{cx-40}" y="125" width="80" height="120" fill="#fff" stroke="#000" stroke-width="1.5"/>' + t(cx, 190, "18", 18, "middle", True)
    s += f'<rect x="{cx-80}" y="125" width="34" height="110" fill="#e8e8e8" stroke="#000" stroke-width="1.5"/>' + t(cx-63, 185, "4.5", anchor="middle", bold=True)
    s += f'<rect x="{cx+46}" y="125" width="34" height="110" fill="#e8e8e8" stroke="#000" stroke-width="1.5"/>' + t(cx+63, 185, "4.5", anchor="middle", bold=True)
    s += f'<rect x="{cx-40}" y="250" width="38" height="150" fill="#d8d8d8" stroke="#000" stroke-width="1.5"/>' + t(cx-21, 330, "9", anchor="middle", bold=True)
    s += f'<rect x="{cx+2}" y="250" width="38" height="150" fill="#d8d8d8" stroke="#000" stroke-width="1.5"/>' + t(cx+21, 330, "9", anchor="middle", bold=True)
    s += t(cx, 425, label, 13, "middle", True)
    if front: s += t(cx+55, 262, "groin 1 (front)", 11, "start")
    return s
b += fig(220, "FRONT view = 50.5 %", True)
b += fig(680, "BACK view = 49.5 %", False)
b += t(450, 460, "Each view shows half of head, arms, legs (head 4.5, arm 4.5, leg 9). Totals: head 9 + both arms 18 + trunk front 18 + trunk back 18 + both legs 36 + groin 1 = 100 %.", 12, "middle")
b += t(450, 480, "Children: head is larger and legs smaller; count palms instead (1 palm = about 1 %). Count only blistered or deeper burns.", 12, "middle")
b += t(450, 500, "Not specialist-reviewed. Draft. Schematic proportions, not to scale. Each shaded block labelled with its percent.", 11, "middle")
w("A01-F08-rule-of-nines.svg", 900, 515, b, "A01-F08 Rule of nines")

# F09 time to blood loss vs rate (70 kg adult, EBV 4.9 L), log-log
ebv = 4900
W_, H_ = 900, 560; x0, y0, x1, y1 = 100, 60, 840, 460
rmin, rmax, tmin, tmax = 10, 2000, 0.5, 100
def X(r): return x0 + (math.log10(r) - math.log10(rmin)) / (math.log10(rmax) - math.log10(rmin)) * (x1 - x0)
def Y(m): return y1 - (math.log10(m) - math.log10(tmin)) / (math.log10(tmax) - math.log10(tmin)) * (y1 - y0)
b = t(450, 26, "A01-F09  Minutes to lose 30 % and 40 % of blood volume vs steady loss rate (70 kg adult, EBV 4.9 L; log axes)", 14, "middle", True)
b += f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="none" stroke="#000"/>\n'
for r in (10, 20, 50, 100, 200, 500, 1000, 2000):
    b += f'<line x1="{X(r):.1f}" y1="{y0}" x2="{X(r):.1f}" y2="{y1}" stroke="#bbb" stroke-width="0.6"/>' + t(X(r), y1 + 18, str(r), 12, "middle")
for m in (0.5, 1, 2, 5, 10, 20, 50, 100):
    b += f'<line x1="{x0}" y1="{Y(m):.1f}" x2="{x1}" y2="{Y(m):.1f}" stroke="#bbb" stroke-width="0.6"/>' + t(x0 - 8, Y(m) + 4, str(m), 12, "end")
b += t((x0 + x1) / 2, y1 + 42, "steady blood loss rate, mL per minute", 13, "middle") + f'<text x="28" y="{(y0+y1)/2}" font-size="13" transform="rotate(-90 28 {(y0+y1)/2})" text-anchor="middle">minutes until loss reaches the stated fraction</text>\n'
for frac, dash, lab in ((0.30, "", "30 % (1.47 L)"), (0.40, "7 4", "40 % (1.96 L)")):
    pts = " ".join(f"{X(r):.1f},{Y(frac*ebv/r):.1f}" for r in [10 * 10 ** (i / 20) for i in range(0, 46)] if tmin <= frac*ebv/r <= tmax)
    b += f'<polyline points="{pts}" fill="none" stroke="#000" stroke-width="2.2" stroke-dasharray="{dash}"/>\n'
b += '<line x1="520" y1="90" x2="570" y2="90" stroke="#000" stroke-width="2.2" stroke-dasharray="7 4"/>' + t(578, 94, "40 % of blood volume (1.96 L)", 12)
b += '<line x1="520" y1="112" x2="570" y2="112" stroke="#000" stroke-width="2.2"/>' + t(578, 116, "30 % of blood volume (1.47 L)", 12)
b += f'<circle cx="{X(500):.1f}" cy="{Y(0.4*ebv/500):.1f}" r="5" fill="#000"/>' + t(X(500)+12, Y(0.4*ebv/500)-10, "500 mL/min: 3.9 min (40 %)", 12)
b += f'<circle cx="{X(100):.1f}" cy="{Y(0.3*ebv/100):.1f}" r="5" fill="#fff" stroke="#000" stroke-width="2"/>' + t(X(100)-14, Y(0.3*ebv/100)+26, "100 mL/min: 14.7 min (30 %)", 12, "end")
b += t(450, 522, "Formula t = f x 70 kg x 70 mL/kg / rate. EBV 70 mL/kg and class bands are teaching values, unverified here. Not specialist-reviewed. Draft.", 11, "middle")
w("A01-F09-time-to-blood-loss.svg", W_, 540, b, "A01-F09 Time to blood loss")
print("figures written")
