# D05 Chapter 8: Screw threads, lead screws and screw cutting

Volume D05 Mechanical Engineering and Precision Manufacturing. Chapter status: complete draft, written 2026-12-05 by task T5. Not specialist-reviewed. Not field tested. Numbers marked `[UNVERIFIED]` were not checked against a source in the writing run and are listed in section 21. Every worked number was computed by `manuscript/D05/calc/ch08_calc.py` (output beside it as `ch08_calc.out.txt`; items are cited as S1, S2 and so on).

Cross-references: D05 ch 1 (shop safety, guarding, lock-out), D05 ch 3 (measuring, fits, thread pitch by counting, the screw micrometer), D05 ch 4 (stress area, preload and torque of bolts), D05 ch 6 (belts and clutches on the lathe drive), D05 ch 7 (gear teeth, module and the change-gear train), D05 ch 9 (the lathe that carries the leadscrew), D05 ch 12 (machine log), A07 ch 2 (screw as a machine), D01 ch 11 (making cutting tools), A04 vol 4 ch 2 (forging, hardening). Region: steel and oil behave differently in the cold; section 16 gives the points. The rest is place-independent.

## Purpose and when to use this chapter

A screw turns rotation into a small, countable movement: one turn of a pitch-p screw moves the nut p, and dividing the turn into n parts gives resolution p/n (D05 ch 1 draft). That makes the micrometer, leadscrew, vice, press, jack and bolt. This chapter covers thread forms and geometry (4, 5); taps, dies and hand-cut threads (6, 7); lathe screw cutting with change-gear arithmetic, including the 127/300 ratio that turns a 3 mm leadscrew into 20 threads per inch (8 to 10); lead screws, presses and vices (11, 12); and thread measurement and fits (13). A maker's thread standard beats this chapter. Sections 8 to 10 need a lathe (ch 9); the rest do not.

## 1. Warnings first

1. **A threaded rod turning on a lathe grips.** Guard the leadscrew, chuck and gear train (ch 1 section 9). No cloth, gloves, rings or loose hair. **Never wipe, file or measure a thread while it turns**; stop and lock out first (ch 1 section 11).
2. **The carriage moves at a fixed rate with the spindle.** A tool that reaches the shoulder or chuck crashes and can break gears or throw the work. Fit a carriage stop and keep the speed low (9.1).
3. Disengage the half-nut before clearing a jam; never reverse by hand with the spindle turning.
4. **Chips are sharp and hot.** Eye protection; clear with a brush, with the work stopped.
5. **A press or vice screw stores great force:** 200 N on a 400 mm bar and a 30 × 6 square screw gives about 15 kN (12.1). Guard presses and stand clear of the screw line.
6. **A screw may not self-lock, and self-locking is not safe locking** (11.2). Never put a person or heavy load on a screw; block the load (ch 2).
7. **Taps and dies snap.** Use the right drill, back the tap out every turn, oil it (6.1). Do not handle by the flutes.
8. **Hardening taps** is a fire and burn risk: lid on the quench bucket, eye and hand protection (D01 ch 10).
9. Do not tap or cut frozen steel; it is brittle (16).
10. No lifting hooks, pressure joints, vehicles or weapons here; those need specialist review (ch 2).

## 2. Prerequisites and cross-references

- D05 ch 1 (guards, lock-out), ch 3 (measuring: the vernier, micrometer, thread-pitch counting and the **screw micrometer**, ch 3 section 12), ch 4 (stress area and tightening torque, section 9), ch 7 (gears, tooth counts and mesh rules used for change gears), ch 9 (the lathe).
- The D05 ch 1 draft (`development/D05/...dimensional-control-fits-and-screw-measurement.md`) provides the seed: its section 10 on counting the pitch of a thread (20 threads over 10.0 mm give 0.5000 ± 0.0025 mm), its section 12.2 on the screw micrometer, and its section 20 on change gears, where the ratio 127/300 = 127/100 × 20/60 for 20 TPI on a 3 mm leadscrew is first stated and computed.
- A07 ch 2 for the screw as a simple machine and for efficiency; A07 ch 3 for the trigonometry used for helix angles.
- D01 ch 11 for making cutting tools; D01 ch 10 for hardening.

