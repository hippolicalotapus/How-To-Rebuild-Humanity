# D06 Chapter 1: Seed moisture, drying and storage longevity

Volume D06, Advanced agriculture, genetics and seed preservation. Chapter status: complete draft, written 2026-12-04 by the D06 writer run (DONE in PLAN.md). Not reviewed by a seed technologist or plant breeder. Not field tested. No seed was dried, stored or tested in writing it. Arithmetic was re-run in code: `manuscript/D06/calc/ch01_calc.py`, output `ch01_calc.out.txt`. Numbers marked `[UNVERIFIED]` were not checked against a source this run; they are listed in section 17 for the verifier task.

This chapter folds in the whole of the earlier draft `development/D06/D06-ch1-20261204T080000Z-seed-moisture-longevity-and-regeneration-size.md` (sections 1 to 11 and 13 to 17: moisture, drying, storage-life rules, oven method, emergency checks, batch sheet, failure table). Its germination-test material is rebuilt in ch 2, and its regeneration-size material in ch 3. It also uses the viability-equation material of `development/A02/A02-ch-seed-saving-population-isolation-viability-and-reserve-20261204T011109Z.md` (section 8.6), and the seed-saving rules of the central Alberta library Volume 2 chapter 1 section 7 (`central-alberta-library/v02-c01-gardening-seeds.md`). A02 has no manuscript plan yet, so it is cited here by its library volume: "Vol 2 Ch 1" is the starter-library volume on gardening and seed saving. Hygiene and shelf life of eaten grain are in Vol 2 Ch 3.

Region: the baseline is central Alberta (about 53 degrees N): a long, dry, very cold winter, a short growing season, a harvest that ends in September and early October, and a dry-air indoor winter. These conditions help seed storage. Wet climates make everything in this chapter harder; the method for them is in section 12.

## Purpose and when to use this chapter

You have seed that must be alive next year, or in five years, or in twenty. This chapter tells you how to find out how wet it is, how to dry it to a safe level with only a balance and dry weather, how to seal and store it, and how long it will probably last. It is the chapter that decides whether saved seed is still a living thing when the community needs it.

The seed you keep is the scarcest object in an agricultural recovery. A lost variety cannot be bought back. Read sections 1 to 5 before the next harvest. If you have one hour and a handful of seed, do sections 7 and 9.

## 1. Safety warnings first

