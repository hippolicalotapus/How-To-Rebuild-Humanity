# Volume 9, Chapter 5 — Revision pass 3 (addendum)

*Addendum to `book/v09-c05-mechanized-farming-fertilizer.md` (revision pass 2). Nothing in the main chapter has been cut. Where this addendum corrects the main text, the **corrected value governs**; copy it into the margin of the main chapter. Same conventions as the main chapter: **[approx]** = rule of thumb, **[uncertain]** = verify by local trial. Central-Alberta prairie and parkland focus. Planning numbers are not promises.*

**Why an addendum:** the project tool replaces whole files, and the main chapter is about 14,000 words. Corrections and new sections are kept here, numbered §16 onward so that all cross-references in the main text still hold. When a clean printed edition is made, fold §16 into the main text where it says, and append §17–§28 after §15.

---

## 16. Corrections to pass 2 (recomputed and checked)

Every worked calculation in the main chapter was recomputed in this pass. Most checked out (listed in §27). These did not.

### 16.1 Horse-gin mill: horse count was wrong (main text §9.1)

**Main text says:** feeding 1,000 people from a horse-gin mill "would take 5,000–10,000 mill-hours and 4–8 horses working all the time."

**Corrected.** One four-horse gin turns a small stone at 25–50 kg/h. The village mills 250 t of cereal a year, so the work is 250,000 kg ÷ (25 to 50 kg/h) = **5,000–10,000 gin-hours**. One gin crew works about 6 hours a day for about 250 days = **1,500 gin-hours a year**. So the village needs 5,000 ÷ 1,500 to 10,000 ÷ 1,500 = **3.3 to 6.7 gins, which is 13–27 horses**, with every one of them off the field work for that time. That is up to two-thirds of the whole 40-horse herd. **A horse-gin mill cannot feed a village of 1,000.** One gin does 1,500 h × 25–50 kg/h = **37–75 t of cereal a year**, enough for a hamlet of about **150–300 people** at 250 kg each, and it is the bridge to a water mill. The conclusion in the main text (use water or wind for a village) was right; the horse figure supporting it was not.

### 16.2 Phosphorus content of bone (main text §5.3 and the plan in §5.9)

**Main text says:** raw or steamed bone meal is 10–12% P; bone ash 17–18% P; a cow's skeleton gives 3.5–4 kg P.

**Corrected.** Commercial steamed bone meal is sold at about 22% P₂O₅, which is about **9.6% P**. Raw bone meal is lower, about 6–8% P, because it still holds fat and protein. Pure bone mineral (hydroxyapatite) is about 18% P, and burnt bone ash is about **15–17% P**. Use these planning values **[approx]**:

| Material | P (% of weight) | N (% of weight) |
|---|---|---|
| Raw dry bone meal (not boiled) | 6–8 | 3–4 |
| Boiled and steamed, dried bone meal | 9–10 | 1–2 |
| Bone ash (burnt white) | 15–17 | 0 |

A 500 kg cow's skeleton gives about 25–30 kg of dry, defatted bone. At 10–11% P that is **about 2.5–3.3 kg P per animal**, not 3.5–4. Re-run the numbers:

- 100 cattle a year give **250–330 kg P**, which is **27–36%** of the 925 kg P that the cereal carries off (was 38–43%). Add sheep, pigs, deer, fish bones and hunting waste for a few percent more.
- Bone meal at 9.5% P: **150 kg/ha supplies 14 kg P, or 3.6 kg P/ha/yr over 4 years**. That still matches the 4–5.5 kg P/ha/yr removal closely enough (a slow deficit of about 1 kg P/ha/yr remains, made up by humanure P, §5.3).
- To return the full 400 kg P target from bone alone would need 400 ÷ 0.095 = **4.2 t of bone meal, which is more bone than 100 cattle give (about 2.5–3 t of dry bone)**. The village therefore **cannot cover its phosphorus from bone alone. Humanure is not optional; it is the second half of the phosphorus budget.** In the 5.9 plan read "bone meal 2.5–3 t (250–330 kg P), 17–22 ha at 150 kg/ha."

### 16.3 Janssen bin-pressure wording (main text §8.2)

The main text defines "μ′ = 0.4 (wall friction × lateral ratio)". That is muddled. The usual form is

**p(z) = (γ R / μ) × (1 − e^(−μ K z / R))**

where γ = unit weight of the grain (7.55 kN/m³ for wheat), R = D/4 (cross-section area ÷ perimeter; 1.25 m for a 5 m bin), **μ = wall friction coefficient (about 0.4 for wheat on plank or sheet iron; use 0.3 for polished iron, 0.5 for rough planks)**, K = lateral pressure ratio (about 0.4–0.5), z = depth below the grain surface. With μ = 0.4 and K = 0.4, the limiting pressure is γR/μ = 7.55 × 1.25 ÷ 0.4 = **23.6 kPa** and the length scale is R/(μK) = **7.8 m**. The table in the main text (2.8, 5.3, 7.5, 9.5 kPa at 1–4 m) was computed correctly with these numbers and stands.

**What the table leaves out: discharge.** When grain flows out of a bin, wall pressures rise to roughly **1.5–2 times the static values** for a few seconds near the bottom, and bins burst when the outlet is opened and when a crust collapses. Re-check the bottom strap spacing at a 1.5× overpressure: static 9.5 kPa × 1.5 = 14.2 kPa; hoop tension = 14.2 × 2.5 m = 35 kN per metre of wall height; a 25 × 6 mm wrought-iron strap rated 9 kN allows a spacing of 9 ÷ 35 = **0.25 m** with no extra safety factor. The main text's 0.20 m (which already includes a 2× margin on the static case) therefore covers discharge too. Keep **0.20 m at the bottom metre**. The factor of 2 on a "safe" stress is deliberately conservative; do not relax it for old, pitted or re-forged iron.