## 3. Materials, tools and quantities

Running example: **an M10 × 1.5 thread 30 mm long on 10 mm mild steel rod, and a 20 TPI (1.27 mm) thread, on a lathe with a 3 mm leadscrew**.

| Item | Quantity | Notes and substitutes |
|---|---|---|
| Mild steel rod, 10 and 12 mm | 150 mm each | Free-cutting steel if available |
| Lathe with leadscrew and half-nut | 1 | Leadscrew pitch known (3 mm here) |
| Change gears | 1 set | 20 to 100 teeth in steps of 5, plus 127 (8.4), or made (ch 7) |
| 60° threading tool, ground and honed | 1 | High-carbon or high-speed steel (D01 ch 11) |
| Tap and die set, M6 to M16 | 1 | Or make taps (6.3); M10 tap drill 8.5 mm (S1) |
| Pitch gauge, vernier, micrometer, three 0.866 mm wires | 1 each | Section 13 |
| Cutting oil or tallow, files, scriber | small | Never dry-cut |
| Closed guard for gears and leadscrew | 1 | Section 1 |

## 4. Principles

### 4.1 Pitch, lead and thread angle

**Pitch** p is the distance between neighbouring crests along the axis. **Lead** L is the advance in one turn: L = p for a single start, 2p for a two-start thread and so on. A thread of N threads per inch has p = 25.4/N mm (S2): 8 TPI is 3.175 mm; 10 TPI, 2.54; 12 TPI, 2.117; 13 TPI, 1.954; 16 TPI, 1.588; 20 TPI, 1.270; 24 TPI, 1.058 mm. Most threads are **right-hand**: the nut advances away from you when turned clockwise.

The **thread angle** is 60° for the metric (ISO) and unified (UN) forms and 55° for the Whitworth (BSW) form, whose crests and roots are rounded [thread angles from general knowledge, UNVERIFIED]. A flat **square** thread (0° flanks) is the most efficient for a press but is hard to cut and wears; the **trapezoidal** (about 30° included angle) is the usual lead-screw form [UNVERIFIED].

### 4.2 Metric thread geometry

For nominal diameter d and pitch p, the 60° thread has sharp height H = 0.866025 p, and (S1):

- thread depth of an external thread 0.6134 p (rounded root);
- pitch (effective) diameter d₂ = d − 0.6495 p;
- minor diameter d₁ = d − 1.0825 p;
- tapping drill = d − p, leaving about 77 % of full thread depth.

| Thread | H (mm) | Depth (mm) | d₂ (mm) | d₁ (mm) | Tap drill (mm) | Stress area (mm²) |
|---|---|---|---|---|---|---|
| M6 × 1.0 | 0.866 | 0.613 | 5.351 | 4.918 | 5.00 | 20.1 |
| M8 × 1.25 | 1.083 | 0.767 | 7.188 | 6.647 | 6.75 | 36.6 |
| M10 × 1.5 | 1.299 | 0.920 | 9.026 | 8.376 | 8.50 | 58.0 |
| M12 × 1.75 | 1.516 | 1.073 | 10.863 | 10.106 | 10.25 | 84.3 |
| M16 × 2.0 | 1.732 | 1.227 | 14.701 | 13.835 | 14.00 | 156.7 |
| M20 × 2.5 | 2.165 | 1.533 | 18.376 | 17.294 | 17.50 | 244.8 |

The stress areas agree with ch 4 section 9.1 (M12 84.3 mm²). A tap drill of d − p leaves 77 % of thread, which is enough: the last 23 % adds almost no strength and doubles the tapping force [rule from general knowledge, UNVERIFIED]. **A bolt is weakest at the root:** use the stress area, not the plain shank, in any strength check (ch 4).

### 4.3 Inch threads

A 1/2 inch Whitworth thread of 12 TPI has p = 2.117 mm and a depth of 0.6403 p = 1.355 mm; the 60° unified thread at 13 TPI has p = 1.954 mm and a depth of 1.198 mm (S2). **Never mix the two systems on a thread**: a 20 TPI thread and a 1.25 mm thread differ by 1.6 %, which looks like a fit for one turn and jams within a few (section 8.3).

