# C06 Ch1 — Asteroid or comet impact: how big, how far, how long until the blast reaches you, and what to do in that time

Additive draft, UTC 2026-12-04. Volume C06 (Asteroid or comet impact). Status: DRAFT. Arithmetic checked by script only (review/calc/C06_impact_calc.py, output review/calc/C06_impact_calc.out.txt). Sources were read as web pages on 2026-12-04 (section 20); none is a primary peer-reviewed paper read in full, and the central formula set was read through a text extraction that was partly garbled. Nothing here has had specialist review or a field test. Anything marked ASSUMED or UNVERIFIED must be treated as such.
Cross-references: A01 shelter, water, cold-refuge chapters (development/core/A01-*, development/A01/); A07 Ch1A (time keeping, development/A07/) for the delay count; A03 (first aid, not yet developed); C01 Ch1 (development/C01/) for the same "time, distance, shielding" logic and for fire/dust sheltering overlap; C05 volcanic, C07 prolonged cooling, C09 flooding and sea-level, C10 ecological/agricultural collapse and C13 compound events (all not yet developed) for what follows a large impact. Those volumes must not be contradicted by this one: this chapter covers the first minutes to days near an impact and the size scale; it does not cover the following years.

## 1. Purpose
Three kinds of event are often called "an impact": (a) a small object that explodes high in the air and breaks windows over a wide area; (b) a larger object that explodes or lands and destroys a region; (c) a very large object whose dust, fire and cooling alter the whole planet's climate for years. A person on the ground needs to know which kind they face, because the right action differs completely. This chapter lets a reader with arithmetic and a clock (1) convert object size and speed into energy; (2) compare it with known events; (3) estimate peak air-blast pressure and the **delay between the flash and the blast wave** at a given distance; (4) use that delay to get away from glass and into protected space; (5) decide, from size class, whether the problem is a local emergency or a long-term one (handed to C07/C10/C13).

## 2. Principles
1. **Energy rises with the cube of size.** E = ½ m v² = (π/12) ρ L³ v² for a sphere of diameter L, density ρ, speed v [S1, Eq. 1]. Ten times the diameter is 1000 times the energy.
2. **Speed counts twice.** Energy is proportional to v². Typical entry speeds are about 11 to 70 km/s; the Chelyabinsk object was about 18.6 km/s [S2].
3. **Small objects burst in the air, large ones reach the ground.** The Chelyabinsk object (about 18 m, about 440 kt TNT equivalent) peaked in brightness at about 23 km altitude and did not form a major crater [S2]. The threshold size for reaching the ground intact depends on strength, density and angle and is **not established here** (Table 2 uses an ASSUMED 300 m only to show crater scale).
4. **Light travels at once; the pressure wave travels at about the speed of sound.** The flash arrives first. The delay between flash and the first blast is slant distance divided by sound speed (about 0.34 km/s near the ground, ASSUMED; sound speed varies with temperature and altitude). That delay is often the only warning, and at 100 km it is about five minutes. At Chelyabinsk people went to the windows to see the flash; the later shock wave shattered windows and most of about 1,500 injured people were hurt by glass [S3, S4 summary].
5. **Peak pressure falls with distance roughly as 1/distance at long range** and scales with energy^(1/3) at equal "scaled distance" (distance ÷ E^(1/3)) [S1, Eqs. 54, 57].
6. **Do not look at the flash and do not stand at a window.** The first is precaution only (eye damage mechanism not sourced here); the second is directly supported by the Chelyabinsk injury pattern [S3].
7. **Probability is not prediction.** Frequency figures (Table 3) are long-run averages with wide uncertainty; they do not say when.

## 3. Prerequisites
Arithmetic with cube roots and powers (Table 1 and Table 4 give lookup values so no calculator is required); a clock or counting method (A07 Ch1A); A01 shelter basics.

