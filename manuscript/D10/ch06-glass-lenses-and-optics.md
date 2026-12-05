# D10 Chapter 6. Glass, lenses and optics: lens and mirror arithmetic, lens grinding and polishing, magnifiers, telescopes

Volume D10, Advanced scientific instrumentation and research. Status: DONE (manuscript chapter, complete draft). Verification level: draft, calculation-checked; library and manuscript notes read in the repository; no lens has been ground, no telescope built and no optical test run for this text. Scripts: `calc/ch06_calc.py` (output `calc/ch06_calc.out.txt`). Every procedure is untried and must be tested and corrected by the builder. Any number not computed by the script or traced to a named source is marked [UNVERIFIED].

## 1. Purpose and when to use this chapter

Use this chapter to get seeing instruments from glass: to sort and use salvaged lenses, to do the arithmetic that predicts what a lens or mirror will do, to grind and polish a simple lens if none can be salvaged, and to build hand magnifiers, a refracting telescope and the lens set that ch 7 (microscopy) needs. It lets a workshop, school or clinic:

1. measure the focal length and power of any salvaged lens or spectacle and sort them into a labelled set;
2. use the thin-lens formula, magnification and the telescope and microscope formulas to choose lenses before building;
3. grind, polish and test a simple lens or mirror blank by hand, with the right abrasives in the right order;
4. build a magnifier stand, a two-lens telescope and a bead lens, and say what each can and cannot show;
5. do all of it without eye injury, glass cuts or lung damage from dust.

A04 ch 3 gives glass itself (salvage, density test, annealing, remelting); A07 ch 1 gives the doubt arithmetic; D10 ch 5 gives the budget and the notebook; this chapter gives the optics. Germ-theory use of the microscope is in D10 ch 7 and A03.

Read D10 ch 1 (safety), ch 4 (length standards and the register) and ch 5 (uncertainty and notebook) first. Ch 4 supplies the rods that measure focal lengths; ch 5 tells you how to write the doubt.

## 2. Warnings first

1. **Never look at the Sun through any optical instrument, however brief.** A telescope, binocular, magnifier, camera lens or even a spectacle lens focuses sunlight on the retina and can destroy a patch of it in a fraction of a second, painlessly. A 50 mm lens collects 1.96 W of sunlight (script section 8, at 1000 W/m^2 [UNVERIFIED]); a 1 mm exit pupil from a 50 mm telescope at 50x still carries that power into one eye. The library survey chapter gives the same rule (`central-alberta-library/v07-c01-mathematics-measurement-pass4-addendum.md`: never through a sight, tube, glass lens or mirror). Observe the Sun only by projection onto a card, with your back to the Sun and the instrument pointed by its shadow (section 14), and cap or strap the finder and eyepiece when not in use.
2. **A lens in sunlight starts fires.** A 50 mm lens focuses 1.96 W into a spot a few millimetres across; paper, dry grass and wood ignite. Never leave a lens, bottle, water jar or round bead on a sill or in grass in sun. Cap lenses in storage.
3. **Eye protection for all grinding, cutting and breaking of glass.** Chips and abrasive slurry fly. Wear goggles or a face shield (D10 ch 1; D05 ch 1). Do not rub eyes with gloved or abrasive-covered hands; the flush station and water are at hand before work starts (D10 ch 1 first aid).
4. **Glass dust and abrasives injure lungs.** Silica (sand, quartz) and glass dust cause lung disease after long exposure. Grind wet, always, so no dust is raised; wipe up with a damp cloth, never sweep or blow dry; wear a dust mask or cloth over the nose and mouth at any time when the slurry is dry or being cleaned; never eat, drink or smoke at the grinding bench (D02 ch 2 dust warning and silica rule; D10 ch 1; D05 ch 1 warning 5 on lapping compounds that may contain lead or silica).
5. **Unknown abrasive and polish.** Salvaged emery, rouge, cerium oxide, tin oxide and lapping compounds may contain lead, arsenic or other toxic components [UNVERIFIED for salvaged lots]. Label every jar; wash hands before eating; keep slurry and rinse water away from drains, wells and gardens; do not breathe fumes if a compound is heated.
6. **Cut and chip hazards.** Broken lens and mirror edges are razor-sharp and hard to see. Pick up fragments with damp paper or tongs; keep a labelled puncture-proof waste container (D10 ch 1).
7. **Heat and cold.** Do not heat glass quickly or put cold glass in a hot kiln (A04 ch 3 section 11: tolerable shock for flawed glass is only about 6 K [UNVERIFIED]); let cold glass warm slowly indoors.
8. **Mercury and chemical silvering are poison.** Make mirrors by polishing metal or by salvage (section 12.4); do not silver glass without a ventilated place, gloves and D02 hazard rules.
9. **Handle polished glass by the edge.** Skin acids etch it over weeks.
10. **A wrong magnification misleads.** in an optical test misleads a clinician.** A magnifier used to read a drug label, a skin lesion or a microscope slide must be checked by the tests of section 15 and recorded; do not diagnose from an instrument whose magnification and distortion are unknown (D03 for clinical use).

