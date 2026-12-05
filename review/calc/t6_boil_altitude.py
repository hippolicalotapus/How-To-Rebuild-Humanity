# T6: reconcile boil-time altitude thresholds. Run: python3 review/calc/t6_boil_altitude.py
FT=0.3048
for name,ft in [("EPA page 'above 5,000 ft'",5000),("CDC page 'above 6,500 ft'",6500)]:
    print(f"{name}: {ft*FT:.0f} m")
print("EPA page also prints '(1,000 meters)' beside 5,000 ft: 1,000 m =", round(1000/FT), "ft")
print("Boiling point drop ~1 C per 300 m: at 1,000 m", round(100-1000/300,1),"C; at 1,500 m",round(100-1500/300,1),"C")
print("Library rule (T6): 3 min above 1,000 m (the lowest figure printed by any source), 1 min below.")
