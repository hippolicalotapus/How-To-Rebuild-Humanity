# Volume 9, Chapter 3 — Electronics & Computing Restart: Revision Pass 5 (Addendum)

*Part of "How To Rebuild Humanity" — private working copy. This addendum belongs to `book/v09-c03-electronics-computing.md` (pass 1 + Revision pass 1) and is read **together with** `-pass2-addendum.md`, `-pass3-addendum.md` and `-pass4-addendum.md`. Nothing in any earlier file has been cut or changed. This pass only **adds**: cross-reference corrections, resolution of open QA items, pointers to the single authoritative location for duplicated material, and new Alberta-specific content (cold-weather electronics, a triage card, a pole-setting diagram, wire-drawing, and fillable planners).*

**Assembly note:** in print order place this addendum immediately after the pass-4 addendum's "Revision pass 4 — log" and before Volume 9 Chapter 4. At the next full re-typeset, merge each correction into its home section and keep all earlier numbering.

**Tags:** **[UNCERTAIN]** best-available figure, check locally. **[GEN]** general figure from memory. **[VERIFY]** needs a label, test or surviving reference. **[SRC]** checked against a source named in §P5.9.

**How this pass worked.** Every "Vol X Ch Y" reference in the main chapter and the three addenda was checked against the chapter map in `00-front-matter.md` and, where a section number was cited, against the headings of the target file (Vol 5 Ch 3, Vol 5 Ch 4, Vol 5 Ch 6, Vol 7 Ch 1, Vol 9 Ch 6, Vol 10 Ch 4, Vol 1 Ch 4). `QA-report.md` and `ERRATA-qa-major-items.md` were read in full.

---

## P5.0 Cross-reference corrections and confirmations

**Result: no "Vol 1 Ch 1 = water" or "Vol 9 Ch 5 = medicines" errors exist in this chapter or its addenda.** The chapter uses none of those references. The following were checked and are **correct as written** (section numbers confirmed in the target files):

| Reference in this chapter | Target (checked) |
|---|---|
| "Vol 5 Ch 3 §1 / §1.4" safety, shock rescue | `v05-c03-electricity-batteries.md` §1, §1.4 (If someone is being shocked) |
| "Vol 5 Ch 3 §5" batteries; "§5.4" winter protection; "§5.5" battery safety | same file, §5, §5.4, §5.5 |
| "Vol 5 Ch 3 §6 / §6.2" fusing, wire size | same file, §6.3 fuses, §6.2 wire size and voltage drop |
| "Vol 5 Ch 3 §7, §8, §8.4, §8.5" generators, hydro/wind, dump loads, rewinding | same file, correct |
| "Vol 5 Ch 3 §9, §9.3" grounding and lightning, ground rods | same file, correct (§9.7 storm drill) |
| "Vol 5 Ch 6 §5.1, §6.4–6.5, §7.1–7.3, §8.2, §9.7" | `v05-c06-communications.md`, all correct; §8.2 does say 1.5 × mast height |
| "Vol 5 Ch 4 §2.3" spark test | `v05-c04-engines-machines.md` §2.3 (small gasoline engine: cleaning and spark) |
| "Vol 7 Ch 1 §6, §6.1" logs, slide rule | `v07-c01-mathematics-measurement.md` §6.1 log method, §6.2 slide rule |
| "Vol 10 Ch 4 §9" radio troubleshooting | `v10-c04-troubleshooting-decision-trees.md` §9 (silent radio or circuit) |
| "Vol 9 Ch 6 Part 3.1, §6.12" wire, motor rewind | `v09-c06-salvage-reverse-engineering.md` Part 3 §3.1 copper; §6.12 motor rewind |
| "Vol 1 Ch 4" first aid for electric shock | `v01-c04-first-aid-trauma.md` (CPR is §6.6) |

**Corrections and additions to references (apply on assembly):**

