# A02 — Seed rate, seed-lot arithmetic and calibrating a hand or ground-wheel sower

Status: DRAFT, calc-checked (review/calc/a02_seed_rate_checks.py, output saved beside it). Not field-tested. Not reviewed by an agronomist. Written 2026-12-03. Follows A02 "Draft power and ploughing" and builds on Vol02 Ch2 §3 (seed) and §6 (planting). Read the verification status in §20 before relying on any number.

## 1. Purpose
To let a grower decide, for any seed lot in hand, (a) how many kilograms to sow on a given area, (b) how to make the hand or the machine actually deliver that amount, and (c) how much of the harvest must be kept back as next year's seed. The common failures this prevents are sowing the seed pile too thin (poor stand), too thick (seed eaten that should be food), and discovering in spring that the seed has run out.

## 2. Principles
1. **Count plants, not kilograms.** A crop needs a number of plants per square metre. The kilograms follow from seed size and survival. Seed size varies from lot to lot and year to year, so a kilogram figure copied from a book is only a first guess (Alberta Agriculture Agdex 100/22-1).
2. **Rate formula (metric).** Seed rate (kg/ha) = plants per m² × TKW (g) ÷ survival (decimal) ÷ 100. TKW is the thousand-kernel weight in grams. Survival is germination minus field loss. The same source gives the imperial form (lb/ac = plants per ft² × TKW ÷ survival ÷ 10.4).
3. **Survival is less than germination.** Alberta Agdex 100/22-1 gives cereal seedling mortality typically 5–20 %, so a working cereal survival is 0.80–0.90. Manitoba Agriculture states that 3–5 % of viable seed will not produce a plant even in normal conditions. Use 0.80 for rough seedbeds, 0.85 normal, 0.90 only for a good seedbed and good seed.
4. **Target densities are ranges.** Alberta's table gives wheat 16–30 plants/ft² (about 172–323 per m²), lower in dry districts. A ground that is dry, or seed that is scarce, justifies the low end; weedy ground or a short season justifies the high end (same source: higher density helps weed competition and advances maturity by a few days).
5. **A germination test of 20 seeds is a rough guide only.** See §8.5: 18 sprouted of 20 is consistent with true germination anywhere from about 70 % to 97 %.
6. **Seed is the only thing that cannot be eaten and replanted.** The decision to keep seed is a community rule made before the harvest (Vol02 Ch2 §3.3).

## 3. Prerequisites
- A seed lot that is identified (crop, field, year) and not treated. **Treated seed (pink, red, blue, green or orange dye) is poisonous: plant only, never feed or eat, never burn, wear gloves, label "PLANT ONLY — POISON" (Vol02 Ch2 §3.1).**
- A weighing method good to about 1 g, e.g. the balance of D10 Ch1 (mass, weighing and density), and a way to count seeds (a tray, a spoon with a notch, or a board with 100 shallow holes).
- Measured field areas (A04 measuring chapters; Vol02 Ch2 §5).
- A germination test done to Vol02 Ch2 §3.2, preferably with the larger sample of §8.5 here.

## 4. Materials, tools and how to make them
**4.1 Counting board.** Hardwood board about 20 cm × 20 cm, 100 conical dimples in a 10 × 10 grid, each dimple a little larger than the seed. Sweep seed over it, fill every dimple, tip the rest off; each fill is 100 seeds. Make one board per seed size class (small: flax, brassica; medium: cereals; large: peas, beans). Drill the dimples with a bow drill and a rounded punch made by Vol04 methods; no purchased part.

**4.2 Measuring cups.** A tin or horn cup of known volume, calibrated by weighing the seed it holds (§8.4). Mark the cup rim with the lot and the grams-per-level-cup.

**4.3 Trays for the swath test.** Ten shallow trays or cloth squares of 0.1 m² each (e.g. 0.25 m × 0.40 m). Shallow rims keep seeds from bouncing out; a bed of straw or a cloth in the tray reduces bounce (reasoned, not tested).

**4.4 Ground-wheel measure.** A wheel or roller of known diameter and a long cord to measure its circumference (cord around the rim, then measure the cord). Circumference C = π × D.

**4.5 Marks.** A 10 m cord with knots every metre and two stakes. 30 m of cord and stakes also serve the draft chapter.

## 5. Substitutions and alternatives
- No balance: weigh by volume with a calibrated cup (§8.4), and calibrate the cup once against a borrowed or home-made balance.
- No counting board: count 10 groups of 50 into a bowl, which takes a few minutes. Count 500 or more seeds for TKW when the scale reads only to 1 g (§8.3).
- No ground wheel: use the hand tray test and the strip method of §8.4.
- No seed drill: dibble peas, drop seed from a bag with a notched spout along a furrow, or broadcast.

