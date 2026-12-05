# D05 Chapter 6: Belts, chains, clutches and couplings

Volume D05 Mechanical Engineering and Precision Manufacturing. Chapter status: complete draft, written 2026-12-05 by task T5. Not specialist-reviewed. Not field tested. Numbers marked `[UNVERIFIED]` were not checked against a source in the writing run and are listed in section 20. Every worked number was computed by `manuscript/D05/calc/ch06_calc.py` (output beside it as `ch06_calc.out.txt`; items are cited as T1, T2 and so on).

Cross-references: D05 ch 1 (shop safety, guarding, lock-out, rim-speed limits), D05 ch 3 (fits, measuring), D05 ch 4 (shaft, key and torque arithmetic), D05 ch 5 (bearings that carry the belt loads computed here), D05 ch 12 (machine log, fault-finding), A05 ch 4 (shafts, bearings, belts and driven machines), A04 vol 4 ch 5 (cordage and leather), D04 ch 7 (motors driving belts). Region: leather and rope change with cold and damp; section 13 gives the cold-weather points. The rest is place-independent.

## Purpose and when to use this chapter

Power is rarely used where it is made. A water wheel, an engine or a motor turns at one speed; a saw, a lathe, a grindstone or a pump wants another. Belts, ropes, chains, couplings and clutches carry power from one shaft to another, change its speed, and let you stop one machine without stopping the others. This chapter covers:

1. flat belts, V belts and rope drives, pulley sizing, belt length, tension and power (sections 4 to 7);
2. chain and sprocket drives (section 8);
3. laying out a lineshaft with loose pulleys, cone pulleys and belt shifters (section 9);
4. friction clutches (section 10);
5. shaft couplings and alignment (section 11).

Use it when you build or repair a transmission from the salvage and stock described in ch 3 and ch 4, or when you want to check whether an existing drive is safe and sized right. Where a rated belt, chain or coupling with a maker's rating disagrees with this chapter, the maker's figure wins. Nothing here is sized for lifting people, vehicle brakes or holding loads above a floor; those need specialist review (ch 2).

## 1. Warnings first

1. **Belts and chains pull in and crush.** The nip where a belt runs onto a pulley, or a chain onto a sprocket, will take a hand, sleeve or hair in a fraction of a second, and a running belt cannot be stopped by pulling. **Guard every nip point and every exposed pulley, belt, chain, coupling and shaft end** (ch 1 section 9). No machine runs unguarded, not even to test it. Where a belt must be reached to move it, use a belt shifter with a long handle (section 9.3), never the hand.
2. **Never put a belt on or take it off a pulley that is turning.** Stop the driver, lock it out (ch 1 section 11), and wait for the flywheel and shafts to stop; a lineshaft can coast for minutes (ch 1 section 7). Test that it is dead before touching it.
3. **A belt can break or a joint can fail and snap back.** A belt under tension that parts whips; a laced joint that tears throws the lacing. Stand out of the plane of the belt when starting, and keep faces and hands away from lacing.
4. **A pulley or flywheel can burst.** Cast-iron rims fail from rotation speed rather than load. Keep the rim speed below the limits of section 4.1 and ch 1 section 6. Never run a cracked or repaired cast wheel. A 600 mm cast pulley should not exceed about 800 rpm (T2: 796 rpm at 25 m/s) [rim limit from `central-alberta-library/v05-c04-engines-machines.md` §4.2, marked CHECK there].
5. **A loose key or set screw on a turning shaft is a hook.** Sink set screws below the surface or cover them with a collar. See ch 4 for keys.
6. **Chains whip and fling oil.** A broken chain is dangerous. Guard it as a closed box (section 8.5).
7. **Clutches generate heat and can seize.** Do not engage a friction clutch with a heavy load when the face is oily; do not work on a shaft that is "disengaged" until it is locked out. A clutch that has been engaged and is slipping can melt its face.
8. **Static electricity and fire.** A fast dry belt in a dusty room (flour, sawdust, grain) can spark and ignite dust. Keep dust down, ventilate, and run belts slowly in dusty areas [A05 ch 4 reference; UNVERIFIED].
9. **No lifting people, no vehicle braking, no weapon content.** The drives and clutches described here are for workshop machines; nothing here is for firearm, projectile or explosive parts.

## 2. Prerequisites and cross-references

