"""B09-F02 foehn profile, monochrome SVG. Values from B09_weather_calc.py. Run: python3 review/calc/B09_make_figure2.py"""
# x: horizontal not to scale; y: altitude 0..3500 m mapped to px
W,H=900,480; X0,Y0=70,410; ys=lambda h: Y0-h*0.1   # 0.1 px per m -> 3000 m=300 px
def P(x,h): return f"{x},{ys(h):.0f}"
mt=f"M70,{ys(1000):.0f} L250,{ys(1000):.0f} L480,{ys(3000):.0f} L700,{ys(1000):.0f} L850,{ys(1000):.0f} L850,{Y0} L70,{Y0} Z"
s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Arial,Helvetica,sans-serif" font-size="13">',
'<rect width="100%" height="100%" fill="#fff"/>',
'<text x="70" y="22" font-size="16" font-weight="bold">B09-F02 Foehn: air crossing a ridge ends warmer (worked example, Ch2 s7.2)</text>',
'<text x="70" y="40">Not to scale horizontally. Vertical: 10 m of height = 1 px. Temperatures in degrees C. Assumed moist lapse 5 K/km.</text>']
# axis
s.append(f'<line x1="{X0}" y1="{Y0}" x2="{X0}" y2="{ys(3500)}" stroke="#000"/>')
for h in range(0,3501,500):
    s.append(f'<line x1="{X0-5}" y1="{ys(h):.0f}" x2="{X0}" y2="{ys(h):.0f}" stroke="#000"/><text x="{X0-8}" y="{ys(h)+4:.0f}" text-anchor="end">{h}</text>')
s.append(f'<text x="14" y="{ys(1750):.0f}" transform="rotate(-90 14 {ys(1750):.0f})" text-anchor="middle">Altitude (m)</text>')
s.append(f'<path d="{mt}" fill="#ddd" stroke="#000" stroke-width="2"/>')

# air path offset above slope by 12 px; windward slope from (250,1000) to (480,3000)
def wx(h): return 250+(h-1000)/2000*230
def lx(h): return 700-(h-1000)/2000*220
path=f'M90,{ys(1000)-12:.0f} L{wx(1000)-12:.0f},{ys(1000)-12:.0f} L{wx(2250)-14:.0f},{ys(2250)-4:.0f} L{480-8},{ys(3000)-14:.0f} L{lx(1000)+6:.0f},{ys(1000)-12:.0f} L760,{ys(1000)-12:.0f}'
s.append(f'<ellipse cx="{wx(2625)-20:.0f}" cy="{ys(2650):.0f}" rx="85" ry="38" fill="#fff" stroke="#000" stroke-dasharray="6 4"/>')
s.append(f'<text x="{wx(2625)-20:.0f}" y="{ys(2650)+4:.0f}" text-anchor="middle">cloud, rain</text>')
s.append(f'<path d="{path}" fill="none" stroke="#000" stroke-width="2.5" marker-end="url(#a)"/>')
s.append('<defs><marker id="a" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z"/></marker></defs>')
def lab(x,h,t,anchor="start"): s.append(f'<text x="{x}" y="{ys(h)+4:.0f}" text-anchor="{anchor}">{t}</text>')
lab(80,1250,"1. Valley 1000 m")
lab(80,1000+420,"T 20, dew point 10")
lab(wx(1700)-30,1700,"2. Rising: cools 9.8 K/km","end")
lab(wx(2250)-120,2250-1,"","end")
lab(110,2250,"3. Cloud base 2250 m: T 7.75")
lab(500,3350,"4. Crest 3000 m: T 4.0")
lab(lx(2000)+20,2000,"5. Sinking: warms 9.8 K/km")
lab(lx(1000)+40,1750,"6. Lee 1000 m:")
lab(lx(1000)+40,1550,"T 23.6 (+3.6 K)")
s.append(f'<text x="70" y="{Y0+22}">Cloud base = 125 m x (T - dew point) = 125 x 10 = 1250 m above start. </text>')
s.append(f'<text x="70" y="{Y0+58}">Lee range if moist lapse is 4 to 9 K/km: 24.4 to 20.6 C.</text>')
s.append(f'<text x="70" y="{Y0+40}">Assumes condensed water leaves as precipitation. Source of rules: s2, s19. Computed: review/calc/B09_weather_calc.py.</text>')
s.append('</svg>')
import os; os.makedirs("development/illustrations/B09",exist_ok=True)
open("development/illustrations/B09/B09-F02-foehn-profile.svg","w").write("\n".join(s))