## 4. Materials and inputs
| Quantity | Value | Basis |
|---|---|---|
| 1 kt TNT | 4.184×10^12 J | standard definition |
| 1 Mt TNT | 4.184×10^15 J | standard definition |
| Stony asteroid density ρ | 3000 kg/m³ (Chelyabinsk calibration 3300) | ASSUMED; calibration reproduces published mass only to −8% |
| Entry speed v | 20 km/s typical working value | ASSUMED; Chelyabinsk 18.6 km/s measured [S2] |
| Sound speed c | 0.34 km/s | ASSUMED near sea level |
| Blast-pressure fit | p = (p_x r_x /(4 r1))·[1 + 3 (r_x/r1)^1.3]; p_x = 75 kPa, r_x = 290 m, r1 = r/E_kt^(1/3) | Collins et al. 2005 Eq. 54, 57 for a surface burst of 1 kt-scaled [S1]; used here with slant range as a crude airburst stand-in (UNVERIFIED) |
| Crater | D_tc = 1.161 (ρ_i/ρ_t)^½ L^0.78 v^0.44 g^-0.22 (sin θ)^(1/3); final D = 1.25 D_tc (simple) or 1.17 D_tc^1.13 / D_c^0.13 (complex, km, D_c 3.2 km, D_tc above 2.56 km) | [S1] Eqs. 21, 22, 27; ρ_t 2500, θ 45° ASSUMED |
| Ejecta thickness | t = D_tc^4 / (112 r³) | [S1] Eq. 47; valid only beyond the crater rim, UNVERIFIED |
| Thermal fluence | Φ = K E /(2π r²), K = 0.003 | [S1] Eq. 34; ignition fluence for deciduous trees 0.25 MJ/m² at 1 Mt, scaled E_Mt^(1/6) [S1, Eq. 39] |

## 5. Condition tiers
- **Standard** (days to years of warning, e.g. a known object with a published impact corridor): the problem is organisation: evacuate the predicted region, stock for the C07/C10 consequences, use sections 8 to 10 to size the zones. Official warning channels decide corridor and time; this book cannot.
- **Resource-constrained** (no official information, a bright flash or a known object arriving within hours): use section 9 (size from reported energy, delay count, zone check) and section 11 actions.
- **Emergency** (the flash has just happened): section 11, rules 1 to 5, take them in order. Start counting seconds at the flash.
- **Last resort** (no building, no cover): get low and away from glass, trees and loose objects, face away from the flash, protect eyes, ears, head; stay down several minutes after the first blast because further pressure pulses can follow (unverified for this event type, precautionary).
Residual risk in all tiers: glass, collapse, fire, injury from panic and traffic, and, for large events, hazards far beyond this chapter.

## 6. Tools
Clock or watch (or counting aloud, one-thousand-one), pencil, paper, a printed Table 4; for planning, a distance estimate from a map. A stick marked in equal units is enough to cross-check map distances (A07). No instrument is needed. A shake or sound meter is not required and is not described.

## 7. Substitutions
Counting aloud replaces a clock for delays under a minute (roughly accurate to within 10 to 20% when practised; ASSUMED). Reported "kilotons" from official sources can replace the size/speed calculation. Distance from a map or from a known road distance replaces any rangefinder. If the burst height is unknown, use the observer-to-burst-point distance as the slant range (conservative for delay: it is the straight-line distance).

## 8. Method 1: size to energy
Formula: E = (π/12) ρ L³ v². Mass m = (π/6) ρ L³.
Worked example (calibration, script T1): L = 18 m, v = 18.6 km/s, ρ = 3300 → E = 1.743×10^15 J = 417 kt; mass about 10,100 t. Published values for Chelyabinsk are about 440 kt and about 11,000 t [S2] (other sources say about 500 kt, about 20 m [S3]). The calibration is within about 5% in energy and about 8% in mass, which is good for a sphere with an assumed density, but it does **not** validate the formula for other sizes.

Table 1. Energy by diameter, v 20 km/s, ρ 3000 kg/m³ (script T2, ASSUMED inputs):
| L (m) | mass (t) | energy (J) | energy (Mt TNT) |
|---|---|---|---|
| 10 | 1.6×10³ | 3.1×10^14 | 0.075 |
| 20 | 1.3×10⁴ | 2.5×10^15 | 0.60 |
| 50 | 2.0×10^5 | 3.9×10^16 | 9.4 |
| 100 | 1.6×10^6 | 3.1×10^17 | 75 |
| 140 | 4.3×10^6 | 8.6×10^17 | 206 |
| 300 | 4.2×10^7 | 8.5×10^18 | 2,027 |
| 1,000 | 1.6×10^9 | 3.1×10^20 | 75,090 |
| 10,000 | 1.6×10^12 | 3.1×10^23 | 7.5×10^7 |
Check by hand for 50 m: π/12 = 0.2618; 0.2618 × 3000 × 125,000 × 4×10^8 = 3.93×10^16 J; ÷ 4.184×10^15 = 9.4 Mt. Matches.
Note: all of this energy does not go into blast. How much does depends on burst height and breakup; this chapter does not apportion it (UNVERIFIED).

