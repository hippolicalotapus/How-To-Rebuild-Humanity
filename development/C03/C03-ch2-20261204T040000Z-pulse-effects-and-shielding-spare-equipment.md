# C03 Ch2 — What an electromagnetic pulse does to equipment, and how to protect a small set of spares

Additive draft, UTC 2026-12-04. Volume C03. Status: DRAFT. Calculations run by script (review/calc/C03_ch2_shielding_calc.py, output .out.txt). Waveform constants are taken from a US Department of Energy memo read in full this run (section 20, s1); the skin-depth and absorption formulas from one trade-magazine article (s2). Material conductivities, steel permeability, the slot-leakage rule of thumb and every practical container recommendation are ASSUMED or UNVERIFIED. **No pulse test has been done on any construction in this chapter. Nothing here is a validated hardening method.**
Scope and safety: this chapter is protective only. It describes the *environment* as published benchmark numbers used by infrastructure owners and teaches how to keep a few spare devices unconnected and enclosed. It contains no information on producing, delivering or enhancing any pulse, and none will be added to this volume.
Cross-references: C03 Ch1 (what to do when power is gone for any reason); C04 (solar storms, same late-time physics); A05 (original Vol05 electricity); A09 Ch3 (electronics, original); D04 (wire and drop calculation); D08 (signalling); B04 (moisture, relevant to container storage).

## 1. Purpose
Give a household or small community (a) a correct, non-sensational picture of what the three published pulse components are and what each can and cannot reach, (b) a ranked way to decide which few devices are worth protecting as spares, (c) physics-based rules (skin depth, gaps, cables) for building enclosures, (d) a cheap paper-and-radio acceptance test that detects a bad enclosure, and (e) honest limits: a passed test here shows an enclosure is not obviously leaky at one frequency, not that a device inside would survive.

## 2. Principles
1. **Three different things, three different reach.** Using the DOE 2021 benchmark memo: E1 is a very fast spike (peak at 4.84 ns, full width at half maximum about 23 ns, 10–90% rise about 2.5 ns, peak field 50 kV/m); E2 a slower pulse, 10–100 V/m between roughly 0.01 µs and 1 ms; E3 a slow, seconds-to-minutes field (peaks of 80 V/km, the "blast" part, and 50 V/km, the "heave" part). Reproduced and checked in Table 1.
2. **Length collects, short does not.** Fast fields are picked up by conductors that are long compared with the shortest wavelength involved; the slow E3 field matters only for very long lines (tens of km), because induced voltage is roughly field × length (Table 2). A pocket radio on a shelf and a transmission line are different problems.
3. **Fewer connections, fewer problems.** The common route in is a cable: mains wiring, antenna lead, phone charger lead. A device with no attached conductors, switched off, is the simplest case.
4. **Enclosures fail at gaps, not walls.** Thin metal already absorbs well at high frequency (Table 4); a seam or lid gap of a few centimetres can leak almost everything above about 100 MHz (Table 5, Fig. C03-F02).
5. **Spares beat hardening.** Cheaper and more reliable than protecting what is in use is to keep a few cheap unused duplicates of the devices that matter, enclosed and unconnected, and to be able to repair with parts.
6. **Do not let the unlikely crowd out the likely.** Storms, ice, floods, fire and cyber or equipment failure take down grids far more often than any pulse; Ch1 covers all of them. This chapter is for the item list that is still worth a few hours of effort.

## 3. Prerequisites
Ch1 load tiers; basic Ohm's law (A05); tape measure; AM broadcast reception in the area (needed for the acceptance test, section 11). Ability to read a decibel table (Table 3).

## 4. Inputs, assumptions and conditions
**Standard**: time, metal containers, a spare radio, paper. **Resource-constrained**: only household metal (biscuit tins, cooking pots with lids, aluminium foil, steel cabinets). **Emergency**: no preparation done; the only action is to unplug and move small devices into the best available metal container immediately. **Last resort**: accept the loss; plan repair from salvage (Ch7, proposed) and keep paper copies of everything in Ch1.
Assumed constants (all UNVERIFIED handbook values): conductivity copper 5.8e7 S/m, aluminium 3.5e7 S/m, mild steel 1.0e7 S/m; steel relative permeability set to 100 below 100 kHz and to 1 above, a deliberately cautious guess because it is frequency- and alloy-dependent.

