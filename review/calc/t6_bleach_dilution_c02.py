# T6 2026-12-05: bleach dilution arithmetic for C02 ch05/ch07
for V,w,s in [(20,0.05,5),(20,0.05,3.5),(10,2.0,5),(10,2.0,3.5),(10,0.5,5)]:
    print(f"{V} L at {w}% from {s}% stock: {V*w/s*1000:.0f} mL stock, water to {V} L")
for s,w in [(5,0.05),(5,0.5),(5,2.0),(3.5,2.0)]:
    print(f"{s}% to {w}%: {s/w-1:.2f} parts water per part bleach")
