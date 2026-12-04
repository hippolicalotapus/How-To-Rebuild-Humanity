"""A09-F16 max draft vs roll diameter, A09-F17 three-plate vs two-plate scraping model, A09-F18 soak time vs cube size,
A09-F19 tilt-hammer strokes/min and blow energy vs lift. Same formulas as a09_ch2c_forming_precision_calc.py;
F17 reads a09_ch2c_sim_history.csv written by that script.
Usage: python3 a09_ch2c_make_figures.py F16.svg F17.svg F18.svg F19.svg"""
import sys, math, csv
g=9.81
def head(W,H,title):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="sans-serif" font-size="12" fill="none" stroke="#000" stroke-width="1.5">',f'<title>{title}</title>','<rect x="0" y="0" width="%d" height="%d" fill="#fff" stroke="none"/>'%(W,H)]
def T(x,y,s,anchor='start',extra=''):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="#000" stroke="none" text-anchor="{anchor}" {extra}>{s}</text>'
def frame(o,x0,y0,w,h): o.append(f'<rect x="{x0}" y="{y0-h}" width="{w}" height="{h}"/>')
def save(o,p):
    o.append('</svg>'); open(p,'w').write('\n'.join(o))
dash={0:'',1:'stroke-dasharray="8 4"',2:'stroke-dasharray="2 3"',3:'stroke-dasharray="10 3 2 3"'}
# ---- F16
W,H=680,470; x0,y0,w,h=80,390,540,300
o=head(W,H,'A09-F16 Hot rolling: largest draft per pass (angle-of-bite limit) against roll diameter for three friction coefficients')
frame(o,x0,y0,w,h)
Dmin,Dmax,Ymax=100,300,12.0
X=lambda d:x0+(d-Dmin)/(Dmax-Dmin)*w; Y=lambda v:y0-v/Ymax*h
for d in range(100,301,50): o.append(f'<line x1="{X(d)}" y1="{y0}" x2="{X(d)}" y2="{y0+6}"/>'+T(X(d),y0+20,d,'middle'))
for v in range(0,13,2): o.append(f'<line x1="{x0-6}" y1="{Y(v)}" x2="{x0}" y2="{Y(v)}"/>'+T(x0-10,Y(v)+4,v,'end'))
for k,mu in enumerate((0.2,0.3,0.4)):
    pts=' '.join(f'{X(d):.1f},{Y(d/2*(1-math.cos(math.atan(mu)))):.1f}' for d in range(100,301,10))
    o.append(f'<polyline points="{pts}" {dash[k]} stroke-width="2.2"/>')
    ly=y0-h+30+k*20
    o.append(f'<line x1="{x0+20}" y1="{ly}" x2="{x0+66}" y2="{ly}" {dash[k]} stroke-width="2.2"/>'+T(x0+74,ly+4,f'friction coefficient {mu}'))
# 20% of 40 mm = 8 mm marker and 10% of 20 mm
o.append(f'<line x1="{x0}" y1="{Y(8)}" x2="{x0+w}" y2="{Y(8)}" stroke-dasharray="1 5"/>'+T(x0+w-4,Y(8)+16,'8 mm = 20 % of a 40 mm plate','end'))
o.append(f'<line x1="{x0}" y1="{Y(2)}" x2="{x0+w}" y2="{Y(2)}" stroke-dasharray="1 5"/>'+T(x0+w-4,Y(2)+16,'2 mm = 10 % of a 20 mm plate','end'))
o.append(T(x0+w/2,y0+42,'roll diameter, mm','middle'))
o.append(T(16,y0-h/2,'largest draft per pass, mm','middle','transform="rotate(-90 16 %d)"'%(y0-h/2)))
o.append(T(x0,y0-h-14,'Bite limit: draft = R (1 - cos(atan mu)). Rolls cannot pull in a bar that is thicker than this allows.'))
save(o,sys.argv[1])
# ---- F17
rows=list(csv.DictReader(open('a09_ch2c_sim_history.csv')))
W,H=680,470; x0,y0,w,h=80,390,540,300
o=head(W,H,'A09-F17 Model: roughness about the best plane of plates scraped in the three-plate cycle against two plates only')
frame(o,x0,y0,w,h)
n=len(rows)-1; X=lambda c:x0+c/n*w
lo,hi=math.log10(0.3),math.log10(15)
Y=lambda v:y0-(math.log10(max(v,0.3))-lo)/(hi-lo)*h
for c in range(0,121,20): o.append(f'<line x1="{X(c)}" y1="{y0}" x2="{X(c)}" y2="{y0+6}"/>'+T(X(c),y0+20,c,'middle'))
for v in (0.5,1,2,5,10): o.append(f'<line x1="{x0-6}" y1="{Y(v)}" x2="{x0}" y2="{Y(v)}"/>'+T(x0-10,Y(v)+4,v,'end'))
def line(key,st,wd=2.2):
    pts=' '.join(f'{X(int(r["cycle"])):.1f},{Y(float(r[key])):.1f}' for r in rows); o.append(f'<polyline points="{pts}" {st} stroke-width="{wd}"/>')
line('three_A','',2.6); line('three_B','stroke-dasharray="8 4"'); line('three_C','stroke-dasharray="2 3"')
line('two_A','stroke-dasharray="10 3 2 3"',2.6)
lx=x0+200; ly0=Y(3.6)
for k,(st,wd,lab) in enumerate((('',2.6,'three-plate cycle: plate A'),('stroke-dasharray="8 4"',2.2,'three-plate cycle: plate B'),('stroke-dasharray="2 3"',2.2,'three-plate cycle: plate C'),('stroke-dasharray="10 3 2 3"',2.6,'two plates only: plate A (B is within 0.1 um)'))):
    yy=ly0+k*20
    o.append(f'<line x1="{lx}" y1="{yy}" x2="{lx+46}" y2="{yy}" {st} stroke-width="{wd}"/>'+T(lx+54,yy+4,lab))
