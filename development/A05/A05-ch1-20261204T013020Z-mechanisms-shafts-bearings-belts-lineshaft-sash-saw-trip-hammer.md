# A05 Chapter 1E — Mechanisms: shafts, bearings, belts and the lineshaft, the sash saw and the trip hammer

Status: DRAFT, calculation-checked by the author only (review/calc/A05_mechanisms_calc.py; output saved in review/calc/A05_mechanisms_calc.out.txt; 31 checks, 0 fail; figures by review/calc/A05_mechanisms_make_figures.py). Develops Vol05 Ch1 Section 5 (materials, shafts and bearings; 5.3 to 5.5), Section 8.1 to 8.3 (lineshaft and belts, sash saw, trip hammer) and the lock-out routine of Section 12. The original text is unchanged in the archive. Belt strength, density, friction and joint figures are Source-supported at excerpt level only (one secondary machine-design text, read 2026-12-04). Everything else is assumed or calculated. **Not specialist-reviewed. No shaft, bearing, belt, saw or hammer was built, loaded or measured. Machinery injures and kills: Section 16 applies to every step.**

## 1. Purpose
The original gives a bending rule and a twist rule for shafts, a bearing-pressure limit, a short lineshaft recipe, and outlines for a sash saw and a trip hammer. It does not say how much stress those rules leave in the steel, what the bearings cost in power, how much a belt can carry at the belt speeds the example really gives, how long a trip hammer has to fall before the next cam arrives, or what to do when no steel shaft, no leather or no bronze can be had. This chapter supplies those numbers and the substitution paths, so that the power from a wheel or windmill (A05 Ch1A to 1D) can be carried to a saw, a hammer, a grindstone or a pump without guesswork.

It also finds five places where the original's own numbers do not quite agree with one another (Section 17). None makes the original unsafe; two (belt speed and hammer timing) change what you should build.

## 2. Principles
- **Power is force times speed.** A shaft carries torque T (N m) at angular speed ω (rad/s): P = T ω. A belt carries the difference of its two tensions at belt speed v: P = (T1 − T2) v. Slow shafts and slow belts mean large forces for the same power. That is why a wheel shaft at 9 rpm needs a shaft 75 mm thick and a belt run straight off it needs to be wide.
- **A shaft fails two ways.** It bends under the weight it carries and it twists under the load it drives. A rotating shaft is bent first one way, then the other, once per turn, so a crack grows. The original's rules are for steel and are conservative; Section 6 shows by how much.
- **A bearing is a sliding contact.** It must carry the load at a low pressure, stay lubricated, and give up its heat. Its friction takes a share of the power that rises with journal diameter (Section 7).
- **A belt grips by friction and by wrap.** The ratio of the two tensions is e^(μθ) at the point of slipping (μ friction coefficient, θ wrap angle in radians). More wrap, more friction, more tension, more speed each give more power. Wet, greasy, iced or loose belts slip first.
- **A reciprocating machine is limited by timing as well as power.** A saw frame and a hammer helve both need time to return. Section 11 shows the trip hammer in the original sits close to its limit.
- **Everything here ends in a lock-out.** Before any hand goes near a moving part, the power is cut off at the source (Section 16).

## 3. Prerequisites
A05 Ch1A (P = ρ g Q H, the 760 W example wheel at 8.8 rpm, 830 N m shaft torque) and Ch1B (gear train, millstone). A04 for steel, forging, cast bronze and files. Vol 4 Ch 4 for leather and rawhide. A07 for string lines, levels and layout. The ability to read a ruler to 1 mm, to bore a hole with an auger, to cut and fit a mortise, and to run a string line across a room. At least two people for every build step; never work on a machine alone.

## 4. Materials and conditions of use
| Condition | What it means here | What you use |
|---|---|---|
| **Standard** | A sound steel shaft is on hand (salvaged axle, drive shaft, round bar), with bronze bushings or ball/roller bearings, leather belts and cast-iron pulleys | Sections 6 to 11 as written |
| **Resource-constrained** | No bronze or bearing; steel only in short lengths; timber, rawhide, tallow, rope | Wooden shaft and axle (Section 6.4), end-grain hardwood or stone bearings (Section 7.3), wooden pulleys and rope or canvas drives (Section 8.6) |
| **Emergency** | Power is needed within days (a pump, a grindstone) and nothing can be made right | One short direct drive: wheel or crank straight to the load, a single belt, no lineshaft (Section 12). Run slowly, watch the temperature, accept a short life |
| **Last resort** | No machine can be built or kept safe | Hand and foot power: a treadle (a person can give very roughly 75–100 W for hours; assumed, not measured here), a hand crank, a sweep. Do not improvise a fast drive from a damaged shaft |
| Cold | −30 °C, tallow stiff, belts and leather hard | Section 16 |
| Dust or wet | Mill floor, splash zone | Seal and shield bearings; guards (Section 16) |

Timber for gudgeon blocks, cams and wooden gears: green ash, birch, or the hardwoods listed in the original Section 5.1 (tamarack for parts that stay wet); aspen and Manitoba maple are too soft. Leather: vegetable (bark) tanned, thick, from the back of the hide, not chrome-tanned, unless that is all that exists. Rawhide for lacing; neatsfoot oil or tallow and rendered oil for dressing.

