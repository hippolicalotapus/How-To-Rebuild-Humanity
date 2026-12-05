"""C07 ch 2: arithmetic for the worked examples. Standard library only.
All inputs marked EXAMPLE are invented to show the method, not data.
HDD18 totals come from calc/ch01_cooling_cost_calc.out.txt (central Alberta, [UNVERIFIED] normals)."""
# 1. Days of food at the present rate. 2,000 kcal/person/day and 3,400 kcal/kg dry grain are ASSUMED, not sourced.
people, grain_kg, kcal_p, kcal_kg = 24, 2400, 2000, 3400
print("food days:", grain_kg * kcal_kg / (people * kcal_p))
# 2. Seed to hold. EXAMPLE sowing rate 100 kg/ha, 1 ha, three sowings (this year + two failed), germination 80% -> sow 25% thicker.
rate, ha = 100, 1
plain = rate * ha
thick = plain * 1.25
print("seed per sowing:", plain, "thickened:", thick, "three sowings thick:", 3 * thick, "three plain:", 3 * plain)
# 3. Fuel. EXAMPLE normal need 20 stacked m3. HDD18 for 0,1,2,4 C cooling.
hdd = {0: 5680, 1: 6045, 2: 6410, 4: 7140}
for dT, h in hdd.items():
    print("cooling", dT, "fuel multiplier", round(h / 5680, 3), "stacked m3", round(20 * h / 5680, 1))
print("fuel short if 15 m3 stacked and dT=2:", round(20 * hdd[2] / 5680 - 15, 1))
# 4. Re-sowing window. 62 days to the usual first frost, 15% margin (ASSUMED).
left = 62
print("usable days:", round(left / 1.15, 1))
# 5. Days of fuel in a stack. EXAMPLE 6 m3 left, burning 0.12 m3/day.
print("days of fuel:", 6 / 0.12)
# 6. Germination: 50 seeds, 38 sprouted.
print("germination %:", 38 / 50 * 100)
