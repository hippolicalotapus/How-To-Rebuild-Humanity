"""Figures A01-F31..F34 for A01 Ch4B first-aid panels. Values recomputed from the same formulas as
review/calc/a01_ch4b_cold_splint_panels_checks.py (parameters copied; see that file for labels SRC/REC/ASSUMED).
Run from repo root: python3 review/calc/a01_ch4b_make_figures.py"""
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mp
import numpy as np
matplotlib.rcParams.update({"svg.fonttype": "none", "font.family": "DejaVu Sans", "font.size": 10,
                            "axes.grid": True, "grid.color": "#bbb", "grid.linewidth": 0.5, "axes.edgecolor": "k"})
OUT = "development/illustrations/A01/"
M = 70.0

# ---- F31 rewarming rate and break-even insulation
fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4.8))
P = np.linspace(0, 100, 101)
a.plot(P, P*3.6/(M*3.47), "k-", lw=1.8, label="c = 3.47 kJ/kg/K (widely used)")
a.plot(P, P*3.6/(M*2.98), "k--", lw=1.8, label="c = 2.98 kJ/kg/K (2023 calculation)")
a.set_xlabel("net heat gain of the body, W (production + added heat - loss)")
a.set_ylabel("mean body temperature rise, degC per hour")
a.set_title("(a) 70 kg adult: rewarming is slow", fontsize=9.5)
a.annotate("40 W net = 0.59 degC/h\n(3 degC takes 5 h)", xy=(40, 0.593), xytext=(48, 0.25), arrowprops=dict(arrowstyle="->"), fontsize=8)
a.legend(loc="upper left", fontsize=8)
Ta = np.linspace(10, -30, 81)
for Pw, ls, lab in ((60, ":", "60 W (hypothermic, assumed)"), (80, "-", "80 W (resting)"), (120, "--", "120 W (light shivering)")):
    b.plot(Ta, 1.8*(33-Ta)/Pw/0.155, ls, color="k", lw=1.8, label=lab)
b.invert_xaxis()
b.set_xlabel("air temperature around the wrap, degC")
b.set_ylabel("insulation needed to break even, clo")
b.set_title("(b) Whole-body wrap needed to stop net loss", fontsize=9.5)
b.annotate("-20 degC, 80 W: 7.7 clo", xy=(-20, 7.69), xytext=(5, 9.5), arrowprops=dict(arrowstyle="->"), fontsize=8)
b.legend(loc="upper left", fontsize=8)
fig.suptitle("A01-F31  Rewarming speed and the insulation needed to stop the loss", fontsize=10.5)
fig.text(0.01, 0.005, "Draft. Area 1.8 m2, skin 33 degC, 1 clo = 0.155 m2K/W: REC/ASSUMED. Not measured. Source: review/calc/a01_ch4b_cold_splint_panels_checks.py T1, T3", fontsize=6.5)
fig.tight_layout(rect=(0, 0.02, 1, 0.94)); fig.savefig(OUT+"A01-F31-rewarming-rate-and-insulation-needed.svg"); plt.close(fig)

# ---- F32 frostbite bath
fig, ax = plt.subplots(figsize=(7.4, 5))
V = np.linspace(5, 30, 100)
Qf, Qh = 240.55, 108.25
CW = 4.186
for Q, ls, lab in ((Qf, "-", "one foot"), (2*Qf, "--", "two feet in one bath"), (Qh, ":", "one hand")):
    ax.plot(V, 38.5 - Q/(V*CW), ls, color="k", lw=1.8, label=lab)