## 5. Tools and how to make them
- Tape measure and ruler (A07). Pencil, graph paper.
- **A battery AM radio** (a cheap analog one; digital-tuned units work if they pick up a station reliably). If none, a hand-wound AM test receiver is described in D08/A09 (not yet developed; if absent, the test in section 11 cannot be done and the enclosure must be treated as unproven).
- **A portable two-way or FM receiver** as a second, higher-frequency check (FM broadcast is around 100 MHz).
- **Contact improvement without bought parts**: steel wool or a strip of cleaned bare aluminium folded over the lid edge to bridge the seam; sandpaper or file to bare the metal where lid meets body.
- Cardboard, dry cloth, or dry wood as spacer. Never use damp materials (B04).

## 6. Substitution rule
No step may require buying a manufactured shield. Containers: any steel can or drum with a tight metal lid; galvanised steel bin; metal filing cabinet drawers (poor: long seams); cooking pot with a pot lid (poor); a microwave oven or metal oven (unproven: door seams and glass); a steel box built from sheet by folding and lock-seaming (needs D05/A04 skills). Wrapping in several layers of household aluminium foil with all overlaps folded over ≥ 25 mm and crimped is a poor but non-zero fallback (Table 4: a foil layer alone gives little at 1 MHz).

## 7. Calculations with worked examples
### 7.1 What the benchmark pulse numbers are (checked)
E1(t)=E0·k·(e^(−at) − e^(−bt)), E0=50 kV/m, k=1.3, a=4×10⁷ s⁻¹, b=6×10⁸ s⁻¹ (DOE memo, same as IEC 61000-2-9). Script result: peak at ln(b/a)/(b−a)=4.84 ns of 50.00 kV/m; full width at half maximum 23.0 ns; 10–90% rise 2.47 ns; energy density ∫E²/η₀ dt = 0.1145 J/m² (η₀=376.73 Ω), against 0.114 J/m² printed in the memo's Table 1: agreement. Rule of thumb bandwidth ≈ 0.35/rise time = 142 MHz (a rule of thumb, not a measurement). **Meaning**: the energy per square metre is small (about a tenth of a joule); the danger is the very high field and the very high frequencies that couple into wires and into semiconductor junctions, not the total energy.
**Table 1 — Benchmark values (DOE 2021 memo, "not hardening standards")**

| Component | Peak field | Time scale | Checked value in script |
|---|---|---|---|
| E1 | 50 kV/m | peak at 4.84 ns; FWHM 23 ns | peak 50.00 kV/m; FWHM 23.0 ns |
| E2 | 100 V/m (10–100 V/m range) | about 0.01 µs to 1 ms | E2(1 ms)=36.8 V/m (memo table prints 38; coarse table) |
| E3a "blast" | 80 V/km | about 1 s peak, decays over ~10 s | E3a(1 s)=79.5 V/km (memo table 81) |
| E3b "heave" | 50 V/km | peak near 30 s, over ~200 s | E3b(30 s)=48.5 V/km (memo table 49) |

The memo states the field values are benchmarks for susceptibility testing, include a factor of 2 margin over DOE's assessed threat, and assume 40° N and ground conductivity 10⁻³ S/m. The small differences in the last row are from the memo's rounded tables, not an error found in the equations.

### 7.2 Slow field and long lines (E3)
Induced open-circuit voltage ≈ field × length (uniform-field first estimate; real values depend on ground conductivity and circuit resistance and are not computed here). Worked example: household circuit 50 m = 0.05 km: 80 V/km × 0.05 km = 4 V. A 100 km line: 80 × 100 = 8,000 V.
**Table 2 — Slow-field voltage along a line**