### 4.4 Helix, and how to draw a thread on a bar

A thread is a helix. Wrap a right-angled triangle of paper round a bar: the base is π d, the height is the lead, and the hypotenuse becomes the helix. The lead angle is tan λ = L/(π d): for a 10 mm bar and 1.5 mm pitch, λ = 2.73° (base 31.42 mm; S3); for a 20 mm bar and 2.5 mm, 2.28°; for a 30 mm bar and 6 mm, 3.64°; for a 12 mm bar and 1.27 mm, 1.93°. Scribe along the hypotenuse of a paper strip to mark a thread by hand.

## 5. Matching an existing thread

Record what you make (diameter, pitch, form, date) in the machine log (ch 12). To match an existing thread, **measure before you cut**: count crests over 10 mm or more, p = L/N (ch 3; S2), measure the major diameter, and compare with 4.2 and 4.3. A pitch of 1.27 is 20 TPI, 1.5 probably metric, 1.588 is 16 TPI, 1.814 is 14 TPI. Check the flank angle with a gauge. A one-off odd thread is acceptable if bolt and nut are made as a marked pair.

## 6. Taps and dies

### 6.1 Using a tap

1. Drill the tapping size (S1: M8 6.75 mm, M10 8.50 mm, M12 10.25 mm). Countersink the hole slightly.
2. Start the tap square (check with a try-square), turn half to one full turn forward, then back a quarter to break the chip. Oil. In a blind hole, back out and clear.
3. Use the taper tap first, then the second and plug taps for a full thread to the bottom. For a deep hole in steel, go slowly: tap breakage is the common failure.
4. Do not force: if the effort rises, back off and clean.

### 6.2 Using a die

File a chamfer on the rod end, set the die with its guide on the face, start square with firm pressure for a turn or two, and back off every turn. A solid die cuts the full depth in one pass; an **adjustable die** (split) cuts in two passes, the first at a looser setting. The rod diameter should be about 0.1 to 0.2 mm under nominal [UNVERIFIED] so that the crests are not torn.

### 6.3 Making a tap

1. Turn a tool-steel blank to 10.0 mm, with a shank and a square for the wrench.
2. Cut the thread on the lathe (sections 8 to 10) with a chamfer of 3 to 5 pitches (4.5 to 7.5 mm for M10 × 1.5) at the lead end [UNVERIFIED]; a hand set has taper, second and plug taps with different chamfers.
3. File or mill three or four flutes along the axis, leaving a core about half the minor diameter.
4. Relieve the thread behind the cutting edge by about 0.05 mm with a file [UNVERIFIED].
5. Harden and temper to a straw colour (D01 ch 10) [UNVERIFIED]; test in soft steel with oil.

A tap is no better than the thread cut on it: check the pitch by three wires (13.1) before hardening. A **die** is made by boring a blank to the minor diameter, running a tap through, drilling clearance holes across the threads to form cutting edges, and hardening.

## 7. Cutting a thread by hand

For a wooden screw or rough vice screw, mark the helix with the paper triangle (4.4), file a V groove along it with a three-cornered file and deepen it by passes. Make the nut by tapping a block with a tap made from the screw itself: file flutes into it and harden. Pitch of a hand-cut screw is uneven by about 0.1 mm per turn [UNVERIFIED]; accept it for clamps, not for measuring tools.

## 8. Screw cutting on a lathe

### 8.1 The principle

A lathe cuts a thread by moving the tool along the work by exactly the pitch for each turn of the spindle. The carriage is driven from the **leadscrew** through a **half-nut**; the leadscrew is turned by the spindle through a **train of change gears**. If the leadscrew has pitch L and the thread needs pitch p, then the leadscrew must turn p/L turns for each spindle turn. The gear ratio, driver (spindle side) over driven (leadscrew side), is therefore

**ratio = p / L.**

### 8.2 The 127/300 case: 20 TPI from a 3 mm leadscrew

For a 3 mm leadscrew and 20 TPI (p = 1.27 mm) the ratio is 1.27/3 = **127/300** = 0.423333 (S5). It is not a ratio of any two small gears, because 1.27 is a metric-inch conversion: 5 × 25.4 = 127 exactly, so a **127-tooth transposing gear** converts inch to metric with no error. Written as a compound train it is