**Plank bending check (the question the main text does not answer).** Planks 50 mm thick spanning 0.25 m between straps, carrying 9.5 kPa, bend at only about **0.2 MPa** (against a spruce bending strength of 30–40 MPa). So plank thickness is set by durability and tightness, not strength. **Use 38–50 mm planks, tongue-and-groove or lapped, and put the money into the straps and the footings.**

### 16.4 Threshing and milling power now match (main text §2.4 vs §9)

The main text uses 15 kW for a 10 t/day thresher and a 4-horse gin at about 3 hp for a 0.9 m stone. Both stand; §17 and §18 below derive them from first principles so that a builder can size a wheel or sweep for his own stream.

### 16.5 Small clarifications

- **Hand-labour table (§2.4):** the flail line scales with yield (5 person-days per tonne). At 1.5 t/ha that is 7.5 person-days/ha for the flail alone, so "roughly 15 person-days/ha, all hand" is tight rather than generous. The figures were taken from older, lower-yielding crops (about 1 t/ha); use **15–20 person-days/ha** at the chapter's 1.5 t/ha planning yield.
- **Hoed-crop field plowing (§2.2 vs §10.1b):** the §2.2 operation table plows the whole 90 ha hoed-crop field in the fall. Under the §10.1b adaptation only about 25 ha (potatoes and roots) is fall-plowed, and about 65 ha is a cleaning fallow (worked in June–July, §7.2). Use **25 ha of fall plowing (25 team-days, one team)** in place of 90 ha. The fall workload on the horses falls by about 65 team-days; the June–July cultivating adds 43 (already in the table).
- **Biodiesel land (§4.1):** canola yield of 1,500 kg/ha assumes herbicide and a decent spring. In a weedy no-spray field, **plan 800–1,000 kg/ha**, which at the same pressing and conversion losses is about **250–310 L of biodiesel per hectare**. For 4,000 L a year that is **13–16 ha of canola, not 8.6**. Alternatively press **flax, hemp or sunflower** where they ripen (sunflower is marginal in central Alberta **[uncertain]**).
- **Humanure P recovery (§5.3):** "70–80% of cereal P" returned is the ceiling with good collection and composting. Plan **50%** until a working system exists: about **460 kg P/yr** for 1,000 people.
- **Seeding date wording (§2.3 step 1, §10.4):** "late April" seeding applies to cereals and peas only in a warm spring on well-drained soil. Central Alberta soils are often still frozen or at 2–3 °C at the end of April; **realistic wheat/barley/oats/pea seeding is the first or second week of May to about May 25** in most years. Plan the drill-days (2.2) for that window; 25 days from May 1 still fits in a normal spring.

---

## 17. Threshing machine and sweep power: working it out

The main chapter says a small horse-powered thresher does 1–2.5 t a day and a 28-inch machine 8–25 t a day. This section shows where those figures come from, so that an old machine can be checked and a new one built.

### 17.1 How a threshing machine works (plain language)

1. **Cylinder (drum).** A rotating drum fitted with bars or pegs. Sheaves are fed in head first. The bars beat the heads against a fixed curved plate (the **concave**), which rubs the grain out of the husk.
2. **Concave gap.** Set closer at the exit end than the entrance. About **15 mm at the entrance, 5–8 mm at the exit** for wheat **[approx]**. Too tight cracks kernels and chops straw; too open leaves grain in the heads.
3. **Cylinder speed (rim speed).** About **25–30 m/s for wheat and rye, 20–25 m/s for oats and barley, 15–20 m/s for peas and beans** (peas split at high speed) **[approx]**. A 56 cm drum at 1,000 rpm has a rim speed of π × 0.56 × 1,000 ÷ 60 = **29 m/s**. A drum half that size must turn twice as fast for the same rim speed.
4. **Straw rack (shakers).** Carries straw away and shakes loose grain through.
5. **Cleaning shoe.** A shaking sieve and a fan blow chaff off the grain. Fan speed sets how clean, and how much good grain is blown over; **adjust until a handful of tailings shows almost no whole kernels.**
6. **Feeding.** The feed rate must be steady. A lumpy feed stalls the drum; **never reach in to clear a slug (see 17.5).**

**Power needed [approx]:** a small machine about **2–5 kW** (about 3–7 hp); a 28-inch cylinder machine about **8–15 kW** (11–20 hp); the main chapter's 15 kW (about 20 hp) is the upper figure and keeps a margin. Energy per tonne threshed is about **10–15 kWh/t**.

### 17.2 Worked example: a horse sweep for a small thresher

A **sweep** is a long arm turned by walking horses; a **bull wheel** and a train of gears or belts speeds the motion up to the drum.

*Given:* sweep radius 4 m (a 8 m circle), horses walking at 0.9 m/s.

- **Sweep turn rate** = 0.9 ÷ 4 = 0.225 rad/s = **2.15 rpm**.
- **Drum speed wanted:** 1,000 rpm. **Overall step-up** = 1,000 ÷ 2.15 = **about 465 : 1**.
- That cannot be done with one gear pair. Split it, for example: bull wheel to tumbling-rod pinion **7 : 1**, tumbling rod to a line-shaft by a second gear pair **8 : 1**, belt from a large pulley to a small one **8.3 : 1**. 7 × 8 × 8.3 = 465. Every stage costs power. Allow about **8–10% per gear pair or belt**, so about **25% overall**.
- **Power available at the drum.** Four horses at 0.8–1.0 hp each = 3.2–4 hp = **2.4–3.0 kW**. After a 25% transmission loss: **1.8–2.2 kW**. That fits the "small machine" figure above and a **throughput of 1–2.5 t a day**.
- **Check horse speed against load.** Horses walking a sweep slow down when overloaded; a healthy horse on a sweep for 6 hours does **not** sustain more than about the 10–12% of body weight at 0.9 m/s used in §1. **Do not run a 28-inch machine from a four-horse sweep.** It needs about 8 horses, 8–15 kW, and will stall.
- **Walk radius.** A sweep smaller than about 3.5 m radius makes horses walk in tight circles, which strains the inner legs and cuts the pull. **Keep radius at 3.5 m or more**, a platform (not just a path) for the walking circle, and **rotate the teams every 1.5–2 hours.**
- **Walk safety.** The tumbling rod spins at 20–50 rpm along the ground. **Bury it in a shallow trench or cover it with a ramp**; people and horses are caught by it. Keep children away from the circle.