## 5. Tools and how to make them
- **Hand auger and pod auger** for bearing blocks and cam bores. Forge the bit from a bar and temper it as in A04; a bent-handled auger from a salvaged brace works as well.
- **Bluing for fitting.** Rub soot and fat, or red ochre and fat, on the shaft journal; turn it in the bearing and take it out; bright spots show high points. Scrape or pare those, and repeat until the bearing shows contact over most of its length. This is how a bearing is bedded without a reamer.
- **String line and level.** A taut string between the two ends of the lineshaft position, checked with a plumb bob and a water level (a clear tube of water) from A07, aligns bearing blocks to about 1 mm in 1 m. The alignment tolerance is assumed, not sourced.
- **Dividers and a scribe** (a bent nail on a stick) to mark pulley rims and cam positions.
- **Spirit-free balance stand:** two straight level knives or rails, supported on blocks; a pulley or flywheel on its shaft rolled on them stops with the heavy spot at the bottom. Add or remove weight at the top until it stops anywhere.
- **Pulley mould, rim former and spoke jig** for laminated wooden pulleys (Section 8.6): a flat bench, pegs set on the pulley radius, and clamps or wedges.
- **Drawknife, froe, adze, saw, file, hammer, tongs, forge, anvil.** Described in A04. This chapter assumes them.
- **A scale:** a lever balance with a known mass (water in a bucket: 1 L is 1 kg) to check belt tension (Section 8.5).

## 6. Shafts
### 6.1 The original rules, checked
Original (Vol05 Ch1 Section 5.4), for mild-steel round shafts:
- Bending: d (mm) ≈ 10 × ∛(W × L), W total load in kg, L bearing span in m.
- Twist: d (mm) ≈ 5.5 × ∛(T), T design torque in N m, taken as 3 × the working torque.

Both original worked examples reproduce: 1,000 kg over 1.0 m gives 100 mm; over 0.5 m gives 79 mm; 3 × 830 N m gives 74.5 mm; a 45 mm shaft passes the twist rule only to 182.6 N m working torque (original: about 180). Script section 1.

**Table 6-1. Bending rule, d in mm** (script section 1)

| W kg \ L m | 0.4 | 0.6 | 0.8 | 1.0 | 1.5 | 2.0 |
|---|---|---|---|---|---|---|
| 100 | 34 | 39 | 43 | 46 | 53 | 58 |
| 250 | 46 | 53 | 58 | 63 | 72 | 79 |
| 500 | 58 | 67 | 74 | 79 | 91 | 100 |
| 1,000 | 74 | 84 | 93 | 100 | 114 | 126 |
| 2,000 | 93 | 106 | 117 | 126 | 144 | 159 |

**Table 6-2. Twist rule, d in mm for working torque**

| Working torque N m | 25 | 50 | 100 | 200 | 400 | 830 | 1,500 |
|---|---|---|---|---|---|---|---|
| d mm | 23.2 | 29.2 | 36.8 | 46.4 | 58.4 | 74.5 | 90.8 |

Use the larger of the two answers, then round up to the next size you can get.

### 6.2 What the rules leave in the steel
Assume mild steel with yield 250 MPa and ultimate 400 MPa (assumed, not tested; unknown salvage steel may be weaker). For a centre load on a simply supported round bar the bending stress is σ = 32 M / (π d³) with M = W g L / 4.
- The 1,000 kg, 1.0 m, 100 mm example leaves **25.0 MPa**, one tenth of yield. The 0.5 m, 79 mm example leaves the same 25.0 MPa. The bending rule is therefore a **25 MPa rule**.
- The twist rule at 830 N m on 75 mm leaves a working shear of **10.0 MPa**, against a shear yield near 144 MPa: a factor of about 14.
- A rotating shaft sees fully reversed bending. Take an endurance strength of 100 MPa (0.25 of ultimate, an allowance for surface and size; assumed) and a keyway stress concentration of 2: the factor on fatigue is about **2**. A wheel shaft turning at 9 rpm all day makes **9.5 × 10⁷ revolutions in 20 years**. So the rule is generous on a single load and only about twice as safe as the fatigue limit in a long life, which is why the original's "err thick" is right.
- Check the other direction: a **45 mm shaft under the same 1,000 kg over 1.0 m sees 274 MPa**, above yield. It will bend permanently. Salvaged thin shafts belong only to fast, light drives, as the original says.

Do not make a shaft thinner than the rule gives. The margin is there for crossed loads from gears and belts, for notches, for rust, for forge welds and for steel you cannot identify.

### 6.3 Lineshaft sizing
Torque is T = 9,549 P / n (P in kW, n in rpm), or T = P/ω. **Table 6-3. Torque and twist-rule diameter for a lineshaft** (design torque 3 × T; script section 1d)

| P kW \ n rpm | 36 | 60 | 90 | 120 |
|---|---|---|---|---|
| 0.25 | 66 N m, 32 mm | 40 N m, 27 mm | 26.5 N m, 24 mm | 20 N m, 22 mm |
| 0.5 | 133 N m, 41 mm | 80 N m, 34 mm | 53 N m, 30 mm | 40 N m, 27 mm |
| 1.0 | 265 N m, 51 mm | 159 N m, 43 mm | 106 N m, 38 mm | 80 N m, 34 mm |
| 1.5 | 398 N m, 58 mm | 239 N m, 49 mm | 159 N m, 43 mm | 119 N m, 39 mm |