## 6. Four operating conditions
**Standard.** Seed lot tested on 400 seeds; TKW measured on 500+ seeds; seed rate calculated at survival 0.85–0.90; drill or broadcast calibrated by the tray test.
**Resource-constrained.** Germination from 100 seeds; TKW from the lot by weighing whatever count the scale supports (§8.3); hand broadcast with strip calibration; add one-third to the rate if germination is under 80 % (Vol02 Ch2 §6.2).
**Emergency (seed scarce).** Sow at the low end of the target density (§8.7), on the best-prepared ground only, and sow a smaller area well rather than a larger area thin. Plant the multiplication plot (§8.9) first. Keep the second reserve in a separate building.
**Last resort (germination below 60 % or no reserve).** Test again with 100 seeds from a different part of the lot. Sow at the survival you measured, not a hoped one, on a small plot, and treat the harvest as seed only. Do not eat it.

## 7. Step-by-step
1. Sort the lot: sieve and winnow (Vol02 Ch2 §3.3), pick out ergot, smut, wild oats.
2. Measure TKW (§8.3). Record it on the seed card.
3. Run the germination test (§8.5). Record the count and the sample size.
4. Choose survival: germination minus 5–10 percentage points for field loss in a good seedbed, more in a rough one.
5. Choose target plants per m² from the crop table (§8.2) within the stated range.
6. Compute kg/ha and kg for the field (§8.1). Compute grams per m².
7. Calibrate the sower (§8.4 for hand, §8.6 for tray test, §8.8 for a ground-wheel drill).
8. Sow a short trial strip; weigh what is left; compare with the plan.
9. Sow; cover seed 2.5–5 cm for cereals (Vol02 Ch2 §6.3).
10. Count seedlings in 10 sample squares of 0.25 m² (a stick frame 0.5 m × 0.5 m) two to three weeks after emergence. Divide the average by 0.25 for plants per m². Record against the target; this is the real test of §8.1.
11. Record in the field sheet (§13).

## 8. Measurements and formulas, each with a worked example

### 8.1 Seed rate from target plants
Formula: R (kg/ha) = P × TKW ÷ S ÷ 100, where P is plants per m², TKW in grams, S survival as a decimal. In grams per m²: R/10.
Source's own worked examples reproduce by script: wheat 16 plants/ft², TKW 35 g, S 0.90 gives 59.8 lb/ac (source says 60); at 30 plants/ft² gives 112.2 lb/ac (source says 112). The metric form agrees with the imperial form to 0.4 %.
Worked example: wheat, hard red, P = 250 per m², TKW = 34 g, S = 0.85. R = 250 × 34 ÷ 0.85 ÷ 100 = 100.0 kg/ha = 10.0 g/m². A field of 0.8 ha needs 80.0 kg. Seeds per m² = 250 ÷ 0.85 = 294.

### 8.2 Crop table (Alberta Agdex 100/22-1, converted)
Columns: target plants per m² as given by the source; TKW range as given; resulting range at survival 0.90 (low TKW) to 0.80 (high TKW). Script S2.

| Crop | Plants/m² | TKW (g) | Seed rate kg/ha |
|---|---|---|---|
| Wheat, hard red | 250 | 31–38 | 86–119 |
| Wheat, CPS | 250 | 39–50 | 108–156 |
| Wheat, durum | 210 | 41–45 | 96–118 |
| Barley, 2-row | 210 | 40–50 | 93–131 |
| Barley, 6-row | 210 | 30–45 | 70–118 |
| Oats | 250 | 30–45 | 83–141 |
| Fall rye | 250 | 30–35 | 83–109 |
| Field peas | 75 | 125–300 | 104–281 |
| Flax | 300–400 | 5–6.5 | 17–32 |

The pea range is wide because pea seed size varies by more than a factor of two; weigh your own lot. The source's plant-density table is for modern commercial seed on prairie farms. It is not tested for seed lots saved by hand after a collapse.

### 8.3 Measuring TKW with a coarse scale
Count n seeds (use the counting board), weigh them, TKW = mass ÷ n × 1000. Example: 500 seeds weigh 17.6 g, TKW = 35.2 g.
How many seeds to weigh? The scale reading has an uncertainty of about half its smallest step. To keep the reading error under 2 %, the sample mass must be at least 25 × the step. Script S7: step 1.0 g needs 25 g, which is about 714 seeds at TKW 35 g; step 0.5 g needs about 357 seeds; step 0.1 g needs about 71. A 100-seed sample of wheat weighs about 3.5 g, so on a 1 g scale it can be wrong by roughly ±14 %, which carries straight into the seed rate.