## 3. Principles

1. **A lens bends light at two curved surfaces.** Thick in the middle converges light; thin in the middle spreads it. Ordinary glass has index about 1.5 [UNVERIFIED].
2. **Focal length sorts lenses.** A positive lens brings parallel light to a point at f behind it. Power in dioptres is 1000 over f in mm: 500 mm is 2 D, 250 mm 4 D, 50 mm 20 D.
3. **Thin-lens formula.** 1/f = 1/u + 1/v, magnification minus v over u (script section 1). An object at 2f gives a life-size inverted image at 2f; inside f the lens is a magnifier (virtual, upright, enlarged).
4. **Magnification is not resolution.** Beyond the lens's resolving power you get only a bigger blur; useful magnification is 500 to 1000 times the numerical aperture (library `v09-c04-medical-technology-pass3-addendum.md` section P3.6.1).
5. **A telescope gathers light and increases angle.** Magnification is fo over fe; light gathered goes as the objective area.
6. **A single glass lens has colour and shape errors.** Long focal ratios (f/15 and above) hide both [UNVERIFIED rule].
7. **A good surface is accurate to a fraction of a wavelength.** Light is about 0.55 micrometre; a quarter wave is 0.14 micrometre; one wavelength is good enough for a magnifier or small telescope (script section 12).
8. **Grinding is controlled scratching.** Each grade leaves pits about half its grain size deep; the next must remove three times that depth (script section 11).

## 4. Prerequisites and materials

Prerequisites. D10 ch 1, ch 4 and ch 5; A04 ch 3 (glass, annealing, salvage); A04 ch 2 (metal for tools and cells); A07 ch 1 (readings and error); D05 ch 3 (flat plates by three-plate lapping, and abrasives with oil, which is the technique used for lens tools; D05 ch 3 section on flatness); D02 ch 2 (dust and silica safety).

Materials, for a bench able to sort lenses, grind one lens or mirror and build a telescope:

| Item | Quantity | Notes and substitutions |
|---|---|---|
| Salvaged lenses (spectacles, hand lenses, binocular and camera lenses, magnifiers) | as many as possible | Section 6; keep every lens whole (library v04-c03; A04 ch 3 section 11). |
| Salvaged glass discs (window, plate, bottle base) for blanks and tools | 6 | Flat, at least 5 mm thick, 50 to 100 mm across; plate glass better than window glass. |
| Abrasives: sand, emery, silicon carbide or crushed quartz, in 4 or more grades | about 100 g per grade | Wash and settle to sort sizes (section 8.2); labelled jars; see warning 5. |
| Polishing material: red iron oxide (rouge), cerium oxide, tin oxide, or fine ash | about 20 g | Pitch or wax lap (section 8.5). |
| Pitch, beeswax, rosin or a mixture | 200 g | For lap and cement; heated carefully (D10 ch 1 fire rules). |
| Tube and cell material (card, wood, brass), stops | as needed | Blacken inside with soot and oil. |
| Ruler, vernier, 2 m tape, window and distant object | from ch 4 | For focal-length tests. |
| Goggles, dust mask or cloth, gloves, tongs, water, sponge, rags | per worker | Section 2; wet grinding. |
| Notebook and register | from ch 5 | Section 17. |

Units. Millimetre (mm), metre (m), dioptre (D, one over metres), micrometre (um), degree and minute of arc, power or magnification (x), f-ratio (f/number: focal length over aperture), numerical aperture (NA).