**Worked example.** 0.5 kW at 90 rpm: T = 500 / 9.42 = 53 N m; design 159 N m; d = 5.5 × ∛159 = 29.8 mm. Use a 40 mm shaft if you have one. Its twist is 0.153° per metre (T L / G J with G = 79 GPa), negligible.

**Sag and speed.** A 40 mm shaft with a 1.5 m span carrying a 30 kg pulley and a 191 N belt pull in the middle (485 N) sags 1.36 mm, which is 0.9 mm per metre; at a 2 m span 3.22 mm (1.6 mm per metre); at 1 m 0.40 mm. As a working rule (assumed, not sourced) keep sag under about 1 mm per metre, so **space the bearings 1.5 m or less** for this load, and put every pulley close to a bearing. The shaft's lateral critical speed at the 1.5 m span is 812 rpm, nine times the running speed; at 2 m it is 527 rpm, 5.9 times. A bare 40 mm shaft over 2 m has a first critical speed near 1,190 rpm. All are far above 90 rpm; a lineshaft turning at 90 to 120 rpm is not near resonance.

### 6.4 Wooden axles and shafts (resource-constrained)
Assume dry hardwood with an allowable bending stress of 10 MPa (about one tenth of a typical breaking stress; assumed). For the 1,000 kg, 1.0 m load: stress in a **300 mm** axle is **0.93 MPa**; a diameter of only **136 mm** reaches 10 MPa. The original's 300 mm minimum is therefore not driven by simple bending. It covers mortises for the arms, splitting and rot: after 50 mm of rot all round, the 200 mm sound core carries 3.1 MPa, still inside the allowable. Torque of 2,490 N m (3 × 830) on a 300 mm axle gives 0.47 MPa shear. Keep the original's staggered mortises and end-grain seal.

For a **wooden lineshaft** (0.5 kW at 90 rpm, design torque 159 N m), allowable shear is the weak point: at 1.0 MPa (assumed, with allowance for checking and decay) the diameter is **93 mm** (105 mm at 0.7 MPa, 81 mm at 1.5 MPa). A 100 mm wooden shaft sags only 0.21 mm at 1 m span and 0.69 mm at 1.5 m (E 10 GPa assumed). Wood is heavy and fat, but it works. Fit iron or hardwood **gudgeons** (end journals) and bind the ends with iron hoops to stop the end grain from splitting.

### 6.5 Salvaged steel
Use axles, drive shafts and solid round bar. Look at it before using it: reject any shaft with a crack, a deep scratch, a forge weld, a sharp internal corner or a bend. Mark each end and run a file across the surface; a file that skates is hard and may be brittle (A04). Do not use cast iron for a shaft. Never turn down a shaft below the rule to fit a bearing; instead make the bearing larger.

## 7. Bearings
### 7.1 Pressure, speed and loss
Bearing pressure p = load / (journal diameter × length). The original's limit is about 1 MPa for greased wood or bronze at wheel speeds, and its example (750 kg on a 100 × 150 mm journal) gives 0.49 MPa. The friction loss is P_f = μ F v with v the rubbing speed at the journal surface, v = π d n / 60.

**Table 7-1. Wheel journals, 750 kg each, 8.8 rpm** (script section 2; friction coefficient assumed)

| d × L mm | p MPa | v m/s | Loss per journal at μ 0.05 / 0.10 / 0.15 |
|---|---|---|---|
| 60 × 90 | **1.36 (over 1 MPa)** | 0.028 | 10 / 20 / 31 W |
| 80 × 120 | 0.77 | 0.037 | 14 / 27 / 41 W |
| 100 × 150 | 0.49 | 0.046 | 17 / 34 / 51 W |
| 100 × 100 | 0.74 | 0.046 | 17 / 34 / 51 W |
| 150 × 225 | 0.22 | 0.069 | 25 / 51 / 76 W |

Two 100 × 150 mm journals at μ 0.10 absorb **68 W, 8.9 % of the 760 W example wheel**; at μ 0.05 it is 4.5 %, at 0.15 13 %. A bigger journal lowers pressure but raises the loss. The best compromise on a wheel is the **smallest journal that stays under 1 MPa**: iron gudgeons 80 × 120 mm on a wooden axle (0.77 MPa, 27 W each at μ 0.10) are better than 100 mm. Do not assume the wheel's 65 % efficiency already includes this; treat the figures above as extra.

On a lineshaft the journals are small and fast: 40 × 60 mm journals at 245 N each give 0.10 MPa, 0.19 m/s and **4.6 W each**. The lineshaft's bearings are cheap; the wheel's are expensive.

### 7.2 Lubrication
Tallow with graphite or fine charcoal; rendered oil; salvaged grease. Keep a drip pot or wick above each bearing (original Section 5.3). Wipe grit and old fat from the bearing weekly. At −30 °C tallow stiffens; the original's 2 parts tallow : 1 part liquid oil is untested, so test the mixture by hand at the actual temperature before relying on it.

### 7.3 Making the bearings
1. **End-grain hardwood block** (resource-constrained). Cut a block with the grain running along the shaft. Bore it undersize with an auger, then open the bore with a round rasp or a hot iron bar until the journal just turns. Soak in warm tallow for a day. Bed with bluing (Section 5). Fit in a stout frame with a removable cap held by wedges or pegs. Expect to renew it every few years and sooner if gritty or wet.
2. **Bronze or brass bushing** (standard). Cut a sleeve from salvaged bronze, bore it true, press it into a block with a drift, and lock it with a pin. See A04 for casting; keep lead babbitt out of any indoor melting (original warning; toxic fumes).
3. **Stone bearing** (slow shafts only). Hollow a hard granite block by pecking; keep it greased and covered. Suitable only below about 15 rpm.
4. **Split block.** Make every wheel bearing as a two-piece block (original: removable) so that a worn bush can be replaced without lifting the wheel.

