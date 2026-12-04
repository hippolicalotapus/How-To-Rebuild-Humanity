# Volume 10, Chapter 4 — Troubleshooting & Decision Trees

*How To Rebuild Humanity — private book. Field-service companion: symptom → likely cause → test → fix.*

*Written for central Alberta (aspen parkland, prairie, southern boreal; 650–1,000 m; winters to −30 °C and colder). Adapt for other regions. No power, internet or running water is assumed.*

---

## 0. How to use this chapter

Things break. Most failures come from a short list of causes, and most of those can be found by asking questions in a sensible order. This chapter is built for tired people under stress, so:

1. **Find the symptom** in the index below.
2. **Follow the tree.** Answer each question YES or NO and follow the arrow.
3. **Do the cheapest, safest test first.** Never start with the dramatic fix.
4. **Change one thing at a time**, and write down what you changed. If you change three things and it works, you have learned nothing.
5. **Follow the link** (`→ v02-c06` etc.) to the chapter that explains the fix in full.
6. **Safety flags** are marked `[!]`. Do not skip them.
7. **Uncertainty flags** are marked `[?]` where the right answer depends on local conditions and you must test rather than trust this book.
8. **Stop rule.** If a tree sends you to "get skilled help" and nobody skilled exists, do the safest supportive thing, write down what you saw, and keep watching. Do not escalate to a risky improvised fix just because the tree ran out.

**Chapter code key (canonical, matches 00-front-matter):** v01 = first response (c01 threat/72 hours, **c01 water = `v01-c01-water.md`**, c02 shelter, c03 fire, c04 first aid, c05 foraging, c06 navigation/90 days); v02 = food; v03 = health and sanitation; v04 = crafts and materials; v05 = energy, engines, transport, **c06 communications**; v06 = building, masonry, roofs, **wells/pumps/irrigation (c04)**, roads/bridges/mills (c05), **settlement planning and fire safety (c06)**; v07 = science, records; v08 = society; v09 = advanced technology (c04 medical technology; there is **no separate pharmacy chapter**); v10 = timelines and references.

*Numbering warning:* older chapters sometimes cite "Vol 1 Ch 2 = water" or "Vol 9 Ch 5 = medicines". Those are wrong. Use the map above. When you copy a link from this book into your own notes, copy the file name too.

### Index of trees

| # | Symptom | Section |
|---|---|---|
| 1 | Water will not clear / smells / tastes wrong | §1 |
| 2 | Fire will not light or will not hold; stove smokes | §2 |
| 3 | Crops failing | §3 |
| 4 | Sick or injured animals | §4 |
| 5 | Infected wound | §5 |
| 6 | Engine will not start or run | §6 |
| 7 | Bricks / pottery crack | §7 |
| 8 | Forge too cool / metal will not work | §8 |
| 9 | Radio or electrical circuit silent | §9 |
| 10 | Community conflict | §10 |
| 11 | Food shortage | §11 |
| 12 | Extras: food spoiling, roof leaks, sickness outbreak, battery dead, mill stalled, tools | §12 |
| 13 | General method: when no tree fits | §13 |
| 14 | Quick-reference "If X then Y" sheet | §14 |
| 15 | Uncertainty, limits, cross-reference map | §15 |
| 16 | Well, pump, cistern, dugout, dam and irrigation problems *(new in pass 2)* | §16 |
| 17 | Cold house: heat, drafts, frost, ice dams, roof overload, chimney fire, carbon monoxide *(new)* | §17 |
| 18 | Wildfire, structure fire, flood, blizzard: emergency decision trees *(new)* | §18 |
| 19 | Frozen pipes, pumps, barrels, troughs *(new)* | §19 |
| 20 | Communications failures: signals, courier, radio, printing *(new)* | §20 |
| 21 | Medical technology failures: sterilizing, fever, microscope, urine tests, transfusion, anesthesia *(new)* | §21 |
| 22 | Fever, diarrhoea, breathing trouble: bedside triage *(new)* | §22 |
| 23 | Walls, masonry and earth building failures *(new)* | §23 |
| 24 | Salvaged equipment will not work *(new)* | §24 |
| 25 | Grain, hay and storage hazards: heating, dust, gas, bins *(new)* | §25 |
| 26 | Settlement-level failures: sanitation, water, work, morale *(new)* | §26 |
| 27 | Worked examples (three full diagnoses) *(new)* | §27 |
| 28 | Cross-reference map (updated) and Local Troubleshooting Log template | §28 |

---

## 1. WATER WILL NOT CLEAR (or smells/tastes wrong)

**Principle:** *clear* does not mean *safe*. Clarity is about particles; safety is about germs and chemicals. Always do both: clarify first, then disinfect. Disinfection works much better on clear water. See → v01-c01-water (finding, purifying, storing, wells), v03-c02 (sanitation), v03-c01 (infection/hygiene).

### 1.1 Tree: cloudy water

```
START: Water is cloudy / muddy
  |
  +-- Has it been left to sit undisturbed 12-24 h?
  |     NO  -> Let it settle in a tall container, then pour/ladle off the top
  |            without stirring the bottom. Re-check. 
  |     YES -> still cloudy?
  |
  +-- Pass through cloth folded 4+ layers (tightly woven)? 
  |     Still cloudy -> go to FILTER step
  |
  +-- Is the cloudiness FINE CLAY (stays cloudy for days)?
  |     YES -> Use a coagulant (alum if you have/made it; crushed
  |            moringa seed [?] where the plant grows - see 1.2). 
  |            Stir fast 1 min, slow 5-10 min, let settle 1-2 h, decant.
  |     NO  -> go to FILTER step
  |
  +-- FILTER: build a layered sand filter (see 1.3).
  |
  +-- Clear now?  YES -> DISINFECT (boil / solar / chlorine) -> Section 1.4
  |               NO  -> Repeat coagulation + filter on the filtered water;
  |                      or choose a different source (see 1.5)
```

### 1.2 Coagulation notes

- **Alum (aluminium sulfate):** usually 1/4 to 1/2 level teaspoon per 10 litres [?] — test with a small jar first; too much leaves a bitter taste and is wasteful. Source: old stores, water-treatment supplies, or pickling alum.
- **Crushed moringa seed:** documented in several regions as a natural coagulant; effectiveness varies by species and dose [?]. Test in a jar. (Moringa does not grow in Alberta; this is only for travellers or salvaged seed.)
- **Wood ash / lye water: do not use as a coagulant.** *(Pass 1 listed it as a last resort; withdrawn.)* Lye is caustic, the dose is unpredictable, and strongly alkaline water burns the mouth and gut. If a soapy, slippery feel appears, you have made it worse: discard and start again.
- Always **settle, then decant**; coagulants don't remove germs.
- **Snow-melt and spring-runoff water** is often cloudy with silt and can carry animal waste from the whole catchment. Treat it as surface water: settle, filter, disinfect (→ v06-c04 §7.3).

### 1.3 Sand filter — troubleshooting

A working slow sand filter, top to bottom: 5-10 cm standing water, 60-100 cm fine clean sand, 10-15 cm fine gravel, 10-15 cm coarse gravel, outlet at the bottom. See → v01-c01-water and v03-c02.

| Symptom | Cause | Fix |
|---|---|---|
| Filtered water still cloudy at first | New filter not "ripened" | Run to waste for 1-2 weeks, or at least days; use only clear pre-settled water |
| Flow slows to a trickle | Top layer clogged by mud/algae | Scrape the top 1-2 cm of sand off and wash it; re-start |
| Water smells of rot after filter | Filter left dry/stagnant, or too much organic load | Pre-settle; keep water standing above sand; scrape top layer |
| Flow is too fast, water not clear | Sand too coarse, channel through bed | Replace with finer sand; make bed deeper; slow the outlet |
| Sand is dirty from the start | Sand not washed | Wash sand until rinse water runs clear |
| Filter froze and cracked in winter | Standing water in an unprotected bed | Bring indoors, bury below frost, or use only May-October (§19) |

**[!] A sand filter does not make water safe to drink by itself.** It lowers germs a lot (properly ripened slow sand filters are well-documented to reduce them substantially) but you must still disinfect.

### 1.4 Disinfection tree

```
Water is CLEAR. Which method do I have?
  |
  +-- Fuel and a pot?  -> Bring to a full rolling boil. 
  |        Boil 1 min (3 min at high altitude, above ~2,000 m). Cool covered.
  |        (Alberta lowlands and parkland are below this; 1 min is fine, 3 min is safer.)
  |
  +-- Sunny day, clear plastic/glass bottles (PET), water not cloudy?
  |        -> SODIS: fill bottles, lay on a reflective/dark surface in full sun
  |           6 h (bright sun) or 2 days (overcast). Water must be clear.
  |           [?] Weak in the Alberta winter sun and near-useless below freezing.
  |
  +-- Chlorine bleach (unscented, fresh)? 
  |        -> check strength on label. Typical household bleach ~5%:
  |           CLEAR, WARM water: 2 drops per litre, wait 30 min.
  |           CLOUDY water, or water colder than about 5 C: 4 drops per litre,
  |           wait 60 min (settle and filter first; cold slows the kill).
  |           Should smell faintly of chlorine after waiting; if no smell, add the
  |           same dose again and wait another 15-30 min.
  |           [?] Old bleach loses strength - dose up by check-smell method.
  |        (Other bleach strengths in this book: 0.5% for spills and surfaces, 
  |         0.05% for routine hand/utensil rinses. Never mix bleach with 
  |         ammonia, vinegar or other cleaners. [!])
  |
  +-- None of these?  -> Dig a seep well by a stream (ground is a natural filter), 
           still boil/solar/chlorinate as soon as any option is found.
```

### 1.5 Water smells or tastes wrong

| Smell / taste | Likely cause | Action |
|---|---|---|
| Rotten egg | Sulfur bacteria / stagnation | Aerate (pour between containers), then boil; usually harmless but unpleasant. **[!] In a closed well or cistern, rotten-egg smell may mean hydrogen sulphide gas: do not enter (→ §16.8)** |
| Earthy / musty | Algae / soil compounds | Filter through charcoal (see v05-c02 for charcoal), boil |
| Chemical, oily, "gasoline", sweet | Contamination upstream | **[!] Do not drink.** Change source. Boiling does not remove chemicals |
| Salty | Brackish / tidal / seawater, or a saline slough | Distill (solar still or pot-and-cloth distiller); never drink salt water; do not irrigate with it (→ v06-c04 §10.6) |
| Metallic/bitter | Metal pipes, mine drainage | Change source if possible; test on animals/plants is NOT a safe test |
| Dead animal upstream | Obvious contamination | Move source; disinfect; do not use for days |
| Green scum, paint-like film, blue-green clumps (summer, ponds) | Blue-green algae toxins | **[!] Do not drink or boil-and-drink; boiling does not remove the toxin. Use another source (→ v01-c01-water, v06-c04 §8.3)** |
| Water rust-coloured or black after a pump is rebuilt | Iron/manganese from new pipe, or stirred sediment | Pump to waste until clear; settle and filter; usually harmless; disinfect |

**Decision: abandon the source?** If the water has a sheen, dead fish/animals appear, you see foam without cause, or neighbours with the same source are sick → change source and see → v03-c02.

---

## 2. FIRE WILL NOT LIGHT / WILL NOT HOLD

Fire needs **heat + fuel + air** (the fire triangle). Every failure is a shortage of one. See → v01-c03 (fire), v05-c02 (fuel and charcoal).

### 2.1 Fire will not light

```
START: Spark/ember but no flame
  |
  +-- Is the tinder bone-dry and fluffy (fine, hair-like)?
  |     NO  -> Replace. Sources: inner bark shreds, dry grass heads, 
  |            birch bark, cattail fluff, char cloth, fatwood shavings, 
  |            dry dead twigs from inside a thicket or under a rock overhang. 
  |            Dry it on your body/inside clothes 20 min if damp.
  |     YES -> next
  |
  +-- Is the tinder bundle LOOSE enough for air to reach the ember?
  |     NO  -> Fluff it; make a bird's-nest shape; blow gently from the 
  |            side, not smothering.
  |     YES -> next
  |
  +-- Did you gather ALL your fuel BEFORE lighting (tinder, pencil-thin kindling, 
  |   thumb-thick sticks, wrist-thick wood)?
  |     NO  -> Stop. Gather it. Fire eats fuel faster than you can fetch it.
  |     YES -> next
  |
  +-- Is the ground/wood wet or is wind/rain killing flame?
  |     YES -> Build a raised platform of sticks/bark; shelter from wind and 
  |            rain (body, tarp, rock, trench-fire); split wet logs to use dry 
  |            heartwood; shave "feather sticks".
  |     NO  -> next
  |
  +-- Ignition method failing? (see 2.2)
```

### 2.2 Ignition method troubleshooting

| Method | Common failure | Fix |
|---|---|---|
| Matches/lighters | Wet, struck wrong, empty | Dry in clothing; use striker strip dry; tip lighters to check fuel; scrape flint wheel |
| Flint and steel | Weak sparks, tinder not catching | Strike glancing blow with sharp edge; char cloth is the key — make it (see below); keep it in a tin |
| Magnesium/ferro rod | Sparks fall off | Scrape coating; hold rod close to tinder; strike *toward* the tinder pile with the steel moving |
| Bow drill | No smoke / no ember | Wood too damp or wrong (use soft, dry, non-resinous: willow, cottonwood, cedar, yucca, etc. [?] varies by region; in Alberta try dry aspen, poplar, willow or cottonwood root); socket too slippery; notch not cut (cut a pie wedge so dust piles up); bow too slack; practise rhythm |
| Hand drill | No ember | Dry spindle (e.g. mullein stalk, yucca, cattail, etc. [?]); more downward pressure; hands back to the bottom each run; patience |
| Lens / mirror / glass | No focus | Needs bright direct sun and dark, fine tinder; tilt to find the smallest bright spot; hold still |
| Fire plough/saw | Dust won't smoulder | Dry softwood; push harder and quicker |
| Battery & steel wool | Short circuit not heating | Use fine steel wool (grade 0000) and a charged battery with enough current. **[!] Do not do this with a large battery bank or car battery near fuel; a shorted battery heats and can burst** |

**Char cloth** (best reusable ember catcher): cotton fabric heated without air (in a tin with a small hole) until it stops smoking; it turns black and catches a spark very easily. See → v01-c03.

### 2.3 Fire lights but will not hold (dies)

```
START: Burns for a few minutes then goes out
  |
  +-- Smoky, sputtering, no flame? 
  |     -> Fuel too wet or green.  Split it, dry near the fire, use smaller 
  |        pieces; add dry kindling.
  |
  +-- Fire collapsed on itself?
  |     -> Build structure that lets air in underneath:
  |        teepee (fast, bright), log cabin (long-lasting), star (feed
  |        the ends in), or lean-to.  Leave gaps. Don't pack.
  |
  +-- Burns well while you tend it, dies at night?
  |     -> Use big logs, bank with ash, place larger pieces across, use
  |        "coal bed + big log" method. Carry embers in a bark/clay pot with
  |        punky wood (or in dry moss/dung in a container) [?].
  |
  +-- Rain / snow killing it?
  |     -> Cover; build a platform; make the fire under an overhang with
  |        safe distance; use wind-break reflector wall.
  |
  +-- Cooking fire flaring and scorching food?
        -> You want COALS, not flame. Let it burn down, rake coals to 
           one side.
```

**[!] Fire safety:** keep fire away from your shelter's roof/walls; clear a bare-earth ring; never leave unattended; keep water or sand nearby; never burn fuel in a sealed room — **carbon monoxide kills silently** (see → v01-c02, v05-c02 for ventilation and stove design, and §17.7 here).

### 2.4 Stove or hearth smokes into the room

| Cause | Fix |
|---|---|
| Chimney too short or blocked | Raise chimney above roof ridge; clean soot/nests |
| No air inlet | Open a low vent or window crack so the fire can draw (a tight winter house starves the stove: → v06-c03 §8.5) |
| Wind downdraught | Add a chimney cap/hood; move opening away from wind |
| Wet fuel | Burn seasoned wood only (dry 6-12 months [?]) |
| Cold flue | Warm the flue with a rolled burning paper/straw before lighting |
| Flue too wide | Narrow it; good draw needs a reasonably sized flue for the fire |
| Chimney top iced or snow-capped | Clear it from a safe position; check after every storm; **a blocked chimney means smoke and CO indoors: put the fire out and ventilate first (§17.7)** |

### 2.5 Charcoal burn failing (kiln/clamp) → see v05-c02

| Symptom | Cause | Fix |
|---|---|---|
| Mound burns to ash | Too much air | Seal air holes with damp earth; control draught |
| Raw wood left | Too little heat/time | Slower, longer burn; seal later; check smoke colour (thick white = steam/water; thin blue = char forming) |
| Collapse of mound | Uneven stacking | Stack tightly, avoid voids |
| Fire escapes the clamp into grass or bush | No cleared ring, wind, dry spring or late summer | 30 m bare ring, no burns in wind or fire bans (→ v06-c06 §12); never leave a burn unattended |

---

## 3. CROPS FAILING

See → v02-c01 (gardening, seeds), v02-c02 (grains/field crops), v02-c06 (soil, permaculture), v07-c04 (biology/ecology), v07-c05 (weather/calendar), v06-c04 §10 (irrigation).

### 3.1 First triage: *when* and *where* does it fail?

```
START: Crop is failing
  |
  +-- Seeds did not come up? ---------------------------> 3.2
  +-- Seedlings came up and then died/wilted? ----------> 3.3
  +-- Plants growing but yellow/pale/stunted? ----------> 3.4
  +-- Leaves spotted, moldy, curled, eaten? ------------> 3.5
  +-- Plants fine, but little/no fruit or grain? -------> 3.6
  +-- Whole field affected, or only patches? 
        Whole field -> weather, soil, or seed
        Patches     -> drainage, pests, compaction, disease, previous use of that spot
```

**Alberta calendar anchor:** use **about 20 May as the last spring frost** and plant tender crops (beans, squash, tomatoes, corn) after **1 June**; roughly 100 frost-free days is normal [?]. Several older chapters give slightly different dates; this is the working figure from v10-c02. A frost after planting is the most common cause of "whole garden blackened overnight": see 3.7.

### 3.2 Seeds did not come up

| Check | Test | Fix |
|---|---|---|
| Seed dead/old | Germination test: 10 seeds in damp paper towel/cloth, warm place, count sprouts after 5-10 days. <5/10 = poor | Sow thicker, or get new seed. Seed that fails the test is not worth planting |
| Sown too deep | Dig up and look | Rule of thumb: depth about 2-3x the seed's width; tiny seeds on the surface pressed in |
| Too cold/hot | Soil thermometer or hand-feel | Wait for correct soil temperature for that crop (see v02-c01) |
| Dry or soaked | Dig 5 cm | Water steadily; improve drainage |
| Crust formed on soil | Surface is hard | Cover with thin straw; water gently |
| Eaten (birds, mice, insects) | Look for scratches, disturbed soil | Cover, scare, trap, plant more |
| Damping-off (rotted at soil line) | Seedlings collapse, stem pinched and dark | Space them; sow in clean, well-drained soil; don't overwater; ventilate |

### 3.3 Seedlings wilt or die

