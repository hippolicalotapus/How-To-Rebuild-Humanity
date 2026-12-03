"""Plots wood-reserve days vs outdoor temp (UA 250 W/K, Tin 18 C, 9 MJ/kg, reserve 1500 kg) to SVG. Axes fixed: x 0..-40 C, y 0..40 d."""
UA,Tin,E,R=250.0,18,9.0,1500
def days(T): return R/(UA*(Tin-T)*86400/1e6/E)
X0,X1,Y0,Y1=60,380,250,40
px=lambda T:X0+(-T)/40*(X1-X0); py=lambda d:Y0-d/40*(Y0-Y1)
pts=" ".join(f"{px(T):.1f},{py(days(T)):.1f}" for T in range(0,-41,2))
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 320" width="420" height="320" font-family="sans-serif" font-size="11">',
'<title>C13-F01 Days of wood reserve vs outdoor temperature</title><rect width="420" height="320" fill="#fff"/>',
f'<path d="M{X0} {Y0}H{X1}M{X0} {Y0}V{Y1}" stroke="#000" fill="none"/>']
for T in range(0,-41,10): s.append(f'<path d="M{px(T):.0f} {Y0}v4" stroke="#000"/><text x="{px(T):.0f}" y="{Y0+16}" text-anchor="middle">{T}</text>')
for d in range(0,41,10): s.append(f'<path d="M{X0-4} {py(d):.0f}h4" stroke="#000"/><path d="M{X0} {py(d):.0f}H{X1}" stroke="#000" stroke-opacity="0.2"/><text x="{X0-8}" y="{py(d)+4:.0f}" text-anchor="end">{d}</text>')
s.append(f'<polyline points="{pts}" fill="none" stroke="#000" stroke-width="2"/>')
for T in (-10,-30): s.append(f'<circle cx="{px(T):.1f}" cy="{py(days(T)):.1f}" r="3" fill="#000"/><text x="{px(T)+6:.0f}" y="{py(days(T))-6:.0f}">{days(T):.1f} d</text>')
s+= [f'<text x="{(X0+X1)/2:.0f}" y="285" text-anchor="middle">outdoor temperature (deg C), indoor 18 C</text>',
'<text x="10" y="28">days of reserve</text>',
'<text x="12" y="305">Fig C13-F01. 1500 kg wood, 9 MJ/kg delivered, house loss 250 W/K (ASSUMED). Not a measurement.</text></svg>']
open("development/illustrations/C13/C13-F01-wood-reserve-days-vs-cold.svg","w").write("\n".join(s))