- D05 ch 1 (guards, lock-out, rim-speed limits), ch 3 (measuring shaft and bore, and fits for the keyed hub), ch 4 (shaft diameter, key and keyway, torque), ch 5 (bearing load: side loads in this chapter are the loads to size bearings by).
- A05 ch 4 for lineshaft practice and the first treatments of belts and drive layouts. Item 061 of `development/MECHANICS-002.md` sets the model: two smooth recovered pulleys on parallel shafts in a stable tabletop frame, a compatible flexible belt without excessive tension, turned by hand to compare speeds; ideal output rpm = input rpm × driver diameter / driven diameter (60 rpm × 50/150 = 20 rpm); slip changes the result; guard the nip points. Item 066 of the same file gives P = 2π n T / 60 with efficiency multiplied through each stage, with the warning "never infer load rating from power alone" and "guard moving parts and isolate before adjustment". Item 058 of `development/MECHANICS-001.md` (drum and crank) gives the ideal pull relation for a crank, used in the clutch discussion.
- A07 ch 2 and ch 3 for the algebra and trigonometry used here; A07 ch 6 for friction and work.
- A04 vol 4 ch 5 for cordage and leather preparation.

## 3. Materials, tools and quantities

For the running example (a 2 kW drive from a 150 mm pulley at 1200 rpm to a 450 mm pulley on a lineshaft at 400 rpm, centres 1.5 m, taken from the library worksheet of `v05-c04-engines-machines.md` §4.2):

| Item | Quantity | Notes and substitutes |
|---|---|---|
| Leather belt, 4 mm thick, about 60 mm wide | about 4.0 m plus lacing allowance (T3: 3957 mm open) | Substitute: canvas belt, woven cotton or hemp, rubberised if available; or a plied belt from stitched layers |
| Belt lacing: rawhide thong, wire lacing, or metal hooks | 1 set | Rawhide laced with a lap joint is easiest; a glued scarf joint is stronger and smooth |
| Pulleys: driver 150 mm, driven 450 mm | 2 | Cast iron, steel, wood (laminated or built-up hardwood), crowned |
| Shafts and bearings | per ch 4 and ch 5 | |
| Chain: roller chain or a hand-made link chain | per section 8 | |
| Sprockets | per section 8 | Salvaged bicycle, motorcycle, machine sprockets; or cut from plate |
| Clutch facings: leather, canvas-based friction lining, hardwood | per section 10 | |
| Coupling parts: flanges, bolts, rubber or leather discs | per section 11 | |
| Belt dressing: neatsfoot oil or tallow for leather; none for rubber | small | Not a "sticky" grip aid for rubber; see section 7 |
| Straightedge, string, spirit level, feeler gauges | 1 each | ch 3, A07 |
| Spring balance or a known mass and rule | 1 | For tension (section 6) |
| Long-handled belt shifter, hardwood | 1 per loose pulley | Section 9.3 |

## 4. Principles

### 4.1 Speeds, ratio and belt speed

**Speed ratio.** With no slip, n₂ = n₁ D₁ / D₂. For 1200 rpm on a 150 mm pulley driving a 450 mm pulley the driven speed is 400 rpm; with 2 % slip it is 392 rpm (T1). A real belt slips 1 to 3 % under load [UNVERIFIED]; for a speed-critical job use a chain or a toothed drive.

**Belt speed.** v = π D n / 60, with D in m and n in rpm. The example gives 9.4 m/s on both pulleys. The library limit is about **20 m/s for flat belts**, and **25 m/s rim speed for cast pulleys** (both marked CHECK in the source; [UNVERIFIED]). The T2 check:

| Pulley | rpm | Belt speed (m/s) | Verdict |
|---|---|---|---|
| 150 mm | 1200 | 9.4 | ok |
| 450 mm | 400 | 9.4 | ok |
| 300 mm | 1500 | 23.6 | over the 20 m/s flat belt limit |
| 600 mm | 800 | 25.1 | over the 20 m/s limit and the 25 m/s cast rim limit |

A high belt speed is good for power (more power per unit of tension, section 4.3), but the centrifugal pull in the belt (section 4.4) and the risk of a burst pulley rise with the square of speed.

### 4.2 Belt length, wrap and crossed belts

For an open belt with centre distance C and pulley diameters D (large) and d (small):

L = 2C + (π/2)(D + d) + (D − d)² / (4C).

For the example (C = 1500, D = 450, d = 150 mm) the open length is 3957 mm (T3), matching the library worksheet; a **crossed belt** (which reverses the driven shaft and wraps further) is L = 2C + (π/2)(D + d) + (D + d)²/(4C) = 4002 mm. Add the lacing allowance and the length lost in the joint, and cut the belt a little short so it is tensioned by the lacing.

**Wrap angle** on the small pulley is θ = π − 2 asin((D − d)/(2C)) (T4). With the same pulleys:

| Centre distance | Wrap on small pulley |
|---|---|
| 1000 mm | 162.7° (2.84 rad) |
| 1500 mm | 168.5° (2.94 rad) |
| 3000 mm | 174.3° (3.04 rad) |

Keep the wrap above about 120° [UNVERIFIED]; with a big ratio and short centres the wrap drops and the belt slips; use an idler (section 9.4) on the slack side to restore it.

### 4.3 Tension, grip and power

A belt has a **tight side** tension T₁ and a **slack side** tension T₂. Their ratio at the point of slipping is

T₁ / T₂ = e^(μθ) (ignoring centrifugal pull),

where μ is the friction coefficient and θ the wrap in radians (a standard result, stated from general knowledge and [UNVERIFIED] as a source check). With θ = 168.5° (2.94 rad) (T5):

| μ | T₁ / T₂ |
|---|---|
| 0.2 | 1.80 |
| 0.3 | 2.42 |
| 0.4 | 3.24 |

Leather on iron is about 0.3 dry, canvas about 0.25 [UNVERIFIED]; wet or oily belts fall to 0.1 to 0.2. The power transmitted is

P = (T₁ − T₂) v,

so **the same power needs less tension at higher speed**. For P = 2000 W at v = 9.42 m/s the effective pull is 212 N; with μ = 0.3 the slack side is 150 N and the tight side 362 N (T6). The sum T₁ + T₂ = 512 N is the side load on the shaft, which you must carry to the bearings (ch 5 section 9.1). Note that the side load is more than twice the effective pull: that is the price of friction drive. Running the belt looser than T₂ = 150 N means slip, and slip means heat and wear.

### 4.4 Centrifugal tension

A moving belt has a centrifugal tension T_c = m′ v² (m′ the mass per metre). For a leather belt 100 mm wide, 4 mm thick (density 1000 kg/m³ [UNVERIFIED]; m′ = 0.4 kg/m), T_c is 35 N at 9.4 m/s, 90 N at 15 m/s, 160 N at 20 m/s and 250 N at 25 m/s (T8), against a tight side of 500 N: 7 %, 18 %, 32 %, 50 %. At 25 m/s half of the belt's working tension is used up in just holding itself round the pulley, which is why the speed limit exists. Keep to belt speeds of 10 to 15 m/s if you can.

### 4.5 V belts and rope drives

A V belt wedges into a groove, so its effective friction is μ′ = μ / sin(β/2) where β is the groove angle (T9). With μ = 0.3: 34° groove, μ′ = 1.03; 38°, 0.92; 40°, 0.88. On the same wrap (169°) the tension ratio is 20.5, 15.0 and 13.2: **several times the grip of a flat belt**, so V belts can be tighter-wrapped and less tensioned. A **rope drive** in grooved sheaves works the same way: for 25 mm cotton rope with an effective friction of 0.5 [UNVERIFIED] and a wrap of 180° the ratio is about 4.8 (T14). Several ropes in parallel give power; the allowable tension in a 25 mm rope on a rough 1 MPa assumption is 491 N [UNVERIFIED].

Use a V belt where the shafts are close, the ratio is large, or the pulleys small; use a flat belt for long centres and lineshafts where one belt must run to a loose pulley and where it must be shifted. The V belt does not shift; use a clutch.

## 5. Making pulleys

1. **Dimension.** Choose diameters for the speed ratio (section 4.1). A pulley under 100 mm with a leather belt of 4 mm bends the belt too sharply; keep the smallest pulley at least about 30 times the belt thickness (120 mm for 4 mm) [UNVERIFIED rule].
2. **Crown the face.** A flat belt walks to the highest part of a pulley, so a small crown (about 1 mm per 100 mm of face width [UNVERIFIED]) on the pulley centres it. Crown **at least the larger of the two pulleys** (the belt tracks to the crowned one) and keep the faces parallel. A pulley that carries a belt moved by a shifter (section 9.2) is made flat.
3. **Face width** is the belt width plus 10 to 20 % [UNVERIFIED].
4. **Material.** Cast iron, steel plate and wood are the three from salvage. A **built-up wooden pulley** is made from two or three layers of hardwood glued with the grain crossing, turned true on a lathe or by hand with a gauge; use for slow speeds only (under about 10 m/s) because wood bursts or loosens at speed.
5. **Bore and key.** Bore for a close sliding fit on the shaft (H7/h6 is a reasonable fit from ch 3 for a keyed hub [UNVERIFIED]); cut a keyway (ch 4 key sizes: 8 × 7 × 40 key on a 30 mm shaft) and fit a set screw over a flat.
6. **Balance.** Spin the pulley between centres or on its shaft in two bearings; mark the heavy spot (it comes to rest at the bottom) and remove or add metal on the opposite side in small amounts. Ch 12 covers balancing in more detail.
7. **Guard before first use.**

