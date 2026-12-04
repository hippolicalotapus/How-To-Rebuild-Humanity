# A07 Chapter 2A — Finding out what is true in a workshop: fair tests, the stick balance, friction by tilted board, and the arithmetic of risk

Status: DRAFT, calculation-checked by the author only. Develops Vol07 Chapter 2 (Physics and Mechanics for Builders) section 1 (measuring things first), section 2 and 2.1 (force, mass, weight, friction), Experiment 1, section 13 (reasoning about risk), section 16 (tests you can run in a day), and adds the standing section on the scientific method that the original volume does not have as a section of its own (the nearest original text is Vol07 Ch3 section 3.11, "Fair testing"). The original text is unchanged in the archive; nothing here replaces it. Every number marked "script" comes from review/calc/A07_ch2A_method_physics_calc.py (run 2026-12-04, 36 checks pass, 0 fail, output saved in review/calc/A07_ch2A_method_physics_calc_output.txt). Figures A07-F09 and A07-F10 come from review/calc/A07_ch2A_make_figures.py.

Not covered here (left to later A07 supplements): levers, wheels, ramps, screws, pulleys and gears (original 3), energy and power (4), structures (5), heat (6), fluids (7), electricity and magnetism (8), ropes and chains (9), the pendulum and gravity experiments (10, done in part in Ch1A), light and sound (12). Those are cross-referenced in section 20.

This text is NOT specialist-reviewed. It carries no physical test of any procedure; all scatter figures are the author's assumptions.

## 1. Purpose

To give a community with no laboratory a dependable way to find out what is true about its own materials and machines, and to say how sure it is. A rebuilding settlement must decide again and again between two woods, two clays, two rope fibres, two bearing greases or two designs of the same part. A wrong answer costs a season of timber or a failed machine. A right answer, written down, is the beginning of a local body of knowledge that outlives its authors.

The original chapter tells the reader to measure, to be careful and to keep records. This supplement adds what the original could not give without arithmetic:

1. **A written method for a fair test** that a literate adult can follow without a teacher: question, prediction, control, one change at a time, replicates, a decision rule fixed in advance, and a record (sections 7 to 9).
2. **How many readings are enough**: the price of uncertainty in readings, and why five readings of each of two woods will miss a real friction difference of 0.05 about four times in ten (section 9.3, figure F10).
3. **The stick balance as an instrument**: the exact double-weighing rule, how much the arithmetic shortcut errs, how sensitive a hand-made balance is, and a design fault the original does not mention: pan hangers set above the pivot line make the beam tip over (section 10, figure F09).
4. **What the tilted-board friction test measures**, how reading the wrong length gives a value 7 % low, and how many repeat slides are needed (section 11).
5. **The best angle for a pull rope**, which saves 7 % for wood on bare ground (section 11.4).
6. **The arithmetic of risk made exact**: a chain of steps, independent backups with a shared-cause share, and what "20 trials without failure" really proves (section 12).
7. **Calibrating a handful or a spoon**: how many weighings fix the unit (section 13).
8. Four operating conditions with stop rules (section 17), failure modes, exercises with answers.

## 2. Principles

1. **A claim is only as good as the test that could have shown it false.** State, before the test, what result would make you change your mind (section 7).
2. **Change one thing at a time, and keep a control made the same day** (original Ch3 3.11 rules 1 and 2).
3. **One reading is an anecdote.** The scatter of repeat readings is the honest size of your uncertainty. Report the spread with the average.
4. **Fix the decision rule before looking at the results.** Choosing the rule afterwards is how people find what they hoped to find.
5. **Four times the readings halves the uncertainty** (section 9.1). Cheap improvement comes from a better instrument and a better method before it comes from more readings.
6. **Know what your instrument measures.** A balance measures a torque balance, a board measures an angle; the number you want (mass, friction coefficient) is a derived quantity and the derivation has its own traps (sections 10 and 11).
7. **Backups only add if they fail separately.** Anything the two safeguards share (one hand, one rope, one weather) is a single weak point (section 12.2).
8. **Zero failures is not zero risk.** Twenty clean trials leave the true failure rate possibly as high as 14 % (section 12.3).
9. **Write down the failures** (original Ch3 3.11 rule 6). A negative result is the cheapest knowledge a workshop will ever buy.

## 3. Prerequisites

- Arithmetic, mean, percentages, square roots and the check by nines and elevens: A07 Ch1C. Powers, roots and tables: A07 Ch1C and Ch1D.
- Standards of length, mass, volume and time, including a tested pendulum: A07 Ch1A. The mass of 1 litre of fresh water is 1 kg (original Ch1 5.3).
- Angle by rise and run, and the table of tangents: A07 Ch1B.
- A field-book standard (units on every number, ink, strike through rather than erase, one line per reading): A07 Ch1E section 7J. A page of the workshop book is shown as a form in section 14 of this text.
- Teaching readers to use these tests: literacy and numeracy stages in A07 Ch6A.

## 4. Materials

For the whole set of tests in this chapter:

| Item | Quantity | Note |
|---|---|---|
| Straight, stiff, dry stick, about 1 m long | 1 (beam), plus spare | Straight-grained, free of knots at the middle and at 0.5 m each side |
| Hard pin or nail, round, smooth, 3-5 mm | 1 | Pivot. A smooth nail through a hole drilled slightly larger |
| Cord, light | 2-3 m | Pan hangers |
| Flat pans or scoops | 2, equal | Two identical lids, bowls cut to equal mass, or two equal wooden discs |
| Known masses | A set | Water in a marked container is the primary standard: 1 litre = 1 kg (A07 Ch1A). Stones checked against water and set aside as masters |
| Smooth planks | 2-3, 1.5-2 m | Test board, true on one face |
| Flat-sided blocks | 4-6 of different woods or materials | Same size, same face area, same finish |
| Plumb line, measuring stick, string | 1 each | A07 Ch1B for the plumb line and the rise-and-run measure |
| Pegs or dividers, charcoal or soft pencil, ink and paper | — | For the record |
| A timer | 1 | A counted pendulum (A07 Ch1A) is enough; many tests below need no timer |

## 5. Tools and how to make them

**5.1 The stick balance (principle: original Ch2 section 1; improved here).**
1. Choose the stick. Lay it on two supports at its ends and sight along it; reject it if the sag or bow is more than 2 mm in 1 m.
2. Find the middle by balancing the bare stick on the edge of a knife blade or tight string; mark the point. Check it by turning the stick end for end: it must balance on the same mark. If the balance point moves, the stick is thicker at one end; plane or file the heavy end until it balances at the geometric middle (measure the stick and mark the middle with a taut string).
3. Drill the pivot hole *through the stick at the mark* and a few millimetres **above the stick's centre of mass**, so that the stick hangs below the pivot (section 10.2). A hole at the centre of mass gives a beam with no restoring force; it balances nowhere and swings to either side. The offset h is the one design number: 3-6 mm for a 0.5 kg beam is a good start.
4. Hang each pan from a cord whose upper end is looped over a notch or small nail **no higher than the line through the pivot**, at an equal distance a from the pivot. The pan-hanger rule of section 10.2 is the main safety-of-the-result rule of this tool.
5. Adjust until the empty beam is level. Test it with the two pans swapped.

**5.2 The tilted board.** A plank with one face planed true, a hinge or a fixed support at one end, and a way of raising the other end slowly (a screw jack, a notched post, a lever of known leverage). Mark a horizontal run line on the floor below it; measure the rise with a plumb line and a stick (A07 Ch1B).

**5.3 The record page.** Section 14 gives the layout. It is the most important tool in the chapter.

**5.4 The reference masses.** Fill a container to a mark with fresh water and weigh a stone against it on the balance of 5.1 (1 litre is 1 kg of water at about 4 °C to 20 °C, accurate to well under 1 % for the purpose; the finer correction is A07 Ch1A). The stone is then a mass of known value that can be kept and re-checked.

## 6. Substitutions

- No planed plank: a smooth stone slab, or a door, with the same rise-and-run method.
- No hinge: lay the board on a rounded log at one end and raise the other with wedges; the rise is read directly.
- No pins or nails: a hard dry wooden peg or a ring of bone through a hole is a pivot; expect more friction and so a duller balance (section 10.4).
- No pans: a bowl hung by three cords of equal length from a ring is the classical pan.
- No known masses: a series of water-filled containers (1 L, 0.5 L, 0.25 L), or a bag of dry sand weighed against a water-filled one and subdivided (A07 Ch1A).
- No clean paper: a slate, a whitewashed board or a clay tablet may hold the record only until it is copied into the book; never rely on it overnight.

No instruction here ends at "obtain a manufactured balance" or "obtain a protractor"; each can be made from the stick, the pin, the cord, a plank and a plumb line.

## 7. The method: a fair test in eight steps

This is the working form of the scientific method for a workshop. Each step is a line on the record page (section 14).

1. **Question.** One sentence, with a number in it if possible. "Does ash slide with less friction on oiled oak than on dry oak?" Not "which is better?"
2. **Prediction.** Write what you expect and by how much. "Oiled: lower μ by at least 0.05." A prediction made after the test teaches nothing.
3. **What will count.** Name the quantity measured (the angle at which a block just slides), the unit, the instrument, and its resolution.
4. **What is held fixed.** Same blocks, same face, same board, same temperature, same person reading, same surface preparation. List them. The change is the one thing not on the list.
5. **Control.** A trial of the old way, made the same day, with the same materials, in between the test trials.
6. **How many readings and the decision rule.** Decide n for each condition and the rule that will say "different" before any reading is made. Section 9 gives both: use n = 8 per condition for a difference of the size you care about, and a t-rule or, if n is small, the no-overlap rule with its stated price.
7. **Run in mixed order.** Alternate A, B, A, B... or draw lots for the order. Never do all of A, then all of B: the board warms, the oil spreads, the hand tires, and the whole drift lands on one condition.
8. **Record, decide, and write what would change your mind.** Write the numbers as read, the mean and the spread, the decision, and a line: "the result would have been different if...". If the test was inconclusive, write that, and what it would take to settle it.

Principle 4 is the discipline: steps 2, 3 and 6 are completed before step 7 begins.

## 8. Counting readings: mean, spread and the 95 % band

For readings x₁ ... xₙ:

- Mean: m = (x₁ + ... + xₙ) / n.
- Spread (sample standard deviation): s = sqrt( Σ(xᵢ − m)² / (n − 1) ).
- 95 % half-width of the mean: **H = t × s / sqrt(n)**, where t is a number that depends on n (below).