### 8.4 Hand broadcasting: rate to grams per strip, and cup measure
Mass for a strip = rate (g/m²) × area (m²). Example: 20 g/m² on a 10 m² test strip (Vol02 Ch2 §6.3) = 200 g; sow half in one direction and half crosswise = 100 g each pass. For 100 m² = 2.0 kg.
Flow needed while walking: flow (g/s) = rate (g/m²) × swath (m) × speed (m/s). At 20 g/m², 3.0 m swath, 1.2 m/s (about 4.3 km/h, an assumed walking pace) the hand must deliver 72 g/s, i.e. roughly one 36 g handful every half second. That is demanding and in practice one sows by pacing a measured strip and checking what is left. Trial: weigh the seed, sow the strip, weigh the remainder.
Cup measure: mass per cup = volume × bulk density, which varies by lot and by how the cup is filled; weigh each lot. Illustration only (assumed density 0.78 kg/L): a 250 mL cup holds 195 g and sows 9.8 m² at 20 g/m². Re-weigh with your own seed.

### 8.5 How reliable is a germination test?
Binomial 95 % (Wilson) interval from script S6:

| Sprouted / tested | Observed | 95 % interval |
|---|---|---|
| 20 / 20 | 100 % | 84–100 % |
| 18 / 20 | 90 % | 70–97 % |
| 16 / 20 | 80 % | 58–92 % |
| 12 / 20 | 60 % | 39–78 % |
| 90 / 100 | 90 % | 83–94 % |
| 80 / 100 | 80 % | 71–87 % |
| 60 / 100 | 60 % | 50–69 % |
| 360 / 400 | 90 % | 87–93 % |

So the 20-seed table in Vol02 Ch2 §3.2 separates good seed from dead seed but not 90 % from 75 %. Use 4 × 25 seeds (100 total) from different parts of the lot for any seed that matters, 400 for the main reserve. This assumes the sample is random across the lot, which is a stronger assumption than the arithmetic. A towel test in warmth flatters weak seed (Vol02 Ch2 §3.2): also sow 50 seeds in cool soil.

### 8.6 Tray test of a broadcast swath (Plate A02-P04)
Lay ten 0.1 m² trays across a 3.0 m swath at mid-length of a 10 m run (plate shows the arrangement). Walk one pass at working pace. Weigh the seed in each tray. Mean target for 20 g/m² on 0.1 m² is 2.00 g. Compute CV = 100 × SD ÷ mean.
Example with INVENTED data (g): 1.9, 2.4, 2.1, 1.6, 2.8, 2.0, 1.7, 2.3, 2.2, 2.5. Mean 2.15 g (21.5 g/m², 7.5 % over target), SD 0.37 g, CV 17 %. Action: reduce handful by 7 %; look for a pattern (trays 4 and 7 are low, tray 5 is high); if the centre trays are heavy and the edge trays light, narrow the swath so passes overlap.
No acceptance value of CV is cited here: none was found in a source read for this run. Use the test to compare techniques against each other and aim to lower CV by practice; keep records.

### 8.7 Sowing less when seed is scarce
Alberta's wheat density range is 16–30 plants/ft² (172–323 per m²). At the low end, with TKW 34.5 g and S 0.85, rate = 70 kg/ha against 101 kg/ha at 250 per m², a saving of 31 % (script S11). The source gives this range for different moisture conditions, not as a seed-saving recipe; the yield cost of the low end in a hand-farmed field is unknown and not claimed here.

### 8.8 Ground-wheel drill calibration
Area covered in N wheel turns = N × π × D × W, where W is working width (m). Example: D = 0.50 m, C = 1.5708 m, W = 1.20 m (six spouts, 20 cm apart), 20 turns = 37.70 m². Target 100 kg/ha = 10 g/m², so catch 377 g in 20 turns, 62.8 g per spout. If 410 g is caught, the rate is 410 ÷ 37.70 × 10 = 108.8 kg/ha, 8.8 % high; close the feed gate and repeat. Run with the wheel raised and turned by hand, and catch the seed in cloth bags per spout; spout-to-spout differences show blocked or worn feeds.
Seed per metre of row = seeds per m² × row spacing. With 250 plants/m² and S 0.90, seeds/m² = 278; at 20 cm spacing = 55.6 seeds per metre.
Seed per 100 m of row (metric, Alberta): g = rate (kg/ha) × spacing (cm) ÷ 10. 100 kg/ha at 20 cm = 200 g. Independent check: 100 m × 0.20 m = 20 m² = 0.002 ha × 100 kg/ha = 0.2 kg. The source's imperial form (g per 100 ft = lb/ac × in ÷ 11.5) gives 69.6 g for 100 lb/ac at 8 in; direct calculation gives 69.4 g (0.2 % apart).

