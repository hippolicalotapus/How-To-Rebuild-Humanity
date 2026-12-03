import importlib.util, io, contextlib, sys
spec=importlib.util.spec_from_file_location("h","review/calc/A05_heaters_calc.py")
h=importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(h)
Ls=[2,3,4,5,5.5,6,8,10,12,14,16]
m=[h.run(6.7,2.0,L,12) for L in Ls]
marg=[r["draft"]-r["loss"] for r in m]; tex=[r["Tex"] for r in m]
W,H=640,420; x0,y0,x1,y1=70,40,590,330
def X(L): return x0+(L-0)/16*(x1-x0)
def Ym(v): return y1-(v+15)/(25)*(y1-y0)      # -15..10 Pa
def Yt(v): return y1-(v)/(450)*(y1-y0)         # 0..450 C
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="sans-serif" font-size="12">',
 '<rect width="640" height="420" fill="#fff"/>',
 '<text x="320" y="22" text-anchor="middle" font-size="14" font-weight="bold">A05-F06 Draft margin and exhaust temperature vs bench length</text>',
 f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="none" stroke="#000"/>']
for L in range(0,17,2):
    o.append(f'<line x1="{X(L)}" y1="{y1}" x2="{X(L)}" y2="{y1+5}" stroke="#000"/><text x="{X(L)}" y="{y1+18}" text-anchor="middle">{L}</text>')
for v in range(-15,11,5):
    o.append(f'<line x1="{x0-5}" y1="{Ym(v)}" x2="{x0}" y2="{Ym(v)}" stroke="#000"/><text x="{x0-8}" y="{Ym(v)+4}" text-anchor="end">{v}</text>')
for v in range(0,451,150):
    o.append(f'<text x="{x1+8}" y="{Yt(v)+4}">{v}</text>')
o.append(f'<line x1="{x0}" y1="{Ym(0)}" x2="{x1}" y2="{Ym(0)}" stroke="#000" stroke-dasharray="6 4"/>')
o.append(f'<text x="{x1-6}" y="{Ym(0)-5}" text-anchor="end">zero margin: draft = losses</text>')
o.append('<polyline fill="none" stroke="#000" stroke-width="2" points="'+" ".join(f"{X(L):.1f},{Ym(v):.1f}" for L,v in zip(Ls,marg))+'"/>')
o.append('<polyline fill="none" stroke="#000" stroke-width="2" stroke-dasharray="2 3" points="'+" ".join(f"{X(L):.1f},{Yt(v):.1f}" for L,v in zip(Ls,tex))+'"/>')
dw=h.dew[2.0]
o.append(f'<line x1="{x0}" y1="{Yt(dw)}" x2="{x1}" y2="{Yt(dw)}" stroke="#000" stroke-width="0.8"/><text x="{x0+6}" y="{Yt(dw)-5}" text-anchor="start">flue dew point {dw:.0f} C (lambda 2)</text>')
o.append(f'<text x="{(x0+x1)/2}" y="{y1+38}" text-anchor="middle">Bench duct length, m (15 cm round, U 12 W/m2K assumed)</text>')
o.append(f'<text transform="translate(18,{(y0+y1)/2}) rotate(-90)" text-anchor="middle">Draft margin, Pa (solid line)</text>')
o.append(f'<text transform="translate(628,{(y0+y1)/2}) rotate(-90)" text-anchor="middle">Exhaust temperature, C (dotted)</text>')
o.append('<text x="320" y="392" text-anchor="middle" font-size="11">Planning model, review/calc/A05_heaters_calc.py. Burn 6.7 kg/h, air excess 2.0, 3 bends, 3 m chimney. Unverified; not tested.</text>')
o.append('</svg>')
open('development/illustrations/A05/A05-F06-draft-margin-vs-bench-length.svg','w').write("\n".join(o))
print("ok", [round(v,1) for v in marg])