### 17.3 Worked example: a water-powered thresher and mill on one stream

Hydraulic power (Vol 5 Ch 1) is **P = ρ g Q H η**: water density 1,000 kg/m³, g = 9.81 m/s², Q in m³/s, H in m, η overall efficiency (about **0.5–0.6** for an overshot or breast wheel with its gearing **[approx]**).

*A 3 m head and a flow of 0.5 m³/s at 0.6 efficiency gives* 1,000 × 9.81 × 0.5 × 3 × 0.6 = **8.8 kW**. That runs a 10 t/day thresher at the lower end of its range (8 kW) or **one pair of 1.2 m stones (about 5 kW, below)**. For both at once, plan about **13 kW**: 0.75 m³/s at 3 m head, or 1.1 m³/s at 2 m head. Many central-Alberta streams in **August to October** carry that flow only in larger creeks and small rivers **[uncertain; gauge it]**. A **dam and pond** that stores a day's flow lets a small stream run a big machine in short bursts. See Vol 6 Ch 5 for dam and race building.

**Season matters.** Threshing is August to November (open water). Milling is a year-round need, and many prairie streams freeze solid or fall to a trickle by January. **Mill the whole winter's flour in October to December and in the spring melt, and store flour and grain separately** (§9.3, §8). Water mills here historically ran about 6–8 months a year **[approx]**.

### 17.4 Sizing the stones: energy per tonne

Stone grinding takes about **50–100 kWh per tonne** of flour **[approx; this depends on how fine]**. At 100 kg/h, one 1.2 m pair draws **5–10 kW**. Flow needed Q = P ÷ (ρ g H η): **5 kW at 3 m head and 0.6 efficiency needs 5,000 ÷ (1,000 × 9.81 × 3 × 0.6) = 0.28 m³/s**. Two pairs (10 kW) need about **0.57 m³/s at 3 m head**, or **0.34 m³/s at 5 m head**.

*Cross-check with the horse gin of §16.1:* 3 hp ≈ 2.2 kW ÷ (50–100 kWh/t) = **22–44 kg/h**, which is the main chapter's 25–50 kg/h. The two sets of figures now agree.

### 17.5 Thresher safety (additions to §11)

- **Feed from a platform at the side or on a table, not by standing in the feeder.** The drum pulls in whatever touches it. **Cut band knives (the "band cutter") by hand with a hooked knife only after the drum is stopped and the guard is on.**
- **A jam is cleared with the power off and the drum still.** The drum keeps turning for a minute after power is cut; **wait until it has stopped**, block it, then clear.
- **Belt and flywheel guards.** Fence off the line shaft and belts; no one stands in line with a flywheel (a burst wheel throws fragments). Cast-iron wheels from salvage may have **hidden cracks**: ring-test by hanging and tapping (a clear ring is good; a dull thud is a crack).
- **Fire.** Dust and chaff ignite from a hot bearing. Keep a **water barrel and buckets** at the machine. Keep the engine (if any) at least 10 m from the stack and exhaust sparks away from dry straw.
- **Dust.** Wear a cloth mask over nose and mouth. Threshing dust (smut and mold spores) is a serious lung hazard and an explosion risk (§9.4).

---

## 18. Reaper-binder, drill and other implements: upkeep that makes or breaks the season

### 18.1 Sickle bar (reaper, binder, mower)

- **Section sharpness.** Sections are triangular steel plates riveted to a bar. Dress them with a file or a **hand-turned grindstone** to a bevel of about 25–30° on both faces. A dull section tears rather than cuts, which shatters the grain and adds 30–50% to the draft **[approx]**.
- **Spares.** Keep **5% of sections** and spare rivets, a few guards (fingers), and wear plates. A forged and hardened section from tool-steel (Vol 4 Ch 2) works if cut from a salvaged spring and tempered to a straw color.
- **Alignment.** The knife must run straight and slide freely in the guards; **stiff knife = broken pitman arm**. Oil daily. Never run a binder with the bar on the ground; set the pitman and cutter-bar height before the first pass.

### 18.2 Knotter (the binder's most complex part)

- The knotter forms a loop of twine around the sheaf, takes the two ends in a **billhook**, and ties a knot in one cycle. Failures are almost always **dull or bent bill hooks, a worn twine disc, wrong twine tension or twine that is too thin and uneven**.
- Keep **spare billhooks, a twine knife and a twine disc**. Practice with a salvaged knotter in winter so that two or three people can fix one in the field. Without one, tie sheaves by hand (a twist of two or three straws) at about **250 sheaves/hour per worker** **[uncertain]**; a binder replaces about 6–8 workers' tying.
- **Twine:** see §2.4. Hand-twisted flax twine of about 2 mm diameter, even and strong, is the best substitute. Uneven twine jams the knotter.

### 18.3 The grain drill: how it feeds and why it fails

