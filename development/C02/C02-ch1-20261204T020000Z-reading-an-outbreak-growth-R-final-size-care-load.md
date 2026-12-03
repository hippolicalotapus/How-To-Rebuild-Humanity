# C02 Ch1 — Reading an outbreak with paper and pencil: growth, doubling time, R, final size and care load

Additive draft, UTC 2026-12-04. Volume C02 (Pandemic and biological catastrophe). Status: DRAFT, first increment. Arithmetic run by script (review/calc/C02_outbreak_calc.py, output review/calc/C02_outbreak_calc.out.txt). The model is generic and names no pathogen; every disease-specific input is ASSUMED. Scope limit (run rules): this volume covers protection, detection, care and recovery only. It contains no pathogen handling, culture, enhancement or weapon information, and none will be added.
Cross-references: A01 water, sanitation and cold-refuge chapters (development/A01/); A03 rehydration field chapter and original Vol03 (infection, wound care, sanitation, mental health; development/A03/); A07 original Vol07 Ch4 (biology and germ theory, not yet developed here); A08 community governance, logistics and kinship chapter (development/A08/); B-series volumes for climate-specific shelter and fuel. C13 (compound events) and C12 (collapse of government/economy) will cross-refer here; not yet written.

## 1. Purpose
When an infectious disease reaches a settlement with no clinic, no laboratory and no news service, three questions decide what the community should do this week: (1) How fast is it growing? (2) How many people will it reach if nothing changes, and how many at once? (3) How much must our actions cut transmission, and how many carers and sickbeds do we need? This chapter answers them with a daily tally, a pencil, a table and a few multiplications. It does not diagnose any disease and does not replace a clinician. It is the quantitative base on which later C02 chapters (isolation layout, hand and surface hygiene, respiratory protection, care of the sick, burial and body handling, food and water continuity, recovery) will stand.

## 2. Principles
1. An outbreak grows by multiplication, so it feels slow and then sudden. Constant doubling time means each new doubling adds as many cases as all earlier ones combined.
2. The key number is R, the average number of people each infected person infects. R above 1 grows; below 1 dies out. R is not a property of the germ alone: it falls when people separate, wash, ventilate, or are already immune.
3. Growth rate r (per day) is observable from a case log. R is not observable directly, but can be estimated from r if you know roughly how long people are non-infectious-but-infected and infectious (section 7.2). The estimate is only as good as those assumed durations.
4. Growth stops when fewer susceptible people remain. The portion of a population that eventually gets infected in an uncontrolled outbreak (the final size) is large even at modest R (Table 3).
5. The fraction that must be protected or separated to push R below 1 is 1 − 1/R (section 7.4). Isolation of the sick and reduction of contact count toward this the same way.
6. In a small isolated community a single introduction does not always start an epidemic (Table 3, last column), but when it does, it moves fast and the peak is concentrated (Table 4). Planning for the peak, not the average week, is what decides whether carers are overwhelmed.
7. Every number in this chapter is a planning tool, not a prediction. Re-estimate weekly from your own log.

## 3. Prerequisites
Counting, multiplication, division, a table of natural logarithms or the lookup Table 1 (no logarithm needed if you use the table), a written daily log (form in section 5.1). A01 for water and sanitation (outbreaks of gut illness are not modelled here and need A03/A01 water measures first). No electricity or software required.

## 4. Inputs, assumptions and conditions
Worked-example inputs (ASSUMED unless stated):
| Quantity | Value | Basis |
|---|---|---|
| Community size N | 300 people (also 1,000 in Table 4) | example |
| Mean latent period (infected, not yet infectious) | 3 days | ASSUMED, generic; disease-specific values unknown here |
| Mean infectious period | 4 days | ASSUMED, generic |
| Mean generation interval Tg | 7 days (= 3 + 4) | derived from the two above |
| Starting infection | 1 case, everyone else susceptible | simplification |
| Fraction of the sick needing bed care | 20% | ASSUMED, UNVERIFIED; depends on the disease |
| Bed-care duration | 7 days | ASSUMED, UNVERIFIED |
| Nursing time | 3 hours per bed-care patient per day | ASSUMED, UNVERIFIED |
Model: well-mixed community, equal susceptibility, no births, deaths or movement, exponentially distributed latent and infectious periods (the SEIR form). Real settlements have households and clusters, so real epidemics start slower and are patchier; the table values are a first estimate.