## 5. Condition tiers

- **Standard**: a sorted, labelled lens set; a bench with an abrasive series and a tool; a pitch lap for polishing; a two-lens telescope on a stand; a simple microscope stand; test benches for focal length and surface; a register.
- **Resource-constrained**: salvaged lenses sorted by projection of a window; a magnifier tube; a telescope built from two spectacle lenses; abrasive from sorted sand; polish by fine felt and rouge.
- **Emergency**: sort the lenses; use a spectacle as a magnifier; use water drops in a pinhole as a coarse bead lens; no grinding; mount lenses in a card tube.
- **Last resort**: pinhole and shadow instruments; a glass of water as a coarse lens; no precise optical work. Do not attempt to look at the Sun.

## 6. Method in one page

1. Sort every salvaged lens by sign and power (section 7).
2. Compute what lens pair you need (section 10 and 11) before cutting or grinding.
3. Choose salvaged lenses first. Grind only if no suitable lens exists (section 8).
4. Grind with wet abrasive in order of grade, testing the curve at each step; polish with rouge on pitch.
5. Test the surface and the focal length (section 15) and write them in the register.
6. Build the tube, mount lenses with stops, blacken the inside, and test on a distant tree line or an indoor target; never on the Sun.
7. Record the instrument ID, power, uncertainty and the date in the register (ch 5).

## 7. Sorting salvaged lenses

### 7.1 Positive or negative

Hold a lens at arm's length and look at a distant object through it while moving the lens sideways. If the object seems to move the opposite way to the lens, the lens is positive (converging); if it moves the same way, it is negative. A positive lens will also form an image of a window on a card; a negative will not. Thick in the middle means positive.

### 7.2 Focal length by an image of a window

Hold the lens in front of a card in a room with a window across the room. Move the lens until the image of the window is sharp on the card. If the window is more than 20 m away the distance from lens to card is almost f. Measure it with a ruler. For a closer object, use f = u v / (u + v) (script section 12): for u = 20 m and v = 100.5 mm, f = 99.998 mm, so a 20 m object is good to 0.5 percent for f = 100 mm, but a 2 m object gives 5 percent error and needs the formula.

Table 1 (script section 14): image distance of a distant window against power, with f in mm and power in dioptres:

| f (mm) | 1000 | 500 | 333 | 250 | 200 | 100 | 50 |
|---|---|---|---|---|---|---|---|
| Power (D) | 1.0 | 2.0 | 3.0 | 4.0 | 5.0 | 10.0 | 20.0 |

Repeat three times and average (D10 ch 5 section 9.1). The measurement doubt is about 1 to 2 mm in f for a careful bench [UNVERIFIED]; write it with the value.

### 7.3 Two-position method (precision)

Put a lit object (a window frame in daylight or a masked lamp; no open flame near pitch or paper) and a card a fixed distance D apart (D more than 4f). A lens can then form a sharp image in two positions a distance d apart, and f = (D^2 minus d^2) / (4 D) (script section 12: for D = 1000 mm and d = 200 mm, f = 240.0 mm). This method does not need the lens centre position and is good to better than 1 percent when D is at least 5f.

### 7.4 Negative lenses

Pair with a stronger positive lens of known power and measure the pair; for lenses in contact the powers add, so the negative power is the pair's minus the positive's.

### 7.5 Spectacle lenses and dioptres

Reading glasses are single positive lenses, roughly +1 to +3.5 D [from library `v09-c04-medical-technology-pass3-addendum.md`, P3.6.5]. Note on a correction: that library section calls a +3.5 D reading glass "a ready-made 3 to 4 times magnifier". Script section 15 shows that a lens of power P viewed at 250 mm gives P/4 times: +3.5 D gives 0.88 times, and a 4 times magnifier needs +16 D (f 62 mm). The library figure appears to be in error, and the arithmetic of this chapter should be preferred [UNVERIFIED pending specialist check]; strong reading glasses are a magnifier only in the sense that they let a long-sighted eye focus close. Sort spectacle lenses by dioptre into a labelled box (section 17); do not give a patient a lens for vision correction on the strength of the numbers alone (D03 and library v09-c04 treat this as medical technology).

## 8. Lens and mirror arithmetic

### 8.1 Thin lens: images and magnification