- **Feed mechanism:** a **fluted wheel** (force-feed) or **cup feed** sits at the foot of the seed box over each spout. A feed gate sets how much of the wheel is open. Closing the gate cuts the seed rate.
- **Failure modes:** plugged spouts (damp seed or trash); a shaft that slips; **worn feed wheels** (flutes rounded off, the rate drifts); ice or soil in the discs; loose rate gearing; bent drag chains or coulters.
- **After every field, empty the box**, brush out seed, and oil. **Wet seed in a box over a night swells and jams the feed wheels.** A farmer's rule: *clean the drill when you finish seeding, not when you start.*
- **Check the stand 10 days after seeding.** Walk a 5 m row, count seedlings, convert: plants per m² = count ÷ (5 m × row spacing in m). Example: 15 cm rows, count 80 in 5 m → plants/m² = 80 ÷ (5 × 0.15) = **107 plants/m²**. A wheat target of 250 plants/m² (§2.3) means this is a **poor stand (43%)**: re-seed or fix the cause (depth, crusting, frost, seed quality) at once if it is early.

### 18.4 Spare-parts store (keep in the smithy, Vol 4 Ch 2)

Plowshares and landsides; coulters; sickle sections and rivets; binder billhooks; drill feed wheels; whiffletree hooks and eveners; harness buckles and rings; wagon axle pins; thresher belts, bearings (babbitt or wood-and-brass, Vol 9 Ch 2); spare chain links and pins. **One spare per machine for each part that wears out in a season; two for each part that has ever broken.**

---

## 19. Seed stock, varieties and what will not come true

**Where the seed comes from.** In the first year, the community's seed is whatever can be found: elevator bins, seed-cleaning plants, farm bins, feed stores, and some farms' own saved seed, all dated before the event. Test **every lot** for germination (Vol 2 Ch 1) and sort by how much time remains (cereal seed in a cool, dry bin stays viable for **5–10 years** if kept below 13% moisture **[approx]**; germination falls faster in a warm, damp one).

**Open-pollinated vs hybrid.** Wheat, barley, oats, rye (open-pollinated rye is the usual kind), field peas and flax **breed true from saved seed**. That is the foundation of the seed plan. **Hybrid crops do not.** Many Alberta canola varieties, and any corn or sunflower hybrids, are **F1 hybrids**: saved seed segregates into mixed, weak plants and the yield drops sharply. Hybrid-seed stocks are therefore a *one-time* planting, not a seed supply. Treat modern canola as a two-to-three-year fuel and oil crop from stored stock only, and plan to replace it with a **non-hybrid oilseed (flax; open-pollinated canola or mustard if any exists)**.

**Choosing among stored varieties [uncertain; test locally]:**

| Trait | Why it matters without sprays |
|---|---|
| Early maturity (about 95–105 days for spring wheat in central Alberta) | Fall frost is usually 1–10 September; a late crop is lost |
| **Tall, leafy** or at least not ultra-short | Competes with weeds; modern **semi-dwarf** wheat and barley are bred to be sprayed, give **less straw** (a bedding and feed loss) and shade weeds less |
| Disease resistance (rust, smut, fusarium) | No fungicide |
| Not too heavily dependent on nitrogen | Modern high-yield varieties assume fertilized fields; at 35 kg N/ha they may not outperform older varieties |
| Lodging resistance | Rain flattens a nitrogen-rich crop; flat crops are lost to binders |

**A gentle conclusion:** modern varieties are usually still the best starting point because they are the seed that exists in quantity. Grow several kinds, side by side, for 2–3 years in the cleanest fields (the §7.5 seed-increase plot), and keep what does best *in your own conditions without sprays*. **Do not discard older varieties if you find them** (e.g. any "heritage" stocks held by museums or seed savers): they are the bank against disease.

**Straw-to-grain ratio.** Modern semi-dwarfs give about 1.0–1.3 kg of straw per kg of grain; older tall varieties about 1.5–2.0. See the straw balance in §23.

**Seed-saving rules at scale.** (1) Save seed from the **best-looking, cleanest, earliest-maturing** part of the best field. (2) Keep every lot labeled with variety, field, year, moisture and germination. (3) **Never grind the last seed**, even in a famine; a sown acre repays many times (12–15 fold at 1,500 kg/ha from 120 kg/ha seed, §10.1). (4) Keep a **reserve of one full year's seed in a sealed, cool, dry store at a second site** (§10.3).

---

## 20. Water, frost and the calendar: how much yield to expect, and when to give up on a crop

### 20.1 Water-limited yield: a sanity check [uncertain; verify locally]

Central Alberta receives about **450–500 mm** of precipitation a year, with about **280–320 mm falling May to August** **[approx]**. Dryland spring wheat's yield is limited by how much of that water the crop uses. A common simple form (several prairie and Australian studies, with different constants) is

**Yield (kg/ha) ≈ WUE × (growing-season water use − unproductive loss)**

with **WUE about 10–12 kg of grain per mm of water** and the unproductive loss (soil evaporation, runoff) about **100–110 mm**. For 300 mm of use: 10 × (300 − 100) = **2,000 kg/ha**; 12 × (300 − 110) = 2,280. For a dry year with **200 mm**: 10 × (200 − 100) = **1,000 kg/ha**; for **150 mm**: **500 kg/ha**. This is the arithmetic behind "plan a bad year at 50%" and it shows why the book's planning yield of 1,500 kg/ha is reasonable with **no fertilizer** and **no herbicide**: weeds and fertility fall short of the water-limited potential and subtract from it.

**Water-saving practices at scale:** standing stubble to catch snow (§6); shelterbelts; early seeding (uses spring moisture); **no summer fallow on light soil** (fallow stores only about 20–30% of the rain that falls on it **[approx]**); weeds removed early because they take water; **seeds at 3–5 cm into moist soil**.

### 20.2 Frost: how late is too late [approx]