PV (pressure times speed) at these slow shafts is 0.02–0.04 MPa m/s (Table 7-1). No sourced limit is available here, so the practical test is by hand (Section 14).

## 8. Belts and pulleys
### 8.1 What the sources say
One secondary machine-design text (flat-belt lecture notes, excerpts read 2026-12-04) gives, for leather belts: ultimate strength 21–35 MPa; allowable stress about **2.8 MPa for reasonable life and 1.75 MPa for about 15 years**; density about 1,000 kg/m³; friction coefficient for oak-tanned leather on cast iron **0.25 dry, 0.20 wet, 0.15 greasy**, and **0.30 on wood**; joint efficiency about **60–70 % for raw-hide lacing, 35–40 % for metal hooks, 80–90 % for a cemented joint made in the shop**; standard thickness 5 mm for 35–63 mm widths, 6.5 mm for 50–140 mm, 8 mm for 90–224 mm; centre distance not under about **3.5 times the larger pulley** and not over 10 m; and the **tight side at the bottom** so that sag adds to the wrap. These figures were read as excerpts from a secondary source; no belt manufacturer's data or primary standard was read.

### 8.2 Formulas
- Velocity ratio: n1 D1 = n2 D2 (no slip; real belts creep about 1–2 %, not sourced).
- Belt speed: v = π D n / 60.
- Wrap on the small pulley: θ = π − 2 arcsin((D − d) / (2C)). Belt length: L = 2C + π(D + d)/2 + (D − d)² / (4C).
- Tension ratio at slip: T1 / T2 = e^(μθ). Effective pull Te = T1 − T2. Power P = Te v.
- Centrifugal tension: Tc = ρ b t v², b and t in metres, ρ = 1,000 kg/m³. The belt can carry T1,max = σ η b t − Tc, with σ allowable stress, η joint efficiency.
- Capacity: Te,max = T1,max (1 − e^(−μθ)). Pull on the shafts is about T1 + T2.

### 8.3 The original example, checked
Original: lineshaft 90 rpm, 600 mm pulley on it, 180 mm pulley on a grindstone at 300 rpm (ratio 3.33), centre distance at least 3 × the large pulley (1,800 mm). Script section 3:
- Wrap on the small pulley **166.6°**, belt length **4,850 mm**. At the source's 3.5 × 600 = 2,100 mm centre distance the wrap is 168.5° and the belt length 5,446 mm.
- **Belt speed π × 0.6 × 90 / 60 = 2.83 m/s**, the same on the 180 mm pulley (π × 0.18 × 300 / 60 = 2.83). The original asks for belt speeds of 5–10 m/s. The example does not reach them.
- To get 5, 7.5 and 10 m/s with a 90 rpm lineshaft you need a pulley of 1.06, 1.59 or 2.12 m diameter; with a 600 mm pulley the shaft must turn at 159, 239 or 318 rpm.

### 8.4 Belt capacity
**Table 8-1. Power a leather belt can carry, kW** (σ 1.75 MPa, η 0.65, wrap 167°, script section 3; μ 0.25 dry / 0.20 wet / 0.15 greasy)

| Width × thickness mm | 2.83 m/s | 5 m/s | 7.5 m/s | 10 m/s |
|---|---|---|---|---|
| 50 × 5 | 0.41 / 0.35 / 0.28 | 0.72 / 0.61 / 0.49 | 1.05 / 0.89 / 0.72 | 1.34 / 1.14 / 0.92 |
| 63 × 5 | 0.52 / 0.44 / 0.36 | 0.91 / 0.77 / 0.62 | 1.32 / 1.13 / 0.90 | 1.69 / 1.44 / 1.16 |
| 75 × 6.5 | 0.81 / 0.69 / 0.55 | 1.40 / 1.20 / 0.96 | 2.04 / 1.74 / 1.40 | 2.61 / 2.23 / 1.79 |
| 100 × 6.5 | 1.07 / 0.92 / 0.73 | 1.87 / 1.59 / 1.28 | 2.72 / 2.32 / 1.86 | 3.48 / 2.97 / 2.38 |
| 140 × 6.5 | 1.50 / 1.28 / 1.03 | 2.62 / 2.23 / 1.79 | 3.81 / 3.25 / 2.61 | 4.88 / 4.16 / 3.34 |

