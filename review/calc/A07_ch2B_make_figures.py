"""Makes A07-F13 (block-and-tackle: effort by parts and sheave efficiency) and A07-F14 (capstan hold force by turns and mu). Monochrome SVG, values computed here."""
import math
out="development/illustrations/A07/"
def tackle(n,e): return sum(e**k for k in range(1,n+1))
# ---------- F11
W,H=700,490
s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="sans-serif" font-size="12">','<rect width="100%" height="100%" fill="white"/>',
'<text x="350" y="22" text-anchor="middle" font-size="15" font-weight="bold">F13  Block and tackle: effort to lift 200 kgf, by rope parts and sheave efficiency</text>',
'<text x="350" y="40" text-anchor="middle">Computed from W = F (e + e^2 + ... + e^n), lead over a fixed sheave (script T6); not measured.</text>']
# left: schematic 4-part tackle
s.append('<rect x="20" y="56" width="250" height="390" fill="none" stroke="#999"/>')
s.append('<line x1="50" y1="80" x2="240" y2="80" stroke="black" stroke-width="6"/><text x="145" y="72" text-anchor="middle">overhead beam (carries W + F)</text>')
s.append('<circle cx="100" cy="110" r="14" fill="white" stroke="black" stroke-width="2"/><circle cx="170" cy="110" r="14" fill="white" stroke="black" stroke-width="2"/>')
s.append('<line x1="100" y1="80" x2="100" y2="96" stroke="black"/><line x1="170" y1="80" x2="170" y2="96" stroke="black"/>')
s.append('<circle cx="100" cy="250" r="14" fill="white" stroke="black" stroke-width="2"/><circle cx="170" cy="250" r="14" fill="white" stroke="black" stroke-width="2"/>')
for x in (86,114,156,184):
    pass
s.append('<line x1="86" y1="110" x2="86" y2="250" stroke="black"/><line x1="114" y1="110" x2="114" y2="250" stroke="black"/><line x1="156" y1="110" x2="156" y2="250" stroke="black"/><line x1="184" y1="110" x2="184" y2="250" stroke="black"/>')
s.append('<line x1="184" y1="110" x2="184" y2="150" stroke="black"/>')
s.append('<line x1="135" y1="264" x2="135" y2="330" stroke="black" stroke-width="2"/><rect x="105" y="330" width="60" height="30" fill="white" stroke="black" stroke-width="2"/><text x="135" y="350" text-anchor="middle">load W</text>')
s.append('<line x1="100" y1="264" x2="170" y2="264" stroke="black" stroke-width="2"/>')
s.append('<text x="30" y="390">4 parts carry the moving block.</text><text x="30" y="406">Each part pulls a little harder than</text><text x="30" y="422">the next (friction at each sheave).</text>')
s.append('<text x="196" y="190" font-size="11">hand pull F</text>')
# right: graph effort vs n
gx0,gx1,gy0,gy1=330,670,80,400
s.append(f'<rect x="{gx0}" y="{gy0}" width="{gx1-gx0}" height="{gy1-gy0}" fill="none" stroke="black"/>')
def GX(n): return gx0+(n-1)/7*(gx1-gx0)
def GY(f): return gy1-(f/230)*(gy1-gy0)
for n in range(1,9):
    s.append(f'<line x1="{GX(n):.1f}" y1="{gy0}" x2="{GX(n):.1f}" y2="{gy1}" stroke="#ddd"/><text x="{GX(n):.1f}" y="{gy1+16}" text-anchor="middle">{n}</text>')
for f in range(0,231,50):
    s.append(f'<line x1="{gx0}" y1="{GY(f):.1f}" x2="{gx1}" y2="{GY(f):.1f}" stroke="#ddd"/><text x="{gx0-6}" y="{GY(f)+4:.1f}" text-anchor="end">{f}</text>')
s.append(f'<text x="{(gx0+gx1)/2}" y="{gy1+34}" text-anchor="middle">number of rope parts at the moving block, n</text>')
s.append(f'<text x="{gx0-40}" y="{(gy0+gy1)/2}" transform="rotate(-90 {gx0-40},{(gy0+gy1)/2})" text-anchor="middle">effort F (kgf)</text>')
LY={'ideal 200/n':110,'e = 0.95':126,'e = 0.90':142,'e = 0.85':158}
for (e,dash,lab) in ((1.0,"2,3","ideal 200/n"),(0.95,"","e = 0.95"),(0.90,"6,3","e = 0.90"),(0.85,"1,4","e = 0.85")):
    pts=[(GX(n),GY(200/tackle(n,e))) for n in range(1,9)]
    s.append('<polyline fill="none" stroke="black" stroke-width="2" stroke-dasharray="%s" points="%s"/>'%(dash," ".join(f"{a:.1f},{b:.1f}" for a,b in pts)))
    yy=pts[-1][1]
    s.append(f'<text x="{gx0+190}" y="{LY[lab]}" font-size="11">{lab}</text><line x1="{gx0+250}" y1="{LY[lab]-4}" x2="{gx0+290}" y2="{LY[lab]-4}" stroke="black" stroke-width="2" stroke-dasharray="{dash}"/>')
