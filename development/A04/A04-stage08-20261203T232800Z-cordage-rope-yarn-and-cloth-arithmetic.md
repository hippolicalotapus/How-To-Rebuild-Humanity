# A04 — Cordage, rope, yarn and cloth: strength, twist, holding and budget arithmetic

Additive draft, UTC 2026-12-03. Proposed placement: quantitative companion to original Vol04 Ch5 Sections 3 to 4 (cordage, laid rope, knots) and Vol04 Ch4 Parts C to E (bast fibre, wool and spinning, weaving). Originals untouched. Verification level: **Draft; source-supported at table and excerpt level (manila rope breaking strengths and masses, single-fibre strengths, knot retention in synthetic rope, the capstan law, flax crop yields); calculation-checked arithmetic** (review/calc/a04_cordage_checks.py, 84 checks, output in a04_cordage_checks.out.txt; figures by review/calc/a04_cordage_make_figures.py). **Not specialist-reviewed.** No cord has been twisted, no rope laid, no cord or rope broken, no yarn spun, no cloth woven by the author. All sample breaking loads in Section 7.9 are **invented to show the arithmetic**; they are not measurements. No print proof exists. Scope: cord, rope, yarn and cloth for working and household use. **Nothing here rates a rope for lifting or lowering a person.** Section 14 says what that needs.

Cross-references: Vol04 Ch5 Section 2 (fibre plants, safety with fibre plants), Section 3 (cordage, test log, knots card), Section 4 (laid rope, nets, straps), Section 6.3 (waterproofing); Vol04 Ch4 Parts C (flax, nettle, hemp), D (wool, spinning), E (weaving), G.8 (sinew thread); Vol04 Ch1 Section 5.5 (rawhide and sinew lashing); development/A04/A04-stage02 (energy and heat); development/A04/A04-stage04 (charcoal, drying) for fuel-free drying only; D10 Ch1 (weighing and measuring), development/A01 (food and shelter chapters that use rope, snares and nets); Vol01 Ch5 (snares and fish traps); Vol02 Ch1 and Ch5 (flax, hemp and sheep as crops); Vol06 Ch1 and Ch4 (lifting, well rope, hoists); Figures A04-F12, A04-F13, A04-F14 (development/illustrations/A04/).

## 1. Purpose
The original chapters teach the hand skills: the reverse-wrap, the three-strand lay, the knots card, the frame loom. They give rules for testing (hang weights until it breaks, work at one-fifth, one-tenth for people) and flag the strength figures as uncertain. This chapter supplies the numbers behind the skills so that a crew can plan a job before gathering fibre: how strong a cord of a given thickness should be, how much it should weigh, how many turns per metre to give it, how much longer the strands must be than the rope, how much plant that takes, how many turns of rope round a post hold a given load, what a knot costs, how to turn five test breaks into a working load, and how much yarn a blanket really needs. It also shows where the original's numbers are consistent with published data and where a note is needed.

## 2. Principles
1. **Twist makes a cord, and also costs strength.** Twisting lets short fibres grip each other so the cord carries load along its whole length. The price is that the fibres lie at an angle to the load. For a fibre at angle α to the axis, the fraction of its pull along the axis is cos α, and the fraction of its strength used is at best about cos² α (ideal, ignoring friction). At 25° that is 0.82; at 35° it is 0.67 (Table 7.3). Too little twist and fibres slide past each other; too much and the strength falls. The 20° to 25° range for fine spun yarn is a figure from a secondary page and is **unverified here**; measure your own cord (Section 7.3).
2. **Strength follows cross-section, not diameter.** Doubling the diameter quadruples the area. A published manila rope table gives a best-fit exponent of 1.9 (Section 7.1), not 2, because larger ropes are slightly weaker per unit of area.
3. **A rope is as strong as its weakest few centimetres.** A single fibre has a coefficient of variation of 39 to 77 % in published flax and hemp tests. A rope averages over thousands of fibres, which smooths this, but not defects: a thin spot, a bunched join or a knot decides the failure.
4. **A knot is a bend, and every bend costs strength.** In modern synthetic rope a bowline keeps about 63 % of the rope's strength and a sheet bend about 51 %. Natural-fibre cord has not been measured in the sources used here, so assume the same order of loss until a test says otherwise.
5. **Friction is a lever you can calculate.** Rope round a post holds a load in proportion to e^(μθ). Two turns of rope with friction coefficient 0.25 multiply the hand's pull by 23. This is how one person controls a heavy load, and also how rope is burned through by heat at the post (Section 7.6).
6. **Rope fails at the speed of its stored energy.** A loaded fibre rope stores energy like a spring. When it breaks it releases it as motion at the cut ends (Section 7.10).
7. **Cloth is a yarn budget.** A cloth's mass per square metre is fixed by how many yarns per centimetre, how thick each is (tex) and how much each shortens by weaving over and under (take-up). The yarn needed for any garment or blanket follows by multiplication (Section 7.12). Spinning time follows from yarn length, which follows from tex (Section 7.11).
8. **Moisture and time are the enemies of natural fibre.** Wet-dry cycles, rot and ultraviolet light cut strength. The only defence that does not depend on a published figure is a **reference length kept from each batch** and re-tested on a schedule (Section 11).

## 3. Prerequisites
Read Vol04 Ch5 Section 2 (fibre plants and the safety notes for dogbane and milkweed sap) and Section 14 of that chapter. Be able to weigh a few kilograms to within 0.1 kg and a few grams to within 1 g (D10 Ch1; a steelyard or equal-arm balance you made is acceptable), to measure length with a marked string or rod, and to count turns per 10 cm. Know how to fill a bucket to a mark so that one litre of water is 1 kg. Two people for any load test: one to load, one to watch the line from the side. Know the fibre in your hands: Vol04 Ch5 Section 2 for what to gather and Vol04 Ch4 Part C for retting and breaking.

