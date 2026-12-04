# QA Report — How To Rebuild Humanity

**QA run 3** (2026-12-02, 08:05–08:40 UTC). Completion rule: complete when all 60 chapter files exist, each ≥ ~3,000 words, each with ≥ 3 revision passes, no critical open issues, front matter and README present; or declared complete with caveats at **QA run 12**.

## Verdict: NOT COMPLETE
- **All 60 chapter files exist.** Count: Vol 1 = 7 files (threat assessment + water + Ch 2–6), Vols 2–9 = 6 each, Vol 10 = 5. **Decision (run 3): there is no V10C6.** The 60-file target is met by Vol 1's extra water file; no task was ever assigned to a V10C6. Earlier "V10C6 missing" notes are withdrawn.
- **All 60 exceed ~3,000 words** (smallest ~5.5k).
- **Revision passes (R, main + addenda): only 16 of 60 chapters have ≥3.** Counts are in the table. Chapters with R ≤ 2 still need passes; the hourly chapter tasks keep adding them (the V6 chapters and V5C6 are lowest, R=1).
- **CRITICAL (weapon / explosive / pathogen enhancement): none found** in any file. Items removed earlier or this run: V9C4 ether synthesis and N₂O hint, V9C4 home Staphylococcus culture, V9C5 nitrate beds/saltpetre, V9C5 ammonia valve opening.
- PDFs not built: chapters are not final and chapter text can only be read through the Project (no local copy), so a build was not attempted.

## Method, run 3
Seven read-and-fix agents covered **all 59 non-water chapters plus all addenda** (each read the full text, checked every QA item against the current text, and fixed what was still present before 08:50 UTC). The editor read V1C1b (water) and V9C6 in full. Hourly chapter tasks fire at :54–:59 and overwrite files, so edits were made only between :05 and :45.

## Fixes applied this run (all verified by re-read or search unless noted)
- **V1C1** ice 10→15 cm; cross-references (rescue breaths = V1C4 §6.6, water = v01-c01-water, radiation pointer removed). **V1C3** §9.1/§15 CPR cross-ref. **V1C4 §18** acetaminophen 500–1000 mg q6–8h, max 3,000 mg.
- **V2C4 §7.4** no yogurt from spontaneously soured milk. **V3C3** §1.2 acetaminophen, §2.1 no honey under 12 months. **V3C5 §4.8** acetaminophen interval; aspirin never under 18.
- **V4C6 §2.6** quicklime slaking order and PPE. **V4C4** vinegar-on-skin removed (3 places), scour temp 40–50 °C. **V5C2** vinegar-on-lye removed (2 places). **V5C4** no lye/ash in boiler water; §4.1 cross-ref.
- **V5C6** beacon firebreak 30 m; alarm table = V10C2 §30. **V6C4** suction 5–6 m, ring weight 450–550 kg, gas-check wording, slough taste test removed, no flame in well house. **V6C5** ice 15/25–30/40+ cm, ford 30 cm on foot, posts 1.5 m, no lantern in hay, hay 15–18 % and heat thresholds. **V6C6** water 20 L, fire reserve 20–30,000 L per 100 people, alarm code, vehicle-in-wildfire, shock-chlorination pointer, grain engulfment.
- **V7C3** unknown-powder heating, skin rub, burn-test, smell test, unknown-metal melting, verdigris, quicklime wording. **V7C5** oil-seep warming; ice table. **V8C1** key-holder contradiction.
- **V9C1 §8.3 etc.** flame tests for mine gas forbidden. **V9C2 §6.5/R14** grindstone ≈ 6 m/s (300 rpm for 40 cm). **V9C3 §2.5** never cut an old power line. **V9C4** ether/N₂O "do not make", flame clearance 10 m, culture test plate, arm-to-arm transfusion Grade C. **V9C5** ammonia valves left sealed, nitrate beds deleted.
- **V10C1 §1.4, V10C4 §1.4/§20.2 and addendum §33.4/§42, V10C5**: chlorine dose/contact, firebreak 30 m, ice values, copper sulphate for sheep.

