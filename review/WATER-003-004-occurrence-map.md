# WATER-003 / WATER-004 occurrence map and independent check

Date: 2026-12-03. Status: source-checked and calculation-checked (see limits). Not specialist-reviewed. Not field-tested. Not a publication approval.
Original manuscripts are unchanged. Line numbers refer to the originals in the starter ZIP (originals/VolNN.md); checksums are in registers/ARCHIVE-INVENTORY.md. For Vol01 the same text sits in manuscripts/C01/v01-c01-water.md (stock-solution paragraph at its line 318).

## Sources consulted 2026-12-03
- EPA, Emergency Disinfection of Drinking Water, page last updated 2026-02-24: https://www.epa.gov/ground-water-and-drinking-water/emergency-disinfection-drinking-water (2 drops per litre of 6% bleach, doubled if cloudy, coloured or very cold; stand 30 min; if no odour repeat the dose and stand another 15 min; use fresh bleach or bleach stored at room temperature under one year; granular calcium hypochlorite stock about 500 mg/L, added at 1 part per 100 parts water; 2% iodine 5 drops per litre, 10 if cloudy, 30 min).
- CDC, How to Disinfect Wells After an Emergency: https://www.cdc.gov/water-emergency/about/how-to-disinfect-wells-after-an-emergency.html (tables sized for more than 100 mg/L; at least 12 h contact; flush; boil until tested; sample 7–10 days after disinfection).
- Alberta Health Services / Health Canada guidance: NOT yet consulted. Regional applicability open.

## WATER-003 occurrences (drinking-water chlorination)
| Occ. | Location | What it says | Result of check |
|---|---|---|---|
| 3a | Vol01.md:662–670 (§1.6.5 table) | 2 drops/L of 5% bleach, 30 min clear and warm; 4 drops/L, 60 min cloudy or below ~5 °C; 1 drop ≈ 0.05 mL | Arithmetic reproduces: 5 mg/L and 10 mg/L. Matches EPA 2 drops/L of 6% (6 mg/L). Cloudy/cold rule is more conservative than EPA (EPA doubles dose, keeps 30 min). Drop volume is an assumption; no calibration method is given. |
| 3b | Vol01.md:671 | Faint chlorine smell after wait; if none, repeat dose, wait 15–30 min | Consistent with EPA (repeat dose, 15 min more). |
| 3c | Vol01.md:674 | Label 8% or more: use about 2/3 of the dose | Exact factor for a 5% base is 5/8 = 0.625; Vol03.md:114 says five-eighths. Internal inconsistency (2/3 vs 5/8). Both err toward a slightly higher dose than needed at 8%, so not a hazard, but must be unified. |
| 3d | Vol01.md:675 | Bleach over a year old: double the dose | Not supported by EPA, which says use fresh bleach or bleach under one year at room temperature. Unknown potency cannot be fixed by a fixed multiplier. Repeats at Vol03.md:116 (marked UNCERTAIN) and Vol10.md:2496 (not marked). See C-W03-2. |
| 3e | Vol01.md:680 | One 3.8 L jug of 5% bleach ≈ 190 g chlorine, treats ~15,000–35,000 L | Recomputed: 190 g exact; 19,000 L at 4 drops/L, 38,000 L at 2 drops/L. Stated range is slightly conservative. Valid only for fresh bleach. |
| 3f | Vol01.md:682 | Pool shock: unstabilised calcium hypochlorite only; 1 kg treats ~100,000 L | At 65% and 5 mg/L: 130,000 L. Conservative. |
| 3g | Vol01.md:684 | Stock: 1 heaped tsp (~7 g) in 1 L = ~0.45% (4,500 mg/L); dose 10 mL stock per 10 L, about 4–5 mg/L | Recomputed: 4,550–4,900 mg/L stock; final dose 4.55–4.90 mg/L at 65–70% strength. The final dose agrees with the EPA 5 mg/L target. See note on audit W03 below. Stock is about 7.5× stronger than EPA's (~500–600 mg/L at 1:100). A measuring slip at the 4,500 mg/L stock is harder to notice and more hazardous to handle. |
| 3h | Vol01.md:686 | Iodine 2%: 5 drops/L, 10 if cloudy or cold, 30 min (60 cold) | Matches EPA for dose and 30 min. |
| 3i | Vol01.md:995–998 | Quick-reference card repeating 3a and well-shock | Repeats 3a; repeats 4a (see below). |
| 3j | Vol01.md:1063–1065 | Summary repeating order of treatment and well shock | Repeats 4a. |
| 3k | Vol03.md:105–125 (§4.2) | Master dilution table for surfaces and wounds; drinking water redirected to Vol 1 | Recomputed 0.05%, 0.1%, 0.5%, 0.025% strengths are correct to within rounding (e.g. 100 mL in 1 L gives about 0.45%, not exactly 0.5%). Wound irrigation strength needs clinical review under MED-002. |
| 3l | Vol10.md:2485–2496 (§8.6) | Disinfectant card repeating drinking-water doses, double-dose rule | Repeats 3a, 3b, 3d. |
| 3m | Vol10.md:926, 2699–2700, 4930, 5672, 6476–6485, 10533 | Cross-reference lines and decision tree repeating 2 drops/L and 4 drops/L; stock recipe repeated at 2700 | Repeats 3a, 3g. Update together with 3a/3g. |
| 3n | Vol10.md:1575 | Pool "liquid chlorine" 10–12% (half the volume) | Arithmetic reasonable; safety statement useful. |