## 9. Method 2: blast pressure, delay and zones
### 9.1 Formulas
Scaled distance r1 = r / E_kt^(1/3), r in metres, E in kilotons. Peak overpressure p = (p_x r_x /(4 r1))·[1 + 3 (r_x/r1)^1.3], p_x = 75,000 Pa, r_x = 290 m. Check: at r1 = 290 m, p = 75 kPa (script assertion).
Delay t = r_slant / 0.34 km/s. Slant range r_slant = sqrt(h² + x²), h burst height, x ground distance.
### 9.2 Worked example (script T7), Chelyabinsk-class, E = 440 kt, burst height h = 23.3 km (peak-brightness altitude [S2])
| Ground distance x (km) | slant r (km) | delay (s) | p (kPa, fit) |
|---|---|---|---|
| 0 | 23.3 | 69 | 2.0 |
| 20 | 30.7 | 90 | 1.5 |
| 40 | 46.3 | 136 | 0.94 |
| 80 | 83.3 | 245 | 0.51 |
| 160 | 161.7 | 476 | 0.26 |
Hand check, x = 40 km: r = sqrt(23.3² + 40²) = sqrt(542.9 + 1600) = 46.29 km; delay = 46.29 / 0.34 = 136 s; E^(1/3) = 7.61; r1 = 46,290/7.61 = 6,085 m; r_x/r1 = 0.0477, ^1.3 = 0.0191; p = 75,000×290/(4×6,085) × 1.057 = 894 × 1.057 = 944 Pa (script 0.94 kPa). Matches.
Interpretation limits: the fit is for a surface burst. A real airburst has different reflection geometry and pressure; the extraction of the airburst equations (Eq. 55–56) was garbled and not used. **Treat pressures as order-of-magnitude, and treat the delays (which depend only on geometry and sound speed) as more reliable.** About 0.9 to 2 kPa near a 440 kt burst at 23 km is consistent in kind with window damage at Chelyabinsk, but no threshold for glass breakage was read from a source this run and none is claimed (UNVERIFIED). Reference lines at 1 and 7 kPa on Figure C06-F01 are for orientation only.
### 9.3 Thermal reach (script T8)
Fluence Φ = 0.003 E /(2π r²). For 440 kt the ignition fluence for deciduous trees (0.25 MJ/m² at 1 Mt, scaled by E^(1/6)) is 0.218 MJ/m², reached at about 2.0 km slant; for 5 Mt, 0.327 MJ/m² at about 5.5 km. At 40 km from the 440 kt burst the fluence is about 550 J/m², roughly 400 times below the ignition value, so fire at that range comes from other causes (broken stoves, wiring). Thermal injury thresholds for skin were **not** read from a source and are not given.
### 9.4 Zones by size class (planning view, ASSUMED energies, Table 2)
Table 2. Crater scale if the object reaches the ground (script T4/T5; ρ_i 3000, ρ_t 2500, 45°, 20 km/s):
| L (m) | D_tc (km) | final crater (km) | ejecta thickness at 50 km / 100 km (m) |
|---|---|---|---|
| 300 | 4.6 | 5.6 | 0.031 / 0.0039 |
| 1,000 | 11.7 | 16.2 | 1.3 / 0.17 |
| 10,000 | 70.6 | 123.4 | 1,770 / 221 |
Ejecta values at 50 km for the 10 km object are not credible near the rim (the formula assumes distance well beyond the crater) and should not be used there. A 10 km object at 100 km is inside the formula's useful range only loosely; treat as indicating "tens to hundreds of metres" of deposit, not exact.
Table 3. Frequency of impacts (long-run averages; sources differ):
| Size | Mean interval | Source |
|---|---|---|
| about 17 m (Chelyabinsk-class) | about once per century | Britannica [S5] |
| 50 to 150 m ("can wipe a city off the map") | as often as every 1,000 years | Planetary Society [S6] |
| about 100 m, "regional devastation" | about once per 1,000 years | Britannica [S5] |
| about 1 km, global catastrophe threshold | about once per 100,000 years | Britannica [S5]; **other sources give about 500,000 years (recalled, UNVERIFIED); conflict logged C-C06-1** |
| 5 to 15 km | about once per 100 million years | Planetary Society [S6] |
Probability of at least one event in N years = 1 − exp(−N/T) (script T3). Example: T = 1,000 y, N = 50 y → 4.9%; T = 100 y, N = 10 y → 9.5%. These are population-level probabilities for the whole planet. The chance that one lands near a given place is far lower and is not computed here.
Calibration events: Tunguska 1908, 2,150 km² of forest flattened, airburst at about 5 to 10 km altitude, energy estimates spanning about 3 to 30 Mt, object about 50 to 60 m (estimates 50 to 80 m), at least three deaths [S7, Wikipedia: secondary].