## 4. Materials (standard condition)
**Fibre.** Bast fibre from flax, hemp, nettle, dogbane or milkweed, prepared as in the original (retted, broken, scutched, hackled); wool, hair or sinew for finer or softer products; basswood or willow inner bark for coarse cord. **Water** for dampening. **Binders** for finished cord: tannin tea, tallow, beeswax or pine tar (original Section 3.5). **Weights**: water in graduated buckets, grain sacks of known mass, stones weighed on your balance. **A strong dry beam or a lever** for tests (Section 5).

## 5. Tools and how to make them (no purchase, no "obtain a part")
Nothing below is bought. Every item is made from wood, stone, bone, salvaged nails or the fibre itself.
1. **Spinning hook.** A bent nail, a forked twig, or a hardwood peg 12 to 15 cm long with a notch cut near the tip so the fibre cannot slip. Fitted to a crank (a bent branch or a stick through a flat board) it turns by hand. **Check**: it must turn freely without wobbling; lash it to the crank with rawhide wet-wrapped.
2. **Three-hook crank and post.** A post 1.5 to 2 m tall set a third of its length in the ground and packed with stone. Three pegs or nails driven into a board lashed across the top, spaced about 8 cm apart, each turning freely in its hole (drill with a heated nail or burn through and clean). A single shared handle is made by joining the three shafts with a wooden plate. Original Section 4.1 describes the function; this chapter does not change it.
3. **Top.** A hardwood cone 15 to 20 cm long with three grooves, each groove about one strand diameter wide, smoothed with sand. A beechnut-sized wooden cone is enough for 6 mm strands.
4. **Sled.** A flat board loaded with 10 to 20 kg of stones, with a hook at its centre, that slides along the walk as the rope shortens.
5. **Water-bucket scale for load tests.** A bucket marked inside at each litre (fill from a 1 L measure whose volume you checked on your balance: 1 L of clean water weighs 1 kg). Plus a rigid loop of rope or a hook to hang the bucket from the cord under test.
6. **Test lever (optional, for larger cords).** A straight spruce or pine beam 50 mm thick by 100 mm deep (on edge), 2.8 m long, pivoted on a strong pin or peg 0.25 m from one end. The cord under test hangs from the short end and the bucket from the long end 2.5 m from the pivot, giving a lever ratio of 10 (Section 7.9). **Check the pin and the post on a trial before every use.**
7. **Netting needle and mesh gauge** (original Section 4.3), **drop spindle and distaff** (original Part D), **flax brake and hackles** (original Part C): unchanged. A spindle whorl of fired clay or stone, 30 to 50 g, is enough for coarse yarn; the clay chapter (A04-stage05) gives the firing.
8. **Marking rod for twist counts.** A flat stick with a notch every centimetre and a bold mark at 10 cm, used to count turns per 10 cm (Section 7.3).

## 6. Substitution rules
- No flax or hemp: nettle stems (late summer), dogbane or milkweed stems after frost, willow or basswood bark, cattail or sedge leaves. Each has a different strength; **test every batch** (original Section 3.4).
- No hook: a forked twig, a bone point or a strong thorn; a nail is better.
- No crank: a hand-turned stick through a hole in a flat board, held in the lap while a helper holds the strands.
- No wheel: one-person rope walk by hand: spin each strand walking backwards (original Section 4.1) and lay with hand-turned top.
- No yarn or cord: strips of salvaged cloth 3 to 5 cm wide, rolled and braided, are a last resort for lashings (Section 8.4). **Never use them for anything that carries a person.**
- Weighing and measuring: where no balance exists, the cord is tested against water or sack loads whose mass you know from volume (water) or from a counted number of equal sacks of grain whose average mass was found earlier by weighing.

## 7. Calculations with worked examples
Notation: d diameter (mm), F breaking load (kN or kgf), σ stress (MPa), α twist angle at the cord surface, t turns per metre, ρ density, φ fill fraction (area of fibre / area of the circle), μ friction coefficient, θ wrap angle (radians). 1 kgf = 9.80665 N.

### 7.1 What a good fibre rope does: a published benchmark (Table 7.1)
Commercial 3-strand manila (abaca) rope is the best-documented natural-fibre rope. A published secondary table (Engineering ToolBox, read 2026-12-03; the lineage is the US government master specification for manila rope, NIST Circular 324, **not read here**) gives minimum breaking strength and mass per metre for diameters 5 to 48 mm. Selected rows, with columns computed by the script:

| d (mm) | Minimum breaking strength (kN) | Mass (kg/m) | Nominal stress (MPa, force / circle area) | Rope density (kg/m³) | Fill φ of the circle (at 1,500 kg/m³ fibre) | Stress on the fibre area (MPa) |
|---|---|---|---|---|---|---|
| 6 | 2.4 | 0.027 | 84.9 | 955 | 0.64 | 133 |
| 10 | 5.4 | 0.056 | 68.8 | 713 | 0.48 | 145 |
| 12 | 10.6 | 0.104 | 93.7 | 920 | 0.61 | 153 |
| 18 | 21.6 | 0.237 | 84.9 | 931 | 0.62 | 137 |
| 24 | 36.0 | 0.382 | 79.6 | 844 | 0.56 | 141 |
| 36 | 74.1 | 0.848 | 72.8 | 833 | 0.56 | 131 |
| 48 | 120.0 | 1.52 | 66.3 | 840 | 0.56 | 118 |

