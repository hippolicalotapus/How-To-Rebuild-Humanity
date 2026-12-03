"""B02 winter water: snow-melt energy, fuel mass, Gold ice-load. Run: python3 review/calc/B02_winter_water_calc.py"""
L=334.0      # kJ/kg latent heat of fusion of ice (standard physics value, approx)
CI=2.09      # kJ/kg/K specific heat of ice (approx)
CW=4.186     # kJ/kg/K water
def melt_kj(t_snow_c, t_out_c=5.0):
    return CI*(0-t_snow_c)+L+CW*t_out_c
def wood_kg(water_kg, t_snow, eff, hv_mj):  # hv_mj = net MJ/kg as-fired wood (assumed)
    return water_kg*melt_kj(t_snow)/1000/(hv_mj*eff)
print("kJ per kg water from snow, out at 5C")
for t in (-5,-20,-30,-40): print(t, round(melt_kj(t),1))
print("snow volume per litre of water (L) by density kg/m3")
for d in (80,150,250,400): print(d, round(1000/d,1))
print("wood kg per 10 L water (-20C snow), eff x net MJ/kg")
for eff in (0.10,0.20,0.40):
    print(eff,[round(wood_kg(10,-20,eff,hv),3) for hv in (12,14,16)])
print("per-person 4 L/day, -30C, eff .15, 14 MJ/kg:", round(wood_kg(4,-30,0.15,14),3),"kg/day")
# Gold: P = A h^2 ; A=50 psi, P lb, h in -> metric
print("Gold table (A=50 lb/in^2 as quoted by MN DNR page), h cm -> kg")
for h_in in (4,6,8,10,12):
    P=50*h_in**2; print(h_in, round(h_in*2.54,1), P,"lb", round(P*0.45359237))
print("A in kg/cm^2:",round(50*0.45359237/6.4516**1,3)," -> kg/cm^2 per cm^2 of thickness^2 -> P=A*h^2 with h in cm")
A=50*0.45359237/(2.54**2)
for h in (10,15,20,25,30): print(h, round(A*h*h), "kg")
