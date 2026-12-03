"""Draws A04 lime figures F09 (mass flow per 100 kg stone), F10 (slaking temperature curve), F11 (kiln section).
Numbers come from the same formulas as a04_lime_checks.py; asserts guard them. Run: python3 review/calc/a04_lime_make_figures.py"""
import math, os
out="development/illustrations/A04"
Ca,C,O,H=40.078,12.011,15.999,1.008
Mst=Ca+C+3*O; Mo=Ca+O; Mc=C+2*O; Mw=2*H+O; Mh=Ca+2*(O+H)
loi=Mc/Mst; y=Mo/Mst
p,a=0.95,0.97
stone=100.0
cao=stone*y*p*a; unb=stone*p*(1-a); inert=stone*(1-p); co2=stone*loi*p*a
prod=cao+unb+inert
assert abs(prod-(stone-co2))<1e-9
hyd=cao*Mh/Mo; wat=hyd-cao
rho_s=2.34; rho=1.35; phi=(1-1/rho)/(1-1/rho_s)
putty_kg=hyd/phi; putty_L=putty_kg/rho; sand_L=putty_L*3
print(f"per 100 kg stone: CaO {cao:.2f} unburnt {unb:.2f} inert {inert:.2f} product {prod:.2f} CO2 {co2:.2f}; hydrate {hyd:.2f} water {wat:.2f}; putty {putty_kg:.1f} kg {putty_L:.1f} L; sand {sand_L:.0f} L")
assert abs(cao-51.63)<0.01 and abs(prod-59.48)<0.01 and abs(putty_L-111.6)<0.2
hd='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="Arial, Helvetica, sans-serif" font-size="13" fill="none" stroke="#000" stroke-width="1.5">'
def box(x,y_,w,h,lines,bold=False):
    s=f'<rect x="{x}" y="{y_}" width="{w}" height="{h}" stroke-width="1.5"/>'
    for i,l in enumerate(lines):
        s+=f'<text x="{x+8}" y="{y_+20+i*17}" fill="#000" stroke="none"{" font-weight=\"bold\"" if bold and i==0 else ""}>{l}</text>'
    return s
def arrow(x1,y1,x2,y2):
    ang=math.atan2(y2-y1,x2-x1); L=9
    p1=(x2-L*math.cos(ang-0.4),y2-L*math.sin(ang-0.4)); p2=(x2-L*math.cos(ang+0.4),y2-L*math.sin(ang+0.4))
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/><path d="M{p1[0]:.1f} {p1[1]:.1f} L{x2} {y2} L{p2[0]:.1f} {p2[1]:.1f}" fill="#000"/>'
# F09
W,Hh=860,560
s=hd%(W,Hh)+'<title>A04-F09 Lime cycle mass flow per 100 kg of stone</title><desc>Monochrome flow: stone, kiln, quicklime, slaking, putty, mortar, carbonation, with masses per 100 kg of 95 percent stone burnt 97 percent. Draft.</desc>'
s+=f'<rect x="1" y="1" width="{W-2}" height="{Hh-2}" stroke-width="2"/><text x="20" y="28" font-size="16" font-weight="bold" fill="#000" stroke="none">A04-F09  Lime cycle, mass flow per 100 kg of stone (draft, calculated)</text>'
s+=box(30,60,170,92,["1 STONE","100 kg limestone","95 % CaCO3, 5 % inert","(sieved, 5-15 cm)"],True)
s+=box(260,60,190,92,["2 KILN  900-1000 C in stone",f"CO2 leaves: {co2:.1f} kg","(about {:.0f} m3 at 20 C)".format(co2*1000/Mc*24.055/1000),"fuel: see Table 7.4"],True)
s+=box(520,60,300,110,["3 QUICKLIME (product)",f"{prod:.1f} kg total",f"CaO {cao:.1f} kg, unburnt CaCO3 {unb:.1f} kg,","inert {:.1f} kg; available CaO {:.0f} %".format(inert,100*cao/prod),"keep dry, sealed"],True)
s+=box(520,230,300,92,["4 SLAKING (outdoors, goggles)",f"add water to the lime, never the reverse",f"combined water {wat:.1f} kg; heat {cao*1141.6/1000:.0f} MJ","(boils at 2-3 L water per L lumps)"],True)
s+=box(260,230,190,110,["5 PUTTY (aged 4+ weeks)",f"hydrate {hyd:.1f} kg","at 1.35 kg/L, 45 % solids:",f"{putty_kg:.0f} kg = {putty_L:.0f} L putty"],True)
s+=box(30,230,170,110,["6 MORTAR 1 : 3",f"putty {putty_L:.0f} L + sand {sand_L:.0f} L","gives about {:.0f} L mortar".format(sand_L),"(volume = sand volume)"],True)
s+=box(30,400,420,100,["7 CARBONATION (slow, weeks to years)","Ca(OH)2 + CO2 -> CaCO3 + H2O",f"hydrate {hyd:.1f} kg takes up {hyd*Mc/Mh:.1f} kg CO2 from air,","releases {:.1f} kg water; keep damp, frost-free".format(hyd*Mw/Mh)],True)
s+=arrow(200,106,258,106)+arrow(450,106,518,106)+arrow(670,170,670,228)+arrow(520,276,452,276)+arrow(260,285,202,285)+arrow(115,340,115,398)
s+='<text x="470" y="400" fill="#000" stroke="none">Check: 100 kg stone = 59.5 kg product + 40.5 kg CO2.</text><text x="470" y="420" fill="#000" stroke="none">Sand void fraction about 40 %, so 1 : 3 putty to sand</text><text x="470" y="440" fill="#000" stroke="none">fills the voids and adds almost no volume.</text><text x="470" y="470" fill="#000" stroke="none">Numbers: review/calc/a04_lime_checks.py</text><text x="20" y="535" fill="#000" stroke="none">Draft. Not tested by burning. Not specialist-reviewed. Stone purity 95 %, burn 97 %, putty 1.35 kg/L are planning values.</text></svg>'
open(f"{out}/A04-F09-lime-cycle-mass-flow-20261203T233000Z.svg","w").write(s)
# F10 slaking curve
cw,ch=4.186,1.21; q=15300*4.184/1000/(Mo/1000)
def slake(w,T0=10.0):
    free=w-Mw/Mo; Ct=free*cw+(Mh/Mo)*ch; dT=q/Ct
    if T0+dT<=100: return T0+dT,0.0
    return 100.0,(q-Ct*(100-T0))/2257.0