Script section 1 gives worked values for a lens of f = 100 mm: an object 1000 mm away gives an image at 111.1 mm (magnification 0.111, inverted, reduced); 300 mm gives 150 mm (0.5); 200 mm gives 200 mm (1.0); 150 mm gives 300 mm (magnification 2.0). For f = 250 mm and u = 150 mm (inside f) the image is virtual at 375 mm on the same side and magnified 2.5 times. Use these as checks on your own bench numbers before trusting a lens.

### 8.2 Lensmaker's equation: choosing radii

For a thin lens of index n with surface radii R1 and R2, 1/f = (n minus 1)(1/R1 minus 1/R2). For a symmetric double-convex lens f = R / (2 (n minus 1)); for a plano-convex lens f = R / (n minus 1). Script section 2 for n = 1.52: f = 100 mm needs R = 104 mm (double-convex) or 52 mm (plano-convex); f = 250 mm needs R = 260 or 130 mm; f = 1000 mm needs R = 1040 or 520 mm. For n = 1.5 the symmetric double-convex f equals R; for n = 1.45 it is 1.11 R and for n = 1.6 it is 0.83 R. The index of salvaged glass is not known to better than 0.02 without a test [UNVERIFIED]; so grind, then measure f, then adjust (section 13).

### 8.3 Sag: how deep to grind

For radius R over an aperture of radius r the sag (the depth of the curve) is s = R minus the square root of (R^2 minus r^2), close to r^2 / (2 R) (script section 10): R = 100 mm over 25 mm gives 0.784 mm; R = 150 mm over 50 mm gives 2.098 mm; R = 300 mm over 50 mm gives 1.043 mm; R = 500 mm over 60 mm gives 0.901 mm. The volume of glass to remove (a spherical cap) is V = pi s (3 r^2 + s^2) / 6: 193 mm3 (0.48 g) for the first and 1025 mm3 (2.56 g at 2.5 g/cm3 [UNVERIFIED density of salvaged glass; see A04 ch 3 density test]) for R = 300 mm over 50 mm. A weighed removal is a progress gauge: weigh the blank before and after.

### 8.4 Mirror arithmetic

A concave mirror has f = R / 2. Script section 9 gives the sphere-to-parabola sag difference as 0.19 micrometre for a 100 mm mirror at f/8, 0.29 micrometre for 150 mm at f/8 and 1.56 micrometre for 200 mm at f/5. With a quarter wave at 0.14 micrometre, a hand-ground sphere of f/8 or slower serves a small reflector; f/5 above about 150 mm needs a parabolic figure [UNVERIFIED rule].

### 8.5 Ball lens

A glass ball of diameter D and index n has f = n D / (4 (n minus 1)) from its centre, 0.75 D for n = 1.5 (library `v09-c04-medical-technology-pass3-addendum.md`, correction C12; script section 4). Magnification at 250 mm is about 250 / f: 167 times for 2 mm, 333 for 1 mm, 667 for 0.5 mm (theory only; the library gives a real ceiling of 250 to 300 times [UNCERTAIN]). Working distance is f minus D / 2: 0.50, 0.25 and 0.125 mm. Start with a 2 mm ball.

## 9. Magnifiers

### 9.1 The simple magnifier

An object inside the focal length of a positive lens gives an upright, enlarged virtual image. With the image at infinity the magnification is 250 / f (f in mm); with the image at the near point (250 mm) it is 250 / f plus 1 (script section 3):

| f (mm) | Power (D) | M (image at infinity) | M (image at 250 mm) |
|---|---|---|---|
| 100 | 10 | 2.5 | 3.5 |
| 50 | 20 | 5 | 6 |
| 25 | 40 | 10 | 11 |
| 12.5 | 80 | 20 | 21 |
| 10 | 100 | 25 | 26 |
| 5 | 200 | 50 | 51 |

A reading glass of +3.5 D is 0.88 times, which is not a magnifier (section 7.5). Use f of 25 to 50 mm for 5 to 10 times, with the lens close to the eye.

### 9.2 Magnifier stand

Mount the lens in a card or wood cell on a stiff arm so that it sits at a fixed height above the specimen (f for an image at infinity, a little less for a near image; check on a ruled scale). Light the specimen from the side or above with a mirror or white card, and hood the lens against stray light.

### 9.3 The field

