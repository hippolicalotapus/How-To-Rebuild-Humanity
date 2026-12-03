"""Draws A01-F03 (draft vs chimney height) and A01-F05 (CO build-up) as monochrome SVG. Uses the same formulas as
a01_stove_chimney_co_checks.py. Run: python3 review/calc/a01_ch4_make_figures.py"""
import math, matplotlib
matplotlib.use("svg")
import matplotlib.pyplot as plt
plt.rcParams.update({"svg.fonttype": "none", "font.family": "sans-serif", "font.size": 10})
OUT = "development/illustrations/A01/"
G, R, MA = 9.80665, 8.314, 0.02896
def draft(H, To, Ti, p=101325.0): return p*MA*G/R*H*(1/(To+273.15)-1/(Ti+273.15))
fig, ax = plt.subplots(figsize=(7, 4.6))
H = [i/10 for i in range(20, 81)]
styles = [(-30, "-", "o"), (-20, "--", "s"), (-10, "-.", "^"), (0, ":", "D"), (15, (0, (5, 1, 1, 1, 1, 1)), "x")]
for To, ls, mk in styles:
    ax.plot(H, [draft(h, To, 150) for h in H], color="k", linestyle=ls, linewidth=1.3, marker=mk, markevery=10, markersize=5, markerfacecolor="white", label=f"Outdoor {To:+d} °C")
ax.axhline(12, color="k", linewidth=0.8); ax.text(3.6, 9.0, "12 Pa line: a figure often quoted as a minimum\nfor wood stoves (UNVERIFIED)", fontsize=8)
ax.set_xlim(2, 8); ax.set_ylim(0, 50); ax.set_xticks(range(2, 9)); ax.set_yticks(range(0, 51, 10))
ax.set_xlabel("Effective chimney height above stove outlet, H (m)"); ax.set_ylabel("Theoretical draft, ΔP (Pa)")
ax.set_title("A01-F03  Theoretical chimney draft, mean flue-gas temperature 150 °C, sea-level pressure", fontsize=9)
ax.grid(True, color="0.7", linewidth=0.5); ax.legend(loc="upper left", fontsize=8, bbox_to_anchor=(0.0, 0.88))
fig.text(0.01, 0.005, "ΔP = 3461 × H × (1/T_out − 1/T_flue), T in K. At 668 m elevation multiply by about 0.92.\nNot a measurement; real draft is lower with a cool or long pipe.", fontsize=7)
fig.tight_layout(rect=(0, 0.06, 1, 1)); fig.savefig(OUT + "A01-F03-chimney-draft-vs-height.svg"); plt.close(fig)
# F05
gen = 5.57*0.02*0.05; V = 40.0
fig, ax = plt.subplots(figsize=(7, 5.4))
T = [i/10 for i in range(0, 81)]
for (ach, ls, mk) in [(0.1, "-", "o"), (0.2, "--", "s"), (0.5, "-.", "^"), (1.0, ":", "D"), (2.0, (0, (5, 1, 1, 1, 1, 1)), "x")]:
    ax.plot(T, [gen/(V*ach)*(1-math.exp(-ach*t))*1e6 for t in T], color="k", linestyle=ls, linewidth=1.3, marker=mk, markevery=16, markersize=5, markerfacecolor="white", label=f"{ach} air changes per hour")
for ppm, txt in [(25, "25 ppm Health Canada 1-h limit"), (70, "70 ppm alarm must sound in 60–240 min"), (150, "150 ppm alarm 10–50 min"), (400, "400 ppm alarm 4–15 min")]:
    ax.axhline(ppm, color="0.35", linewidth=0.7); ax.text(0.12, ppm*1.03, txt, fontsize=7, ha="left", va="bottom")
ax.set_yscale("log"); ax.set_ylim(10, 1500); ax.set_xlim(0, 8); ax.set_xticks(range(0, 9))
ax.set_xlabel("Time since the spill began (h)"); ax.set_ylabel("CO in room air (ppm, log scale)")
ax.set_title("A01-F05  ILLUSTRATIVE CO build-up: 40 m³ room, 5.6 L/h CO leaking in", fontsize=9)
ax.grid(True, which="major", color="0.7", linewidth=0.5); ax.legend(loc="upper center", fontsize=8, bbox_to_anchor=(0.5, -0.17), ncol=3)
fig.text(0.01, 0.005, "C(t) = G/(V·a)·(1 − e^(−a·t)). The 5.6 L/h (1 kg/h smouldering, 2 % CO in flue gas, 5 % spilled)\nis an assumed scenario, not a measurement.", fontsize=7)
fig.tight_layout(rect=(0, 0.06, 1, 1)); fig.savefig(OUT + "A01-F05-co-buildup-in-room.svg"); plt.close(fig)