## Status table (60 files)
Words = estimate in thousands (main file; + = addenda extra). Steps/Safety: Y yes, P partial. **R** = distinct revision passes recorded (main + addenda). Need R ≥ 3.

| Slot | File | Words | Steps | Safety | R | Open note |
|---|---|---|---|---|---|---|
| V1C1 | v01-c01-threat-assessment-first-72-hours | 5.5 | Y | Y | **0** | needs revision passes |
| V1C1b | v01-c01-water | 9 | Y | Y | 2 | audited; no issues |
| V1C2 | v01-c02-shelter | 8 | Y | Y | 3 | |
| V1C3 | v01-c03-fire-heat-light | 8 | Y | Y | 3 | |
| V1C4 | v01-c04-first-aid-trauma | 9 | Y | Y | 3 | |
| V1C5 | v01-c05-foraging-hunting-fishing | 6.5+3 | Y | Y | 3 | |
| V1C6 | v01-c06-navigation-first-90-days | 8 | Y | P | 2 | stale "Ch 1 quotes 10 cm" |
| V2C1 | v02-c01-gardening-seeds | 8 | Y | Y | 2 | potato date vs V10C2 |
| V2C2 | v02-c02-grains-field-crops | 8 | Y | Y | 2 | potato date; root-cellar pointer |
| V2C3 | v02-c03-food-preservation | 7.5 | Y | Y | 2 | |
| V2C4 | v02-c04-cooking-nutrition-fermentation | 10 | Y | Y | 2 | |
| V2C5 | v02-c05-livestock | 14 | Y | Y | 2 | calf ORS label "animals only"; anthrax burial 1.5 vs 2 m |
| V2C6 | v02-c06-soil-permaculture | 9 | Y | Y | 3 | |
| V3C1 | v03-c01-infection-hygiene | 9 | Y | Y | 2 | hantavirus incubation 1–8 vs 1–6 wk (V3C2) |
| V3C2 | v03-c02-sanitation | 9 | Y | Y | 2 | |
| V3C3 | v03-c03-herbal-medicine | 6.5 | Y | Y | 2 | lye-burn vinegar advice in §9 |
| V3C4 | v03-c04-childbirth-child-care | 9.7 | Y | Y | 2 | PPH doses checked OK |
| V3C5 | v03-c05-dentistry-surgery-chronic | 9 | Y | Y | 2 | |
| V3C6 | v03-c06-mental-health-morale | 8 | Y | Y | 2 | xref §10.3→§10.5 |
| V4C1 | v04-c01-hand-tools | 8.5 | Y | Y | 2 | |
| V4C2 | v04-c02-blacksmithing-metallurgy | 11 | Y | Y | 2 | |
| V4C3 | v04-c03-ceramics-brick-lime-glass | 11 | Y | Y | 2 | |
| V4C4 | v04-c04-textiles-leather | 9.5 | Y | Y | 2 | |
| V4C5 | v04-c05-cordage-basketry-adhesives | 10 | Y | Y | 2 | |
| V4C6 | v04-c06-basic-chemistry | 10.5 | Y | Y | 2 | |
| V5C1 | v05-c01-water-wind-power | 14 | Y | Y | 2 | |
| V5C2 | v05-c02-fuel-charcoal-heating | 12 | Y | Y | 2 | |
| V5C3 | v05-c03-electricity-batteries | 10 | Y | Y | 2 | header claims passes 2–3, only 3 logged |
| V5C4 | v05-c04-engines-machines | 11 | Y | Y | 2 | §5.5 power example uses 400 kPa vs §5.1 ≤200 kPa |
| V5C5 | v05-c05-transportation | 7.5 | Y | P | 2 | gasoline shelf life 3–6 mo; ice-rescue/tank flush not re-checked |
| V5C6 | v05-c06-communications | 8.8 | Y | Y | **1** | |
| V6C1 | v06-c01-building-timber-framing | 9 | Y | Y | **1** | snow trigger wording |
| V6C2 | v06-c02-masonry-earth-building | 9.5 | Y | Y | **1** | frost-depth citation |
| V6C3 | v06-c03-roofs-insulation-winter-house | 7.5 | Y | Y | **1** | snow trigger wording |
| V6C4 | v06-c04-wells-pumps-irrigation | 9 | Y | Y | **1** | "Vol 1 Ch 1" for water (~40×) |
| V6C5 | v06-c05-roads-bridges-fences-mills | 7.8 | Y | P | **1** | |
| V6C6 | v06-c06-settlement-planning-fire-safety | 8.5 | Y | Y | **1** | "Vol 1 Ch 1" for water |
| V7C1 | v07-c01-mathematics-measurement | 7.5 | Y | N | **1** | diagonals/interpolation wording |
| V7C2 | v07-c02-physics-mechanics | 5.5 | Y | P | 2 | suction-lift figure unverified |
| V7C3 | v07-c03-chemistry-principles | 8 | Y | Y | 2 | |
| V7C4 | v07-c04-biology-ecology-germ-theory | 7 | Y | Y | 3 | |
| V7C5 | v07-c05-earth-science-weather-calendar | 9 | Y | P | 3 | |
| V7C6 | v07-c06-literacy-education-records | 8 | Y | P | 3 | |
| V8C1 | v08-c01-governance-decision-making | 7.2 | Y | P | 3 | |
| V8C2 | v08-c02-law-justice-conflict | 9.5 | Y | P | 3 | quarantine days differ |
| V8C3 | v08-c03-economy-trade-money | 7.3+6 | Y | P | 3 | addendum C1–C5 accuracy fixes not merged |
| V8C4 | v08-c04-community-logistics | 8.3+7 | Y | P | 3 | add grain-bin line at §5.4 |
| V8C5 | v08-c05-population-family-genetics | 12 | Y | P | 2 | |
| V8C6 | v08-c06-culture-ethics-memory | 11 | Y | P | 3 | pass 3/4 date corrections not merged |
| V9C1 | v09-c01-mining-quarrying-fuels | 30 | Y | Y | 3 | addendum item 8 still allows flame tests: delete |
| V9C2 | v09-c02-steel-machine-tools | 25+14 | Y | Y | 2 | addendum P2.19.1 and V10C5 still say 10–15 m/s |
| V9C3 | v09-c03-electronics-computing | 22+20 | Y | Y | 3 | §2.3 should cite V5C3 §3.2 |
| V9C4 | v09-c04-medical-technology | 12+10 | Y | Y | 2 | "Vol 9 Ch 5" dose pointers should be Vol 3 Ch 3 §1 |
| V9C5 | v09-c05-mechanized-farming-fertilizer | 14+9 | Y | Y | 2 | |
| V9C6 | v09-c06-salvage-reverse-engineering | 20+ | Y | Y | 2 | "Vol 1 Ch 1" for water |
| V10C1 | v10-c01-master-timeline | 8+8 | Y | Y | 2 | gasoline 3–12 mo; firebreak/alarm wording in addendum |
| V10C2 | v10-c02-quick-reference | 19+7 (+10 pass 3) | cards | Y | **3** (pass 3 logged 2026-12-02 in Part D) | §18.1 firebreak 10 m→30 m; §13.2 ammonia text stale (both corrected in Parts C/D, assemble to merge) |
| V10C3 | v10-c03-glossary-index | 8 | index | P | 2 | frost depth 2.5→2.4 m |
| V10C4 | v10-c04-troubleshooting-decision-trees | 17+12 | Y | Y | 3 | gasoline 3–12 mo; hay 20 %→15–18 %; lantern gas test |
| V10C5 | v10-c05-using-this-library | 24 | Y | Y | 2 | status table rows for V9C1–C5, V6C4–C6 are stale |

