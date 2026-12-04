"""Figures A01-F27..F30 for A01 Ch3 ignition and light. Values recomputed here from the same formulas as
review/calc/a01_ch3_ignition_light_checks.py (parameters copied; see that file for labels REC/ASSUMED)."""
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
matplotlib.rcParams.update({"svg.fonttype": "none", "font.family": "DejaVu Sans", "font.size": 10, "axes.grid": True, "grid.color": "#bbb", "grid.linewidth": 0.5, "axes.edgecolor": "k"})
OUT = "development/illustrations/A01/"
K = dict(color="k")

# ---- F27 illuminance vs distance
fig, ax = plt.subplots(figsize=(7.2, 5))
d = np.logspace(math.log10(0.1), math.log10(2.0), 100)
for n, ls in ((1, "-"), (3, "--"), (6, ":")):
    ax.loglog(d, n/d**2, ls, color="k", lw=1.8, label=f"{n} candle{'s' if n>1 else ''} (1 cd each)")
for E_, lab in ((300, "300 lux: reading, bench work (CIBSE-type tables)"), (100, "100 lux: bedroom general"), (50, "50 lux: moving about, stove tending"), (10, "10 lux: large print only")):
    ax.axhline(E_, color="#555", lw=0.8)
    ax.text(1.95, E_*1.07, lab, fontsize=7.5, ha="right", bbox=dict(fc="white", ec="none", pad=0.5))
ax.set_xlabel("distance from flame to page, d (m)")
ax.set_ylabel("illuminance E = I / d^2 (lux)")
ax.set_title("A01-F27  Light from candles falls with the square of distance", fontsize=10)
ax.legend(loc="lower left", fontsize=8)
ax.set_xlim(0.1, 2); ax.set_ylim(0.1, 1000)
import matplotlib.ticker as mt
ax.set_xticks([0.1,0.2,0.3,0.5,1,2]); ax.xaxis.set_major_formatter(mt.FormatStrFormatter("%g")); ax.xaxis.set_minor_formatter(mt.NullFormatter())
ax.annotate("one candle at 0.30 m = 11.1 lux", xy=(0.3, 11.1), xytext=(0.13, 3.0), arrowprops=dict(arrowstyle="->"), fontsize=8)
fig.text(0.01, 0.01, "Draft. 1 cd per candle is recalled, not measured (measure yours). No reflector. Source: review/calc/a01_ch3_ignition_light_checks.py T2", fontsize=6.5)
fig.tight_layout(rect=(0, 0.02, 1, 1)); fig.savefig(OUT+"A01-F27-candle-illuminance-vs-distance.svg"); plt.close(fig)

# ---- F28 lens margin by month
lat = 53.5
doy = [15, 46, 74, 105, 135, 166, 196, 227, 258, 288, 319, 349]
amb = [-15, -12, -5, 3, 10, 15, 17, 16, 10, 3, -6, -13]
mon = "J F M A M J J A S O N D".split()
sig = 5.670374e-8
def dec(x): return 23.44*math.sin(math.radians(360/365*(x-81)))
def am(e): return 1/(math.sin(math.radians(e)) + 0.50572*(e+6.07995)**-1.6364)
def dni(e): return 1.353*0.7**(am(e)**0.678)
def loss(Ta, h=15.0, eps=0.9, Tc=250):
    T = Tc+273.15; A = Ta+273.15
    return h*(T-A)+eps*sig*(T**4-A**4)
def margin(D, f, e, Ta, flat=False):
    spot = f/1000*0.0093*2
    C = (D/1000/spot)**2
    q = 0.9*0.9*dni(e)*1000*C*(math.sin(math.radians(e)) if flat else 1)
    return q/loss(Ta)
fig, ax = plt.subplots(figsize=(7.2, 5.6))
specs = [("hand magnifier 50 mm, f 100 mm", 50, 100, "-", False), ("same, tinder lying flat", 50, 100, "-.", True), ("objective 50 mm, f 150 mm", 50, 150, "--", False), ("reading glasses +3.5 D (40 mm, f 286 mm)", 40, 286, ":", False), ("reading glasses +2 D (40 mm, f 500 mm)", 40, 500, (0, (1, 3)), False)]
for lab, D, f, ls, flat in specs:
    ys = [margin(D, f, 90-lat+dec(x), a, flat) for x, a in zip(doy, amb)]
    ax.semilogy(range(12), ys, ls=ls, color="k", lw=1.7, label=lab)