### 8.9 Seed to keep, and multiplication
If a crop returns m grams per gram sown, the fraction of the harvest that is next year's seed is 1/m. Script S5:

| m (fold) | Keep for next sowing | With a second full reserve | Left to eat |
|---|---|---|---|
| 4 | 25.0 % | 50.0 % | 50.0 % |
| 5 | 20.0 % | 40.0 % | 60.0 % |
| 6 | 16.7 % | 33.3 % | 66.7 % |
| 8 | 12.5 % | 25.0 % | 75.0 % |
| 10 | 10.0 % | 20.0 % | 80.0 % |
| 20 | 5.0 % | 10.0 % | 90.0 % |

The two-reserve rule is Vol02 Ch2 §3.3; the arithmetic here shows its cost. Multiplication: a lot of M kg sown at rate R (kg/ha) covers M ÷ R hectares; harvest at m fold returns m × M kg. 10 kg of wheat at 100 kg/ha sows 0.10 ha (1,000 m²) and at 8-fold returns 80 kg. Repeating for two seasons turns 10 kg into 640 kg, if no season fails. Plan one failed year in five (Vol02 Ch2, failure margin in §2.3).

### 8.10 Fine seed and carriers
Fine seed (carrot, brassicas) is spread more evenly when mixed with dry sand or sifted ash. Mix r parts carrier to 1 part seed by mass; spread rate of mix = seed rate × (1 + r). Example (seed rate 0.40 g/m², an illustration only): r = 4 gives 2.00 g/m² of mix; r = 9 gives 4.00 g/m². Dry the carrier first so the seed does not stick.

## 9. Resource use
Time: weighing and counting for one lot about 1–2 hours with the board; tray test 30 minutes per technique; drill calibration 30 minutes per setting. Seed consumed by tests: 100–500 seeds for germination plus 500+ for TKW (seeds counted for TKW can be returned to the lot if untreated). Materials: wood, cord, cloth. No fuel, no purchased parts.

## 10. Environmental limits
Wind makes broadcasting uneven: sow in still air, dawn or dusk. Dry seed bounces off hard ground; rain after sowing on a crust can reduce emergence. Seed sown shallow in a dry seedbed is eaten by birds and desiccates (Vol02 Ch2 §6.3). Cold, wet soil lowers emergence (Manitoba Agriculture: expect 90–93 % germination in unfavourable conditions against about 95 % normal).

## 11. Inspection and tests
- Seed sample: smell, colour, no heat or caking (Vol02 Ch2 §3.1).
- Stand count (step 10 of §7): plants per m² against target. A count under 80 % of target on a field that is still early in the season is a case for patching with a reserve lot, not for panic.
- Seed left in the sower or bag at the end of the strip compared with the plan.

## 12. Failure modes and troubleshooting
| Observation | Likely cause | Action |
|---|---|---|
| Stand thin all over | Survival lower than assumed; seed buried too deep or too shallow; cold crust | Count against §7 step 10; next time lower S or add one-third; resow patches only if date allows |
| Stripes of thick and thin | Uneven swath or no overlap | Tray test (§8.6); narrow swath |
| Drill rate higher than plan | Feed gate too open; wheel slips (so fewer turns, less seed — reading low) | Measure turns by marks on the ground; calibrate with wheel off the ground |
| Drill spout empty | Blocked feed by chaff or weed seed | Clean seed; sieve |
| Seed gone before field finished | Rate not checked at the first strip | Check at 10 % of the field |
| Seed lot weighs very differently from last year | TKW changed | Re-measure TKW |
| Germination drops year on year | Damp or warm storage | See Vol02 Ch1 §7.8 |

## 13. Record sheet (paper)
Lot ID, crop, field of origin, year, treated? (yes/no), TKW (g, n counted, mass), germination (k of n, date, temperature), survival used, target plants/m², rate kg/ha and g/m², area, kg needed, sower calibration (method, result, date), stand count (date, plants/m²), seed kept (kg, location A, location B).

## 14. Maintenance
Check the counting board for worn dimples; re-weigh the cup standard once a year; re-measure the wheel circumference if the tyre or rim is renewed; dry and clean seed boxes after use. Keep seed boxes closed so mice and birds cannot reach them.