ax.axhspan(37, 39, color="#ddd", alpha=0.8)
ax.text(5.3, 38.0, "WMS water band 37-39 degC (SRC)", ha="left", fontsize=8)
ax.set_ylim(15, 40)
ax.set_xlabel("bath volume, litres (start 38.5 degC; heat absorbed by thawing only, no top-up, no pail loss)")
ax.set_ylabel("bath temperature after the part has thawed, degC")
ax.annotate("10 L pail, one foot: 32.8 degC\n(plus 3.5 K more from pail loss in 30 min)", xy=(10, 38.5-Qf/(10*CW)), xytext=(13, 24), arrowprops=dict(arrowstyle="->"), fontsize=8)
ax.legend(loc="lower right", fontsize=8)
ax.set_title("A01-F32  Frostbite rewarming bath: size and top-up", fontsize=10)
fig.text(0.01, 0.005, "Draft. Foot 1.0 kg, 50% of tissue water frozen, tissue c 3.3: ASSUMED. Band 37-39 degC and ~30 min: SRC (WMS 2019/2024 excerpts). Source: ...checks.py T5", fontsize=6.5)
fig.tight_layout(rect=(0, 0.02, 1, 1)); fig.savefig(OUT+"A01-F32-frostbite-bath-volume-and-temperature-drop.svg"); plt.close(fig)

# ---- F33 splint lengths + cross-sections
fig = plt.figure(figsize=(11, 5))
ax = fig.add_axes([0.07, 0.12, 0.50, 0.78])
H = np.linspace(1.0, 1.9, 50)
for fr, ls, lab in (((0.72-0.039), "-", "outer leg splint: armpit to ankle"), ((0.47-0.039), "--", "inner leg splint: groin to ankle"),
                    (0.285-0.039, "-.", "knee to ankle (thigh, hip to knee, is within 1 cm)"), (0.146, (0, (1, 3)), "forearm (elbow to wrist)")):
    ax.plot(H, fr*H*100, ls=ls, color="k", lw=1.6, label=lab)
ax.set_xlabel("height of casualty, m"); ax.set_ylabel("segment length, cm")
ax.set_title("(a) Measure the casualty's good limb; this is the check", fontsize=9.5)
ax.legend(fontsize=7.5, loc="upper left")
ax.annotate("1.70 m: outer 116 cm, inner 73 cm", xy=(1.7, 115.8), xytext=(1.05, 95), arrowprops=dict(arrowstyle="->"), fontsize=8)
ax.set_ylim(0, 140)
ax2 = fig.add_axes([0.62, 0.12, 0.36, 0.78]); ax2.set_aspect("equal"); ax2.axis("off")
ax2.set_xlim(0, 14.5); ax2.set_ylim(-5.5, 8.5)
ax2.set_title("(b) Same 140 mm card: flat vs folded", fontsize=9.5)
ax2.add_patch(mp.Rectangle((0.5, 6.4), 14, 0.3, fc="k"))
ax2.text(7.5, 7.2, "flat: 140 x 3 mm, I = 3.2e-10 m4", ha="center", fontsize=8)
ax2.add_patch(mp.Rectangle((4, -2.3), 6, 0.3, fc="k"))
ax2.add_patch(mp.Rectangle((4, -2.3), 0.3, 4, fc="k"))
ax2.add_patch(mp.Rectangle((9.7, -2.3), 0.3, 4, fc="k"))
ax2.text(7, 2.5, "trough: floor 60 mm, walls 40 mm", ha="center", fontsize=8)
ax2.text(7, -3.3, "I = 8.0e-8 m4  =  253 x stiffer", ha="center", fontsize=8.5)
ax2.annotate("", xy=(4, -4.6), xytext=(10, -4.6), arrowprops=dict(arrowstyle="<->")); ax2.text(7, -5.3, "60", ha="center", fontsize=8)
ax2.annotate("", xy=(11, -2.0), xytext=(11, 1.7), arrowprops=dict(arrowstyle="<->")); ax2.text(11.7, -0.2, "40", fontsize=8)
fig.suptitle("A01-F33  Splint length by body height, and why a folded trough works", fontsize=10.5)
fig.text(0.01, 0.005, "Draft. Segment fractions of height and card modulus recalled/assumed, not measured. Source: review/calc/a01_ch4b_cold_splint_panels_checks.py T8, T9", fontsize=6.5)
fig.savefig(OUT+"A01-F33-splint-length-by-height-and-trough-stiffness.svg"); plt.close(fig)

