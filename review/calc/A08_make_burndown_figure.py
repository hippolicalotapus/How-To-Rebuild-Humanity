"""Generates development/illustrations/A08/A08-F02-salvage-burn-down.svg (monochrome, fixed axes)."""
S, P, D = 12196.0, 100, 335
W, H = 760, 520
L, R, T, B = 90, 30, 50, 80
pw, ph = W-L-R, H-T-B
X = lambda d: L + pw*d/D
Y = lambda v: T + ph*(1 - v/12500.0)
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Helvetica,Arial,sans-serif" font-size="13" fill="#000">',
     f'<rect width="{W}" height="{H}" fill="#fff"/>',
     f'<text x="{W/2}" y="24" text-anchor="middle" font-size="16" font-weight="bold">Figure A08-F02. Burn-down of a salvage stock, 100 people, 12,196 person-days at day 0</text>',
     f'<text x="{W/2}" y="42" text-anchor="middle" font-size="12">Not to scale for planning use; read values from the table in Section 8. Stock = 12,196 - ration x 100 x day.</text>']
for v in range(0, 12501, 2500):
    o.append(f'<line x1="{L}" y1="{Y(v):.1f}" x2="{L+pw}" y2="{Y(v):.1f}" stroke="#bbb" stroke-width="0.7"/>')
    o.append(f'<text x="{L-8}" y="{Y(v)+4:.1f}" text-anchor="end">{v:,}</text>')
for d in range(0, 336, 50):
    o.append(f'<line x1="{X(d):.1f}" y1="{T}" x2="{X(d):.1f}" y2="{T+ph}" stroke="#ddd" stroke-width="0.7"/>')
    o.append(f'<text x="{X(d):.1f}" y="{T+ph+18}" text-anchor="middle">{d}</text>')
o.append(f'<rect x="{L}" y="{T}" width="{pw}" height="{ph}" fill="none" stroke="#000" stroke-width="1.5"/>')
o.append(f'<text x="{L+pw/2}" y="{H-36}" text-anchor="middle">Days since the count (day 335 = next harvest if counted on 1 October)</text>')
o.append(f'<text transform="translate({20},{T+ph/2}) rotate(-90)" text-anchor="middle">Stock remaining (person-days)</text>')
styles = [(1.0,'none','3','100% ration'),(0.85,'8 4','2','85%'),(0.70,'2 3','2.5','70%'),(0.55,'12 3 2 3','2','55%'),(S/(P*D),'none','1','36.4%')]
for i,(r, dash, sw, lab) in enumerate(styles):
    t_end = min(D, S/(r*P))
    y_end = S - r*P*t_end
    da = f' stroke-dasharray="{dash}"' if dash != 'none' else ''
    if lab == '36.4%':
        da = ' stroke-dasharray="1 4"'; sw = '3'
    o.append(f'<line x1="{X(0):.1f}" y1="{Y(S):.1f}" x2="{X(t_end):.1f}" y2="{Y(max(y_end,0)):.1f}" stroke="#000" stroke-width="{sw}"{da}/>')
    o.append(f'<circle cx="{X(t_end):.1f}" cy="{Y(max(y_end,0)):.1f}" r="3.5" fill="#fff" stroke="#000" stroke-width="1.5"/>')
    ly = Y(0) - 22 - 26*i
    anc = 'end' if t_end > 300 else 'middle'
    o.append(f'<line x1="{X(t_end):.1f}" y1="{Y(0)-4:.1f}" x2="{X(t_end):.1f}" y2="{ly+4:.1f}" stroke="#000" stroke-width="0.6"/>')
    o.append(f'<text x="{X(t_end):.1f}" y="{ly:.1f}" text-anchor="{anc}" font-size="12" font-weight="bold" fill="#000" stroke="#fff" stroke-width="4" paint-order="stroke">{lab} ration: zero at day {t_end:.0f}</text>')
o.append(f'<text x="{L+pw-4}" y="{H-12}" text-anchor="end" font-size="11">Open circle = stock reaches zero; dash pattern differs for each ration (grayscale-safe).</text>')
o.append('</svg>')
open('development/illustrations/A08/A08-F02-salvage-burn-down.svg','w').write('\n'.join(o))