| n | t | H as multiple of s |
|---|---|---|
| 2 | 12.71 | 8.99 |
| 3 | 4.30 | 2.48 |
| 4 | 3.18 | 1.59 |
| 5 | 2.78 | 1.24 |
| 6 | 2.57 | 1.05 |
| 8 | 2.37 | 0.84 |
| 10 | 2.26 | 0.72 |
| 15 | 2.14 | 0.55 |
| 20 | 2.09 | 0.47 |
| 30 | 2.05 | 0.37 |
| 50 | 2.01 | 0.28 |

(Table 1, script T4. The t values are from the standard Student distribution; they are not tabulated in the original book and are printed here so that the book need not rely on a statistics text. Source status in section 19.)

**Worked example 1 (original Experiment 1 repeated seven times).** Seven slides of one block give μ = 0.38, 0.41, 0.40, 0.37, 0.43, 0.39, 0.42 (script T12 E2). Mean 0.400; s = 0.0216; t for n = 7 is 2.447; H = 2.447 × 0.0216 / sqrt(7) = 0.0200. Report: **μ = 0.40 ± 0.02** (95 %, 7 slides).

**Reading the table.** Between n = 5 and n = 20, H falls from 1.24 s to 0.47 s: four times the readings cuts the uncertainty to about 0.38 of its value (for large n, to one half). Going from 20 readings to 80 buys much less than going from 2 to 5. For a first estimate, 5 readings are enough; for a decision between two close materials, section 9.3 tells you more.

## 9. Deciding between two materials

### 9.1 Two ways to decide

**The t-rule.** Compare the two means; the difference is "real" if it is larger than about t × s × sqrt(2/n) for the pooled spread s and the n of each group. Because few people will do this by hand with confidence, the book gives a second rule:

**The no-overlap rule.** Take n readings of each material. Call the materials different only if every reading of one is above every reading of the other.

If there is really *no* difference, the no-overlap rule gives a false alarm with probability exactly 2 / C(2n, n), where C is the number of ways of choosing n from 2n. This was computed and checked by simulation (script T8):

| n per group | False alarm, no-overlap | Simulated |
|---|---|---|
| 2 | 0.333 | 0.333 |
| 3 | 0.100 | 0.099 |
| 4 | 0.029 | 0.028 |
| 5 | 0.0079 | 0.0081 |
| 6 | 0.0022 | 0.0021 |
| 8 | 0.0002 | 0.0001 |

(Table 2.) With n = 3 the no-overlap rule is wrong one time in ten when nothing differs; with n = 5 it is wrong less than one time in a hundred. Use n of at least 5 for a decision you will build on.

### 9.2 What a real difference costs to find