127/300 = **127/100 × 20/60** (as given in the D05 ch 1 draft), or equivalently 127/60 × 20/100 or 127/75 × 20/80 (S4 lists the smallest solutions: 20/60 × 127/100, and 20/75 × 127/80). The carriage then moves 3 × 127/300 = 1.27 mm per spindle turn, the 20 TPI pitch (S5). Check by pitch counting (ch 3) on the first pass: 20 crests over 25.4 mm.

Other leadscrew-to-thread ratios (S4), 3 mm leadscrew, driver/driven:

| Thread | Pitch (mm) | Ratio p/L | A one- or two-stage train |
|---|---|---|---|
| M6 × 1.0 | 1.0 | 1/3 | 20/60 |
| M8 × 1.25 | 1.25 | 5/12 | 25/60 or 20/48 |
| M10 × 1.5 | 1.5 | 1/2 | 20/40 |
| M16 × 2.0 | 2.0 | 2/3 | 20/30 |
| 20 TPI | 1.27 | 127/300 | 20/60 × 127/100 |
| 16 TPI | 1.5875 | 127/240 | 20/60 × 127/80 |
| 13 TPI | 1.9538 | 127/195 | 20/60 × 127/65 |
| 11 TPI | 2.3091 | 127/165 | 20/55 × 127/60 |
| 8 TPI | 3.175 | 127/120 | 20/30 × 127/80 |

For a lathe with an 8 TPI (3.175 mm) leadscrew, metric threads need the 127 gear on the other side and inch threads come out simple: 20 TPI is 2/5 (20/50), 16 TPI 1/2, 13 TPI 8/13 (40/65), 11 TPI 8/11, 8 TPI 1:1; 1.0 mm is 40/127, 1.25 mm is 50/127, 1.5 mm is 60/127 (S4).

### 8.3 What happens if you approximate

Using 5/12 (20/48) for a 20 TPI thread gives a pitch of 1.250 mm, 1.575 % short: 0.400 mm over 25.4 mm and 1.575 mm over 100 mm (S6). A 20 TPI nut then locks on the screw after a few turns. Use an approximation only for a single short thread that mates with a screw cut the same way. **For a thread that must mate with a standard part, use the exact ratio.**

### 8.4 The change-gear set and rules

A common set has gears of 20 to 100 teeth in steps of 5 and one 127-tooth gear [UNVERIFIED]; yours depends on the lathe (ch 9). Count teeth, do not trust stamped numbers; check module and bore (ch 7). Set backlash with a paper strip that nips without crushing. An idler changes only the hand of the thread, not the ratio. Guard the train with a closed cover (ch 1) and note the set-up in the machine log.

## 9. Cutting the thread: steps

### 9.1 Setting up

1. **Turn the blank** to the major diameter minus about 0.1 mm; chamfer the end; cut a relief groove at the end of the thread if the thread runs to a shoulder, to give the tool somewhere to leave.
2. **Fit the change gears** for the pitch (section 8.2) and guard them.
3. **Grind the tool** to 60° (check with a template or a screw-pitch gauge) with the tip flat of 0.125 p; the top rake is zero so that the form is true [UNVERIFIED]. Hone the edge.
4. **Set the tool** square to the work with the centre-height set exactly on the centre line and the 60° gauge across the blank.
5. **Set the compound slide** at 29.5° to the cross slide so that the tool cuts on the leading flank only [UNVERIFIED], reducing chatter. Total infeed of the compound is depth ÷ cos 29.5° = 1.149 × the depth (S8).
6. **Speed.** Use a low spindle speed: **60 rpm for M10 × 1.5, 40 for M20 × 2.5, 25 for 30 × 6**, surface speeds of 1.9, 2.5 and 2.4 m/min (S9). The carriage then runs at 90, 100 and 150 mm/min (1.5, 1.67, 2.5 mm/s); a 30 mm thread takes 20, 18 and 12 seconds: enough time to stop, not enough to be careless. These speeds are for hand-ground tools in mild steel [UNVERIFIED].

### 9.2 The passes