| Line length | at 80 V/km | at 50 V/km |
|---|---|---|
| 0.05 km | 4 V | 2.5 V |
| 1 km | 80 V | 50 V |
| 10 km | 800 V | 500 V |
| 100 km | 8,000 V | 5,000 V |
| 500 km | 40,000 V | 25,000 V |

**Reading**: slow-field effects concentrate on long grid lines and large transformers, and are beyond what a household can protect; they are the reason the *grid* may be down for a long time (Ch3, proposed). A small battery device with no long cable is essentially unaffected by this component.

### 7.3 Fast field and cables (E1): why cables matter
Upper bound only: open-circuit voltage ≤ field × length. At 50 kV/m, 1 m of wire: 50,000 V; 10 m: 500,000 V; 0.1 m: 5,000 V. These are NOT predictions: real coupling is far lower because of geometry, orientation, wire height above ground, circuit loading and breakdown. They show only that voltage scales with conductor length, so **shorten or remove cables**.

### 7.4 Skin depth and absorption (formula source s2; constants assumed)
δ = 1/√(π f μ σ), μ = μ₀ μᵣ, μ₀ = 4π×10⁻⁷ H/m; absorption loss A(dB) = 8.69 × t/δ (one skin depth thick ≈ 9 dB; doubling thickness doubles dB).
Worked example: copper at 60 Hz: δ = 1/√(π·60·4π×10⁻⁷·5.8×10⁷) = 8.53 mm (script check against the well known ≈ 8.5 mm). Copper at 100 MHz: δ = 6.6 µm = 0.0066 mm. A foil 0.016 mm thick of aluminium at 100 MHz: t/δ = 0.016/0.0085 = 1.88; A = 8.69×1.88 ≈ 16 dB.
**Table 3 — Skin depth δ (mm), assumed constants**

| Material | 1 kHz | 100 kHz | 1 MHz | 100 MHz | 1 GHz |
|---|---|---|---|---|---|
| Copper | 2.090 | 0.209 | 0.0661 | 0.0066 | 0.0021 |
| Aluminium | 2.690 | 0.269 | 0.0851 | 0.0085 | 0.0027 |
| Mild steel (µr 100 to 100 kHz, then 1) | 0.503 | 0.0503 | 0.1592 | 0.0159 | 0.0050 |

(The steel row at 1 MHz uses µr=1 by assumption, hence δ rises there; real µr falls gradually. Treat the steel row as indicative only.)
**Table 4 — Absorption loss of the metal alone (dB), assumed constants**

| Sheet | Thickness mm | 1 MHz | 100 MHz |
|---|---|---|---|
| Aluminium foil, household | 0.016 | 2 | 16 |
| Heavy-duty foil | 0.05 | 5 | 51 |
| Steel can wall | 0.3 | 16 | 164 |
| Galvanised steel can | 0.5 | 27 | 273 |
| Copper sheet | 0.1 | 13 | 131 |

**Reading**: at 100 MHz and above a thin steel can wall absorbs far more than any measurable value; the figures in the 100–270 dB range have no practical meaning because a seam leaks long before. Absorption alone is not total shielding effectiveness (reflection adds; at low frequencies magnetic fields penetrate), but the practical limit is the aperture.

### 7.5 Gaps and holes (unverified rule of thumb)
For a slot of longest dimension L, at wavelength λ=c/f (valid for L<λ/2): SE ≈ 20 log₁₀(λ/2L) dB (Ott-type rule, **not source-read this run, UNVERIFIED**). Worked example: L=20 mm, 100 MHz: λ=2.998 m; λ/2L=74.95; SE=37.5 dB (script rounds to 37). A lid that does not seat along a 300 mm can circumference acts as a slot up to ≈0.94 m long: the rule gives no shielding above c/(2L)=159 MHz.
**Table 5 — Leakage rule of thumb (dB)**

| Longest gap L | 100 MHz | 1 GHz |
|---|---|---|
| 1 mm | 64 | 44 |
| 5 mm | 50 | 30 |
| 20 mm | 37 | 17 |
| 100 mm | 24 | 4 |
| 300 mm | 14 | ≈0 (rule invalid) |