Assume (the author's assumption, not a measurement) that repeat slides on one pair of surfaces scatter with a standard deviation of 0.03 in μ (about 1.7° at μ 0.40). Two woods have true μ of 0.40 and 0.45. The share of repeated experiments that say "different" is, from 20,000 simulated experiments per row (script T7, T8 and figure F10):

| n per material | t-rule detects | No-overlap rule detects | t-rule false alarm (no true difference) |
|---|---|---|---|
| 3 | 27 % | 50 % | 3 % |
| 5 | 61 % | 25 % | 4 % |
| 8 | 86 % | 8 % | 5 % |
| 10 | 94 % | — | 5 % |
| 15 | 99 % | — | 5 % |

The no-overlap rule detects *more* at n = 3 only because its false-alarm rate there is 10 %: it is a worse test, not a better one. At n = 5 it finds the real 0.05 difference one time in four; the t-rule finds it six times in ten. The honest summary:

- **The no-overlap rule is easy and safe against false alarms at n of 5 or more, but blind to small differences.** If it says "different", believe it. If it says "no difference", you have not shown the materials are the same.
- **The t-rule at n = 8 finds a difference of 0.05 about 86 % of the time** when the scatter is 0.03. A normal-approximation formula n = 2 (1.96 + 0.84)² s² / d² gives 5.7 per group for d = 0.05, 1.4 for d = 0.10 and 22.6 for d = 0.025; the simulation (which uses the t distribution) needs somewhat more for small n (script T7).
- **Halve the difference you want to find and you need four times the readings.** To separate μ = 0.40 from 0.425 at s = 0.03 takes about 23 readings per material by the normal approximation, a few more by the t-rule.

**Rule for the book.** Before the test, write the smallest difference that would change a decision. Then read n = 8 per material for d of about 1.7 s, or n = 23 or more per material for d of about 0.8 s; fewer if the instrument improves.

### 9.3 Improve the instrument first

The scatter s belongs to the instrument and the procedure. If a better procedure halves s, the same decision needs one quarter the readings. For the tilted board, the scatter comes from the surface (a speck of grit, the grain direction) far more than from reading the rise. Clean both surfaces, slide the block in the same grain direction every time, and let the block sit for the same time before each slide (a longer rest raises static friction).

## 10. The stick balance as an instrument

### 10.1 Double weighing (original Ch2 section 1)

The original gives a trick: for unequal arms, the true mass is the square root of the product of the two readings. This is exact. Let the left arm be L₁ and the right arm L₂, with ratio r = L₂ / L₁. A mass m on the left is balanced by w₁ on the right: m L₁ = w₁ L₂, so w₁ = m / r. With the load moved to the right pan, balanced by w₂ on the left: w₂ L₁ = m L₂, so w₂ = m r. Then w₁ w₂ = m², so **m = sqrt(w₁ w₂)**. The product of the two readings also gives the arm ratio: r = sqrt(w₂ / w₁).

The simpler "average the two readings" is not exact. The arithmetic mean is (w₁ + w₂) / 2 = m (1 + r²) / (2r), which is too large by the factor (r − 1)² / (2r). Script T2:

| Arm ratio r | One weighing is wrong by | Arithmetic mean is wrong by |
|---|---|---|
| 1.001 | −0.10 % | 0.0000 % |
| 1.01 | −0.99 % | 0.0050 % |
| 1.05 | −4.76 % | 0.119 % |
| 1.10 | −9.09 % | 0.455 % |

A beam whose arms differ by 1 % (5 mm in 500 mm) is badly wrong on one weighing but the average of two is right to 0.005 %. For work good to 0.1 %, averaging suffices if the arms differ by less than 4.5 %; the geometric rule is needed only for very unequal arms.

**Worked example 2.** Two weighings give 2.376 kg and 2.424 kg (script T12 E1). True mass sqrt(2.376 × 2.424) = **2.3999 kg**; arm ratio sqrt(2.424 / 2.376) = 1.0101, i.e. the arms differ by 1.0 %. The arithmetic mean 2.4000 kg differs from the true value by 0.1 g.

### 10.2 Why a balance balances: the pivot rule

A balance beam that can be tilted rests where the turning effect of any mass difference equals the restoring effect of the beam's own weight. For a beam of mass M whose centre of mass lies a distance h *below* the pivot, with arms a and a mass difference Δm between the pans, the beam settles at the tilt angle θ for which

**tan θ = Δm × a / (M × h)**

provided the points from which the pans hang lie on the line through the pivot (derived from a torque balance; script T3 evaluates it).

Worked values for a beam of M = 0.5 kg, a = 0.5 m, h = 5 mm: a 1 g difference tilts the beam tan⁻¹(0.2) = **11.3°**; 5 g tilts it 45°; **a tilt of 1° corresponds to a mass difference of 0.087 g**. With h = 2 mm one degree is 0.035 g; with h = 20 mm it is 0.35 g (Table 3, figure F09).

| h (mm) | Mass difference per degree of tilt (g) |
|---|---|
| 2 | 0.035 |
| 5 | 0.087 |
| 10 | 0.175 |
| 20 | 0.349 |

**The hanger rule (a design fault the original does not mention).** If the pan hangers are attached a height d *above* the line through the pivot, the loaded pans act like extra weight raised above the pivot and the restoring term becomes M h − 2 P d, where P is the load on each pan. The beam is stable only if M h > 2 P d. For the beam above with 5 kg on each pan, the limit is **d = 0.25 mm** (script T3): hangers 0.5 mm above the pivot line make the loaded beam tip over and rest on a stop, and no weighing can be made. Hangers *below* the line make the balance stiffer as the load increases (less sensitive under heavy load).

Therefore: hang the pans from points on, or a little below, the pivot line; test the loaded balance with the heaviest load you intend to weigh, not only when empty; and if it tips over under load, lower the hangers or raise the pivot hole.

### 10.3 What the beam can resolve

If you can read a tilt of 1° by eye against a mark, the instrument above resolves 0.087 g in a load of up to several kilograms, provided the hangers obey the rule. That is 0.002 % of a 5 kg load, far finer than the 0.1 % that A07 Ch1A set for working masses. In practice friction in the pivot is the limit (10.4).

### 10.4 Pivot friction

A rough wooden pivot sticks. A slender polished steel pin through a smooth hole, kept clean and lightly greased with the best oil available, will move at a few tenths of a gram on this beam. A test: tap the beam gently when it is almost level, three times in a row; if it settles to the same place each time the pivot is good; if it settles in different places the spread of those places, as an angle, is the pivot's contribution to uncertainty (use section 8).

## 11. Friction by tilted board

### 11.1 What the original measures, and the length trap

Original Experiment 1: raise a board until the block just slides; **μ = tan θ = rise / run**, where run is the horizontal distance.

The mistake the original does not warn against is measuring along the board. The ratio rise ÷ board length is sin θ, not tan θ, and underestimates μ (script T5):

| True μ | θ | sin θ | Underestimate |
|---|---|---|---|
| 0.2 | 11.3° | 0.196 | 1.9 % |
| 0.4 | 21.8° | 0.371 | 7.2 % |
| 0.6 | 31.0° | 0.515 | 14.3 % |
| 0.8 | 38.7° | 0.625 | 21.9 % |

If only the board length is known, convert: μ = sin θ / cos θ, with cos θ = sqrt(1 − sin²θ). A rise of 0.400 m on a board 1.000 m long gives sin θ = 0.400 and μ = 0.400 / sqrt(1 − 0.160) = **0.436** (script T5), not 0.400.

### 11.2 Static against sliding

The tilted-board angle measures *static* friction μₛ (the angle at which the block starts). The original notes that static friction is somewhat higher than sliding friction. To measure sliding friction, hold the board a little below the starting angle, give the block a light tap, and raise slowly until the block, once started, just keeps sliding at a steady speed. Record both, and say which is which. For a sledge on the move the sliding figure is the right one; for starting a load the static figure is.

### 11.3 How many slides

The scatter of the angle propagates to μ as σμ = (1 + μ²) × σθ (σθ in radians; script T5):

| μ | σθ = 0.5° | σθ = 1° | σθ = 2° |
|---|---|---|---|
| 0.3 | 0.0095 | 0.0190 | 0.0380 |
| 0.4 | 0.0101 | 0.0202 | 0.0405 |
| 0.6 | 0.0119 | 0.0237 | 0.0475 |

For μ = 0.4 and one-degree scatter between slides, five readings give a 95 % half-width of 2.78 × 0.0202 / sqrt(5) = **0.025**, which is a stated precision of 6 %; seven readings give 0.020; **seven is the smallest n for ±0.02** (script T5; my first expected value of 4 was wrong and was corrected). The original asks for five slides, which gives about ±0.025 at this scatter. That is adequate for sledge planning and not for a decision between two woods that differ by 0.05 (section 9.2).

A reading error of 2 mm on a 0.400 m rise over a 1.000 m run is 0.002 in μ; the surface scatter in the angle is ten times larger. The surface, not the ruler, limits the test.

### 11.4 The best direction to pull

Original Worked Example 1: a 300 kg sledge at μ = 0.4 needs 120 kgf (1,177 N) pulled horizontally. If the rope is raised at an angle φ above the ground, the rope's upward component lightens the load on the surface. The pull is

**F = μ W / (cos φ + μ sin φ),**

smallest when tan φ = μ, giving **F_min = μ W / sqrt(1 + μ²)** (script T6).

| μ | Best angle | Pull (fraction of W) | Saving against a horizontal pull |
|---|---|---|---|
| 0.1 | 5.7° | 0.0995 | 0.5 % |
| 0.2 | 11.3° | 0.1961 | 1.9 % |
| 0.4 | 21.8° | 0.3714 | 7.2 % |
| 0.6 | 31.0° | 0.5145 | 14.3 % |

For the original sledge: 300 × 0.4 / sqrt(1.16) = **111.4 kgf** against 120 kgf, a saving of 8.6 kgf (7 %). A steeper pull is not better: at 45° the pull is 0.404 W, slightly worse than horizontal. The result is exact for a rigid block and straight rope; a rope attached high on a tall load tilts the load forward and the saving is less. (A matching table of angle to pull is in the exercises.)

The same expression applied to the original's roller case (effective μ about 0.05) shows a saving of only 0.1 %, which is why nobody bothers with the angle for a rolling load.

### 11.5 The numbers in the original section 2, re-run

All of these reproduce (script T1): a 70 kg person weighs 70 × 9.81 = **686.7 N** (original "about 687 N"); 200 N on 100 kg gives a = 2 m/s²; a 300 kg sledge at μ 0.4 needs 120 kgf = **1,177.2 N**; on rollers at μ 0.05 the pull is **15 kgf**. No error was found in the original sections 2 and 2.1.

## 12. The arithmetic of risk (original section 13, made exact)

### 12.1 Chains multiply

A process of k steps, each succeeding with probability p, succeeds with probability p^k (script T9):

| Each step | 5 steps | 20 steps |
|---|---|---|
| 0.90 | 0.590 | 0.122 |
| 0.95 | 0.774 | 0.358 |
| 0.99 | 0.951 | 0.818 |

The original's 0.95⁵ = 77 % is right. The reverse is more useful in planning: to reach a 90 % chance over 5 steps each step must succeed 97.9 % of the time; over 10 steps, 98.9 %. A project of ten dependent steps cannot be built from steps that each fail one time in twenty.

### 12.2 Backups add only if they fail separately

The original: two independent safeguards each 90 % reliable together fail 0.1 × 0.1 = 1 %, so are 99 % reliable. This holds only if their failures are independent. If a share β of each safeguard's failures is due to a cause common to both (the same weather, the same worn rope, the same careless person), the probability that both fail is approximately β q + ((1 − β) q)², with q the failure probability of one:

| β (shared cause) | Both fail | Reliability |
|---|---|---|
| 0 | 1.00 % | 99.0 % |
| 0.05 | 1.40 % | 98.6 % |
| 0.10 | 1.81 % | 98.2 % |
| 0.20 | 2.64 % | 97.4 % |
| 0.50 | 5.25 % | 94.8 % |

(script T9, with q = 0.1; β is a model parameter, not a measured value.) A second rope cut from the same hank, tied by the same hand, tested by the same person is not independent. A rope from different stock, with a different knot, checked by a second person is closer to independent. The same structure appears in the archive calculation of A07 Ch6A (figure F07).

### 12.3 Twenty clean trials

The original says a design that survives 20 trials without failure has a true failure rate "probably below ~15 % per trial (rule of three: 3 ÷ n)". The statement is correct as an approximate 95 % upper bound, when the trials are independent and alike. The exact one-sided 95 % bound after 20 clean trials is 1 − 0.05^(1/20) = **13.9 %** (script T1, T9). The rule of three gives 15 %.

How many clean trials are needed to claim a lower rate (script T9):

| Claim at 95 % confidence | Clean trials needed |
|---|---|
| failure rate below 10 % | 29 |
| below 5 % | 59 |
| below 1 % | 299 |

If one of 20 trials fails, the exact 95 % upper bound is 21.6 % (Clopper–Pearson, script T9). If the true failure rate were 10 %, twenty clean trials would happen 12.2 % of the time; at 5 % they would happen 35.9 % of the time. A clean run of 20 is therefore weak evidence of a good design. For anything that carries people, the rule stands as in the original: test the sample to destruction, do not test the one that carries people, and use the safety factor, not the test count, as the protection.

## 13. Calibrating a handful, a spoon, a pinch

The original (Ch3 3.11 rule 4) says: weigh your handful and your spoon once and write the figure down. Because a single handful varies, "once" is not enough. If a handful has a coefficient of variation (scatter divided by mean) of 12 % — the author's assumption, to be replaced by your own measurement — then (script T10):

| To know the mean handful to | Weighings needed |
|---|---|
| ±10 % | 9 |
| ±5 % | 25 |
| ±3 % | 64 |

A single handful lies within ±24 % of the mean about 95 % of the time. A recipe using three handfuls has a standard deviation of 6.9 % from this cause alone (12 % divided by the square root of 3). This is why the original insists on weighing: any recipe that matters to health or strength (lye, bleach, mortar, flux) must be measured by weight or by a marked vessel, never by hand, and the handful is for non-critical tasks. A level spoon scatters less than a handful; calibrate it the same way with at least 9 weighings.

## 14. The record page (print-first form)

One page per test, in ink, units on every number, strike through rather than erase:

```
TEST No. ____   Date ______   Place ______   Done by ______   Checked by ______
1  QUESTION (one sentence, with a number):
2  PREDICTION (before the test):
3  MEASURED QUANTITY, UNIT, INSTRUMENT, RESOLUTION:
4  HELD FIXED (list):                          CHANGED (one thing):
5  CONTROL (what, when):
6  n PER CONDITION ____   DECISION RULE (t-rule or no-overlap) ____   (written BEFORE the readings)
7  ORDER OF RUNS (drawn by lots / A B A B):
8  READINGS (one line each):  No.  Condition  Reading  Unit  Time  Remarks
   ...
9  MEAN, SPREAD, 95 % HALF-WIDTH per condition:
10 DECISION:                      WOULD HAVE CHANGED MY MIND IF:
11 FAILURES, SURPRISES, MISTAKES (write them even if embarrassing):
12 CHECK: arithmetic re-done by a second person  Y / N   Initials ____
```

The page is a form for a quarter-sheet or a slate. It uses nothing that depends on electricity.

## 15. Measurements, formulas and units, in one place

| Quantity | Formula | Section |
|---|---|---|
| Mean | m = Σx / n | 8 |
| Spread | s = sqrt( Σ(x − m)² / (n − 1) ) | 8 |
| 95 % half-width | H = t s / sqrt(n) | 8, Table 1 |
| False alarm of the no-overlap rule | 2 / C(2n, n) | 9.1 |
| True mass by double weighing | m = sqrt(w₁ w₂) | 10.1 |
| Arithmetic-mean error | (r − 1)² / (2r) | 10.1 |
| Balance tilt | tan θ = Δm a / (M h) | 10.2 |
| Hanger-height limit | d < M h / (2P) | 10.2 |
| Friction from slope | μ = rise / run = tan θ | 11.1 |
| Friction scatter | σμ = (1 + μ²) σθ | 11.3 |
| Pull at angle φ | F = μ W / (cos φ + μ sin φ); best tan φ = μ | 11.4 |
| Chain | p^k | 12.1 |
| Shared-cause backups | β q + ((1 − β) q)² | 12.2 |
| Clean trials for a bound | n = ln 0.05 / ln(1 − bound) | 12.3 |

Units: kg for mass, N for force (1 kgf = 9.81 N), m for length. Carry units through every line; if they do not come out right the formula is wrong (original Ch2 conventions).

## 16. Inspection and tests

Tests of the tools and of the method, with pass marks:

1. **Beam symmetry test** (5.1): balance the bare beam on a knife edge, turn it end for end; the balance point must not move by more than 1 mm per metre.
2. **Empty and swapped test**: level when empty; level when the pans are swapped. If it differs, the arms or pans are unequal; use double weighing (10.1) or fix the pan.
3. **Loaded stability test** (10.2): put the heaviest load you intend to weigh on each pan; give the beam a gentle push; it must swing back to level. If it tips and stays, lower the hangers.
4. **Pivot tap test** (10.4): three taps, same rest position within about 1° or the pivot is too rough.
5. **Master-mass check**: weigh each master stone against the water standard on the same day each season; log the result. A stone that changes by more than 0.5 % has absorbed water or lost chips; retire it.
6. **Board true test**: lay a straightedge on the board face; reject if gap above 1 mm in 1 m.
7. **Slide repeat test**: ten slides of one block; spread (section 8) is recorded as the instrument's scatter and written on the board.
8. **Arithmetic check**: every mean and spread re-done by a second person, and by nines and elevens (A07 Ch1C) for the sums.

## 17. Four operating conditions

### 17.1 Standard condition
A working bench or shed, the planed plank, a pivot of polished steel, water-calibrated masters, a clean record page, two people, a counted pendulum or water clock. Do the full method of section 7 with n = 8 per condition. Expect a balance resolving about 0.1 g, friction to ±0.02 at 7 slides, and a decision about differences of 0.05 at 86 % reliability. Done in an afternoon.

### 17.2 Resource-constrained condition
No planed plank, no steel pin, no clean paper. Use a stone slab or door; a wooden pivot, accepting duller response (a few grams on this beam; test with the tap test); water-filled containers for masses; the record on a slate copied nightly. Use n = 5 and the no-overlap rule *with the rule that "no difference found" means "not shown different"*. State the price: at n = 5 the no-overlap rule misses a real 0.05 difference 75 % of the time (section 9.2). Treat any test whose conclusion matters as provisional until repeated on another day.

### 17.3 Emergency condition
A decision is needed today (which rope for a lifting job; which of two timbers for a post), no time for a full series. Apply: one control and one candidate, n = 3 each, in mixed order, no-overlap rule. If the ranges overlap, choose the more conservative material, never the cheaper. A 3-reading no-overlap result is wrong one time in ten when the materials are the same (section 9.1), so do not use it to approve a new material for a load-bearing job; use it only to eliminate an obviously worse one. Write what was done and the reason.

### 17.4 Last-resort condition
No instrument at all. Use comparison by feel under the same conditions: two ropes held by two people, same load, same time, same person's judgement, repeated in swapped hands. Record in words. Do not report numbers you did not measure. The only use of this level is to eliminate gross differences; anything carried at height or over people needs a proper test as soon as one can be built (original Ch2 section 13: test the sample, never the one that carries people).

**Stop rules for every condition.** Stop the test and re-plan if: a reading differs from its neighbours by more than three times the spread of the others (re-read it, then record both); the board slips or the load moves unexpectedly; anything is overloaded; or the record has a gap you cannot explain.

## 18. Failure modes, troubleshooting, maintenance, resources, environment, risks

### 18.1 Failure modes

| Failure | Effect | Detection | Prevention |
|---|---|---|---|
| Hangers above pivot line | Beam tips over under load | Loaded stability test | Section 10.2 |
| Pivot at centre of mass | No restoring force; erratic reading | Empty test: beam will not settle | h of 3-6 mm |
| Reading board length instead of run | μ low by 7 % at 0.4 | Check rise / run on paper | Section 11.1 |
| All of A then all of B | Drift looks like a difference | Plot readings against order | Mixed order (section 7) |
| Decision rule chosen after the data | False differences | Compare record page lines 6 and 8 | Fix rule first |
| Too few readings, "no difference found" read as "same" | Real differences missed | Section 9.2 table | State the power |
| Backups with a shared cause | Reliability much below 99 % | List shared causes | Different material, hand, check |
| Treating 20 clean trials as proof | False confidence | Section 12.3 | Use the safety factor |
| Wet masters | Mass drifts | Master-mass check | Dry, store, check seasonally |

### 18.2 Troubleshooting

- Balance drifts when empty: damp stick or a cord shrinking; dry it, hold the pans in a draught-free place.
- Balance sluggish: pivot rough or h too small; polish the pin, check the loaded stability test.
- Readings of μ drift upward through the day: the board or block is warming and drying, or oil is thinning; use mixed order and do the control last as well as first.
- A block sometimes does not slide even at steep angles: grain or moisture catch; rub the faces with a clean cloth, re-test.
- Mean differs from the original book's table: either your material differs (the original says its tables are typical) or your reading is wrong. Repeat on another day before changing the record.

### 18.3 Maintenance
Keep the master stones dry and checked each season. Keep the pivot pin clean and lightly oiled. Re-test the beam for symmetry each year and after any drop. Copy the record pages into the main book (original Ch6 10.1; A07 Ch6A) with check digits on the test numbers.

### 18.4 Resource use
A test series of 16 slides (8 per condition) takes about one hour for two people. The balance and board together use under 3 m of timber and a pin; the record uses one or two sheets or a slate. Nothing is consumed except the blocks' wear.

### 18.5 Environmental limits
Friction values depend on moisture, temperature, dust and oil. A winter test in a cold, damp shed on frosted boards is not a summer test; wood on ice is 0.03 to 0.05 (original Ch2 2.1) and falls fast near 0 °C. Write temperature and weather on the page. Do not test outdoors in wind or rain; the balance is a still-air instrument.

### 18.6 Risks
Low in themselves. Risks: a falling load from a tilted board (keep feet clear, use a stop at the lower end), a dropped mass on a foot, and above all the **use of a result to approve something dangerous** (a rope, a post, a lifting beam) on a thin test. Do not approve a load-bearing part on the strength of a test series in this chapter alone; apply the original safety factors and the stop rules above. This chapter is not specialist-reviewed and a structural or materials specialist should review any use of it beyond friction and mass measurement.

## 19. Sources and verification status

- **Calculation-checked by the author only:** all numbers in sections 8 to 13 and 15, reproduced by review/calc/A07_ch2A_method_physics_calc.py (run 2026-12-04, 36 checks, 0 fail). One of my first-run expected values (the number of slides for ±0.02, which I had written as 4) was wrong; the script gave 7 and the check was corrected before this text was written. One approximation I first used for the arithmetic-mean error ((r−1)²/2) was replaced by the exact identity (r−1)²/(2r).
- **Source-supported:** none beyond the author's own derivation. No outside source was consulted this run. The Student t values, the Clopper–Pearson bound and the exact one-sided bound 1 − 0.05^(1/n) are standard mathematics produced by the scipy library and cross-checked by the closed form where one exists; I did not check them against a printed table.
- **ASSUMED (the author's inputs, not measurements):** the scatter of μ between repeat slides (0.03); the angle scatter (0.5°, 1°, 2°); the coefficient of variation of a handful (12 % and 15 %); the beam parameters M = 0.5 kg, a = 0.5 m, h = 2-20 mm; the shared-cause shares β.
- **Label:** Draft; Calculation-checked. Not specialist-reviewed. No physical test of any procedure, tool or exercise.

Unverified or not done:
- No balance has been built or tested; the hanger rule and the sensitivity formula are derived from a torque balance and not measured. A physics teacher or engineer should check the derivation.
- No friction board has been used; the assumed scatter of 0.03 is a guess. The owner can replace it with a real run on the owner's own boards (a dropper-type calibration sheet for similar purposes exists in handoffs/test-sheets/).
- The t-rule and the no-overlap rule are simplified statistics for field use; a statistician should review section 9 before it is printed.
- No independent re-run of the script by another person.
- Figures F09 and F10 rendered and viewed after three layout fixes; not print-proofed. Planned figures not drawn: a diagram of the tilted board with rise and run labelled, a pull-angle diagram, and a record-page form.

## 20. Cross-references

Within A07: Ch1A (standards, pendulum, water as a mass standard), Ch1B (angle and tangent), Ch1C (arithmetic checks, means, square roots), Ch1D (tables), Ch1E (field book), Ch6A (records, check digits, redundancy figure F07). Vol07 original: Ch2 sections 3 to 12 (to be developed), Ch3 3.11 (fair testing of recipes), Ch5 (calendar and weather, for test dates), Ch6 (the record book). Other volumes named in the original Ch2 cross-reference list: V4 hand tools and cordage for materials to test, V5 water power for the machines whose friction is tested.

## 21. Exercises, with answers (script T12)

1. A beam with unequal arms gives 2.376 kg and 2.424 kg on swapping. What is the mass, and how unequal are the arms? *Answer: 2.3999 kg; arm ratio 1.0101 (1.0 % different).*
2. Seven slides give μ = 0.38, 0.41, 0.40, 0.37, 0.43, 0.39, 0.42. Report the result. *Answer: mean 0.400, s 0.0216, half-width 0.020: μ = 0.40 ± 0.02.*
3. A process has 8 dependent steps, each 97 % reliable. What is the chance all succeed, and what per-step reliability gives 90 % overall? *Answer: 0.97⁸ = 78.4 %; 0.9^(1/8) = 98.7 %.*
4. A new design has survived 12 trials. What is the 95 % upper bound on its failure rate, and how many clean trials would show it below 5 %? *Answer: 1 − 0.05^(1/12) = 22.1 %; 59 clean trials.*
5. A 450 kg sledge on ground with μ = 0.35: the pull horizontal, and at the best angle? *Answer: 157.5 kgf; best angle 19.3°, pull 148.7 kgf, saving 5.6 %.*
6. A beam of 0.8 kg, a = 0.4 m, h = 4 mm: the tilt for a 0.5 g difference, and the mass difference per degree? *Answer: 3.58°; 0.140 g.*
7. A handful of bran varies by 15 % (coefficient of variation). How many weighings fix its mean to ±10 %? *Answer: 12.*
8. Two lots of rope are tested with 4 samples each, ranges not overlapping. How often would this happen by luck if the lots are equal? *Answer: 2 / C(8,4) = 2/70 = 2.9 %.*

## 22. Proposed correction notes (additive; original retained)

| ID | Where in the original | Original says | Proposed note | Basis |
|---|---|---|---|---|
| C-A07-32 | Ch2 section 1, balance trick | True mass = sqrt of product of the two readings | Exact. Add: the average of the two is within (r−1)²/(2r) (0.005 % at arms 1 % unequal, 0.12 % at 5 %). Add the hanger rule: pan hanger points on or below the pivot line; at 5 kg a pan 0.25 mm above tips the beam (M 0.5 kg, h 5 mm). Add h of 3-6 mm and sensitivity table | script T2, T3 |
| C-A07-33 | Ch2 Experiment 1 step 3 | Rise ÷ run = tan θ = μ | Correct if the run is horizontal. Add: using the board length gives sin θ and underestimates μ by 7.2 % at μ 0.4 (convert with sin/cos). Add that the test measures static friction | script T5 |
| C-A07-34 | Ch2 Experiment 1 (average five) | Repeat five times and average | Five slides give ±0.025 at 1° scatter; ±0.02 needs 7; separating μ 0.40 from 0.45 needs about 8 per material (t-rule, assumed scatter 0.03) | script T5, T7 |
| C-A07-35 | Ch2 section 2.1 / Worked Example 1 | Pull for 300 kg sledge horizontal 120 kgf | Add: best rope angle atan μ lowers the pull to μW / sqrt(1+μ²): 111.4 kgf, saving 7 %; negligible for rollers | script T6 |
| C-A07-36 | Ch2 section 13 "Backups add" | Two 90 % safeguards give 99 % | True only if independent; with a shared-cause share β of 0.10 it is 98.2 %, with 0.50 it is 94.8 %. Original arithmetic is right | script T9 |
| C-A07-37 | Ch2 section 13 "Test, then count" | 20 clean trials: below ~15 % (3 ÷ n) | Correct as an approximate 95 % bound for independent identical trials (exact 13.9 %). Add the table: 29 clean for 10 %, 59 for 5 %, 299 for 1 %; one failure in 20 gives 21.6 % | script T1, T9 |

C-A07-32 to C-A07-35, C-A07-37 are arithmetic or internal-consistency items. C-A07-34 and C-A07-36 depend on the author's assumed scatter and shared-cause shares. None is specialist-reviewed.

## 23. What remains in A07 after this supplement

Vol07 Ch2 sections 3 to 12 and the Pass-3 addendum (levers to light and sound), Ch3 (chemistry principles), Ch4 (biology and germ theory), Ch5 (earth science, weather, calendar), and Ch6 sections 5, 7 (apprenticeships), 8, 9.4, 11 and the Braille and sign starters.