1. Bring the tool to touch the work; set the cross-slide dial to zero.
2. Engage the half-nut at the right moment (section 9.3), cut a **scratch pass**, run back, and check the pitch with a rule or gauge: 1.5 mm gives 10 crests in 15 mm.
3. Deepen by small infeed. Total depth 0.920 mm for M10 × 1.5; at 8 passes the **cumulative depths** (S8) following the constant-chip-area rule D√(n/N) are 0.325, 0.460, 0.563, 0.651, 0.727, 0.797, 0.861, 0.920 mm. For M20 × 2.5, 12 passes to 1.533 mm: 0.443, 0.626, 0.767, 0.885, 0.990, 1.084, 1.171, 1.252, 1.328, 1.400, 1.468, 1.533. For M6 × 1.0: 8 passes to 0.613 mm [rule UNVERIFIED]. The first passes are the deepest; the last are 0.03 to 0.06 mm.
4. Apply oil at each pass; run back by reversing the spindle or by opening the half-nut and returning the carriage by hand, never by dragging the tool through the work.
5. **Spring passes**: make two passes at the final depth without feeding in.
6. Try the nut or ring gauge; finish with a light file or die to remove the burr.

### 9.3 Catching the thread (the thread dial)

For the second and later passes the tool must meet the first groove. **If the ratio p/L reduces to a fraction n/q, the half-nut may be closed only at every qth mark** on the thread dial [rule UNVERIFIED]. For the 3 mm leadscrew: 1.5 mm gives 1/2; 1.0 mm gives 1/3; 1.25 mm gives 5/12; 2.0 mm gives 2/3; 20 TPI gives 127/300 (S7), so for the **inch threads on a metric screw close the nut only at one fixed position and then leave it closed**, reversing the spindle to return the carriage. It is always safe to **leave the half-nut closed** and reverse the lathe; then nothing can lose the thread. Withdraw the tool with the cross slide at the end of each pass. This is slower but always right.

### 9.4 Internal threads

Bore to the tapping diameter, cut the thread with a boring bar tool, and feed in with the cross slide reversed in sense. Do not run the tool into a blind bottom: cut a relief groove at the thread end. Check with the bolt.

## 10. Checking a lathe's leadscrew

1. **Pitch:** cut a scratch thread and measure over 25 mm; the error should be under 0.02 mm. 0.01, 0.05 or 0.1 mm per 25 mm becomes 0.04, 0.20 or 0.40 mm over 100 mm of thread (S14).
2. **Temperature:** a steel leadscrew 1 m long grows 58.5 µm for 5 K and 117 µm for 10 K; 0.3 m grows 35 µm for 10 K (S13; α = 11.7 × 10⁻⁶/K [UNVERIFIED]; ch 3 section 9). Let a cold lathe warm before a precision thread.
3. **Backlash** in the half-nut shows as lost motion on reversal: feed in one direction only.
4. **Wear** gives a periodic error: cut at several carriage positions.

## 11. Lead screws and nuts

### 11.1 Making a lead screw

1. Choose the form: **square or trapezoidal** for load, V form for low load. Choose a pitch that gives the resolution you want: a screw micrometer of 0.5 mm pitch with 50 divisions gives 10 µm; 1.27 mm (20 TPI) with 50 gives 25.4 µm; with 127 divisions, 10 µm (S16).
2. Turn the blank straight and true between centres, then cut the thread at a very slow speed with a form tool, as in section 9, taking many shallow passes. For a long screw, use a **steady rest** and cut from the tailstock end toward the chuck to put the work in tension [UNVERIFIED].
3. Straighten and stress-relieve (D01 ch 10).
4. Make the **nut** of bronze or cast iron, long (1.5 d for a load screw), split, or two half-nuts with a take-up screw to remove backlash (section 12).
5. Mount the screw between two bearings with a thrust collar at one end (ch 5) so that the force goes into a bearing, not the thread.

### 11.2 Efficiency and self-locking

For a square thread of mean diameter d_m, lead L and friction coefficient μ, the torque to raise a load F is

T = F (d_m/2) (L + π μ d_m)/(π d_m − μ L),