## 6. Belt tension and setting up

1. **Measure the slack side by deflection.** For a belt span S under tension T₀, a force F pushing the span sideways at mid-span deflects it by y = F S / (4 T₀) (T10). To check T₀ = 100 N on a 1.5 m span with a deflection of 24 mm (16 mm per metre of span, a [UNVERIFIED] planning figure), hang a mass of 0.65 kg (F = 6.4 N) from the mid-span. Adjust the belt until the deflection under that mass is 24 mm.
2. **Set it a little slack rather than tight.** A belt too tight overloads the bearings (ch 5) and stretches; too slack, it slips. Start with the **slack side sagging slightly** when running, and the **tight side** straight. Run the **slack side on top** so that the belt wraps more on the pulleys as it sags: the sag of the slack side increases the wrap. The library says "tight side on the bottom" for flat belts [`v05-c04-engines-machines.md` §4.2]; that is the same advice.
3. **Check the joint.** The belt strength through a laced joint is about 50 to 60 % of the belt's own [UNVERIFIED]; the tight side of 362 N therefore needs a belt rated about 658 N through the joint (T22). A glued scarf of length 10 to 15 times the thickness (40 to 60 mm for 4 mm leather) is stronger [UNVERIFIED].
4. **Width.** From T₁ = 362 N and an allowable working stress of 1.5 to 2.5 MPa for leather [UNVERIFIED], a 4 mm belt needs 36 to 60 mm width (T7); use the wider, 60 mm, until proven.
5. **Run it.** Start with the load off, check the belt tracks in the centre of the pulleys, then add load in stages; check bearing heat (ch 5 section 10) and belt temperature.
6. **Re-tension** after the first hours: new leather and canvas stretch.

## 7. Belt materials, joints and care

- **Leather** (oak-tanned, tough) is the best flat belt; keep it supple with neatsfoot oil or tallow sparingly, **never mineral oil on leather** unless you accept some loss in grip [UNVERIFIED]; keep out of damp and the cold (section 13).
- **Canvas or woven cotton, hemp** belts are cheaper and easy to make; they stretch more and rot when wet; waterproof them with a dressing of linseed oil and wax [UNVERIFIED].
- **Rubber and fabric belts** from salvage: check for cracks, delamination and oil-soaked surfaces. Oil swells rubber and ruins grip; do not run an oily belt.
- **Joints:** (a) **lacing** with rawhide or wire through punched holes; keep the holes in a square pattern about 2 belt-thicknesses from the edge and each other [UNVERIFIED]; (b) **metal hooks** pressed in, quick to fit, noisy at speed; (c) a **glued scarf** (bevel the two ends to a long taper, glue with hide glue or leather cement, press under weights overnight), smooth and strong, runs well at speed. Lace so the joint trails (the lap edge points away from the pulley direction) to avoid catching.
- **Belt dressing:** never use "sticky" resin dressing on a slipping belt as a habit; a slipping belt means too little tension or too much load. Clean it and tension it properly.

## 8. Chain and sprocket drives

A chain does not slip, takes less tension on the bearings than a belt, and works with small sprockets and short centres, but it is noisier, needs oil, and needs close alignment.

### 8.1 Geometry

For a sprocket of N teeth and chain pitch p, the pitch diameter is D = p / sin(180° / N). For a 12.7 mm pitch chain (T11):

| N | rpm | Pitch dia. (mm) | Chain speed (m/s) | Pull for 1 kW (N) |
|---|---|---|---|---|
| 11 | 300 | 45.1 | 0.70 | 1432 |
| 17 | 300 | 69.1 | 1.08 | 926 |
| 40 | 100 | 161.9 | 0.85 | 1181 |

The pull is F = P / v; **chains run slow and take large pulls**, so they suit slow, heavy drives. A chain pulling 926 N for 1 kW at 1.08 m/s must be sized by the maker's rating, not by this chapter: **a salvaged chain of unknown rating is a light-duty chain** and should be proof-tested (section 12).

### 8.2 Polygon effect and ratio

A chain wraps a sprocket as a polygon, so its speed fluctuates by 1 − cos(180°/N): 7.6 % at 8 teeth, 4.1 % at 11, 1.7 % at 17, 0.8 % at 25 (T11). Use **at least 17 teeth for the small sprocket** for smooth running and **not more than about 120 for the large** [UNVERIFIED]. The speed ratio is n₂ = n₁ N₁ / N₂: 17/34 at 300 rpm gives 150 rpm (T13). Keep the ratio under about 6 to 1 for one stage.

### 8.3 Length and sag