Reading (script section 1):
- **Break load rises as d^1.9** over the whole table (two independent regression routes agree to 1e-9). Doubling the diameter multiplies the break load by about 3.8, not 4. The original's statement (Section 3.4) that "strength rises much faster than thickness" holds, with this refinement.
- **Rope density is 700 to 1,000 kg/m³** against a fibre density of about 1,500; a rope is 50 to 64 % fibre by area. Use φ = 0.5 to 0.6 for a well-made rope and 0.45 for hand-twisted cord with gaps (assumed).
- **Stress on the fibre area is 118 to 153 MPa**, which is about **0.3 of the single-fibre strength** of 400 to 600 MPa reported for flax and hemp at 10 to 25 mm gauge. A rope uses about a third of its fibre's strength; the rest is lost to twist angle, uneven load sharing and gaps.
- Rows are rounded in the source (mass to 0.001 kg/m), so the fill column wobbles by several per cent. The pattern is real; individual cells are not exact.
- **The same table's "safe load" uses a factor of 12** (12 mm: 0.88 kN, or 90 kgf, for a 10.6 kN rope). The original (Section 3.4) works at one-fifth of the breaking load for general use, which is 2.4 times the commercial safe load. See correction note C-A04-CD-1.

### 7.2 What to expect from hand-made cord
A hand-made cord has no published rating (original Section 3.4). The benchmark gives a ceiling for planning, not a rating:
1. Take the manila break load for the same diameter as 100 %: 6 mm → 2.4 kN (245 kgf); 3 mm → by d² from the 6 mm value 0.60 kN (61 kgf).
2. A well-spun, well-twisted bast cord might reach a good fraction of that; a first-week cord may reach 40 % or less (**both fractions are guesses; unverified**). For 3 mm: **24 to 61 kgf**.
3. This brackets the original's "tens of kilograms" for 3 mm dogbane or nettle cord. The statement is consistent with the benchmark; it is still **[UNCERTAIN; test]** until you measure.

Worked example: you intend to make 6 mm cord for a bucket rope. Manila reference 245 kgf. A 40 % cord breaks at about 98 kgf; at the original's 1/5 that is about 20 kgf working, and at 1/10 about 10 kgf. A 10 L bucket of water weighs 10 kgf, plus the bucket: a cord at 40 % quality is not suited to a bucket on the original's own 1/10 rule if anyone leans over the well. A 10 mm cord (exponent 1.9 from 6 mm: (10/6)^1.9 = 2.64 times) breaks at about 259 kgf at the same quality and is the sensible choice. **This is arithmetic from a benchmark, not a rating; the test of Section 9.1 decides.**

### 7.3 Twist: angle, turns per metre and a counting rule (Table 7.3)
For a cord of diameter d with t turns per metre, a fibre on the surface follows a helix of angle α to the axis with

 tan α = π d t

(Figure A04-F12: unroll one turn into a right triangle, base π d, height 1/t.) The fibre on the surface is longer than the cord by 1/cos α. The ideal strength factor is cos² α. The script (section 2) prints:

| α (°) | cos² α | 1/cos α | t at d = 3 mm (turns/m) | t at d = 6 mm | t at d = 12 mm |
|---|---|---|---|---|---|
| 10 | 0.970 | 1.015 | 18.7 | 9.4 | 4.7 |
| 15 | 0.933 | 1.035 | 28.4 | 14.2 | 7.1 |
| 20 | 0.883 | 1.064 | 38.6 | 19.3 | 9.7 |
| 25 | 0.821 | 1.103 | 49.5 | 24.7 | 12.4 |
| 30 | 0.750 | 1.155 | 61.3 | 30.6 | 15.3 |
| 35 | 0.671 | 1.221 | 74.3 | 37.1 | 18.6 |
| 40 | 0.587 | 1.305 | 89.0 | 44.5 | 22.3 |

Worked example (counting rule): you want about 25° on a 3 mm cord. t = tan 25°/(π × 0.003) = 49.5 turns per metre, or **5 turns per 10 cm**. Check: five turns per 10 cm gives α = atan(π × 0.003 × 50) = 25.2°. Lay the marking rod beside the cord and count the visible turns of one ply. Fewer than 4 turns per 10 cm on 3 mm cord is too soft; more than 7 is hard and kinky (α above 33°).

**What this table does not say.** The cos² α factor is a simple model that assumes fibres of infinite length and no friction. Real yarn is made of short fibres and its strength first rises with twist (friction between fibres) and then falls (angle). The optimum for spun staple yarn is quoted at 20° to 25° on a secondary page; that is **unverified**. Use the table to set a starting twist and a counting rule, and find the best twist for your fibre by testing three batches (Section 9.1 step 5).

**Take-up.** Twisting shortens the cord: the fibre in a metre of cord is about 1/cos α long (1.10 m at 25°). A two-ply cord is made of plies each twisted one way, then wrapped the other way; each step takes up length, so a metre of two-ply cord uses about 1.2 to 1.3 m of fibre length (assumed; measure on the first cord).

### 7.4 Laid rope: strand length, lay pitch and why the strands must be longer (Table 7.4, Figure A04-F12 right)
Three equal round strands that touch have centres on an equilateral triangle. If each has diameter ds, the circle through the outside is D = ds (1 + 2/√3) = **2.155 ds**, the strand axes lie on a circle of radius ds/√3 = **0.577 ds**, and the strands fill 3/2.155² = **64.6 %** of the circle D. Compare the manila fill of 0.56 to 0.64 (Table 7.1): consistent with some flattening and fibre voids.

If the lay pitch (length of one full turn of a strand round the rope) is P = k D, the strand axis follows a helix of radius R = ds/√3 and its length per length of rope is √(P² + (2πR)²)/P. The script gives:

| Pitch P | Strand length / rope length | Strand-axis angle |
|---|---|---|
| 3 D | 1.147 | 29.3° |
| 4 D | 1.085 | 22.8° |
| 5 D | 1.055 | 18.6° |
| 6 D | 1.039 | 15.7° |

(Pitches of 3 to 6 D are **assumed**; 4 D is taken as the planning value. Measure yours from the first rope: count turns of one strand over a metre.)

**Rope-walk planning.** Strand length before laying = rope length × (lay take-up) × (strand twist take-up). For 20 m of rope at P = 4 D and strand twist 25°: 20 × 1.085 × 1.103 = **23.95 m** (script section 3). Add 5 % for knots at the hooks and handling: about **25 m of strand per 20 m of finished rope**. The original (Section 4.1) gives no strand allowance; a crew that spins strands of exactly 20 m would produce a rope only 16 to 17 m long. See correction note C-A04-CD-5.

**Balance.** The strand is twisted one way (clockwise in the original, "Z") and laid the other (anticlockwise, "S"). When the lay is formed, the twist the strands lose by laying should roughly match what they gain; if the rope curls or kinks, the strand twist was too high or too low relative to the lay. Fix by adjusting turns on the crank, not by tightening harder (original Section 4.1 mistakes list).

### 7.5 Fibre budget and plant area (Table 7.5)
Mass of cord per metre: m = ρ φ π d²/4. With ρ = 1,500 kg/m³ and φ = 0.6:

| d (mm) | g per metre | kg per 100 m | at φ = 0.45 (g/m) |
|---|---|---|---|
| 3 | 6.4 | 0.64 | 4.8 |
| 6 | 25.4 | 2.54 | 19.1 |
| 12 | 101.8 | 10.2 | 76.3 |

Manila 6 mm is 27 g/m in the benchmark table, against 25.4 here: consistent.

**From plant to cord (flax example).** A published 2024 European fibre-flax crop gave about **6.6 t of straw and 1.3 t of long fibre per hectare** (Alliance Flax-Linen-Hemp observatory, read 2026-12-03). Long fibre is therefore 19.7 % of straw; a fibre-flax data sheet gives 17 to 25 %. Using the long-fibre share only (tow, the short remainder, adds some more):
- 100 m of 6 mm cord, 2.54 kg of fibre, needs 12.9 kg of straw, which on 6.6 t/ha is **19.6 m²** of crop.
- One kilometre: about 196 m². One hectare of fibre flax gives about 51 km of 6 mm cord at φ = 0.6.
These are **European fibre-flax yields on tuned varieties**. Saskatchewan oilseed flax has been measured with 2 to 30 % fibre content depending on year and site (University of Saskatchewan excerpt). Oilseed flax is what the original Part C expects to use in Alberta ("shorter stems but usable linen"). **Plan on a quarter of the above (a conservative guess, unverified) until your own plot is weighed.** Nettle and dogbane yields are **not given in any source consulted**; weigh your first cutting.

**Time.** The original gives no hours for cord-making. Assume (unverified) 1 to 2 metres of 3 mm two-ply cord per minute once the fibre is prepared; 100 m is then about 1 to 2 hours of twisting, plus preparation, which is much longer.

### 7.6 Rope round a post: the holding ratio (Table 7.6, Figure A04-F13)
For a rope wrapped through angle θ round a fixed round post, the tension on the load side T_load and on the hand side T_hold obey

 T_load = T_hold × e^(μθ), with θ = 2π × (number of turns).

Friction μ between fibre rope and wood is about 0.25 in one textbook-style example; **the usual 0.15 to 0.35 band is assumed and unverified**, and it falls with wet, greasy or frozen surfaces and with a hard-laid slippery rope. The ratio e^(μθ):

| Turns | μ = 0.15 | μ = 0.25 | μ = 0.35 |
|---|---|---|---|
| 0.5 | 1.6 | 2.2 | 3.0 |
| 1 | 2.6 | 4.8 | 9.0 |
| 1.5 | 4.1 | 10.6 | 27.1 |
| 2 | 6.6 | 23.1 | 81.3 |
| 3 | 16.9 | 111.3 | 733 |

Worked example (lowering): lower a 100 kg load (981 N) while holding 15 kg (147 N). Needed ratio 6.67. Turns = ln 6.67/(2π × 0.25) = **1.21 turns**. Take 2 turns for margin: the hold falls to 981/23.1 = 42 N (4.3 kg) and the rope will not slip at all unless you pull. If the real μ is 0.15, two turns give a ratio of 6.6 and you hold 15 kg: **still holds, but with no margin**. Test with a known weight first (Section 9.3).

**Heat.** At a post, the energy lost is the force difference times the sliding speed. At 0.5 m/s with a 981 N load and 147 N hold, 834 N × 0.5 m/s = **416 W** is dissipated in the rope surface and the post. Over a long lowering, a small contact area on a hard post burns the rope. Use a smooth, wide, green-wood post, spread the turns apart, wet the post only if you know the rope will not freeze, and **never wrap rope round a hand or arm**.

### 7.7 The trucker's hitch with friction (original Section 3.8)
The original calls the trucker's hitch "about 3:1 in theory, less with friction." A simple model counts three rope segments pulling the load, each reduced by friction at 180° bends of factor k = e^(−μπ):

 MA = 1 + k + k².

At μ = 0 the model gives 3.00. At μ = 0.15 it gives **2.01**; at 0.20, **1.82**; at 0.30, **1.54** (script section 5). A hitch that gives half the theoretical advantage is normal. The model is a teaching tool and **has not been checked against a real hitch**; the friction values are assumed.