with efficiency η = F L/(2π T), and the screw is self-locking only if tan λ < μ (S11). For a 30 × 6 square screw (d_m = 27 mm) at 10 kN: μ = 0.15 gives T = 30.1 N m and η = 0.32; μ = 0.10 gives 23.2 N m and η = 0.41; a two-start 30 × 12 screw gives 40.2 N m and η = 0.48; a 20 × 2.5 screw (d_m = 18.75) gives 18.2 N m and η = 0.22 (S11). Add the **collar friction** where the load turns on a collar: with a 15 mm radius and μ = 0.15 it adds 22.5 N m at 10 kN: as much as the thread itself. A trapezoidal flank raises the effective friction by 1/cos 14.5° = 1.033 (0.155 for μ = 0.15). Friction values are [UNVERIFIED].

**Self-locking is not safe locking.** With tan λ = 0.071 and μ = 0.15 the 30 × 6 screw holds a static load, but a shock or vibration can back it out, and a lower μ with oil (0.10) is still above tan λ. Never trust a screw to hold a load over a person (ch 2). **Block the load.**

### 11.3 Nut length and thread strength

For a 20 kN axial load on a 30 mm, 6 mm pitch square nut (d_m 27 mm, thread height p/2 = 3 mm), the flank pressure p_b = F/(π d_m h n) with n = L_e/p threads: (S12)

| Engagement L_e | Flank pressure (MPa) | Shear stress at the root (MPa) |
|---|---|---|
| 20 mm (0.7 d) | 23.6 | 21.2 |
| 30 mm (1.0 d) | 15.7 | 14.1 |
| 45 mm (1.5 d) | 10.5 | 9.4 |

A limit of 10 to 15 MPa on flank pressure for a bronze nut on a steel screw is a common planning figure [UNVERIFIED]; the nut should therefore be at least **1.5 d long** for 20 kN. A steel nut on a steel screw wears fast and needs less pressure.

## 12. Presses, vices and jacks

### 12.1 The force of a screw press

A hand force of 200 N on a 400 mm bar gives 80 N m. For a 30 × 6 square screw with μ = 0.15 and a collar of 15 mm radius with μ = 0.15, the axial force is **15.2 kN**; the frictionless value would be 83.8 kN (S11). The efficiency of the screw is 0.18 of that: the rest is friction. **Friction is the cost of self-locking.** A thrust bearing under the collar (ch 5) multiplies the force.

### 12.2 Differential screws

A differential screw has two threads of pitches p₁ and p₂ on one shaft; one turn advances p₁ − p₂: 1.5 and 1.25 mm give 0.25 mm per turn, a mechanical advantage of about 7540 on a 300 mm handle (S17). It gives fine adjustment, but any slack is multiplied.

### 12.3 Stresses in a vice or press screw

A 25 mm square vice screw with a minor diameter of 20 mm at 15 kN has a tensile stress of 47.7 MPa; with torque 60 N m the shear stress is 38.2 MPa (S18). Combine them in the way of ch 4 section 7. Steel at 250 MPa yield gives a safety factor of about 3 on the tension alone [UNVERIFIED].

### 12.4 Guarding presses

Guard the screw and work space, fit a stop so the screw cannot unwind out of its nut, and block the load of any jack.

## 13. Measuring threads and fits

### 13.1 The three-wire method

Three wires of the best diameter W = p/(2 cos(a/2)) laid in the thread (two on one side, one on the other) give an over-wire measurement

M = d₂ + W (1 + 1/sin(a/2)) − (p/2) cot(a/2),

where a is the thread angle and d₂ the pitch diameter. For 60° this becomes M = D − 1.5155 p + 3 W (S10). Examples:

| Thread | d₂ (mm) | Best wire W (mm) | Over-wire M (mm) |
|---|---|---|---|
| M10 × 1.5 | 9.026 | 0.866 | 10.325 |
| M12 × 1.75 | 10.863 | 1.010 | 12.379 |
| M20 × 2.5 | 18.376 | 1.443 | 20.541 |
| 1/2 in 12 TPI Whitworth (55°) | 11.345 | 1.193 | 13.089 |
| 1/2 in 13 TPI unified (60°) | 11.431 | 1.128 | 13.123 |

