"""Draws C08-F02: wet-bulb temperature vs air temperature at fixed RH, with Vecellio 2022 mean critical values and 35 C line."""
import math,sys
sys.path.insert(0,'review/calc')
def stull(T,RH):
    return (T*math.atan(0.151977*(RH+8.313659)**0.5)+math.atan(T+RH)-math.atan(RH-1.676331)+0.00391838*RH**1.5*math.atan(0.023101*RH)-4.686035)
X0,Y0,W,H=70,420,620,360   # plot box: x 28..50 C, y 10..40 C wetbulb
def px(T): return X0+(T-28)/(50-28)*W
def py(w): return Y0-(w-10)/(40-10)*H
o=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 520" font-family="sans-serif" font-size="12">','<rect width="760" height="520" fill="#fff"/>',
'<text x="380" y="22" text-anchor="middle" font-size="15" font-weight="bold">C08-F02 Wet-bulb temperature from air temperature at fixed relative humidity (Stull 2011 fit)</text>']
for T in range(28,51,2):
    o.append(f'<line x1="{px(T)}" y1="{Y0}" x2="{px(T)}" y2="{Y0-H}" stroke="#bbb"/><text x="{px(T)}" y="{Y0+16}" text-anchor="middle">{T}</text>')
for w in range(10,41,5):
    o.append(f'<line x1="{X0}" y1="{py(w)}" x2="{X0+W}" y2="{py(w)}" stroke="#bbb"/><text x="{X0-8}" y="{py(w)+4}" text-anchor="end">{w}</text>')
o.append(f'<rect x="{X0}" y="{Y0-H}" width="{W}" height="{H}" fill="none" stroke="#000"/>')
o.append(f'<text x="{X0+W/2}" y="{Y0+38}" text-anchor="middle">Air (dry-bulb) temperature, degrees C</text>')
o.append(f'<text transform="translate(18,{Y0-H/2}) rotate(-90)" text-anchor="middle">Wet-bulb temperature, degrees C</text>')
dash={20:"2,4",40:"6,3",60:"10,3,2,3",80:"",}
for RH,d in dash.items():
    pts=" ".join(f"{px(T):.1f},{py(stull(T,RH)):.1f}" for T in [28+0.5*i for i in range(45)] if 10<=stull(T,RH)<=40)
    o.append(f'<polyline points="{pts}" fill="none" stroke="#000" stroke-width="2" stroke-dasharray="{d}"/>')
    Tl=max(T for T in [28+0.5*i for i in range(45)] if stull(T,RH)<=40)
    o.append(f'<text x="{px(Tl)-4:.0f}" y="{py(stull(Tl,RH))-6:.0f}" text-anchor="end" font-weight="bold">RH {RH}%</text>')
for w,lab in ((35,"35 C: theoretical limit often quoted (not reached by any subject, Vecellio 2022)"),(30.55,"30.6 C: mean critical wet-bulb, humid trials at 36-40 C air (Vecellio 2022)")):
    o.append(f'<line x1="{X0}" y1="{py(w)}" x2="{X0+W}" y2="{py(w)}" stroke="#000" stroke-width="1.5" stroke-dasharray="1,3"/><text x="{X0+6}" y="{py(w)-4}" font-size="11">{lab}</text>')
o.append('<text x="380" y="480" text-anchor="middle" font-size="11">Line styles: RH 20% fine dots, 40% dashes, 60% dash-dot, 80% solid. Read: find air temperature, go up to the RH line, read wet-bulb on the left.</text>')
o.append('<text x="380" y="498" text-anchor="middle" font-size="11">Stull fit stated valid RH 5-99%, air -20 to 50 C, error -1 to +0.65 C. Sea-level pressure. Scale: fixed axes as shown. Not a safety guarantee.</text>')
o.append('</svg>')
open('development/illustrations/C08/C08-F02-wet-bulb-vs-air-temperature.svg','w').write("\n".join(o))