## 10. Method 3: what size class means for the long term
- Below about 50 m: local and regional blast damage; no lasting climate effect is expected (UNVERIFIED here; stated in general terms by sources).
- 50 to 150 m: regional devastation if it lands or bursts low over a populated area; coastal impacts may produce tsunamis (not computed).
- About 1 km and larger: global consequences; the hazard community defines "global catastrophe" as one killing a quarter or more of the world's population [S5]. Dust, fire and cooling are then the main concern; follow C07 (cooling), C10 (food) and C13 (compound events), and use the A-series volumes for local food, water and shelter.
This chapter does not model tsunami, global dust loading, firestorms, or climate; those need specialist models and are not written here.

## 11. Steps (what to do), in order, with the delay in mind
1. **At the flash (a sudden extremely bright light, or a trail), do not look at it. Move away from windows and exterior glass at once.** Count seconds from the flash.
2. Go to an interior room or corridor, or a basement, lowest floor; sit or lie on the floor away from windows, glass doors, mirrors, tall unfixed furniture and heavy hanging objects. Cover head and neck. Open the mouth slightly (precaution commonly recommended for blast; source not read, UNVERIFIED).
3. Keep counting. Expect a first blast at about distance_in_km × 3 seconds (1 ÷ 0.34 = 2.94 s per km). If the count passes that with nothing, stay down at least several more minutes because delay varies with the burst height and atmosphere.
4. After the blast, stay clear of windows for further pressure waves and for breaking damaged glass; check for injuries (control of bleeding with direct pressure; A03 not yet developed); check gas, electricity and fire hazards; expect broken glass underfoot.
5. If the event is large (bright and prolonged light, strong ground shaking, a rising dust cloud, official alerts), assume a regional emergency: leave only if told, because roads jam and glass and debris are hazards. Listen for official information by battery or hand-crank radio if available.
6. In the following hours, collect water (A01), keep warm (A01 cold refuge), and put the injured and children in the safest interior room. For large events, begin the C07/C10 stock plan (food, water, fuel, seeds) and expect weeks of disruption.
Plain-language caution: a flash followed by a long silence is not proof of safety; the wait for the blast can be minutes.

## 12. Inspection and tests
- Test the delay habit: when you see lightning, count to thunder. Each 3 seconds ≈ 1 km. Practise until counting is steady. This is the same physics (flash and sound speeds) and requires no equipment, and the same 0.34 km/s figure.
- Check your calculations: Table 1 hand check for 50 m (done above); calibration of Chelyabinsk (within about 5% of published energy); blast-formula assertion p(r_x) = p_x (script).
- Home check: walk through each room and mark the places farthest from glass.

## 13. Failure modes
1. Standing at a window to watch (the documented Chelyabinsk injury pattern [S3]).
2. Leaving the shelter too early after the first blast.
3. Treating one-dimensional pressure numbers as exact (they are order-of-magnitude).
4. Using surface-burst pressure at a point far above the ground without noting the difference.
5. Applying the crater formula to objects that burst in the air.
6. Confusing energy (Mt) with mass or size.
7. Counting errors under stress.

## 14. Troubleshooting
| Symptom | Likely cause | Action |
|---|---|---|
| Blast arrives much later than count | burst higher or farther, or c lower at altitude | use observed time and recompute distance = t × 0.34 km/s as a rough value |
| Blast arrives much earlier | closer than assumed | treat as a large event, section 11 step 5 |
| Several flashes | breakup into pieces | expect more than one pressure pulse (UNVERIFIED) |
| No official information | communications down | use size class estimates and plan for regional disruption |

## 15. Maintenance
Update contact and radio plans yearly; keep a printed Table 4; keep the interior safe room free of glass hazards; refresh the count practice each storm season. Replace broken or loose window film or shutters where the household can (not a validated protective measure here, UNVERIFIED).

## 16. Resource use and environmental limits
No consumable beyond paper, pencil and a clock. A shelter room uses existing space and A01 water and food; for large events plan for weeks of stock (C10). Environmental limits: cold, smoke, dust, and debris in the days after an impact are not modelled here.

## 17. Risks and specialist review
Glass, structural collapse, burns, crush injury, panic. Medical care beyond first aid must follow A03 and local clinicians. **Needs specialist review:** blast injury advice, eye protection advice, pressure-to-damage thresholds, airburst pressure scaling for the specific altitude, any reading of official warning.