**Mesh**: an opening of 5 mm stays useful to about λ=20L → 3 GHz; 25 mm → 600 MHz (rule of thumb). Screens must be bonded at every crossing and at the edge all the way round.

## 8. Procedure
**8.1 Choose the few things worth keeping (do on paper)**: list in this order, take only what fits: (1) battery AM/FM or hand-crank radio; (2) a basic analog multimeter; (3) small solar charge controller or a simple 12 V charge circuit; (4) LED lamps and spare fuses; (5) two-way radio and spare battery; (6) a thermometer and hand tools. **Do not** enclose large appliances; protection is for items that restore Tier 0–2 loads of Ch1.
**8.2 Prepare each spare**: remove batteries (they can leak and short); detach all cables, antennas, adapters; place device in a paper bag or wrap in dry cardboard (insulation from the metal, avoiding shorts); label the bag.
**8.3 Enclosure**: pick a steel can or bin with a lid; bare the metal at the lid seat with file or sandpaper; if there is a rubber gasket, it insulates the seam: remove it or add a bridge strip of steel wool or folded foil so the lid touches metal along the whole circumference; close the lid; tape the seam with several layers of aluminium foil tape or folded foil wrapped round the edge from lid to body. Line the inside bottom with 10 mm of dry cardboard. Place items without touching the walls.
**8.4 Place and log**: store dry, off the floor (B04), away from windows; record contents on the paper list (section 18).
**8.5 For installed systems**: unplug (do not merely switch off) the radio, charger and antenna leads when a major storm approaches. Install a lightning arrester per local electrical code (specialist: Section 16). **Emergency**: if warned, do 8.2 and place devices in the best container available.

## 9. Drawings
C03-F02 (development/illustrations/C03/C03-F02-slot-leakage-vs-gap-length.svg): bar chart of Table 5, hatched 100 MHz bars and white 1 GHz bars. Still to draw: F03 container cross-section with numbered parts (lid, gasket removed, steel-wool bridge, foil tape, cardboard liner, device bag); F04 test layout (radio inside, station tuned). Not yet drawn.

## 10. Measurements, tolerances and logs
Measure the lid seat gap with a feeler (a strip of paper 0.1 mm thick tells whether a gap exceeds 0.1 mm). Record the radio station, the volume setting and the dial position; record "audible/inaudible" for each test (form in section 18). No numerical tolerance can be given for a pulse; a seam gap target of < 1 mm everywhere is a design target following Table 5, not a validated limit.

## 11. Inspection and tests
**11.1 AM radio test (cheap acceptance test)**: tune the radio to a strong local AM station; place it inside the container on a cardboard spacer, lid closed and taped; the station must become inaudible; then open and re-close the lid at a different angle and re-test. If still audible, the seams leak at the AM band (≈ 0.5–1.6 MHz) and the enclosure is not usable. **Limits**: AM wavelengths are hundreds of metres; passing proves only a decent seam at low frequency. Repeat with an FM or two-way radio placed inside and a second one outside transmitting a short key-up for 2 s at 1 m distance: the inside radio must not hear it. Passing is necessary, not sufficient: it does not demonstrate pulse survival (no pulse test has been done by this project). Do not use a radio with a long telescopic antenna extended.
**11.2 Visual**: bright seams, rust, dents, missing foil bridge, damp. **11.3 Annual**: open, check for corrosion, test spare radio works with fresh batteries.

## 12. Failure modes and troubleshooting
- Signal still audible at AM test: gap, painted lid seat, gasket left in place, or lid not tight: bare metal, bridge, re-tape.
- Signal silent for AM but audible at FM test: gap length too long for the higher frequency (Table 5): add closely spaced fasteners, narrow the seam, fold foil over the edge.
- Items corrode or grow mould inside: moisture; add dry desiccant (dry salt or kiln-dried sand in a paper bag; unverified) and re-check each season.
- Device damaged in storage: batteries left inside: remove batteries in future.
- Cardboard replaced by metal contact causing shorts: use insulating spacer.

