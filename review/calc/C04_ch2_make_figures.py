"""Draws C04-F02 (HF absorption vs frequency) and C04-F03 (gnomon). Run: python3 review/calc/C04_ch2_make_figures.py"""
import math
OUT='development/illustrations/C04/'
# F02
W,H=720,420; px0,px1,py0,py1=80,680,350,60   # plot box; y up
fmin,fmax,amax=3,30,20
def X(f): return px0+(f-fmin)/(fmax-fmin)*(px1-px0)
def Y(a): return py0+(a/amax)*(py1-py0)
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="sans-serif" font-size="11">',
'<title>C04-F02 HF absorption versus frequency for three flare sizes, vertical path, sub-solar point</title>',
f'<rect width="{W}" height="{H}" fill="white"/>',
'<text x="360" y="22" text-anchor="middle" font-size="14" font-weight="bold">C04-F02 HF absorption A(f) = (HAF/f)^1.5, dB</text>',
'<text x="360" y="40" text-anchor="middle" font-size="10">Vertical path at the sub-solar point; HAF = frequency at which absorption is 1 dB (NOAA D-RAP). Not to scale as a drawing; curve points computed.</text>']
for a in range(0,21,5):
    o.append(f'<line x1="{px0}" y1="{Y(a):.1f}" x2="{px1}" y2="{Y(a):.1f}" stroke="black" stroke-width="{1.5 if a==0 else 0.3}"/><text x="{px0-8}" y="{Y(a)+4:.1f}" text-anchor="end">{a}</text>')
for f in (3,5,10,15,20,25,30):
    o.append(f'<line x1="{X(f):.1f}" y1="{py0}" x2="{X(f):.1f}" y2="{py1}" stroke="black" stroke-width="0.3"/><text x="{X(f):.1f}" y="{py0+16}" text-anchor="middle">{f}</text>')
o.append(f'<line x1="{px0}" y1="{py0}" x2="{px0}" y2="{py1}" stroke="black" stroke-width="1.5"/>')
o.append(f'<text x="{(px0+px1)/2}" y="{py0+34}" text-anchor="middle">Frequency, MHz</text>')
o.append(f'<text x="22" y="{(py0+py1)/2}" text-anchor="middle" transform="rotate(-90 22 {(py0+py1)/2})">Absorption, dB</text>')
styles=[('M1 (HAF 15 MHz)',15,'1'),('X1 (HAF 25 MHz)',25,'6,3'),('X5 (HAF 30 MHz)',30,'2,2')]
for i,(lab,haf,dash) in enumerate(styles):
    pts=[]
    f=fmin
    while f<=fmax+1e-9:
        a=(haf/f)**1.5
        if a<=amax: pts.append(f'{X(f):.1f},{Y(a):.1f}')
        f+=0.25
    da='' if dash=='1' else f' stroke-dasharray="{dash}"'
    o.append(f'<polyline fill="none" stroke="black" stroke-width="2"{da} points="{" ".join(pts)}"/>')
    o.append(f'<line x1="{px1-170}" y1="{80+i*16}" x2="{px1-140}" y2="{80+i*16}" stroke="black" stroke-width="2"{da}/><text x="{px1-134}" y="{84+i*16}">{lab}</text>')
o.append(f'<text x="{px0}" y="{H-34}" font-size="10">Read: at 10 MHz an X1 flare costs about 3.9 dB; at 5 MHz about 11.2 dB. Curves above 20 dB leave the plot.</text>')
o.append(f'<text x="{px0}" y="{H-20}" font-size="10">Source: NOAA SWPC D-RAP documentation (read 2026-12-04); script review/calc/C04_ch2_calc.py T3.</text>')
o.append('</svg>')
open(OUT+'C04-F02-hf-absorption-vs-frequency.svg','w').write('\n'.join(o))
# F03 gnomon
W,H=720,380
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="sans-serif" font-size="11">',
'<title>C04-F03 Gnomon (vertical stick) for noon sun altitude and latitude</title>',
f'<rect width="{W}" height="{H}" fill="white"/>',
'<text x="360" y="22" text-anchor="middle" font-size="14" font-weight="bold">C04-F03 Gnomon: noon sun altitude gives latitude</text>',
'<text x="360" y="40" text-anchor="middle" font-size="10">Example altitude 14.2 degrees (Edmonton, 3 December). H = 1.000 m; s = 3.94 m. </text>','<text x="360" y="54" text-anchor="middle" font-size="10">Drawn at 1 m = 110 px.</text>']
gx,gy=200,300; s=3.94*110; Hh=110
o+= [f'<line x1="40" y1="{gy}" x2="700" y2="{gy}" stroke="black" stroke-width="2"/><text x="44" y="{gy+16}">(1) level ground (check with water or plumb square)</text>',
f'<line x1="{gx}" y1="{gy}" x2="{gx}" y2="{gy-Hh}" stroke="black" stroke-width="5"/><text x="{gx-10}" y="{gy-Hh/2}" text-anchor="end">(2) H = 1.000 m, plumb</text>',
f'<line x1="{gx}" y1="{gy-Hh}" x2="{gx+s:.0f}" y2="{gy}" stroke="black" stroke-width="1.5" stroke-dasharray="7,4"/><text x="{gx+s/2+10:.0f}" y="{gy-Hh/2-10:.0f}">(3) sun ray over stick tip</text>',
f'<line x1="{gx}" y1="{gy+30}" x2="{gx+s:.0f}" y2="{gy+30}" stroke="black"/><line x1="{gx}" y1="{gy+24}" x2="{gx}" y2="{gy+36}" stroke="black"/><line x1="{gx+s:.0f}" y1="{gy+24}" x2="{gx+s:.0f}" y2="{gy+36}" stroke="black"/>',
f'<text x="{gx+s/2:.0f}" y="{gy+46}" text-anchor="middle">(4) shadow s = 3.94 m, measured to the tip of the shadow</text>',
f'<path d="M {gx+s-70:.0f} {gy} A 70 70 0 0 1 {gx+s-70*math.cos(math.atan(Hh/s)):.0f} {gy-70*math.sin(math.atan(Hh/s)):.0f}" fill="none" stroke="black"/>',
f'<text x="{gx+s-120:.0f}" y="{gy-12}" text-anchor="end">(5) altitude a = atan(H/s) = 14.2 deg</text>',
'<text x="40" y="90" font-size="12">Latitude = 90 - a + declination (declination from Table 4 of the chapter, south of equator negative).</text>',
'<text x="40" y="108" font-size="12">Check: 90 - 14.2 + (-22.0) = 53.8 N (true value for the example site 53.55 N).</text>',
'<text x="40" y="126" font-size="12">Take the shortest shadow of the day; mark the tip every 5 minutes and bisect equal-length marks for noon.</text>',
f'<text x="40" y="{H-12}" font-size="10">Source: standard sun geometry; arithmetic in review/calc/C04_ch2_calc.py T10. Never look at the Sun; read the shadow only.</text>','</svg>']
open(OUT+'C04-F03-gnomon-noon-altitude.svg','w').write('\n'.join(o))