W,Hh=860,540; x0,y0,xw,yh=90,70,700,330
def X(w): return x0+(w-1.0)/5.0*xw
def Y(t): return y0+yh-(t-0)/110.0*yh
s=hd%(W,Hh)+'<title>A04-F10 Slaking: final temperature and steam loss versus water</title><desc>Monochrome line chart: final temperature (solid) and water boiled off (dashed, right axis) against kg of water per kg of quicklime, start 10 C, no heat loss. Draft.</desc>'
s+=f'<rect x="1" y="1" width="{W-2}" height="{Hh-2}" stroke-width="2"/><text x="20" y="28" font-size="16" font-weight="bold" fill="#000" stroke="none">A04-F10  Slaking: final temperature and steam loss vs water (draft, calculated)</text>'
s+=f'<rect x="{x0}" y="{y0}" width="{xw}" height="{yh}"/>'
for t in range(0,101,20): s+=f'<line x1="{x0-5}" y1="{Y(t):.1f}" x2="{x0}" y2="{Y(t):.1f}"/><text x="{x0-38}" y="{Y(t)+4:.1f}" fill="#000" stroke="none">{t}</text>'
for w in range(1,7): s+=f'<line x1="{X(w):.1f}" y1="{y0+yh}" x2="{X(w):.1f}" y2="{y0+yh+5}"/><text x="{X(w)-4:.1f}" y="{y0+yh+20}" fill="#000" stroke="none">{w}</text>'
s+=f'<line x1="{x0}" y1="{Y(100):.1f}" x2="{x0+xw}" y2="{Y(100):.1f}" stroke-width="1" stroke-dasharray="2 4"/><text x="{x0+xw-150}" y="{Y(100)-5:.1f}" fill="#000" stroke="none">boiling, 100 C</text>'
pts=[(X(w/20),Y(slake(w/20)[0])) for w in range(20,121)]
s+='<polyline stroke-width="2.5" points="'+" ".join(f"{a:.1f},{b:.1f}" for a,b in pts)+'"/>'
def Y2(e): return y0+yh-e/0.35*yh
pts=[(X(w/20),Y2(slake(w/20)[1])) for w in range(20,121)]
s+='<polyline stroke-width="2" stroke-dasharray="8 5" points="'+" ".join(f"{a:.1f},{b:.1f}" for a,b in pts)+'"/>'
for e in (0,0.1,0.2,0.3): s+=f'<line x1="{x0+xw}" y1="{Y2(e):.1f}" x2="{x0+xw+5}" y2="{Y2(e):.1f}"/><text x="{x0+xw+10}" y="{Y2(e)+4:.1f}" fill="#000" stroke="none">{e:.1f}</text>'
for w,lab in ((2/0.92,"2 L water per L lumps"),(3/0.92,"3 L water per L lumps")):
    s+=f'<line x1="{X(w):.1f}" y1="{y0}" x2="{X(w):.1f}" y2="{y0+yh}" stroke-width="1" stroke-dasharray="1 5"/><text x="{X(w)+4:.1f}" y="{y0+16}" fill="#000" stroke="none" font-size="11">{lab}</text>'