Field diameter is FN divided by objective magnification; for FN 18 mm (library P3.6.1) it is 4.5 mm at 4 times, 1.8 mm at 10 times, 0.45 mm at 40 times and 0.18 mm at 100 times (script section 7).

## 10. Refracting telescope

### 10.1 Layout and arithmetic

A two-positive-lens telescope has an objective of focal length fo and an eyepiece of focal length fe. Magnification is fo / fe; the tube length is fo plus fe; the exit pupil is the objective diameter D divided by the magnification; and the field of view is the eyepiece apparent field (about 50 degrees [UNVERIFIED]) divided by the magnification. The image is inverted. Script section 5:

| fo (mm) | fe (mm) | D (mm) | Magnification | Tube (mm) | Exit pupil (mm) | f-ratio |
|---|---|---|---|---|---|---|
| 1000 | 25 | 50 | 40 | 1025 | 1.25 | 20 |
| 1000 | 12.5 | 50 | 80 | 1012.5 | 0.62 | 20 |
| 600 | 40 | 50 | 15 | 640 | 3.33 | 12 |
| 1500 | 25 | 60 | 60 | 1525 | 1.00 | 25 |
| 500 | 10 | 40 | 50 | 510 | 0.80 | 12.5 |

The usual limit is about 2 times magnification per millimetre of aperture (100 times for 50 mm) [UNVERIFIED rule], and the resolution limit, the Dawes limit, is 116 / D arc-seconds for D in mm: 2.3 arc-seconds for 50 mm [UNVERIFIED formula]. The eye's own pupil is about 7 mm in the dark [UNVERIFIED], so an exit pupil over 7 mm wastes light. Light gathering relative to the eye is (D / 7)^2: 12.8 times for 25 mm, 51 for 50 mm, 204 for 100 mm.

### 10.2 Galilean telescope (upright image)

A positive objective of f 300 mm and a negative eyepiece of f minus 60 mm give 5 times in a tube of 240 mm (script section 5); the image is upright, the field small. Use for land viewing.

### 10.3 Building

1. Choose an objective of f 600 to 1500 mm and diameter 30 to 60 mm and an eyepiece of f 12 to 40 mm from the sorted set.
2. Make a main tube of length fo plus fe with a sliding inner tube for focus; blacken inside.
3. Mount the objective in a cell with a stop of about 80 percent of its diameter; add card baffles every 150 to 200 mm; fit a dew cap.
4. Build a firm tripod or fork mount with a slow-motion screw; shake is the largest cause of poor viewing.
5. Test on a distant tree line or building, then the night sky; never on the Sun. Fit caps and label the tube "NEVER LOOK AT THE SUN".

### 10.4 Colour

A singlet's colour focal spread is about f / V, V near 60 for crown glass [UNVERIFIED]: 16.7 mm at f = 1000 mm, 33 mm for V = 30 (script section 13). A long f-ratio (f/20) keeps the halo small; stop down if it is bright.

## 11. Microscope arithmetic (for ch 7)

### 11.1 Compound microscope

Total magnification is the objective magnification times the eyepiece magnification. With a nominal tube length of 160 mm, the objective magnification is 160 divided by its focal length and the eyepiece magnification 250 divided by its focal length (script section 6): f 16 mm with f 25 mm gives 10 times 10 = 100 times; f 4 mm with f 25 mm gives 40 times 10 = 400 times; f 4 mm with f 12.5 mm gives 40 times 20 = 800 times [UNVERIFIED 160 mm convention].

### 11.2 Resolution

The smallest separable detail is 0.61 times the wavelength divided by the numerical aperture (script section 6, wavelength 0.55 micrometre): NA 0.10 gives 3.35 micrometres; 0.25 gives 1.34; 0.65 gives 0.52; 1.25 (oil immersion) gives 0.27. A single bead of 1 mm in air, whose NA is at most about 0.5, resolves about 0.67 micrometre in theory, which is not reached in practice [UNVERIFIED].

### 11.3 Useful magnification

500 to 1000 times NA (library P3.6.1): NA 0.25 supports 125 to 250 times, NA 0.65 supports 325 to 650 times; beyond that the image only blurs.

### 11.4 Measuring in the field of view