```
Wilting in the heat of day, recovering by evening?
   YES -> Normal mid-day stress; water deeply in morning; shade cloth in heat waves.
   NO  -> Still wilted in the morning?
            Soil dry?    YES -> Water deeply; mulch.
            Soil soaked? YES -> Root rot / lack of oxygen: drain, raise bed, stop watering.
            Stem chewed or cut at soil? -> Cutworms: collar stem with paper/can ring, dig for grubs.
            Roots eaten/tunneled? -> grubs, voles; dig and inspect, trap.
            Roots hairy-gall lumps? -> nematodes [?]; rotate crop, add compost, grow marigolds [?].
            White salt crust on soil, plants stunted despite watering? -> salt: see 3.8.
```

### 3.4 Yellow, pale or stunted growth (nutrition clues)

| What you see | Probable cause | Fix |
|---|---|---|
| Older (lower) leaves yellow first, whole plant pale | Nitrogen shortage | Compost, manure (aged), urine diluted 1:10 [?] (only on soil, not edible leaves close to harvest, see v03-c02 for safety), legume rotation/green manure (beans, clover, vetch) |
| Purplish leaves, slow growth | Phosphorus shortage or cold soil | Bone meal, wood ash (small), warm soil, wait |
| Leaf edges brown/scorched | Potassium shortage, or salt/over-fertilising | Wood ash (sparing), compost; flush with water if salty |
| Young leaves yellow, veins green | Iron shortage, often high pH soil | Add compost, acidic mulch; avoid excess ash/lime |
| Everything yellow in waterlogged soil | Roots drowned | Drain |
| Stunted despite food | Compaction | Loosen soil deeply with a fork; add organic matter |
| Soil is a hardpan or sour | Test pH if you can | See v02-c06 |

**Soil jar test** (cheap, reliable): fill a jar one-third with soil, add water, shake, let settle. Sand sinks in about a minute, silt after hours, clay stays suspended longest. Proportions tell you texture; see → v02-c06.

### 3.5 Leaves spotted, moldy, curled or eaten

```
Holes in leaves? 
   Visible insects/slugs -> hand-pick at dawn/dusk; traps (beer/sugar-water dish for slugs); 
                            soapy water spray (mild soap + water) [?] test on one leaf first.
   Holes but nothing seen -> Check at night with a lamp.
White powder on leaves? -> Powdery mildew: more air flow, water at soil level (not leaves), 
                           remove worst leaves, milk/water spray (1:9) [?] 
Dark spots with yellow rings, spreading in damp weather? -> Blight/fungus: remove and 
                           BURN infected plants (don't compost), do not plant that family 
                           there for 3+ years.
Sticky leaves, curled, ants walking? -> Aphids: rinse with water jet, soapy spray, encourage 
                           ladybirds, ants will be farming them.
Mosaic/mottled leaves, stunted? -> Virus: remove plant; control aphids; don't save its seed.
```

### 3.6 Plants fine, but no harvest

| Cause | Check | Fix |
|---|---|---|
| Too much nitrogen | Lush leaves, few flowers | Stop feeding nitrogen; add phosphorus/potassium (ash, bone) |
| No pollination | Flowers drop, no insects | Hand-pollinate (brush from male to female flower, squash family), plant flowers, keep hives (see v02-c05) |
| Too hot/cold at flowering | Weather record | Shade, row cover, adjust planting dates (v07-c05) |
| Wrong day-length/variety | Crop bolts or never sets | Choose adapted varieties; plant earlier/later |
| Overcrowding | Plants shading each other | Thin; trellis |
| Water stress at flowering | Cracked soil | Mulch, deep water (potatoes at flowering/tuber set, cereals at stem-extension and heading: → v06-c04 §10.2) |

### 3.7 Whole-field failure checklist (grain)

```
Entire grain field failing?
  |
  +-- Late frost/drought/flood?  -> Weather loss. Re-sow a fast crop (buckwheat, millet [?], 
  |                                 turnips, beans) if season allows. Record it; see v07-c05.
  +-- Rust/smut/ergot visible?   -> **[!] Ergot** (dark purple-black hard grains replacing 
  |                                 seeds in rye and other grains) is poisonous. Do NOT eat 
  |                                 or feed to animals. Pick out and burn; rotate crops; 
  |                                 clean seed with a salt-water float test (ergot floats). 
  |                                 See v02-c02.
  +-- Birds/rodents?             -> Scare, harvest promptly, protect stores (v02-c03).
  +-- Weeds smothering?          -> Weed early; hoe; mulch; sow denser; crop rotation.
  +-- Seed was poor?             -> Germination test next year; save seed from best plants only.
```

**Decision rule — replant or give up?** If the loss occurs when at least ~60% of the growing season remains, replant a quick crop. Otherwise, protect what's left and shift to storage and food-shortage tactics (§11).

**Frost-killed garden (blackened, water-soaked leaves the morning after a cold night):** potatoes, beans, squash and tomatoes blackened but with growing points still alive at the base may regrow in 1-2 weeks; cut off dead tops, keep watered, and decide after 10 days. Onions, carrots, beets, peas and cabbage family usually survive light frost. Re-sow beans, radishes and greens if before about 1 July [?].

### 3.8 Salt, waterlogging and irrigation damage

| Symptom | Cause | Fix |
|---|---|---|
| White crust on soil, leaf-tip burn, patchy stunting | Salt from evaporating irrigation or from a saline slough/well | Stop using that water; leach with clean rain or good water (deep, less often); add organic matter; plant salt-tolerant crops (barley, beets) [?] (→ v06-c04 §10.6) |
| Yellowing after heavy irrigation, soil sour-smelling | Waterlogged roots | Drain; water deeper but less often; raise beds |
| Crop wilts although you watered | Shallow watering only wetting the top, or salt | Dig 10 cm and look; water deeper; check for crust |

---

## 4. SICK OR INJURED ANIMALS

See → v02-c05 (livestock), v07-c04 (germ theory and ecology). **If you can reach a veterinarian or experienced stockman, do.** Zoonotic disease (spreads to humans) is real: wash hands, wear gloves where possible, and avoid contact with animal fluids.

### 4.1 First look (any species)

```
Animal off its feed/water, dull, isolated?
  |
  +-- 1. ISOLATE it from the herd (downwind, own water bucket).
  +-- 2. Take notes: appetite, water, droppings, nose/eyes, breathing, gait, temperature if you can.
  +-- 3. Check for the "big four": heat/cold stress, bloat, poisoning, injury.
  +-- 4. Then look for infection signs (fever, discharge, swelling) and parasites.
```

**Approximate normal rectal temperatures [?]:** cattle ~38-39.3 °C; sheep/goat ~38.5-40 °C; pig ~38-39.5 °C; horse ~37.5-38.5 °C; chicken ~40.5-42 °C (not usually taken). Check local references if available.

### 4.2 Symptom table

| Symptom | Likely causes | What to do | Danger level |
|---|---|---|---|
| Swollen left flank (ruminants), restless, distress | **Bloat** (gas) | Walk the animal; stand it with front end uphill; drench with oil (cooking oil ~ 250-500 ml cattle [?]) or soapy water; in severe, life-threatening cases a trocar/knife puncture on the left flank by someone who knows how | **Emergency** |
| Diarrhoea, watery | Parasites, diet change, infection, coccidiosis (young) | Clean water, rest; electrolyte (water + salt + sugar); remove from wet pasture; isolate; deworm if worms confirmed | Moderate to high in young |
| Coughing, nasal discharge | Respiratory infection, dust, damp housing | Dry, ventilated shelter (not draughty); isolate; improve hay quality (**check for mouldy hay: §25.3**) | Moderate |
| Limping, hoof hot/smelly | Foot rot, abscess, stone bruise | Clean and trim hoof; keep dry; remove all dead tissue; clean wounds; keep out of mud. **Copper sulfate ("bluestone") footbaths are toxic to sheep and goats if swallowed or used strong: do not use. A zinc sulfate footbath is the traditional alternative [?]; test on one animal and keep animals from drinking it.** | Moderate |
| Pale gums/eyelids, weak, "bottle jaw" (swelling under chin) | Heavy worm burden (esp. barber pole worm in sheep/goats) | Deworm; rotate pasture; improve feed; consider herbal options (v03-c03) with caution [?] | **High** |
| Sudden death, no symptoms | Poisoning, anthrax, clostridial disease, lightning | **[!] Do NOT open the carcass if anthrax is suspected** (dark blood not clotting, swelling, rapid death). Burn or deeply bury unopened with lime; avoid contact. Report to the community | **Emergency** |
| Staggering, foaming, aggression | Poison, rabies, metabolic | **[!] Rabies:** avoid saliva contact; if a human is bitten, wash with soap and water for 15 min immediately, see v01-c04 and v03-c01 | **Emergency** |
| Mastitis (hot hard udder, clots in milk) | Bacterial infection | Milk out frequently (strip the quarter), warm compress, clean teats; discard milk (do not drink) from the affected quarter; separate | High |
| Hens: sudden egg drop, mites, lice | Stress, lice, mites, poor diet | Dust-bath with wood ash/sand, clean the coop, calcium (crushed eggshell), warmth, darkness changes | Moderate |
| Hens: respiratory sounds, swollen eyes | Respiratory disease | Isolate; ventilate; often infectious — cull badly sick birds | High |
| Lameness/stiff after calving | Milk fever (low calcium) | Emergency: if you have no calcium supply, support and warm; seek experienced help | **Emergency** |
| Difficulty giving birth (>1 h hard straining without progress) | Malposition | Wash hands/arms, lubricate (oil), gently feel for the correct position (two front feet and nose first); if you've never done it, get an experienced neighbor — see v02-c05 | **Emergency** |
| Maggots in a wound (fly strike) | Neglected wound | Clip wool/hair, flush with clean water, pick out maggots, clean well, protect | High in warm weather |
| Scratching, hair loss | Mange mites, lice, ringworm | Isolate; treat according to cause; sulfur/oil traditional options [?]; wash your hands | Moderate |
| Frozen ears, teats or combs in a cold snap; shivering, huddled, slow to rise | Cold stress, no windbreak, wet coat, too little feed | Dry draught-free shelter, extra feed (cold burns calories), clean water not ice, bedding; warm slowly, do not rub frostbitten tissue | Moderate to high |
| Won't drink in winter, dull, dry droppings | Frozen or too-cold water | Open the trough ice daily or bring water from a trickle/heated barn (→ §19.4) | Moderate |

### 4.3 Decision: treat, isolate, cull?

```
Is the animal suffering with no real chance of recovery? 
   YES -> A quick humane end is a kindness. Do it swiftly, correctly (see v02-c05). 
          Do NOT eat an animal that died of unknown illness or showed signs of anthrax/rabies/poisoning.
   NO  -> Is the disease contagious?
            YES -> Isolate. Cull the worst early if the herd is at risk. Disinfect (hot water, 
                   lye, sun, lime [?]). No new animals for 30 days quarantine.
            NO  -> Treat supportively: shelter, clean water, nutrition, warmth.
```

**Food-safety rule:** Cook meat thoroughly (core temperature that no longer shows pink juices; **74 °C** is the working figure used in this book for poultry and pork, 70 °C+ for other meats; older chapters say 71 °C: use 74 °C to be safe). Never eat the meat of an animal that died unexpectedly of illness. Do not drink raw milk from sick animals; boil/pasteurise milk if unsure (see v02-c03, v02-c04).

---

## 5. INFECTED WOUND

See → v01-c04 (first aid/trauma), v03-c01 (infection/hygiene), v03-c03 (herbal medicine), v03-c05 (dentistry, surgery, chronic), v09-c04 §2 (antimicrobials you can use without antibiotics).

**[!] Infection is the biggest preventable killer after the first days.** Early cleaning is more important than any "medicine."

### 5.1 Is it infected or just inflamed?

| Sign | Normal healing (first 1-3 days) | Infection warning |
|---|---|---|
| Redness | Narrow pink rim around edges | Spreading redness, red streaks toward the body |
| Swelling | Mild | Increasing, tense, hard |
| Pain | Gradually reduces | Increasing, throbbing after day 2-3 |
| Heat | Slightly warm | Hot to the touch |
| Discharge | Clear/pale yellow thin fluid | Thick yellow/green pus, bad smell |
| Body | Feel okay | **Fever, chills, fast heart rate, weakness** |

### 5.2 Decision tree

```
START: Wound looks wrong
  |
  +-- Any red streaks running up the limb, or confusion, fever > 38.5 C (101 F),
  |   shaking chills, rapid heartbeat, spreading rapidly in hours?
  |     YES -> **[!] SYSTEMIC INFECTION / SEPSIS RISK.** Treat as an emergency: 
  |            open and drain the wound, clean thoroughly, keep limb elevated and still, 
  |            push fluids, warm; use any antibiotics available (see v03-c03 and v09-c04 §2 for 
  |            what can be made and what cannot; doses come from the package label or a 
  |            trained person, not from this book). Seek the most skilled help possible. 
  |            Watch every hour.
  |     NO  -> next
  |
  +-- Wound has a foreign body (splinter, dirt, cloth, glass, thorn)?
  |     YES -> Remove with cleaned tweezers/needle; irrigate.
  |     NO  -> next
  |
  +-- Is there a pocket of pus (swollen, fluctuant, "soft in middle")?
  |     YES -> ABSCESS: needs drainage. Warm compresses 4x/day to bring it to a head. 
  |            If it won't drain: sterilized (boiled/flamed and cooled) sharp blade, 
  |            open at lowest point, let all pus out, flush, pack loosely with clean 
  |            cloth wick, change daily until clean and granulating (pink, bumpy tissue).
  |     NO  -> next
  |
  +-- Wound is dirty, deep, or from animal/human bite? 
  |     YES -> **[!] High risk:** Do not close. Wash heavily for 10-15 min with clean water, 
  |            soap if available; remove dead tissue; leave open (heals from the bottom up); 
  |            bite wounds get infected very often. Consider rabies/tetanus risk (see 5.4).
  |     NO  -> Mild: clean, cover, change daily; check again in 12-24 h.
```

### 5.3 Cleaning method (works in all cases)