s+=f'<text x="{x0+xw/2-120}" y="{y0+yh+45}" fill="#000" stroke="none">water added, kg per kg of quicklime (pure CaO)</text><text x="12" y="{y0-12}" fill="#000" stroke="none">final temperature, C (solid)</text><text x="{x0+xw-150}" y="{y0-12}" fill="#000" stroke="none">steam lost, kg (dashed)</text>'
s+=f'<text x="20" y="{Hh-60}" fill="#000" stroke="none">Heat 64.0 kJ/mol = {q:.0f} kJ per kg CaO (NLA). Start 10 C, no vessel or air loss, free water 4.186 kJ/kg K, hydrate 1.21 kJ/kg K.</text>'
s+=f'<text x="20" y="{Hh-40}" fill="#000" stroke="none">Real lumps react unevenly: expect local boiling and spitting even where the curve says under 100 C. Wear eye protection.</text><text x="20" y="{Hh-20}" fill="#000" stroke="none">Draft; plotted by review/calc/a04_lime_make_figures.py; not tested; not specialist-reviewed.</text></svg>'
open(f"{out}/A04-F10-slaking-temperature-and-steam-vs-water-20261203T233000Z.svg","w").write(s)
# F11 kiln section
W,Hh=860,600
s=hd%(W,Hh)+'<title>A04-F11 Lime pot kiln section</title><desc>Monochrome side section of a bank-dug batch lime kiln: shaft 1.2 m across, 1.0 m stone column over an arch of large stones, stoke tunnel, cap with vent. Draft, not to scale.</desc>'
s+=f'<rect x="1" y="1" width="{W-2}" height="{Hh-2}" stroke-width="2"/><text x="20" y="28" font-size="16" font-weight="bold" fill="#000" stroke="none">A04-F11  Batch lime kiln dug into a bank, side section (draft, not to scale)</text>'
s+='<path d="M30 160 L330 160 L330 420 L30 420" stroke-width="1" stroke-dasharray="4 3"/><path d="M30 160 L330 160" stroke-width="2"/>'
s+='<path d="M330 120 L330 400" stroke-width="3"/><path d="M570 120 L570 400" stroke-width="3"/>'  # shaft walls
s+='<path d="M330 400 Q450 330 570 400" stroke-width="2"/>'
s+='<path d="M330 400 L330 470 L570 470 L570 400" stroke-width="3"/>'
s+='<rect x="330" y="400" width="240" height="70" stroke-width="1" stroke-dasharray="3 3"/>'
s+='<path d="M290 470 L330 470" stroke-width="3"/><path d="M290 440 L330 440" stroke-width="3"/><path d="M290 440 L290 470" stroke-width="3"/>'
s+='<g stroke-width="1"><path d="M345 385 l25 -18 l30 8 l-10 22z"/><path d="M420 370 l30 -15 l35 12 l-20 25z"/><path d="M500 372 l28 -14 l30 10 l-12 25z"/></g>'
# stone fill symbols
for i in range(3):
    for j in range(7):
        x=345+j*30+(i%2)*14; y_=345-i*55
        s+=f'<path d="M{x} {y_} l12 -9 l14 5 l-4 13 l-17 3z" stroke-width="1"/>'
s+='<path d="M310 118 L350 92 L550 92 L590 118" stroke-width="2.5"/><line x1="440" y1="92" x2="440" y2="62" stroke-width="3"/><line x1="460" y1="92" x2="460" y2="62" stroke-width="3"/>'
s+='<path d="M160 468 L330 468" stroke-width="1" stroke-dasharray="6 3"/>'
s+='<line x1="600" y1="120" x2="600" y2="400"/><line x1="594" y1="120" x2="606" y2="120"/><line x1="594" y1="400" x2="606" y2="400"/>'
s+='<line x1="330" y1="500" x2="570" y2="500"/><line x1="330" y1="494" x2="330" y2="506"/><line x1="570" y1="494" x2="570" y2="506"/>'
s+='<g fill="#000" stroke="none"><text x="612" y="250">stone column</text><text x="612" y="268">about 1.0 m (planning)</text><text x="395" y="520">shaft dia. about 1.2 m inside</text>'
s+='<text x="40" y="150">ground level</text><text x="40" y="190">1  shaft wall: stone (not limestone) or brick,</text><text x="40" y="208">    clay-sand mortar, 25 cm thick</text><text x="40" y="236">2  stone charge: 5-15 cm, big low, small high</text><text x="40" y="264">3  cap: turf or clay 5-8 cm, vent about 10 cm</text><text x="40" y="292">4  arch of the largest stones over the fire</text><text x="40" y="320">5  fire chamber, loaded with dry wood</text><text x="40" y="348">6  stoke tunnel, 0.5 m wide, low to the draught</text>'
s+='<text x="20" y="555">Charge 1.7 t at 1.5 t/m3: see Table 7.5. Never lean over the vent: CO2 and CO collect there. Burn outdoors, upwind.</text><text x="20" y="578">Draft; stone and arch are not specialist-reviewed; no kiln built from this drawing.</text>'
s+='<text x="474" y="86">3</text><text x="582" y="262">2</text><text x="450" y="440">5</text><text x="342" y="420">4</text><text x="270" y="462">6</text><text x="312" y="262">1</text></g></svg>'
open(f"{out}/A04-F11-batch-lime-kiln-section-20261203T233000Z.svg","w").write(s)
print("figures written")