Use wires of known diameter (reference rods or drills checked by micrometer, ch 3) and measure at three positions along the thread. The M10 check, 10.000 − 2.273 + 2.598 = 10.325, agrees with the table (S10). **The method gives the pitch diameter**, the controlling dimension of a thread fit; the major diameter is checked by plain micrometer and the pitch by counting.

### 13.2 Fits and pitch counting

Allow clearance on the pitch diameter so the nut turns by hand without rattle. ISO 965 fit tables were **not read**; use go/no-go thread gauges (plug for the nut, ring for the bolt, ch 3 section 14) made from a bolt and nut that fit well, and mark them. Lap a hand-made nut on its bolt with oil and fine abrasive, then clean it well (ch 3). Check pitch by counting: 20 crests over 10.0 mm give 0.5000 mm; 20 TPI has 20 crests over 25.4 mm.

## 14. Worked example: cutting a 20 TPI bolt, 12 mm, 30 mm long, on a 3 mm lathe

1. **Identify.** Pitch p = 25.4/20 = 1.270 mm; depth 0.6134 p (60° thread, the UN form) = 0.779 mm (S2). Blank diameter 11.9 mm.
2. **Gears.** Ratio 127/300 = 127/100 × 20/60: the 127-tooth driver on the spindle side meshes a 100-tooth gear; a 20-tooth gear on the same stud as the 100 meshes the 60-tooth gear on the leadscrew (S5); guard the train. Check: carriage travel per spindle turn is 3 × 127/300 = 1.270 mm (S5).
3. **Speed:** 40 rpm or less. Compound at 29.5°; relief groove at the shoulder end.
4. **Scratch pass:** count crests, expecting 20 over 25.4 mm. If you see 20.3 over 25.4 mm, check the gear count against (S6): an error of 1.575 % shows as 0.4 mm over 25.4 mm.
5. **Passes:** about 8 passes with the cumulative depth rule: 0.779 × √(n/8) = 0.275, 0.390, 0.477, 0.551, 0.616, 0.675, 0.729, 0.779 mm (S19).
6. **Spring passes, try the nut, clean the burr.**
7. **Measure** with the three-wire method (13.1): for a 60°, 20 TPI thread, best wire 0.733 mm; over-wire M on a 12 mm thread = 11.175 + 2.199 − 1.100 = 12.275 mm (S19: d₂ 11.175).
8. **Record** in the machine log: gears, passes, speed, pitch error.

## 15. Failure modes and troubleshooting

| Symptom | Likely cause | Check or fix |
|---|---|---|
| Pitch wrong | Wrong gears or ratio | Recount teeth; recompute p/L; count crests |
| Pitch wanders | Loose half-nut, worn leadscrew, gear backlash | Adjust gib; cut at several positions |
| Double thread, torn flanks | Lost the thread between passes | Leave half-nut closed; reverse |
| Rough crest | Dull or high tool; too fast | Hone; slow down; centre height |
| Chatter | Overhang, loose slide | Shorten; tighten; compound infeed |
| Nut jams after a few turns | Pitch mismatch (20 TPI vs 1.25 mm) | Measure both threads (13.2) |
| Tap breaks | Small drill, no oil, forced | 6.1; drill out |
| Thread strips | Short or soft nut | 11.3; lengthen |
| Screw jack lowers by itself | tan λ > μ | Brake or pawl; block the load |
| Hot nut and screw | No oil; misalignment | Oil; align (ch 5) |

## 16. Cold weather and care

- Cutting oil and tallow stiffen in the cold; warm them. Steel and cast iron are more brittle below about −20 °C [UNVERIFIED]: warm the work before tapping.
- A cold leadscrew contracts: 117 µm per metre per 10 K (S13); let the lathe reach shop temperature (ch 3 section 10).
- Rust ruins a nut: oil the leadscrew, cover it from dust, keep chips out with a brush.

## 17. Maintenance

Daily: guards on, chips cleared with the machine off, leadscrew oiled. Weekly: half-nut and gear backlash. Monthly: pitch over 25 mm, compared with the log (S14). Seasonal: taps, dies and gauges for wear against the master. Yearly: strip the leadscrew and nut, measure wear, replace nuts worn by more than about 0.2 mm [UNVERIFIED].

## 18. Quick-reference table

