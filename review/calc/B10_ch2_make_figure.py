# Builds B10-F02 lens cross-section. Run: python3 review/calc/B10_ch2_make_figure.py <out.svg>
import sys
o='''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 380" width="640" height="380" font-family="sans-serif" font-size="12">
<rect width="100%" height="100%" fill="white"/>
<text x="320" y="22" text-anchor="middle" font-size="15" font-weight="bold">B10-F02 Freshwater lens (Ghyben-Herzberg), not to scale</text>
<path d="M40 110 L140 100 Q320 80 500 100 L600 110 L600 350 L40 350 Z" fill="none" stroke="black" stroke-width="2"/>
<path d="M140 118 Q320 270 500 118" fill="none" stroke="black" stroke-width="2" stroke-dasharray="8 4"/>
<line x1="20" y1="118" x2="620" y2="118" stroke="black" stroke-dasharray="2 4"/>
<line x1="320" y1="92" x2="320" y2="118" stroke="black" stroke-width="2"/>
<line x1="320" y1="118" x2="320" y2="232" stroke="black" stroke-width="2"/>
<rect x="296" y="88" width="48" height="12" fill="white" stroke="black"/>
<text x="320" y="84" text-anchor="middle">1 well</text>
<text x="330" y="108" font-size="11">2 h</text>
<text x="328" y="180" font-size="11">3 z = 40 h</text>
<text x="400" y="150" text-anchor="middle">4 fresh lens</text>
<text x="320" y="300" text-anchor="middle">5 sea water (1.025 g/cm3)</text>
<text x="170" y="136" font-size="11">6 transition (dashed)</text>
<text x="48" y="134" font-size="11">7 mean sea level</text>
<text x="40" y="364" font-size="11">Fresh 1.000 g/cm3. Depth z below sea level = 40 x height h of table above sea level (upper limit). Pumping lowers h.</text>
</svg>'''
open(sys.argv[1],'w').write(o)