Last spring frost in central Alberta is about **15–25 May**, first fall frost about **1–10 September** (earlier in low ground). That leaves **100–115 frost-free days**. Spring cereals tolerate light spring frost (to about −4 °C) once emerged, but not a hard fall frost during grain fill (a frost at the milk or soft-dough stage cuts yield and quality sharply).

**Latest practical seeding dates (if the first seeding fails or is delayed) [approx]:**

| Crop | Normal window | Latest sensible date | Days to maturity |
|---|---|---|---|
| Spring wheat | 5 May – 25 May | about 31 May | 95–105 |
| Barley (6-row feed barley is earlier) | 5 May – 28 May | about 5 June | 80–95 |
| Oats | 5 May – 28 May | about 8 June | 90–100 |
| Field peas | 5 May – 25 May | about 31 May | 90–100 |
| Flax | 10 May – 25 May | about 31 May | 100–110 |
| Fall rye | 25 Aug – 15 Sept | about 20 Sept | (winter crop) |
| Barley or oats as green feed (cut at dough stage) | any time to about 20 June | about 30 June | 60–75 |

**Reseed rules (decide quickly):**

1. After a frost, a hailstorm, or flood, **wait 5–7 days** and count plants. Cereals often regrow from the crown if the growing point (below ground until the 5th leaf) was not killed. Dig and look: a white, firm crown is alive.
2. **If more than half the stand is alive (more than 125 plants/m² for wheat), leave it.** A thin stand tillers and fills in.
3. **If less than a third is alive and it is before the "latest" date in the table, reseed** with a shorter-season crop (barley, oats) at +10% seed rate.
4. **If it is past the latest date**, seed **oats or barley for green feed** (cut for hay at the soft-dough stage, §2.2) so the livestock are fed.
5. **Always keep the seed back** for reseeding: **hold 15–20% of the seed grain in reserve until June 1.**

---

## 21. Sulphur, potassium, pH and the other nutrients (what the main text does not say)

The main chapter treats nitrogen and phosphorus. Three other items matter in central Alberta.

### 21.1 Sulphur (S)

Sulphur deficiency is **common on gray (Luvisolic) and light soils** in central and northern Alberta and affects canola, clovers, alfalfa and peas strongly. It is rarely severe on black soils. Symptoms: **pale yellow-green young leaves, stunted growth, weak clover and pea nodulation, low protein** **[approx]**. S removal in a 1,500 kg wheat crop is only about **2–3 kg/ha** (0.15–0.2% S in grain); clover or hay removes more (**10–15 kg/ha**); canola removes **15–20 kg S/ha**. Soils lose S by leaching, and rain brings only a few kg/ha a year (more near industry).