Condition tiers:
- **Standard**: a written log, weekly estimate of r and R, use of Tables 1–4, written plan for carers and bed spaces ahead of the peak, separate rooms or buildings for the sick, and written roles (A08).
- **Resource-constrained**: a tally on a wall or board with one mark per new case per day; estimate doubling time by eye from the tally (section 7.1); use Table 2 columns.
- **Emergency**: a case is already in the community. Start the log today, separate the sick from the well at once (size of the spare space is the limit, not the model), start water, soap and carer rosters, and estimate R after the first week.
- **Last resort**: no records and no one able to count carefully. Use rules of thumb only: assume R is above 1.5, expect most people to be infected in an unprotected group (Table 3), expect the peak 3 to 12 weeks after the first case for a community of a few hundred to a thousand (Table 4: days 23 to 87), and put all effort into separating the sick and caring for them. If another settlement is healthy and reachable, consider separating a small healthy group in advance (section 9).

## 5. Tools and how to make them
**5.1 Daily log (paper form)** — Draw a table on a bound page or a board: columns Day number | New cases today | Cumulative cases | New recoveries | New deaths | In bed care | Carers sick | Notes. One person is responsible for the log; two people copy it weekly onto a second page kept in a different building. Define a "case" in writing in one sentence agreed by the community (for example "fever with new cough or new vomiting or diarrhoea, whichever the clinician or elder agrees") and do not change the definition without marking the date on the log. A changing definition makes growth look faster or slower than it is.
**5.2 Tally board** — a flat board or wall with a grid, x-axis days and y-axis counts; one stone, bead or charcoal mark per case in its square. Fixed axes with units (days, cases per day). A log-scale board (squares labelled 1, 2, 4, 8, 16, 32, 64, 128) shows constant doubling as a straight line.
**5.3 Marked doubling strip** — a strip of bark, card or wood with the numbers 1, 2, 4, 8, 16, 32, 64, 128 marked. Place the first on the cumulative-case count at one date and read the date at which the count reaches double.
**5.4 Thermometer and clock** — no instrument is made here. Body temperature is not used in the model. A working, calibrated thermometer is a medical tool (A03, A07); where none exists, record "feels hot" and "chills" as notes only, not as the case definition.
**5.5 Bed-space layout** — a floor plan on paper marking numbered beds, 2 m spacing as a planning target (UNVERIFIED as a protective distance), a clean entry and an exit for carers, handwashing point, water, waste and cloth-washing area. Detailed layout and ventilation belong to a later C02 chapter.

## 6. Substitution rule
No step ends at "buy or obtain a device". If no paper form exists, scratch the log on slate, bark or a wall. If no scale exists, tally. If no log tables or calculator exist, Table 1 and Table 2 give doubling-time to R values directly. If there is no soap, use the A01 substitute (ash lye and fat, only as described in A01/A03; not re-derived here), and if even that is absent, plain running water and rubbing still help but are less effective (UNVERIFIED; not quantified here).

## 7. Calculations with worked examples

**7.1 Growth rate and doubling time**
Formulas: r = ln(2) / Td; Td = ln(2) / r; ln(2) = 0.6931. Also r = ln(C2/C1) / (t2 − t1) from two cumulative counts C1 and C2 at days t1 and t2 while the outbreak is still growing exponentially.
Worked example: cumulative cases 12 on day 10 and 24 on day 17. r = ln(24/12) / 7 = 0.6931 / 7 = 0.0990 per day. Td = 7 days.
Table 1: Td, r and daily growth (daily growth = e^r − 1):
| Doubling time Td (d) | r (per day) | Daily growth |
|---|---|---|
| 2 | 0.3466 | 41.4% |
| 3 | 0.2310 | 26.0% |
| 4 | 0.1733 | 18.9% |
| 5 | 0.1386 | 14.9% |
| 7 | 0.0990 | 10.4% |
| 10 | 0.0693 | 7.2% |
| 14 | 0.0495 | 5.1% |
Cases from one case with Td = 5 d after 30 days, ignoring depletion: 2^(30/5) = 64.