| # | Where | Problem | Correct target |
|---|---|---|---|
| 1 | Main §2.11 (step 3 and the source row of the table, "Vol 5 Ch 3 §2.3" cited as the sun-hour table) | The December sun-hour table is in **§3.2**, not §2.3 (§2.3 is the worked budget). Already corrected in §P3.0 item 1; this restates it so a reader of the main text sees it | `v05-c03-electricity-batteries.md` **§3.2** |
| 2 | Main §0 item 1 and §1 bench rule 5 ("first aid for electric shock (Vol 1 Ch 4)") | Correct but incomplete | Shock rescue steps: `v05-c03` **§1.4**; rescue breaths and CPR: `v01-c04` **§6.6**; burns and bleeding: `v01-c04` |
| 3 | Main §8.8 item 3 ("Medical and pharmaceutical references (Vol 1 Ch 4, Vol 3)") | Incomplete; the library has no pharmacy chapter | First aid `v01-c04`; infection `v03-c01`; **medicines and doses `v03-c03` §1** (and `v03-c01`); medical technology `v09-c04`. Never "Vol 9 Ch 5" (farming) |
| 4 | Main §10 "Radio troubleshooting tree: Vol 10 Ch 4 §9" | Incomplete | Also `v10-c04` **§20** (communications failures: signals, courier, radio, printing), **§21** (medical technology failures, when the failing part is a powered device) and **§24** (salvaged equipment will not work); and `v05-c06` §10.2 (master communications table) |
| 5 | Main line 189 flag: "check that Vol 6 Ch 1 gives a pole-setting rule" | **Checked: it does not.** `v06-c01-building-timber-framing.md` has no rule for setting round poles (its post rules are for building posts) | Use **§P5.5** below (pole-setting rule, dimensioned drawing) until Vol 6 Ch 1 gains one |
| 6 | §P3.6.1 "Making it: drawing copper through a die" with flag "check whether Vol 4 Ch 2 includes it" | **Checked: neither `v04-c02` nor `v09-c06` describes wire drawing (draw-plate).** The flag stands | Short method in **§P5.6** below |
| 7 | §P2.5.3 table ("Reuse old utility poles where safe (Vol 9 Ch 6)") | Right file, but pole-top transformers are PCB or oil-filled | `v09-c06` Part 4.3 (PCB warning) and its salvage table: "Transformers (pole-top): do not open, drain or burn. Leave them" |
| 8 | Main §10 "Community alarm plans, roles and logistics: Vol 8 Ch 1 and Ch 4" | Fine; the alarm codes themselves are in the Quick Reference | Alarm codes: **Vol 10 Ch 2 §30** (`v10-c02-quick-reference.md`) |
| 9 | Main §4 scope note and §4.2 (Morse table) | Morse table authority | Per the chapter map: **Telegraph, Morse table, crystal set = Vol 9 Ch 3 §4**; teaching method, procedure signals and message forms = `v05-c06` §6 |
| 10 | §P2.9 / §P4.4 "acids and copper salts: Vol 4 Ch 6" | Correct file; its lye/acid burn rules apply | Lye burns: flush with water **only**, never vinegar (V4C6 §14; ERRATA 4). Acid splash: flush with water 15–20 min |

---

## P5.1 Open QA-report and ERRATA items touching this chapter (all resolved here)

| Item | Status and resolution (safer value used) |
|---|---|
| QA-report status table, V9C3 row: "§2.3 should cite V5C3 §3.2" | **Resolved.** The sun-hour table is `v05-c03` §3.2 (see P5.0 item 1; §P3.0 item 1). §2.3 of *this* chapter is "Voltage and distance" and quotes no sun-hours; the stray cite was in §2.11 |
| ERRATA §1: "V9C3 never cut an old power line" — treat as fixed | **Confirmed fixed in the text** (main §0 item 3 and §1; §2.12 lock-and-tag). **Restated as a binding rule:** *Never cut, climb, strip or touch an old line. Treat every conductor as live and possibly back-fed from a generator, a solar site or an induced charge. Only a trained crew, with the line tested, earthed at both sides of the work and locked and tagged, may work on it.* |
| ERRATA §1/§2 flame-test items | Not in this chapter. Related safe rule for battery rooms and cellars: **no flame, spark or smoking** (hydrogen), and ventilate before entry (§P2.4). A flame is not a dependable gas test |
| Dose pointers ("Vol 9 Ch 5") | None in this chapter. Doses are in `v03-c03` §1.1–1.4 |
| Chapter-level QA: "R ≥ 3 passes" | Met (passes 1–5 recorded). Safety column "Y" |
| Main §1 table: capacitor discharge "10 kΩ, several-watt resistor" | **Tightened for safety** in §P5.4: the 10 kΩ method is for supply capacitors up to about 400 V only. Anything higher (microwave-oven capacitor about 2 kV, CRT anode, flash units with HV) is **not to be opened**; where the part must be handled, §P5.4 gives the high-voltage method |
| Main §1 table: swollen lithium cell | **Extended** in §P5.4 (distance, water, smoke) |
| §P2.8.1 step 4 (acid pickling of copper oxide) | Already superseded by §P3.0 item 3. **Binding safe rule:** if any acid is used, **add acid to water, never water to acid**, eye protection and gloves, outdoors, and the lye/acid first-aid rule above. Prefer mechanical scrubbing and test every disc (§P3.8) |
| Main §0 item 7 and §5.2: tube-making "often needs mercury" | **Rule:** do **not** make a mercury vacuum pump or handle liquid mercury. Salvage tubes and use only sealed tubes already made; mercury work is outside this library |
| QA "weapons / explosives / pathogen" screen | **None in this chapter.** Spark gaps and ignition coils appear only as parts to test and as a mistake to avoid (§P4.6.3, §P4.14 item 12). This pass adds no transmitter, high-voltage or energetic circuit |

