# C01 ch08 arithmetic. Run: python3 -I ch08_calc.py
# Fallout decay rule from ch03: R(t) = R1 * t**-1.2 (t in hours after burst). 1 R ~ 0.01 Gy [UNVERIFIED constant].
def dose(R1, t1, t2, pf=1.0):
    return R1 * (t1**-0.2 - t2**-0.2) / 0.2 / pf
print("== ch03 worked example: R1 = 20.7 R/h = 0.207 Gy/h")
R1 = 0.207
for lab, t1, t2, pf in [("outside hour 5 to 336", 5, 336, 1), ("PF 10 shelter 5 to 336", 5, 336, 10),
                        ("PF 40 shelter 5 to 336", 5, 336, 40), ("outside hour 5 to 48", 5, 48, 1)]:
    print(f"{lab}: {dose(R1,t1,t2,pf):.4f} Gy")
print("== high example R1 = 4.29 Gy/h (ch03 section on exit time)")
R1 = 4.29
for lab, t1, t2, pf in [("outside 6 to 48 h", 6, 48, 1), ("outside 6 to 336 h", 6, 336, 1),
                        ("PF 10 6 to 48 h", 6, 48, 10), ("PF 100 6 to 48 h", 6, 48, 100)]:
    print(f"{lab}: {dose(R1,t1,t2,pf):.3f} Gy")
print("== CDC bands (read this run) vs the examples above")
bands = [(0.3, "mild symptoms possible"), (0.7, "ARS conditions begin"), (1.2, "death possible in some (CDC table)"),
         (2.5, "LD50/60 range low"), (5.0, "LD50/60 range high"), (10.0, "GI syndrome")]
for g, w in bands: print(f"{g} Gy = {g*100:.0f} rad: {w}")
print("== watch windows from exposure day 0")
for lab, d0, d1 in [("prodromal onset", 1/24, 2), ("latent stage 1 to 6 weeks", 7, 42), ("watch to day 60 (LD50/60 convention)", 0, 60)]:
    print(f"{lab}: day {d0:.2f} to day {d1}")
print("== KI age bands and tablet counts (FDA page read 2026-12-04; tablet strengths are common, [UNVERIFIED] for any product)")
for lab, mg in [("adult/pregnant/nursing", 130), ("3 to 18 y", 65), ("1 month to 3 y", 32), ("birth to 1 month", 16)]:
    print(f"{lab}: {mg} mg = {mg/130:.2f} of a 130 mg tablet, {mg/65:.2f} of a 65 mg tablet")
print("== ORS-style water need is in A03 ch 4; only percent body weight loss checked here")
for kg in (10, 20, 60):
    print(f"{kg} kg: 5% loss = {kg*0.05:.1f} kg; 10% = {kg*0.10:.1f} kg")
