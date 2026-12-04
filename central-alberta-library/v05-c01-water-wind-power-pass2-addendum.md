# Volume 5, Chapter 1 — Water Wheels, Windmills & Mechanical Power
## Pass-2 addendum (add-only; written 2026-12-04, task T06)

*Belongs after `v05-c01-water-wind-power.md`. Nothing in the chapter has been cut or rewritten. Where this addendum and the chapter disagree, **this addendum wins** (it uses the safer value). Tags: **[UNCERTAIN]** best-available figure; **[GEN]** general figure from memory; **[VERIFY]** needs a label, test or reference.*

**Contents:** Part A cross-reference corrections · Part B QA/ERRATA and internal-consistency fixes (including a **spillway sizing correction that matters for dam safety**) · Part C duplicate-material pointers · Part D new material (cards, dimensioned diagrams, worked examples, planners, troubleshooting) · Part E verification record.

---

## PART A. Cross-reference corrections

Authority: Chapter Map in `00-front-matter.md`.

| Where in V5C1 | Says | Correct target |
|---|---|---|
| §10.6 (weep-hole line) "Vol 1 Ch 1 says about 2.5 m" | "Vol 1 Ch 1" | Water is **`v01-c01-water.md`** (V1C1b), not `v01-c01-threat-assessment-first-72-hours.md`. Read the sentence as "Vol 1 Water chapter says about 2.5 m". The deeper figure (Vol 6 Ch 4, 2.7 m) is the one to use (see B6). |
| Header "cold-water first aid → Vol 1 Ch 4" and §12 item 1 "(Vol 1 Ch 4)" | Vol 1 Ch 4 | Correct: `v01-c04-first-aid-trauma.md`. (Hypothermia and cold-water rescue are there; CPR/rescue breaths are §6.6 of that file.) |
| Header "wells vs latrines → Vol 3 Ch 2"; §3.4; §11.5 | Vol 3 Ch 2 | Correct: `v03-c02-sanitation.md`. |
| "wells, hand pumps, rope pump, windmill-to-well hookup, irrigation → Vol 6 Ch 4" (and §5–6, §5.3, §11, §5.4 sub-references) | Vol 6 Ch 4 | Correct file `v06-c04-wells-pumps-irrigation.md`. Section numbers (§5–6, §5.3, §5.4, §11) were not re-checked against that file in this pass **[VERIFY]**: look up by heading if the number does not match. |
| "milling at scale, grain storage → Vol 9 Ch 5 §8–9"; "Vol 9 Ch 5 §9.1/§9.2" | Vol 9 Ch 5 | Correct for **milling and grain** (`v09-c05-mechanized-farming-fertilizer.md`). Vol 9 Ch 5 is farming and fertilizer; it is **not** medicines. No change needed here. |
| "electricity from a wheel → Vol 5 Ch 3"; "engines → Vol 5 Ch 4"; "fuel → Vol 5 Ch 2" | Vol 5 Ch 2–4 | Correct (`v05-c02-…`, `v05-c03-…`, `v05-c04-…`). |
| "metal gears, bearings, line shafts → Vol 9 Ch 2 (Part 8, Part 9)"; babbitt warning "(Vol 9 Ch 2)" | Vol 9 Ch 2 | Correct file `v09-c02-steel-machine-tools.md`; part numbers **[VERIFY]**. |
| "grain → Vol 2 Ch 2, Ch 4"; ergot/mould clean grain "(Vol 2 Ch 2)"; fat from butchering "Vol 2 Ch 5" | Vol 2 | Correct: Ch 2 grains and field crops; Ch 4 cooking; Ch 5 livestock. |
| "forge → Vol 4 Ch 2; clay, lime → Ch 3; leather belts → Ch 4; rope, pitch → Ch 5; hand tools/saws → Ch 1" | Vol 4 | Correct. |
| "levers and gears theory → Vol 7 Ch 2; weather and ice → Vol 7 Ch 5; troubleshooting → Vol 10 Ch 4" | Vol 7/10 | Correct. |
| "mill buildings, roads, bridges → Vol 6 Ch 5" | Vol 6 Ch 5 | Correct (`v06-c05-roads-bridges-fences-mills.md`). Fire separation and dam-site layout: Vol 6 Ch 6. |

**Wrong-reference summary:** the only genuinely wrong reference in the chapter is "Vol 1 Ch 1" for water (§10.6). Every other pointer lands in the right volume and chapter. Cross-reference **section numbers** into Vol 6 Ch 4 and Vol 9 Ch 2 should be rechecked on assembly.

