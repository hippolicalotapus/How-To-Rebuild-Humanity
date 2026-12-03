"""Draws A07-F04 (slide rule layout and abacus) with tick positions computed from log10. Run: python3 review/calc/A07_calc_tools_make_figure.py"""
from math import log10
out = "development/illustrations/A07/A07-F04-slide-rule-and-abacus.svg"
W, H = 860, 560
x0, L = 50, 600           # 600 px stands for 25 cm  -> 24 px per cm
px = lambda n, off=0: x0 + off + L*log10(n)
s = []
a = s.append
a('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="serif" font-size="13">' % (W, H, W, H))
a('<title>A07-F04 Slide rule scales C and D set for 2 x 3 = 6, and a ten-bead abacus showing 734 (not to scale)</title>')
a('<rect x="0" y="0" width="%d" height="%d" fill="#fff" stroke="#000"/>' % (W, H))
a('<text x="450" y="22" text-anchor="middle" font-size="16" font-weight="bold">Figure A07-F04. Slide rule (25 cm) and counting frame (NOT TO SCALE)</text>')
a('<text x="16" y="46" font-weight="bold">Panel 1. Body (D) and slide (C), set to multiply 2 x 3</text>')
def scale(y, label, off=0, up=True):
    a('<rect x="%.1f" y="%d" width="%.1f" height="44" fill="none" stroke="#000" stroke-width="1.5"/>' % (x0+off, y, L))
    # ticks at 1.0..9.9 step 0.1 (1-2 step 0.01 coarse not drawn), numbers at integers
    for k in range(100, 1001, 5):
        n = k/100
        x = px(n, off)
        major = k % 100 == 0
        mid = (k % 50 == 0) and not major
        h = 22 if major else (15 if mid else (9 if k % 10 == 0 else 5))
        if n < 2 and k % 10 and k % 5 == 0 and k%10!=0: h = 5
        a('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="#000"/>' % (x, y, x, y+h))
        if major:
            a('<text x="%.1f" y="%d" text-anchor="middle">%d</text>' % (x, y+38, n if n < 10 else 10))
    a('<text x="%.1f" y="%d" font-weight="bold">%s</text>' % (x0-30, y+28, label))
# D fixed, C slid so that C's left 1 sits over D's 2
scale(70, "C", off=L*log10(2), up=True)
scale(130, "D", off=0)
# guide lines
for n, off, lab in ((2, 0, "2 on D"),):
    pass
x2 = px(2); x3c = px(3, L*log10(2)); x6 = px(6)
a('<line x1="%.1f" y1="64" x2="%.1f" y2="180" stroke="#000" stroke-dasharray="5,3"/>' % (x2, x2))
a('<line x1="%.1f" y1="64" x2="%.1f" y2="180" stroke="#000" stroke-dasharray="5,3"/>' % (x3c, x3c))
a('<text x="%.1f" y="196" text-anchor="middle">C index "1" over D "2"</text>' % x2)
a('<text x="%.1f" y="214" text-anchor="middle">C "3" lies over D "6": answer 6</text>' % x3c)
a('<text x="%.1f" y="60">slide has moved right by 7.53 cm (= 25 x log 2)</text>' % (x2+2))
a('<text x="16" y="236">Distance of n from the left end of D = 25 cm x log10(n): 2 at 7.53; 3 at 11.93; 6 at 19.45 cm (7.53 + 11.93 = 19.46, rounded).</text>')
a('<text x="16" y="252">When the slide runs off the end of D (4 x 5), put the RIGHT-hand 10 of C over 4 and read 2 on D opposite 5: answer 20.</text>')
a('<text x="16" y="268">Reading error of +-0.25 mm is 0.23 % per reading (script T5); the digits only, the decimal point comes from estimation.</text>')
# Panel 2 abacus
a('<text x="16" y="306" font-weight="bold">Panel 2. Ten-bead abacus, 478 + 256 = 734 (rods 1 = hundreds, 2 = tens, 3 = ones)</text>')
fx, fy, fw, fh = 60, 322, 340, 200
a('<rect x="%d" y="%d" width="%d" height="%d" fill="none" stroke="#000" stroke-width="2"/>' % (fx, fy, fw, fh))
rods = [(1, 7), (2, 3), (3, 4)]     # final digits 7,3,4 : beads slid to the right = value
for i, (r, v) in enumerate(rods):
    x = fx + 60 + i*110
    y = fy+10
    a('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#000" stroke-width="2"/>' % (fx+10, fy+30+i*60, fx+fw-10, fy+30+i*60))
for i, v in enumerate((7, 3, 4)):
    yy = fy + 30 + i*60
    for b in range(10):
        # beads that count are slid to the right
        cx = (fx+fw-22-b*20) if b < v else (fx+22+(b-v)*20)
        a('<circle cx="%d" cy="%d" r="8" fill="%s" stroke="#000"/>' % (cx, yy, "#000" if b < v else "#fff"))
    a('<text x="%d" y="%d">rod %d = %d</text>' % (fx+14, yy-14, i+1, v))
a('<text x="%d" y="%d">Black beads = counted (slid right).</text>' % (fx, fy+fh+16))
a('<text x="450" y="340" font-weight="bold">Carries (script T8):</text>')
a('<text x="450" y="358">ones 8 + 6 = 14: clear rod, set 4, carry 1</text>')
a('<text x="450" y="376">tens 7 + 5 + 1 = 13: clear, set 3, carry 1</text>')
a('<text x="450" y="394">hundreds 4 + 2 + 1 = 7. Read 734.</text>')
a('<text x="450" y="420" font-weight="bold">Check:</text>')
a('<text x="450" y="438">nines: 478 -> 1, 256 -> 4; 1 + 4 = 5;</text>')
a('<text x="450" y="456">734 -> 7 + 3 + 4 = 14 -> 5. Passes.</text>')
a('<text x="450" y="474">Frame: 13 rods x 10 beads = 130 beads;</text>')
a('<text x="450" y="492">12 rods give a product of two 6-digit numbers.</text>')
a('</svg>')
open(out, "w").write("\n".join(s))
print("wrote", out)