### 7.8 Knots and factors of safety (Table 7.8)
Published tests of modern synthetic rope give knot efficiencies (strength with the knot as a percentage of the rope without it): bowline 52 to 63 %, sheet bend 50 to 61 %, overhand loop 46 to 61 %, figure-eight loop 63 to 80 % (mountainguides.com three-diameter test; Acta Physica Polonica A 138 review; read as excerpts 2026-12-03). **No natural-fibre figures were found.** The original says a knot can cut strength "by a third or more [UNCERTAIN]"; the synthetic data say a **third to a half**. Natural cord that has been softened by moisture may bend and kink differently; **test the knot you will use** (original already says so).

Combining the rules: the working load is the lowest of the test breaks times the knot factor divided by the safety factor.

| Case | Rule | Number for a minimum of 87 kgf (invented sample, Section 7.9) |
|---|---|---|
| General use, straight pull, no knot | min ÷ 5 | 17.4 kgf |
| General use, bowline (0.63 assumed) | min × 0.63 ÷ 5 | 11.0 kgf |
| General use, any knot (0.5 assumed) | min × 0.5 ÷ 5 | 8.7 kgf |
| Where failure could kill (original) | min ÷ 10 | 8.7 kgf |

The last two rows give the same number: assuming a knot costs half, **one-fifth of a knotted cord is one-tenth of the straight cord**. The original's 1/10 rule for people is then a knot allowance and no more; it carries no extra reserve for wear, shock, moisture or ageing. See Section 14.

**Where the commercial table stands.** Manila "safe load" in the benchmark uses a safety factor of 12 on a new, dry, professionally spun rope used straight. Home-made cord from wild fibre, with knots, in a wet climate, should be lower than that of manila, not higher. The original's 1/5 should therefore be read as **a ceiling for tested, dry, new, short-term static loads on a straight pull**, not as a general working rule. See C-A04-CD-1.

### 7.9 A test and what to do with it
**Test protocol.** Make at least five samples from the same batch, same length and construction. Tie each to the beam or lever with the knot you will use in service. Load slowly by adding water, one litre at a time, to the bucket, until it breaks. Weigh or measure the total hanging mass (bucket plus water, litres × 1 kg). Record the break load in kgf in the log (Section 15).

**Lever rig.** For loads above what a bucket can hold, use the lever of Section 5 item 6. Ratio R = long arm / short arm = 2.5/0.25 = 10. Rope force F = W × R. To break a 2 kN (204 kgf) cord needs only 20.4 kg on the long arm (about 20 L of water). Bending stress at the pivot: M = F × a = 2,000 N × 0.25 m = 500 N·m; section modulus of 50 × 100 mm on edge = 83,333 mm³; stress = **6.0 MPa**. If spruce of 40 MPa bending strength is assumed (**unverified**), the margin is 6.7. **Check that the pivot pin and its support can carry twice the rope force plus the weight.**

**Worked example (invented data).** Five 6 mm cords break at 96, 108, 87, 118 and 101 kgf.
- Mean = **102.0 kgf**. Squares of deviations from the mean: 36, 36, 225, 256, 1 → sum 554 → variance 554/4 = 138.5 → **sample SD 11.77 kgf** → CV 11.5 %.
- Minimum = **87 kgf**.
- Working load (1/5 of minimum) = **17.4 kgf**; with 1/10, **8.7 kgf**.
- Retirement threshold (original: less than half of the reference break) = **51 kgf**; hold a reference length from this batch for retests.
- The mean of five has a standard error of 11.77/√5 = **5.3 kgf**; five samples constrain the mean to roughly ±10 kgf (two standard errors). The **minimum** of five is a poor guide to the true weakest point of a long rope, so keep the original's 1/5 and 1/10 factors on the minimum, not the mean.
- Compare with the benchmark: the mean is 0.42 of manila of the same diameter (245 kgf). Good for a first batch (the guess of 40 % above), but **these numbers are invented, not measured**.

### 7.10 Stored energy and snap-back
A rope loaded to break stores E ≈ ½ F_break × extension. For a 12 mm manila-quality rope with F = 10.6 kN, 10 m long and an **assumed** extension at break of 8 % (0.8 m): E = ½ × 10,600 × 0.8 = **4.2 kJ**, equal to a 42 kg mass dropping 10 m. At one-fifth of the break load the stored energy is 1/25 of that (the load is 1/5 and so is the extension), about **170 J**: still enough to injure. A broken rope end moves in the direction of the load. Stand outside the line of the rope, wear eye protection, and have the test load fall onto padding.

### 7.11 Yarn count, spinning hours and fleece (Table 7.11)
**Tex** is the mass in grams of 1,000 m of yarn (a standard textile unit). A yarn of T tex has 1,000,000/T metres per kilogram. Examples (script section 7):

| Tex | m per kg | Hours per kg at 0.5 m/min | at 1 m/min | at 2 m/min | at 4 m/min |
|---|---|---|---|---|---|
| 100 | 10,000 | 333 | 167 | 83 | 42 |
| 200 | 5,000 | 167 | 83 | 42 | 21 |
| 400 | 2,500 | 83 | 42 | 21 | 10 |
| 800 | 1,250 | 42 | 21 | 10 | 5.2 |

The original says 1 kg of yarn for a blanket takes "20 to 100 h" to spin. At 400 tex that is **0.42 to 2.1 m/min**, a plausible hand-spindle range for coarse yarn (assumed, not timed). Finer yarn takes proportionally longer: halving the tex doubles the hours for the same mass. **Spinning speed is a measured quantity**: time yourself for 30 minutes on your first yarn and record (Section 15).

**Greasy to clean.** Wool loses mass in scouring; published clean yields run **40 to 70 %** of greasy mass (secondary excerpts), with 65 % given as the ideal for fine wool. Add about 10 % for carding and spinning loss (**assumed**). For 1.15 kg of yarn: greasy fleece 1.95 kg at 65 % yield, **2.54 kg at 50 %**. The mass of a greasy fleece is **not given in any source consulted**; weigh yours.

