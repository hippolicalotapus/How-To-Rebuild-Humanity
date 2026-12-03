# Generates D03-F01 (lethal rate vs temperature, log axis). Run: python3 review/calc/D03_make_figure.py
import math
W,H=700,440; x0,x1,y0,y1=80,660,60,370
Tmin,Tmax=100,134; lmin,lmax=-3,2  # log10 L from 0.001 to 100
def X(t): return x0+(t-Tmin)/(Tmax-Tmin)*(x1-x0)
def Y(l): return y1-(l-lmin)/(lmax-lmin)*(y1-y0)
o=[]
o.append('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" font-family="sans-serif" font-size="12">'%(W,H,W,H))
o.append('<title>D03-F01 Lethal rate L versus steam temperature (z = 10 C, reference 121.1 C)</title>')
o.append('<rect width="%d" height="%d" fill="white"/>'%(W,H))
o.append('<text x="%d" y="28" font-size="15" font-weight="bold">D03-F01  Lethal rate L = 10^((T - 121.1)/10)  (z = 10 C)</text>'%x0)
for k in range(lmin,lmax+1):
    y=Y(k); o.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="black" stroke-width="0.4" stroke-dasharray="2,3"/>'%(x0,y,x1,y))
    lab=['0.001','0.01','0.1','1','10','100'][k-lmin]
    o.append('<text x="%d" y="%.1f" text-anchor="end">%s</text>'%(x0-6,y+4,lab))
for t in range(Tmin,Tmax+1,2):
    x=X(t); o.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="black" stroke-width="%s"/>'%(x,y1,x,y1+(6 if t%4==0 else 3),1))
    if t%4==0: o.append('<text x="%.1f" y="%d" text-anchor="middle">%d</text>'%(x,y1+20,t))
o.append('<rect x="%d" y="%d" width="%d" height="%d" fill="none" stroke="black"/>'%(x0,y0,x1-x0,y1-y0))
pts=' '.join('%.1f,%.1f'%(X(t),Y((t-121.1)/10)) for t in [Tmin+i*0.5 for i in range(int((Tmax-Tmin)*2)+1)])
o.append('<polyline points="%s" fill="none" stroke="black" stroke-width="2.2"/>'%pts)
marks=[(100,'A  100 C open pot, L = 0.0078'),(115,'B  115 C'),(121.1,'C  121.1 C, L = 1 (reference)'),(132,'D  132 C, L = 12.3'),]
for t,lab in marks:
    x,y=X(t),Y((t-121.1)/10)
    o.append('<circle cx="%.1f" cy="%.1f" r="4" fill="white" stroke="black" stroke-width="1.5"/>'%(x,y))
o.append('<text x="%.1f" y="%.1f">A: 100 C, L = 0.0078</text>'%(X(100)+10,Y(-2.11)+22))
o.append('<text x="%.1f" y="%.1f" text-anchor="end">B: 115 C, L = 0.245</text>'%(X(115)-10,Y(-0.61)-8))
o.append('<text x="%.1f" y="%.1f" text-anchor="end">C: 121.1 C, L = 1 (reference)</text>'%(X(121.1)-10,Y(0)-8))
o.append('<text x="%.1f" y="%.1f" text-anchor="end">D: 132 C, L = 12.3</text>'%(X(132)-8,Y(1.09)-4))
o.append('<text x="%d" y="%d" text-anchor="middle">Steam temperature T at the coldest point, degrees C</text>'%((x0+x1)//2,y1+44))
o.append('<text transform="translate(22,%d) rotate(-90)" text-anchor="middle">Lethal rate L (minutes at 121.1 C per minute)</text>'%((y0+y1)//2))
o.append('<text x="%d" y="%d" font-size="11">Reading: one minute at T counts as L minutes at 121.1 C. F0 = sum of L x minutes. Moist heat only.</text>'%(x0,y1+66))
o.append('<text x="%d" y="%d" font-size="11">Axes fixed: T 100-134 C; L logarithmic 0.001-100. Author calculation, D03_sterilization_calc.py.</text>'%(x0,y1+82))
o.append('</svg>')
open('development/illustrations/D03/D03-F01-lethal-rate-vs-steam-temperature.svg','w').write('\n'.join(o))