Calibrate an eyepiece graticule or a grid by a ruled stage scale: if 100 graticule divisions cover 0.74 mm of the stage scale (example data; script section 7), one division is 7.4 micrometres at that objective. Recalibrate for each objective and write it in the register (ch 5).

## 12. Grinding and polishing a lens or mirror

Grinding is hazardous and slow. Salvage a lens first. If none is suitable, or if a particular focal length is needed, grind by the following procedure; it is untried and the figures are recalled, not tested [UNVERIFIED].

### 12.1 Principle

Two glass discs rubbed together with wet abrasive between them wear each other into matching spheres: the top disc becomes concave and the bottom disc convex when the top one is moved over the bottom in overlapping strokes with rotation of both (mirror method; recalled from amateur telescope practice, not read from a source here [UNVERIFIED]). The depth of curve depends on the length and form of the stroke and on the length of grinding; the radius is measured after each stage. For a lens, both surfaces are ground, and each lens needs a tool of the right radius. An alternative for a lens of small size is to grind the blank in a concave metal cup (brass or bronze) fed with abrasive, or to shape a ball in a drilled stone.

### 12.2 Abrasive series

Sort sand or crushed abrasive by washing: stir in water, let the coarse settle for 5 s, pour the cloudy water into a second jar and let it settle 1 minute, and so on; each jar holds a finer grade. Typical grades and pit depths (script section 11; all grain sizes and pit depths [UNVERIFIED]):

| Stage | Grain (um) | Pit depth (um) | Next stage must remove (um) | Time at 5 um/min |
|---|---|---|---|---|
| Coarse (80 grit) | 180 | 90 | 270 | 54 min |
| 120 grit | 125 | 60 | 180 | 36 min |
| 220 grit | 63 | 30 | 90 | 18 min |
| 400 grit | 23 | 12 | 36 | 7.2 min |
| 600 grit or fine emery | 15 | 7 | 21 | 4.2 min |
| Polish (rouge, cerium oxide) | 1 | 0.3 | at least 1 | hours |

The grind rate of 5 micrometres per minute is an assumption; measure your own with a test disc and weighing (section 8.3), so that timing is not a guess. For a lens whose sag is about 1 mm, the 80 grit stage does most of the removal.

### 12.3 Steps

1. Choose and clean two discs; mark the lens blank "L" and the tool "T"; chamfer the edges with a stone to stop chips.
2. Calculate the sag needed for the radius (section 8.3).
3. Wet the tool, add a teaspoon of the coarse grade and a little water; place the blank on top; push with overlapping strokes of one third of the diameter, rotating the blank and walking round the tool. Keep the stroke wet; add abrasive every 2 to 3 minutes; the slurry grows grey and fine.
4. Every 15 minutes wash the discs and measure the sag with a straightedge and a feeler, or with a spherometer (three legs and a centre gauge; a vernier or screw gauge from D05 ch 3); stop at the desired sag and move to the next grade.
5. Wash discs and hands completely between grades; a single grain of coarse abrasive scratches the whole finer stage. Use clean water, a separate cloth and a covered work area.
6. After the finest grade the surface is a uniform matt grey with no pits visible with a magnifier.
7. Polish: make a lap of pitch or wax on the tool; press it with the blank to take a form; apply rouge and water; polish with short strokes for several hours until the surface is clear and no grey remains under a magnifier. Warm the pitch only gently; fires from heated pitch are a hazard (D10 ch 1).
8. Test (section 15). Adjust the figure by changing the stroke and the pressure; do not hurry. Long strokes make the edge fall away; short strokes in the middle build it up [UNVERIFIED qualitative rules].
9. Centre and edge: grind the rim round on a wet stone until it runs true, check centring against a dot, blacken the rim.

### 12.4 Time, waste and mirrors

For a 50 mm lens of R = 300 mm expect days of work: about 3 hours at the coarse stage and 6 to 20 hours of polishing [UNVERIFIED]. Strain waste water; bury the settled slurry rather than rinse it into a drain (warning 5). A metal mirror needs casting and polishing skill beyond this chapter [UNVERIFIED]; salvage glass mirrors and cut them only with warning 6 in mind; chemical silvering is not described here.

## 13. Adjusting the focal length