### 7.12 Cloth: yarn per square metre and a blanket (Table 7.12)
For plain weave with e warp ends per cm, p picks per cm, yarn count T tex and take-up c (fractional extra yarn length because it goes over and under):

 areal mass (g/m²) = (e + p) × 100 × (1 + c) × T / 1,000.

Worked examples (take-up c = 10 % assumed):
- e = p = 3 per cm at T = 400: (6 × 100 × 1.10 × 400)/1,000 = **264 g/m²**.
- e = p = 4 per cm at T = 570: **501.6 g/m²**, close to the original's blanket (1 kg for 2 m², 500 g/m²).
- For 500 g/m² at 4 + 4 per cm the yarn must be **568 tex**.

So the original's blanket needs a **coarse, closely woven** yarn: 570 tex, which is 1,000,000/570 = 1,754 m of yarn per kilogram. The yarn in 1 m × 2 m of cloth is 2 m² × 501.6 g/m² = **1.003 kg**. With 15 % extra for loom waste and the warp tail (**assumed**), the budget is **1.154 kg**, about 2,025 m of 570 tex. At 1 m/min that is 33.7 hours of spinning (the original's band is 20 to 100 h).

Cross-check by parts (script section 7). Warp: 400 ends across 1 m, each 2.0 m × 1.10 plus 0.4 m for loom waste = 2.6 m, so 400 × 2.6 × 0.570 = **593 g**. Weft: 800 picks (4 per cm over 2 m of cloth), each 1.0 m × 1.10 = 880 m × 0.570 = **502 g**. The parts add to 1.094 kg, 5 % below the 1.154 kg rule; use the larger figure for planning, because loom waste is usually more than 0.4 m on a first warp.

The original's "(~1 kg yarn)" is the cloth without waste; correction note C-A04-CD-7 adds the waste allowance and the yarn count.

## 8. Methods by operating condition

### 8.1 Standard: tested cord and rope from prepared bast or wool
Prepared fibre (Section 4), a crank and post, a rope walk of 30 m or more, a bucket scale and a test lever. Make a batch, test five samples with the knot you will use, set the working load by Section 7.8, mark every rope with a tag carrying batch number and working load, keep a reference length. Retest the reference every season (Section 11).

### 8.2 Resource-constrained: hand-twisted cord from wild fibre, no rope walk
Reverse-wrap cord by hand (original Section 3.2) in lengths of 1 to 3 m, tested on a bucket scale only. Join lengths with the short splice. Rate only for non-critical uses (snares, lashings, tie-downs of loads you can see) at one-fifth of the minimum break of five samples. **No lifting of people, no well rope over a person.** Make two-ply cord to the counting rule of Section 7.3 (5 turns per 10 cm for 3 mm, 2.5 per 10 cm for 6 mm). Rope lengths over 3 m: use the rope walk of Section 8.1 or make several shorter lengths and splice.

### 8.3 Emergency: rope needed within hours (lashing a shelter, hauling out a vehicle, a load to move)
Use salvage first: nylon or polyester rope, parachute cord, straps (original Section 3.6). Where none exists, **braid** strips of cloth 3 to 5 cm wide or twist bark or grass strands (cattail, sedge, willow bark) into three-strand rope to the geometry of Section 7.4. Test one sample to destruction on a bucket scale before relying on the rope for anything. Use at one-tenth of that break load. **The safety factor is a stand-in for the many tests that you cannot do.** For lowering or securing a load over a person or in a fall, do not use improvised rope; use another way (ramp, cribbing, blocks).

### 8.4 Last resort: no tested cord, no time, life at stake
Anything that holds is better than nothing only if the load is certain to be small and the failure is not harmful: lashing a splint, hanging a light curtain, tying down a tarp in wind. For rescue lowering or hauling a person, only use salvage rope of known manufacture in good order; if there is none, do not rely on improvised cord for the person; use the hand-to-hand chain, a stretcher on poles, or wait. The consequence of inaction is delay and the consequence of failure is a second casualty. State both aloud before choosing.

## 9. Steps

### 9.1 Making and testing a cord batch
1. Prepare fibre as in the original Section 2.3 and Vol04 Ch4 Part C; weigh a bundle for each sample (Section 7.5 gives the target: 25 g per metre for 6 mm cord).
2. Make five equal cords of 1.5 m by the reverse-wrap (original Section 3.2), counting turns per 10 cm to the rule of Section 7.3.
3. Measure diameter at five points of each cord (average) and weigh the cord on the balance. Record mass per metre.
4. Tie each in a loop through the beam and a bucket hook, with the knot you will use.
5. If you are comparing twist: make three batches at three turn counts (for 6 mm: 2, 2.5 and 3 turns per 10 cm). Test five of each. Keep the twist with the highest minimum, not the highest mean.
6. Load the bucket in litre steps; record the break load; weigh the hanging mass.
7. Compute mean, SD, minimum (Section 7.9). Set working load and retirement threshold. Tag the batch.
8. Keep two reference lengths of 1.5 m, wrapped in cloth, stored dry, out of light.

### 9.2 Laying a three-strand rope (original Section 4.1, with the lengths added)
1. Choose the finished length L (m). Strand length = 1.25 × L as the first guess (Section 7.4).
2. Spin three strands to equal length and thickness (original Section 4.1 steps 1 to 2), 25° twist, clockwise, each held under tension.
3. Set the three strands on the hooks, join the far ends on the sled hook and set the top between them near the sled.
4. Turn the crank clockwise; the strands twist harder, and the lay forms behind the top. Walk the top toward the crank at the rate the lay forms.
5. When the rope reaches the crank end, whip both ends.
6. **Measure and record** the finished length, diameter, mass per metre and lay pitch (count one strand over 1 m). Correct the strand-length factor for the next rope.