**7.2 Estimating R from r**
Two bounds, both computed from your assumed periods:
- Upper bound (all generations exactly the mean Tg): R = e^(r × Tg).
- Two-stage model (latent then infectious, each exponentially distributed with means Tlat and Tinf): R = (1 + r × Tlat)(1 + r × Tinf). This is the form implied by the SEIR model and was checked against a numerical simulation of that model (section 11).
Use the two-stage value as the central estimate and the upper bound as the worst case. A reference on how the shape of the generation-interval distribution changes this relation: Wallinga J, Lipsitch M. Proc R Soc B 2007;274(1609):599-604, doi:10.1098/rspb.2006.3754 (abstract read 2026-12-04; formulas in this chapter derived and tested by the script, not copied from the full text).
Worked example: r = 0.0990 (Td = 7 d), Tlat = 3, Tinf = 4. R = (1 + 0.0990 × 3)(1 + 0.0990 × 4) = 1.297 × 1.396 = 1.81. Upper bound: e^(0.0990 × 7) = e^0.693 = 2.00.
Table 2 (Tlat 3 d, Tinf 4 d, ASSUMED):
| Td (d) | r | R two-stage | R upper bound |
|---|---|---|---|
| 3 | 0.231 | 3.26 | 5.04 |
| 5 | 0.1386 | 2.20 | 2.64 |
| 7 | 0.0990 | 1.81 | 2.00 |
| 10 | 0.0693 | 1.54 | 1.62 |
| 14 | 0.0495 | 1.38 | 1.41 |
| 21 | 0.0330 | 1.24 | 1.26 |
Limitation: if the true latent or infectious periods are different from the assumed 3 and 4 days, R changes; always re-do the calculation with periods obtained from a clinician or reference for the actual disease.

**7.3 Final size**
Formula: z = 1 − e^(−R × z), where z is the fraction ever infected in an uncontrolled outbreak in a well-mixed, fully susceptible population. Solve by repeated substitution, starting from z = 1.
Worked example, R = 2: z1 = 1 − e^(−2) = 0.8647; z2 = 1 − e^(−2×0.8647) = 0.8226; z3 = 0.8070; z4 = 0.8009; z5 = 0.7985; z6 = 0.7975; continuing converges to 0.797 (79.7%).
See Table 3 for other R.

**7.4 Threshold and required reduction**
Formula: the fraction of effective contacts that must be removed (by separation, isolation of the sick, or immunity) is c > 1 − 1/R; equivalently R × (1 − c) < 1.
Worked example: R = 2.5 requires c > 1 − 0.4 = 0.60 (60%). If only 40% is achieved, effective R = 2.5 × 0.6 = 1.50 and the outbreak still grows.
Table 3:
| R | Threshold 1 − 1/R | Final size z (uncontrolled) | Chance one introduction fizzles out (Poisson branching, section 7.5) |
|---|---|---|---|
| 1.2 | 16.7% | 31.4% | 68.6% |
| 1.5 | 33.3% | 58.3% | 41.7% |
| 2.0 | 50.0% | 79.7% | 20.3% |
| 2.5 | 60.0% | 89.3% | 10.7% |
| 3.0 | 66.7% | 94.0% | 6.0% |
| 4.0 | 75.0% | 98.0% | 2.0% |
| 6.0 | 83.3% | 99.7% | 0.3% |
The threshold formula 1 − 1/R is the standard herd-immunity threshold of simple models (confirmed in search excerpts of a 2023 PMC paper by Carlsson and a Berkeley preprint by Montalbán, 2026-12-04; full texts not read). Real communities are not uniformly mixed; some people meet far more than others, and the real threshold can be lower or higher than this simple value.

**7.5 Chance an introduction fizzles out**
Formula (Poisson offspring branching process): q is the smallest root of q = e^(R(q − 1)). Solve by iteration from q = 0. For R = 2, q = 0.203, so about 20% of single introductions end without a sustained epidemic. Real infections are more variable between individuals (a few people infect many), which raises q; so Table 3's last column is an optimistic bound for "fizzles". Do not rely on luck: treat every introduction as a likely epidemic.

**7.6 Peak size and timing in a small community**
Computed by numerical integration (SEIR, step 0.01 d, script), 1 case on day 0, Tlat 3 d, Tinf 4 d:
Table 4:
| N | R | Ever infected | Peak infectious (people) | Peak as % of N | Peak exposed + infectious | Day of peak |
|---|---|---|---|---|---|---|
| 300 | 1.5 | 58.7% | 11.2 | 3.7% | 19.6 | 67 |
| 300 | 2 | 79.8% | 26.4 | 8.8% | 46.6 | 45 |
| 300 | 3 | 94.1% | 50.6 | 16.9% | 90.7 | 29 |
| 300 | 4 | 98.0% | 66.9 | 22.3% | 121.5 | 23 |
| 1000 | 1.5 | 58.4% | 36.4 | 3.6% | 63.8 | 87 |
| 1000 | 2 | 79.7% | 87.4 | 8.7% | 154.2 | 55 |
| 1000 | 3 | 94.1% | 168.3 | 16.8% | 301.4 | 35 |
| 1000 | 4 | 98.0% | 222.7 | 22.3% | 404.5 | 27 |
Note the final attack rates match the closed-form z in Table 3 to within 0.4 percentage points (largest gap at R = 1.5, N = 300: 58.7% vs 58.3%; differences come from the single starting case and finite population). Day of peak scales with log of N; peak percent hardly depends on N. Figure C02-F01 plots infectious people against day for N = 300.