**Missing pointers (add these):**
- Drinking water from any creek, pond, ram or well used at the mill: **Vol 1 water chapter (`v01-c01-water.md`)** for boiling/chlorine; quick figures in **Vol 10 Ch 2**.
- Hand-washing for anyone handling flour: **Vol 3 Ch 1** (see C2).
- Hypothermia and drowning first response: **Vol 1 Ch 4**; the first 72 hours: Vol 1 Ch 1.
- Dam breach and flood warning for a settlement: **Vol 6 Ch 6**; flood/ice-jam knowledge: **Vol 7 Ch 5**.

---

## PART B. QA-report and ERRATA items touching this chapter; internal corrections

**B0. Status.** `QA-report.md` and `ERRATA-qa-major-items.md` contain **no item specific to V5C1** (its status row says R=2, "no open note"). ERRATA item 3 (V5C4 §5.5 power example, use 200 kPa) concerns the engines chapter, not this one. The items below come from checking V5C1 against the front-matter Safety Principles, the Quick Reference values, and its own arithmetic.

### B1. Ice thickness (§12 item 2) — REPLACE
The chapter says "Clear ice 10 cm thick carries one person walking; use 15 cm or more for safety." **Use the library values (front matter, Safety principles):**

> **Stay off ice until at least 15 cm of clear, hard ice for one person on foot; 20 cm for a group; 25–30 cm for a horse and sled; 40 cm or more for a loaded team.** Measure in several places. White, grey, snow-ice, ice over moving water, near inlets/springs/tailraces/weirs, or ice that has been undercut by a pond drawdown (§10.3) is much weaker: treat as unsafe regardless of thickness. Ice thickness near a wheel or weir is never uniform.

(Source check in Part E.)

### B2. SPILLWAY SIZING (§3.6) — CORRECTION (dam safety)
The chapter's rule "0.3 m depth over a crest passes about 0.5 m³/s per metre" **over-states** the capacity. Standard weir flow for a broad crest is **q ≈ 1.7 × H^1.5** (m³/s per metre of crest; H = depth of water over the crest in metres) **[GEN]**. At H = 0.3 m this gives **about 0.28 m³/s per metre**, roughly **half** the chapter's figure. Using the chapter's number would build a spillway about **1.8 times too short**, which is the commonest way a small dam fails (water goes round the end and cuts the bank).

Use this instead:

| Depth over crest H (m) | q = 1.7 H^1.5 (m³/s per m of crest) |
|---|---|
| 0.20 | 0.15 |
| 0.30 | 0.28 |
| 0.40 | 0.43 |
| 0.50 | 0.60 |
| 0.60 | 0.79 |
| 0.75 | 1.10 |

**Crest width = design flood flow ÷ q.** Example from the chapter: spring flood 3 m³/s.
- Accept 0.3 m flood depth: crest **10.8 m**.
- Accept 0.5 m: crest **5.0 m**.
- A 6 m crest passes 3 m³/s at H = 3 ÷ (1.7 × 6) = 0.294 → H ≈ **0.44 m**.