# ---- F34 recovery position panel (plan view stick figures)
fig, axs = plt.subplots(1, 4, figsize=(12, 4.2))
def body(ax, torso=(0, 0, 0, 2.4), head=(0, 3.0), hips=(0, 0)):
    ax.set_xlim(-3.5, 3.5); ax.set_ylim(-4.2, 4.2); ax.set_aspect("equal"); ax.axis("off")
steps = ["1  Kneel beside. Near arm out at\n90 degrees, palm up", "2  Far arm across chest;\nback of hand against near cheek", "3  Far knee up, foot flat;\nhold hand AND knee", "4  Roll toward you. Top knee 90 deg\nto the floor, head back, mouth down"]
for i, ax in enumerate(axs):
    body(ax)
    ax.set_title(steps[i], fontsize=8.5)
    if i < 3:
        ax.add_patch(mp.Ellipse((0, 3.2), 1.2, 1.4, fc="white", ec="k", lw=1.5))
        ax.plot([0, 0], [0.2, 2.5], "k-", lw=3)
        ax.plot([-0.4, 0.4], [0.2, 0.2], "k-", lw=3)
        ax.plot([-0.3, -0.5], [0.2, -3.6], "k-", lw=3); ax.plot([0.3, 0.5], [0.2, -3.6], "k-", lw=3)
        ax.text(-3.2, -4.0, "casualty on back; rescuer on the left", fontsize=6.5)
    if i == 0:
        ax.plot([-0.1, -2.9], [2.2, 2.2], "k-", lw=3); ax.plot([-2.9, -2.9], [2.2, 3.3], "k-", lw=3)
        ax.annotate("", xy=(-1.0, 2.2), xytext=(-1.0, 3.2), arrowprops=dict(arrowstyle="<->")); ax.text(-0.8, 2.8, "90", fontsize=8)
        ax.plot([0.1, 1.5], [2.2, 1.0], "k-", lw=3)
    if i == 1:
        ax.plot([-0.1, -2.0], [2.2, 2.9], "k-", lw=3)
        ax.plot([0.1, 0.9], [2.2, 1.0], "k-", lw=3)
        ax.text(0.2, 4.0, "hand under cheek", fontsize=7.5)
    if i == 2:
        ax.plot([-0.1, -2.0], [2.2, 2.9], "k-", lw=3)
        ax.plot([0.5, 1.4, 1.4], [0.2, -1.2, -3.6], "k-", lw=3)
        ax.text(1.0, -0.2, "knee up", fontsize=7.5)
    if i == 3:
        # on side facing left: simple side view
        ax.add_patch(mp.Ellipse((-2.1, 0.7), 1.2, 1.2, fc="white", ec="k", lw=1.5))
        ax.plot([-1.5, 1.2], [0.3, 0.3], "k-", lw=3)
        ax.plot([1.2, 2.8, 2.8], [0.3, 1.5, 3.3], "k-", lw=3)
        ax.plot([1.2, 2.4], [0.3, -1.9], "k-", lw=3)
        ax.plot([-1.0, -2.3, -2.0], [0.3, -0.9, 0.1], "k-", lw=2)
        ax.text(0.1, 3.4, "top knee ~90 deg,\nresting on floor", fontsize=7.5)
        ax.text(-3.4, 2.0, "head tilted back,\nmouth lowest", fontsize=7.5)
        ax.text(-3.4, -3.9, "recheck breathing every minute", fontsize=7.5)
fig.suptitle("A01-F34  Recovery position, four steps (schematic panel; original Vol 1 Ch4 s6.2). Not for suspected spine injury: log-roll with helpers", fontsize=9.5)
fig.text(0.01, 0.005, "Draft schematic, not to scale; not print-proofed; not clinician-checked. Hand-drawn style by script review/calc/a01_ch4b_make_figures.py", fontsize=6.5)
fig.tight_layout(rect=(0, 0.02, 1, 0.92)); fig.savefig(OUT+"A01-F34-recovery-position-four-step-panel.svg"); plt.close(fig)
print("done")