**7.7 Care load (worked example, all care inputs ASSUMED)**
Formulas: total ill = N × z; bed-care patients = total ill × f; bed-care person-days = bed-care patients × duration; nurse-hours = person-days × hours per patient-day; peak beds ≈ peak infectious × f (assumes bed care coincides with the infectious period, a simplification).
Worked example: N = 300, R = 2.5, z = 0.893 → total ill = 268; f = 0.20 → 53.6 (about 54) bed-care patients; × 7 days = 375 bed-days; × 3 h = 1,125 nurse-hours. Peak beds at R = 2: 26.4 × 0.20 = 5.3 (about 5 or 6); at R = 3: 50.6 × 0.20 = 10.1 (about 10). A rota must also cover carers falling ill: if carers share the community's attack rate, at R = 2.5 almost nine in ten will be ill at some point, so train extra carers, keep carers who have recovered on the rota (whether recovery gives protection is disease-specific and is UNVERIFIED here), and plan for carers being out.

## 8. Procedure (community use)
1. Day 0: start the log (5.1) and the case definition. Name one log-keeper and one deputy.
2. Each day, count new cases against the definition. Copy cumulative counts to the tally board.
3. After 7 days with at least 10 cases, estimate Td from the log (7.1), then R (7.2). Use the central value for planning and the upper bound as the worst case.
4. Compute the required reduction c (7.4). If c is high (over 60%), assume separation of the sick and of carers from the well, plus household contact reduction, will not alone suffice; add protective measures from later C02 chapters.
5. Compute peak beds and nurse-hours (7.7) for planning. Reserve bed space and carers a week ahead of the projected peak (Table 4 gives day of peak from a first case; use your own r to update).
6. Each week repeat 3–5 with updated numbers. Compare the new Td with the last: lengthening Td means measures are working; shortening Td means they are not.
7. Write the weekly numbers on the second copy of the log in a different building.

## 9. Variants and condition notes
- **Standard**: weekly estimates, written roles, assigned bed spaces, rota.
- **Resource-constrained**: use Table 2 directly; accept ±50% error.
- **Emergency (first case in community)**: separate the first case and household immediately; this is the single largest lever when the outbreak is small. Count contacts of each new case (those who shared a room or close contact for a long time with the case) and keep them together and apart from the rest for the monitoring period set by clinical advice for the disease (not set here).
- **Last resort**: If no other measure is possible, a small healthy group moving away from the settlement can avoid exposure only if truly separated (no contact, own water, own food); this carries its own survival risks (A01, A06) and is not evaluated here.

## 10. Drawings
Figure C02-F01 (development/illustrations/C02/C02-F01-epidemic-curves-community-300.svg): monochrome line plot, fixed axes 0–140 days and 0–70 people, three line styles (solid, dashed, dotted) for R = 1.5, 2, 3. Drawn from the same script. Not yet rendered at print size, not grayscale-proofed. Still to draw: tally board, doubling strip, bed-space plan (5.5).

## 11. Inspection, tests and verification
- Script re-runs: Table 1, Table 2, Table 3 and Table 4 all from review/calc/C02_outbreak_calc.py (output file saved).
- Formula test: the two-stage R–r relation was compared against the simulated exponential growth rate. R = 1.5, 2, 3: formula r = 0.06433, 0.11870, 0.21007; simulation 0.06433, 0.11871, 0.21009 (agreement to 1e-4 or better).
- Hand check: iteration for z at R = 2 reproduced by hand in 7.3 and by script.
- Not done: independent re-run by a second person; comparison with any real outbreak data; test of the log form with a real group; paper-only walkthrough; specialist (epidemiologist/clinician) review.