**Corrected freeboard rule:** the abutments (ends of the dam) must be **at least 0.5 m above the design flood surface**, that is, **crest height + H + 0.5 m**, not "0.5 m above the crest" (the chapter's figure is lower than the flood itself in the 6 m example). Put the **lowest** point of the whole structure at the spillway so no flood can find an easier way round.

**Estimating the design flood without instruments:** find the highest debris/mud/bark-scrape line on both banks; measure the cross-section area A (m²) below that line (width × average depth); guess surface speed from how a stick moves in a lesser flood and multiply by 0.8; flood Q ≈ A × v × 0.8. If you cannot do this, assume **spring flood = 10–50 × the March low flow** (chapter §10.4) and size for the top of the range. **[UNCERTAIN]** — when in doubt make the crest wider and lower; rebuild the first year if the high-water mark shows it was too short.

### B3. Site-scoring table (§1) — "downstream of latrines and yards" is the wrong way round
The last row of the site-scoring table reads "< 1 km, **downstream** of latrines and yards". Pass 3 corrected the §3.4 checklist so that the mill goes **upstream** of latrines, middens and livestock yards (it handles food; the creek is also drinking water), but the table row was left. **Read the row as:** "< 1 km from people and fields, and **upstream** of latrines, middens and livestock yards." Also read §3.4's clumsy item as: "**Mill site is upstream of any latrine, midden or livestock yard.** [ ]". The drinking-water intake should sit **upstream of the mill's tailrace as well**, and never below any latrine (Vol 3 Ch 2).

### B4. Steel drums (§9.4, Savonius rotor "two halves of a steel drum") — SAFETY FIX
Front-matter rule: **never cut, weld or heat a closed container, gas cylinder or drum.** A drum that held fuel, solvent or chemicals can explode when cut or heated, even if it has been empty for years. For a Savonius rotor:
- Use **only** a drum that held a known non-flammable, non-toxic substance (water, grain, honey/syrup, food-grade), or sheet metal/boards instead. Do not use a fuel, oil, solvent or unknown-chemical drum.
- Remove both bungs, **fill completely with water**, and cut only with **cold tools** (cold chisel, tin snips, hacksaw) with the water level above the cut. No torch, grinder or forge on any drum.
- Better: build the rotor from plank or sheet-metal half-cylinders and avoid drums altogether.

### B5. Frozen-wheel freeing (§10.1 item 5) — add lock-out and stand-clear
Before pouring warm water on a stuck, ice-bound wheel: **close and tie shut the gate and bypass, chock the wheel, and stand out of the line of rotation.** A frozen wheel that suddenly frees can swing by its own unbalanced ice load or the head of water. Never reach into a pit under a wheel that may move. Use the §12 lock-out routine.

### B6. Frost depth and weep-hole depth (§10.6)
V5C1 quotes a weep hole at about 2.7 m (0.3 m below frost depth, so frost depth 2.4 m). The Water chapter says about 2.5 m. **Use 2.7 m** (deeper = safer), per Vol 6 Ch 4. (QA-report minor item: Vol 10 Ch 3 frost depth 2.5 → 2.4 m; with 2.4 m the weep hole is 2.7 m.) Also note that frost depth varies with snow cover and soil: bury tanks and ram pipes at least this deep or keep them in a heated space.

### B7. Rock-dust and stone burst (§7)
Add: **a millstone that bursts at speed throws fragments.** Never exceed the rim speed in §6.1 (6–9 m/s); never run a runner with a crack or one that did not ring clear; build a wooden or masonry **case (tun)** around the stones; stand and stay out of the plane of the stone when it is first brought up to speed; check for loose iron before every run. A runner raised off its bed by a heap of grain feeding wrongly can touch the bedstone: sparks and flour dust are a fire and explosion risk (see §7.5 and B8).

### B8. Grain-dust explosion rule (§7.5) — tighten
Add: **no open flame or hot surface in the grinding room, no tools that spark (steel on stone) while the mill is running or dusty, no electric or lantern light in the mill during grinding; use daylight windows or an outside lamp through glass.** Sweep with a damp broom and wash the floor weekly; keep dust off beams and bearings (a bearing running dry and hot is the usual ignition source). Never fight a flour fire with a blast of air or a thrown bucket of dry flour: smother and withdraw.

### B9. Children
Under the library rule, children under 16 do not do forge, kiln, mine, well, felling, roof, ice, lye or surgical work. **Add:** children under 16 stay clear of the wheel, gear room, dam, spillway, tailrace, pit and ice around the mill, and do not climb towers. Tell them why (cold, current, moving wood).

### B10. Hydraulic-ram and Archimedes-screw water is not safe to drink
Ram and screw water comes from the creek. **Treat it as untreated surface water** (boil or chlorinate per `v01-c01-water.md`; not just the "protected well" caveat in §11.5). A ram-fed tank must be covered.

### B11. Windmill pump output (§9.2)
The chapter's estimate (≈0.25 L/s at 6 m/s from a 25 m lift, 2–6 m³/day) is consistent (4–8 windy hours × 0.9 m³/h = 3.6–7.2 m³/day, and the lower figure is the sensible one to plan on). **Plan on the low end (2 m³/day)** until you have a month of measured tank-fill. Check the **well yield first** (Vol 6 Ch 4).

### B12. Tag cleanup
The chapter uses lower-case **[verify]**. Read every **[verify]** as **[VERIFY]**. Read any rule-of-thumb figure with no tag (efficiencies, rim speeds, bucket counts, gear-pitch rules, ram output ratio, screw flows) as **[UNCERTAIN]**; the arithmetic checks (below) show the numbers are internally consistent, not that they are field-proven.

### B13. Arithmetic re-check performed in this pass (all agree with the chapter)
Wheel D 2.6 m at 1.2 m/s → 8.8 rpm; torque 760 W ÷ 0.924 rad/s ≈ 826 N·m (chapter 830); gear tooth counts coprime (65/16, 33/8) and stone speed 147 rpm; pit-wheel PD 1.86 m and tangential force ≈ 890 N; stone nut chord 78 mm; stone weight ≈ 258 kg; shaft rules give 100 mm (bending example) and 75 mm (twist); 45 mm shaft ≈ 180 N·m working torque; Norse jet 7.7 m/s and ≈ 260 W; Archimedes flow ≈ 2.4 L/s and 35 W; wheel-driven pump ≈ 64 L/min and 210 W hydraulic; post-mill ≈ 1.8–2.2 kW at 6 m/s. A rough stress check of the shaft rules (100 mm shaft under a 1,000 kg central load across 1 m ≈ 25 MPa bending; 75 mm under 2,490 N·m ≈ 30 MPa shear, against mild-steel yield of the order of 250 MPa **[GEN]**) shows large safety margins: the rules are **conservative**, as the chapter says. The chapter's request for a mechanical reviewer for §5.4 stays open.

---

## PART C. Duplicate material: single authoritative location

| Topic | Where it appears | Authoritative location | Note |
|---|---|---|---|
| Hand-washing and bleach dilution tables | Vol 3 Ch 1 and Vol 3 Ch 2 | **Vol 3 Ch 1** (infection and hygiene) | V5C1 does not repeat them; point millers and cooks to Vol 3 Ch 1 |
| Ergot brine strength | Vol 2 Ch 2 and Vol 2 Ch 4 | **Vol 2 Ch 2** (grain cleaning); Vol 10 Ch 2 for the card value | V5C1 §7.5 says only "clean grain first (Vol 2 Ch 2)". Do not copy a brine figure here; if the two Vol 2 chapters differ, use the weaker-risk (stronger-screening) reading and Vol 10 Ch 2 |
| Kraut/pickle/vinegar; butter/ghee | Vol 2 Ch 3 and Ch 4 | Not in V5C1 | n/a |
| Sand-filter ripening and gravel layers | Vol 1 water and Vol 10 Ch 4 | Not in V5C1 | If you add a settling pond or sand filter at the mill, use `v01-c01-water.md` |
| Boiling fuel figures | Vol 1 water and Vol 10 Ch 2 | Not in V5C1 | n/a |
| Frost depth, weep hole, tank freezing, well yield | V5C1 §10.6, §9.2; Vol 6 Ch 4; Vol 1 water | **Vol 6 Ch 4** | Use 2.7 m weep hole (B6) |
| Rope pump, shaduf, windmill-to-well hookup | Vol 6 Ch 4 (full) and V5C1 §11 (summary) | **Vol 6 Ch 4** | |
| Milling at village scale, 1.2 m stones, grain storage | V5C1 §7 and Vol 9 Ch 5 §8–9 | **Vol 9 Ch 5** for scale and storage; **V5C1** for power and gearing | Vol 9 Ch 5's 1.2 m stone figures need ≥ 2.5 kW at the stone |
| Metal gears, bearings, babbitt, lineshaft in iron | V5C1 §5, §6, §8 (wooden version) and Vol 9 Ch 2 | **Vol 9 Ch 2** for metal; **V5C1** for the wooden millwright version | |
| Ice thickness table | V5C1 §12, front matter, Vol 6 Ch 5, Vol 7 Ch 5, Vol 10 Ch 2 | **Front matter / Vol 10 Ch 2 card** | See B1 |
| Cold-water immersion, hypothermia | V5C1 §12 and Vol 1 Ch 4 | **Vol 1 Ch 4** | Card D1 below is the mill-site short form only |

---

## PART D. New material

### D1. ONE-PAGE CARD — Cold water and ice at the mill (read to every worker)

**Why:** most deaths near mill creeks are from cold-water shock and falling through ice, not from the machinery.

**1-10-1** (chapter §12): about **1 minute** to get breathing under control, about **10 minutes** of useful movement, about **1 hour** before unconsciousness. **[GEN]**

**Never be alone** at the weir, pit, tailrace or pond. Keep at the site: **a 20–30 m rope with a floating object tied to the end, a long pole or ladder, dry clothing, a wool blanket, and a way to light a fire (Vol 1 Ch 3).**

**If someone falls in (REACH – THROW – DON'T GO):**
1. **Shout for help.** Do not jump in after them.
2. **Reach** with a pole, ladder, branch or clothing (lie flat if on ice).
3. **Throw** the rope and float; tell them to hold on and kick.
4. **If they are on ice:** the rescuer lies flat, pushes a ladder or the pole ahead, and the victim kicks their legs level and pulls out onto the ice, then **rolls** away from the hole rather than standing. Everybody crawls or rolls back along the path the rescuer took.
5. **Do not go onto ice you would not walk on yourself.**

**After the person is out (Vol 1 Ch 4 has the full cold-injury section):**
- Move to shelter, **remove wet clothing gently** (handle the casualty as little as possible if shivering has stopped, speech is slurred or they are confused), insulate from the ground, wrap in dry layers and blankets, cover the head, give warm sweet drink only if fully awake and able to swallow.
- If **not breathing** or **no pulse**: start rescue breaths and compressions (**Vol 1 Ch 4 §6.6**) and continue; the cold victim may be revived after a long time.
- Do not rub limbs; do not put a very cold casualty in a hot bath.

**Ice rules:** see B1. **Never** walk on a pond just after drawdown (§10.3); **never** cross near the intake, rack, spillway or tailrace.

**If you fall in alone and get out:** stay out of the wind, get the wet layer off and a dry one on within minutes, then move and rewarm; tell somebody.

### D2. Dimensioned text diagram — the example overshot wheel and pit (40 L/s, 3 m)

```
 SIDE ELEVATION (all dimensions metres unless noted; example wheel D 2.6, width 0.9)

   pond ~~~~~~~~~┐            sluice gate (lifts)
   level          │  headrace 0.6 wide x 0.2 deep water, slope 1:500
   (design)       ▼___________________________________┐
                                                       ▼ launder (flume) 0.9 wide
                         top of wheel                  ──┐  gate opening ≈ 0.04 high at design flow
                      ╭─────────────╮                    │  (jet sheet 0.9 x 0.04 at 1.4 m/s ≈ 50 L/s;
                  ╱   │  D = 2.6    │  ╲                    open less for 40 L/s)
                 │    │  32 buckets │   │   water descends this side →
                  ╲   │  depth 0.22 │  ╱
                      ╰──────┬──────╯
         wheel pit  ┌───────┴────────┐  pit width 1.0 (0.9 wheel + 0.05 each side)
         walls      │   tailwater    │  tailrace floor ≥ 0.2 below lowest bucket at LOW water
      logs/rock     └───────────────→──── to creek, drains freely, slope ≥ 1:200
   head = 3.0 from pond surface to tailwater surface at design flow
   Axle centre height above tailwater = 0.2 + 1.3 = 1.5 m (D/2 + clearance)
   Bearing blocks on 0.3 m stone or log sills, removable; jack points 0.4 m travel for flood lift.
```

**Gate opening rule** (all **[UNCERTAIN]**): opening height ≈ Q ÷ (width × 1.4 m/s × 0.7 contraction). For the example, 0.04 m³/s ÷ (0.9 × 1.4 × 0.7) ≈ **0.045 m**: a gate that opens only a few centimetres at design flow. Make the gate screw- or lever-adjusted in 5 mm steps. Too big an opening only wastes water and makes the wheel overspeed.

### D3. Dimensioned text diagram — tripod and winch for lifting a millstone or setting a wheel

For the 260 kg runner (§7.2) or setting bearing blocks. Light-duty only; heavier loads (wheel shafts, 600–1,000 kg wheels) need a gin pole or A-frame with proper anchors and a proof load. **All figures [UNCERTAIN]; prove with a test load before trusting.**

```
 TRIPOD (front view)                          PLAN (feet)
                ┌─ lashing 0.5 m from tips          foot A
                │  (5 wraps + 2 frapping)           ╱   ╲  3.0 m between feet
              ╱ ╲  ← apex ≈ 4.3 m above ground     ╱     ╲
             ╱   ╲                                foot B ─── foot C
            ╱  ▲  ╲     3 legs of straight spruce/tamarack,
           ╱   │load   ╲   5 m long, 200 mm at butt, 120 mm at tip,
          ╱    │ (under   ╲   sound, no knots in the middle third
         ╱     │  centre)  ╲   Feet: set in dug pockets, triangle of rope
        ▀      ▼            ▀     or poles tying the feet together; chock each foot.
   Block and tackle hangs from the lashing, 4 parts of rope.
   Winch: a drum 0.2 m diameter turned by a 0.5 m handle (mechanical advantage ≈ 5)
   with a ratchet and pawl, bolted or lashed to one leg and anchored; rope anchored
   to the drum, 3 wraps always remaining.
```

- **Working load limit:** 300 kg with sound 200 mm legs, 4-part tackle, new or inspected rope. Beyond that, use a larger structure. **Never** stand under a lifted load; use a tag line from the side.
- **Rope tension** (hanging 260 kg, 4 parts): 260 × 9.8 ÷ 4 ≈ 640 N per part, ~770 N with friction. Winch handle force ≈ 770 ÷ 5 ≈ 150 N, so two people on the handle.
- **Proof test:** hang 1.5 × the load (sandbags or water drums) 10 cm off the ground for 10 minutes; check lashing, feet and legs; no movement or cracks.
- **Use a second rope** (a safety line) round the load for anything over a person's head.
- **Never** lift over people; **never** use one leg as a lever; **never** work in wind over about 8 m/s (Beaufort: small trees sway).

### D4. Worked example — measuring a creek (float method), central Alberta

An aspen-parkland creek, 10 m straight reach, late March (design flow month). Float times for five trials: 24, 26, 23, 27, 25 s; average 25 s. Velocity = 10 ÷ 25 = **0.40 m/s**. Width 2.4 m; depths at 0.5 m steps across: 0.10, 0.22, 0.28, 0.25, 0.12 m; average (with the two banks as 0) about 0.19 m. Flow = 2.4 × 0.19 × 0.40 × 0.8 ≈ **0.146 m³/s = 146 L/s**.

**Reality check:** that is high for March for a creek this size (spring flood is already starting). Measure again in the **last week of February** and again in **mid-August**: late-summer flow may be **under 10 L/s** (prairie creeks often dry up). The design flow is the **lowest month you intend to grind in**, not the best day. With a 3 m head, an overshot wheel (η 0.65) at **10 L/s** gives 9.8 × 10 × 3 × 0.65 ≈ **190 W**, enough for a 0.6 m stone at the bottom of its range (3 kg/h) or for pondage (§10.3). Write the lowest figure down in the planner, D8.

### D5. Worked example — what a village of 60 needs from the mill

- Flour: 60 people × 0.5 kg/day = **30 kg/day**, about 11 tonnes a year.
- Example wheel (650 W at the stone): ≈ 6–13 kg/h. Needs **3–5 hours of grinding per day** or one long run on two days of the week; fill the flour store after harvest.
- Winter pondage (§10.3): 100 m³ drawn from the pond ≈ 5–12 kg flour. To grind 30 kg flour on a winter day: **250–600 m³ of storage**, e.g. a **300 m² pond drawn 1 m** (300 m³, usable only if ice-free water remains under the ice at the intake) **[UNCERTAIN]**. That is a lot of storage; the small mill will therefore run in **batches a few times per week**, and the hand quern (Vol 9 Ch 5 §9.1) is the reserve during freeze-up.

### D6. Worked example — a wind-pumped stock-water tank (prairie farmstead)

Demand: 40 head of cattle × 45 L/day winter, more in summer (≈ 90 L/day in heat) **[GEN]** → 1.8–3.6 m³/day; plus 20 people × 20 L = 0.4 m³/day. Total about **2.2–4 m³/day**. A salvaged 2.4 m multi-blade windmill at 6 m/s gives **2–6 m³/day** (§9.2), so it is just enough in the average and short in calm weeks. Therefore: **tank volume ≥ 7 days' demand ≈ 15–28 m³** (a lined earth pit or a stock tank group), a second water source, and **never let the tank be the only drinking water** (boil or chlorinate per the Water chapter). Check the well yield (Vol 6 Ch 4) before connecting the pump, and **fence the tank from livestock manure**.

### D7. Fillable planner — site survey and design

(Copy this page for each candidate site.)

| Item | Mid-winter (Jan–Feb) | Late winter (Mar) | Spring melt (Apr–May) | Late summer (Aug) |
|---|---|---|---|---|
| Date and observers | | | | |
| Stream open or frozen? | | | | |
| Float time average (s) | | | | |
| Width (m) | | | | |
| Mean depth (m) | | | | |
| **Flow Q (L/s)** = W × d × (10 ÷ s) × 0.8 × 1000 | | | | |
| Flood mark height above summer water (m) | | | | |
| Ice jam signs / bark scars (Y/N) | | | | |

| Design | Value |
|---|---|
| Design (lowest usable) flow Q = ____ L/s | |
| Net head H = ____ m (after 5–10% channel loss) | |
| Power P = 9.8 × Q × H × η = ____ W (η = ____) | |
| Wheel type / D / width / rpm | |
| Shaft: bending d = 10∛(W·L) = ____ ; twist d = 5.5∛(3T) = ____ ; chosen = ____ mm | |
| Stone D / rpm = 140 ÷ D / total ratio | |
| Spillway: flood Q = ____ m³/s ; chosen H = ____ ; crest width = Q ÷ (1.7 H^1.5) = ____ m | |
| Abutment height above crest = H + 0.5 = ____ m | |
| Site-score total (0–18, walk away if under 12) | |
| Mill upstream of latrines/middens/yards? (Y/N) | |
| People living below the dam? (Y/N; if yes, do not build) | |

### D8. Fillable planner — mill log (one line per run)

| Date | Start–end | Water level / gate (cm) | Wheel rpm | Grain kg in | Flour kg out | Stone gap setting | Bearings (warm/hot) | Notes (ice, noise, cogs) |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |
| | | | | | | | | |

### D9. Fillable planner — seasonal tasks and winter ice log

| Date | Air °C | Water open? | Frazil/anchor ice seen? | Gate position | Wheel parked (empty/trickle) | Action taken |
|---|---|---|---|---|---|---|
| | | | | | | |

**Standing orders (post on the mill door):** (1) After every Chinook or thaw, re-check gate, rack, wheel pit and wheel before dark. (2) At –25 °C or colder with a clear sky, expect frazil in the night: close the gate and park the wheel empty before sunset. (3) Never leave a wheel running unattended through the night. (4) Report any new crack in a cog, shaft, arm or the dam to the steward the same day.

### D10. Extra troubleshooting for central Alberta conditions

| Situation | Likely cause | Action |
|---|---|---|
| Wheel found frozen solid in the morning | Water left in buckets or pit; thaw then freeze | Close gate, chock wheel (B5). Free with warm (not boiling) water or wait; dry the spot. Next time drain flume and park the wheel with empty buckets |
| Flow suddenly drops at –25 °C | Frazil or anchor ice choking the rack/intake | Close the gate, rake rack from the bank (wood rake), wait for dawn; never step on ice near the intake |
| Headrace overflows at night in January | Sheet ice and ice dam in the channel | Open the bypass; break ice from the bank with a wooden bar; do not wade |
| Sudden rise after Chinook | Meltwater on frozen ground | Close gate, open bypass, raise or lift wheel (§4.2 flood plan), watch the weir overnight |
| Bearings stiff, wheel starts hard in cold | Tallow cold-hardened | Warm the bearing block (a covered coal or warm-water pan beside, never an open flame under dry wood), thin tallow with liquid fat (2:1 per §5.3) **[UNCERTAIN]** |
| Cogs squeal and smell hot | Dry, tight, misaligned | Stop; lock out; grease with long applicator; check pitch contact with chalk |
| Flour bitter or burnt smell | Stones too close or grain overheated | Open the gap; slow the wheel; sweep and discard first batch |
| Flour has pebbles/grit | Soft stone or touching stones | Dress stones; sift; discard if gritty; check grain cleaning (Vol 2 Ch 2) |
| Ram suddenly silent in winter | Frozen supply or waste outlet iced | Open and clear; drain if freeze continues (see §11.3 winter) |
| Windmill tank empty after a calm week | Normal | Ration stock water; carry/bucket from the well; add a second storage tank |
| Windmill head squeals in cold | Stiff oil | Light oil or rendered fat thinned with lamp oil; furl first, climb in calm dry weather only |
| Rime on blades, rotor shakes | Ice imbalance | Furl, stop; wait for a thaw; **never climb an iced tower** |

### D11. Salvage sources for this chapter (what to look for on a prairie farm or in a small town)
- **Farm windmill heads and towers:** inspect as in §9.2 before reuse.
- **Truck/automobile differentials, transmissions, wheel hubs and axle shafts:** step-up gear and bearings (see §6.2 caveat on hypoid gears; **Vol 9 Ch 6** for salvage method).
- **Bronze/brass bushings from pumps and machinery:** bearings.
- **Grain augers, conveyor chain, roller chain:** gearing and belts; keep guards.
- **Steel pipe:** ram drive pipe, penstock, rake bars. **No galvanised or painted pipe for drinking-water pumping without a long flush**; if unknown, treat as non-potable (Vol 1 water).
- **Rubber/leather belts:** conveyor belting is a good flat belt.
- **Granite boulders and erratics:** millstones (§7.1).
- **Wooden grain bins and barn beams:** seasoned tamarack/spruce is rare in barns; check for rot at the ends.
- **Do not** take salvage from live electric lines (Vol 9 Ch 3) or from closed tanks and cylinders (B4).

### D12. Mill hygiene and food safety
- The mill handles food. Everyone who handles flour washes hands with soap and clean water before starting and after toilet or livestock work (**Vol 3 Ch 1** tables).
- Keep **animals, wild birds and rodents** out; seal the building; store grain on racks.
- **Wet grain spoils and sprouts**: dry grain to storage moisture (Vol 2 Ch 2; Vol 9 Ch 5 §8) before milling. Moist flour in a warm room moulds in days; store cool, dry, covered.
- **Clean grain first:** ergot and mould screening per Vol 2 Ch 2.
- **Do not eat flour with a visible mouldy or musty smell, dark purple-black kernels (possible ergot), or rodent droppings.** Fix: discard, or feed to animals only if it is only coarse dust (and not ergot-contaminated); ergot is poisonous to livestock too.

### D13. Mill emergency drill (practise once a season)
1. **Shout "Stop!"** — the person nearest closes the gate and brake.
2. Second person opens the bypass; third brings the rope and pole.
3. Everyone clears the pit before anyone enters it.
4. **Person caught in gears:** do not reverse the wheel by hand unless it is safe; stop the wheel first (gate, brake, dog clutch), then free the person; treat bleeding first (Vol 1 Ch 4), keep warm, splint, call for help.
5. **Person in water:** D1 card.
6. **Fire in the mill:** get everyone out first; do not use water on an oil/tallow fire; smother; protect the dam and the grain store (Vol 6 Ch 6).

---

## PART E. VERIFICATION RECORD (2026-12-04)

Web access was available through a search tool in this run.

| Item | Chapter figure | What was found | Status |
|---|---|---|---|
| **Ice thickness for walking** | Chapter §12: 10 cm carries one person, 15 cm "safe"; front matter: 15 cm one person on foot, 20 cm group | Canadian Red Cross guidance, as quoted by CCOHS (ccohs.ca/oshanswers/hsprograms/work_ice.html), Parks Canada (parks.canada.ca "Ice Safety" bulletin) and a retailer's guide: **at least 15 cm (6 in) of clear ice for skating, walking or skiing in small groups**; the snippet for a larger-group figure was cut off (the library's 20 cm for a group is kept as the safer, front-matter value). The Lifesaving Society poster gives **10 cm minimum for walking/fishing on new, clear ice, 7 cm or less: stay off** | **15 cm one person, 20 cm group adopted (B1);** 10 cm figure withdrawn. Larger loads (25–30 cm horse and sled, 40 cm+ team) kept from the front matter **[UNCERTAIN]** (not re-verified here) |
| Spillway flow per metre | 0.5 m³/s/m at 0.3 m | Standard hydraulic weir formula q ≈ 1.7 H^1.5 gives 0.28 | **Corrected (B2) [GEN]**; confirm with a local hydrology reference or a trial against a measured flood **[VERIFY]** |
| Central Alberta mean wind speed at 10 m (chapter: 4–5 m/s) | 4–5 m/s | Environment Canada climate-normals pages were found (climate.weather.gc.ca/climate_normals) but no number could be extracted in this run | **[UNCERTAIN]**: keep the wind log (§9.1); use a local Environment Canada normal if a copy survives |
| Winter air density +20% | §2 | Standard physics (density ∝ 1/T: –25 °C vs +20 °C ≈ +18%) | OK **[GEN]** |
| Frost depth 2.4 m / weep hole 2.7 m | §10.6 | Not verified in this run; follows Vol 6 Ch 4 | **[VERIFY]** against local frost-depth practice |
| Bleach/chlorine doses, canning times, cure ratios, magnetic declination, selenium/copper for forage, varroa control | Not in this chapter | n/a | n/a |
| Grinding energy 50–100 kWh/t | §7.4 | Not verified in this run | **[UNCERTAIN]** |
| Timber rot life (tamarack 15–30 y; aspen 5–8 y) | §5.1, §4.2 | Not verified in this run | **[UNCERTAIN]** |

---

## Open items remaining after this pass
1. Independent mechanical-engineering review of §5.4 shaft rules, bearing pressure limit, gear-tooth loading and the tripod working load (D3).
2. Rechecking of section-number cross-references into Vol 6 Ch 4 and Vol 9 Ch 2 on assembly.
3. Field test of the spillway, rim-speed, gate-opening and grinding-energy figures on a model.
4. A true drawn diagram of the cog template; a drawn weir/spillway plan using B2.
5. Local data: central-Alberta mean wind speed, frost depth, March low flows for named creeks.

*Next in the T06 rotation: Vol 5 Ch 2, Fuel, Charcoal & Heating.*