Figure A05-F13 shows the same data against width. A belt at a short wrap (120°, the original's minimum) carries 0.408 of T1 at μ 0.25 against 0.517 at 167°: 21 % less. A raw-hide-laced joint is the weak point; metal hooks cut the capacity to 0.58 of that figure and a shop-cemented joint raise it to 1.31.

### 8.5 Worked example: the 0.5 kW belt
Required: 0.5 kW. At 7.5 m/s: Te = 500 / 7.5 = 66.7 N. Dry, 167°: T1/T2 = e^(0.25 × 2.907) = 2.07, so T1 = Te × 2.07 / 1.07 = **129 N**, T2 = 62 N, pull on the shafts 191 N. Strength needs a belt 5 mm thick at least **24 mm** wide (including Tc). Wet: 28 mm; greasy: 35 mm; greasy with only 120° of wrap: **46 mm** (T1 247 N, shaft pull 428 N). The original's 50–100 mm belt therefore has a margin of 1.1 to 2 even in the worst case at 7.5 m/s.

At the **2.83 m/s the example actually gives**, Te = 177 N and the minimum width is **61 mm** dry, 71 mm wet, **89 mm** greasy and **116 mm** greasy with 120° wrap. A 50 mm belt carries only 0.41 kW dry and 0.28 kW greasy. So the original's "50–100 mm for 0.5 kW at 5–10 m/s" is right, but its example pulleys give 2.8 m/s; use 100 mm or more on that pair, or double the pulley diameters (1.2 m and 360 mm, giving 5.7 m/s).

A belt run directly from a 36 rpm geared shaft with a 1.2 m pulley goes at only 2.26 m/s and needs Te = 221 N for 0.5 kW: **do not step down from a slow wheel shaft by belt**; gear up first and step up by belt (original Section 8.1: one gear stage from 8.8 rpm gives 35 rpm with a 4:1 train, then a belt step-up of about 2.56 : 1 gives 90 rpm).

**Setting the tension.** Static (initial) tension is about (T1 + T2)/2 = 96 N for the 7.5 m/s dry example. Hang the weight of a bucket of water (10 L = 98 N) on the middle of the longer belt run to check sag against a chalk line, then record the sag when it is right. Tighten until the belt stops slipping under load, and no tighter; too tight a belt overloads the shaft bearings.

### 8.6 Pulleys, crowns, loose pulleys, and substitutes
- **Crown** the pulley face by 1–2 % of its width (0.5–1 mm on a 50 mm belt; 1–2 mm on 100 mm) so the belt stays centred.
- **Loose pulley and shifter fork** beside each fixed pulley: the fork moves the belt onto the loose pulley to stop the machine without stopping the lineshaft (original Section 8.1).
- **Laminated wooden pulley.** Cut two or three layers of hardwood boards into discs with the grain crossed between layers, peg or bolt them, bore the hub, key with a hardwood or iron key, and turn or plane the rim true. The belt grips better on wood (μ 0.30, capacity factor 0.58 against 0.52 on iron, 13 % more) but wood swells in wet and loses a little in cold. Balance on the knife-edge stand.
- **Canvas or other woven belt** (resource-constrained): friction coefficient on iron 0.20 dry (source), capacity 0.85 of an oak-leather belt on the friction limit; its strength was **not** read, so size it generously and test with a load (Section 14). Keep it away from oil that will rot it.
- **Rope drive.** A hemp or manila rope on a grooved wheel carries tension in a V and grips better than a flat belt; no capacity figure was read here, so size a rope drive by test: increase the load until it slips, then stay below half that load.
- **Lacing.** Use rawhide with a straight stitch, a half-inch from the edge. Replace a cracked lace at once.

## 9. Standard condition: building the lineshaft
1. Fix the position of the lineshaft end bearings by a string line and a water level; keep it level to 1 mm over 1 m.
2. Mount the bearing blocks on a rigid frame bolted or pegged to a beam or masonry wall; blocks must be removable.
3. Lift the shaft into place with the pulleys already fitted, with a helper at each end.
4. Rotate by hand; the shaft must turn freely with no tight spot. Spin it by hand with the belts off; listen.
5. Fit the belts, with the slack side on top (tight side below) and each drive guarded.
6. Run with no load for ten minutes; feel each bearing; any bearing too hot to hold your hand against for five seconds needs attention (the temperature limit is assumed, not sourced).
7. Add load in steps of a quarter of the full load, running ten minutes at each.

**Power budget.** Start from the wheel's net shaft power. From the 760 W example (A05 Ch1A) less a 15 % drivetrain loss gives 646 W at the lineshaft; subtract about 5 W per lineshaft bearing and the belt losses (the source says 96–98 % for a properly designed drive, one 1928 trade-paper excerpt, not checked further). That 646 W is what the saw, the hammer or the grindstone can have. One machine at a time (original Section 14).

## 10. The sash saw
### 10.1 What the original says
Stroke 0.4–0.6 m, 60–120 strokes per minute, feed 1–3 mm per stroke on the upstroke through a ratchet, power 0.7–1.5 kW at full feed [verify]; the 760 W wheel can drive it only at 0.5–1 mm per stroke.

### 10.2 Model
Power = idle drag + cutting power / efficiency. With a kerf of 4 mm, a log height h, feed f per stroke and strokes per minute, the volume of wood removed per second is 4 × h × f × spm / 60 (all in metres), times a specific cutting energy. **Specific cutting energy is assumed at 10, 30 and 60 MJ per m³ of kerf, because no sourced value for a slow frame saw was read** (two searches returned papers on circular saws, not a figure for this saw). Efficiency of crank, pitman and guides is 0.7 and idle drag 100 W at 90 strokes per minute (both assumed).

**Table 10-1. Power in W at 90 strokes per minute** (script section 4)

| Log height mm | Feed mm | 10 MJ/m³ | 30 MJ/m³ | 60 MJ/m³ | Time for a 4 m cut |
|---|---|---|---|---|---|
| 200 | 1 | 117 | 151 | 203 | 44 min |
| 200 | 3 | 151 | 254 | 409 | 15 min |
| 300 | 1 | 126 | 177 | 254 | 44 min |
| 300 | 3 | 177 | 331 | 563 | 15 min |
| 300 | 5 | 229 | 486 | 871 | 9 min |
| 400 | 3 | 203 | 409 | 717 | 15 min |
| 400 | 5 | 271 | 614 | 1,129 | 9 min |

At 100 strokes per minute, 400 mm height and 5 mm feed, the model at 30 MJ/m³ gives about 680 W: the **low end of the original 0.7–1.5 kW**. Of the 646 W available, a 300 mm log at 90 strokes per minute can take a feed of 3.5 mm per stroke at 60 MJ/m³, 7 mm at 30 MJ/m³ and about 20 mm at 10 MJ/m³ by power alone. **Power does not set the feed. The blade does:** a thin tensioned blade clogs its gullets and wanders if each tooth takes too much, so the original's 1–3 mm per stroke (start at 1) is the right limit, and the 0.5–1 mm for the 760 W wheel is cautious. Record your own figures and replace the assumed ones (Section 15).

### 10.3 Mechanism and balance
Crank radius half the stroke (0.25 m for a 0.5 m stroke). Mean blade speed 2 × stroke × spm / 60 = 1.0, 1.5 and 2.0 m/s at 60, 90 and 120 strokes per minute. The wheel turns at 8.8 rpm, so the crank must run at 60–120 rpm, a ratio of about 6.7 : 1 to 13.3 : 1 (from 9 rpm): a 4:1 gear stage and a belt step-up of 1.7 to 3.3 : 1.

**A 30 kg frame reverses direction every stroke.** Peak inertial force m r ω² is 296 N at 60 spm, 666 N at 90 spm (2.3 times the frame's weight) and 1,184 N at 120 spm (4.0 times). The crank pin, pitman and guides must carry it. Counterbalance the frame with a weight on a pole or a spring pole, and keep to 60–90 strokes per minute for a first build; do not run faster until the pitman and crank are proven.

### 10.4 Procedure
1. Build the frame and two hardwood guides; grease them.
2. Fit the blade under tension, teeth cutting on the down stroke.
3. Fit the carriage with a ratchet and pawl that advance the log on the up stroke only; start at 1 mm per stroke.
4. Lock the frame at the top of its stroke before touching the blade for any reason.
5. Run empty, then cut.

## 11. The trip hammer
### 11.1 Energy and power
Energy per blow E = m g h. **Table 11-1** (script section 5):

| Head kg | Fall m | E J | Power at 72 blows/min W | Impact speed m/s |
|---|---|---|---|---|
| 20 | 0.30 | 59 | 71 | 2.43 |
| 20 | 0.40 | 79 | 94 | 2.80 |
| 30 | 0.35 | 103 | 124 | 2.62 |
| 40 | 0.30 | 118 | 141 | 2.43 |
| 40 | 0.40 | 157 | 188 | 2.80 |

The original's ranges (70–140 J, 80–170 W for 20–40 kg and 0.3–0.4 m) are slightly narrower than the extremes: the true range is **59–157 J and 71–188 W**. The lifting energy is a small part of the shaft power; allowing 0.5 for helve friction and cam losses, the 30 kg example needs about **250 W**, within the original's 0.2–0.5 kW.

### 11.2 Helve and cam geometry
Take a helve pivoted with the head at b = 1.50 m and the cam acting on the tail at a = 0.50 m. To raise the head 0.35 m the tail must move down 0.35 × a / b = **117 mm**; the head lift angle is 13.5°. The force on the cam to start the lift (head weight only) is m g b / a = 30 × 9.81 × 3 = **883 N**. At a cam contact radius of 0.40 m that is a peak torque of **353 N m** on the shaft: 43 % of the 830 N m of the example wheel's shaft. Average torque is smaller (about 263 N m at 124 W / 0.5 efficiency at 9 rpm). This peak torque load sets the minimum shaft size at the cam position by Table 6-2: use the twist rule on 3 × 353 N m, about 56 mm (5.5 × ∛1,059). Add a heavy flywheel on the cam shaft to even the impulses (not calculated here).

### 11.3 Timing: the original is near its limit
Blows per minute = rpm × cams: 9 × 8 = 72 (checked). The period is 0.833 s. A head dropped from 0.35 m falls freely for √(2 h / g) = **0.267 s**. The cam must lift the head before the fall, so lift time plus fall time must be less than the period, with spare time to avoid a double hit.

| Cam lift arc | Lift time | Spare time |
|---|---|---|
| 15° | 0.278 s | +0.288 s |
| 20° | 0.370 s | +0.196 s |
| 25° | 0.463 s | +0.103 s |
| 30° | 0.556 s | +0.011 s (too tight) |
| 35° | 0.648 s | −0.082 s (the next cam arrives before the head lands) |

Figure A05-F14 shows the timeline. Use a lift arc of **25° or less** at 8 cams and 9 rpm. At a cam radius of 0.40 m, 117 mm of tail travel over a 25° arc (175 mm of arc) is a slope of 0.67, a steep cam; use a larger cam radius to ease it, or a shorter lift (a smaller a/b ratio, a shorter fall), or fewer cams. Fewer cams slow the hammer: 6, 8, 10 and 12 cams at 9 rpm give 54, 72, 90 and 108 blows per minute (periods 1.11, 0.83, 0.67 and 0.56 s). Ten or more cams need a smaller lift arc and a shorter fall.

### 11.4 Construction
Helve: a straight hardwood timber 100 × 150 mm or thicker, with the head bound or wedged in a mortise. Pivot on a hardwood or iron pin in a strong frame set on a base of crushed rock. Cams: hardwood or iron, bolted around a hub on the shaft, spaced evenly (45° apart for 8). A stop beam above the helve (original) prevents overtravel. Oak anvil block set in a pit of crushed rock.

**The head, helve and cams carry a crush hazard** (Section 16): fence the helve, and fit a lever that lifts the helve clear of the cams to stop the machine.

## 12. Emergency and last-resort conditions
- **Emergency.** One machine, driven straight from the wheel or crank by a single belt or gear pair, at slow speed; wide belt (at least 100 mm on a 2–3 m/s belt for 0.5 kW), thick shaft, over-sized bearings, and a person on the stop. Accept that bearings and belts will be short-lived. Inspect after the first ten minutes, one hour and one day.
- **Last resort.** Hand and foot power, no belts: a treadle grindstone (A05 Ch1A), a sweep, a crank, a bow drill. Do not mount a salvaged shaft that is cracked or bent, whatever the need; do not run any machine without a stop you have tested.

## 13. Steps (summary of the procedure)
1. Fix the load and the speed (for example 0.5 kW at 90 rpm).
2. Find the shaft size from Tables 6-1 to 6-3 (steel) or Section 6.4 (wood).
3. Find the bearing size from Section 7 (pressure under 1 MPa; smallest that qualifies).
4. Find the belt width and pulley sizes from Section 8 (Table 8-1 and Section 8.5).
5. Lay out the line (Section 9) and build.
6. Test empty, then loaded, in steps (Section 14).
7. For the saw: Section 10; for the hammer: Section 11.
8. Log temperatures, belt tension and power every week (Section 15).

## 14. Inspection and tests
- **Shaft.** Turn by hand: free, no knock. Look for cracks at corners and keyways. Check straightness by rolling on level rails.
- **Bearings.** Run ten minutes; the block should be warm, not too hot to hold the hand against for five seconds (assumed limit; no sourced temperature). A smell of burning grease, smoke or a squeal is a stop sign.
- **Belt.** Slip test: mark the belt and pulley with chalk and run under load; the belt creeps about 1–2 %; a mark that walks away is slipping. Load test the canvas or rope drive in steps to find its slip load, then run at half that.
- **Saw.** Run empty for ten minutes; check the guide clearance and the pitman for cracks; start cutting at 1 mm per stroke and go up by 0.5 mm only if the wheel does not slow below two-thirds of its speed (the original rule).
- **Hammer.** Run with no work: the head must land cleanly before the next cam arrives. If it double-hits or rides on the cam, reduce the lift arc or cut cams.
- **Physical measurement.** The numbers in this chapter are calculated or assumed. The owner can record real figures with a spring balance for belt tension, a stopwatch and a tape for blows per minute, and a thermometer for bearing temperature (DECISION-002 lists such tests). Record them in the log (Section 15).

## 15. Failure modes, troubleshooting, maintenance and resource use
| Symptom | Likely cause | Action |
|---|---|---|
| Belt slips, squeals | Too slack, wet, greasy, iced, or too narrow; wrap too small | Re-tension; dress with tallow in cold, dry it; widen; add an idler or increase the centre distance |
| Belt walks off | Pulleys out of line, no crown | Align with a string; crown the face |
| Belt lace breaks | Dry rot, cheap joint | Re-lace; use a shop-cemented joint if possible |
| Bearing hot | Too little oil, grit, too tight, misaligned | Stop; clean; re-bed; fit an oil pot |
| Shaft knocks | Worn bearing, loose key, bent shaft | Stop and replace; do not run |
| Shaft cracks | Fatigue at a keyway or corner | Replace; do not weld and reuse |
| Saw wanders or stalls | Blade slack, feed too high, gullets full | Tension the blade; reduce feed; clean |
| Frame shakes | No counterbalance, too fast | Add counterweight; slow down |
| Hammer double-hits | Cam lift arc too long for the period | Cut the arc, or remove cams (Section 11.3) |
| Helve breaks | Impact on the stop beam, cracked wood | Pad the stop; renew the helve |
| Wheel slows | Bearing friction rising, belts too tight | Check temperature and tension |
| Wood journal squeaks | Dry | Oil; replace if worn |

**Log:** date, load, belt tension (sag under a known weight), bearing temperature by hand, blows or strokes per minute, any noise. After a season these replace the assumed figures in this chapter.

**Maintenance.** Daily when running: oil the bearings, look at the belts. Weekly: clean the grit, check tension, look for cracks. Monthly: check alignment with the string line and balance; renew worn lace. Yearly: pull the shaft and look at the journals and keyways. Dress leather belts with neatsfoot oil or tallow when stiff.

**Resource use.** One 1.5–2 m steel shaft (40 mm) or a 93–100 mm wooden shaft; hardwood blocks or bronze bushings; leather for belts (a 100 mm × 4.85 m belt is about 0.5 m² of 6.5 mm leather, or one thick side); a few kilograms of tallow a year for bearings and belts (from the autumn butchering, Vol 2 Ch 5). Timber for the pulleys, saw frame and helve.

## 16. Environmental limits and risks
- **Machines.** Pinch points, flywheels, pulleys, belts, gears, the saw frame and the hammer helve do not stop for a sleeve or a hand. **Guard every belt and pulley with boards. Fence the hammer and saw.** No loose clothing, long hair or gloves near moving parts. A belt can pull a hand into a pulley faster than a person can let go.
- **Lock-out routine** (original Section 12): (1) close the gate and bypass so no water reaches the wheel (or furl the windmill); (2) chock or brake the wheel and disengage the clutch or move the belt to the loose pulley; (3) tie the gate shut and hang a tag; (4) wait until everything has stopped turning; (5) one person stays outside as watcher; (6) reverse the order to restart, only after everyone has called "clear".
- **Runaway.** A machine unloaded can overspeed; provide a stop that works with no one there, and never remove the load by hand while the line is running.
- **Cold, −30 °C.** Tallow hardens; belts stiffen and crack; wooden bearings seize; steel is more brittle in the cold (the extent was not read, so avoid sharp notches and shock loads in a cold start). Warm the bearings and run empty until the oil flows. Keep the belt dry; an iced belt loses grip.
- **Dust.** A saw or mill makes dust that burns and explodes in a closed room; no flame in the building, sweep the dust (original Section 12 point 6).
- **Heavy parts.** A wheel shaft, a lineshaft with pulleys, a stone or a helve can crush: lift with a lever, a tripod or tackle and cribbing, never over a person.
- **Flying parts.** Belts break and laces fly; stay out of the line of a belt at start-up.
- **Lead.** Do not melt babbitt indoors.
- **No specialist review.** No mechanical engineer, millwright, machinery-safety inspector or arborist/sawyer reviewed these figures. **Before anyone relies on a shaft, a belt drive, a saw or a hammer for a person's safety, have a competent machinist or millwright check it.**

## 17. Cross-references, corrections and verification
**Cross-references.** A05 Ch1A (power arithmetic, example wheel), Ch1B (gear train, millstone), Ch1D (post mill and windmill shafts), Ch3A (a small generator on a lineshaft or wheel: dump load, wiring). A04 (steel, bronze, forging, tools). A07 (rope, levels, layout). Vol 4 Ch 4 (leather, belts). A01 (first aid for crush and burn injuries).

**Proposed additive corrections (not applied to the original).**
- **C-A05-15** (original Vol05 Ch1 Section 8.1 worked example): lineshaft 90 rpm, 600 mm and 180 mm pulleys give a belt speed of **2.83 m/s**, below the 5–10 m/s the same section asks for; at 2.83 m/s a 0.5 kW drive needs at least 61 mm (dry) to 116 mm (greasy, 120° wrap) of 5 mm belt, not 50 mm. Label: Calculation-checked; belt strength, joint efficiency and friction are secondary-source excerpts.
- **C-A05-16** (Section 8.1 centre distance "at least 3 times the large pulley"): the one source read says at least 3.5 times. For the 600 mm pulley that is 2,100 mm and a belt length of 5,446 mm, against 1,800 mm and 4,850 mm. Label: Source-supported (excerpt level); Tier 1 candidate only after X4 confirms.
- **C-A05-17** (Section 8.3 trip hammer): the energy and power ranges are narrower than the stated parameter ranges (59–157 J and 71–188 W against 70–140 J and 80–170 W), and at 9 rpm with 8 cams the hammer has 0.103 s spare when the cam lift arc is 25° and none at 30°; limit the lift arc to 25°. Label: Calculation-checked.
- **C-A05-18** (Section 5.5 bearing limits): add the friction loss. Two 100 × 150 mm wheel journals at μ 0.10 take about 68 W, 8.9 % of the 760 W example wheel; use the smallest journal that stays under 1 MPa. Label: Draft; μ is assumed.
- **C-A05-19** (Section 8.2 sash saw feed): the power estimate for 1–3 mm per stroke at 90 strokes per minute is 126–563 W for a 300 mm log in this model across the assumed cutting-energy range, so the feed is limited by the blade, not the 760 W wheel. Label: Draft; the cutting energy is assumed and no sawing figure was read.

**Verification status.**
- Draft, Calculation-checked by the author only (31 script checks passed; no independent re-run).
- Source-supported at excerpt level: leather belt allowable stress, density, friction coefficients, joint efficiencies, standard thicknesses and centre-distance rule, from one secondary machine-design text (read 2026-12-04, first eight pages of an online PDF). No primary standard or belt manufacturer's data was read.
- Checked by arithmetic: every worked example of Section 5.4, 5.5, 8.1, 8.3 of the original that is quoted here.
- Assumed and unverified: mild steel yield 250 and ultimate 400 MPa; endurance 0.25 of ultimate; keyway factor 2; wood allowable bending 10 MPa, allowable shear 1.0 MPa, modulus 10 GPa; bearing friction 0.05–0.15; sag limit 1 mm per metre; belt shaft pull; belt creep 1–2 %; specific cutting energy 10–60 MJ/m³; saw efficiency 0.7 and idle drag 100 W; frame mass 30 kg; helve geometry b 1.5 m, a 0.5 m; cam radius 0.40 m; lift efficiency 0.5; lift arc limit; the hand temperature limit; alignment tolerance 1 mm in 1 m.
- **Not done:** nothing built, loaded or measured; no mechanical, millwright or safety review; no check of the 1928 trade-paper figure for belt efficiency; canvas strength and rope-drive capacity not read; no print proof of the figures.
- Figures: A05-F13 (belt power vs width), A05-F14 (trip hammer geometry and timing); both XML-valid and viewed after rendering; labels moved after the first render.
