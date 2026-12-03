"""A09-F07 settling velocity vs grain size, F08 sluice threshold grain size vs flow depth, F09 sluice side view.
Same formulas as a09_ore_prep_calc.py sections 3-4. Usage: script F07.svg F08.svg F09.svg"""
import sys, math
g=9.81; rw=999.0; nu=1.14e-6
def w(D,rs):
    R=(rs-rw)/rw; return R*g*D*D/(18*nu+math.sqrt(0.75*0.4*R*g*D**3))
H='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 420" font-family="sans-serif" font-size="12" stroke="#000" fill="none" stroke-width="1.5">'
T=lambda x,y,t,a='': f'<text x="{x}" y="{y}" fill="#000" stroke="none" {a}>{t}</text>'
# F07 log-log
x0,y0,W,Hh=80,330,500,260
def lx(D): return x0+(math.log10(D)-math.log10(0.05))/(math.log10(10)-math.log10(0.05))*W
def ly(v): return y0-(math.log10(v)-math.log10(0.001))/(math.log10(5)-math.log10(0.001))*Hh
s=[H,'<title>A09-F07 Settling velocity in water at 15 C against grain diameter for quartz, hematite and gold (Ferguson-Church form, recalled, unverified)</title>',f'<rect x="{x0}" y="{y0-Hh}" width="{W}" height="{Hh}"/>']
for D in (0.1,1,10): s.append(f'<line x1="{lx(D)}" y1="{y0-Hh}" x2="{lx(D)}" y2="{y0}" stroke-width="0.5" stroke-dasharray="3 4"/>'+T(lx(D)-10,y0+16,f'{D:g} mm'))
for v in (0.001,0.01,0.1,1): s.append(f'<line x1="{x0}" y1="{ly(v)}" x2="{x0+W}" y2="{ly(v)}" stroke-width="0.5" stroke-dasharray="3 4"/>'+T(x0-52,ly(v)+4,f'{v:g} m/s'))
Ds=[0.05*10**(i*math.log10(200)/60) for i in range(61)]
for nm,rs,dash,ly0 in (('quartz 2.65',2650,'2 4',0),('hematite 5.26',5260,'8 4',0),('gold 19.3',19300,'',0)):
    pts=' '.join(f'{lx(D):.1f},{ly(w(D/1000,rs)):.1f}' for D in Ds if ly(w(D/1000,rs))>y0-Hh)
    d=f' stroke-dasharray="{dash}"' if dash else ''
    s.append(f'<polyline points="{pts}"{d} stroke-width="2.5"/>')
s+= [T(lx(2.2),ly(w(2.2e-3,2650))+24,'quartz (dotted)'),T(lx(0.25),ly(w(0.25e-3,5260))+34,'hematite (dashed)'),T(lx(0.11),ly(w(1.1e-4,19300))-14,'gold (solid)')]
s+= [T(x0+150,y0+40,'grain diameter, mm (log scale)'),T(10,y0-Hh-10,'settling velocity, m/s (log scale)'),
 T(20,400,'Spheres, clean water, 15 C. Values from review/calc/a09_ore_prep_calc.py section 3. Not a measured curve.')]
s.append('</svg>'); open(sys.argv[1],'w').write('\n'.join(s))
# F08
x0,y0,W,Hh=80,330,500,260
b=0.35; sl=1/12
def tau(h): R=b*h/(b+2*h); return rw*g*R*sl
def dc(h,rs): return tau(h)/(0.05*g*(rs-rw))*1000
def px(hc): return x0+hc/6*W
def py(d): return y0-d/45*Hh
s=[H,'<title>A09-F08 Sluice 0.35 m wide at 1 in 12: grain size that the flow can just move (Shields 0.05, recalled) against water depth, quartz and magnetite</title>',f'<rect x="{x0}" y="{y0-Hh}" width="{W}" height="{Hh}"/>']
for hc in range(0,7): s.append(T(px(hc)-4,y0+16,str(hc)))
for d in range(0,46,10): s.append(f'<line x1="{x0}" y1="{py(d)}" x2="{x0+W}" y2="{py(d)}" stroke-width="0.5" stroke-dasharray="3 4"/>'+T(x0-30,py(d)+4,str(d)))
for nm,rs,dash in (('quartz',2650,'6 4'),('magnetite',5170,'')):
    pts=' '.join(f'{px(h):.1f},{py(dc(h/100,rs)):.1f}' for h in [0.5+0.25*i for i in range(23)])
    d=f' stroke-dasharray="{dash}"' if dash else ''
    s.append(f'<polyline points="{pts}"{d} stroke-width="2.5"/>')
s+= [T(px(0.4),py(40),'dashed: quartz grains below the line move'),T(px(2.2),py(4),'solid: magnetite grains below the line move'),
 T(x0+130,y0+40,'water depth over the bed, cm'),T(10,y0-Hh-10,'largest grain moved, mm'),
 T(20,400,'Smooth bed, threshold model only; cleats and riffles trap grains and are NOT modelled. Script section 4.')]
s.append('</svg>'); open(sys.argv[2],'w').write('\n'.join(s))
# F09 side view
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 380" font-family="sans-serif" font-size="12" stroke="#000" fill="none" stroke-width="2">',
'<title>A09-F09 Sluice box side view: 4 m long, 1 in 12 slope, cleats, settling pits (sketch, not to scale)</title>']
# box from (60,120) high end to (500,120+ (440/12)=36.7) -> slope drawn exaggerated 1 in 12 true: 440 px/12=36.7
x1,y1,x2=60,110,500; y2=y1+(x2-x1)/12
s.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke-width="4"/>')
s.append(f'<line x1="{x1}" y1="{y1-45}" x2="{x2}" y2="{y2-45}"/>')
for i in range(1,11):
    xx=x1+i*40; yy=y1+(xx-x1)/12
    s.append(f'<line x1="{xx}" y1="{yy}" x2="{xx}" y2="{yy-14}" stroke-width="3"/>')
s.append(f'<path d="M {x1} {y1-12} L {x1-30} {y1-20} L {x1-30} {y1-60} L {x1} {y1-45} Z" fill="#ddd"/>')
s+= [T(x1-45,y1-70,'head box, water in'),T(x1+10,y1-52,'water flow 2 to 3 cm deep, left to right'),
 T(x1+10,y1+50,'cleats 3 to 4 cm high, every 40 cm'),
 f'<line x1="{x1}" y1="{y1+90}" x2="{x2}" y2="{y1+90}" stroke-width="1"/>',T(x1+170,y1+108,'box length 4.0 m (drawn short), width 0.35 m'),
 f'<line x1="{x2+25}" y1="{y1}" x2="{x2+25}" y2="{y2}" stroke-width="1"/>',T(x2+30,y1+20,'fall 0.33 m'),
 f'<rect x="{x2+10}" y="{y2+10}" width="90" height="50" fill="#ddd"/><rect x="{x2+110}" y="{y2+30}" width="90" height="50" fill="#ddd"/>',
 T(x2+14,y2+44,'pit 1'),T(x2+114,y2+64,'pit 2'),T(x2+10,y2+92,'settle, reuse water'),
 T(20,350,'Slope 1 in 12 over 4.0 m is a fall of 0.33 m. Never put tailings or pit overflow near a creek or well.')]
s.append('</svg>'); open(sys.argv[3],'w').write('\n'.join(s))