## 12. Failure modes
- Log definition changes mid-outbreak (growth appears to jump or stall).
- Under-counting because the sick hide symptoms or are not seen (Td looks longer than it is).
- Counting after a surge when carers are sick: the log stops exactly when needed. Assign a deputy and a back-up.
- Using doubling time late, after depletion: Td lengthens even with no control; Table 4 shows the curve bending before the peak.
- Treating Table 3 and 4 as forecasts. They assume uniform mixing and a fully susceptible community.
- Using R from a different disease or place: do not.

## 13. Troubleshooting
| Symptom | Likely cause | Action |
|---|---|---|
| Td jumps around day to day | Too few cases | Use cumulative counts over 7 days; wait for at least 10 cases |
| Td lengthening, but cases still rising | Measures working or susceptibles running out | Compare with Table 4 curve shape; keep measures |
| Peak earlier than Table 4 | R higher or more than one introduction | Re-estimate with later data |
| Few cases then sudden surge | Clustered introduction, household spread | Look for a shared gathering or shared water/food |
| Log disagrees with the tally board | Copy error | Compare daily; the log is master |

## 14. Maintenance
Rotate the log-keeper weekly during the peak. Rewrite the board when the grid is worn. Re-check Tables with each new estimate of the latent and infectious periods. Keep the log after the outbreak ends (recovery planning, later outbreaks, comparison).

## 15. Resource use
Paper or board, charcoal or chalk, a clock or day count, and one trained log-keeper plus a deputy. About 15 minutes per day for the log, one hour per week for estimates. Nursing time is the dominant resource (7.7: 1,125 nurse-hours for the worked example, about 140 eight-hour shifts).

## 16. Environmental limits
The model is not climate-specific, but survival of infectious agents, crowding in winter housing, and water availability change R by season; the B-series volumes give climate-specific shelter and water. In severe cold or heat the bed space itself may become the hazard (A01, B06, B08). Daylight limits log-keeping; provide light (A01).

## 17. Risks and cautions
- All estimates are for planning and are not medical advice. A person with severe illness needs a clinician if one is reachable. Do not withhold care because the model says "average".
- Isolation of the sick can cut off food, water and comfort; plan supply and company for isolated people (A08).
- Keeping records must not become a reason to expose carers to more danger; protect carers first.
- Counting deaths or contacts involves private information; keep the log with the elders or the named coordinator and do not share it beyond the community.
- Specialist review required before use: epidemiologist (R–r relation, final size, assumptions), clinician (case definition, bed-care fraction and duration, monitoring period), ethicist or community leaders (isolation rules).

## 18. Cross-references
A01 water, sanitation and shelter; A03 rehydration and infection chapters; A07 Vol07 Ch4 (germ theory, to be developed); A08 governance, roles, logistics; B-series climate volumes; C12 (government collapse, not yet written); C13 (compound events, not yet written).

## 19. Planned later C02 chapters (proposal, not approved)
Ch2 hand hygiene, surface cleaning and water-borne spread; Ch3 respiratory protection and ventilation; Ch4 isolation rooms, cohorting and carer protection; Ch5 care of the sick, nutrition and rehydration (with A03); Ch6 handling the dead safely and with dignity; Ch7 food, water and fuel supply during staff shortage; Ch8 quarantine of arrivals and travel; Ch9 mental health and community order; Ch10 recovery and rebuilding the workforce. Planned list is a proposal only.

## 20. Sources and verification status
S1. Wallinga J, Lipsitch M. How generation intervals shape the relationship between growth rates and reproductive numbers. Proc R Soc B 2007;274:599-604, doi:10.1098/rspb.2006.3754. Abstract read via Europe PMC 2026-12-04; full text not read. Verification level: abstract-confirmed for the principle (shape of the generation interval changes the R–r relation; equal-intervals gives an upper bound). Formulas used here were derived and then tested against simulation by the script.
S2. Final size and herd-immunity threshold: standard SIR results (Kermack and McKendrick, 1927; not re-read). Threshold 1 − 1/R seen in search excerpts of Carlsson M, PMC9931097 (2023) and Montalbán A et al., Berkeley preprint on heterogeneous SEIR (read 2026-12-04, excerpts only). Final-size equation checked against numerical simulation in the script (agreement within 0.4 percentage points).
Status summary: arithmetic and simulation checked by script (one author, one run); constants (3 d, 4 d, 20%, 7 d, 3 h) ASSUMED and UNVERIFIED; no field test; no specialist review; no print proof; one figure drawn, three still to draw.