L (in pitches) = 2C/p + (N₁ + N₂)/2 + ((N₂ − N₁)/(2π))² (p/C). With N₁ = 17, N₂ = 34 and C = 40 pitches, L = 105.7 pitches; **round up to the next even number (106)** so that no half link is needed (T12). Allow a mid-span sag of about 2 % of the centre distance on a horizontal drive: for 40 pitches of 12.7 mm (508 mm), 10 mm [UNVERIFIED] (T13). Too tight a chain wears the sprocket and loads the bearings; too slack, it jumps teeth.

### 8.4 Making sprockets and chain from salvage

- Take sprockets from bicycles, motorcycles and machines when the pitch matches the chain; reject hooked, worn teeth.
- To **cut a sprocket**, scribe the pitch circle, step the pitch round it with dividers, drill the roots, and file the teeth to the chain's roller seat. For true spacing use the dividing methods of ch 7 (dividing heads).
- **Hand-made link chain** (forged links welded or riveted) is a drive-chain of the oldest type; its pitch varies and it runs rough. Use it only for slow drives (under about 0.5 m/s [UNVERIFIED]).
- **Join** a roller chain only with a proper connecting link with a clip or a rivet peened with a punch; a bent wire in place of a pin is a fail-point.
- **Align:** the two sprockets' faces must lie in one plane within about 1 mm per 100 mm of centre distance [UNVERIFIED], and the shafts parallel.

### 8.5 Chain lubrication and guarding

Oil the chain at each shift with a light oil applied to the slack side, or run it in an oil bath case; clean and re-oil before winter (section 13). **Guard it with a closed case**; a chain guard that is an open frame lets a sleeve in. An unguarded chain is one of the commonest causes of hand injury in a workshop.

## 9. Laying out a lineshaft

A **lineshaft** is a shaft running overhead or along a wall, with pulleys for each machine (A05 ch 4; library §4.2). It was the backbone of workshops before the electric motor.

### 9.1 Layout

1. Put the **prime mover** (engine, motor or water wheel) at one end or the middle. Locate machines by their power use.
2. **Choose the shaft speed** by the machine with the highest speed requirement and the lowest tolerance: the library example reduced 1200 rpm to a 400 rpm lineshaft.
3. **Compute the shaft diameter** from ch 4 (a 30 mm shaft carrying 2 kW at 300 rpm has T = 63.7 N m, T21).
4. **Size each machine pulley** by the ratio (section 4.1), from the lineshaft to the machine shaft.
5. **Space bearings** at no more than about 2 m for a 30 mm shaft (ch 5 section 9.2).
6. **Place pulleys close to a bearing**, never mid-span, where the shaft sags.
7. **Draw the plan** with every belt, its guard, its shifter and its lock-out switch or release (ch 1 sections 10 and 11).

### 9.2 Loose pulley and fast pulley

At each machine the belt runs on a **fast pulley** (keyed to the machine shaft) or a **loose pulley** (free to spin on the shaft, also called an idler or a dead pulley). A **belt shifter** (a fork) moves the belt sideways from one to the other: the machine stops (the loose pulley turns idly) without stopping the line. Each pair of pulleys has the same width and the belt width is smaller than a single pulley face by a margin; the shifter fork guides the belt from the leaving side [section 9.3]. The loose pulley needs **its own oil supply** (a hole and a cup) and wears fast if the oil fails (ch 5).

### 9.3 Belt shifter

A hardwood fork on a bar or a lever lets you move a running belt from the fast pulley to the loose pulley without touching it. Place the lever **well away from the belt and nip**, move the belt **onto the pulley moving away from the nip** (never against the running direction), and keep your body out of the belt plane. Fit a **latch** so the fork cannot creep back, and make a rule that the shifter is the only way to move a running belt.

### 9.4 Idlers, cone pulleys and speed change

An **idler pulley** pressed on the slack side with a weight or spring restores the wrap and keeps tension; it must be **guarded and mounted on a swinging arm**, not hand-held. A **cone (stepped) pulley** pair gives several speeds: the steps are made so each pair has the same belt length, with diameters in a geometric progression, e.g. for three steps from 400 down to 100 rpm each step has a ratio 0.5 (T19). Shift the belt with the machine **stopped and locked out**; lift the belt off by hand only when there is no motion, never while running.

## 10. Friction clutches

A clutch connects two shafts so you can engage and disengage under power. A **loose pulley** and shifter is the simplest (section 9.2) and needs no force except moving the belt. A **friction clutch** transmits torque through a rubbing face.

### 10.1 Torque