## 15. Risks and hazards
Treated seed is toxic (see §3). Seed dust from old, mouldy grain may cause respiratory irritation: wear a cloth mask over nose and mouth and sieve outdoors. Ergot-infected rye, barley or wheat is poisonous if eaten; separate and do not feed (Vol02 Ch2 §3.3). Mice and moulds in a damp seed store can destroy the reserve; this is a food-security risk, not only a quality one.

## 16. Cross-references
Vol02 Ch1 §7 (seed saving, germination, storage); Vol02 Ch2 §3, §5, §6; A02 draft power and ploughing (seedbed work and area per day); D10 Ch1 (weighing); D06 Ch1 (seed moisture, longevity, germination error and regeneration population size); A04 measuring chapters. D06 is read from its title only for this run; the cross-link is not checked beyond that.

## 17. Corrections and flags raised by this chapter (also in registers/CORRECTION-REGISTER.md)
- **C-A02-2:** Vol02 Ch2 §3.3 says cereals multiply "6–10 times"; Vol02 Ch1 Addendum A2 says "15–40 fold" for wheat, oats, barley. They cannot both be planning figures. Script S5: from the §3.3 table's own numbers (sown 12–25 g/m², harvest 100–200 g/m²) the multiplication is 4–17 fold. Use the 6–10 figure for planning until field records exist.
- **C-A02-3:** Vol02 Ch2 §6.2 says broadcast rates are "somewhat above machine-seeded rates". By the Alberta formula the Vol02 rates are 1.4–2.4 times the drilled rate (script S3, wheat 1.7×). The extra may be justified by uneven hand spreading and no depth control, but no source read for this run gives the size of that allowance. Treat Vol02's rates as an upper starting point and test with strips at 1.0×, 1.3× and 1.6× the §8.2 rate.
- **C-A02-4:** The Minnesota extension worked wheat example (1.25 million plants/acre, 10 % loss, 95 % germination, 15,000 seeds/lb) reproduces its 96.5 lb/ac figure only if the loss is applied as ×1.10, not ÷0.90 (which gives 97.5 lb/ac), and its stated "28 seeds per square foot" is not reproduced (1,375,000 ÷ 43,560 = 31.6). Not a Vol02 error; noted so that no one copies the source's example uncritically.

## 18. Illustrations
A02-P03 seed rate vs survival (lines for TKW 31, 35, 38 g at 250 plants/m²); A02-P04 tray test layout. Both in development/illustrations/A02/. Rendered and viewed once.

## 19. Sources
1. Alberta Agriculture and Irrigation, "Seeding rate guidance", Agdex 100/22-1, https://www1.agriculture.alberta.ca/$department/deptdocs.nsf/all/agdex81/$file/100_22-1.pdf — formulas, crop table (plants, TKW, seeds/lb), drill calibration formula, mortality 5–20 %. Read via a page summariser on 2026-12-03; the original PDF was not opened directly.
2. Manitoba Agriculture, "Seeding by plant population", https://gov.mb.ca/agriculture/crops/crop-management/seeding-by-plant-population.html — formula form, germination 95 % / 90–93 %, 3–5 % non-emergence. Read 2026-12-03 via summariser; the page's table formatting was garbled, so the formula was taken from Alberta.
3. University of Minnesota Extension, "Seeding rate for small grains", https://extension.umn.edu/planting-small-grains/seeding-rate-small-grains — worked example and form with ÷ (1 − loss). Read 2026-12-03 via summariser.
4. Vol02 original manuscript (Ch1 Addendum A2; Ch2 §3, §5, §6).
Wilson interval and all other arithmetic: own calculation, script a02_seed_rate_checks.py.

## 20. Verification status
- Arithmetic: all assertions in review/calc/a02_seed_rate_checks.py pass; Alberta examples reproduced; Vol02 per-100 m² potato and garlic figures re-derived (potato 444 plants × 60 g = 26.7 kg, within Vol02's 25–35 kg).
- Sources 1–3 read through a summarising tool, not as primary documents; numbers quoted from the summaries have not been re-read in the original PDFs. UNVERIFIED at primary level.
- Not verified: walking pace and handful size (assumed); tray rim bounce remedy; CV acceptance; bulk density of any real lot (assumed 0.78 kg/L for illustration); the 25-times-step rule for scale reading is own reasoning (half-step reading uncertainty ÷ 2 %); the value of overlap in a swath.
- Alberta target densities apply to modern prairie conditions and commercial seed; transfer to saved landrace seed is unproven.
- Example tray data are invented and labelled so.
- No field trial, agronomist review or print proof.