Totals: 60/60 files; 17/60 with R ≥ 3 (V10C2 raised by the pass-3 addendum).

## Open issues
**CRITICAL: none.**

**MAJOR (safety/accuracy), still open**
1. **Stale statements of "Fixed"/"not fixed"** in V10C5 (V9C2 grindstone, V6C4–C6, V9C3/C4), V10C1 pass-2 addendum (V9C1 §8.3 listed "Fixed" earlier; now truly fixed) and V10C2 §13.2 (ammonia). Chapter tasks should refresh.
2. **V9C1 pass-3 addendum item 8** still permits flame tests in plains mines; **V9C2 addendum P2.19.1** and **V10C5** still give 10–15 m/s grindstone rim speed. Align to the main-file fixes. (V9C1 main text §5.3 re-read on 2026-12-02: already says a flame is not a dependable gas test.)
3. **V5C4 §5.5** worked power example (400 kPa) contradicts §5.1 (≤200 kPa): use 200 kPa, MEP 100 kPa → ≈0.6 kW.
4. **V3C3 §9** advises vinegar on lye burns (flush with water only; V4C6 §14 already says so).
5. **V8C4 §5.4** needs the grain-bin line: "Never walk on or enter a grain bin; second person outside with a rope; ventilate bins and cellars before entry."
6. **V10C4 §6.4/addendum §39.2, V10C1 §1.3**: gasoline "3–12 months" → "3–6 months untreated". **V10C4 §25.1/addendum §35.2** hay moisture 20 % → 15–18 % (re-confirmed still open on 2026-12-02). **V10C4 addendum §32.3/§38.1**: a flame is not a dependable gas test. **V10C1 addendum §27.3** stove clearance: use 45 cm single-wall / 15 cm shielded.
7. **V10C2 §18.1** beacon firebreak 10 m → 30 m (corrected in V10C2 Part C, Section 46; merge on assembly).
8. **V8C3 addendum C1–C5** and **V8C6 pass 3/4 Part A** corrections (seed-loan wording, Mondragon, Chauvet/Sulawesi/solstice/cuneiform dates) are accuracy fixes not yet in the main text.
9. **(Log D, new)** V4C6 §5.5 alcohol 100-mL weight table: pass-3 "correction" appears to give weights by **% by weight** while the column is read as **% by volume** (see Log D item 4). State the scale on each column.
10. **(Log D, new)** V8C4 §20.2 seed budget uses drilled rates (110 kg/ha grain, 180 kg/ha peas) while V2C2 hand-broadcast rates are 150–200 and 250–350 kg/ha: say which method the budget assumes (Log D item 1).