## 18. Table 4 (print-first lookup): delay and planning distance
| Distance to burst (km) | delay (s) at 0.34 km/s | delay (min) |
|---|---|---|
| 5 | 15 | 0.25 |
| 10 | 29 | 0.5 |
| 20 | 59 | 1.0 |
| 40 | 118 | 2.0 |
| 80 | 235 | 3.9 |
| 160 | 471 | 7.8 |
| 320 | 941 | 15.7 |
(Arithmetic: delay (s) = km × 2.94. Not in the script output; these values were computed by hand from the same formula: 5×2.94 = 14.7 ≈ 15; 10×2.94 = 29.4; 20×2.94 = 58.8; 40×2.94 = 117.6; 80×2.94 = 235; 160×2.94 = 470.6; 320×2.94 = 940.8.)

## 19. Proposed further chapters for C06 (not approved)
Detection and warning (how objects are found, what an official warning means, corridor and uncertainty); coastal impact and tsunami; first-hour medical care after blast (specialist text only); shelter for impact dust and fire; ejecta fall, "impact winter" and agricultural consequences (with C07/C10); water and food in the first year; fire in forests and cities; communities and evacuation logistics; deflection concepts (reference only, no hardware design); recovery and rebuilding. Estimated eight to ten chapters total.

## 20. Sources and verification status
[S1] Collins, Melosh and Marcus 2005, "Earth Impact Effects Program", Meteoritics & Planetary Science 40(6):817 (PDF at impact.ese.ic.ac.uk/ImpactEarth/ImpactEffects/effects.pdf). Read via a fetch tool that returned a summarising extraction on 2026-12-04; first 100,000 of 126,248 characters; some symbols garbled. Equations used: 1, 21, 22, 27, 34, 39, 47, 54, 57. Airburst equations 55–56 not used. Not read as a primary PDF by a person.
[S2] NASA/JPL CNEOS, "Additional Details on the Large Fireball Event over Russia on Feb. 15, 2013" (cneos.jpl.nasa.gov/news/fireball_130301.html), read 2026-12-04: about 440 kt, about 18.6 km/s, about 18 m, about 11,000 t, peak brightness 23.3 km; page notes estimates are approximate.
[S3] The Planetary Society, "What was the Chelyabinsk meteor event?" (planetary.org), read 2026-12-04: about 20 m, about 19 km/s, about 500 kt, burst about 30 km, about 1,500 injured, 7,200 buildings in six cities damaged; windows shattered by the later shock wave, injured by glass, many hurt by going to windows. Differences from [S2] (energy 440 vs 500 kt; altitude 23.3 vs about 30 km) are source-level estimate differences; logged C-C06-2.
[S4] same page as [S3] on injury cause (summary, not exact counts).
[S5] Britannica, "Earth impact hazard: Frequency of impacts" (britannica.com), read 2026-12-04 through fetch summary.
[S6] The Planetary Society, "When to worry about an asteroid impact" (planetary.org), read 2026-12-04 through fetch summary.
[S7] Wikipedia, "Tunguska event", read 2026-12-04 (secondary; first 100,000 of 158,399 characters).
Verification level: arithmetic reproduced by script and by hand for Table 1 (50 m), Table 4, section 9.2 (40 km row), Chelyabinsk calibration. Physics formulas: source-level, not independently derived. Not verified: pressure-damage thresholds, thermal injury, eye and ear precautions, airburst pressure, tsunami, climate, any event frequency beyond the sources' own rough figures. No field test, specialist review or print proof.

## 21. Illustration
Figure C06-F01 (development/illustrations/C06/C06-F01-overpressure-vs-slant-range.svg): peak overpressure versus slant range for 10 kt, 440 kt and 5 Mt, log-log axes 2 to 1,000 km and 0.03 to 100 kPa, reference lines at 1 and 7 kPa. Drawn once, rendered once in Chromium; the 1 kPa label crosses the 5 Mt curve (minor; not fixed). Print proof not done.

## 22. Standard coverage check (20 elements)
Purpose §1; principles §2; prerequisites §3; materials §4; tools §6 (no tool making needed beyond a stick scale and a clock); substitutions §7; steps §11; drawings §21; measurements §8–9, §12; formulas and worked examples §8–9; inspection and tests §12; failure modes §13; troubleshooting §14; maintenance §15; resource use §16; environmental limits §16; risks §17; cross-references header; sources and verification §20. Condition tiers §5.