A **plate clutch** with n friction faces of mean radius r_m, held together by axial force F: T = μ F r_m n. For μ = 0.3, F = 1000 N, r_m = 80 mm and 2 faces: T = 48 N m; with μ = 0.15 (oily): 24 N m (T15). A **cone clutch** of half-angle α: T = μ F r_m / sin α. For α = 12.5°, μ = 0.3, F = 500 N, r_m = 100 mm the torque is 69.3 N m (T15); the cone multiplies the axial force by about 4.6 so a light lever engages it. Keep the cone angle above about 8° so it does not stick [UNVERIFIED].

Choose the torque rating at **at least twice the running torque** [UNVERIFIED], for the example 2 kW at 300 rpm (63.7 N m running torque, T21) plus shock.

### 10.2 Facing materials

Leather on cast iron, hardwood on iron, woven asbestos-substitute linings, or a tight-wound canvas and resin lining, all work. **Do not use asbestos-containing linings**; if you must remove an old one, wet it and bag it, and wear a respirator; ch 1 section 8.2 gives dust rules. The friction coefficient changes with oil, wear and heat (0.3 dry down to 0.15 oily), so size with the **lower value**.

### 10.3 Engagement, heat and time

A clutch must accelerate the driven inertia up to speed by slipping. For a flywheel of inertia 0.5 kg m² accelerated from rest to 300 rpm (31.4 rad/s) the kinetic energy is 247 J (T15) and the clutch must absorb at least that as heat on each engagement; with a clutch torque of 40 N m the engagement takes 0.39 s (T16). Do not engage under full load; **start the machine light, then load it**. Frequent engagement of a big inertia heats the face; allow it to cool between starts.

### 10.4 Making and adjusting a clutch

1. **Cone clutch:** turn the male cone and the female cone from cast iron or turn a leather-faced cone; fit with a **sliding key** or a splined shaft so the cone can move along the shaft; use a lever and a thrust collar to engage.
2. **Set engagement** so the lever goes over centre (a toggle) and holds without hand pressure; a clutch held by hand is a clutch that will slip.
3. **Test** at no load, then quarter load, then half; check the face temperature.
4. **Guard** the whole clutch and lever; add a **release spring** that always pulls it out if the latch fails.
5. **Check** wear monthly and adjust.

## 11. Shaft couplings and alignment

### 11.1 Kinds

- **Rigid flange coupling:** two flanges keyed on the shafts and bolted face to face. It needs near-perfect alignment; any error bends the shafts and loads both bearings.
- **Sleeve (muff) coupling:** one tube over both shaft ends with a key and set screws; the cheapest; it too needs true alignment.
- **Flexible coupling:** flanges joined by rubber, leather or spring elements or pin-and-rubber bushes, accepting small errors (about 0.1 mm per 100 mm of diameter [UNVERIFIED]) and cushioning shock.
- **Oldham or jaw type:** a central disc between two slotted flanges accommodates offset.
- **Shear-pin coupling:** one pin that breaks at a set torque, a protection (ch 4).

### 11.2 Alignment

Two kinds of misalignment: **angular** (the shafts meet at a small angle) and **offset** (parallel but displaced). Measure both:

1. Lock out. Remove guards only with the machine dead (ch 1).
2. Lay a **straightedge** across both flanges and read the gap with feelers at the top, bottom and both sides; correct offset until the gap is within about 0.05 mm [UNVERIFIED].
3. Measure the **gap between the flange faces** at four points 90° apart with feelers; the difference between the largest and smallest gap, divided by the flange diameter, gives the angle: a spread of 0.1 mm over a 100 mm flange is 0.057° (T17).
4. Shim under the feet of the movable machine, and tighten. Recheck both measurements after tightening the bolts, and again after the first hour of running as parts settle and warm.
5. Turn both shafts together by hand (marks on both) and re-read at a second position: eccentric flanges give a reading that changes with each position.
6. If the shafts are 0.05 mm out of line, a rigid coupling forces a bending load of about 100 N on the assumption of a shaft stiffness of 2 × 10⁶ N/m (T18, assumed [UNVERIFIED]); a flexible element lowers that. This load goes onto the bearings, shortening bearing life (ch 5).

### 11.3 Shock and protection

Fit a **shear pin** or a **slip clutch** where a jam is possible (a saw, a pump, a crusher), sized so it fails before the shaft or key (ch 4 section 9).

## 12. Testing the transmission

