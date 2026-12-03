#!/usr/bin/env python3
"""Writes A03 fig3 (jet range test card) and fig4 (gauge reading vs altitude). Monochrome SVG."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
G=9.81; RHO=1000; PSI=6.894757
out="development/illustrations/A03"
def x_for(psi,h): return math.sqrt(4*h*psi*PSI*1000/(RHO*G))
# Fig 3: side view, nozzle at h=1.0 m, floor marks at 8 psi and 15 psi range, 1 m = 90 px
S=90; x0=100; yf=300; h=1.0
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 450" font-family="Arial, sans-serif" font-size="13">',
'<rect width="760" height="450" fill="#fff"/>',
'<text x="20" y="26" font-size="17" font-weight="bold">A03 Fig 3. Jet range test for a wound irrigator (nozzle 1.0 m above floor)</text>',
f'<line x1="20" y1="{yf}" x2="740" y2="{yf}" stroke="#000" stroke-width="2"/>',
f'<rect x="{x0-30}" y="{yf-h*S}" width="30" height="{h*S}" fill="none" stroke="#000"/>',
f'<text x="{x0-60}" y="{yf-h*S-8}">table / stool</text>',
f'<line x1="{x0+20}" y1="{yf-h*S}" x2="{x0+20}" y2="{yf}" stroke="#000" stroke-dasharray="4 3"/>',
f'<text x="{x0+26}" y="{yf-h*S/2}">h = 1.00 m</text>']
for psi in (4,8,15):
    x=x_for(psi,h); px=x0+x*S
    svg.append(f'<line x1="{px:.1f}" y1="{yf-8}" x2="{px:.1f}" y2="{yf+14}" stroke="#000" stroke-width="2"/>')
    svg.append(f'<text x="{px-34:.1f}" y="{yf+32}">{psi} psi: {x:.2f} m</text>')
# trajectory for 8 psi
v=math.sqrt(2*8*PSI*1000/RHO); pts=[]
for i in range(0,61):
    t=i/60*math.sqrt(2*h/G); pts.append(f"{x0+v*t*S:.1f},{yf-h*S+0.5*G*t*t*S:.1f}")
svg.append('<polyline fill="none" stroke="#000" stroke-width="2" points="'+" ".join(pts)+'"/>')
svg+= [f'<text x="20" y="{yf+62}">Minimum acceptable: jet lands at or beyond the 8 psi mark. Beyond the 15 psi mark: too hard; ease off.</text>',
f'<text x="20" y="{yf+82}">Formula: P = rho g x^2 / (4 h); x = horizontal distance, h = nozzle height. P in kPa / 6.895 = psi.</text>',
f'<text x="20" y="{yf+102}">Model estimate, not physically tested. See chapter section 9. Not specialist-reviewed.</text>',
'<text x="20" y="436" font-size="11">Print scale: 1 m = 90 px on this drawing; mark distances on the floor with a tape measure, not from this sheet.</text></svg>']
open(f"{out}/A03-fig3-irrigator-range-test.svg","w").write("\n".join(svg))
# Fig 4: gauge reading vs altitude (computed with the calc module's functions)
import importlib.util,io,contextlib
spec=importlib.util.spec_from_file_location("c",os.path.join(os.path.dirname(os.path.abspath(__file__)),"A03_wound_steriliser_calc.py"))
c=importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(c)
need=c.psat_kpa(121.0)
X0,Y0,W,H=70,60,620,300
def px(h): return X0+h/1500*W
def py(psi): return Y0+H-(psi-14.5)/(18.0-14.5)*H
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 500" font-family="Arial, sans-serif" font-size="13">',
'<rect width="760" height="500" fill="#fff"/>',
'<text x="20" y="26" font-size="17" font-weight="bold">A03 Fig 4. Dial-gauge reading needed for 121 C steam, by elevation</text>',
f'<rect x="{X0}" y="{Y0}" width="{W}" height="{H}" fill="none" stroke="#000"/>']
for psi in (15,16,17,18):
    s.append(f'<line x1="{X0}" y1="{py(psi):.1f}" x2="{X0+W}" y2="{py(psi):.1f}" stroke="#999" stroke-dasharray="3 3"/><text x="{X0-34}" y="{py(psi)+4:.1f}">{psi}</text>')
for h in (0,250,500,750,1000,1250,1500):
    s.append(f'<line x1="{px(h):.1f}" y1="{Y0+H}" x2="{px(h):.1f}" y2="{Y0+H+6}" stroke="#000"/><text x="{px(h)-14:.1f}" y="{Y0+H+22}">{h}</text>')
pts=[f"{px(h):.1f},{py((need-c.patm(h))/c.PSI):.1f}" for h in range(0,1501,50)]
s.append('<polyline fill="none" stroke="#000" stroke-width="2.5" points="'+" ".join(pts)+'"/>')
for n,h in (("Edmonton 668",668),("Red Deer 905",905),("Calgary 1045",1045)):
    g=(need-c.patm(h))/c.PSI
    s.append(f'<circle cx="{px(h):.1f}" cy="{py(g):.1f}" r="4" fill="#000"/><text x="{px(h)-30:.1f}" y="{py(g)+22:.1f}">{n} m: {g:.1f} psi</text>')
s+=[f'<text x="{X0+W/2-90}" y="{Y0+H+44}">Elevation above sea level (m)</text>',
'<text x="12" y="52">Gauge (psi)</text>',
'<text x="20" y="440">Reading = Psat(121 C) - local air pressure. A dial gauge reads above local air pressure.</text>',
'<text x="20" y="458">A weighted regulator does NOT compensate for altitude (chapter section 8): lengthen the hold time.</text>',
'<text x="20" y="480" font-size="11">Calculation-checked, standard atmosphere; weather moves air pressure a few kPa. Not specialist-reviewed.</text></svg>']
open(f"{out}/A03-fig4-gauge-vs-altitude.svg","w").write("\n".join(s))