o.append(T(x0+w/2,y0+42,'scraping cycles (each = four steps A+B, C, B, A)','middle'))
o.append(T(16,y0-h/2,'rms height about own best plane, micrometres (log)','middle','transform="rotate(-90 16 %d)"'%(y0-h/2)))
o.append(T(x0,y0-h-14,'Toy model, seed 3, 24 x 24 grid; mirror effects ignored; not a measurement of real plates.'))
save(o,sys.argv[2])
# ---- F18
W,H=680,470; x0,y0,w,h=80,390,540,300
o=head(W,H,'A09-F18 Time for a steel cube to come within 0.5 C of room temperature from 5 C off in still air, by size')
frame(o,x0,y0,w,h)
Ls=[10,25,50,100,200]; Xl=lambda L:x0+(math.log10(L)-1)/(math.log10(200)-1)*w
Yt=lambda m:y0-m/700*h
def tcube(L):
    Lm=L/1000; tau=7850*470*Lm**3/(8*6*Lm**2); return tau*math.log(10)/60
for L in Ls: o.append(f'<line x1="{Xl(L)}" y1="{y0}" x2="{Xl(L)}" y2="{y0+6}"/>'+T(Xl(L),y0+20,L,'middle'))
for m in range(0,701,100): o.append(f'<line x1="{x0-6}" y1="{Yt(m)}" x2="{x0}" y2="{Yt(m)}"/>'+T(x0-10,Yt(m)+4,m,'end'))
pts=' '.join(f'{Xl(L):.1f},{Yt(tcube(L)):.1f}' for L in [10*1.1**i for i in range(0,int(math.log(20)/math.log(1.1))+1)]+[200])
o.append(f'<polyline points="{pts}" stroke-width="2.4"/>')
o.append(f'<line x1="{x0}" y1="{Yt(60)}" x2="{x0+w}" y2="{Yt(60)}" stroke-dasharray="2 4"/>'+T(x0+w-4,Yt(60)-6,'the Original rule: one hour','end'))
for L in Ls: o.append(f'<circle cx="{Xl(L)}" cy="{Yt(tcube(L))}" r="3.5" fill="#000"/>'+T(Xl(L)+8,Yt(tcube(L))+18,f'{tcube(L):.0f} min'))
o.append(T(x0+w/2,y0+42,'cube edge, mm (log scale)','middle'))
o.append(T(16,y0-h/2,'minutes to reach 0.5 C of room temperature','middle','transform="rotate(-90 16 %d)"'%(y0-h/2)))
o.append(T(x0,y0-h-14,'Lumped model: tau = rho c V/(h A), h = 8 W/m2/K assumed, c = 470 J/kg/K; moving air shortens it.'))
save(o,sys.argv[3])
# ---- F19
W,H=680,470; x0,y0,w,h=80,390,540,300
o=head(W,H,'A09-F19 Tilt hammer: strokes per minute and free-fall blow energy of a 100 kg head against lift height')
frame(o,x0,y0,w,h)
Xh=lambda hh:x0+hh/0.45*w
Ys=lambda s:y0-s/320*h; Ye=lambda e:y0-e/450*h
for hh in (0,0.1,0.2,0.3,0.4): o.append(f'<line x1="{Xh(hh)}" y1="{y0}" x2="{Xh(hh)}" y2="{y0+6}"/>'+T(Xh(hh),y0+20,f'{hh:.1f}','middle'))
for s in range(0,321,80): o.append(f'<line x1="{x0-6}" y1="{Ys(s)}" x2="{x0}" y2="{Ys(s)}"/>'+T(x0-10,Ys(s)+4,s,'end'))
for e in range(0,451,150): o.append(f'<line x1="{x0+w}" y1="{Ye(e)}" x2="{x0+w+6}" y2="{Ye(e)}"/>'+T(x0+w+10,Ye(e)+4,e))
hs=[0.04+0.005*i for i in range(0,82)]
o.append('<polyline points="'+' '.join(f'{Xh(a):.1f},{Ys(60/(2*math.sqrt(2*a/g))):.1f}' for a in hs)+'" stroke-width="2.4"/>')
o.append('<polyline points="'+' '.join(f'{Xh(a):.1f},{Ye(100*g*a):.1f}' for a in hs)+'" stroke-dasharray="8 4" stroke-width="2.4"/>')
o.append(f'<line x1="{x0+260}" y1="{y0-h+22}" x2="{x0+306}" y2="{y0-h+22}" stroke-width="2.4"/>'+T(x0+314,y0-h+26,'strokes per minute (left axis)'))
o.append(f'<line x1="{x0+260}" y1="{y0-h+44}" x2="{x0+306}" y2="{y0-h+44}" stroke-dasharray="8 4" stroke-width="2.4"/>'+T(x0+314,y0-h+48,'blow energy, J (right axis)'))
o.append(T(x0+w/2,y0+42,'lift of the head, m','middle'))
o.append(T(16,y0-h/2,'strokes per minute (lift time = fall time)','middle','transform="rotate(-90 16 %d)"'%(y0-h/2)))
o.append(T(x0,y0-h-14,'Gravity-only fall; a sprung helve or rebound can beat both curves. Lift time = fall time is assumed.'))
save(o,sys.argv[4])