ax.axhline(1, color="k", lw=2.2)
ax.text(0.1, 0.62, "margin = 1: absorbed flux equals heat loss at 250 C (no ignition below the line)", fontsize=8)
ax.set_xticks(range(12)); ax.set_xticklabels(mon)
ax.set_ylabel("absorbed flux / heat-loss flux (clear sky, noon)"); ax.set_xlabel("month (15th), Edmonton 53.5 N")
ax.set_title("A01-F28  Sun-lens fire: margin by month and lens", fontsize=10)
ax.set_ylim(0.1, 200); ax.legend(fontsize=7.5, loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=2)
fig.text(0.01, 0.01, "Draft model, not tested. Clear-sky Meinel model, tau 0.9, alpha 0.9, h 15 W/m2K, spot blur x2 (all assumed). Source: a01_ch3_ignition_light_checks.py T6", fontsize=6.3)
fig.tight_layout(rect=(0, 0.03, 1, 1)); fig.savefig(OUT+"A01-F28-sun-lens-margin-by-month.svg"); plt.close(fig)

# ---- F29 ignition attempts and common cause
fig, (a1, a2) = plt.subplots(1, 2, figsize=(8.4, 4.6))
n = np.arange(0, 11)
for p, ls in ((0.3, ":"), (0.5, "--"), (0.7, "-."), (0.9, "-")):
    a1.plot(n, 1-(1-p)**n, ls, color="k", lw=1.6, label=f"p = {p} per attempt")
a1.axhline(0.99, color="#555", lw=0.8); a1.text(0.2, 0.99-0.045, "99 %", fontsize=8)
a1.set_xlabel("attempts (matches, strikes, tries)"); a1.set_ylabel("P(at least one success)")
a1.set_title("attempts needed", fontsize=9); a1.legend(fontsize=7.5, loc="lower right"); a1.set_ylim(0, 1.02)
betas = [0, 0.05, 0.2, 0.5]
f = 0.2
ys = [(1-b)*f**3 + b*f for b in betas]
a2.bar([str(b) for b in betas], ys, color="#999", edgecolor="k")
for i, y in enumerate(ys): a2.text(i, y+0.003, f"{y:.3f}", ha="center", fontsize=8)
a2.set_xlabel("common-cause share beta (all methods fail together)"); a2.set_ylabel("P(all three methods fail)")
a2.set_title("three methods, each f = 0.2 alone", fontsize=9)
fig.suptitle("A01-F29  Ignition: attempts to carry, and why one shared failure beats three tools", fontsize=10)
fig.text(0.01, 0.01, "Draft. p, f and beta are illustrative assumptions, not measurements. Source: a01_ch3_ignition_light_checks.py T5, T5b", fontsize=6.5)
fig.tight_layout(rect=(0, 0.03, 1, 0.94)); fig.savefig(OUT+"A01-F29-ignition-attempts-and-common-cause.svg"); plt.close(fig)

# ---- F30 bow drill time vs load
fig, ax = plt.subplots(figsize=(7.2, 5))
Nn = np.linspace(20, 100, 50)
E_coal = 0.0001*1700*310
def t(mu, N, ret, v=0.75, ratio=0.75): return E_coal/((2/3)*mu*N*ratio*v*ret)
for mu, ret, ls, lab in ((0.4, 0.2, "-", "mu 0.4 (dry, no resin glaze), retention 0.2"), (0.2, 0.2, "--", "mu 0.2 (glazed or resin-wet), retention 0.2"), (0.2, 0.1, ":", "mu 0.2 and retention 0.1 (glazed, and cold or draughty)")):
    ax.plot(Nn, [t(mu, N, ret) for N in Nn], ls, color="k", lw=1.8, label=lab)
ax.axvline(50, color="#777", lw=0.8); ax.text(51, 240, "50 N is about 5 kg of push", fontsize=8)
ax.set_ylim(0, 360); ax.set_xlabel("downward load on spindle, N (newtons)"); ax.set_ylabel("time to heat 0.1 g of dust to 300 C (s)")
ax.set_title("A01-F30  Bow drill: time to a coal against load and friction (order of magnitude)", fontsize=9.5)
ax.legend(fontsize=7.5, loc="upper right", bbox_to_anchor=(1, 0.93))
fig.text(0.01, 0.01, "Draft estimate, not tested. P = (2/3) mu N (Rc/Rs) v; v = 0.75 m/s, Rc/Rs = 0.75, coal energy 52.7 J. Source: a01_ch3_ignition_light_checks.py T8", fontsize=6.3)
fig.tight_layout(rect=(0, 0.02, 1, 1)); fig.savefig(OUT+"A01-F30-bow-drill-time-to-coal-vs-load.svg"); plt.close(fig)
print("figures written")