1. Wash your own hands (soap and clean water, or ash/sand scrub then rinse).
2. **Irrigate** the wound with lots of clean (boiled and cooled, or at least clear and known-safe) water. Pressure helps: use a pierced bottle or syringe. Several liters for a dirty wound is not too many.
3. Remove obvious dirt and dead tissue with clean tweezers/blade.
4. **Do not** pack soil, dung, cobwebs, or unknown plants into wounds. (Honey is an old, documented dressing with reasonable evidence for some wounds; use clean, raw/medical-grade, a thin layer under a clean cover [?]. **Never put honey in an infant's mouth (under 12 months); on an infant wound, use it only on skilled advice [?]. Sugar paste is the alternative: v09-c04 §2.2.**)
5. Cover with clean (boiled/sun-dried/ironed) cloth. Change daily, or earlier when soaked.
6. Keep elevated and rested.

**Antiseptics from the book** (see v03-c01, v03-c03, v04-c06, v09-c04 §2.2):
- Boiled-cooled salt water (about 1 teaspoon salt per 500 ml / a tasting-like-tears solution) for irrigation.
- Diluted vinegar, diluted alcohol, honey, sugar, and soap and water are options with varying strength [?].
- Strong disinfectants (bleach, strong alcohol, iodine) damage healthy tissue; use dilute or on intact skin/instruments rather than packed deep in wounds.
- **Wound disinfectant myths to avoid:** urine, spider webs, mud, tobacco, raw garlic packed deep. Not recommended. **Wild maggots from rotting meat are not sterile and can carry tetanus: do not use.**

### 5.4 Tetanus, gangrene and other big dangers

| Danger | Signs | What to do |
|---|---|---|
| **Tetanus** | Jaw stiffness ("lockjaw"), muscle spasms, 3-21 days after a dirty wound | **[!] Emergency.** Prevention is cleaning and any surviving vaccine (use expired tetanus vaccine rather than none: v09-c04 §3.6). Supportive care: quiet, dark, dim, protect airway; treatment beyond that is hard without modern medicine. |
| **Gas gangrene** | Severe pain out of proportion, dark skin, blisters, crackling under the skin, foul smell | **[!] Emergency.** Open and clean widely, remove dead tissue; amputation may be the only life-saving option; see v03-c05. |
| **Rabies** | Animal bite plus later hydrophobia/agitation | Wash bite immediately and extensively (15 minutes, soap and water); this is nearly always fatal once symptoms begin; see v03-c01. |
| **Necrotizing infection** | Rapid spread, pain, dusky skin | Same as above; time matters. |

### 5.5 Not healing after 2 weeks?

```
Wound not closing after 2 weeks?
  |
  +-- Still has foreign body/dead bone/dead tissue? -> Find and remove (sinus that keeps draining)
  +-- Poor nutrition (protein, vitamin C, zinc)? -> Improve diet: eggs, meat, beans, greens, fruit
  +-- Diabetes/poor circulation (feet, legs)? -> see v03-c05
  +-- Wound constantly rubbed or wet? -> offload, keep dry, support
  +-- Smoking, severe stress? -> reduce
  +-- Unusual lump, non-healing sore at old site? -> may be something else; seek help
```

---

## 6. ENGINE WON'T START (or won't run)

See → v05-c04 (engines and machines), v05-c02 (fuels), v05-c03 (electricity/batteries), v09-c02 (steel and machine tools), v09-c06 (salvage and reverse engineering).

**[!] Safety first:** never run an engine in a closed space (carbon monoxide); no smoking near fuel; ground and disconnect the battery before welding or heavy electrical work; fuel is flammable and vapor is explosive.

### 6.1 The four needs of an internal combustion engine: **FUEL, AIR, SPARK (or compression heat for diesel), COMPRESSION.**

```
START: Engine won't start
  |
  +-- Does it TURN OVER (crank) when you try?
  |     NO  -> Go to 6.2 (no crank)
  |     YES -> next
  |
  +-- Is there FUEL in the tank, and is it GOOD?
  |     Smell/look: old fuel smells varnish-like, dark, has water or sludge.
  |     NO/BAD -> Drain; fresh fuel; clean tank and filter. 
  |               Water in fuel: let it settle (water sinks), drain the bottom.
  |     YES -> next
  |
  +-- Is the fuel REACHING the engine? (Open fuel tap, loosen line, look for flow.)
  |     NO  -> Blocked tap/line/filter/vent? Clear it. Tank cap vent blocked (vacuum)? Open cap.
  |     YES -> next
  |
  +-- GASOLINE engine: is there SPARK?
  |     Remove plug, lay it on the cylinder metal (grounded), crank, watch for blue-white spark. 
  |     [!] Do this away from spilled fuel and fuel vapour.
  |     NO SPARK -> Clean/dry plug, set gap (about 0.6-0.8 mm typical [?]), check coil/wires/
  |                 kill switch, condenser/points (older engines: clean and re-gap), 
  |                 magnet and flywheel.
  |     SPARK OK -> next
  |
  +-- DIESEL engine: is fuel injected, and glow/preheat OK? 
  |     Cold start aid? Bleed air from fuel system. Check filter, injectors [?].
  |
  +-- Engine FLOODED? (strong fuel smell, wet plug)
  |     YES -> Close choke, open throttle, crank several times, dry plug.
  |
  +-- Compression OK? (Hand-turn: should feel firm resistance every cycle.)
        NO -> Worn rings, burnt valve, head gasket; see engine rebuild notes in v05-c04.
```

### 6.2 No crank (starter/battery)

| Cause | Test | Fix |
|---|---|---|
| Dead battery | Lights dim, no click | Charge; jump-start with a good battery; crank-start/bump-start if possible (manual, in gear on downhill slope, clutch release) |
| Loose or corroded terminals | Look for white/green crust | Clean to bright metal; tighten |
| Cold-thickened oil and weak battery (−20 °C and below) | Slow groan, then nothing | Warm the battery and engine (insulated shed, a covered warm-stove trick done **safely away from fuel and with no open flame near the fuel system**), thin oil, charge battery indoors, then try again [?] |
| Seized engine | Won't turn by hand | **Do not force.** Remove plugs, put oil in cylinders, wait, turn gently; water/rust inside may mean a rebuild |
| Starter fault | Click-click or silent | Tap starter lightly; check connections; bypass relay [?] |
| Hand-crank engines | Flywheel hard | Decompression lever; warm oil; correct technique |

### 6.3 Starts but dies / runs rough

| Symptom | Likely cause | Fix |
|---|---|---|
| Starts, dies in seconds | Fuel starved, choke wrong, air leak | Clean carburetor jets; check choke; check intake gasket |
| Runs, won't idle | Dirty carb, air leak, wrong mixture | Clean; adjust idle |
| Misfire / stumbles | Fouled plug, water in fuel, weak spark | Replace/clean plug; drain fuel |
| Black smoke | Too rich | Clean air filter; adjust mixture |
| Blue smoke | Burning oil | Worn rings/valve seals; reduce oil level, repair |
| White smoke/steam | Coolant leak, water in fuel | Check head gasket, fuel |
| Overheats | No coolant, blocked radiator, stuck thermostat, slipping fan belt | Stop, let cool (**[!] do not open a hot radiator cap**), add coolant slowly to a warm engine, clear fins/hose |
| Knocking | Wrong fuel octane, over-advanced timing, carbon, low oil | Reduce load; correct timing; cleaner fuel |
| Loses power under load | Clogged air or fuel filter, weak fuel, worn parts | Service filters, replace fuel |
| Hard to start only when cold | Choke/fuel quality | Warm intake, richer mixture. **Starter fluid (ether-type spray) is a last resort: it is extremely flammable, can wreck an engine if overused, must never be used with glow plugs or intake heaters, and the vapour is not safe to breathe.** Never use it near open flame [?] |

### 6.4 Stored fuel: the long-term problem

Gasoline degrades in months (gum and varnish; plan on roughly 3-12 months in plain tanks and longer if sealed and cool, with sources disagreeing [?]); diesel degrades slower but grows microbial growth when wet. Strategies, see → v05-c02:
- Filter every fuel through cloth/felt before use.
- Keep tanks full and sealed; keep water out.
- Mix fresh with old (and watch for gummy deposits).
- Consider alternatives: ethanol (distilled), wood gas (gasifier), charcoal, biodiesel. Convert only with a working understanding of your engine; see v05-c04.

### 6.5 Non-engine "machine won't work" quick tree

```
Machine fails -> Is it POWER (energy in), TRANSMISSION (belts/gears), or TOOL (output)?
  Power:  engine/water/wind/human?  Check the supply first.
  Transmission:  slipping belt (tighten, rosin), broken keyway/pin, stripped gear (replace, 
                 re-cut, or re-pin), seized bearing (grease, replace).
  Tool:  dull blade, jammed feed, wrong speed.
Lubricate. Tighten. Clean. Replace the weakest cheap part first.
```

**[!] Grinding wheels and grindstones:** never run a stone faster than its rated speed, and do not stand in line with it when starting it. v09-c02 §6.5 now limits a 40 cm stone to about 300 rpm; if a stone wobbles, cracks or rings dull when tapped, stop and replace it.

---

## 7. BRICKS (OR POTTERY) CRACK

See → v04-c03 (ceramics, brick, lime, glass).

### 7.1 When did it crack?

```
START: Cracks
  |
  +-- While DRYING (before firing)? -> 7.2
  +-- During FIRING (heard "ping", or opened kiln to cracked pieces)? -> 7.3
  +-- After firing, in USE (heat/cold cycles, frost)? -> 7.4
  +-- In a built WALL or structure? -> 7.5 (and §23)
```

### 7.2 Cracks while drying

| Symptom | Cause | Fix |
|---|---|---|
| Fine surface cracks (crazing) | Dried too fast, too wet clay | Dry slowly in shade, covered, out of draught and sun |
| Deep cracks across | Too much shrinkage: clay too fat (very plastic) | Add temper (grog = crushed fired ceramic, clean sand, or chopped straw for bricks) |
| Cracks at corners/handles/joins | Uneven thickness; poor joining | Keep thickness uniform; score and slip joints; dry handle with piece |
| Warping | Uneven drying | Turn regularly; support; cover the dry side |

**Plasticity test:** roll a pencil-thick rope of clay and wrap it around your finger. If it cracks badly: lean/sandy; add clay. If it's slimy and sticky and cracks on drying: fat; add sand/grog. Make **test tiles** and dry/fire them before committing.

### 7.3 Cracks or explosions during firing

| Symptom | Cause | Fix |
|---|---|---|
| Pops and shattered pieces | **Steam**: pieces not bone dry or too thick | Dry fully (feel them: cool/damp = not dry; hold to cheek); smoke-pre-heat slowly (below boiling, hours) |
| Cracking at 573 °C (quartz inversion) | Heating or cooling too fast through that range | Slow down through ~500-600 °C, both up and down [?] |
| Cracks on cooling | Opened kiln hot | Cool slowly and keep kiln closed until nearly cold (hand-warm) |
| Piece blown apart; lime "spalling" later | Lime/limestone particles in clay (turn to quicklime, then slake and expand) | Remove limestone pebbles by sieving/crushing very fine; test tiles; soak a fired test piece in water for a day to see "lime blowing" |
| Bloating/bubbles | Overfired, trapped gas | Lower peak temperature, longer soak |
| Slumping / melting | Overfired | Lower temp; use more refractory clay |
| Soft, powdery bricks | Underfired | Fire hotter/longer; target colour: orange-red to buff; sound: a good brick rings when tapped |

**Firing schedule (general, vary by clay):** warm slowly for hours (smoking, water-smoking), steady rise to red heat (~600 °C), then bring to a bright orange (~900-1,000 °C [?] for common earthenware/brick) and soak, then cool slowly. See v04-c03 for kiln building and temperature judgment by color.

**[!] Lime handling reminder:** when slaking quicklime, **add lime to water, never water onto a pile of lime**; wear eye protection and gloves. Older chapters disagree on this; this is the safe rule (→ v04-c03).

### 7.4 Cracks in use

| Symptom | Cause | Fix |
|---|---|---|
| Pot cracks on stove | Thermal shock | Heat gradually; coarse-tempered clay (more grog) is more shock resistant |
| Frost damage to bricks | Under-fired, porous bricks absorb water that freezes | Fire harder; protect walls with a cap, lime render and good foundation; keep dry |
| Leaks | Under-fired or too porous | Glaze (v04-c03), seal with fat/oil/resin, re-fire |

### 7.5 Cracks in walls

```
Crack in a brick/mud/stone wall?
  |
  +-- Hairline, stable, vertical shrinkage? -> Cosmetic; fill with lime or clay mortar.
  +-- Diagonal crack widening upward from a corner/opening? -> Foundation settlement. 
  |      Check drainage; support, underpin; add buttress; don't ignore.
  +-- Horizontal crack mid-wall, wall bulging? -> Wall pushed out (roof thrust, flood, 
  |      lack of ties). **[!] Risk of collapse:** evacuate and prop; add ties/buttress/tie beam.
  +-- Cracks following mortar joints, mortar powdery? -> Mortar failure: lime too weak or 
         sand dirty. Rake out, repoint with proper lime mortar (v04-c03).
```

---

## 8. FORGE TOO COOL / METAL WILL NOT WORK

See → v04-c02 (blacksmithing, metallurgy), v05-c02 (charcoal and fuel), v09-c02 (steel and machine tools).

**[!] Safety:** eye protection (a dark glass or shaded lens where possible), no loose clothing, tie hair back, leather apron, keep water for burns, ventilated space (forge gases include CO). Hot metal looks cold quickly; do not touch dark-looking metal. **Water and molten metal never mix: keep moulds, ladles and metal bone dry (→ §20.9).**

### 8.1 Tree: forge can't get iron hot enough

```
START: Iron won't reach orange/yellow
  |
  +-- Is the fuel RIGHT?
  |     Charcoal or good coke: yes.  Green wood / damp charcoal / dusty fines / low-grade coal 
  |     with much clinker: poor.  -> Use good, dry, hardwood charcoal in lumps ~ walnut-size.
  |
  +-- Is the AIR enough? (Blast: bellows, hand crank blower, fan.)
  |     Fire glows dull red even with fuel -> not enough air.
  |     Check: leaks in the bellows/leather, blocked or burnt-out tuyere (air nozzle), 
  |     tuyere too far from fire, wind in wrong direction.  
  |     Fix: repair bellows valves; tighten; enlarge nozzle slightly; place tuyere ~ 10-15 cm 
  |     under the fire [?]; deeper fire bed.
  |
  +-- Is the FIRE SIZE correct?
  |     Too shallow -> metal loses heat to the air. Build a deep bed with the work buried 
  |     in the center of the hot coals, covered above with fuel (a "hood" of coal/charcoal).
  |
  +-- Is there CLINKER blocking air?
  |     YES -> Remove the glassy slag lump from the bottom of the fire (poke with rake/poker). 
  |
  +-- Is the work being heated in a draught or too small a volume?
        Shield it; use a ring of bricks/clay to build a wall to retain heat.
```

### 8.2 Estimating metal temperature by colour (for iron/steel)

Colours are approximate, and depend on ambient light (do this in subdued light):

| Colour | Approx. temp [?] | Use |
|---|---|---|
| Faint red (in dark) | ~480-550 °C | Too cold to work |
| Dull cherry red | ~700-750 °C | Steel hardening begins around here (see 8.5) |
| Bright cherry/orange | ~850-950 °C | Bending, light forging |
| Orange-yellow | ~1000-1100 °C | Normal forging heat |
| Yellow-white | ~1150-1250 °C | Forge welding range begins (clean, fluxed) |
| Sparkling white | >1300 °C | **BURNING:** metal is damaged (sparks like fireworks), crumbly: cut off and discard |

### 8.3 Metal cracks or is hard to forge

| Symptom | Cause | Fix |
|---|---|---|
| Cracks at the edge when hammered | Too cold, or high-carbon/high-sulfur metal | Work hotter, hit lighter; reheat more often |
| Falls apart / "red short" | Sulfur-rich iron breaks when hot | Use better iron; forge more gently at lower heat (**[?]** depends on your ore/iron) |
| Brittle when cold ("cold short") | Phosphorus-rich iron | Forge hot; avoid cold bending; select a better ore |
| Surface layer flakes (scale) | Normal; heavy scale from overheating | Brush; reduce time at high heat |
| Weld won't take | Scale/dirt, too cool, no flux | Clean to bright metal, heat to yellow-white, use borax or sand flux, hit quick and firmly |
| Blade bends instead of cutting | Too soft: low carbon | Carburize/case-harden (v04-c02), or use higher carbon stock (springs, files) |
| Blade snaps | Too hard/not tempered, or quenched too hot | Temper (reheat gently to straw-brown to blue range) after quench [?] |
| Warps in quench | Uneven heating/entry | Plunge point first, vertical or edge-first; keep it moving in the liquid |

### 8.4 Quench and temper tree (carbon steel tools)

```
Do you have STEEL (not wrought iron)? Test: spark test, or file-hardness test, or try quench a 
small scrap piece and see if file skates (hard) or bites (soft).
  |
  +-- Heat to non-magnetic (a magnet no longer sticks: ~ 725-770 °C, dull-to-bright cherry red). 
  +-- Quench: water (fast, riskier cracks) or oil (gentler). 
  +-- Check: file skates? YES -> hard. 
  +-- TEMPER IMMEDIATELY: polish a spot bright; heat gently (not directly in flame) until 
  |   color appears: pale straw (~ 220 °C) very hard; brown/purple (~ 260-280 °C) tough (chisels); 
  |   blue (~ 300 °C) springy [?]. Cool.
  +-- Not hard enough after quench? -> carbon too low; try again hotter/faster, or case-harden.
  +-- Cracked in quench? -> too hot, too fast, sharp internal corners; use oil, preheat, round corners.
```

**[!] Quench-oil fire:** oil flares when a hot piece goes in. Use a deep, narrow metal container with a lid beside you, no oil spill on the floor, and never quench in a container with a plastic or wooden bottom. Do not use used engine oil with unknown contaminants indoors [?].

### 8.5 Forge fuel and blast quick fixes

| Problem | Fix |
|---|---|
| Fire burns out of control | Reduce blast; wet down edges; pack coal/charcoal |
| Excess smoke | Coal needs coking first: burn the coal edge, push it into centre |
| Charcoal burns away too quickly | Less air, bigger lumps, deeper fire |
| Bellows weak | Seal leaks with leather/glue; check the flap valves; oil leather with fat |
| Forge shed roof or walls scorching | Non-combustible roof or clearance, bare earth floor, water and sand, no hay or shavings nearby (→ v06-c06 §12) |

---

## 9. RADIO (OR ELECTRICAL CIRCUIT) SILENT

See → v05-c03 (electricity and batteries), v05-c06 (communications), v09-c03 (electronics and computing), v09-c06 (salvage). *Radio-specific faults (antenna, schedule, key, transmitter, solar-storm blackouts) have their own tree in §20.3.*

**[!] Safety:** never work on mains or large battery banks while wet; short-circuiting a large battery can melt wires and start fires. Treat capacitors in old equipment as charged. Lightning and antennas do not mix: disconnect and ground antennas in storms. **Never test a battery or supply with your tongue, fingers or skin** *(Pass 1 mentioned a "tongue test" on a 9 V battery; withdrawn as unsafe and unreliable).* Use a bulb, an LED with a resistor, or a meter.

### 9.1 Universal order of checks ("power → path → part")

```
START: Radio is silent / no light / no output
  |
  +-- 1. POWER: Is the battery/source actually delivering voltage?
  |        Use a meter if you have one. No meter? Touch both terminals with a small 
  |        known-good bulb (flashlight bulb of the right voltage) or an LED with a resistor 
  |        in series: it lights = voltage present. Never touch live terminals with skin 
  |        or put a battery on your tongue [!].
  |        Dead -> recharge / replace; clean terminals; check fuse/switch.
  |
  +-- 2. PATH: Are the wires/connectors intact? 
  |        Wiggle test: gently flex wires; look for corrosion (green/white), broken solder 
  |        joints (dull, cracked "cold" joints), broken leads, broken connectors.
  |        Re-solder suspect joints. Re-seat plugs.
  |
  +-- 3. PART: Which part failed? Work from power inward.
  |        Swap with a known-good part (salvage, v09-c06). Replace one at a time.
  |
  +-- 4. SIGNAL: For radios — see 9.2.
```

### 9.2 Radio-specific

```
Radio silent / only noise / weak:
  |
  +-- Antenna connected and sensible? 
  |     NO / too short -> Attach a long wire (a longer wire = better reception for AM/shortwave; 
  |                       outdoor, high, away from metal). Add a good ground (metal stake in damp earth).
  |     YES -> next
  |
  +-- Tuned to the right frequency, and at the right time of day? 
  |     Shortwave propagation changes with time and season: lower bands at night, higher 
  |     during the day [?]; try several. Medium-wave (AM) carries further at night.
  |
  +-- Audio output? Speaker/earphones connected, volume up, not shorted?
  |     Test with another earphone. Crystal radios need high-impedance earphones.
  |
  +-- Hum or buzz?  -> Bad ground, dirty power; move away from other electronics; battery power.
  |
  +-- Distortion/crackle? -> Dirty volume/tuning controls, loose joints, failing capacitors.
  |
  +-- Receives but others can't hear you (transmit)?  -> Check antenna match (SWR), 
         microphone, key, and whether you're in a legal-minded, safe frequency [?] (rules are 
         obsolete in a collapse; but avoid interference with distress and community channels, see v08-c04 
         and v05-c06 §6.5).
```

### 9.3 Simple circuit troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| No power at all | Dead battery, open switch, blown fuse | Test and replace |
| Fuse blows instantly | Short circuit | Disconnect load, find the short (wire touching, damaged insulation, wet), fix. **Never replace a fuse with a bigger one or a wire; the fuse is sized to protect the wire (v05-c03 §4.2)** |
| Dim bulb/weak motor | Low voltage/high resistance | Charge battery, shorten/thicken wires, clean contacts |
| Hot wires | Overload or thin wire | Thicker wire, lower load |
| Battery won't hold charge | Sulfated/aged, or cells dead | Test cells individually; desulfation is unreliable [?]; replace |
| Battery bank charging too fast/gassing | Overcharge | Add regulation/diversion load; **[!] lead-acid batteries emit explosive hydrogen:** ventilate, no sparks |
| Generator/dynamo gives no output | Lost residual magnetism, broken brush, open winding | Flash field with a battery, replace brushes, check continuity |
| Solar panel no output | Dirt, shade, snow, broken connection | Clean, brush off snow, check connections, test with a meter/lamp. In Alberta midwinter assume only about one-quarter of summer output [?] |
| Fallen or damaged power line near an antenna or work site | Live conductor possible | **[!] Treat every wire as live. Do not touch, cut, move or approach; keep people and animals away. Do not "cut it with an insulated pole" (older advice withdrawn; v09-c03 §2.5)** |

### 9.4 Failure when no instruments exist

A cheap continuity tester: battery + bulb (or LED with resistor) + two probes. If the bulb lights when the probes touch the ends of a wire, the wire is continuous. Use it to trace breaks (see v09-c03 for building measuring tools).

---

## 10. COMMUNITY CONFLICT

See → v08-c01 (governance and decision-making), v08-c02 (law, justice, conflict), v08-c04 (community logistics), v03-c06 (mental health and morale), v08-c06 (culture, ethics, memory).

Technical failures are easier than people failures. In a stressed community, most conflicts arise from **hunger, fear, fatigue, unfairness and unclear rules.** Fix those and many conflicts shrink.

### 10.1 Triage by severity

```
START: A dispute or conflict
  |
  +-- Is anyone in IMMEDIATE physical danger (weapon, violence, threats of it)?
  |     YES -> **[!] Safety first.** Separate the people. Put distance, calm voices, 
  |            numbers on the side of peace (several calm adults). Disarm only if safe. 
  |            Protect the vulnerable (children, injured). Then go to 10.4.
  |     NO  -> next
  |
  +-- Is it about a CLEAR RULE or agreement (stolen goods, broken promise, damage)? 
  |     YES -> go to JUSTICE PROCESS (10.3)
  |     NO  -> next
  |
  +-- Is it about a RESOURCE (water, land, food, tools, work shifts)? 
  |     YES -> Is there enough overall?   
  |              NO  -> Resource problem, not a people problem: see §11 and v08-c03/c04 
  |                     (rationing, trade). Make shares public and visible.
  |              YES -> Distribution/fairness problem: fix by posted rules, rotation and tally.
  |     NO  -> next
  |
  +-- Is it about PERSONAL RELATIONSHIP or STATUS (insult, jealousy, leadership)? 
  |     -> Mediation (10.2). 
  |
  +-- Is it between groups or factions? -> see 10.5
```

### 10.2 Mediation steps (small disputes)

1. **Cool-down.** Separate parties; let adrenaline fall (hours; sleep helps; food helps).
2. **Listen separately**, with a trusted neutral person. Each speaks without interruption: *What happened? What do you need?*
3. **Restate** each side to the other in neutral words. People soften when they are heard.
4. **Facts, then needs, then options.** Separate what happened from what it meant. Ask what each could live with.
5. **Agree a specific, small, checkable fix** ("You return the tool by Friday; we share the shed key with a sign-out sheet.").
6. **Witness and record** it (v07-c06 on records). Set a time to check in.
7. **Don't reward cruelty or reward threats.** Fix the problem fairly.

### 10.3 Justice process (rule breaking)

See → v08-c02 for the full framework. Skeleton:

```
Is there an accusation? 
  -> Gather facts, witnesses (not rumors). 
  -> Accused is heard. 
  -> Panel/council of respected, impartial people decides (never the accuser alone).
  -> Remedy ordered: restitution first (repair/replace/work), then amends, then 
     restrictions; severe harms (violence, repeated theft of food during scarcity) may need 
     removal of privileges, supervised work, or exile as last resort.
  -> Written record and right to appeal to a wider body.
  -> After sanction: path to return to good standing (hope matters).
```

### 10.4 After a violent incident

- Treat injuries (v01-c04).
- Check on the shaken and the frightened (v03-c06).
- Secure weapons (store in community custody; the key-holder rule: the person who counts the stores must not also hold the keys: v08-c01).
- Call a meeting within a day or two, with a calm agenda: what happened, what to change.
- Watch for retaliation; keep the parties apart for a time.

### 10.5 Conflict between groups

| Pattern | Cause | Fix |
|---|---|---|
| "Us vs them" newcomers vs established | Fear of scarcity, unfamiliar | Joint work, shared meals, clear rules for membership and trial period (v08-c01/c05); quarantine arrivals for illness reasons only (§12.3, v03-c01) and say so |
| Work vs non-work disputes | Perceived unfairness | Visible duty roster; transparent tally; rotate the hard jobs |
| Neighbour settlements disputing a boundary | Resource access | Meet at the boundary with witnesses; share or trade; shared well/river rules; hostages are not fair; keep trade open (v08-c03) |
| Leader abuse of power | Unchecked authority | Term limits, recall, council, open accounts (v08-c01) |
| Rumour and panic | Information gaps | Regular open meetings, one trusted channel, correct falsehoods quickly |

### 10.6 Signs the community is sliding and what to do

| Warning sign | Meaning | Action |
|---|---|---|
| Hoarding | Distrust, scarcity fear | Shared storehouse with audited counts; guarantee minimum rations |
| Silence, withdrawal | Depression, fear | Check on people; make small tasks; shared meals, stories (v03-c06, v08-c06) |
| Petty theft | Need or resentment | Find root cause; restitution; address real shortage |
| Sleep loss, irritability across the group | Fatigue | Reduce overwork; rest days; shift rotas |
| One person controlling food/weapons/information | Concentration of power | Spread control among several, publicize |

---

## 11. FOOD SHORTAGE

See → v01-c05 (foraging, hunting, fishing), v02-c01..c06 (food production, preservation, cooking), v08-c03 (economy and trade), v08-c04 (community logistics), and v03-c06 (morale).

### 11.1 Step 1 — Measure the problem (do this before acting)

```
1. COUNT: Take a full inventory: kg/lb of grain, legumes, roots, preserved foods, fats, 
   salt, seed stock, livestock, and fresh items.
2. COUNT people (and ages: children and workers need different amounts).
3. CALCULATE days of food at full ration: total energy / daily need. 
   Rule of thumb [?]: an adult at moderate work needs ~2,000-3,000 kcal/day; children 
   ~1,200-2,000; heavy labor more (winter outdoor work in Alberta can need 3,000-4,000 [?]).  
   Grain: about 3,300-3,600 kcal/kg uncooked; legumes ~3,400 kcal/kg dried; potatoes 
   ~700-800 kcal/kg [?]; oil/fat ~9,000 kcal/kg.
   (The library's chapters disagree on daily kcal; plan with a range, not one number.)
4. COMPARE with TIME UNTIL NEXT HARVEST (or reliable new supply). 
   Shortfall = days needed - days of food.
```

```
START: Do we have enough to reach the next reliable harvest?
  |
  +-- YES (with margin of at least 10-20%): Continue; protect stores; plan seed reserve.
  +-- BORDERLINE (within ~10%): Begin mild rationing now; boost foraging.
  +-- NO: Shortfall.  Go to 11.2.
```

### 11.2 Shortfall response ladder (do in order; start with least harm)

| Level | Actions |
|---|---|
| 1. Protect what you have | Stop losses: pests (rodent-proof, dry, ventilated stores), mold (dry grain below ~13% moisture [?]), spoilage; secure against theft; stop feeding grain to animals if people are short and animals can graze |
| 2. Add quickly | Forage wild foods (v01-c05); fish, trap, snare; harvest immature crops that are edible; plant fast crops (radish, lettuce, greens in 4-6 weeks; beans, potatoes, turnips 8-12 weeks; sprouts in days) |
| 3. Stretch | Mix bulky low-calorie foods (greens, roots, acorns after leaching, bark flour in last resort) with grains; make soups/porridges; grind whole grain (more nutrition); eat organ meats; use bones for broth |
| 4. Ration fairly | Priority: children, pregnant/breastfeeding mothers, the sick, heavy workers; others share the remainder; publicly posted; same for leaders |
| 5. Trade | Barter tools, skills, goods for food with neighbors (v08-c03); join regional exchange |
| 6. Reduce demand | Cull animals that can't be fed; slaughter and preserve (smoke/salt/dry) before they lose weight; reduce population pressure humanely (allow some people to join relatives/other settlements) only voluntarily and with fairness (v08-c05) |
| 7. Last resorts | Fallback foods listed in v01-c05 (inner bark, lichens (processed), seeds, insects, etc.); NEVER eat unfamiliar plants/mushrooms without knowledge (see 11.5) |

### 11.3 Malnutrition watch

| Group/sign | What it means | Action |
|---|---|---|
| Child growth faltering, thin arms, swollen belly or feet | Protein-energy malnutrition (kwashiorkor/marasmus) | Small frequent feeds of energy-dense food with some protein (milk, eggs, legume-and-grain porridge with oil), clean water; hand-feed gently; do not rush large feeds in starved people. **Do not give honey to infants under 12 months** |
| Bleeding gums, old wounds reopening, bruising | **Scurvy** (vitamin C lack) | Fresh fruit, greens, potatoes, pine-needle tea, rosehips, sprouted seeds [?] |
| Night blindness, dry eyes | Vitamin A lack | Orange/yellow veg, greens, liver, egg yolks |
| Soft bones in children (bowed legs), poor teeth | Vitamin D/calcium lack (northern winters: little sun) | Sun exposure, fish, eggs, bone broth, greens |
| Numbness, swelling, heart symptoms; or dermatitis, diarrhoea, dementia | B-vitamin deficiencies (beriberi: thiamine; pellagra: niacin) | Whole grains rather than polished, legumes; for maize-reliant diets, **nixtamalization** (cooking maize with lime/ash) frees niacin (v02-c04) |
| Goitre | Iodine lack | Sea vegetables, seafood, iodised salt |
| Tiredness, pallor | Anemia (iron) | Red meat, greens, legumes, cook in iron pots; check for worms (→ §21.5) |

### 11.4 Production repair (quick-yield crops and protection)

| Need | Fast option |
|---|---|
| Greens in <4 weeks | Radish, spinach, lettuce, mustard, cress, microgreens |
| Calories in ~2-3 months | Potatoes, sweet potatoes (vines), beans, fast maize/millet [?], buckwheat |
| Protein | Beans, lentils, peas; eggs (chickens); fish; insects; milk |
| Fat | Seeds, nuts, rendered fat, fish oil |
| Storage | Dry, salt, smoke, ferment (v02-c03, v02-c04) |

### 11.5 Foraging safety (summary)

**[!] Never eat a plant or mushroom you cannot identify with certainty.** If you cannot positively identify it, don't. Many deadly plants resemble edible ones. Use the **Universal Edibility Test only as a last resort**, slowly, with small quantities and long waits, and know that it does not protect against all toxins. See → v01-c05.

### 11.6 Water + food

Dehydration also masquerades as hunger. Ensure safe water first (§1). In hot weather and heavy labor, salt matters (small amounts).

---

## 12. EXTRA TREES

### 12.1 Stored food spoiling

```
START: Stored food is spoiling
  |
  +-- GRAIN/BEANS musty, hot, caking?  -> Moisture. Spread and dry in sun; sift; remove damaged; 
  |                                         store in airtight dry containers; add ash or diatomaceous earth [?]; 
  |                                         if moldy badly -> **[!] discard, do not feed** (mycotoxins). See §25.
  +-- Weevils/insects?  -> Sift, sun-heat or freeze, store sealed; shake with bay leaves/ash [?].
  +-- Rodents?  -> Raise containers, metal or clay bins, cats, traps, clean spills.
  +-- Smoked/salted meat going bad?  -> Not enough salt, smoke, or drying; keep cold, dry, ventilated. 
  |        Slimy, foul, green? -> **[!] Discard.**
  +-- Jar-canned food bulging, spurting, or smelling off? -> **[!] Do not taste.** Botulism risk. Discard safely. 
  +-- Ferments (kraut, etc.) moldy on top? -> Skim; if food below is submerged, firm, smelling clean-sour, ok; 
                                              if slimy or pink/black mold throughout -> discard.
  +-- Yogurt/milk ferment smells wrong, or "yogurt" made from milk that soured by itself? 
           -> Do not trust spontaneously soured milk as a starter. Use pasteurised milk and a known 
              starter (v02-c04).
```
See → v02-c03, v02-c04.

### 12.2 Roof leaks / shelter fails

```
Leak? -> Is it where two surfaces meet (chimney, wall, ridge)? -> flashing, re-lay overlaps (tiles/thatch 
          must overlap, higher over lower).
        -> Is the pitch too shallow? -> Thatch needs steep slope (~45 degrees [?]).
        -> Rot/old material? -> Replace in sections, work from bottom up.
Cold, drafty shelter? -> Seal gaps with clay/moss/cloth; insulate; reduce open volume; (see v01-c02).
Damp? -> raise floor, ditch drainage, ventilate.
```
**For a house that is hard to heat, has frost on the walls, ice at the eaves, or a sagging roof, use the full cold-house trees in §17 (→ v06-c03).**

### 12.3 Disease outbreak in the community

```
Several people sick with similar symptoms (vomiting/diarrhoea/fever/rash)?
  |
  +-- ISOLATE the sick (separate room/hut, a designated caregiver, if possible someone who has 
  |    recovered). 
  +-- WATER: suspect water first; boil all drinking water; check latrine placement (v03-c02) and 
  |    the well (§16.1).
  +-- HANDS: soap/ash and water after toilet and before food.
  +-- FOOD: cook thoroughly; keep flies off; clean utensils with boiling water.
  +-- REHYDRATE: oral rehydration solution: 1 litre clean water + 6 level teaspoons sugar + 1/2 teaspoon salt; 
  |    sip often; for diarrhoea this saves lives. (No honey for infants under 12 months.)
  +-- Track: who, when, symptoms, shared meals/water. Find the common source.
  +-- Bury/burn waste and soiled bedding carefully; disinfect surfaces with boiling or bleach solution 
  |    (0.5% for spills, 0.05% routine).
  +-- Quarantine arrivals 1-2 weeks if possible (v03-c01, v07-c04). The library's chapters give 7, 10 
       and 14 days in different places; use 14 days when the disease is unknown, and at least the 
       longest incubation period of any disease you suspect (v09-c04 §3.7).
```

### 12.4 Battery/charging system dead

See 9.3. Also: check connections first, wire thickness, regulation, sulfation, and whether the load is bigger than the supply.

### 12.5 Water mill / wind pump stalled

See → v05-c01 and, for the well and pump side, v06-c04 §6 and §16 here.

| Symptom | Cause | Fix |
|---|---|---|
| Wheel turns slowly | Low flow, leaks, blocked race | Clear debris, repair channel, check sluice |
| Wheel stuck | Ice, debris, seized bearing | Free it; grease with tallow; replace bearing |
| Millstones don't grind | Dull furrows, wrong gap, stones glazed | Re-dress the stones (chisel new furrows); adjust gap |
| Wind rotor spinning but pump not lifting | Leather seal worn, valve fouled | Replace cup leathers, clean valves |
| Wind pump damaged in gale | Too little furling | Add tail furling or brake; secure in storms |
| Mill room dusty | Flour and grain dust | **[!] Flour dust can explode: no open flame, no hot bearings, ventilate, sweep (§25.4)** |

### 12.6 Stuck screws, rusted bolts, seized joints

Soak with oil (even cooking oil), tap sharply, heat (carefully) and cool to break the bond, use the correct-fitting tool, increase leverage with a pipe (don't shear the bolt).

### 12.7 Tools won't cut

| Tool | Problem | Fix |
|---|---|---|
| Saw binds | Teeth not set; pitch | Set teeth alternately, clean, wax |
| Axe/knife dull | Edge rolled or blunt | Sharpen with a stone: consistent angle, 15-25 degrees [?]; strop on leather |
| Chisel chips | Too hard, or hit sideways | Re-grind, temper softer (v04-c02) |
| Handle loose | Wood shrinkage | Wedge, soak in water/oil, new handle (v04-c01) |

---

## 13. WHEN NO TREE FITS: A general method

```
1. STOP and make it safe. (Fire? Fuel spill? Panic? Injury? First fix those.)
2. DESCRIBE the problem precisely. What is happening vs what should be happening? 
3. WHEN did it last work? What CHANGED since? (Most faults follow a change.)
4. SPLIT the system in half; test which half is failing (binary search). 
5. Start from the CHEAPEST, EASIEST, MOST COMMON cause (dirty, loose, empty, wet, blocked).
6. Change ONE variable at a time; record each result.
7. If a test is inconclusive, get a SECOND opinion (another person; "rubber-duck" explain it aloud).
8. If it works, find the ROOT CAUSE so it doesn't recur.
9. WRITE IT DOWN. Add to the community logbook (v07-c06). Failure records are treasure.
```

**The five most common causes of almost everything:** dirty, wet, loose, empty, blocked.

**Five questions for any decision:**
1. What is the worst thing that can happen if I'm wrong?
2. Can this be undone?
3. Who else should know or help?
4. What's the cheapest test to learn more?
5. What do I do if this doesn't work?

**Two additions from field practice (pass 2):**
- **The "what's different about today?" check.** Cold snap, new fuel, new person doing the job, a repair last week, a flood, a visitor? The cause is usually in the answer.
- **Never trust a test you have not tested.** Before relying on a test (a thermometer, a spark check, a germination test, a cross-match), run it once on something with a known answer.

---

## 14. Quick-reference "If X then Y" sheet

| If... | Then... |
|---|---|
| Water is cloudy | Settle, filter, then boil |
| Water is clear | Still disinfect |
| Wood is damp | Split it, use heartwood, dry near fire |
| Fire dies | More air gaps, bigger fuel ladder, shelter wind |
| Seeds fail | Germination test, depth, temperature, moisture |
| Leaves yellow | Think nitrogen, drainage, compaction |
| Animal bloated | Walk, oil drench, urgent help |
| Wound red and spreading | Open, clean, drain, systemic watch |
| Engine cranks, won't start | Fuel? Spark? Air? Compression? |
| Engine won't crank | Battery, terminals, seizure |
| Bricks crack when drying | Slower drying, add temper |
| Bricks explode in kiln | Not dry; lime; too fast |
| Forge dull | Air, fuel, depth, clinker |
| Radio silent | Power, path, part; then antenna and ground |
| People fighting | Separate, cool down, listen, facts, small fix, record |
| Food short | Count, protect, add, stretch, ration fairly, trade |
| Pump won't prime | Air leak, dry leathers, foot valve, cylinder too high (§16.2) |
| Frost inside the walls | Seal air leaks first, then insulate; ventilate moisture (§17.3) |
| Headache with the stove burning | Open door and window, put fire out, get everyone out; CO (§17.7) |
| Smoke on the horizon | Bearing, wind, distance; decide stay or go early (§18.1) |
| Pump or pipe frozen | Warm water or cloths, never flame; weep hole next time (§19.2) |
| Message not acknowledged | Treat as not delivered; resend by a second route (§20.1) |
| Pressure cooker below 15 psi | Not a sterilizer in 30 min; lengthen time or use dry heat (§21.1) |
| Child with fever and fast breathing | Triage by §22; do not wait |
| Hay or grain hot or steaming | Pull apart outdoors, water ready (§25.1) |
| Wall bulging or diagonal crack widening | Evacuate, prop, add ties (§23.2) |

---

## 15. Uncertainty and limits of this chapter

- **Numbers marked [?]** (dosages, temperatures, concentrations, species) vary with local conditions; test on small batches, verify with local experience and the source chapters.
- This chapter **does not replace** a trained doctor, vet, electrician, or engineer when one is available.
- Animal medicine and human medicine details are deliberately conservative; see the cited chapters for detail and for limits on what can be done without modern drugs. **This chapter gives no drug doses.**
- Add your own local entries: your clay, your water, your seasons will differ. A good community adds a "Local Troubleshooting Log" at the back of this chapter (template in §28.2).
- **Pass 2 sources:** the new trees (§16-§27) were built from the chapters now in the project: v05-c06, v06-c03, v06-c04, v06-c06, v09-c04 and the QA report. Where a chapter was not re-read in pass 2 (v06-c01, v06-c02, v06-c05, v07-c01, v07-c03, v09-c01, c03, c05, c06), its links are given at chapter level and its numbers are not repeated here.

### 15.1 Cross-reference map (pass 1 version; the updated map is §28.1)

| Tree | Primary chapters |
|---|---|
| Water | v01-c01-water, v03-c02, v03-c01, v05-c02 |
| Fire | v01-c03, v05-c02, v01-c02 |
| Crops | v02-c01, v02-c02, v02-c06, v07-c04, v07-c05 |
| Animals | v02-c05, v07-c04, v03-c01 |
| Wounds | v01-c04, v03-c01, v03-c03, v03-c05 |
| Engines | v05-c04, v05-c02, v05-c03, v09-c02, v09-c06 |
| Brick/pottery | v04-c03, v04-c06 |
| Forge | v04-c02, v05-c02, v09-c02 |
| Radio/electrics | v05-c03, v05-c06, v09-c03, v09-c06 |
| Conflict | v08-c01, v08-c02, v08-c04, v03-c06, v08-c06 |
| Food shortage | v01-c05, v02-c01..c06, v08-c03, v08-c04 |

---

# PART II — ADDED IN REVISION PASS 2

*Trees §16–§28 were added after Volume 6 (building, wells, settlement), v05-c06 (communications) and the revised v09-c04 (medical technology) joined the library. They use the same rules as §0: cheapest safe test first, one change at a time, write it down.*

---

## 16. WELL, PUMP, CISTERN, DUGOUT, DAM AND IRRIGATION PROBLEMS

See → **v06-c04** (wells, pumps, irrigation; the full table is its §12), v01-c01-water (siting, sealing, disinfecting wells), v05-c01 (windmills, rams), v06-c06 §4 (village water layout).

### 16.1 Well water has turned bad (cloudy, smelly, or people are sick)

```
START: Well water changed, or illness among users
  |
  +-- Did it happen after RAIN, SNOWMELT or a FLOOD?
  |     YES -> Surface water is getting in. Check: cracked or missing cover, lining not raised 
  |            30-60 cm above ground, no sloped apron, animals or run-off near the head.
  |            Fix: seal top 3 m with clay or lime plaster, build apron, fence, raise lining.
  |            Meanwhile: boil or chlorinate ALL drinking water. After a flood, disinfect the 
  |            well and pump to waste (v01-c01-water "disinfecting a well"). 
  |     NO  -> next
  |
  +-- Is there a latrine, barn, manure heap, fuel store or old pesticide within 30 m 
  |   (60 m in sand or gravel), or UPHILL of the well?
  |     YES -> **[!] Probable contamination.** Stop using for drinking. Move or close the 
  |            source of contamination (not the well). Re-test by taste, smell and, 
  |            above all, by whether people stay well. Rule: the well wins (v06-c06 §2, §15).
  |     NO  -> next
  |
  +-- Dead animal, leaves or debris in an open dug well?
  |     YES -> Clean it (§16.7, rope, watcher, gas check; never enter alone), scrub, 
  |            disinfect (0.1% bleach on walls, v01-c01-water §1.8.4), pump to waste.
  |     NO  -> next
  |
  +-- Chemical, oily, gasoline or sweet smell?  -> **[!] Do not drink; boiling does not help.**
  |     Find the source (oilfield or old well site, fuel store, pipeline). Use another source.
  |
  +-- Rotten egg smell only?  -> Sulphur bacteria or hydrogen sulphide. Aerate and boil; 
  |     if the smell is strong in a closed pit or cistern, it is a GAS HAZARD (16.8).
  |
  +-- Slowly turning salty or white-crusted?  -> Over-pumping, or the water table dropping 
        and drawing in poorer water. Pump less. Do not irrigate with it (v06-c04 §10.6).
```

### 16.2 Hand pump will not prime, or gives no water

```
START: Pump handle moves but no water arrives
  |
  +-- Pour a bucket of clean water down the pipe (prime), pump 20-30 strokes. Water by ~20th?
  |     YES -> Leathers were dry. Leave a cup of water to prime next time; check weep hole 
  |            is only 3 mm (6 mm drains too much).
  |     NO  -> next
  |
  +-- Is the cylinder under WATER? (Measure the water level with a weighted cord.)
  |     NO  -> Dry-year level has dropped below the cylinder. Lower the cylinder (needs the 
  |            tripod-and-winch job, 3+ people) or deepen the well. Pump less.
  |     YES -> next
  |
  +-- Is it a SUCTION pump (cylinder at the surface) and the water is deeper than about 5-6 m?
  |     YES -> Physics limit. Convert to a deep-well (lift) pump with the cylinder in the well 
  |            (v06-c04 §5.1; v07-c02 on air pressure).
  |     NO  -> next
  |
  +-- Air leak? (Joints in a suction pump not sealed with flax and tallow; cracked pipe; 
  |   foot valve seat damaged.) Air bubbles in the first strokes = leak. 
  |     -> Re-seal joints; renew flax and tallow; check the foot valve and its ball or flap 
  |        for grit or a worn seat; replace.
  |
  +-- Cup leather cracked, curled the wrong way (lip must face UP), or too small?
  |     -> Pull the rod and inspect (tripod, pulley). Replace, soak, dress with tallow or 
  |        neatsfoot oil. A good cup leather lasts about 1-3 years [?]. Keep 3 spares.
  |
  +-- Bore scored or oval?  -> Hone with a sand-wrapped stick, oil; replace the cylinder if deep scoring.
  |
  +-- Frozen?  -> §19.2
```

| Symptom | Likely cause | Fix |
|---|---|---|
| Handle very heavy | Bore too large for depth; stuffing box too tight; ice | Use a smaller bore (v06-c04 §5.2 table); loosen gland; thaw |
| Works, then loses water between strokes | Foot valve leaks; cylinder not deep enough | Clean or replace valve; lower the cylinder |
| Little water, easy handle | Worn leather, scored bore, low water | Replace leather, hone, lower |
| Water muddy after rebuilding | Sand entering | Pump hard 30-60 min to clear; pull the point up 0.3 m if a driven well (v06-c04 §2) |
| Rod buckled | Wooden rod too thin | Thicker rod, guide the rod, shorter stroke |
| Handle swings violently | Rod snapped or piston dropped | **[!] Stand to the side when pumping a weak rod** |

### 16.3 Driven well ("sand point") gives no water or gives sand

```
No water:      point above the water table, screen clogged, or point sitting in clay 
               -> drive deeper; pull up 0.3 m and surge; check coupling threads for air leaks.
Sand in water: screen too coarse or torn -> pull and rewrap with finer mesh; pump slowly first.
Pipe will not go down: stone, till or boulder (common in central Alberta glacial till)
               -> do not keep hammering; pull up, move 2-3 m and try again, or use a dug or 
                  augered well, or a cistern or dugout (v06-c04 §1.2).
```

### 16.4 Windmill pumping stopped

```
Mill turns, no water?  -> Rod broken or uncoupled, cup leather worn, water below the cylinder. 
                          Pull rod and inspect (v05-c01 §13).
Mill not turning, wind good? -> Ice on the vane or bearing, brake on, furled, seized bearing, stiff oil.
                          **[!] Never climb an iced or wind-loaded tower.** Furl, wait, use hand pump.
Well running dry?     -> A mill can pump 2-6 m3/day and empty a small well. Furl it; measure 
                          the well's sustainable yield (bail test v06-c04 §3.3) and match.
Cold, calm winter?    -> A windmill produces nothing in calm. Keep a hand-pump or bucket option 
                          and a water store of 5-7 days (v06-c04 §6).
```

### 16.5 Cistern or tank problems

| Symptom | Likely cause | Fix |
|---|---|---|
| Cistern leaks | Cracked plaster, failed pipe seal, dry clay lining | Drain; re-plaster 2 coats (1 lime-cement : 2-3 sand [?]); re-wet clay seals; keep clay cisterns at least half full |
| Water smells or tastes foul | Dirty roof, no first-flush diverter, dead animal in tank, algae | Drain, scrub, disinfect (0.1% bleach on walls), fit screen and first-flush, keep dark and covered |
| Empty by late winter | Not enough catchment, or no snow capture | Roof yield = area (m2) x rain (mm) x 0.8 litres; add snow fences above dugouts (v06-c04 §7.1, §7.3); ration (§11) |
| Frozen solid | Shallow or small tank, no insulation | §19.4; bury below frost or insulate; leave barrels about 90% full so ice has room |
| Melt water floods the tank in April | Overflow blocked by ice | Clear overflow in March, empty the tank before melt |
| Water contaminated by "every melt" | Manhole at ground level | Raise collar 30 cm, lockable lid |

### 16.6 Dugout, pond and dam problems

| Symptom | Likely cause | Fix |
|---|---|---|
| Dugout will not hold water | Sand lens, cracks in the clay | Line with 15-30 cm tamped clay or bentonite before filling (v06-c04 §8.3) |
| Dugout fills with silt | Eroding catchment, no sediment trap | Settling basin (about 10% of pond volume) and 10 m grass filter strip; re-dig |
| Dry in late summer, frozen to the bottom in winter | Too shallow (needs about 3.5-4.5 m) | Deepen; keep an ice hole open daily |
| Blue-green scum, or fish dying | Algae bloom, over-fertilised inflow | **[!] Do not drink or use for stock**; fence out manure; use seepage well (v06-c04 §8.3 item 5); wait for it to clear |
| **Dam seeps on the downstream face, wet spot, new spring, sinkhole, or muddy water coming out** | Poor cut-off trench, animal burrows, a pipe through the dam without clay collars | **[!] Emergency.** Drain the reservoir down through the outlet at once; if the dam is slumping, **evacuate everyone downstream**. Never stand on or below a dam during melt. Repair only after draining (dig out, re-compact in 15 cm layers, add collars and toe drain) |
| Water over the top of the dam | Spillway too small or blocked by ice or brush | Open the spillway, lower the water; widen it. Build the spillway for a flood bigger than any you have seen (v06-c04 §9) |

**Decision: should this dam exist?** If it is higher than about 3 m, sits above houses, a road or neighbours, or has no separate spillway, do not fill it. Drain it down and re-plan.

### 16.7 Digging or cleaning a well: danger tree

```
Is anyone below ground (well, pit, cistern, bin, cellar)?
  |
  +-- Person dizzy, yawning, headache, weak, slumped, or unresponsive?
  |     YES -> **[!] BAD AIR (CO2, methane, hydrogen sulphide, oxygen shortage).** 
  |            Do NOT jump in to help. A second casualty is the usual result.
  |            Haul up by the rope and harness at once. Fan fresh air down with a branch or cloth 
  |            on a rope. Rescuer goes only with rope, watcher and 15+ min of ventilation.
  |            Give first aid on the surface (v01-c04: airway, breathing).
  |     NO  -> next
  |
  +-- Wall shedding, cracks, water boiling up in the floor, spoil heap too near the edge?
  |     YES -> Get the digger out. Shore with planks and braces; move spoil and tools 1 m or 
  |            more from the edge. Do not continue below the water table without a lining.
  |     NO  -> next
  |
  +-- Digger trapped by collapse?
        -> **[!] Do not jump in.** Lower rope, plank or ladder, dig from the side with a shield 
           of boards. A second collapse often kills the rescuer.
```

Never work alone; a watcher's only job is the digger. A candle is not a dependable gas test.

### 16.8 Smell or dizziness near a closed tank, cistern, silo, cellar or old well

Rotten egg, sour or "nothing but a dull headache" near a closed space is a warning, not a nuisance. Keep out, ventilate for an hour or more, mark the opening, tell the community. Re-check from outside before anyone enters (rope, lookout, second rope).

### 16.9 Irrigation not working

```
START: Water not reaching the crop
  |
  +-- Ditch overflows or scours (cuts channel)?  -> Slope wrong: aim 0.1-0.3% (1-3 cm fall 
  |     per 10 m); steeper than 0.5% erodes bare soil, flatter than 0.05% silts. Add drop boards, 
  |     check dams, sod lining.
  +-- Water lost in the ditch?  -> Seepage in sandy soil can take 20-50%. Tamp clay (10-15 cm), 
  |     sod, or line only the first sections.
  +-- Water pools at the field head, never reaches the end? -> Run slower and longer or shorten 
  |     furrows (50-100 m loam; 20-40 m sand). 
  +-- Prairie field nearly flat (< 0.1%)?  -> Gravity ditches will stall. Use basin beds, contour 
  |     ditches or a lift (pump to a tank, olla pots, bucket). (v06-c04 §10.5)
  +-- Plants still wilting after watering?  -> Water only wet the top: dig 10 cm. Water deeper and 
  |     less often. White crust: salt (see §3.8).
  +-- Source dwindles? -> Over-use; creek low in late summer. Prioritise potatoes, vegetables and 
        seed crops; mulch 7-10 cm straw (cuts evaporation by about a third).
```

**Flow check:** 1 L/s gives about 86 m3/day, or 8.6 mm/day over 1 ha; 20 L/s covers roughly 3.5 ha/day at 50 mm [?].

### 16.10 Abandoned and open wells

Found an old open well, rotted planks, or an uncapped drilled casing? Mark and cover it **today** with a plank or slab; it kills children, animals and wanderers. Fill it only if you will not need it in a drought (clay and gravel in layers, never garbage or animals).

---

## 17. COLD HOUSE: HEAT, DRAFTS, FROST, ICE DAMS, ROOF OVERLOAD, CHIMNEY FIRE, CARBON MONOXIDE

See → **v06-c03** (roofs, insulation, windows, doors, draft-proofing, stove placement; troubleshooting in its §10), v05-c02 (stove, chimney, wood), v01-c02 (shelter), v01-c03 (fire, CO).

**Planning numbers (central Alberta):** design low about −33 °C; design snow load 2.0 kPa (about 200 kg/m2 of roof); one tight insulated room loses about 2 kW at design cold (v06-c03 §2.2) and burns roughly 2 cords of dry aspen or birch a winter; a whole house is planned at about 6 cords [?]. Air leaks can be about 30% of the heat loss.

### 17.1 The room will not warm up

```
START: Stove burning, room still cold
  |
  +-- Is the wood DRY (seasoned 6-12 months, splits crack, hollow knock)?
  |     NO  -> Wet wood wastes heat boiling off water, smokes, and builds creosote. 
  |            Split, stack under cover, use only dry for the stove. 
  |     YES -> next
  |
  +-- Are there DRAFTS? Test on a windy cold day: candle or smoking taper near frames, plates, 
  |   stovepipe penetrations, loft hatch.  Flame leans = leak.
  |     YES -> Seal first (moss or tow packed, then clay-straw or lime; felt on sashes; sweeps 
  |            on doors). Sealing costs little and saves the most wood (17.2).
  |     NO  -> next
  |
  +-- Is the room too BIG or too leaky to heat? 
  |     YES -> Live in one room of about 25 m2 or less; curtain or board off the rest; 
  |            sleeping platform high near the stovepipe.
  |     NO  -> next
  |
  +-- Windows: single glass, no night covers?
  |     YES -> Shutters (two board layers stuffed with dry straw/wool, R-4 to R-8 [?]) 
  |            closed at dusk; second pane or plastic with a 12-20 mm air gap; open by day on 
  |            the south side for solar gain.
  |     NO  -> next
  |
  +-- Cold floor or one cold wall/corner?
        -> Insulate and skirt the floor (bales, snow, earth); open the cold corner and pack 
           with dry insulation; plaster for an air barrier.
```

### 17.2 Where the leaks are (check in this order)

1. Window and door frames and sashes. 2. Joints between logs, planks, panels. 3. Wall-to-roof junction (top plate, eaves). 4. Wall-to-floor (sill plate). 5. Stovepipe and every penetration. 6. Loft hatches and trapdoors. 7. Chimney, ash door, fireplace opening.

**Chinking log walls:** clean the joint; pack dry moss or tow firmly with a paddle; cover with 2-3 cm of clay-straw or lime mortar flush; check after a day; re-point after the first winter when logs have shrunk. Do wet work (plaster, clay, lime, cob) May to August, not in autumn: it freezes before it dries.

### 17.3 Frost, damp or mould inside the walls

```
START: Frost on inside walls, nail heads or glass; black mould; wet insulation in spring
  |
  +-- Is warm moist air reaching a COLD surface inside the wall or roof?
  |     (A family adds about 5-10 L of water vapour a day [?].)
  |     YES -> 1. Stop the air movement first: seal cracks and plaster (air carries about 100x 
  |               more moisture than diffusion). 
  |            2. Put the vapour barrier on the WARM side only (oiled/waxed cloth, tarred paper, 
  |               overlapped bark with sealed edges, 1-2 cm clay or lime plaster, or salvaged poly).
  |            3. Keep the cold side vapour-OPEN (loose boards, bark, lime plaster, ventilated gap).
  |            4. Never put a vapour barrier on BOTH sides: moisture is trapped and rots the frame.
  |     NO  -> next
  |
  +-- Indoor humidity above ~40% in winter?  -> Vent 2 cm, dry washing in a little-used room, 
  |     less open boiling; target 30-40%.
  |
  +-- Roof insulation touching the roof boards, eave vents blocked?
  |     YES -> Restore a 5 cm or larger air gap from eave to ridge, baffles at the eaves; vents 
  |            about 1 part in 300 of ceiling area [?].
  |
  +-- Wet insulation: open it, dry it in sun, replace. Mould: dry, ventilate, scrub with 
        vinegar or sunlight. **Wear a damp cloth over mouth and nose around mouldy straw, bale 
        dust or old insulation.**
```

### 17.4 Ice at the eaves / ice dams / dripping in the room

```
Icicles or ice ridge at eaves, drips inside?
  -> Heat is leaking through the ceiling and melting roof snow, which refreezes at the cold edge.
  -> Fix from inside: more ceiling insulation (R-40 to R-50), an air barrier below it, open roof 
     ventilation. Short-term: rake roof snow from the ground (long pole and board), never climb 
     an icy roof. Do not chip ice off the roof surface (damage, falls).
```

### 17.5 Roof overload, sagging rafters, creaking

```
START: Heavy snow, rain-on-snow, or a thaw followed by rain; roof creaks, ceiling sags, doors 
       and windows stick, new plaster cracks, ridge bowed
  |
  +-- Any of those warning signs?
  |     YES -> **[!] Get everyone out of the room. Shore up from below:** a vertical post under 
  |            the ridge on a flat stone or plank, wedged tight; add posts under sagging rafters. 
  |            Then, from the ground, rake snow off. Do not climb a loaded roof.
  |     NO  -> Rake when settled snow nears about 60 cm (about 150 kg/m2), or sooner on long 
  |            or weak spans. Watch drifts at walls, chimneys and low roofs (2-3 times average).
  |
  +-- Why did it sag? Rafters under-sized (see v06-c03 §3.3 table), no ceiling joists or collar ties 
        (walls spread), aspen or poplar timber (cut spans by one-third), sod roof too heavy 
        (150-250 kg/m2 dry, 300+ wet), rot. Fix in spring: add mid-span support, ties, reduce load.
```

**Roof avalanche warning:** never put a door or walkway below a metal roof slope; add snow guards or move the path. A sliding load of hundreds of kilograms can kill.

### 17.6 Door freezes shut, drafts at the door

Wax the edges; fit a sweep (leather, felt or rope); add a vestibule or "arctic entry" 1.2-1.5 m deep on the south or east side; make sure the outer door opens inward and a second exit exists (a window at least 50 x 65 cm). Hide leather hinges below −25 °C; use iron strap hinges (v04-c02).

### 17.7 Headache, nausea, drowsiness, or a child or pet suddenly ill while a fire or stove is burning

```
START: Symptoms while burning anything indoors (stove, lamp, charcoal, generator, engine)
  |
  +-- **[!] ASSUME CARBON MONOXIDE until proved otherwise.**
  |     1. Get everyone OUT into fresh air at once (carry the drowsy; do not let them lie down inside).
  |     2. Open doors and windows wide; put the fire out (do not leave it smouldering).
  |     3. Check people: if not breathing, rescue breaths (v01-c04); keep warm; rest. Keep 
  |        watching for hours; symptoms can return.
  |     4. THEN find the cause: chimney blocked by snow, ice, soot or a bird nest; damper shut 
  |        on a smouldering fire; tight house with no combustion air; a charcoal or fuel burner, 
  |        generator or engine used indoors or in an attached space; cracked flue or loose pipe joints.
  |     5. Do not relight until the chimney is cleared and tested (smoke test, then watch 
  |        the first burn from outside and inside).
  |
  +-- Prevention: battery CO alarm if one survives (sleeping area and stove room); adjustable 
      2 cm vent or a 100 mm outside-air duct near the stove; sweep chimneys; **check the chimney 
      top after every storm**; one adult awake or on rota while a stove burns at night.
```

### 17.8 Chimney fire (roaring, shaking pipe, sparks or flames from the top)

```
START: Roaring sound from the chimney, glowing pipe, flames at the top
  |
  +-- 1. Alarm; get people out of the sleeping areas; keep a way out.
  +-- 2. CLOSE the air supply: shut the damper and air inlets; the fire in the pipe starves.
  +-- 3. **Do not pour water down a hot flue or into the firebox** (cracks the liner, steam 
  |        and flying ash). Use sand or earth on the firebox coals from a distance.
  +-- 4. Watch the OUTSIDE of the chimney, the attic, ceiling and wall around it, and the roof 
  |        for hot spots, smoke or glowing. Soak the roof near the chimney if safe; clear 
  |        flammable stored items (bedding, hay, shavings, straw insulation).
  +-- 5. Let it cool fully (hours). Do not relight. Inspect the liner and joints for cracks 
  |        and the surrounding wood for charring. Sweep. Fix before any further use.
  +-- Cause: creosote from damp, resinous or smouldering fuel; infrequent sweeping. 
           Sweep at least yearly, twice if burning spruce or pine [?]. Burn seasoned wood and 
           hot fires at times (v05-c02). **Do not "burn off" creosote deliberately.**
```

### 17.9 Cold-snap routine (−35 °C or lower)

Load hardwood (birch) in the evening, spruce for quick heat; shutters and door curtains closed at dusk; keep drinking water within 1 m of the stove (not touching it); check the chimney cap twice a day for frost; check everyone for frostbite and hypothermia (v01-c04); keep a night watch on a rota; keep animals fed more, with draught-free shelter and open water (§4.2, §19.4).

### 17.10 Quick table: cold-house problems

| Problem | Likely cause | First try |
|---|---|---|
| Room never warm | Drafts, damp wood, uninsulated glass | Smoke-test leaks; dry wood; shutters |
| Smoke blows back | Tight house, wind, cold flue | Open vent; cap; preheat flue; §2.4 |
| Mice in insulation | Open gaps | Plaster, mesh, traps, cats; keep insulation 45 cm from pipe, 1 m from stove |
| Musty smell | Damp insulation | Remove, dry, find the source |
| Roof leaks at chimney | Poor flashing, no cricket | Re-flash with metal or tarred bark; add a saddle behind |
| Stove too near wood walls | Clearance | 45 cm unprotected; about 15 cm with a shield and 2.5 cm air gap, open top and bottom [?]; hearth pad 10 cm brick or earth, 45 cm in front |

---

## 18. WILDFIRE, STRUCTURE FIRE, FLOOD, BLIZZARD: EMERGENCY DECISION TREES

See → **v06-c06** (settlement planning and fire safety; checklists in its §14), v01-c01 (threat assessment), v05-c06 §2-3 (alarms and signals).

### 18.1 Smoke on the horizon / wildfire approaching

```
START: Smoke seen; grass or forest fire possible
  |
  +-- 1. Get a BEARING on the smoke from two points if you can, and judge the wind. 
  |      A tall dark column leaning toward you is closer and moving your way.
  |      Fire can cover 1 km in 5-10 minutes in dry grass with strong wind [?].
  |
  +-- Fire within about 2 km UPWIND and wind strong?
  |     YES -> **EVACUATE NOW.** Early beats late; late evacuation is deadly. Go crosswind or 
  |            into burned ground, to the pre-chosen refuge (ploughed field, gravel pit, lake 
  |            or river shore, cleared area 100 m across). Never run uphill ahead of a fire if 
  |            you can avoid it. Take grab bags and the name list. Open gates; livestock 
  |            often survive better loose in burned or green fields.
  |     NO  -> next
  |
  +-- Fire further away, or wind uncertain?
  |     -> PREPARE with a time limit (say 30 minutes): fill barrels, soak roofs and ground near 
  |        buildings, move animals and stock feed, clear woodpiles and fuel from beside walls, 
  |        load grab bags, post a lookout, agree the signal. Re-decide every 10 minutes.
  |
  +-- Small grass fire, front under about 20 m, calm wind, 6+ people and tools?
        -> ATTACK from the BURNED (black) side with wet sacks, green branches, shovels; work in a 
           line from a fixed anchor (road, break, creek); scrape a bare line if you cannot beat 
           it out; rotate crews every 15 min; retreat the moment the wind rises or it jumps a line; 
           mop up at least 1 m inward and re-check for days.
```

**If trapped:** shallow water with a wet blanket over the head beats forest; or a ploughed or bare area, lie face down under wet blankets or earth; do not stay in a vehicle or building in the path unless it is sealed stone or earth. This is a last resort, not a plan. **Smoke can kill: keep faces low and covered with wet cloth.**

**After the fire:** walk the perimeter and soak stumps, roots and fence posts for days; treat well and river water for ash and run-off (boil); watch burned slopes for floods and slides; treat smoke cough with rest and clean air.

### 18.2 Fire breaks and defensible space: why a village's fire failed to stop

| Failure | Cause | Fix |
|---|---|---|
| Fire jumped the break | Grass regrew or break too narrow (under 5-10 m) | Plough or disc the ring 5-10 m wide each spring and autumn; mow a second strip 20-30 m outside to under 10 cm |
| Roof ignited by embers | Needles in gutters, open vents, shakes, thatch | Clean roofs; screen vents with fine metal mesh (3 mm or finer); prefer metal, sod or tile; no woodpile within 15 m |
| Houses burned in a row | Under 6-10 m apart, wood walls | Fire lanes 4 m wide between groups; masonry fire walls above the roof line; plaster or limewash |
| Conifers burned like torches | Spruce or pine within 30-60 m | Thin; keep aspen, birch, willow, fruit trees near buildings |
| Fire barrels were ice | Exposed in winter | Insulated, heated shed; stock dry sand or earth under cover (v06-c06 §8.4) |

### 18.3 Fire in a building (first 60 seconds)

```
1. ALARM  -- shout "FIRE", ring the bell (everyone out).
2. GET OUT -- people first, never go back in for belongings. Crawl low under smoke; feel doors 
              with the BACK of the hand; hot = do not open.
3. COUNT  -- headcount at the meeting place against the name list.
4. ATTACK only if small and you have an exit behind you.
5. PROTECT neighbours -- soak roofs and walls, clear fuel; if the burning building is lost, soak the next one.
```

| Fire type | Use | Never use |
|---|---|---|
| Wood, cloth, straw | Water, wet sacks, soil, snow | — |
| Cooking oil or fat | **Lid or wet cloth to smother; sand or earth** | **Water (flaming spray)** |
| Stove or chimney fire | Close air supply; see §17.8 | Water into hot flue or firebox |
| Hay stack | Pull apart into small piles and wet them, away from barns | Fighting from inside the stack |
| Fuel, chemicals, metal | Sand or earth from a distance; protect neighbours | Water on unknown liquids |

**Cold-weather response:** if barrels freeze, the response is **shovels, snow, sand and earth**, not water; keep a covered stockpile of dry sand at the hall; keep the homeless warm within hours at −30 °C. **After:** do not re-enter until a competent builder checks walls, chimney and floors; treat burns with 10-20 min of clean cool water, cover loosely (v01-c04); hold a no-blame review within days.

**Bucket brigade:** 20-30 people in two lines (full buckets one way, empties the other); aim at the base of flames; practise.

### 18.4 Flood (spring melt, ice jam, heavy rain, chinook on frozen ground)

```
START: River rising steadily, brown water, floating debris, ice grinding and piling, or 
       heavy rain on frozen or saturated ground
  |
  +-- Ice jam? Water can rise metres in hours when ice breaks up and jams at bends and bridges.
  |     -> Sound the flood signal (different from fire). Move people, animals, seed and key 
  |        stores to the high-ground refuge (a hill, or upper floors of a stone building) NOW.
  +-- Shut off and cool stoves and fires; bury or cap wells in the flood path if possible.
  +-- **[!] Stay out of moving water.** 15 cm of fast water can knock a person down; 60 cm 
  |     can carry a vehicle. Do not walk or drive into flooded roads. Rope and float at ponds.
  +-- After: treat ALL water as contaminated; boil; discard food touched by floodwater; clean and 
        disinfect wells and pump to waste (§16.1); latrines will have overflowed: watch for diarrhoeal 
        outbreaks for weeks (§12.3); dry buildings slowly; ventilate mould; check dams and cisterns.
```

Reading the land: build 2 m (vertical) above the highest flood debris line or at least 100 m horizontally from the bank on a valley floor if you cannot measure; keep a staff gauge (post marked every 10 cm) at the river and log it daily in spring.

### 18.5 Blizzard and extreme cold

```
START: Whiteout, wind, -30 or colder forecast by signs (falling pressure, wind shift, cloud wall)
  |
  +-- People or animals outside?  -> Bring everyone in NOW. Travel only for emergencies, with a rope or partner.
  +-- Guideline rope or poles between house, barn, well, latrine?  
  |     NO -> **[!] People die within a few steps of their own door in a whiteout.** Put poles at 
  |           5 m spacing with tags showing direction, or a hand-rope line, before the first blizzard.
  +-- Indoor: ration fuel (heat one room), check chimney, air vents and doors for snow (CO and fire 
  |     risk), shovel and axe inside, water within reach, watch for frostbite and hypothermia, 
  |     check animals at set times along the guideline.
  +-- After: dig out doors, chimneys, vents, well-head and lanes first; check roofs for snow load 
        and ice dams (§17.4, §17.5); roll call by name list; stay out from under steep slides.
```

---

## 19. FROZEN PIPES, PUMPS, BARRELS AND TROUGHS

See → v06-c04 §11 (freeze protection, "the Alberta chapter"), v01-c01-water (water storage).

**Rule 1:** water standing still in a pipe above frost depth freezes. Frost depth is 1.5-2.5 m (use 2.4 m for anything you cannot afford to lose). **Rule 2:** ground covered by snow, straw or a building freezes less deeply than bare, packed ground (do not clear snow from over a buried line).

### 19.1 Five freeze-proofing methods (use more than one)

Bury below frost depth; drain after each use (weep hole, slope to the source); insulate (straw, sawdust, manure, snow, soil); heat; keep it moving (a trickle can still freeze at −30 °C, so do not rely on it).

### 19.2 Frozen hand pump or windmill pump

```
START: Handle stuck or pump gives nothing in the cold
  |
  +-- Thaw with WARM (not boiling) water or warm cloths over the head.
  |     **[!] No open flame on pipe fittings, plastic or the stuffing box. Do not beat a frozen 
  |     pump with a hammer. Boiling water on cold cast iron can crack it.**
  +-- Once thawed, pump and check for a split pipe or cracked head (leaks at joints).
  +-- Prevention: 3 mm weep hole in the drop pipe about 0.3 m below frost depth (about 2.7 m) so 
  |    the water above drains when you stop; prime with a cup of water; box and straw the head; 
  |    light oil in the head and tallow in the stuffing box turn hard in cold.
```

### 19.3 Frozen or burst pipes, hoses and ditches

Pipes under a driveway or path freeze first (no snow cover). Bury at 2.4 m or slope to drain fully. Hose, plastic and clay pipes burst when ice expands: drain them every autumn. Close the head gate and leave irrigation ditches empty before freeze-up or ice will block and break the banks. Barrels: drain and bring in, or fill about 90% so ice has room.

### 19.4 Livestock water in winter

```
Trough frozen?  
  -> Chop a hole daily with a pole or chisel (stock can fall in); better, a trickle from a spring or a 
     tank in a heated barn; solid wood cover with an air gap helps; check dugouts: ice 0.6-1 m 
     thick in Jan-Feb; keep a covered hole open (boards and straw); never stand on drawn-down ice.
Animals not drinking?  -> They get dull, dry droppings, colic: open water and offer warm (not hot) water.
```

### 19.5 Well house and spring freezing

Insulated well house with double plank and straw or sawdust walls at least 30 cm thick, tight door, bank of soil around the base. A small lamp in a metal can inside is a fire hazard: use only with ventilation and no straw touching it. Keep snow on the ground over a buried pitless adapter. Keep a lid on a spring and let the overflow trickle.

---

## 20. COMMUNICATIONS FAILURES: SIGNALS, COURIER, RADIO, PRINTING

See → **v05-c06** (communications: signals, couriers, radio, Morse, antennas, letterpress); wire telegraph, crystal sets and tuned circuits are in v09-c03 §4; paper, ink and copying in v07-c06.

**Principles:** use more than one method; pre-agree every signal and write it down; a message not acknowledged is not delivered.

### 20.1 "The message did not get through"

```
START: No answer / no receipt
  |
  +-- Wait twice the expected time. Receipt by next courier or schedule?  -> if not, treat as lost.
  +-- Resend by a SECOND route (courier AND signal AND radio if you have them). Send duplicates 
  |    and say "second copy".
  +-- Was the signal PRE-AGREED and the time/ place agreed (schedule windows, e.g. 08:00 and 16:00)?
  |     NO -> Fix the plan: meeting of both keepers of signals; write the code on a card; test.
  +-- Is the message UNAUTHENTICATED (could be forged)? -> Use a weekly challenge word (never sent by radio) or courier confirmation.
```

### 20.2 Sound, mirror, flag, beacon failures

| Symptom | Likely cause | Fix |
|---|---|---|
| Alarm not heard | Wind, hills, rain, snow cover, wrong device | Move the bell or horn to a high point; test on a calm day and record range (whistle 0.5-1 km, horn 1-3 km, bell 2-5 km [?]) |
| People confuse signals | Too many, no all-clear | Keep to about six; 4 long = all clear; teach every child by age six; drill quarterly |
| Mirror flash not seen | Beam too narrow, no line of sight, wrong schedule, haze | Slightly scratched mirror gives a wider cone; V-sight aiming; retest on a clear day; send slowly (5-8 wpm). **[!] Never look at the sun in the mirror; never flash at aircraft or road drivers** |
| Flag unreadable | No contrast, haze, snow | Dark flag against bright sky or snow, bright against forest; use a telescope or binoculars; use Polybius counts instead of an uncertain semaphore chart |
| Beacon did not light or lit by mistake | No fuel, wet, no rule | Roofed fuel piles (dry), day smoke pile, watchers, written rule: light only on the agreed signal; test only with notice. **[!] No beacon in drought, wind or without a 30 m firebreak of bare ground** |
| Smoke signal ignored | Not agreed | One fire = strangers; two = armed or large group; three = medical; keep to three |

### 20.3 Radio tree (extends §9.2)

```
START: Radio gives nothing, or others cannot hear you
  |
  +-- POWER: voltage at the set at the labelled voltage? polarity right? fuse in? 
  |     (Reversed power kills a radio instantly: check twice; first power-up with a small fuse or 
  |      a lamp in series.)
  +-- ANTENNA: connected, long enough, high, clear of metal and trees? Dipole: 143/f(MHz) metres total; 
  |     quarter-wave vertical 71.5/f; at least 4-8 radials for a vertical; ground rod.
  |     **[!] Never transmit with no antenna or dummy load (50 ohm resistor or a lamp in a metal can). 
  |     Never touch an antenna while transmitting.**
  +-- BAND AND TIME: lower frequencies at night, higher by day. Regional (NVIS) on about 3-7 MHz with 
  |     a low dipole 3-10 m. Dead band? Try the next one.
  +-- HEAR NOTHING AT ALL for hours on every band?  -> Suspect a solar storm / aurora blackout 
  |     (a real concern at northern latitudes). Try again later; use couriers and signals meanwhile.
  +-- HUM: bad ground or dirty power; battery supply; move away from mains.
  +-- TRANSMITTER no output: oscillating? (Listen on a nearby receiver for a tone); tap on the coil; key; 
  |     use a crystal for stability; dummy load and a bulb for first tests (1-5 W).
  +-- You hear them but they do not hear you: low power, poor antenna, wrong schedule, or you are 
        transmitting over someone (listen first for a minute).
```

**Handheld radios:** battery aging is the common killer; keep spares and a charging plan (v05-c03). **Power budget example:** a station that listens 2 h and transmits 10 min a day at 5 W uses about 2.7 Wh/day [?]; a 12 V 20 Ah battery lasts weeks; in midwinter assume one-quarter of summer solar output.

**[!] Never open vacuum-tube transmitters or old CRT sets without knowing how to discharge capacitors: lethal voltages remain after power is off. Never put an antenna where, if it fell, it could reach a power line (keep at least 1.5 times the mast height away). Disconnect and ground the antenna lead in storms.**

### 20.4 Morse and operating problems

| Problem | Fix |
|---|---|
| Cannot copy | Learn by sound (Koch method: start with two characters at 15-20 wpm character speed, add one at a time, 90% rule); 15 min twice a day beats an hour a week |
| Sloppy sending | Even spacing; dot = 1, dash = 3; use a practice oscillator |
| Garbled messages | Slow down; send word count first and last (CHECK 12); numbers twice; keep texts under about 25 words |
| False orders | Weekly challenge word; courier confirmation for any order to act |

### 20.5 Courier line failures

| Problem | Cause | Fix |
|---|---|---|
| Courier late | Weather, injury, lost route | Send a second rider; waypoint markers; rest points every 15-25 km (5-10 km for runners) |
| Letter lost or wet | Single copy, no pouch | Duplicate copies, waxed pouch, carbon ink (not smudging ink) |
| Message delayed at gates | No authority | Letter of passage, priority classes (1 danger/medical; 2 trade/harvest; 3 news) |
| Tired animals | Over-working one horse | Fresh animals at stations; animal welfare (v02-c05) |
| No receipt | No log, no protocol | Station log signed in and out; receipt by next courier |

### 20.6 Pigeons

Pigeons only fly home to the loft where they were raised: breed them at the destination and carry them to the origin; train from 1 km outwards (5, 10, 20 km). Use as a side channel; hawks and storms take many [?].

### 20.7 Printing and type problems

| Mistake | Result | Fix |
|---|---|---|
| Unequal type height | Light and dark letters | Dress to a gauge; a 0.05 mm difference shows [?] |
| Too much ink | Filled-in letters, smear | Thinner layers |
| Too little pressure | Faint print | Add packing to the tympan |
| No proof | Permanent errors in every copy | Proof every forme before the run |
| Type sorts mixed up | Errors next job | Wash and return each letter to its box; counts |
| Type wears fast | Alloy too soft | Add antimony or tin (type metal is mostly lead with about 10-25% antimony and 3-12% tin [?]); test cast and 100 impressions |
| Ink will not stick or too runny | Wrong tack | Drawn between finger and thumb it should give a short string [?]; boil linseed oil varnish in small outdoor batches, lid and sand ready |

### 20.8 Lead and oil safety (printing)

Wash hands after handling type; no food, drink or smoking nearby; keep children and pregnant people away from casting; cast outdoors or very well ventilated; do not overheat the metal (fuming). Oily rags can self-heat and ignite: spread to dry or store in a metal can with water; boiling oil outdoors and never unattended.

### 20.9 Molten metal and water

**[!] Water on molten metal spits violently or explodes as steam.** Keep moulds, ladles and metal completely dry and preheated; never pour into a cold or damp mould.

---

## 21. MEDICAL TECHNOLOGY FAILURES

See → **v09-c04** (medical technology: sterilization, thermometry, microscopy, urine tests, blood typing, ether anesthesia, records), v03-c01, v03-c03, v03-c05 (clinical care and doses). **This chapter gives no doses.** Drug choice and doses come from labels or trained people (there is no separate pharmacy chapter).

### 21.1 "Did it sterilise?" (pressure cooker and oven)

```
START: Instruments or dressings to be sterilised; pressure cooker or oven available
  |
  +-- Method: PRESSURE COOKER/CANNER with a gauge or weighted valve?
  |     1. Clean first (blood and tissue off). 2. Wrap loosely in cotton, instruments open. 
  |     3. Water 2-3 cm, items on a rack above it. 4. Vent steam 10 minutes so all air leaves. 
  |     5. Reach pressure: sea level 15 psi (121 C); add about 0.5 psi per 300 m of altitude 
  |        (Alberta parkland is often 650-1,000 m: about 16-17 psi on a gauge).
  |     6. Time starts at full pressure, not when the stove goes on: 30 min for instruments, 
  |        45-60 min for dense packs. 7. Let pressure fall on its own; never open under pressure.
  |     CANNOT REACH 15 psi (many household cookers reach only 10-12 psi)?  
  |        -> It is NOT adequate in 30 minutes. Use a canner that can, lengthen to at least 60 minutes 
  |           at 10 psi and treat the result as uncertain, or use DRY HEAT.
  |
  +-- Method: DRY HEAT OVEN? Dry, clean instruments in a metal box or foil; oven thermometer INSIDE 
  |     the oven: 160 C for 2 h, or 170 C for 1 h, or 180 C for 30 min (start timing when the coldest 
  |     item reaches temperature). Do not exceed about 200 C (ruins steel temper, scorches cloth). 
  |     Cool with the door closed.
  |
  +-- Method: BOILING only?  -> 20 minutes; does NOT kill spores (tetanus, botulism). 
  |     Acceptable for minor use when nothing else exists; for surgery or childbirth use pressure or dry heat.
  +-- Chemicals (alcohol 70% 20 min, 0.5% bleach 10-30 min)? -> Disinfect, not sterile.
  |
  +-- Not sure it worked?  -> Assume UNCERTAIN; favour longer times. Indicators: colour-change tape if 
        salvaged; melt tubes (sulfur about 115 C and benzoic acid about 122 C show temperature, not time). 
        Keep a sterilization card with date, load, pressure/temperature, time held and operator.
```

**Common mistakes:** skipping the 10-minute vent; wrapping tight or sealing in plastic; timing from the wrong moment; sterile packs stored open (use within about a week if kept closed and dry [?]); never cleaning first; trusting a cooker that cannot hold 15 psi. **[!] Never open a pressure cooker until the gauge reads zero; never seal liquids in tight glass.**

### 21.2 Thermometer not trusted / fever chart not helping

```
Check any thermometer against ICE WATER (should read 0 C) and BOILING WATER (about 100 C at sea level, 
about 1 C lower per 300 m). Write the error in the log and correct readings.
Reading a fever: 36.1-37.2 C normal; 38 C or more = fever; over 40 C or below 35 C = emergency.
Infant under 3 months with 38 C or more (rectal) = emergency (v03-c04).
Broken MERCURY thermometer?  **[!] Ventilate; keep children and pets out; do NOT vacuum or sweep; pick 
up beads with two stiff papers or sticky tape into a sealed, labelled jar stored outdoors; never wash down a drain.**
Wrong site or time? Axilla 5 min (reads low), mouth 3-5 min (not for small children), rectal 2-3 min 
(infants; hold still; never a glass mercury thermometer in a struggling child).
```

### 21.3 Microscope shows nothing useful

```
START: Nothing, blur, or only bubbles and dust
  |
  +-- LIGHT: even, bright? Use a window facing bright sky (not direct sun), white card reflector, or a lamp 
  |     with a water-filled flask condenser. **[!] Never aim a mirror at the sun while looking through it.**
  +-- LENS clean? Soft lint-free cloth only (not a finger). Wipe oil off after oil-immersion use.
  +-- FOCUS stable? Low power (100x) first, then up.
  +-- SLIDE: thin film or a drop under a coverslip lowered at an angle (avoids bubbles); the smear 
  |     should be thin enough to read newsprint through.
  +-- WHAT YOU SEE: bubbles, plant fibres, pollen and fat drops are the commonest false alarms for eggs.
  +-- GRAM STAIN everything pink? -> Over-decolourised: use alcohol only 5-15 seconds, rinse at once. 
  |     Practise on a smear of your own cheek cells.
  +-- Cannot calibrate size? -> Red blood cell about 7 micrometres, hair 60-100, roundworm egg 45-75; 
        count how much of the field they fill; write "field is about X micrometres wide" on the instrument.
```

**[!] Safety:** do not stain or smear suspected tuberculosis sputum at home (inhalation hazard; heat-fixing does not reliably kill the bacteria). Wear gloves, work near an open window, soak slides in bleach or boil them; never taste or sniff specimens.

### 21.4 Urine test gives a surprise

| Finding | Check first | Next |
|---|---|---|
| Sugar (Benedict's test green to brick red) | Breastfeeding (milk sugar), large vitamin C, some drugs give false results | Repeat on a morning sample; consider diabetes, v03-c05; a single test is not a diagnosis |
| Protein (heat-and-vinegar cloud that stays) | Fever, hard exercise, very concentrated urine | Repeat morning sample; **protein with swelling, headache or high blood pressure in pregnancy is serious (v03-c04)** |
| Cloudy, burning, fever | Old sample full of bacteria | Fresh clean-catch midstream; fluids; treat by label/skilled advice |
| Dark amber | Dehydration | Fluids; rehydrate (§12.3) |
| Persistent yellow-green foam | Bile pigments | Liver or bile duct disease: seek skilled help |

**[!] Copper reagents (Benedict's) are poisonous: label clearly, never use cooking or drinking vessels. Do not taste urine.**

### 21.5 Stool test: worms or not?

```
Anaemia, poor growth, itch? -> Look at stool (fresh, pea-sized, thin wet mount with saline and iodine) 
and, for pinworm, the tape test (first thing in the morning).
Egg SEEN on more than one slide, or symptoms clearly fit?  -> treat per v03-c03 and label advice.
Only bubbles, plant fibres, pollen, fat?  -> False alarm; do not treat.
Salt flotation: saturated salt solution, 15-20 min under the coverslip; some heavy eggs (flukes, many 
tapeworm eggs) sink and are missed.
```

### 21.6 Transfusion decision tree (Grade B-C; emergencies only)

```
START: Massive blood loss, patient dying without blood. Trained team, typed donors, clean saline and 
       sterile tubing available?
  |
  +-- NO  -> Do NOT improvise a transfusion. Control bleeding (pressure, tourniquet, v01-c04), 
  |          fluids by mouth if conscious, warmth, flat position.
  +-- YES -> 1. Type patient and donor (ABO) with known sera; two people check labels ALOUD, twice. 
  |          2. CROSS-MATCH: donor red cells + patient serum. ANY clumping = incompatible; do not transfuse. 
  |          3. Screen the donor by history (well, no fever or jaundice, hemoglobin ok by copper 
  |             sulfate drop test); donate no more than about 10% blood volume (about 400-450 mL); 
  |             at least 8 weeks between donations; none from pregnant or breastfeeding people.
  |          4. Rh typing is impossible early: Rh-negative given Rh-positive risks later reactions 
  |             and harm to the babies of girls and women; accept this only when death from blood 
  |             loss is otherwise likely, and RECORD it.
  |          5. Give slowly (citrate lowers blood calcium); watch the patient continuously.
  |
  +-- SIGNS OF REACTION (shaking chills, fever, back pain, chest tightness, flushing, fast heartbeat, 
      falling blood pressure, dark urine, bleeding from needle sites)?  
        -> **STOP THE TRANSFUSION AT ONCE.** Keep the vein open with clean saline, keep warm and 
           flat, give fluids, save the bag, tubing and samples, write it down. Most deadly reactions 
           are labelling and typing mistakes, not technique.
```

**Rouleaux (red cells stacking like coins) look like clumping but disperse if you add a drop of saline and re-look.** Cold agglutinins, dry spots and bubbles also give false clumps; read within 2-5 minutes.

### 21.7 Ether anesthesia: emergency flow (for an already-trained pair only)

*This is a troubleshooting card for people trained under v09-c04 §4, not instructions for beginners. Local or nerve block first; salvaged modern agents second; ether only if the patient will die without surgery. **The book gives no ether-making method; use only salvaged pharmaceutical-grade ether.***

```
START: Patient under open-drop ether and something is wrong
  |
  +-- Fire or sparks, stove or lamp within reach of the vapour?  
  |     -> **[!] STOP. Put out or move the source. Vapour is heavier than air and creeps along the floor; 
  |        it is explosive across a wide mix with air. Nothing with a flame or spark within at least 3 m 
  |        (more is better); never use cautery.**
  +-- Breathing SLOW (below about 8 per minute), shallow, jerky, or stopped?  Blue or gray lips? Pupils wide?
  |     -> STOP ETHER. Remove the mask. Tilt the head back and lift the jaw. Clear the mouth (suction, 
  |        finger sweep). RESCUE BREATHS until it returns (v01-c04). The heart often continues for minutes 
  |        after breathing stops: act at once.
  +-- VOMITING?  -> Roll to the side, head slightly down, suction; vomit entering the lungs is the 
  |        commonest killer on a full stomach. (Fasting 6-8 h beforehand; if not possible, prefer local block.)
  +-- Patient struggling and holding breath (excitement stage)?  
  |     -> Normal at the start: hold gently, continue ether STEADILY (not faster), watch the airway; 
  |        no heavy pressure on chest or neck.
  +-- Patient too light (blinks to eyelash touch, moves to cutting)?  -> Slowly increase; 
  |     signs of surgical plane: regular breathing, eyelash reflex gone, pupils small to medium, jaw relaxed.
  +-- Cold, shivering?  -> Keep warm; ether cools the body.
  +-- After the operation: remove the mask, patient on side, stay until awake and speaking clearly 
        (20-60 min); record everything (anesthesia card).
```

**Always:** two people (the watcher never operates and never leaves); wire-frame gauze mask held a few centimetres from the face; petroleum jelly on lips and cheeks; ether kept out of the eyes. Old ether forms explosive peroxides: discard opened ether after about 6 months and unopened after about 12 [?]; **if crystals show at the cap or in the liquid, do not open, shake or move the bottle; clear the area.**

### 21.8 Vaccine or drug stock may be spoiled

```
Vaccine stored warm?    -> Weaker, not dangerous; record the exposure; use for tetanus in a wound 
                           (a lethal disease) rather than none.
Vaccine may have FROZEN (aluminium-adjuvant vaccines are ruined by freezing)?  
   -> Shake test against a control vial that was never frozen: the frozen one settles into clear liquid with 
      flakes within minutes; a good one stays cloudy much longer [?]. Discard if it settles fast.
Reconstituted (mixed) vial?  -> Often use within hours; discard the remainder.
Needle or syringe reused between people?  -> Never; if forced, pressure-sterilize or at least boil 20 min 
      and use for one person's repeated doses only.
Drug dosing needed?  -> Label or trained person; this book gives no doses; if no label survives, do not guess.
```

### 21.9 Records failing

One page, one patient, one date format (write the month as a word); units next to every number; never erase (one line through and initial); numbered pages; a second copy in a separate building; a one-page index of every patient. Records are private to the care team and patient (v08-c06).

### 21.10 Home-made medicine warnings (do not do)

Do not inject any home-made extract. Crude penicillin trials are a late, topical-only research project (Grade C); mouldy bread is not penicillin. Do not dissolve drugs in an unknown liquid (the 1937 diethylene glycol disaster). Do not make ether, chloroform or nitrous oxide from this book. Do not culture pathogens or "test" with them. Do not attempt variolation.

---

## 22. FEVER, DIARRHOEA, BREATHING TROUBLE: BEDSIDE TRIAGE

See → v09-c04 §6 (bedside diagnostics and reference ranges), v03-c01, v03-c02, v03-c04, v03-c06, v01-c04.

**Reference ranges (adults unless stated; rough [?]):**

| Measure | Normal | Worrying | Emergency |
|---|---|---|---|
| Pulse per minute | 60-100 | above 100 at rest; below 50 | above 130 or below 40; irregular with faintness |
| Breaths per minute | 12-20 | above 25 | above 30, or below 8; blue lips |
| Temperature | 36.1-37.2 C | 38.0-39.4 C | above 40 C or below 35 C |
| Urine | 4-6 times a day | dark and scanty | none for 12 hours |
| Child 1-5 y pulse | 80-130 | | above 160 or below 70 |
| Child 1-5 y breaths | 20-30 | above 40 | above 50, or chest drawing in |
| Newborn breaths | 30-60 | above 60 | grunting, pauses, blue |

### 22.1 Fever tree

```
START: Person feels hot / fever 38 C or more
  |
  +-- Newborn or infant under 3 months?  -> **[!] EMERGENCY.** Keep warm (not hot), feed, seek the 
  |     most skilled help at once (v03-c04).
  +-- Stiff neck with headache and rash, confusion, seizure, or cannot be woken?  -> **[!] EMERGENCY.** 
  |     Isolate others, fluids if awake, skilled help.
  +-- Fast breathing, chest drawing in, or blue lips?  -> **[!] EMERGENCY.** See 22.3.
  +-- Wound red, hot, spreading, red streaks?  -> infection / sepsis risk: §5.2 NOW.
  +-- Recent childbirth (after day 2-3) or after surgery?  -> infection warning; clean, drain, watch hourly.
  +-- Diarrhoea or vomiting too?  -> §22.2 (dehydration is the killer).
  +-- Fever pattern comes and goes in cycles, travel from or to malaria zones?  -> note pattern; v03-c03; 
  |     malaria is a regional issue.
  +-- Otherwise: rest, fluids, light clothes, cool cloths, fever chart every 4-6 hours (time, 
        temperature, pulse, breaths, intake and output), watch for the danger signs above. 
        Many fevers are viral; antibiotics are not for colds and flu. 
        Isolate if others are sick (§12.3).
```

### 22.2 Diarrhoea and vomiting tree

```
START: Watery diarrhoea or vomiting
  |
  +-- Signs of DEHYDRATION: very thirsty, dry mouth, sunken eyes (and soft spot in infants), skin pinch 
  |   goes back slowly, little or no urine, listless?
  |     -> Oral rehydration: 1 litre CLEAN water + 6 level teaspoons sugar + 1/2 teaspoon salt; small 
  |        sips often (a spoon or cup every minute or two), continue even if vomiting (small amounts). 
  |        Keep breastfeeding infants. **No honey for infants under 12 months.**
  +-- Blood in stool, high fever, or severe belly pain?  -> serious: isolate, ORS, skilled help.
  +-- Several people sick?  -> Outbreak: §12.3; boil all drinking water; check the well (§16.1), 
  |     latrines, food, and hands (soap and water after the toilet and before food).
  +-- Not improving in 2-3 days, or any child very weak?  -> escalate (v03-c02, v03-c03).
```

### 22.3 Breathing trouble

```
START: Fast, laboured or noisy breathing
  |
  +-- Choking or sudden after eating?  -> airway first aid (v01-c04).
  +-- Wheeze with a known asthma history?  -> sit upright, calm, reliever if any survives, warm moist 
  |     air; skilled help if lips blue or cannot speak.
  +-- Cough, fever, fast breathing, chest drawing in (children: above 40 per minute worrying, above 50 
  |     emergency)?  -> pneumonia risk: fluids, upright, warmth, skilled help.
  +-- After smoke, fire or enclosed-space work?  -> fresh air at once; suspect carbon monoxide 
  |     (§17.7) or smoke injury; watch for hours.
  +-- Stops breathing?  -> rescue breaths and CPR (v01-c04).
```

### 22.4 When to stop and ask for the most skilled help available

Fever in a newborn; blue lips; seizure; confusion; red streaks from a wound; severe belly pain with a rigid belly; heavy bleeding that will not stop; difficult labour; no urine for 12 hours; any child who becomes floppy. If no skilled person exists, do the safe supportive things listed and keep watching hourly; record what you saw.

---

## 23. WALLS, MASONRY AND EARTH-BUILDING FAILURES

See → **v06-c01** (timber framing), **v06-c02** (masonry and earth building, chimneys), v06-c03 (roofs, insulation), v04-c03 (brick, lime, mortar). *Pass 2 note: v06-c01 and v06-c02 were not re-read for this pass; the trees below use general building practice and the crack tree of §7.5. Check each against the chapter and add its section numbers in pass 3.* **[?]**

### 23.1 Wall failure triage

```
START: Something is wrong with a wall
  |
  +-- Wall BULGING, leaning, or a HORIZONTAL crack mid-height, or the roof is pushing the top out?
  |     YES -> **[!] Collapse risk.** Everyone out of the building and out of the fall zone (about 
  |            the height of the wall). Prop from OUTSIDE with raking timbers on stout footings; 
  |            then tie across the top (tie beam, ceiling joists nailed to every rafter), add 
  |            buttresses. Do not rebuild under an unsupported wall. Spreading rafters often 
  |            mean missing ceiling joists or collar ties (v06-c03 §3.3).
  |     NO  -> next
  |
  +-- DIAGONAL crack widening toward the top from a corner or opening?
  |     YES -> Settlement: find water at the foundation (drainage, roof run-off, flood, 
  |            spring thaw frost heave). Redirect water; underpin or buttress; measure the 
  |            crack monthly with two pencil marks on a stake; do not plaster over a moving crack.
  |     NO  -> next
  |
  +-- Hairline VERTICAL cracks, stable?   -> Shrinkage; fill with lime or clay mortar.
  +-- Mortar powdery, falling out?        -> Too weak a lime or dirty sand; rake out, re-point 
  |                                           with proper lime mortar (v04-c03).
  +-- Surface crumbling or flaking in spring?  -> Frost damage: porous or underfired brick or 
  |                                           stone soaked by water; cap the wall, render with lime, 
  |                                           stop splash-back, fix gutters and drainage.
  +-- Earth/cob/adobe wall slumping, soft, washed at the base?  -> Water: raise the plinth 
  |                                           (stone base 30 cm or more), widen the eaves 
  |                                           (50 cm or more), plaster with clay or lime, 
  |                                           keep snow and splash away.
  +-- Damp climbing the wall?  -> Missing damp-proof layer (tarred paper, bark, flat slate); 
                                              rising damp or splash; ventilate.
```

### 23.2 Bulge or lean: first-hour actions

1. **Evacuate** the building and clear the fall zone.
2. **Do not enter** to rescue belongings.
3. **Prop** from outside; **tie** at the top; **drain** water away from the foundation.
4. **Record**: sketch the crack and the date on a stake.
5. Rebuild or underpin only with a competent builder. A bulging wall in a thaw or after a flood can fall in minutes.

### 23.3 Chimney and stove-wall faults

| Symptom | Likely cause | Fix |
|---|---|---|
| Smoke in room | See §2.4 | See §2.4 |
| Chimney stained or damp on the room side | Condensation (cold flue) or leaking mortar joints | Insulate or warm the flue; re-point; burn dry wood |
| Brickwork around the stovepipe scorched or charring | No clearance or missing thimble | **[!] Stop using.** 45 cm to combustibles for single-wall pipe; use a masonry or metal thimble; no single-wall pipe through ceiling, attic or wall |
| Mortar crumbles in a chimney | Acid condensate or heat | Re-point; inspect annually; line with fired clay if available |

### 23.4 Floors and foundations

Water inside a cellar: ditch the uphill side, drain away from the walls, raise the cellar floor above the highest spring water table, and keep the cellar for cold storage only on well-drained ground (→ v06-c06 §9.1). Heaving doors in winter: check frost heave under footings; keep snow and straw banked or insulate; do not dig out the soil next to a footing in frost.

### 23.5 Plaster, limewash and clay render failures

| Symptom | Cause | Fix |
|---|---|---|
| Plaster cracks and falls | Applied on a frozen or damp wall, wrong sand, too thick a coat | Do wet work May to August; keep it damp 7 days while curing; thinner coats; clay plaster 3 sand : 1 clay with chopped straw [?] |
| Limewash rubs off | Too thin or not cured | Several thin coats on a damp surface; protect from frost for days |
| Plaster stays damp | Vapour trapped | Open to vapour on the cold side (§17.3) |

**[!] Lime and cement burn skin and eyes: gloves, goggles, wash with water. When slaking quicklime, add lime to water, never water onto a pile of lime.**

### 23.6 Working at height

Roof work: two people, a rope to a chimney or ridge anchor, never in wind, ice or darkness. Never climb a snow-covered or iced roof: rake from the ground.

---

## 24. SALVAGED EQUIPMENT WILL NOT WORK

See → **v09-c06** (salvage and reverse engineering), v09-c03 (electronics), v05-c03 (electricity, batteries), v05-c04 (engines). *Pass 2 note: v09-c06 was not re-read; the decision tree below is general practice. Verify its hazard list against the chapter in pass 3.* **[?]**

### 24.1 First: is it safe to touch and work on at all?

```
START: Found equipment (machine, vehicle, tank, battery, electrical gear, chemicals)
  |
  +-- Fuel, gas, chemical, battery, tank or cylinder present?
  |     YES -> **[!]** Treat as hazardous until proved otherwise.
  |            - Smell of gas/fuel/chemical? Do not enter; ventilate; no flame or sparks.
  |            - Pressurised cylinders or tanks (propane, oxygen, acetylene, anhydrous ammonia): 
  |              leave sealed, mark, move only if you know how; never cut, strike, heat or open. 
  |            - Unknown liquids and powders: do not mix; do not taste or smell; do not burn.
  |            - Batteries swollen or leaking: remove, do not charge, store outdoors on a non-combustible base.
  |            - Fallen power lines or downed wire: treat as live; do not touch or cut (§9.3).
  |  
  +-- Old buildings with crumbly insulation or pipe lagging that may be asbestos?  
  |     -> Do not sweep, burn or break it; wet it and leave it; avoid the dust.
  |
  +-- Safe?  -> Go to 24.2.
```

### 24.2 Salvage test order (all equipment)

1. **Look**: swelling, leaks, corrosion, cracks, missing parts, rodent damage.
2. **Clean and dry** gently.
3. **Turn by hand**: does it move freely (motors, engines, pumps, hinges)? Seized = do not force.
4. **Power with a protected supply**: right voltage and polarity (check twice), a small fuse or lamp in series for the first power-up, a dummy load for transmitters.
5. **Run light**, then loaded, and watch for heat, smoke, noise.
6. **Log** what works and what does not (equipment log).

### 24.3 Common salvage failures

| Symptom | Likely cause | Fix |
|---|---|---|
| Dead battery in a vehicle or tool | Self-discharge, sulfation | Charge slowly; if it will not hold charge or a cell is dead, replace; lead-acid emits explosive hydrogen: ventilate, no sparks |
| Engine seized after long storage | Rust in cylinders, water in oil | Remove plugs, oil the cylinders, wait, turn gently by hand (§6.2) |
| Fuel in salvaged tank is bad | Gum, water, microbes | Filter through cloth, drain water from the bottom, mix with fresh, expect poor running (§6.4) |
| Rubber belts, hoses, tyres cracked | Age | Replace; leather or rope belts and rawhide are substitutes (v04-c04, v04-c05) |
| Electronics dead after power-up | Reversed polarity, wrong voltage, failed capacitors, corrosion | Check supply; clean contacts with alcohol and a brush; reflow cold joints; swap a known-good part |
| Stored hydraulic or oil fluid is milky or gummy | Water or age | Drain, flush, replace with a plant or animal oil as a stop-gap [?] |
| Tools rusted or dulled | Moisture | Oil, derust with sand or vinegar, sharpen, re-temper if overheated (§8.4, §12.7) |

### 24.4 Reverse engineering: when you cannot work out how it works

```
Describe what it should do (input, output). 
Draw it. Mark every moving part and where force comes in and goes out. 
Take it apart only in a clean area, one subassembly at a time, laying parts out in order and photographing 
or sketching each step. 
Find which part is worn, broken or blocked (the cheap weak part first: seal, belt, bearing, valve, spring). 
Replace with the nearest copy you can make; test; record the dimensions in the community notebook.
```

### 24.5 Do not salvage for this book

Weapons, explosives and pathogens are outside this library. If you find them, secure and avoid them.

---

## 25. GRAIN, HAY AND STORAGE HAZARDS: HEATING, DUST, GAS, BINS

See → v02-c03 (food preservation), v02-c05 (livestock feed), v06-c06 §7.1, §11.1 and §12 (fire and storage hazards), v08-c04 (community logistics).

### 25.1 Hay or grain is hot, steaming or smells sweet-burnt

```
START: Hay stack or grain heap warm, steaming, or smells of burnt sugar or tobacco
  |
  +-- **[!] SELF-HEATING FIRE RISK.** Damp hay (above about 20% moisture [?]) heats from bacteria and can ignite.
  |     1. Alert others; have water and many people ready; a fire team on standby.
  |     2. Probe the core by hand with an iron rod: if it is too hot to hold for a few seconds, 
  |        fire is close.
  |     3. Pull the stack apart OUTSIDE and AWAY from barns and houses, in small piles; wet them; 
  |        be ready for flames when air reaches the hot core. Do not fight from inside the stack.
  |     4. Never stack hay damp: cure and dry first; build stacks with air gaps and a roof.
```

### 25.2 Grain going musty, caking, or hot

Moisture is the cause. Dry grain below about 13% moisture [?] before storing; spread and dry, sift, remove damaged; store in dry, airtight containers; do not store on bare earth. Badly mouldy grain: **discard and do not feed** (mycotoxins). Burn or bury it away from animals.

### 25.3 Mouldy hay or silage and animal illness

Cough, runny nose, weight loss, abortions or sudden deaths in stock fed mouldy hay or grain: stop that feed; give clean dry feed and good ventilation; do not feed visibly mouldy or dusty hay to horses or breeding stock. **Wear a damp cloth over mouth and nose when handling mouldy straw or hay (farmer's lung).**

### 25.4 Dust explosions: mills, bins and workshops

**[!] Flour and grain dust, and fine sawdust, can explode in a closed room if a spark, flame or hot bearing meets a cloud.** Keep dust down; ventilate; no open flame; no hot work in a mill; sweep daily; store shavings and sawdust in metal bins; keep stoves away.

### 25.5 Entering a bin, silo, cellar, cistern or sealed room

```
Is anyone going in?
  -> **NO ENTRY ALONE.** Rope and harness, a watcher outside whose only job is the person inside, 
     fresh air blown or fanned in for at least 15 minutes (an hour for a closed tank), a second rope. 
     Grain can bury and trap a person who walks on it; fermenting silage or damp grain can make 
     lethal gas; closed tanks can lack oxygen. A candle is not a dependable test. 
     If someone collapses: do not follow in; haul by rope; first aid at the surface (§16.7).
```

### 25.6 Rodents, insects and damp in stores

Raise containers off the floor; metal or clay bins with lids; keep floors clean of spills; cats and traps; sieve and sun or freeze insect-infested grain; keep salted and smoked meat cold, dry and ventilated (slimy, foul or green = discard).

### 25.7 Canned or jar food danger

**Bulging, spurting, or an off smell: do not taste. Botulism risk. Discard safely.** For safe canning and pressure, see v02-c03.

---

## 26. SETTLEMENT-LEVEL FAILURES: SANITATION, WATER, WORK, MORALE

See → v06-c06 (settlement), v08-c01 to c06, v03-c02, v03-c06.

### 26.1 Layout mistakes that cause repeated trouble

| Symptom | Likely cause | Fix |
|---|---|---|
| Recurring diarrhoea or typhoid-type illness | Latrine, barn, manure or graveyard uphill of or within 30 m (50-60 m in sand) of the well | Re-site the waste source; the well wins; clean and disinfect the well; boil water until fixed |
| Spring mud in lanes | No drainage, clay soil | Ditch, crown the lane, gravel or corduroy (log road); boardwalks on the main lane |
| Snow drifts bury lanes and doors | Buildings or fences across the wind | Snow fences 15-20 m upwind; reorient future lanes |
| Frequent chimney or workshop fires | Forge or kiln within 15 m, hay near homes, no clearances | Move hazards downwind and apart (forge 15-30 m); metal ash cans; inspection day twice a year |
| Fire barrels freeze | Exposed, no insulation | Heated shed; stock sand |
| Break strip regrows weeds | Not ploughed | Disc or plough twice a season, or graze |
| Neighbours quarrel over sites and distances | No agreed plan | Use the layout table in v06-c06 §2; council decides (v08-c01, c02) |

### 26.2 Work and roles failing

```
Fire team doesn't turn out?  -> No drills, no ownership: drill twice a year, rotate roles, share duties fairly.
No one knows the skill?  -> A skill held by one person is a hazard: train a successor within 6 months; 
                              every role has two trained people.
Wardens (fire, water, sanitation, watch, storekeeper) absent?  -> appoint and write the duties (v06-c06 §13.1).
```

### 26.3 Morale and fatigue (links §10.6)

Check on the withdrawn; rest days; shared meals and stories; reduce overwork; rotate the hard jobs; keep one trusted information channel and correct rumours quickly (v03-c06, v08-c06).

### 26.4 Annual calendar prompts (what usually fails if skipped)

| Season | Check |
|---|---|
| Early spring | Fire breaks cut before green-up; flood staff gauge; chimneys swept; ditches and culverts cleared; spring melt: dams, spillways, wells |
| Late spring | Peak wildfire risk: lookout daily, grab bags, inspection day |
| Summer | Fire-ban days: no kilns or forges in wind; haystack temperature; refill fire barrels; irrigation |
| Autumn | Plough fire break; stack wood 15 m from houses; sweep chimneys; drain exposed pipes and barrels; sand stockpile; snow fences; insulate wells; do not do wet masonry work |
| Winter | Night watch; guideline ropes up; chimney cap daily; snow-load watch; fire barrels in heated shed; trough ice daily |

### 26.5 Drills

Twice a year: fire drill (alarm, headcount, bucket line in 5 minutes), evacuation (two routes to the refuge), storm (guideline rope with a blindfold), flood (move key stores to high ground). A village that practises loses fewer people.

---

## 27. WORKED EXAMPLES (HOW TO USE THE TREES)

### 27.1 Example A: "The new well made people sick"

*Observation:* three families on the new hand-dug well have had diarrhoea for two days; children worst.
1. **Stop and make safe:** switch all drinking water to boiled water (§1.4); start ORS for the dehydrated (§22.2).
2. **Describe precisely:** when did it start; did anyone not use the well and stay healthy? *Result: the one family that uses the creek is well.* So: not a general illness; the well is the common factor (§12.3).
3. **Follow §16.1:** rain last week? *Yes.* Cover cracked? *Yes, a plank missing.* Latrine within 30 m? *The new latrine is 18 m away and uphill.* Two causes.
4. **Fix:** cover and apron; move the latrine trench (the well wins); disinfect and pump to waste (v01-c01-water); keep boiling until a week of no illness; record in the log (§28.2).
5. **Root cause:** the siting rule in v06-c06 §2 was not used. Pin the table in the meeting house.

### 27.2 Example B: "The house is cold and the wood is gone by February"

*Observation:* the stove runs hard but the room is 8 C at night; frost inside the north wall; the woodpile is half empty at 1 January.
1. **Safe first:** check CO signs (§17.7): no headaches. Check the chimney top. Fine.
2. **Fuel:** wood is partly green: wet wood wastes heat. Split and use only the dry stack for the stove; stack the rest to season.
3. **Drafts:** on a windy night, smoke-test the frames and plates (§17.2): the sill plate and the loft hatch leak; chink and seal.
4. **Frost on the wall:** moist air reaches the cold north wall (§17.3). Seal air leaks first; cook with the lid on; vent 2 cm; reduce the humidity to about 30-40%.
5. **Layout:** move beds to one room of about 25 m2 near the stove; shutters on all windows at dusk.
6. **Re-plan the wood:** about 2 cords per tight room, 6 cords for a whole house [?]; count against the cold days left (§11.1 style); cut dry wood in spring.
7. **Record** what changed; check in a week.

### 27.3 Example C: "Smoke on the horizon at 4 pm in May"

*Observation:* a column of dark smoke to the northwest; a strong northwest wind; dry grass.
1. **Bearing and wind** (§18.1): the fire is upwind, perhaps 6-8 km; fire could cover 1 km in 5-10 minutes.
2. **Decision:** prepare with a 30-minute limit, and send the watch to take a second bearing. Barrels full; roofs wet; animals to the ploughed field; grab bags loaded; woodpile moved from beside the wall.
3. **Re-decide at 10 minutes:** the front is under about 2 km and moving: **evacuate now** to the gravel pit refuge by the rehearsed route; headcount by name list; open gates for livestock.
4. **After:** walk the perimeter; soak hot spots; boil water; review the fire break and why it failed (§18.2).

---

## 28. CROSS-REFERENCE MAP (UPDATED) AND LOCAL TROUBLESHOOTING LOG

### 28.1 Cross-reference map

| Tree | Primary chapters |
|---|---|
| §1 Water | v01-c01-water, v03-c02, v03-c01, v05-c02, v06-c04 |
| §2 Fire and stoves | v01-c03, v05-c02, v01-c02, v06-c03, v06-c06 |
| §3 Crops | v02-c01, v02-c02, v02-c06, v07-c04, v07-c05, v06-c04 §10 |
| §4 Animals | v02-c05, v07-c04, v03-c01, v06-c04 |
| §5 Wounds | v01-c04, v03-c01, v03-c03, v03-c05, v09-c04 §2 |
| §6 Engines | v05-c04, v05-c02, v05-c03, v09-c02, v09-c06 |
| §7 Brick/pottery | v04-c03, v04-c06 |
| §8 Forge | v04-c02, v05-c02, v09-c02 |
| §9 Radio/electrics | v05-c03, v05-c06, v09-c03, v09-c06 |
| §10 Conflict | v08-c01, v08-c02, v08-c04, v03-c06, v08-c06 |
| §11 Food shortage | v01-c05, v02-c01..c06, v08-c03, v08-c04 |
| §16 Wells and water works | v06-c04, v01-c01-water, v05-c01, v06-c06 §4 |
| §17 Cold house | v06-c03, v05-c02, v01-c02, v01-c03 |
| §18 Fire, flood, storm | v06-c06, v01-c01 (threat), v05-c06 §2-3 |
| §19 Freeze protection | v06-c04 §11, v01-c01-water |
| §20 Communications | v05-c06, v09-c03 §4, v07-c06, v04-c01..c02, v04-c06 |
| §21-§22 Medical technology and triage | v09-c04, v03-c01..c05, v01-c04 |
| §23 Walls/masonry | v06-c01, v06-c02, v06-c03, v04-c03 |
| §24 Salvage | v09-c06, v09-c03, v05-c03, v05-c04 |
| §25 Storage hazards | v02-c03, v02-c05, v06-c06 §7, §11, §12 |
| §26 Settlement | v06-c06, v08-c01..c06, v03-c02, v03-c06 |

### 28.2 Local Troubleshooting Log (template; copy by hand)

```
LOCAL TROUBLESHOOTING LOG                                  Page ____
Date: __________   Recorder: __________   ID no.: ____
Symptom (what, where, since when):  ___________________________________
What changed just before (weather, fuel, person, repair, visitor)?  ______
Tree used (section number):  ______      Steps tried (in order, one change at a time):
 1. ___________________  Result: ________
 2. ___________________  Result: ________
 3. ___________________  Result: ________
Root cause found:  ______________________________________
Fix that worked:   ______________________________________
Materials and time used:  ___________________________
How to prevent it next time:  _________________________
Who else should know / who was taught:  ______________
Copied to second book on: ________
```

Keep a numbered page index at the front. One copy in the chapter binder and one in a separate building.

---

## 29. Uncertainty register for Pass 2 (what to verify first)

| Item | Status |
|---|---|
| All figures marked [?] | Verify locally and against the source chapter |
| Altitude correction for pressure cookers (about 0.5 psi per 300 m) | Physically sound; check how your cooker's gauge behaves (v09-c04 §8.3) |
| Frost date 20 May and 100 frost-free days | Working figure from v10-c02; local records override |
| Snow load 2.0 kPa, 6 cords per house, 2 cords per tight room | v06-c03; test with local observation |
| Zinc sulfate footbath for foot rot | Traditional; test on one animal [?] |
| Hay moisture threshold 20%, grain 13% | Rules of thumb [?] |
| Ether safety distances and storage times | v09-c04; conservative; use more distance when in doubt |
| §23 masonry and §24 salvage trees | Built without re-reading v06-c01, v06-c02, v09-c06; verify |
| Radio ranges, courier speeds | v05-c06 [?] |

---

## Revision log

- **Pass 1** (initial draft): Wrote 11 core trees plus extras, general method, quick-reference and cross-reference map. Based on chapter titles in the project at time of writing (Vols 1-5, 7-9, and V10 c01). Detailed figures marked [?] should be verified against the source chapters in the next pass; later passes should re-read newly added chapters (especially v09-c06 salvage, v10-c01 timeline) and add deeper trees (e.g. glass, lime, soap, brewing, textiles, leather, paper, medical devices).

- **Revision pass 2** (2026-12-02). *Nothing from pass 1 was cut except the specific unsafe items named below.* Re-read chapters added or revised since pass 1: **v06-c03, v06-c04, v06-c06, v05-c06, v09-c04, 00-front-matter and QA-report**. 
  - **Safety and accuracy fixes** (from QA-report open items): removed the **"tongue test" on a 9 V battery** (§9, §9.1); removed **copper sulfate foot-rot advice** for sheep (toxic) and replaced it with a zinc sulfate footbath caution (§4.2); withdrew **wood-ash lye water as a coagulant** (§1.1-1.2); added **honey/infant** warnings (§5.3, §11.3, §12.3, §22.2); added a **starter-fluid warning** (§6.3); added **lime slaking order** and **water-on-molten-metal** warnings (§7.3, §20.9); added a **power-line / do-not-cut** rule (§9.3); added a **quench-oil fire** warning (§8.4); added **grindstone speed** note (§6.5); corrected **meat temperature to 74 C** (§4.3); fixed **canonical chapter numbers** (header and §0: water is `v01-c01-water`, medical tech is v09-c04, no pharmacy chapter, comms is v05-c06); aligned the **frost date** (20 May), **bleach strengths** and **quarantine** length (14 days when unknown) with v10-c02 and the QA log.
  - **New trees:** §16 wells, pumps, cisterns, dugouts, dams, irrigation, well-digging danger; §17 cold house (heat, drafts, frost, ice dams, roof overload, CO, chimney fire); §18 wildfire, structure fire, flood, blizzard; §19 freeze protection; §20 communications (signals, courier, radio, Morse, printing); §21 medical technology failures (sterilisation, thermometer, microscope, urine and stool tests, transfusion, ether anesthesia, vaccines, records); §22 fever, diarrhoea, breathing triage with reference ranges; §23 walls and masonry; §24 salvage; §25 grain, hay and storage hazards; §26 settlement-level failures; §27 three worked examples; §28 updated cross-reference map and a local log template; §29 uncertainty register. Index, quick-reference sheet and §12 pointers were updated.
  - **Known gaps for pass 3:** re-read v06-c01, v06-c02, v06-c05 (roads, bridges, fences, mills), v07-c01, v07-c03, v09-c01 (mining, coal gas: no flame tests in coal workings), v09-c03, v09-c05 (no nitrate extraction; leave anhydrous ammonia sealed), v09-c06 and v10-c02/c03/c05 and add their section numbers; add trees for glass, lime, soap, brewing, textiles, leather, paper, bridges and fences, mining hazards, mills; add CPR to the first-aid cross-references once v01-c04 gains it; tighten numbers where the QA report still lists disagreements (calories, salt, wagon distances, fuel shelf life); consider printable one-page cards for the top 10 trees; field-test every [?] value locally.