### 9.3 Holding and lowering with a post
1. Choose a smooth round post of at least 15 cm diameter, set deep, free of splinters.
2. Run a trial with a known weight (a sack of 20 kg) and count the turns that hold with a comfortable hand pull.
3. For loads you will lower, set turns to hold with ¼ of the planned pull and add one extra turn.
4. Work in pairs: one lowers, one watches the load and calls a stop. Stand outside the rope line. Wear gloves.
5. Stop and cool the post if it is warm to the hand.

### 9.4 Retirement inspection (before each use for loaded rope)
Untwist a short section: inner fibres should be pale and strong, not brown, powdery or musty. Pull on a short length: it should not crumble. Compare the diameter and mass per metre to the batch records. Retire a rope that has been shock-loaded, soaked and dried repeatedly, soaked in fire-fighting or sewage water, or tested at less than half its reference break.

## 10. Measurements and records
Record in the log (Section 15): date; fibre and source; ply count; diameter (average of five); mass per metre; turns per 10 cm; five break loads (kgf); mean, minimum and SD; working load and its rule; retirement threshold; location of the reference length; for rope, strand length and finished length; for yarn, tex (weigh 10 m of yarn and multiply the grams by 100) and spinning rate (m per minute over 30 min); for cloth, ends per cm, picks per cm, mass of 10 cm × 10 cm piece (a 10 cm × 10 cm square is 0.01 m², so areal mass in g/m² = 100 × the square's mass in grams).

## 11. Inspection and tests (all with household tools)
1. **Bucket-scale break test** (Section 9.1): five samples per batch.
2. **Reference-length retest**: every season for working cord, every 3 months for anything near people; retire cord that fails at less than half the reference.
3. **Twist count**: turns per 10 cm against the counting rule.
4. **Tex check**: weigh 10 m of yarn; tex = grams × 100.
5. **Density check**: mass per metre against Table 7.5; much lighter than expected means gaps or thin spots.
6. **Wet and dry**: repeat the break test on a sample soaked for a day and on a sample soaked and dried three times. Record the percentage change for your fibre; the published data used here do not give it.
7. **Cold test (Alberta)**: break one sample at −10 °C or below (kept out overnight); record whether it is more or less brittle than at room temperature. No cold figure was found in the sources used here.
8. **Post trial**: known weight, hold with a measured pull, count turns (Section 9.3).

## 12. Failure modes and troubleshooting
| Fault | Likely cause | Check | Fix |
|---|---|---|---|
| Cord untwists at the end | Plies twisted the same way, or too little twist | Original Section 3.1 | Redo; opposing twists |
| Cord breaks at much less than expected | Thin spots, bunched joins, rot, too little twist | Weigh per metre; inspect the broken end | Remake with even fibre; stagger joins |
| Rope kinks or curls | Strand twist too high or lay too tight | Count strand turns per 10 cm | Fewer strand turns, longer pitch |
| Rope lies open and weak | Top pushed too fast; lay pitch above 6 D | Measure pitch | Slow the top; reduce pitch |
| Rope shorter than planned | Strand length too short | Section 7.4 | Raise factor from 1.25 after the first rope |
| Rope slips round the post | μ lower than assumed (wet, greasy, smooth post) | Trial weight | Add turns; roughen post; use a tree with bark |
| Rope smokes at the post | Heat 400 W or more on a small area | Section 7.6 | Slow lowering; more turns spread apart; wider post |
| Knot slips in smooth cord | Bowline not secure | Original knots card | Add stopper knot; use a secure knot |
| Cord brown and brittle | Mould, rot, repeated wet-dry cycles | Untwist a section | Retire; dry cord properly in future (original 3.5) |
| Yarn breaks while spinning | Too little twist or thin draft | Original Part D troubleshooting | More twist; thicker draft |
| Cloth heavier or lighter than planned | Count, tex or take-up different from assumed | Section 7.12 weigh 10 cm square | Recompute from measured values |

## 13. Maintenance, resource use, environmental limits
- **Dry and loose**: hang wet rope in a draught; never coil wet (original 3.5). Keep out of sun (synthetic) and off the ground (natural).
- **Treat working cord**: tannin tea, tallow, beeswax or pine tar (original Section 3.5); effect on strength **unverified**.
- **Labour**: no sourced figures. Time yourself and record (Section 15).
- **Water**: bucket scale tests use a few tens of litres per batch; return it to the garden.
- **Land and fibre**: Section 7.5; **plan on a quarter of European fibre-flax yields** until weighed.
- **Climate (central Alberta)**: freezing wet rope is stiff and can crack fibre when bent; do not coil frozen rope; thaw and dry. Hemp seed loses viability in 2 to 3 years (original). Rodents chew stored cord and sinew; store in a tin or hung in a sealed box.
- **Dependencies**: all tools above are made from wood, stone, clay or salvaged nails. Salvage rope and cloth are consumable; the growing programme of flax, hemp and sheep (Vol02) is the long-term supply. No step depends on a bought part.

## 14. Risks and what needs specialist review
**Banner: Not specialist-reviewed. This chapter does not rate rope for lifting or lowering a person, for climbing, for a well rope over a person, for vehicle recovery or for any use where failure kills.**
1. **Snap-back and falling load**: stand outside the rope line; eye protection; padding under test loads (Section 7.10).
2. **Heat and friction burns** at posts and on hands (Section 7.6): gloves; never wrap round a hand.
3. **Ageing and ultraviolet**: natural fibre strength loss with wet, sun and time **is not quantified** in sources used; use reference lengths.
4. **Plant sap and dust**: dogbane and milkweed sap irritates skin and eyes (original Section 2.2); flax dust and tow are flammable and irritate lungs (original Part C safety). Work outdoors upwind, no open flame near tow.
5. **Melting rope ends in a closed room** gives toxic fumes (original Section 3.6): use a whipping instead.
6. **Statistics of five samples** do not establish a safe load for a life-safety rope: failure rates of life-safety ropes are measured in standards, with batch sampling, aging, moisture and fatigue tests that no household can do.
**Needs specialist review before any use near people**: a qualified rigger or rope-access technician to review the working-load method, the knot factors in natural cord, the post-friction model, the trucker's hitch model and the lever test rig; a structural check on the test beam and pivot; a textile-engineering check of the twist model and the sett, tex and take-up inputs.

## 15. Printable cordage and cloth log (copy and fill in)
| Date | Batch / fibre / source | d (mm) | Plies | Turns per 10 cm | g per m | Break loads (kgf) ×5 | Mean | Min | SD | Working load (rule) | Retire below | Ref. length location |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | | |

Rope: date ____ ; finished length ____ m ; strand length ____ m ; ratio (strand/rope) ____ ; diameter ____ mm ; lay pitch ____ mm ; mass per metre ____ g.

Yarn: date ____ ; fibre ____ ; 10 m weighs ____ g → tex = g × 100 = ____ ; spinning speed ____ m/min over 30 min.

Cloth: ends per cm ____ ; picks per cm ____ ; 10 cm square weighs ____ g → areal mass = 100 × g = ____ g/m² ; size ____ ; yarn used ____ kg.

## 16. Illustrations
- **A04-F12**: unrolled cord surface (3 mm cord, α = 25°, base 9.42 mm, pitch 20.2 mm, 49.5 turns/m) and section of three-strand rope (D = 2.155 ds). Monochrome. Not to scale except where stated.
- **A04-F13**: load to hold ratio of rope round a post against turns for μ = 0.15, 0.25 and 0.35 (log scale).
- **A04-F14**: rope-walk plan for 20 m of three-strand rope: post, hooks, strands, top, sled, 25 m strand length.
All three are original, monochrome, rendered and viewed (F12 text overlaps fixed after the first render). Registered in registers/ILLUSTRATION-REGISTER.md. Plates for the flax brake, drop spindle and rigid-heddle loom (original "Diagram to add") are still **not drawn**.

## 17. Sources and verification status
Sources consulted 2026-12-03 (excerpt or table level):
- Manila rope minimum breaking strength and mass, 20 sizes, safe load at factor 12: Engineering ToolBox, engineeringtoolbox.com/manila-rope-strength-d_1512.html (secondary; the primary lineage, NIST Circular 324, nvlpubs.nist.gov, was not read).
- Single-fibre tensile strength and density: Senwitz et al. biomechanical properties of bast fibres (literatur.thuenen.de, flax 345 to 1,035 MPa); Romanian flax and hemp study, PMC11477633 (hemp 412 to 566 MPa; flax 502 to 599 MPa; CV 39 to 77 %); Goodfellow flax data sheet (1.5 g/cm³).
- Knot retention in modern synthetic rope: mountainguides.com Knot Break Strength vs Rope Break Strength (three diameters, five samples each); Acta Physica Polonica A 138 loop-knot revision (przyrbwn.icm.edu.pl).
- Capstan law and the μ = 0.25 post example: lemma.org.uk problem 219; Harvard Natural Sciences Lecture Demonstrations note on rope friction.
- Flax crop and fibre yields: Alliance Flax-Linen-Hemp economic observatory 2025 (6.6 t straw and 1.3 t long fibre per ha, 2024 crop); Freudenberger fibre-flax data sheet (17 to 25 % long fibre); University of Saskatchewan thesis excerpt (2 to 30 % fibre content in oilseed flax).
- Wool clean yield: Woolwise yield note and Zenda et al. 2024 (excerpts).
- Twist optimum 20° to 25°: homo-deus.com yarn-twist page (secondary; not relied on).

**Labels.** Section 7.1 benchmark: Source-supported (single secondary table), calculations Calculation-checked. Sections 7.2 to 7.12: Calculation-checked (script, 84 checks, all pass after correcting five of the author's hand-expected values, none of the formulas). Sample breaking loads in 7.9: **invented illustration**. Friction coefficients, twist optimum, pitch, fill, extension at break, spinning rates, take-up, loom waste, beam strength: **assumed, unverified**. The original Part D and Part E hand skills were not re-verified. **No test, no specialist review, no second-person re-run, no print proof.**

**Proposed correction and additive notes (also in registers/CORRECTION-REGISTER.md):**
- C-A04-CD-1: Vol04 Ch5 Section 3.4 working load at 1/5; the commercial manila table uses 1/12. Add: read 1/5 as a ceiling for tested, dry, straight, short-term loads.
- C-A04-CD-2: Section 3.4 knot "a third or more": synthetic data say a third to a half; test natural cord with the knot.
- C-A04-CD-3: Section 3.4 "3 mm may hold tens of kilograms": consistent, bracket 24 to 61 kgf from the benchmark.
- C-A04-CD-4: Section 3.4 doubling diameter: manila exponent 1.9.
- C-A04-CD-5: Section 4.1 rope walk: add strand length 1.25 times the finished length.
- C-A04-CD-6: Section 3.8 trucker's hitch: 1.5 to 2 with friction, model only.
- C-A04-CD-7: Vol04 Ch4 Part B blanket: ~1 kg yarn omits waste; add 15 % and the yarn count.