---

## P5.2 Duplicate material: where the single authoritative text lives

Nothing is removed. When two places disagree, use the authority below (and the safer value).

| Topic | Places that treat it | **Authority** |
|---|---|---|
| Ground-rod installation, resistance targets | V5C3 §9.3; main §2.10 item 4 and §4.3 step 5; §P2.1.3; §P4.3.5 | **Installation:** V5C3 §9.3 and §P2.1.3. **Testing:** §P4.3.5 (62 % rule, AC from an isolating transformer). §2.10 item 4 is superseded (§P4.0 item 3) |
| Lightning protection and storm drill | V5C3 §9; main §2.10, §4.3, §4.5 | V5C3 §9.4–9.7 (checklists); this chapter adds the long-line arresters (§2.10) |
| Battery-room safety, hydrogen, short circuits | V5C3 §5.5; §P2.4 | V5C3 §5.5 for the rules; §P2.4 for the table covering radio huts and relay banks |
| Battery winter protection and capacity at cold | V5C3 §5.4; §P5.3 here | V5C3 §5.4 for the procedure; **§P5.3** adds the sourced freezing-point and cold-charge figures |
| Wire resistance and voltage-drop tables | V5C3 §6.2; main §2.9; §P4.1 (AWG table) | Main §2.9 for the village line; §P4.1 for gauge conversion; V5C3 §6.2 for low-voltage house wiring |
| Hydro estimate (5 × head × flow, flow in m³/s, kW) | V5C3 §8.1; main §2.2 and §2.11 | V5C3 §8.1; the rule is confirmed correct in §P3.0 |
| Crystal-set and regenerative coil tables | main §4.12; §P3.5; V5C6 §7.1–7.2 | **§P3.5** (the fullest table); §4.12 for the crystal set; V5C6 §7.1 for the formula |
| Morse code table and timing | main §4.2; V5C6 §6; V10C2 | Main §4.2 (the map's authority for the table); V5C6 §6 for teaching |
| Telephone station circuit | §P2.6.2 and §P3.4 | **§P3.4** replaces §P2.6.2 |
| Tube base drawings | §P2.10 and §P4.2 | **§P4.2** replaces §P2.10 |
| Slide rule construction | main §6.2 and V7C1 §6.2 | V7C1 §6.1–6.2 for the method; main §6.2 for the position table (no cut) |
| Salvage of wire and motors, PCB warnings | main §2.4, §3.1; V9C6 Part 3.1, Part 4.3, §6.12 | V9C6 Part 4.3 for PCB; V9C6 §6.12 for rewinds; §P3.6 for winding |
| Lithium cell safety | main §1 table and §8.7; §P2.4; §P5.4 | **§P5.4** (consolidated card); never charge below 0 °C (BU-410, §P5.9) |
| Radio hut power budget in winter | V5C6 §5.3; §P2.9.1; §P3.2 | V5C6 §5.3 for the worked budget; §P3.2 for the village tiering |
| Electric-shock rescue | V5C3 §1.4; V1C4 | V5C3 §1.4 for the electrical steps (turn off power first); V1C4 §6.6 for CPR |

---

## P5.3 Cold-weather electronics card (central Alberta, winters to −30 °C)

*[One page. Print and nail it in the radio hut, the battery shed and the salvage store.]*

**The five rules**
1. **Never charge a lithium-ion cell or pack below 0 °C.** It may appear to charge, but metallic lithium plates onto the anode, which permanently reduces capacity and makes the cell more dangerous when shaken or stressed. Bring it indoors and let it warm first. [SRC: BU-410]
2. **Lead-acid: keep it charged.** A discharged battery freezes at a much milder temperature than a full one. A frozen flooded battery usually cracks its case and leaks acid; a frozen sealed one loses capacity. [SRC: BU-410]
3. **Cold-soaked gear is wet gear in waiting.** Bring cold equipment into a warm room **sealed in a plastic bag or box** and leave it unopened and unpowered until it has reached room temperature (several hours for a radio or laptop [GEN]; overnight for a heavy case). Condensation inside a powered set shorts boards and corrodes contacts. Same rule for cold meters, cameras and drives.
4. **Do not flex cables or wire insulation below about −20 °C [GEN].** Old plastic and rubber insulation goes brittle and cracks, leaving bare copper. Warm a cable before coiling or bending it; inspect any cable that was handled cold before putting power on it.
5. **Static is worst in dry winter air.** Touch bare metal (a ground strap or a grounded rod) before handling chips, boards or drives (main §3.6).

**Lead-acid freezing points (electrolyte specific gravity, SG)** *[SG vs freezing: the end points are from the Battery Council International figures quoted by Battery University; the middle rows are [GEN] and approximate]*

| State of charge | SG at 25 °C | Freezes at about |
|---|---|---|
| Full | 1.265 | **−55 °C** [SRC] |
| About 75 % | 1.225 | −37 °C [GEN] |
| About 50 % | 1.190 | −27 °C [GEN] |
| About 25 % | 1.150 | **−15 °C** [SRC] |
| Flat | 1.120 | −9 °C [GEN] |

Alberta reading: a bank left at half charge in an unheated shed at −30 °C **can freeze**. Keep the winter bank above about 75 % (SG 1.225 or a resting 12 V battery at or above about 12.4 V [GEN]) and in an insulated, ventilated box. Hydrogen vents still need an outlet (§P2.4).

**Lead-acid charge voltage when cold** *[Battery University Table 3 values for stationary lead-acid; per 12 V battery (6 cells) = 6 × the per-cell figure. Sealed AGM and gel types usually need lower limits: read the label. [VERIFY label]]*

| Battery temperature | Charge limit per cell | Per 12 V battery | Float per cell | Float per 12 V |
|---|---|---|---|---|
| −20 °C | 2.70 V | 16.2 V | 2.45 V | 14.7 V |
| 0 °C | 2.55 V | 15.3 V | 2.35 V | 14.1 V |
| 25 °C | 2.45 V | 14.7 V | 2.30 V | 13.8 V |
| 40 °C | 2.35 V | 14.1 V | 2.25 V | 13.5 V |

Rule of thumb [SRC]: about **3 mV per cell per °C** (about 18 mV per °C on a 12 V battery); higher voltage when cold, lower when warm. A solar controller with no temperature sensor and a fixed 14.7 V will **undercharge** a very cold battery and **overcharge** a hot one; a battery shed that stays near 0 °C is a better answer than a clever controller. Charging lead-acid below freezing is allowed at a reduced current (about 0.3 C or less [SRC]).

**What else changes in the cold [GEN]**
- Alkaline dry cells lose much of their capacity below 0 °C; keep spares in an inside pocket.
- Small liquid-crystal displays go slow and dim below about −10 to −20 °C and recover when warmed; they are not broken.
- Old electrolytic capacitors lose capacitance and gain resistance when cold; a radio that misbehaves only in the cold may have one tired capacitor (§3.4).
- A mechanical relay or a key with a drop of oil that has thickened may stick; use a trace of light oil, wiped nearly dry.
- Metal contacts, ground clamps and pole hardware loosen and tighten with temperature: re-tighten telegraph and ground connections in spring and autumn (§4.14).

**Cold-start troubleshooting (radio hut or telegraph station)**

| Symptom | Likely cause | Check |
|---|---|---|
| Set dead after a cold night, battery looks fine | Battery voltage collapses under load when cold | Measure voltage **while transmitting or with a 10 W lamp load**; a 12.5 V battery that drops below about 10.5 V under load is too weak or too cold |
| Set works then fails after being brought in | Condensation | Switch off, remove the battery, dry in warm air (not a flame) for several hours |
| Intermittent line at the telegraph on cold mornings | Wire contraction or a cold joint | §4.11 contraction note (about 0.72 m per km of steel over 60 °C [from §P3.0 check]); look for sag-free, tight splices and loose clamps |
| High ground-rod resistance | Frozen soil | §P2.1.3: depth, or a second rod below the frost; test per §P4.3.5 |
| Lamp or display flickers, battery gauge odd | Cold-battery internal resistance | Warm the battery box; reduce load |

**Winter monthly checklist (tick and initial)**

| Task | Oct | Nov | Dec | Jan | Feb | Mar |
|---|---|---|---|---|---|---|
| Lead-acid SG or resting voltage logged; all above the 75 % line | | | | | | |
| Battery box vents open and clear of snow | | | | | | |
| Lithium packs stored cool, about 40–60 % charge, indoors above 0 °C | | | | | | |
| Cables inspected for cracked insulation | | | | | | |
| Antenna and line inspected for ice and sag; nothing near a power line | | | | | | |
| Spare parts store dry, sealed boxes with desiccant, no mouse damage | | | | | | |
| Ground-rod resistance test (§P4.3.5) done and logged | | | | | | |

---

## P5.4 Safer handling of stored charge, lithium cells and "open it or leave it?"

### P5.4.1 Discharging capacitors: two classes

**Class A: supply capacitors up to about 400 V** (computer and radio power supplies, inverter DC links at 12–48 V, tube-set filter capacitors) [GEN]
1. Disconnect from all power and batteries. Confirm with a meter (set to its highest DC volts range first).
2. Use a **10 kΩ, 5 W or larger resistor** soldered to two insulated leads with insulated clips, or held in insulated pliers.
3. Clip across the capacitor terminals and **hold for at least five time constants** (time constant τ = R × C: 10 kΩ × 1,000 µF = 10 s, so wait **50 s**). **One hand only; the other in a pocket.**
4. Re-measure with the meter. Then short the terminals with an insulated screwdriver blade across the bleeder **while you work** and again before you let go of the job.
5. Large electrolytic banks: repeat after ten minutes; some charge returns ("dielectric soakage").

**Class B: anything above about 400 V, or whose voltage you do not know** (microwave-oven capacitor and transformer, CRT anode and its "dag" coating, flash units with large HV capacitors, ignition and neon-sign transformers)
- **Do not open the case.** Take only the outer parts (the chassis, cord, motor, fan, switch). Leave the high-voltage section sealed and marked **"HV – LEAVE"**.
- If you must handle one (for example to move or discard it), use only a **purpose-made discharge probe** (a resistor of at least 100 kΩ in a long insulating handle, rated for the voltage), with a second person present who knows the switch and first aid (V5C3 §1.4; V1C4 §6.6). Never discharge a high-voltage capacitor by shorting it with a screwdriver: the arc can burn the eyes and hands, and the part may rebound charge.
- A CRT is also an implosion hazard (main §1). Never carry one by its neck. Leave it in its housing and set it outdoors away from foot traffic, labelled.

### P5.4.2 Swollen, hot or damaged lithium packs (consolidates main §1, §8.7 and §P2.4)
1. **Do not charge, puncture, squeeze, shake or try to discharge it.**
2. Carry it **outdoors** with tongs or thick gloves and set it on bare ground or in a metal pail with a few cm of dry sand, at least **10 m from any building, hay, fuel or vehicle** [GEN]. Put a stone or board over the pail only if it is not sealed: **never seal a cell in an airtight container.**
3. Smoke and vapour from a cell fire are **toxic** (they contain irritating and corrosive gases): stay upwind and away. A small cell that begins to fume or flame is normally cooled with **plenty of water**; a large pack can reburn for hours, so keep people clear and **do not fight it indoors** [GEN].
4. Electrolyte on skin or in the eyes: flush with water for at least 15 minutes and seek help [SRC: BU-410 caution].
5. Leave it to stand for a day or more; store or discard far from buildings. Mark the spot.

### P5.4.3 One-page card: "Open it or leave it?" (salvage triage for powered gear)

| Step | Question | If yes | If no |
|---|---|---|---|
| 1 | Is it still connected to anything (cord, battery, solar, generator, antenna, telephone line)? | **Disconnect first** (cut power at the source, not at the device). Remove all batteries and packs | Go on |
| 2 | Is there swelling, hissing, a hot or sweet-chemical smell, leaking fluid, a burnt smell, or scorch marks? | Treat as hazardous: outdoors, §P5.4.2; **do not power it** | Go on |
| 3 | Is it one of: CRT or old TV, microwave oven, flash unit, neon or ignition transformer, pole-top or oil-filled transformer, old ballast, large oil-filled capacitor, magnetron, mercury switch, selenium stack? | **Class B or toxic. Take only the outside parts. Do not open. Mark "LEAVE"** (main §1; V9C6 Part 4.3) | Go on |
| 4 | Was it cold-soaked (below about 0 °C)? | Warm it **sealed** (P5.3 rule 3), several hours | Go on |
| 5 | Is it a mains-powered unit? | Test **only** through a fused or lamp-limited supply (§3.8), 12 V first where possible, eye protection on | Go on |
| 6 | Do you know what every part is? | Test and sort (§3.3, §3.5) | **When unsure, do not connect it to anything powerful** (main §0 item 10) |
| 7 | Does it work, partly work, or fail? | **Tag:** green (works), amber (parts only), red (scrap or hazard) with date and tester's initials | |

---

## P5.5 Setting a line pole: rule and dimensioned drawing (resolves the flag at main line 189)

**Rule (planning figure [UNCERTAIN]; check against any surviving utility standard):**

> **Embedment depth = 1.2 m + 10 % of the pole's total length**, rounded up, at least. Hole diameter = pole butt diameter + about 20 cm. Never less than 1.5 m for any line pole.

| Pole length (total) | Minimum depth in ground | Pole height above ground |
|---|---|---|
| 5 m | 1.7 m | 3.3 m |
| 6 m | 1.8 m | 4.2 m |
| 7 m | 1.9 m | 5.1 m |
| 8 m | 2.0 m | 6.0 m |
| 9 m | 2.1 m | 6.9 m |

*[Note for comparison: the common utility rule is 10 % of length plus 0.6 m. The book's figure is the more conservative one. The ground freezes to depth in Alberta and heaves shallow poles; setting at or below about 1.8–2 m where the soil is easy and tamping well reduces frost jacking. Frost depth for central Alberta is given in V10C3/V6C2; a pole set shallower than local frost can be lifted and loosened.] [UNCERTAIN]*

```
          wire (steel or copper), 40–60 m spans between poles
             |
   ======o===|==================  <- insulator on a bracket, at least 4 m above ground
         |   (road crossing: 5.5 m clearance)
         |
         |   pole (round, bark off, butt charred or preservative-treated)
         |
 ground ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~ surface; mound the soil up 15 cm so water runs off
      \  |  /
       \ | /     backfill: tamp in 15 cm layers with a bar until the soil rings
        \|/      (stones and gravel at the base, coarse stones around the neck)
      +--+--+
      |  |  |    <- depth D = 1.2 m + 10 % of pole length (table above)
      +-----+    <- flat stone or plank under the butt (prevents sinking)
        hole = pole diameter + 20 cm
```

**Corner, end and hill poles** carry side pull: add a **guy** (wire to a buried deadman log or a rock anchor, at 45°) or a **brace pole**; set these poles **0.3 m deeper** than the table [GEN]. A line is only as strong as its end poles.

**Safety (new):** never set or stand a pole under or near any old power line (stay clear by at least the length of the pole plus 3 m); call off the work in wind, ice or thunder; two people minimum; the lifting rig (a "gin pole" or a pair of forked "pikes") is rated for the pole's weight (a 7 m green spruce pole weighs several hundred kg [GEN]: weigh it by the displaced-volume method in V7C2 before you lift it). Keep children and spectators away from the hole (caving ground).

---

## P5.6 Drawing copper wire: a short method (resolves the flag at §P3.6.1)

*[Neither Vol 4 Ch 2 nor Vol 9 Ch 6 describes it. Drawing is a craft: expect many failed pulls. The best source of wire is still salvage (§P3.6.1) and the best insulation is still the original enamel.] [GEN]*

**Tools:** a **draw-plate**: a strip of hard steel (a salvaged file, a cold chisel blank or a tool-steel bar, hardened and tempered to a spring colour) about 5–8 mm thick, with a graded row of **tapered holes**; a pair of strong tongs or a vice-and-crank "draw bench" (§P3.6.3 winding jig can be adapted); beeswax, tallow or soap for lubricant; a fire for annealing.

**Steps**
1. **Start from the nearest salvaged size.** Strip a heavier wire with a sharp tool (outdoors, no burning of insulation: toxic smoke; §P3.6.1).
2. **Anneal** the wire: heat to a dull red and let it cool slowly in air (or quench in water; copper stays soft). Pickle off scale with a **mechanical scrub** (sand and a rag); avoid acids.
3. **File one end to a taper** about 3 cm long and thread it through the first hole **from the large side**.
4. **Lubricate** the wire thoroughly and **pull steadily** (do not jerk). Each pass should reduce the diameter by **about 10–15 %** [GEN].
5. **Step down hole by hole.** After **3–4 passes** the copper work-hardens and becomes brittle: **re-anneal** before continuing.
6. **Measure** the finished wire with a calipers or by winding 10 turns side by side against a rule (turns per cm = 1 ÷ diameter in cm; tables in §P4.1).
7. **Insulate** per §P3.6.2 (shellac or varnish: alcohol vapour is flammable, no flame near).

Finest wire is a skilled trade; **plan to use salvaged enamelled wire for any fine coil**.

---

## P5.7 Fillable planners

### P5.7.1 Salvage inventory and test log (one line per item; copy this sheet)

| Tag no. | Date | Item / source (building, vehicle, bin) | Class: green / amber / red | Tests done (meter, bulb, load, polarity) | Result and spec (V, A, Ω, µF, type) | Bin / shelf | Tested by |
|---|---|---|---|---|---|---|---|
| | | | | | | | |
| | | | | | | | |
| | | | | | | | |
| | | | | | | | |
| | | | | | | | |
| | | | | | | | |

*Rules:* every item gets a tag and a date; red items (hazard or scrap) are listed too so nobody picks them up again; write polarity on any diode or rectifier you test (§P3.8.3); keep one copy in the hut and one in the store (main §8.6).

### P5.7.2 Household or village energy budget (fill before collecting any parts; see §2.2, §2.11, §P3.2, V5C3 §2.5)

| Load | Qty | Watts each | Hours/day | Wh/day = Qty × W × h | Essential? (Tier 1 or 2) |
|---|---|---|---|---|---|
| Lamp (LED) | | | | | |
| Radio (receive) | | | | | |
| Radio (transmit, short) | | | | | |
| Pump | | | | | |
| Refrigerator or cold box | | | | | |
| Phone / laptop charge | | | | | |
| Other | | | | | |
| **Daily total (Wh)** | | | | | |

Next steps (fill):
- Daily need ÷ 0.8 (battery and inverter losses) = **______ Wh from panels or source**.
- December sun-hours (V5C3 §3.2: about 1.0–1.5): panel watts needed = Wh ÷ sun-hours = **______ W**. If this is much more than you can mount, cut the load or add hydro, wind or an engine generator (§P3.2).
- Battery: daily Wh × 2 days ÷ 0.5 (depth of discharge) ÷ 0.9 = **______ Wh**; divide by system volts for Ah.
- Cold derating: in an unheated shed at −20 °C plan for **at most about half** the room-temperature capacity of a lead-acid bank [GEN; confirm against V5C3 §5.4]. Insulate and heat the box before buying more batteries.

### P5.7.3 Station log (telegraph or radio hut), one page per week

| Date | Time (24 h) | Battery V (idle / under load) | Temp °C (hut / outside) | Traffic sent / received (message numbers) | Faults, repairs, adjustments | Operator |
|---|---|---|---|---|---|---|
| | | | | | | |
| | | | | | | |
| | | | | | | |

### P5.7.4 Parts-store check (quarterly)

| Check | Date | OK? | Action |
|---|---|---|---|
| Boxes sealed, desiccant dry (blue or colour-change, or re-dried) | | | |
| Mouse or insect damage (droppings, chewed wire) | | | |
| Lithium cells at 40–60 % charge and above 0 °C | | | |
| Tube sets: no cracked glass, no loose cap, no white film inside | | | |
| Spare-fuse stock for each circuit rating | | | |
| Paper manuals and data sheets dry and dated | | | |

---

## P5.8 Storage of spare electronics in Alberta: practical notes

- **Metal cans** (ammunition cans, steel drums with clamp lids): sealed with a rubber gasket, desiccant bag, and every item **unplugged and unconnected**. Lightning-induced surges reach gear through wires; an unconnected board in a closed steel can is far less exposed. A closed metal can is also a mouse barrier. *This is simple good practice and not a guaranteed shield against any specific event.* [GEN]
- **Not in the roof space or an unheated shed** for batteries and drives (heat in summer, cold-soak in winter: rule 3 in §P5.3).
- **Away from windows** and from walls that sweat. Raise boxes 10 cm off the floor.
- **Label each box** (tag numbers from §P5.7.1) and keep the inventory sheet on paper.
- **Fire:** no store of lithium cells next to lead-acid batteries or fuel; keep a bucket of sand and a fire extinguisher or water source at the door (V6C6 for settlement fire safety).

---

## P5.9 Verification status (pass 5)

**Checked against a source this pass (web access available):**
- **Lithium-ion charging below 0 °C (main §1, §8.7, §P2.4; the rule "never charge below 0 °C"):** **confirmed.** Battery University, "BU-410: Charging at High and Low Temperatures" (batteryuniversity.com/article/bu-410-charging-at-high-and-low-temperatures; last updated 1 March 2022) states: Li-ion charge window **0 °C to 45 °C**; "no charge permitted below freezing"; lithium plating on the anode under sub-freezing charge causes permanent degradation and a safety risk; fast charge only from 5 to 45 °C; allowable charge current at −30 °C is about 0.02 C (impractical).
- **Lead-acid freezing (§P5.3):** BU-410 quotes Battery Council International: **SG 1.15 freezes at −15 °C; SG 1.265 at −55 °C**; a frozen flooded battery cracks and leaks; sealed packs lose capacity. **Confirmed for these two points.** The mid-points in my table are [GEN].
- **Cold-charge voltage compensation (§P5.3):** BU-410 Table 3 values and the 3 mV per cell per °C rule: **confirmed** as given for stationary lead-acid. Sealed types: read the label **[VERIFY]**.
- **Ground-rod fall-of-potential 62 % rule (§P4.3.5, §P4.0 item 3):** web search returned standard manufacturer application notes (Fluke "Fall-of-Potential Measurement", Megger "Ground Tester Application Note"); I **did not read their text this pass**, so the 62 % figure stays as recorded in pass 4 **[GEN]**; no contradiction found.

**Items on the library-wide verify list that appear in this chapter:** none of bleach and chlorine doses, canning times, cure ratios, magnetic declination, ice thickness, selenium/copper advice for Alberta forage, or varroa control. (The word "selenium" here means the **rectifier element**, §P2.8.2, a toxic material to be left alone, not the livestock mineral.) **Nothing to verify; no change.**

**Not checked (no source available or not needed):** December sun-hours for Alberta (V5C3 §3.2; recommend NRCan photovoltaic-potential data when a surviving copy exists [VERIFY]); the pole-setting depth rule in §P5.5 [UNCERTAIN]; wire-drawing reduction per pass [GEN]; capacitor-discharge times (calculated from τ = RC, [GEN]).

**Carried-forward open items** (from §P4.12): fuse 5× rule; small-generator fault current; 1 MΩ at 500 V insulation acceptance; gravity-cell resistance; induction-coil and carbon-transmitter data; magneto resistances; microcontroller flash retention; octal pin-outs beyond the 6V6/6L6 pattern; relay drop-out ratio.

---

## P5.10 Cross-references added in pass 5

* Cold-weather electronics and battery freezing: §P5.3; V5C3 §5.4; §P2.4; §P2.1.3; §4.11; V10C4 §17 (cold house) and §19 (frozen pipes, pumps) for the shed and hut itself.
* Capacitors, lithium, triage: §P5.4; main §1, §3.6, §8.7; V5C3 §1.4; V1C4 §6.6; V9C6 Part 4.3.
* Pole setting: §P5.5; main §2.5, §2.10; V6C1 (not covering poles; see P5.0 item 5); V6C2 (frost depth).
* Wire drawing: §P5.6; §P3.6, §P4.1.
* Planners: §P5.7; §2.11, §P3.2, §P4.3.6, §8.6; V5C3 §2.5.
* Storage: §P5.8; main §8.5–§8.7; V6C6 (fire safety).

---

## P5.11 Common mistakes added in pass 5

1. **Charging a lithium pack that has been outside overnight** (§P5.3 rule 1).
2. **Leaving a half-charged lead-acid bank in an unheated shed** (§P5.3 freezing table).
3. **Opening a warm-room radio that was just brought in from −25 °C**, or powering it up wet (§P5.3 rule 3).
4. **Bending cold cable** and splitting the insulation (§P5.3 rule 4).
5. **Treating a microwave-oven or CRT capacitor like a power-supply capacitor** (§P5.4.1 Class B).
6. **Shorting a high-voltage capacitor with a screwdriver** (§P5.4.1).
7. **Sealing a swollen cell in an airtight can** (§P5.4.2).
8. **Setting a line pole shallower than local frost and without tamping** (§P5.5).
9. **Setting a pole near an old power line** (§P5.5; main §0 item 3).
10. **Pulling wire through a draw-plate without annealing** after 3–4 passes (§P5.6).
11. **A salvage log with no polarity marked on tested diodes** (§P5.7.1, §P3.8.3).
12. **Trusting a fixed-voltage solar controller on a freezing battery** (§P5.3 charge-voltage table).

---

## Revision pass 5 — log

**Date of pass:** 2026-12-04 (scheduled task T11, chapter 2 of 5, cycle 1). The main chapter, passes 2–4 addenda, `QA-report.md`, `ERRATA-qa-major-items.md` and `00-front-matter.md` were read; target sections in Vol 5 Ch 3, Ch 4, Ch 6, Vol 7 Ch 1, Vol 9 Ch 6, Vol 10 Ch 4 were checked. **Nothing was cut, rewritten or overwritten.**

**Errors and open items resolved:** every cross-reference confirmed or corrected (§P5.0, ten entries; the chapter has no water or medicine mis-references); both "check whether another chapter has it" flags answered (no pole-setting rule in Vol 6 Ch 1; no wire-drawing in Vol 4 Ch 2 or Vol 9 Ch 6) and filled (§P5.5, §P5.6); QA/ERRATA items closed (§P5.1); capacitor, lithium and mercury safety tightened (§P5.1, §P5.4).

**New content:** cold-weather electronics card with sourced lithium and lead-acid figures; "open it or leave it" triage card; pole-setting rule and drawing; wire-drawing method; four fillable planners; storage notes; duplicate-material authority table (§P5.2).

**Possible next additions:** a one-page "first week of a salvaged-radio hut" start card; a fault-finding card for a closed-circuit telegraph line in a thaw; worked example of hand-calculating a coil from salvaged wire; a Vol 6 Ch 1 pole-setting section (to carry §P5.5 on assembly); confirm December sun-hours and the 62 % rule from a surviving source.

**Sources used:** Battery University, BU-410 "Charging at High and Low Temperatures" (batteryuniversity.com/article/bu-410-charging-at-high-and-low-temperatures); search results for Fluke "Fall-of-Potential Measurement" and Megger ground-tester application note (not read in full).