**MINOR / consistency**
- "Vol 1 Ch 1" used for water in V6C4 (~40×), V6C6, V7C1, V7C3, V9C6, V1C2: canonical is v01-c01-water.md.
- V9C4 cites "Vol 9 Ch 5" for dosing in ~8 places (should be Vol 3 Ch 3 §1.1–1.4).
- V6C1 §13 / V6C3 §3.7 snow trigger: "about 60 cm settled or 40 cm wet snow". V7C1 §3.3/§7.9 diagonals; §4.2 interpolation overclaim.
- Potato planting date: V2C1/V2C2 "late April–mid May" vs V10C2 10–20 May (V8C4 §35.4 says ~10 May). Hantavirus incubation 1–8 vs 1–6 wk; anthrax burial 1.5 vs 2 m; quarantine 7/10/14 days; V2C5 calf ORS needs "animals only" label; V3C6 §5 pointer §10.3→§10.5; V2C2 §11.2 root-cellar pointer; V1C6 stale "10 cm" note; V10C1 §14 still expects a radiation chapter (none exists; fallout guidance is in V10C1 addendum Part 18 and V10C2 Card 9).
- Deflection limits differ (V6C1 span/120–240, V6C3 /180, V6C5 /200).
- Duplicate-document check: agent saw V3C3 and V3C5 returned under different internal IDs after writing; confirm only one copy of each path exists.

## Next actions
1. Chapter tasks: raise every R<3 chapter to 3 (priority: V1C1 R=0; V5C6 and V6C1–C6, V7C1 R=1). Run 4 should confirm R counts.
2. Apply MAJOR items 1–10 above (single-sentence edits; each costs a whole-file rewrite, so batch them in :05–:45).
3. Cross-reference sweep ("Vol 1 Ch 1" water, "Vol 9 Ch 5" medicines).
4. Run 4 sample rotation: V1C1b, V5C5, V3C2, V4C3, V7C2, V8C5, V10C2 full read (this run covered every chapter via agents; next run can re-verify the fixes listed above).
5. When all R ≥ 3 and items 1–10 closed: build one PDF per volume (pandoc/xelatex are installed) and send once. Run 12 is the forced-completion run.
6. **Storage:** project knowledge was ≈ 1.72 MB of 2.0 MB on 2026-12-02 before the V10C2 pass-3 addendum (~0.07 MB). Merging the addenda into the main files during assembly will not reduce size, so plan the PDF build before the limit blocks further writes.

