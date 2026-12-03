"""B08 Ch1 calculations. Run: python3 review/calc/B08_desert_water_calc.py
All inputs are ASSUMPTIONS stated in the chapter; outputs are planning numbers, not measurements."""
LAM_SKIN = 2.42e6   # J/kg, latent heat of vaporisation of water near 33-35 C (standard-table value, ~2.42 MJ/kg)
LAM_STILL = 2.36e6  # J/kg, near 60 C basin (standard-table value ~2.36 MJ/kg)

def sweat_l_per_h(heat_w, eff):
    """Litres of sweat per hour needed to lose heat_w by evaporation when only fraction eff of sweat evaporates."""
    return heat_w*3600/LAM_SKIN/eff/1.0   # 1 kg ~ 1 L

print("T1 sweat rate L/h  (net heat to lose W | eff 1.0 0.8 0.6)")
for q in (100,200,300,400,500,600):
    print(q, *[round(sweat_l_per_h(q,e),2) for e in (1.0,0.8,0.6)])

print("\nT2 shade saving: absorbed solar = A_eff*G*(1-albedo)")
for A,G,al in ((0.25,800,0.6),(0.25,800,0.3),(0.35,1000,0.3)):
    q=A*G*(1-al); print(A,G,al,"W=",round(q,1),"L/h@eff0.8=",round(sweat_l_per_h(q,0.8),3),"L per 8h=",round(8*sweat_l_per_h(q,0.8),2))

print("\nT3 day water need L (heat W, hours working, eff 0.8, +1.0 L for rest-hours rest 100W over 16h at eff0.8)")
for q in (250,400,500):
    for h in (4,8):
        work=h*sweat_l_per_h(q,0.8); rest=(24-h)*sweat_l_per_h(100,0.8)
        print(q,h,"work",round(work,2),"rest",round(rest,2),"total",round(work+rest,2))

print("\nT4 solar still ideal yield kg/m2/day = eta*H*3.6e6/LAM_STILL ; H kWh/m2/day")
for H in (4,5,6,7):
    print(H,*[round(e*H*3.6e6/LAM_STILL,2) for e in (0.2,0.3,0.4,0.6)])

print("\nT5 still area per person for 3 L/day at yield y (L/m2/day)")
for y in (0.5,1.0,2.0,3.0): print(y, round(3/y,1),"m2 per person; 20 people:",round(20*3/y))

print("\nT6 dehydration: mass lost kg for 2,3,5 % of body mass")
for m in (50,60,70,80,90): print(m,*[round(m*p/100,2) for p in (2,3,5)])

print("\nT7 stored water -> days / range. litres; need L/person/day")
for stored,need in ((20,4),(20,6),(40,6),(60,8)): print(stored,need,"days",round(stored/need,1))
print("worked: 6 L/day, 18 L carried, 2 trips? days=",18/6)
print("mass of 1 L water at 20 C: 0.998 kg (std table); 20 L=",round(20*0.998,2))
print("\nWorked A: 400 W, eff 0.8:", round(sweat_l_per_h(400,0.8),3), "L/h; 8h:", round(8*sweat_l_per_h(400,0.8),2))
print("Worked B: H=6, eta 0.3:", round(0.3*6*3.6e6/LAM_STILL,2),"L/m2/day ideal-bound")