| Quantity | Formula | Example |
|---|---|---|
| Pitch from TPI | p = 25.4/TPI | 20 TPI = 1.270 mm |
| Metric thread depth | 0.6134 p | 0.920 mm (M10 × 1.5) |
| Pitch diameter | d − 0.6495 p | 9.026 mm |
| Minor diameter | d − 1.0825 p | 8.376 mm |
| Tap drill | d − p | 8.50 mm for M10 |
| Change-gear ratio | p/L | 1.5/3 = 1/2; 1.27/3 = 127/300 |
| 20 TPI on 3 mm | 127/100 × 20/60 | 1.270 mm per turn |
| Compound infeed | depth/cos 29.5° | 1.057 mm for 0.920 |
| Lead angle | atan(L/(π d)) | 2.73° (10 mm, 1.5) |
| Screw torque | F (d_m/2)(L + π μ d_m)/(π d_m − μ L) | 30.1 N m at 10 kN |
| Self-locking | tan λ < μ | 0.071 < 0.15 |
| Three-wire M (60°) | d₂ + 3 W − 0.866 p | 10.325 mm (M10 × 1.5) |
| Leadscrew growth | α L ΔT | 117 µm per m per 10 K |

## 19. Figure list

1. **F-D05-57.** Thread forms: 60° metric and unified, 55° Whitworth, square and trapezoidal, with H, depth and pitch marked.
2. **F-D05-58.** Helix: the paper triangle on a bar, with lead and lead angle.
3. **F-D05-59.** Tap set (taper, second, plug) and a die, with the tap drill.
4. **F-D05-60.** Lathe leadscrew, half-nut and change-gear train, with the 127/300 compound arrangement drawn with tooth counts.
5. **F-D05-61.** Compound slide at 29.5° and the tool form, with the infeed schedule.
6. **F-D05-62.** Thread dial and the catching rule.
7. **F-D05-63.** Lead screw and split nut with take-up, and the thrust collar.
8. **F-D05-64.** Screw press and vice, with the forces on bar, screw and collar.
9. **F-D05-65.** Three-wire measurement, with wire positions and the formula.

## 20. Sources, verification notes and open items

**Sources read in this run:**
- `development/D05/D05-ch1-20261204T070000Z-dimensional-control-fits-and-screw-measurement.md` (section 10 pitch by counting; section 12.2 screw micrometer; section 20, where 127/300 = 127/100 × 20/60 is stated and computed in its script).
- `manuscript/D05/ch03-dimensional-control-fits-and-measuring.md` and `ch04-strength-shafts-fasteners-and-springs.md` (screw micrometer least counts; stress area, preload and torque tables, whose stress areas the script reproduces).
- `manuscript/D05/PLAN.md` row 8.

**No web lookups were made in this run. No standard (ISO 261, ISO 262, ISO 965, ISO 68, BS 84, BS 1580, ASME B1.1) was read.** The thread-form constants (0.6134 p, 0.6495 p, 1.0825 p, 0.6403 p, 0.866025) and the three-wire formula are textbook geometry from general knowledge, re-derived in the script rather than looked up. Friction coefficients, flank pressure limits, cutting speeds, pass schedule, the dial rule and every shop practice are from general knowledge and are marked.

## 21. Open [UNVERIFIED] items and reviewer flags

Flag first: the thread dial rule (9.3); the D√(n/N) pass rule (9.2); cutting speeds, rake and compound angle (9.1); friction coefficients and the claim that the example screws self-lock (11.2); the flank pressure limit (11.3); change-gear set composition (8.4); tap chamfer, relief and temper (6.3); the 77 % thread claim (4.2); the thermal coefficient. Every procedure here is unattempted; cut and fit a trial thread before a working machine depends on it.

## 22. Not covered and sent elsewhere

Gears and gear cutting, including the meshing rules of the change-gear train (ch 7); building the lathe and the leadscrew drive (ch 9); milling, grinding and casting patterns (ch 10); pumps and the Archimedes screw (ch 11, A06); bolts, rivets and springs sizing (ch 4); screw jacks for lifting loads (ch 2); fault-finding method (ch 12).

Chapter status: complete draft, written 2026-12-05 by task T5. Not specialist-reviewed.