**Sources without a fertilizer store:** **gypsum (calcium sulphate)** from quarrying or from the Vol 9 Ch 1 sources, applied at **100–200 kg gypsum per ha** (gypsum is about **18% S**, so 150 kg gives 27 kg S), enough for **several years**; **manure and straw** carry S back; **elemental sulphur** (if any stock) works slowly in cold soil; **ammonium sulphate** from stockpiles (21-0-0-24 S). A test strip is cheap: put 150 kg/ha gypsum across one clover or pea strip and compare. **[uncertain: which of the community's fields actually need S can only be answered by trial.]**

### 21.2 Potassium (K)

Alberta black and gray soils are generally well supplied with K. The main chapter shows removal of **6 kg K/ha in wheat grain**, much more in hay (about 40) and potatoes (about 90). **The risk is hay and potato fields, on light sandy soils, over decades.** Straw, hay manure and **wood ash** (Vol 2 Ch 6) return K; **do not burn straw**. On sandy fields growing potatoes, give **wood ash at 200–500 kg/ha** (it also raises pH, see below, and is up to 5–7% K by weight, **but not on alkaline soils or on potatoes if scab is a risk [approx]**).

### 21.3 pH and lime

Many gray wooded soils in northern and central Alberta are **acidic (pH 5.0–6.0)**; black soils are near neutral and some prairie soils to the south are alkaline. Clovers, peas and alfalfa do poorly below pH 5.5. A **soil pH kit** is not needed: a basic home test with **red cabbage juice** shows acid (red) to alkaline (green/yellow) (Vol 7 Ch 3). If acid, **lime** (ground limestone, or wood ash at 4 times the weight of lime for the same effect) at **1–2 t/ha** every 5–10 years, worked in before the clover year **[approx]**. **Do not lime alkaline black or calcareous soils.** Liming improves phosphorus availability and nodulation of legumes. Vol 4 Ch 3 and Vol 9 Ch 1 cover making lime.

### 21.4 Micronutrients

At farm scale and over the first decades, **boron, copper, zinc** shortages are less common than N, P, S. Pale, stunted wheat on **peaty or very sandy** ground can be copper. A tablespoon of **copper sulphate** (in 20 L of water over a few m², **only a small test strip**, never general spreading; it is poisonous and accumulates) can be tried on one patch **[uncertain]**. Otherwise rely on compost, manure and bone, which return trace elements.

---

## 22. The nitrogen cycle: concepts for the person who runs the farm

This section explains why the main chapter's practices work. It is conceptual. As in §5.8, **this book gives no instructions for extracting, purifying or concentrating nitrate salts.**

1. **Fixation.** A legume (clover, pea, alfalfa) and its root-nodule bacteria (rhizobia) turn the nitrogen gas in the air (78% of air) into plant-usable nitrogen in the nodules. A good clover stand fixes **about 100–150 kg N/ha/yr** and peas about **50–80 kg N/ha/yr** **[approx]**; half or more goes into the crop itself, the rest into roots and the soil.
2. **Mineralization (ammonification).** Soil microbes break down organic matter, dead roots, manure, and release **ammonium**. This is the smell of fresh manure and urine. It is fast and **loses nitrogen as gas if exposed to air on warm, wet surfaces**.
3. **Nitrification.** Other bacteria convert ammonium to **nitrate**. They need **warmth (above about 5–10 °C), air and moisture**. **In cold soil this stops**, which is why autumn-applied nitrogen stays as ammonium over winter (good) and why a cold, wet spring starves crops of nitrate for a few weeks (the crop looks pale and recovers when the soil warms).
4. **Uptake.** Plants take up both ammonium and nitrate. A cereal takes most of its nitrogen between **tillering and the boot stage (about 30 to 60 days after seeding)**; this is when a shortage cuts yield most.
5. **Loss.** Nitrate is **very mobile**: heavy rain leaches it below the roots on light soils; **waterlogged** soils turn it back into gas (denitrification). Ammonia gas leaves from **urine, fresh manure and urea on the surface**. Those losses are why the chapter says: cover manure piles; mix urine with bedding; incorporate urea; keep soil covered in autumn.

**What this means for the farm.** (a) The most reliable nitrogen supply is a **legume in the rotation, plowed down or returned**. (b) Manure is not free of loss: **compost with straw, cover, and spread in cool weather or incorporate at once**. (c) **Do not over-apply** (§5.4 rates); excess nitrogen causes lodging, late maturity and weak, disease-prone crops in a short season. (d) **A pale spring crop after a cold week is usually not a nitrogen shortage**; wait 10–14 days of warm weather before taking action.

**A quick field test for nodulation:** dig 5 clover or pea plants at the early flowering stage. Cut a few nodules open: **pink or red inside = actively fixing; white, green or no nodules = not** (inoculate with soil from a healthy stand, or fix the pH and sulphur, §21).

---

## 23. Feed, straw and calorie balances (consistency checks for the 1,000-person village)

The main chapter's feed and food numbers were each correct alone but never added up in one place. Here they are.

### 23.1 Calories: does 250 kg of cereal feed a person?

Wheat grain is about **3,400 kcal/kg** (whole grain; potatoes about 770 kcal/kg; dry peas about 3,400 kcal/kg). A person needs about **2,500 kcal/day for hard farm work** (about 912,500 kcal/yr).

| Item | Calculation | kcal per person per day |
|---|---|---|
| Cereal 250 kg/yr, after about 10% loss in storage, milling, handling | 250 × 3,400 × 0.9 ÷ 365 | **2,096** |
| Potatoes 136 kg/yr (§10.1b) | 136 × 770 ÷ 365 | 287 |
| Peas 20–30 kg/yr (eaten) | 25 × 3,400 ÷ 365 | 233 |
| **Subtotal, field crops** | | **about 2,600** |

The village's field crops alone nominally cover the need, **with no allowance for meat, milk, eggs, vegetables, wild foods, bad years or spoilage**. The 250 kg figure is therefore **a staple allowance that leaves the animal and garden foods as a margin**, as Vol 2 Ch 4 assumes. In a bad year (50% yield) the community is short by about half of its staple and must draw on the 20–30% grain reserve (§10.3), peas (the 90 ha pea field gives about 117 t, far more than the 25 t the people eat; the rest is feed, seed and the reserve), potatoes, animals and wild foods. **A year with yields at 50% is survivable only once; two in a row is a famine** (Vol 8 Ch 3).

### 23.2 Straw balance

Cereal grain 272 t gross (§10.1) at a straw:grain ratio of 1.0–1.5 gives **270–410 t of straw**; take **330 t**. Uses:

| Use | Calculation | Tonnes |
|---|---|---|
| Horse bedding (40 horses × 4 kg/day × 150 days) | 40 × 0.004 × 150 | 24 |
| Cattle bedding (150 × 4 kg/day × 150 days) | 150 × 0.004 × 150 | 90 |
| Other livestock and poultry bedding, thatch, compost bulk | | 40 |
| Winter roughage for cattle (about 3 kg/day each, 150 days, as extender to hay) | 150 × 0.003 × 150 | 68 |
| **Total** | | **222** |

That leaves about **100 t** for mulch, stand-by feed in a short hay year, and compost. **Straw is not short** at 1,500 kg/ha unless semi-dwarf varieties (about 1.0) and a bad year combine, so **do not burn it** and plan to haul it to the barns early.

### 23.3 Cattle winter feed

150 cattle for 150 winter days at about **12 kg hay-equivalent/day** need 150 × 0.012 × 150 = **270 t** of hay-equivalent. The sources are:

| Source | Tonnes |
|---|---|
| Ley surplus after horses (§2.2: 85 t) | 85 |
| Wild and slough hay from the 300–500 ha of pasture and range (cut 100–150 ha at 1.2–1.8 t/ha) | 120–220 |
| Straw (§23.2), 68 t as roughage worth about half of hay | 34 hay-equiv |
| Fodder roots, 15 ha × 30 t (§10.1b) at roughly 1/6 the dry-matter value of hay | about 75 hay-equiv |
| **Total** | **about 315–415 t hay-equiv** |

So the cattle numbers are **supportable but not generous**: the plan carries a margin of 15–50%. The 300–500 ha of additional range is carrying real weight, and in a drought year, when hay yields fall by half, the herd must be **culled by a third** before winter rather than starved through it. **Decide cattle numbers at the end of August from a measured hay stack, not from the spring herd count.** (Stock management: Vol 2 Ch 5.)

---

## 24. Richardson's ground squirrels ("gophers") and other burrowing pests: no poison

The main chapter's §7.7 listed methods briefly. Richardson's ground squirrel is among the worst pests on the central and southern Alberta prairie. It can strip a seeded field and its burrows injure horses and implements.

**Biology that sets the timing [approx].**

- They emerge from hibernation in **late March to April** (males first), mate within days, and **young are born underground in late April to May and emerge in June**.
- Adults begin to **estivate (go dormant) from July** and are mostly gone by August; the young stay longer to fatten, then hibernate.
- **They eat the seed and the new seedlings**, so the damage peaks April to June.

**Therefore control in April and early May, before the young are born, is worth many times the same effort in July.**

**Non-poison methods, in order of effect:**

1. **Snaring.** A **wire snare loop** (thin stiff wire, 6–8 cm loop) set over a burrow entrance and anchored to a peg; check twice a day. A person can set 30–60 snares.
2. **Trapping.** Spring or body-grip traps set at the entrance of active burrows, **in the early morning**. Use bait of rolled oats or sunflower seed if needed.
3. **Shooting** with a small-bore rifle or air rifle (Vol 1 Ch 5), in March and April, when squirrels sit up at the burrow. **Shoot only with a safe backstop; it is sensible to use ammunition only where it is replaceable.**
4. **Flooding** burrows with water (a burrow can take a lot, and may not fill) works on wet soils; **[uncertain] and slow**.
5. **Predator habitat:** raptor perches (a 4 m pole with a crossbar, one per 5 ha), coyote and badger tolerance at field margins, **barn cats and dogs**. **Dogs bred for hunting do very well on ground squirrels.**
6. **Deterrent practices:** **keep field margins and road ditches mown or grazed short**; squirrels like tall cover least. Plow **in spring**, as late as the seeding schedule allows, and harrow, which collapses burrows. **Seed on time and thickly** so the field outgrows the loss.
7. **Eat them.** Ground squirrel meat is edible once cooked; do not handle sick animals (**plague and tularemia** exist in rodents and fleas in North America; wear gloves, cook thoroughly, and discard any that appear sick or are lethargic) **[uncertain: how common these are in Alberta; assume risk and use gloves]** (Vol 3 Ch 1).

**Pocket gophers** (mounds of soil, no open hole) are trapped with a **Macabee or similar underground trap** set in the main tunnel (open the tunnel, set two traps facing both ways). They damage hay fields and leave mounds that break mower knives.

**Voles** damage leys and haystacks and girdle young trees under snow. Mow short in the fall and leave **no tall dead grass** at tree bases.

**Magnitude check.** A rule of thumb for a prairie colony is **5–15 squirrels per hectare of infested land** **[approx]**; at that density a spring seeding loses 5–20% of the stand on the margins. A person with 40 snares can remove a few dozen a day; a **small team of 4–5 people over two spring weeks** controls the margins of a village's 450 ha. Count it in the labour budget as about **50–70 person-days** in April and May.

---

## 25. Grain storage additions

### 25.1 Natural-air drying and aeration: size the fan

Cooling or drying a bin with a fan is the best way to keep grain safe where there is power (water wheel, windmill, sweep or engine). A typical **natural-air drying** airflow is **about 1 cfm per bushel, which is about 0.8 m³ of air per minute per m³ of grain (13 L/s per m³)**; cooling-only aeration works at one-tenth to one-fifth of that **[approx]**.

*Worked, the 5 m × 4 m bin of §8.2 (78.5 m³ of grain):* airflow = 0.8 × 78.5 = **63 m³/min = 1.05 m³/s**. For dense grain the air needs a pressure of about **400–600 Pa** across the bed **[approx]**. Fan power in the air = 1.05 × 500 = **525 W**; at a fan efficiency of 50% that is **about 1.05 kW**. That is one horse on a sweep, or a **modest windmill**, and the cooling-only rate (a tenth of that) needs only about **0.1 kW**, which a hand crank or a small wheel can provide. **In Alberta's autumn, the air is cold and often damp; natural-air drying removes only about 1–3 points of moisture over weeks and works best in September, not in November.** Use fans to **cool**, not to dry heavy-damp grain; dry wet grain on floors and tarps (§8.1) first.

**Duct design:** a floor of perforated planks or a **slatted tunnel (A-shaped) across the bottom**, with the fan at the end and a loose cover. Keep **no more than 3 m of grain depth over the floor** for a fan of this size.

### 25.2 Bin discharge and engulfment: practical rules

- **Discharge from the bottom spout only a little at a time**, and watch for **bridging** (a crust holding grain up over a hollow) and **funnelling**. **Never walk onto the grain surface** during withdrawal. **Never use a pole or shovel inside the bin unless the bin has been emptied to a safe level and a person is outside on a rope.** (§8.5.)
- For a square or round bin with a **sloped (hopper) floor**, grain flows out cleanly and completely; with a **flat floor** the last 20–30% must be shoveled out, which means someone enters. **Plan the flat-floor bins as the place where a person goes in**, with a rope, a harness and two outside, as §8.5 says.
- **Never store wet grain in a sealed bin** (§8.2).

### 25.3 Rodent and bird proofing

- **Tin, sheet-iron or stone** around the base and doors; no timber touching the earth.
- **Cats are the best long-term fix**; a good barn cat takes about 1–2 mice a day. **Barn owl boxes** on a gable help **[uncertain locally]**.
- **Spilled grain attracts mice.** A tidy granary needs a tidy broom. A **hermetic store** (§8.2) defeats insects but not rats; **seal gaps over 6 mm** (a mouse passes a 6 mm hole).

---

## 26. Using a tractor for the engine-power window: a short practical plan

For the first 1–3 years the village may have a few operating tractors and some thousands of litres of fuel (§4.1). The best use of that limited fuel, in order:

1. **Seeding** (the single most valuable fuel use): 270 ha × 4 L/ha = 1,080 L. Ground-driven drills hitched to a utility tractor cover **2–3 times the horse rate** (about 8 ha/day), which compresses the 25-day seeding window to about 10 days and protects yield.
2. **Binder or swather in the short harvest window:** 181 ha × 5 L/ha = about 900 L.
3. **Thresher (PTO or belt) when no water power exists:** 5 L/t × 390 t = about 2,000 L (§2.4).
4. **Primary breaking of heavy sod** (new land) where horses cannot cope: 20–25 L/ha, **only on fields that must be broken in that year**; expect 6–8 ha/day with a 3-bottom plow on a 60 hp tractor **[approx]**.
5. **Hauling in an emergency** (a rescue, a medical transport, a long haul that horses cannot do in time).

**Total of 1+2+3: about 4,000 L a year**, which a stockpile of 20,000 L covers for **about 5 years**, **not** the 2–3 years of the main text, **if** the tractors do only seeding, binding and threshing and the horses do the rest (compare: main text §4.1 assumed 8,600 L a year for 300 ha). **Choose the tighter plan.** A decision of this kind is a community decision (Vol 8 Ch 1, 4), written down and posted, because each litre is then a litre not used elsewhere.

**Fuel keeping life.** Diesel stored in clean, sealed drums away from heat and water **keeps 1–2 years without treatment and 3–5 years if kept cold, dry and dark** **[approx]**; gasoline 6–12 months. Draw from the top, keep water out, and filter through cloth or felt before use. **Test any old fuel in one tractor for a day before committing the stock.**

---

## 27. Verification record for this pass

Recomputed in this pass; result in the right-hand column.

| Item (main chapter ref) | Result |
|---|---|
| Horse power 70–85 kgf × 0.9 m/s | 618–750 W; **correct** |
| Field capacity (35 cm plow 0.50; 70 cm 1.0; 2.1 m drill/binder about 3.0) | **correct**; drill table uses 2.6 ha/day for downtime |
| Seed rate 121 kg/ha; drill-turn calibration 126 turns | **correct** |
| Cereal area 181 ha; rotation 453 ha; seed 21.7 t; gross 272 t | **correct** |
| Seed saving 5.4 t = 22 people | **correct** |
| Threshing 195 machine-days; 5 L/t; 2,000 L | **correct** |
| Fuel budget 22,500 L / 6,600 L / 8,600 L; 20,000 L → 2.3 years | **correct as stated**; §26 shows a tighter plan |
| Canola oil 650 L/ha seed → 490 L pressed → 465 L biodiesel | **correct at 1,500 kg/ha**; see §16.5 for 800–1,000 kg/ha |
| Removal table (wheat 33 N, 5.5 P, 6 K) | **correct** |
| N budget (35 low, 90 high) | **correct** |
| Cow manure 22 kg total N, 11 kg available | **correct** |
| Village manure 975 t, 50 ha/yr, 5 kg N/ha | **correct** |
| Cereal P 925 kg/yr | **correct** |
| Bone P per cow; bone-meal %P | **corrected, §16.2** |
| Urea 11.5 ha/t; MAP 21 ha/t; stockpile 22,700 kg N; 10,400 kg P₂O₅ | **correct** |
| Bin capacity 78.5 m³ / 54–60 t; 6–7 bins | **correct** |
| Janssen pressures 2.8, 5.3, 7.5, 9.5 kPa; hoop tension 7–24 kN/m | **correct** (re-derived; wording corrected, §16.3) |
| Quern workers 22–44 | **correct** |
| Gin-mill horse count | **corrected, §16.1** |
| Labour budget 5,800 person-days; 23–25 FTE | **correct** |
| Land per person ≈ 0.75–0.95 ha | **correct**; a township holds about 9,000 people only if nearly all is farmable (roads, sloughs, bush and range are not) **[approx]** |
| Unit conversions (1 bu/ac = 67 kg/ha, 36.8 bu/t, township 9,324 ha) | **correct** |

---

## 28. Common mistakes (additions to §12)

17. Treating a **horse-gin mill** as a village mill (§16.1).
18. Assuming **bone alone** can cover phosphorus (§16.2).
19. Building a bin with **one strap per metre** because "wood is strong" (§16.3).
20. Running **an oversized thresher** from an undersized sweep (§17.2).
21. Seeding **saved hybrid canola** and wondering why the stand is ragged (§19).
22. Leaving **ground squirrels until July** (§24).
23. Ignoring **sulphur** on gray soil while blaming "nitrogen" (§21.1).
24. **Spreading urea or putting any nitrogen fertilizer with the seed** (burns seedlings; see §5.4 for rates, never in the seed row except the MAP limit given there).
25. **Cattle numbers set in spring** rather than from the measured hay stack in autumn (§23.3).
26. **Burning straw** (§23.2).
27. **No reseed reserve** held back until June 1 (§20.2).
28. Cleaning the drill **only at the start of the next season** (§18.3).

---

## 29. Still to verify (carried forward and new)

- Alberta grain-grade moisture limits (today's); hot-water treatment times for barley vs wheat (§7.5) against a prairie extension source.
- Horse sweep power and draft numbers against an ASAE handbook; **sweep walking speed and radius** (§17.2).
- Clover N contribution at central-Alberta sites; **water-use-efficiency constants** (§20.1) for local varieties.
- Canola oil gel points; bone P by process (§16.2); **gypsum rate for sulphur** on local gray soils (§21.1).
- Hopper-dozer and ground-squirrel control methods in local conditions (§24).
- **Diagrams still to be drawn:** grain drill (feed wheel), binder, bin hoops and discharge, bolting reel, hopper dozer, sweep and gear train (§17.2), ground-squirrel snare set.
- **Cross-references** (Vol/Ch numbers) against the final table of contents.
- **Deliberately omitted (unchanged):** extraction, purification or crystallisation of nitrate salts, and any use of nitrates other than as plant food. Ammonium nitrate carries a storage-safety warning only.

---

*End of revision pass 3 addendum.*