## 13. Maintenance
Quarterly: visual check and log; annually: AM test again; replace foil tape; clean contacts (bare metal) and re-bridge; change spare batteries (stored separately, dry, in a cool place) per chemistry shelf life on the label.

## 14. Resource use
One steel container, ~1 m² of foil per container, a few hours of work, a cheap radio, paper. No electricity, nothing bought if household metal is available. Cost of failure is low (items lost), cost of ignoring is also usually low unless an event occurs.

## 15. Environmental limits
Humidity and condensation inside sealed metal in cold–hot cycles (B04): add desiccant, store indoors, avoid damp basements and cold garages (condensation, and low temperature lowers battery capacity). Salt air corrodes seams quickly. Keep away from heat sources.

## 16. Risks and hazards
Electrical: do not open mains-connected devices; capacitors in power supplies can hold a charge for minutes (specialist). Lightning protection and any fixed wiring are **specialist (licensed electrician) work**. Fire: do not store lithium cells in the closed container (damaged lithium cells can overheat; remove them and store per label guidance). Do not put anything with a failing battery in. Chemical: do not use corroded lead-acid or alkaline batteries inside the container. Information risk: this chapter does not teach anything about producing a pulse and must not be extended that way. Over-claiming: "Faraday cage" products and videos routinely claim without testing; this chapter's claims are unproven.

## 17. Notes on checks; proposed later C03 chapters
Checked: waveform equations reproduce the memo's printed figures (peak, FWHM, rise time, energy density 0.1145 vs 0.114 J/m²); skin depth of copper at 60 Hz matches the textbook 8.5 mm. Not checked: all material constants; the aperture formula (not source-read); steel permeability; any shielding test of a real container (none done); real coupling into devices. Remaining proposed chapters: Ch3 grid structure, restart and microgrids; Ch4 water, sanitation and heating without pumps; Ch5 radio communications without internet; Ch6 medical-device and vulnerable-person continuity; Ch7 salvage and reuse of electronics and cable; Ch8 hand and water-power generation and storage; Ch9 fuel and transport continuity.

## 18. Paper forms
**Spare-equipment inventory**: | Container no. | Item | Batteries removed? | Last working test (date) | Notes |.
**Shield test log**: | Date | Container no. | Station/frequency | Inside radio audible? (Y/N) | Seam bridged? | FM/two-way test (Y/N) | Action |.

## 19. Cross-references
C03 Ch1; C04 (solar storms); A05 (electricity); A07 (measurement); A09 Ch3; B04 (moisture); D04 (wire); D05 (sheet and seams); D08 (signalling); future C03 Ch3, Ch7.

## 20. Sources and verification status
- s1 US Department of Energy, "Physical Characteristics of HEMP Waveform Benchmarks…" memo, 2021-01-11, https://www.energy.gov/sites/prod/files/2021/01/f82/FINAL%20HEMP%20MEMO_1.12.21_508.pdf — read in full via scrape 2026-12-04: E1/E2/E3 equations and constants, benchmark peaks, "not hardening standards", factor-2 margin, assumptions (40° N, 10⁻³ S/m).
- s2 MacArthur, D., "RF Absorption Loss of Shielding Materials", In Compliance Magazine, 2023-10-01, https://incompliancemag.com/rf-absorption-loss-of-shielding-materials/ — read via scrape 2026-12-04: skin depth definition, A=8.69 t/δ. The skin-depth equation image was not rendered in text; the formula used is the standard one and was checked by the 60 Hz copper value.
- Not obtained: any source for conductivity of materials, steel permeability, slot leakage formula, or practical container performance. These remain UNVERIFIED.
- Verification level: Draft; Calculation-checked once by author (waveform values cross-checked against the source); Source-supported for s1 and the absorption formula only. No independent calc re-run, no physical test, no specialist (EMC engineer) review, no print proof.