n=4; s.append(f'<circle cx="{GX(4):.1f}" cy="{GY(200/tackle(4,0.92)):.1f}" r="5" fill="none" stroke="black" stroke-width="2"/>')
s.append(f'<text x="{GX(4)+10:.1f}" y="{GY(200/tackle(4,0.92))-12:.1f}" font-size="11">n = 4, e = 0.92: 61 kgf</text>')
s.append('<text x="350" y="468" text-anchor="middle" font-size="11">Past 6 parts extra parts save little: at e = 0.90, 6 to 8 parts saves 8.4 kgf and costs 6.2 points of efficiency.</text>')
s.append('</svg>')
open(out+"A07-F13-block-and-tackle-effort-by-parts-and-efficiency.svg","w").write("\n".join(s))
# ---------- F12
s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="sans-serif" font-size="12">','<rect width="100%" height="100%" fill="white"/>',
'<text x="350" y="22" text-anchor="middle" font-size="15" font-weight="bold">F14  Holding a 500 kgf load on a post: hold force against turns, for five values of friction</text>',
'<text x="350" y="40" text-anchor="middle">Computed from T_hold = T_load / e^(mu x 2 pi x turns) (script T7); log scale; not measured.</text>']
gx0,gx1,gy0,gy1=90,660,70,380
s.append(f'<rect x="{gx0}" y="{gy0}" width="{gx1-gx0}" height="{gy1-gy0}" fill="none" stroke="black"/>')
def GX(t): return gx0+(t/3)*(gx1-gx0)
lo,hi=math.log10(0.03),math.log10(500)
def GY(f): return gy1-(math.log10(f)-lo)/(hi-lo)*(gy1-gy0)
for t in (0,0.5,1,1.5,2,2.5,3):
    s.append(f'<line x1="{GX(t):.1f}" y1="{gy0}" x2="{GX(t):.1f}" y2="{gy1}" stroke="#ddd"/><text x="{GX(t):.1f}" y="{gy1+16}" text-anchor="middle">{t:g}</text>')
for f in (0.1,1,10,100,500):
    s.append(f'<line x1="{gx0}" y1="{GY(f):.1f}" x2="{gx1}" y2="{GY(f):.1f}" stroke="#ddd"/><text x="{gx0-6}" y="{GY(f)+4:.1f}" text-anchor="end">{f:g}</text>')
s.append(f'<text x="{(gx0+gx1)/2}" y="{gy1+34}" text-anchor="middle">turns of rope round the post</text>')
s.append(f'<text x="30" y="{(gy0+gy1)/2}" transform="rotate(-90 30,{(gy0+gy1)/2})" text-anchor="middle">hold force needed (kgf, log scale)</text>')
for (mu,dash) in ((0.15,"2,3"),(0.2,"1,4"),(0.3,"8,3"),(0.4,""),(0.5,"5,2,1,2")):
    pts=[(GX(i/20*3),GY(max(0.03,500/math.exp(mu*2*math.pi*i/20*3)))) for i in range(0,21)]
    s.append('<polyline fill="none" stroke="black" stroke-width="2" stroke-dasharray="%s" points="%s"/>'%(dash," ".join(f"{a:.1f},{b:.1f}" for a,b in pts)))
    s.append(f'<text x="{pts[20][0]-30:.1f}" y="{pts[20][1]-10:.1f}" text-anchor="end" font-size="11">mu {mu}</text>')
# marker: 2 turns, mu .4 and .15
for mu in (0.4,0.15):
    f=500/math.exp(mu*4*math.pi)
    s.append(f'<circle cx="{GX(2):.1f}" cy="{GY(f):.1f}" r="5" fill="white" stroke="black" stroke-width="2"/>')
    s.append(f'<text x="{GX(2)+9:.1f}" y="{GY(f)+4:.1f}" font-size="11">{f:.1f} kgf</text>')
s.append('<text x="350" y="425" text-anchor="middle">At two turns the hold needed is 3.3 kgf if mu is 0.4 but 75.9 kgf if wet or greasy rope has mu 0.15: 23 times more.</text>')
s.append('<text x="350" y="441" text-anchor="middle">Design for the LOWEST mu you might meet, keep a spare turn, never rely on the dry value.</text>')
s.append('</svg>')
open(out+"A07-F14-capstan-hold-force-by-turns-and-friction.svg","w").write("\n".join(s))
