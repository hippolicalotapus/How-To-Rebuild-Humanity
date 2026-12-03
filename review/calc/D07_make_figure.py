"""D07-F01: payload per 500 kg animal vs grade (log y). Run from repo root."""
import math,os
g=9.81;Fs=0.10*500*g;tare=150
def pay(c,x):
    t=math.atan(x/100);return max(Fs/(g*(c*math.cos(t)+math.sin(t)))-tare,1)
x0,x1,y0,y1=80,600,360,50
X=lambda x:x0+(x1-x0)*x/15
Y=lambda p:y0-(y0-y1)*(math.log10(p)-math.log10(10))/(math.log10(10000)-math.log10(10))
o=['<svg xmlns="http://www.w3.org/2000/svg" width="640" height="450" viewBox="0 0 640 450" font-family="sans-serif" font-size="12">','<rect width="100%" height="100%" fill="white"/>',
'<text x="320" y="22" text-anchor="middle" font-size="14" font-weight="bold">D07-F01  Payload one 500 kg animal can draw vs road grade</text>',
f'<rect x="{x0}" y="{y1}" width="{x1-x0}" height="{y0-y1}" fill="none" stroke="black"/>']
for x in range(0,16,3): o.append(f'<line x1="{X(x)}" y1="{y0}" x2="{X(x)}" y2="{y0+5}" stroke="black"/><text x="{X(x)}" y="{y0+20}" text-anchor="middle">{x}</text>')
for p in (10,30,100,300,1000,3000,10000): o.append(f'<line x1="{x0}" y1="{Y(p):.1f}" x2="{x1}" y2="{Y(p):.1f}" stroke="#bbb" stroke-dasharray="2,3"/><text x="{x0-8}" y="{Y(p)+4:.1f}" text-anchor="end">{p}</text>')
o.append('<text x="340" y="398" text-anchor="middle">Grade, % (rise per 100 m run)</text>')
o.append('<text transform="translate(22,205) rotate(-90)" text-anchor="middle">Payload, kg (log scale)</text>')
for n,(c,d,lab) in enumerate(((0.0065,"","rail  Crr 0.0065"),(0.02,"10,4","rolled gravel  0.02"),(0.05,"","unpaved road  0.05"),(0.08,"2,3","medium soil  0.08"))):
    pts=" ".join(f"{X(x/2):.1f},{Y(pay(c,x/2)):.1f}" for x in range(0,31))
    mk="stroke-width=\"2\"" if d=="" else "stroke-width=\"2\""
    o.append(f'<polyline points="{pts}" fill="none" stroke="black" {mk} stroke-dasharray="{d}"/>')
    o.append(f'<text x="{x1-8}" y="{Y(pay(c,15))-5:.1f}" text-anchor="end">{n+1}: {lab}</text>' if False else f'<text x="{X(15)-6:.1f}" y="{Y(pay(c,15))-4:.1f}" text-anchor="end">({n+1})</text>')
    o.append(f'<line x1="300" y1="{318+9+16*n-9}" x2="340" y2="{318+9+16*n-9}" stroke="black" stroke-width="2" stroke-dasharray="{d}"/><text x="348" y="{322+16*n}">({n+1}) {lab}</text>')
o.append('<text x="340" y="420" text-anchor="middle" font-size="10">Payload = Fs/(g(Crr cos t + sin t)) - 150 kg tare; Fs = 0.10 x 500 kg x 9.81 = 490.5 N sustained draft (A02 section 8.1).</text>')
o.append('<text x="340" y="434" text-anchor="middle" font-size="10">Crr: tyre-on-surface literature values (sect. 19), untested for wooden wheels. Computed, not measured.</text></svg>')
open("development/illustrations/D07/D07-F01-payload-vs-grade.svg","w").write("\n".join(o))