1. **Mouldy seed is never food, feed or sowing stock.** Stored grain and seed that has been damp can carry moulds that make toxins which are not destroyed by cooking. Maize, peanuts, tree nuts and wet-stored cereals are the worst cases. Do not taste "to check". Do not feed a visibly mouldy lot to people, hens, pigs or any other animal. Burn or bury it away from water. See A03 for poisoning, and C10 for food recovery after crop failure.
2. **Ergot.** Rye and other cereals can carry hard, purple-black, banana-shaped bodies in place of grains in the head. These are poisonous to people and animals. Remove them by hand or by floating in salt water before any seed is stored or ground; never grind a lot that still contains them. Medical and veterinary effects are in A03 and D03.
3. **Dust.** Dry-seed dust from threshing, cleaning and sieving irritates the lungs and can start allergic or chest illness (farmer's lung). Work outdoors or in a draughty place with a cloth over mouth and nose, wet the floor to bind dust, and do not work in a closed shed with a dusty lot. Dust clouds in a closed space can burn or explode: keep flame, sparks and hot stove surfaces away from dusty air [UNVERIFIED threshold, but the hazard is well known].
4. **Treated seed is not food.** Seed from old-world sources may be dyed or coated with fungicide or insecticide (pink, blue, green or orange colour is a warning). Treat any coloured seed of unknown origin as poisonous: do not eat it, do not feed it, wash hands after handling, and do not save it for food. It may be used for sowing only if the coat is intact and the crop will not be eaten until the community has decided otherwise (D02, C11).
5. **Heat and fire.** Drying over a stove or in an oven concentrates fire risk and, with charcoal or a closed stove, carbon monoxide. Never leave a seed-drying oven unattended; keep it ventilated and away from sleeping rooms (A01).
6. **Caustic desiccants.** Quicklime (calcium oxide) is a caustic powder and burns skin and eyes; wood ash and lime mixtures can too. If you use them as a desiccant, keep them in a cloth bag inside a separate sealed container, never loose with the seed, and see A03 for eye and skin burns (flush with clean water for at least 15 minutes).
7. **Do not store seed in a container that once held chemicals.** Fuel, pesticide, bleach and fertiliser containers taint seed and can poison people who later reuse the seed as food.
8. **Rodents, insects and fire.** One store is one disaster. Keep at least two lots in two separate buildings (ch 7).

## 2. Prerequisites and cross-references

- A balance that reads to at least 0.1 g for samples of 50 to 200 g. If none is available, make a two-pan beam balance and a mass set from water volumes (1 mL of clean water weighs 1 g near 4 degrees C; A07 ch 1 and ch 4, A04 for the beam). A balance that reads to 1 g only is acceptable if the sample is 500 g or more; the error is then at most 0.2 percentage points of moisture.
- Arithmetic: percentages, powers of two, logarithms in section 10 only. The calculation card in section 14 needs only multiplication and division.
- A heat source with a rough temperature: the drying methods in section 7 use no thermometer.
- Seed hygiene: ch 3 for how seed is harvested and cleaned, and ch 2 for how the result is tested.
- Containers: glazed ceramic (A04 and CERAMICS-001, CERAMICS-002 for sealable jars), glass, metal tins with soldered or wax-sealed lids.
- Cold storage sites and winter conditions: B01 and B03 volumes.

## 3. What is happening inside a seed

A dry seed is a living thing in a very slow state. It is alive but nearly stopped. Three things shorten its life: water inside the seed (moisture content), heat, and time. You control the first two.

Moisture content (written MC) is the share of the seed's total mass that is water. In this volume MC always means **wet-basis** (fresh-weight): MC = (W - D) / W, where W is the mass of the sample as it is and D its mass after all water is driven off. A sample of 100 g that weighs 88 g dry has MC 12.0 per cent (script).

Seed comes to a balance with the air around it. In damp air it takes water up, in dry air it gives it up, and the moisture it settles at depends on the humidity of the air and on the seed's oil content. Starchy seed (wheat, barley, peas, beans) settles at a higher MC than oily seed (flax, sunflower, canola, brassica) in the same air. That is why oily seed must be stored drier than cereal seed by MC, even though both sit at the same humidity. Do not copy a MC target from one species to another without checking this.

**Orthodox, recalcitrant and intermediate seed.** Almost all grain, pulse, vegetable and flower seed is *orthodox*: it can be dried hard and chilled and lasts longer for it. Some seed is *recalcitrant*: it dies if dried, and cannot be stored dry. Typical cases are avocado, mango, citrus types, oak (acorn), horse chestnut and cocoa. Others are *intermediate*: they tolerate some drying but not the lowest levels and do not survive deep freezing. For these the only safe preservation is to keep the plant growing (a living collection) or to sow the seed fresh. Everything below applies to orthodox seed. In central Alberta the recalcitrant case rarely matters for crops, but it matters for acorns, nuts and some fruit-tree seed (ch 6).

**Rules of thumb (Harrington).** Storage life of orthodox seed roughly doubles for each 1 percentage point of MC lost (between about 5 and 14 per cent) and roughly doubles for each 5.6 degrees C (10 degrees F) of storage temperature lost (between about 0 and 50 degrees C) [secondary sources, wording of range UNVERIFIED]. These are approximations. The A02 viability equation in section 10 is better for cereals but was fitted to wheat only; section 10 says how much to trust each.

**The two levers.** Drying costs a balance and a dry week. Cooling costs a cellar. Compare their effect (script): drying 4 points (10 to 6 per cent) is a factor of 2^4 = 16; cooling by 10 degrees C is 2^(10/5.6) = 3.45. Dry first.

**The lower limit.** Below about 5 per cent MC extra drying stops helping and very dry oily seed can be harmed [UNVERIFIED range]. Genebank standards work at about 3 to 7 per cent MC, dried at 10 to 15 per cent relative humidity and 10 to 20 degrees C, then sealed and held at about -18 degrees C [FAO genebank standards as summarised in secondary sources; the primary text was not read this run, UNVERIFIED]. A community can reach roughly the dry part of that range with a sealed jar and desiccant; it can reach the cold part only in a winter store (section 11).

## 4. Condition tiers

- **Standard.** A seed-drying room or cabinet held at 10 to 15 per cent relative humidity and 15 to 20 degrees C, a moisture meter, foil or glass packs, and a freezer or a deep cold store near -18 degrees C. This is the genebank method and is not available in the first years.
- **Resource-constrained (the working method).** Sun and shade drying in dry weather, oven-dry moisture checks by balance, sealed jars with a desiccant in a cloth bag, and the coolest dry place available: a cellar, an unheated north room, a winter-frozen outbuilding.
- **Emergency (no balance).** Snap and bite checks (section 9), seed sealed in glass or glazed ceramic, kept cool and dark, with a portion sown every year (section 14).
- **Last resort (no safe store).** Grow every important variety out each season as a living collection and share seed among households so no lot rests on one site (ch 7).

## 5. Materials, tools and how to make them

**Balance and masses.** A two-pan beam balance and a set of masses made by filling a container of known volume with clean water (1 mL = 1 g), or by trimming lead-free metal to match (A07 ch 1). Calibrate it against water: a flat-bottomed cup of 100 mL of water should balance 100 g, and the balance should return to level when the pans are swapped.

**Drying tray.** A shallow frame 0.5 m by 0.5 m of sawn lath (A06 for woodworking) with a bottom of woven cloth or net, so air passes above and below. Stack trays on a rack with at least 10 cm between them. Make several; a 1 to 3 cm bed of seed per tray is the working depth.

**Moisture dishes and oven.** Light metal or glazed ceramic dishes of 100 to 200 mL, each labelled and weighed empty. For oven drying use any controlled low heat: a baking oven with a thermometer, a stove oven door left ajar, or a covered clay dish on a steady warm hearth. Section 7 gives the procedure when no thermometer exists.

**Sealable containers (best first).**
1. Glass jars with rubber or fat gaskets and a clamp lid. Best, because you can see inside.
2. Glazed ceramic jars with a lid sealed by beeswax or tallow (A04, CERAMICS-001).
3. Metal tins or cans with a tight lid, sealed with wax.
4. Heavy plastic or foil bags, heat-sealed or tied and waxed, kept inside a rigid second container as rodent protection. Plastic is a short-term choice; rodents and insects chew through it.
Paper alone is not a seal. Cloth bags are only for desiccant.

**Desiccant.** A dry, powdery or granular material that takes water from the air in the jar. Options, best first. Each needs its capacity measured (section 8): silica gel salvaged from packaging (dry it first by gentle oven heat, and note its capacity by weighing before and after exposure); dried rice or dry wheat bran (weak, but safe); wood ash (dry the ash first; it is alkaline, keep it out of the seed); quicklime (strong, but caustic, see warning 6). **No capacity figure is given here for any desiccant, because none was verified. Measure it** as in section 8.

**Labels.** Pencil on wood, bark or paper, one label inside and one outside. Ink fades and runs. A lost label is a lost variety.

**Tools to make or borrow:** sieves (A04), a funnel, a scoop, a cloth for lining dishes, a stirring stick.

## 6. How to read a moisture figure in practice

A seed lot has one MC per measurement, but a pile is not uniform: the top dries first, the centre of a heap stays wet. Always sample from **at least three places and depths**, mix the handfuls, and then take the weighed sample from the mix.

Seed re-absorbs water within minutes in open air. Weigh and seal quickly, and cool the dried sample in a closed jar, not in the open.

## 7. Method A: moisture content by oven-drying (balance and gentle heat)

This is the reference method for a community that has a balance. It has no meter and no thermometer requirement, but it is slow.

**Formula.** MC = (W - D) / W, as above. Genebank and seed-testing practice for the oven reference is a controlled dry heat, for example about 103 degrees C for about 17 hours for many species, or about 130 degrees C for shorter times for others (ISTA rules) [UNVERIFIED: the ISTA text was not consulted; do not rely on these times until checked]. You will not usually have such control. The method below is a safe approximation: heat gently and for long, and drive off water to a constant mass.

**Steps (resource-constrained).**
1. Mix a sample from at least three places in the lot. Take 20 to 50 g if you have a balance reading 0.1 g, or 100 to 200 g for a coarser balance. Use at least 50 g if you can; very small samples dry the same way but the weighing error is larger.
2. Weigh the clean dry dish. Weigh the dish and seed. Subtract: W (fresh mass). Record all three weights.
3. Spread the seed in a thin layer in the dish. Heat gently and steadily: aim for air temperature near the point where the dish is too hot to hold for long but does not scorch the seed. If you have a thermometer, hold 100 to 105 degrees C for a cereal sample [UNVERIFIED]. Without a thermometer, use a low steady heat for 17 to 24 hours and treat the result as an approximation. The seed must stay the colour it started: a darkening or a toasty smell means overheating. Discard a scorched sample and start again with a new one.
4. Cool the dish in a sealed jar for 15 to 30 minutes. Weigh quickly. Return to heat for another hour or two, cool, weigh again. When two weighings differ by less than 0.1 g per 100 g, the sample is dry. Record that mass D.
5. Compute MC = (W - D) / W. Run **two** samples. If the two MC values differ by more than 0.5 percentage points, run a third and take the middle value.

**Worked example 1.** A 250.0 g sample of barley weighed 221.5 g dry. MC = 28.5 / 250 = 11.4 per cent (script).

**Limits.** Oily seed can lose volatile compounds in prolonged heat, so MC is slightly over-read [size UNVERIFIED]. A sample taken from the top of a heap reads dry; always sample from several depths. A thermometer-free oven is an approximation of the reference method, so treat results within about 1 percentage point of a decision line as uncertain.

## 8. Method B: drying to a target, and how much water to remove

**Formulas.** For seed mass m at MC1 dried to MC2 (wet basis):
- dry mass D = m x (1 - MC1)
- final mass F = D / (1 - MC2)
- water to remove = m - F

**Worked example 2.** Dry 1.000 kg of seed from 12 to 6 per cent. D = 0.880 kg, F = 0.880 / 0.94 = 0.9362 kg, water to remove = 63.8 g. Dry 1.000 kg from 14 to 7 per cent: remove 75.3 g. Dry 10.000 kg from 10 to 5 per cent: remove 526.3 g. Dry 25 kg of 15 per cent grain to 10 per cent: remove 1,388.9 g (all script).

| Lot | MC1 | MC2 | Water to remove | Final mass |
|---|---|---|---|---|
| 1 kg | 12% | 6% | 63.8 g | 936.2 g |
| 1 kg | 14% | 7% | 75.3 g | 924.7 g |
| 1 kg | 14% | 10% | 44.4 g | 955.6 g |
| 0.5 kg | 13% | 8% | 27.2 g | 472.8 g |
| 10 kg | 10% | 5% | 526.3 g | 9,473.7 g |
| 25 kg | 15% | 10% | 1,388.9 g | 23,611.1 g |

Do not mix up the two bases. Dry-basis moisture (water over dry mass) is a larger number: 12 per cent wet-basis is 13.64 per cent dry-basis. Every figure in this volume is wet-basis unless stated.

**Drying procedure.**
1. Spread seed 1 to 3 cm deep on trays in shade with moving, dry air. Do not leave seed in strong direct sun on a hot day; heat above about 35 to 40 degrees C can damage some seed [UNVERIFIED threshold]. Warm dry air beside a stove is better than hot sun.
2. Turn the seed by hand twice a day.
3. Each day, take a side sample and run Method A, or weigh the whole tray if its dry mass is known (see below).
4. Stop when the target MC is reached. Do not over-dry seed that is already at target.
5. Cool, then seal at once (section 11).

**Tracking by weight alone.** Weigh the whole lot once, compute D from its MC1, and from then on weigh the lot each day: the lot has reached MC2 when its mass equals F = D / (1 - MC2). This avoids repeated oven sampling. The first MC1 must be measured; later days need only the balance. Re-measure by Method A at the end as a check.

**Desiccant sizing.** If the desiccant takes up c grams of water per gram of dry desiccant (measure c: weigh a known mass of desiccant, expose it in the closed jar with damp seed, weigh again after a week), the mass needed is water-to-remove divided by c. Example (script): to remove 63.8 g with c = 0.2 g/g needs 319 g; with c = 0.1 g/g needs 638 g. Desiccant is a finishing step, not a main drier: dry the seed in air first, then seal seed and a cloth bag of desiccant together. If the lot is wetter than about 12 to 14 per cent when sealed, mould forms before any desiccant can help [UNVERIFIED threshold]; dry first.

## 9. Method C: emergency checks without a balance

These are weak tests. They cannot prove a lot is safe, and they must not be used for a lot you cannot replace.

- **Snap or bite.** A dry cereal grain breaks with a crisp snap when bitten or hit; a damp one dents or bends. A dry pea or bean shatters when struck on a hard surface; a damp one flattens. A dry seed rattles in a jar.
- **Rice-in-jar test.** Place a small amount of dry salt in a closed jar with a sample of seed; if it clumps after a day, the air is still damp. Qualitative only.
- **Hand test.** Seed that feels cool and slightly clammy, clumps, smells musty, or sticks to the hand is too damp.
- **Float test.** Hollow or insect-eaten seed floats in water; sound seed sinks. A sinking seed is not proof it is alive.
- **Cut test.** A firm white or cream interior is a weak sign of life; shrivelled, brown or powdery means dead. A germination test (ch 2) is the only reliable check.

If you have only these, dry the lot longer than you think necessary, keep it sealed and cool, and sow a share every year (section 14).

## 10. Method D: how long will it keep

You need two things: one measured point on the curve (a germination test now, or a known age and condition), and a rule for the factor that changes it.

**Rule 1: Harrington multiplier.** Life multiplier = 2^(dMC) x 2^(dT / 5.6), where dMC is the fall in MC (percentage points) and dT the fall in temperature (degrees C), valid for orthodox seed between about 5 and 14 per cent MC and about 0 and 50 degrees C [UNVERIFIED range].

Worked example 3 (script): dry from 10 to 6 per cent at the same temperature gives 2^4 = 16 times the life. Cool by 11.2 degrees C and dry by 3 points: 2^3 x 2^2 = 32 times. Cool by 10 degrees C alone: 3.45 times. Dry by 2 points and cool by 10 degrees C: 4 x 3.45 = 13.8 times. The rule fails at the extremes: a 5-point drop with a 20 degree drop gives 380 times, which is out of the tested range, and must not be used.

**Rule 2: the viability equation (Ellis and Roberts, 1980).** For many orthodox crops the loss of viability follows a regular curve. Viability in probit units v = Ki - p / sigma, where Ki is the initial viability in probits (probit 0 = 50 per cent, 1.036 = 85 per cent, 2.326 = 99 per cent), p is the time in storage in days, and sigma is a spread in days set by moisture m (per cent, wet-basis) and temperature t (degrees C):

log10(sigma) = KE - CW x log10(m) - CH x t - CQ x t^2.

For wheat, two published constant sets, read in the A02 draft from a secondary compilation (the primary papers were not opened, so both sets are [UNVERIFIED]):
- Set A: KE 9.04, CW 5.18, CH 0.0351, CQ 0.000475
- Set B: KE 9.42, CW 5.86, CH 0.0329, CQ 0.000478

Time from 99 per cent to 85 per cent germination = (2.326 - 1.036) x sigma = 1.290 x sigma. Time from 99 to 50 per cent = 2.326 x sigma.

Worked example 4, by hand and script. Wheat, set B, 12 per cent MC, 20 degrees C: log10(sigma) = 9.42 - 5.86 x log10(12) - 0.0329 x 20 - 0.000478 x 400 = 9.42 - 6.3240 - 0.658 - 0.1912 = 2.2468; sigma = 176.5 days; time from 99 to 85 per cent = 1.290 x 176.5 = 228 days = 0.62 years. Set A on the same case gives about 1.3 years. The two sets differ by 1.7 to 2.8 times across the table; **read them as a range, not a prediction**.

**Table 10.1: years from 99 to 85 per cent germination, wheat, set A / set B (script).**

| MC | -18 C | 0 C | 5 C | 10 C | 20 C | 30 C |
|---|---|---|---|---|---|---|
| 10% | 76.9 / 35.1 | 25.6 / 12.8 | 16.6 / 8.5 | 10.2 / 5.4 | 3.3 / 1.8 | 0.8 / 0.5 |
| 12% | 29.9 / 12.1 | 10.0 / 4.4 | 6.5 / 2.9 | 4.0 / 1.9 | 1.3 / 0.6 | 0.3 / 0.2 |
| 14% | 13.5 / 4.9 | 4.5 / 1.8 | 2.9 / 1.2 | 1.8 / 0.7 | 0.6 / 0.3 | 0.1 / 0.1 |
| 16% | 6.7 / 2.2 | 2.2 / 0.8 | 1.5 / 0.5 | 0.9 / 0.3 | 0.3 / 0.1 | 0.1 / 0.0 |

**How to read it.**
1. The store dominates. The same 12 per cent wheat keeps 85 per cent germination for 0.6 to 1.3 years in a 20-degree house, and 2.9 to 6.5 years at 5 degrees C.
2. The 1-per-cent rule is optimistic for wheat in this range. Dropping 12 to 11 per cent multiplies life by (12/11)^CW = 1.57 (set A) to 1.67 (set B), not 2. Cooling 10 to 5 degrees C multiplies it by 1.59 to 1.63 (script).
3. The equation was fitted to wheat. **Do not borrow wheat's constants for barley, oats, peas, flax or vegetables** except as a rough guide; those species have their own constants in the literature, not read in this run.
4. It works down to about 9 to 10 per cent MC for most cereals; below that, the log-moisture relation weakens and extra drying brings little or no gain [UNVERIFIED].
5. The 99 per cent starting point is a model assumption; real lots start lower. Subtract your own starting germination, test (ch 2), and use the equation only for how fast things get worse.

**Planning table (practical stores, wheat, set A-set B, years to 85 per cent):** heated house, 14 per cent: 0.3 to 0.6; heated house, 12 per cent: 0.6 to 1.3; cool dry cellar, 12 per cent, 5 degrees C: 2.9 to 6.5; sealed 10 per cent jar at 5 degrees C: 8.5 to 16.6; winter shed at 0 degrees C mean, 14 per cent: 1.8 to 4.5; freezer at -18 degrees C, 12 per cent: 12.1 to 29.9 (script).

A shelf rule from the older library text ("cereal seed keeps 3 to 5 years, declining") is only right for a cool, dry, sealed store. In a warm house the same seed is down to 85 per cent in one year or less.

## 11. Sealing and storing

1. **Cool the seed** to near room or cellar temperature before sealing, so it does not sweat inside the jar.
2. **Fill the container to within 2 cm of the lid.** A nearly full jar holds little air. Air in the jar is small: a 1 litre jar at 20 degrees C and 80 per cent relative humidity holds about 0.014 g of water (using 17.3 g per cubic metre at saturation [UNVERIFIED, from memory]), against about 30 g of water in 500 g of seed at 6 per cent MC. The jar is therefore a good seal if the lid is tight: the headspace moves the MC by only 0.003 points. What moves it is opening the jar: 30 daily openings at 80 per cent air add about 0.4 g, or 0.08 points of MC (script). Open jars rarely and quickly.
3. **Add desiccant** in a cloth bag if used, kept apart from the seed.
4. **Seal**: gasket and clamp, or wax along the whole lid joint.
5. **Label** inside and outside: variety, harvest year, field, MC and how measured, date sealed.
6. **Place** in the coolest dry dark place available, on a shelf off the floor, and out of reach of rodents. In central Alberta a frost-free unheated cellar or north room stays near 0 to 5 degrees C through winter [region-specific, UNVERIFIED]; a deep-frozen outbuilding in January is colder, but the seed must be dry before freezing to avoid ice damage in the seed [damage threshold about 12 to 14 per cent MC, UNVERIFIED]. Bring a frozen jar into warmth **unopened** and let it come to room temperature before opening, so moisture does not condense on the cold seed.
7. **Duplicate**: a second jar of the same lot in a second building (ch 7).

## 12. Wet climates and wet harvests

Where drying air is not available (maritime and rainforest volumes, B04 and B06; a wet Alberta autumn), dry beside a stove, in a ventilated warm room, or in a drying box with a gentle fire outside and a flue to keep gas out. Keep the temperature low (warm to the hand). In a very wet region, seal seed with desiccant right after drying and re-check the desiccant monthly. If seed cannot be dried below about 14 per cent, plan to **sow it within one season** and keep only what can be grown out again; accept that long-term seed will be a living collection, not a store.

## 13. Inspection, tests and maintenance

- Check sealed jars monthly in the first season, then twice a year: condensation inside, musty smell, insect holes or fine dust, lid and wax intact. Any sign means: open, inspect, re-dry, re-seal; discard visibly mouldy seed.
- Re-test germination at set times (ch 2): every year for lots you cannot replace; every 2 to 3 years for cool dry storage [interval UNVERIFIED]; and at once if anything changes in the store.
- Re-measure MC when you re-seal.
- Keep a written log (section 15).
- Rotate: sow the oldest viable seed first and replace it with new seed from the grow-out (ch 3).

## 14. Standard, constrained and emergency variants

| Step | Standard | Resource-constrained | Emergency |
|---|---|---|---|
| Measure MC | meter or reference oven | balance and gentle oven (Method A) | snap and bite (Method C) |
| Dry | drying room 15% RH | trays in shade, stove air, desiccant | spread thin, turn daily, long dry |
| Seal | foil packs, glass | glass or ceramic jar, wax or gasket | any airtight jar, wax joint |
| Store | -18 C | cellar, north room, winter shed | coolest dry place |
| Reserve | genebank duplicate | two sites | sow a share each year |
| Test | germination lab | 100- or 400-seed test (ch 2) | sow a small plot early |

## 15. Batch sheet (print and copy)

Variety ______ Crop ______ Harvest year ____ Field ______ Plants harvested ___ (pollination type ___)
Cleaned by ______ date ______ Weight of lot ______ g
MC at harvest __% MC after drying __% (Method A, __ runs; dish masses ______)
Container ______ Desiccant ______ (capacity c = __ g/g) Sealed on ______ Wax / gasket ______
Store (place) ______ Mean temperature __ degrees C (range __ to __)
Germination test: date ____ n=__ normal=__ p=__ interval __ to __ (ch 2)
Re-test due ____ Duplicate lot at ______ Notes ______

## 16. Failure modes and troubleshooting

| Symptom | Likely cause | Action |
|---|---|---|
| Mouldy seed or musty smell | sealed above safe MC, damp store, leaking lid | discard visibly mouldy seed; re-dry the rest; re-test; do not feed to people or animals |
| Condensation on jar inside | seed warm when sealed, or temperature swings | open, re-dry, cool before re-sealing; store where temperature is steady |
| Weevil holes, fine dust, small beetles | insects in the lot at harvest or entered later | isolate the jar; sieve and winnow; cold-treat the sealed jar in a winter-frozen place for several weeks [dose and time UNVERIFIED]; check neighbouring lots |
| Germination falls faster than predicted | MC higher than measured, warm store, old seed | re-measure MC; apply section 10; grow out now |
| MC reading unstable between samples | non-representative sample, sample re-wetted in air | sample three depths; cool in a closed jar; weigh quickly |
| Seed will not dry below 15 to 20 per cent, is soft or fatty | recalcitrant or intermediate species | do not dry further; sow fresh or keep growing |
| Rodent damage | paper or plastic only | rigid container; metal-lined shelf; second store |
| Lost label | pencil only on paper that got wet | label inside and outside in pencil; keep a log |
| Seed sprouted in the jar | wet seed or sealed while wet | discard sprouts; re-dry the rest |
| Wax seal cracked | cold shrinking, handling | re-wax; check for damp inside |

## 17. Resource use, environment and limits

Resource use is small: trays, a balance, jars, wax, fuel for gentle heat. The cost that matters is attention. Regional limits: a humid autumn (the dry, prairie and boreal volumes B02 and B03 describe the usual Alberta case) can leave grain at 16 per cent or more; hot lowlands shorten life in step with Harrington; cold storage in Arctic climates (B01) is easy but needs dry seed to avoid freeze damage.

## 18. Risks and specialist review

- Mould toxins (warning 1) and ergot (warning 2): cleaning and sorting must be done by someone told what to look for; A03 and D03 hold the clinical and veterinary side.
- Treated seed (warning 4): refer to D02 and C11.
- Specialist review before reliance: a seed technologist (species MC targets, oven times, desiccant choice), and a plant breeder (viability constants for each crop).

## 19. Figure list

1. D06-F01. A seed lot being sampled from three depths with a scoop, labelled "top, middle, bottom, mix".
2. D06-F02. A drying tray frame, 0.5 m by 0.5 m, with a cloth bottom, shown on a rack with 10 cm spacing.
3. D06-F03. A sealed jar with seed, a cloth bag of desiccant, a wax-sealed lid and a label inside and outside.
4. D06-F04. Chart of years to 85 per cent germination against MC for four temperatures (wheat, both constant sets as a shaded band), from Table 10.1.
5. D06-F05. Flow chart: measure MC, dry, check weight, seal, store, test, sow oldest first.

## 20. Cross-references

D06 ch 2 (germination testing), ch 3 (saving seed and regeneration size), ch 7 (seed bank design and reserves). A04 (balances and metal tins), A06 (woodworking), A07 ch 1 and ch 4 (measurement, units), A03 and D03 (poisoning from moulds and ergot), D02 (treated seed, lime and ash), CERAMICS-001 and CERAMICS-002 (sealed glazed jars), B01 to B04 (climate and cold stores), C10 (food after crop failure), A02 (by library volume: Vol 2 Ch 1 section 7, and the A02 draft on seed-saving, population, isolation, viability and reserve).

## 21. Sources and verification

- Earlier draft, `development/D06/D06-ch1-20261204T080000Z-seed-moisture-longevity-and-regeneration-size.md`: the structure, the MC and water-removal formulas, Table 8.1 and the Harrington multipliers, folded in whole. That draft read the following secondary excerpts on 2026-12-04, not re-read here: FAO Genebank Standards (document aj680e) and CASRAI summaries (-18 degrees C plus or minus 3, MC 3 to 7 per cent, dried at 15 to 20 degrees C and 10 to 15 per cent RH); Harrington's rules on SavePlants.org and a Bayer Crop Science page. All of these are secondary and all are marked [UNVERIFIED].
- `development/A02/A02-ch-seed-saving-population-isolation-viability-and-reserve-20261204T011109Z.md` section 8.6: the viability equation, the wheat constant sets (from the "viabilityconstants" compilation, which cites Hong, Linington and Ellis 1996; the primary papers were not opened) and Table 7.
- `central-alberta-library/v02-c01-gardening-seeds.md` section 7 (seed saving rules, storage, ergot and mould warnings, test by float and snap).
- Arithmetic: `manuscript/D06/calc/ch01_calc.py` and `ch01_calc.out.txt`. Re-run in this chapter's writing run; hand-checked: Example 1, Example 2 (1 kg 12 to 6 per cent), Example 4 (sigma = 176.5 days). Not re-run by a second person.
- No seed was dried, stored or tested. No web lookup was made for this chapter.

**[UNVERIFIED] items for the verifier task (X18):**
1. FAO genebank MC range (3 to 7 per cent), RH and temperature.
2. Range of validity of Harrington's rules (5 to 14 per cent MC, 0 to 50 degrees C).
3. ISTA oven times and temperatures (103 degrees C for 17 h; 130 degrees C).
4. Temperature limit for sun-drying (35 to 40 degrees C).
5. Mould-risk MC threshold on sealing (12 to 14 per cent) and freeze-damage threshold (12 to 14 per cent).
6. Saturation vapour content of air at 20 degrees C (17.3 g per cubic metre).
7. Wheat constant sets A and B; no constants were checked for any other crop.
8. Over-reading of MC in oily seed in the oven; cold treatment dose for insects.
9. Cellar and winter-shed temperatures in central Alberta.
10. Dust explosion hazard figures; no concentration is given.