## WATER-004 occurrences (well shock)
| Occ. | Location | What it says | Result of check |
|---|---|---|---|
| 4a | Vol01.md:851 (§1.9.5 step 2) | 1 L of 5% bleach per 1,000 L = 50 mg/L; worked example 2,400 L needs about 2.5 L; up to 200 mg/L for bad contamination [UNCERTAIN] | Arithmetic is right (50 mg/L). It is half the CDC design target of more than 100 mg/L. CDC Table 1a cell (3 m water depth, 10 cm casing) = 48 mL, which recomputes to 102 mg/L at 5%. To reach 100 mg/L: 2 L of 5% per 1,000 L; the worked example would need about 4.8 L, not 2.5 L. |
| 4b | Vol01.md:853–856 | Mix in bucket, circulate, stand 12 h, pump to waste away from water and plants | Consistent with CDC steps and 12 h minimum. Manuscript lacks the post-disinfection sampling advice (7–10 days after flushing) and the boil-until-tested rule (item 7 says boil "until sure"). |
| 4c | Vol01.md:997, 1065; Vol10.md:2720 | Repeats 1 L per 1,000 L | Must change with 4a. |
| 4d | Vol01.md:1051 | Source note: doses follow Health Canada / CDC / WHO guidance, verify against current guidance | Honest hedge; the specific number was not verified until this check. |

## Note on earlier audit finding W03 (review/V01-technical-audit-001.md)
The audit records the nominal manuscript stock dose as about 45 mg/L versus EPA about 5 mg/L, and says "do not use pending correction." Recomputing the current text (3g) gives 4.55–4.90 mg/L, not 45 mg/L. A factor of ten would arise if the dose were read as 1 part stock per 100 parts water against the 4,500 mg/L stock, which is not what the text says. This finding is therefore NOT reproduced by this check. The audit finding is retained unchanged in the record. Reconciliation needed with whoever produced it. Because the dose arithmetic checks out, the real defects are the weaker-stock safety design, unverified granule weight, and the aged-bleach rule, not a tenfold overdose.

## Limits of this check
- Arithmetic done in review/calc/water003_checks.py (26 of 26 assertions pass). Assumes 0.05 mL per drop and nominal strengths; none measured.
- Sources are US federal pages. Alberta and Health Canada guidance remain to be checked.
- No chlorine test kit comparison, no physical test, no specialist review.