1. **Hand turn** with the driver locked out: the whole train must turn smoothly; find and fix the tight spot.
2. **Run empty** and check speeds (count turns with a stopwatch against the calculated speed; a 2 % loss is slip).
3. **Load** in stages.
4. **Proof-test a salvaged chain** by hanging a known mass, the working pull times 2 for a minute, then check for stretch with a rule; a pitch stretch of more than about 2 % [UNVERIFIED] is worn out.
5. **Measure efficiency**: the library chain of belt 0.95 × chain 0.90 × two bearings 0.98² gives 0.82 [UNVERIFIED efficiencies], so 2 kW in gives 1.64 kW out (T20); a big gap means slip or friction.
6. **Record** speeds, tensions and temperatures in the machine log (ch 12).

## 13. Cold weather (central Alberta)

- **Leather and rubber stiffen and crack below about −20 °C** [UNVERIFIED]. Warm belts before running; keep them indoors; do not flex a frozen belt.
- **Stiff cold grease and oil** raise the friction of chains and loose pulleys (ch 5 section 12).
- **Belt dressing and joint glue** may fail in the cold; lace rather than glue for outdoor drives.
- **Chain** that is wet freezes into a solid; keep it oiled and cased.
- **Cast pulleys and chains are brittle when cold:** do not hammer a frozen pulley on, or tap a cold chain with a steel hammer (ch 4 section 4.4).
- Drives re-checked in autumn for tension (belts shrink in dry cold) and for alignment (frost heave of the foundation).

## 14. Failure modes and troubleshooting

| Symptom | Likely cause | Check or fix |
|---|---|---|
| Belt slips, squeals | Too little tension; low wrap; oily or wet belt; overload | Tension (section 6); add idler; clean; reduce load |
| Belt runs off the pulley | Misaligned shafts; no crown; pulleys of different width | Re-align; crown; match |
| Belt flaps | Too slack; high speed | Tension; idler |
| Belt wears at the edge | Rubbing on a guard or fork | Re-align; move the guide |
| Joint fails | Poor lacing; belt too narrow | Re-make; widen |
| Bearings hot | Belt over-tight (side load T₁ + T₂) | Slacken; see ch 5 |
| Pulley wobbles | Bore or key worn; set screw loose | Re-fit; new key |
| Pulley cracks | Overspeed; shock | Scrap it; never weld a cast rim |
| Chain climbs the sprocket | Too slack; worn teeth; misaligned | Take up; replace |
| Chain noise, whine | Dry; misaligned | Oil; align |
| Chain stiff links | Rust; dirt | Clean, soak in oil, free |
| Clutch slips | Oil on face; too little force; worn lining | Clean; adjust; reline |
| Clutch grabs | Lining hard; engaged with heavy load | Slow engagement; start light |
| Clutch overheats | Frequent engagement; slipping | Reduce starts; stronger clutch |
| Coupling vibrates | Misalignment; loose bolts | Re-align; tighten |
| Rubber element cracks | Age; oil; cold | Replace |

## 15. Maintenance

- **Daily:** look at guards, belts, chains, coupling bolts before starting; no stray tools.
- **Weekly:** check belt tension and tracking; oil chains; check loose pulleys' oil.
- **Monthly:** measure chain stretch; check lacing; check clutch facing and release spring; check alignment marks.
- **Autumn:** treat leather, change oil, re-check all guards before winter; **spring:** inspect for cracks after the freeze.
- **Yearly:** strip and inspect pulleys for cracks (tap test: a clear ring is sound, a dull note is cracked [from the library §4.2]), couplings for wear.
- Record each item in the machine log (ch 12).

## 16. Worked example: drive and clutch for a small workshop line

**Job:** a 2 kW engine at 1200 rpm drives a 30 mm lineshaft at 400 rpm through a flat leather belt; the lineshaft drives a grinder through a loose and fast pulley set.

1. Speeds (T1): 150 mm to 450 mm gives 400 rpm; belt speed 9.4 m/s (T2): within the 20 m/s limit.
2. Centres 1.5 m: open belt 3957 mm; cut 3.9 m and lace (T3).
3. Wrap on the small pulley 168.5° (T4); ratio at μ = 0.3: 2.42 (T5).
4. Power 2 kW: effective pull 212 N; slack 150 N, tight 362 N, side load 512 N (T6).
5. Belt: 4 mm leather; width 60 mm (T7); joint rated 658 N (T22).
6. Bearing load (ch 5 section 13): about 510 N plus shaft weight.
7. Tension check: hang 0.65 kg at mid-span, 24 mm sag (T10).
8. Guard every pulley, belt run and shaft end (ch 1); fit the belt shifter to the grinder's loose pulley (section 9.3).
9. Lock out and test (ch 1); run empty, then load; check bearings (ch 5 section 10).
10. Efficiency 0.82 for belt, chain and bearings in the line (T20): 2 kW in gives about 1.6 kW at the machine.

## 17. Quick-reference table