If the measured f is longer than the target the curve is too shallow: continue at the current grade to deepen it. If f is shorter, the curve is too deep and the blank must be reground to a flatter figure with longer strokes. A change of 0.1 mm in sag at R = 300 mm over 50 mm (s = 1.043 mm) changes R, and so f, by about 10 percent (script section 10). Measure after each stage; do not guess.

## 14. Safe observation of the Sun

1. **Never look at the Sun through anything.** See warning 1.
2. **Projection.** Point the telescope toward the Sun by watching its shadow on the ground (the tube's shadow is smallest and round when pointed correctly); hold a white card 10 to 30 cm behind the eyepiece and focus the image of the Sun on it. Keep every person behind and beside the card, not looking along the tube. The image diameter from an objective of f is f times 0.00930 (0.533 degree [UNVERIFIED]): 0.93 mm for f = 100 mm, 4.65 mm for 500 mm, 9.30 mm for 1000 mm, 13.95 mm for 1500 mm (script section 8); a magnified image is larger.
3. **Pinhole camera.** A hole of 1 to 2 mm in a card casts an inverted image of the Sun, 9.3 mm across at 1 m; it is safe and needs no lens. Library `v07-c01-mathematics-measurement-pass4-addendum.md` gives the same safe method of a pinhole image on a card.
4. **Heat.** A telescope aimed at the Sun for more than a minute or two heats the eyepiece and can crack cemented lenses or burn cards; cap the objective between observations and never leave a pointed telescope unattended.
5. **Dark glass, plate or film is not a safe solar filter.** The furnace-peephole filters in `development/A04` (stage 10) are for a different hazard; use projection only.

## 15. Inspection and tests

1. **Focal length.** Three measurements of f by section 7.2 agree within 1 percent; the two-position method (section 7.3) agrees within 1 percent.
2. **Surface.** Under a magnifier a polished surface shows no pits or scratches; a Newton-rings test against a flat plate shows fewer than 3 rings across the aperture (3 fringes is about 0.83 micrometre of sag error; script section 12: each fringe is 0.275 micrometre) [UNVERIFIED acceptance].
3. **Image test.** A test card of fine lines at about 30 m (a fence or a printed page 10 m away) is resolved at the calculated limit; the image of a point source through a stopped lens is round and not elongated.
4. **Magnification.** A ruled stage scale viewed with the instrument gives the stated magnification within 5 percent (section 11.4).
5. **Labelling.** The register records ID, f, power, aperture, uncertainty and date; the tube is marked "NEVER LOOK AT THE SUN".

## 16. Failure modes and troubleshooting

| Symptom | Likely cause | Remedy |
|---|---|---|
| Image blurred at every setting | Wrong lens pair; lens not centred; dirty or fingerprint | Recompute (section 10.1); recentre; clean with soft cloth |
| Wide coloured halo | Short f-ratio; singlet | Stop down; lengthen fo; use two lenses of different glass [UNVERIFIED] |
| Image fuzzy at edges | Spherical aberration | Stop the objective; use only the central part |
| Scratches in polished lens | A coarse grain carried over | Wash everything and re-grind from the previous stage |
| Pits remain after the fine stage | Previous stage too short | Remove three times the pit depth; time the stage |
| Lens fogs in the cold | Moisture condenses | Warm slowly in a sealed bag; use a dew cap and silica or dry salt |
| Focal length differs from the calculation | Index wrong; sag wrong | Measure f; adjust (section 13) |

## 17. Register, notebook and maintenance

Extend the ch 5 register for lenses: ID, type, diameter, f, power, aperture, surface quality, date, uncertainty (ch 5 section 7.4), next check, location. Label the packet, not the glass. Store lenses capped in dry closed boxes, away from windows and sun. Clean with soft cloth, water and a drop of soap, wiping from the middle outwards, never with a dry gritty cloth. Check yearly for fungus haze (keep dry salt or silica in the box [UNVERIFIED]). A broken lens is evidence: record how, and keep the pieces for the A04 ch 3 density test.

## 18. Quick reference

| Item | Value | Where |
|---|---|---|
| Power | 1000 / f (mm) dioptres | section 7.2 |
| Thin lens | 1/f = 1/u + 1/v; m = minus v/u | section 8.1 |
| Lensmaker (n = 1.52) | double-convex R = 0.96 f; plano-convex R = 0.52 f | section 8.2 |
| Sag | s = R minus sqrt(R^2 minus r^2) | section 8.3 |
| Mirror | f = R/2 | section 8.4 |
| Ball lens | f = 0.75 D (n = 1.5) | section 8.5 |
| Magnifier | 250/f; +1 for the near point | section 9.1 |
| +3.5 D reading glass | 0.88 times, not 3 to 4 times | section 7.5 |
| Telescope | fo/fe; tube fo + fe; exit pupil D/M | section 10.1 |
| Microscope | (160/fo)(250/fe); resolution 0.61 lambda/NA | section 11 |
| Useful magnification | 500 to 1000 times NA | section 11.3 |
| Sun image | 9.3 mm per m of focal length | section 14 |
| One wavelength | 0.55 micrometre | principle 7 |
| One Newton fringe | 0.275 micrometre of sag | section 15 |
| Power collected by a 50 mm lens in sun | 1.96 W | warning 1 |
| Remove next stage | three times the pit depth | section 12.2 |

## 19. Figure list (for the illustrator)

- D10-F34: ray diagrams for a thin lens: object beyond 2f, at 2f, between f and 2f, inside f.
- D10-F35: lensmaker's picture: two radii, sag and aperture.
- D10-F36: focal length by an image of a window; the two-position method.
- D10-F38: a two-lens telescope with a tube, baffles, a cell and a dew cap.
- D10-F41: Newton rings on a test plate and what they show.

## 20. Cross-references, substitutions and sources

Cross-references: D10 ch 1 (safety, eye protection, first aid, glass waste), ch 4 (rods and registers), ch 5 (uncertainty, notebook), ch 7 (microscopy), ch 9 (spectroscopy and photography); A04 ch 3 (glass: salvage, density, annealing; lens are kept whole), A04 ch 2 (metal tools and cells); A07 ch 1 (readings and error), A07 ch 5 (surveying; solar caution); D02 ch 2 (dust, silica); D03 (clinical use of lenses); D05 ch 1 (shop safety), ch 3 (flat plates by three-plate lapping, abrasives, gauges); A03 (germ theory use).

Substitutions: horn or card for a tube; soot and oil or ink for blackening; fine ash or ground brick for rouge when no oxide is available (rubbing quality unknown) [UNVERIFIED]; a cut bottle base for a lens blank; a drop of water or oil held in a pinhole for a coarse bead.

Sources and verification status. Read in the repository on 2026-12-05: `manuscript/A04/ch03-ceramics-brick-lime-and-glass.md` (section 11: salvage, density test, thermal-shock figure, annealing; keep lenses whole); `manuscript/D05/ch03-dimensional-control-fits-and-measuring.md` (lapping safety and three-plate lapping); `manuscript/D02/ch02-safety-sites-and-leaving-the-ground-sound.md` (dust and silica rules); `central-alberta-library/v09-c04-medical-technology-pass3-addendum.md` (C12 ball-lens focal length and magnification; P3.6.1 resolution and useful magnification; P3.6.5 spectacles and magnifier claim, corrected above); `central-alberta-library/v07-c01-mathematics-measurement-pass4-addendum.md` (never look at the Sun through optics; pinhole image); `central-alberta-library/v04-c03-ceramics-brick-lime-glass.md` (keep mirrors and eyeglass lenses whole); `development/A04/A04-stage10-...-glass-...md` (dark salvaged lens as a furnace peephole filter, not a solar filter; glass salvage). No web lookup was made. Computed by `calc/ch06_calc.py`: thin-lens table, lensmaker radii, dioptres, magnifier table, ball lens, telescope and microscope tables, sags and cap volumes, abrasive stage table, Newton fringes, Sun image sizes and the +3.5 D arithmetic. Not verified: refractive index, glass density, V number, every abrasive grain size, pit depth and removal rate, the Dawes constant, the 2-times-per-millimetre rule, the 160 mm tube convention, Newton-ring acceptance, solar power, the mirror-and-lens grinding procedure and every qualitative figuring rule (recalled), the usefulness of any substitute abrasive, and every procedure (untried). The library claim about +3.5 D reading glasses conflicts with the arithmetic and is reported for correction, not silently changed. Verification level: draft, calculation-checked.

Chapter status: complete draft, written 2026-12-05 by task T6. Not specialist-reviewed.