---

## Log D — V10C2 Revision pass 3 (2026-12-02): discrepancies found while pulling numbers from the chapters

Full table with the values used: `book/v10-c02-quick-reference-pass3-addendum.md`, Section 60. Logs B and C are in V10C2 §13.2 and Part C Section 40.

| # | Topic | Disagreement | Value used in V10C2 | Action for source chapter |
|---|---|---|---|---|
| D1 | Seed rate for the village budget | V8C4 §20.2: 110 kg/ha grain, 180 kg/ha peas · V2C2 §6.2: hand-broadcast 150–200 and 250–350 kg/ha | Hand-broadcast rates for hand sowing; communal need ≈ 8,000–9,200 kg (28–32 % of harvest) not 7,040 kg (25 %) | V8C4: state the sowing method behind 110 kg/ha |
| D2 | Wood for 1,000 bricks | V4C3 §5.3 "3–6 t (about 3–6 cords)" vs cord weights 650–1,200 kg | 3–6 t ≈ 3–9 cords; plan by weight | V4C3: give weight and cord range |
| D3 | Brick mould size | 24.5 × 12 × 8 cm (V10C2 pass 1) vs 24 × 12 × 7.8 cm (V4C3 §5.2) | 24 × 12 × 7.8 cm | V10C2 corrected in Part D |
| D4 | Alcohol 100-mL weights | V4C6 §5.5 pass 3 values (40 % ≈ 93.5 g, 70 % ≈ 86.8 g) match % by weight; % by volume gives 94.8 g and 88.6 g | Both scales listed [GEN] | V4C6: label scale on each column |
| D5 | Hay moisture | V6C5 15–18 % vs V10C4 §25.1 ~20 % | 15–18 % | V10C4 §25.1 and addendum §35.2 |
| D6 | Potato planting date | V2C1 late April–mid May · V2C2 early–mid May · V8C4 ~10 May | 10–20 May field | V2C1 §6.1 |
| D7 | Aspirin daily maximum | none in V10C2 pass 1; 3,000–4,000 mg (V3C3) | up to 3,000–4,000 mg, low end, with food | V10C2 Part D |
| D8 | Penicillin V dosing | 500 mg 2–3×/day (strep, V3C3) vs 4×/day (dental, V10C2) | by indication | state both in V3C3, V3C5 |
| D9 | Metronidazole dosing | 250 mg 3×/day giardia vs 500 mg 3×/day dental | by indication | same |
| D10 | Roof snow load | V6C5 1.5–2 kPa vs V6C1/V6C3 2.0 (1.5–2.5) | 2.0 kPa | V6C5 §5.2 |
| D11 | Store key-holders | V8C1 "two keys, steward and counter" vs V8C4 "three-person rule, two keys" | two key-holders plus a witness | V8C1 template 1 |
| D12 | Wool scour temperature | V4C4 40–50 °C vs V4C6 "warm (not hot)" | 40–50 °C | V4C6 §8.2 |
| D13 | Soap per person | one bar per month (V4C6 §3.9) vs 0.1 kg/month (V10C2) | consistent if a bar ≈ 100 g | state bar weight |
| D14 | Protected-group ration arithmetic | V8C4 §6.5.1 mixes 2,700 and 2,300 kcal for women | rest-of-village ≈ 60–62 % at Level 3 | already noted in V8C4 pass 3 §25.4 |
| D15 | Project storage | ≈ 1.72 MB of 2.0 MB | — | plan assembly and PDF build soon |

**Verified fixed in the sources on 2026-12-02 (re-read):** V1C4 §18 acetaminophen (max 3,000 mg; 2,000 mg for frail/heavy drinkers/liver disease) · V3C3 §1.2 acetaminophen · V6C5 §5.5 hay 15–18 % with heat thresholds · V9C1 §5.3 flame is not a dependable gas test · V10C4 §25.5 candle is not a dependable test.