| Quantity | Formula | Example |
|---|---|---|
| Driven speed | n₂ = n₁ D₁/D₂ | 1200 × 150/450 = 400 rpm |
| Belt speed | v = π D n/60 | 9.4 m/s; flat limit about 20 m/s |
| Open belt length | 2C + (π/2)(D+d) + (D−d)²/(4C) | 3957 mm |
| Wrap angle | π − 2 asin((D−d)/(2C)) | 168.5° |
| Tension ratio | e^(μθ) | 2.42 (μ 0.3) |
| Power | (T₁ − T₂) v | 212 N × 9.42 m/s = 2 kW |
| Centrifugal tension | m′ v² | 160 N at 20 m/s (0.4 kg/m) |
| V belt friction | μ/sin(β/2) | 0.88 (40°) |
| Chain pitch diameter | p/sin(180°/N) | 69.1 mm (N 17, p 12.7) |
| Chain length | 2C/p + (N₁+N₂)/2 + ((N₂−N₁)/2π)² p/C | 105.7 pitches, use 106 |
| Plate clutch | μ F r_m n | 48 N m |
| Cone clutch | μ F r_m / sin α | 69.3 N m |
| Coupling angle | atan(gap spread/D) | 0.057° |
| Efficiency of line | product | 0.82 |

## 18. Figure list

1. **F-D05-39.** Open and crossed belts on two pulleys, with the tight and slack sides and the wrap angle marked.
2. **F-D05-40.** Pulley section: crowned face, hub, key, set screw, spokes.
3. **F-D05-41.** Belt joints: laced, hooked and scarfed, with the lacing pattern.
4. **F-D05-42.** Loose and fast pulley with belt shifter fork and latch.
5. **F-D05-43.** Cone pulley pair and idler on a swinging arm.
6. **F-D05-44.** Chain and sprocket: pitch diameter, roller seat, and chain guard case.
7. **F-D05-45.** Cone clutch and plate clutch with the engagement lever and release spring.
8. **F-D05-46.** Coupling alignment: straightedge and feeler measurements for offset and angle.
9. **F-D05-47.** Lineshaft plan with guards, bearings, shifters and lock-out points.

## 19. Sources

- `central-alberta-library/v05-c04-engines-machines.md` Part 4 §4.2 (belts, pulleys and line shafts: speed worksheet, open-belt length, 20 m/s flat belt limit, 25 m/s rim limit for cast pulleys, tight side underneath, safety rules; the rim limit is itself marked CHECK there).
- `development/MECHANICS-002.md` items 061 (belt drive model, ideal ratio, guard nips) and 066 (power and efficiency, "never infer load rating from power alone").
- `development/MECHANICS-001.md` item 058 (drum and crank ideal relation, no lifting or stored energy loads).
- **No web lookups were made in this run. No standard (ISO, ANSI, DIN, RMA, ASME B29) was read.** Belt friction coefficients, leather working stresses, chain and clutch design rules are from general knowledge and are marked.

## 20. Open [UNVERIFIED] items and reviewer flags

Flag first for the reviewer: rim-speed limits and the 20 m/s belt limit (warning 4, section 4.1); chain and clutch torque margins (sections 8, 10); the working stresses of leather and rope (sections 4.5, 6); and the claim that a laced joint keeps 50 to 60 % of belt strength. Also: friction coefficients (leather 0.3, canvas 0.25, rope 0.5, clutch lining 0.15 to 0.3); belt density 1000 kg/m³; slip of 1 to 3 %; minimum wrap of 120°; minimum pulley diameter of 30 belt thicknesses; crown of 1 mm per 100 mm; face width allowance; deflection of 16 mm per metre; scarf length of 10 to 15 times thickness; lacing hole pattern; minimum chain sprocket of 17 teeth; chain sag of 2 %; sprocket alignment of 1 mm per 100 mm; chain stretch of 2 %; hand-made chain limit of 0.5 m/s; cone angle above 8°; clutch rating margin of twice; coupling flexible allowance of 0.1 mm per 100 mm; the bending-load stiffness of 2 × 10⁶ N/m; efficiencies 0.95, 0.90 and 0.98; cold limit of −20 °C for leather and rubber; dust ignition by belts.

## 21. Not covered and sent elsewhere

Gears and gear trains (ch 7); screw threads and screw-cut lathe drive gearing (ch 8); lathe belts and cone pulleys on a lathe headstock (ch 9); water-wheel drive trains (A05 ch 2); electric motors and starting (D04 ch 7); vehicle clutches and brakes (D07); machine log and fault-finding method (ch 12).

Chapter status: complete draft, written 2026-12-05 by task T5. Not specialist-reviewed.
