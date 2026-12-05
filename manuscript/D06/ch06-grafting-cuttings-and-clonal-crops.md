# D06 Chapter 6: Grafting, cuttings and clonal crops

Volume D06, Advanced agriculture, genetics and seed preservation. Arithmetic re-run in code: `manuscript/D06/calc/ch06_calc.py`, output `ch06_calc.out.txt`. Numbers marked `[UNVERIFIED]` are collected in section 17. Not field tested: no graft or cutting was made in writing this chapter.

Sources folded in: the potato, garlic, perennial and vegetatively propagated crop passages of the central Alberta library Vol 2 Ch 1 (`central-alberta-library/v02-c01-gardening-seeds.md`, sections 3, 5.1, 6.1, 6.6, 6.8, 7), the perennials passage of Vol 2 Ch 6 and its pass 4 addendum (`central-alberta-library/v02-c06-soil-permaculture-pass4-addendum.md`, row 7.5: plant seedling crabapples and wild-type plums from local stock now, graft or bud good ones later), and D06 ch 1 section 3 (recalcitrant seed). The grafting, cutting and tuber technique details are written from the author's general knowledge of fruit growing and nursery practice. No source for them was read in this run, no web lookup was made, and `registers/SOURCE-CACHE.md` holds no earlier lookup on grafting. Treat each technique detail and each success rate as a working instruction to be tested on a small scale.

Region: central Alberta baseline (about 53 degrees N, winters to about minus 35 degrees C, a frost-free season of roughly 100 to 120 days [UNVERIFIED]). Dates are planning values; each is followed by the plant sign that fixes the real date.

## Purpose and when to use this chapter

Seed makes a new individual. Many of the most useful food plants cannot be kept true by seed at all, or not in a useful time. An apple grown from a pip is a new variety, almost always poorer than its parent, and bears fruit after five to eight years [UNVERIFIED]. A potato grown from true seed is a new, variable plant. Garlic seldom sets seed. Rhubarb, horseradish, raspberries and Jerusalem artichokes are kept by pieces. These plants are **clones**: every plant of a clone is a piece of the same original plant, and has the same genes. This chapter tells you how to take pieces and make new plants: grafting and budding (fruit trees and some shrubs), cuttings and layering (currants, gooseberries, willow, some others), and the tubers, cloves and crowns that you plant year after year.

Its value is two things. You can keep a good variety you will never see again, an orchard tree that took years to bring to fruit, a potato that does well on your soil. And you can multiply a single good plant into a planting. Its weakness is disease: a clone carries all of its diseases into every piece, and nothing in a clonal crop cleans them out. That is why this chapter's rules on hygiene (section 9) and records (section 12) matter as much as the cutting.

If you have one hour: read sections 1, 3 and 8 (potato and garlic, which every community uses). If you have a season: raise rootstocks (section 6.1) and graft apple or plum in spring (sections 6.3 to 6.5).

## 1. Safety warnings first

1. **Grafting knives are sharp and the cuts are done towards your hand.** Whittle only away from the body and the holding hand. Use a thick leather or cloth guard on the thumb, rest the wood against a bench, and never cut while the knife blade is faster than your attention. Keep a clean cloth, clean water and a bandage at hand (A03 for wounds). Sharp knife means safe knife: a dull blade slips. Sharpen as in A04, and strop before each session.
2. **Hot wax burns and burns the house.** Grafting wax is melted in a double container (a tin in a pan of water) away from naked flame, with a lid on the pot, a damp cloth and a bucket of sand ready. Never leave melted wax alone. Do not heat wax or resin over open fire in a shed with dust and shavings. Wax fumes are irritating; work with the door open.
3. **Many of the plants here are toxic in part.** Leaves, bark, wilted foliage and the kernels of stone fruits (cherry, plum, apricot, chokecherry) contain cyanogenic compounds [UNVERIFIED; A03]; the seed inside an apple pip also does. Do not chew bark or twig tips to "test" them, do not feed prunings to animals in quantity, and burn or bury prunings away from animals. **Rhubarb leaves** are poisonous (Vol 2 Ch 1 section 6.8); eat the stalk only. **Potato foliage, berries, sprouts and green tubers** are poisonous; cut away all green and sprouted parts before eating (Vol 2 Ch 1 section 6.1). Garlic and onion are safe for people but toxic to dogs and cats.
4. **Disease moves on knives, hands and wood.** One cut with an infected knife infects the next graft. Clean the knife between each plant (section 9). Do not graft from or onto a plant that has dying branches, oozing cankers, mottled leaves, or a blackened branch tip curled like a shepherd's crook (a sign of the bacterial disease fire blight, if present locally [UNVERIFIED]). Do not take seed potatoes, cloves or crowns from any plant that was sick.
5. **Do not eat the stock.** Seed potatoes, seed garlic and bulbs saved for planting must not be eaten in a hungry winter (Vol 2 Ch 1 section 7; ch 7 of this volume: **the seed-is-not-food rule**). Guard them as next year's life.
6. **Treated seed tubers are poison.** Seed potatoes dusted with fungicide, and grocery potatoes sprayed with sprout inhibitor, must not be eaten and the second kind should not be planted either (Vol 2 Ch 1 section 6.1 and section 7).
7. **Do not plant from sprayed orchards or contaminated land** (old fuel storage, treated lumber, railway yards; Vol 2 Ch 1 section 2.1). Wood and tubers take up residues.
8. **Ladders, saws and pruning at height.** Do not work alone in a tree; use a stable ladder and a second person.

## 2. Prerequisites and cross-references

- D06 ch 1: moisture and seed storage; section 3 of ch 1 for which seed cannot be dried (recalcitrant).
- D06 ch 3 section 8: numbers of parent plants (a clone has zero spread; population size is a different problem for clones, see section 12).
- D06 ch 4: selection by choosing which plant to propagate; ch 5 for crossing (a fruit variety is born as a cross seedling and then copied by grafting).
- D06 ch 7: reserves, two-site rule, registers; ch 9: pest and disease; ch 11: knives, wax, tape and record tools.
- A02 (library Vol 2 Ch 1 sections 5.1, 6.1, 6.6, 6.8, 7.3 and the perennial list; Vol 2 Ch 6 section 7.5): garden crops and perennials in short form.
- A03 and D03: wounds, poisoning; A04: sharpening, wax and metal; A06: bench, shed and cellar; A07 ch 1 and 2: balance, percentages, binomial arithmetic; A08: who holds the register of varieties.
- B02 and B03: frost dates and season; C10: agricultural collapse and plant stock after failed crops.

## 3. Principles: why a graft takes and a cutting roots

**The cambium.** Under the bark of every woody stem is a thin green layer, the cambium, which grows new wood inward and new bark outward. A graft is a cut piece of one plant (the **scion**, the top part you want) fixed against a cut piece of another (the **rootstock** or **stock**, the root part) so that the cambium of one touches the cambium of the other along as much length as possible. The two cut faces heal into a callus, join, and grow as one plant. Everything about grafting is the management of that thin contact: exact cutting, tight binding, sealing against drying, and careful timing.

**Compatibility.** Grafts take between plants that are closely related: apple on apple or crabapple; pear on pear or quince (a different, looser relation); plum on plum or hardy plum species; cherry on cherry. Apple does not take on plum; stone fruit does not take on pome fruit [UNVERIFIED]. If unsure, try a few grafts and count.

**Why a rootstock matters in central Alberta.** The roots decide winter hardiness at the base, tolerance of wet or alkaline soil, vigour and tree size. A tender variety grafted onto a hardy root may survive; a hardy variety on a tender root dies at the soil line. The union (graft point) and the first 30 cm above it are the part most killed by winter frost and by mice. In central Alberta use stocks raised from seed of locally hardy trees (crabapple, hardy plum, hardy cherry) or from stocks sold by prairie nurseries, if any remain, and graft high enough that the union stays above the snow and is protected from voles (section 6.7).

**The scion decides the fruit.** All the variety's qualities (fruit, hardiness of the branch wood, ripening date) come from the scion; the rootstock influences only the root-dependent qualities. Hence the collection rule: you keep the variety by keeping scionwood alive, not by keeping seed.

**Season and tissue.** Grafting is done in the dormant or early spring season, before the scion buds open. The scion is cut earlier, while it is dormant, and stored cold. The stock is cut at the moment its sap begins to rise, a little later. A dormant scion on an awakening stock is the standard match.

**Cuttings** work in the opposite way: a piece of stem, root or leaf-bud forms new roots at its cut end, and the buds above form a new top. Some plants root readily (willow, poplar, currant, gooseberry), others only under mist and heat (many fruit trees), and some not at all from cuttings (apple, most hardy plums). Easy-rooting species are propagated by hardwood cuttings and many others by suckers, layers and divisions, which already have roots.

**Clonal crops and disease.** A tuber, clove or crown is a piece of its parent and carries its parent's viruses and fungi. Over the years the load rises (section 9). Seed from true seed or bulbils can start new, partly cleaner lines (potato true seed is low confidence, Vol 2 Ch 1 section 6.1; garlic topsets, section 8.4).

## 4. Which plants, which method, which season

Expected success rates are planning values for a first-time worker in the open [UNVERIFIED]; skilled workers get more. Season windows are for central Alberta [UNVERIFIED].

| Plant | Best method | Season | Expected take, beginner | Notes |
|---|---|---|---|---|
| Apple, hardy crabapple | whip-and-tongue or cleft graft; chip or T-bud | graft late April to mid May; bud late July to mid August | 40 to 70 per cent | Local seedlings as stock; Vol 2 Ch 6 addendum 7.5 |
| Plum (hardy), cherry (sour or bush) | graft on hardy seedling plum or cherry; bud | as above | 30 to 60 per cent | stone fruit are touchier |
| Pear | graft on pear seedling | as above | low in zone 3, many varieties not hardy [UNVERIFIED] | marginal |
| Currant, gooseberry | hardwood cuttings; mound layers | cuttings in early spring or fall; layers in spring | 50 to 80 per cent | easy |
| Raspberry | suckers (lift in spring), tip layers, root cuttings | April to May | 80 per cent or more | replace canes every few years |
| Saskatoon (Amelanchier), haskap (honeyberry) | division of suckers; softwood cuttings in June to July; layering | spring or early summer | 30 to 60 per cent from cuttings | most saskatoons are grown from seed or suckers |
| Willow, poplar, red osier dogwood | hardwood cuttings | spring | 70 per cent or more | for wind-break, withies, fodder |
| Rhubarb, horseradish | crown division; root cuttings | April to May | 90 per cent or more | easy |
| Strawberry | runners | summer | 90 per cent or more | easy |
| Potato | seed tubers, whole or cut | plant May; chit March to April | 90 per cent sprout if sound | section 8 |
| Garlic | cloves | plant late September to early October | 90 per cent or more | section 8 |
| Jerusalem artichoke, Egyptian walking onion | tubers; topsets | spring or fall | 90 per cent or more | persistent; contain it |

Not covered: tender fruit trees (peach, apricot, citrus) that do not survive central Alberta; they would need a heated building (A05 for heat), and tissue culture (cleaning a virus-infected clone in a laboratory) is named as a limit of this volume.

## 5. Materials and tools

Quantities for 60 grafts, 100 cuttings and a 100 m2 potato plot (script).

| Item | Quantity | Substitute |
|---|---|---|
| Grafting knife with a single bevel and a straight edge, 7 to 10 cm blade | 1 sharp, 1 spare | a thin sharp pocket knife; a cutlery or razor-sharp blade ground flat on one side (A04) |
| Secateurs or pruning shears, bypass type | 1 | a small saw and knife (A04); a sharp, thin hand saw for cleft grafts on 20 to 50 mm stems |
| Hone and strop | 1 | fine sandstone; leather belt rubbed with tallow |
| Binding: waxed cotton string, strips of cloth dipped in wax, raffia, rubber strips | 15 m for 100 grafts (about 15 cm per graft, assumed) | strips of rubber from a salvaged tyre tube or glove, cut into 5 mm strips; waxed cord |
| Grafting wax | about 300 g for 100 grafts (about 3 g each, assumed) | pitch or resin softened with fat and beeswax; traditional mixes are mostly resin with some beeswax and a little tallow, in proportions that must be tested on waste wood [UNVERIFIED] |
| Labels | 1 per graft | wooden tags, pencil |
| Rootstock plants | 1 per graft; see section 6.1 | pot or bed of suckers or seedling trees |
| Damp storage medium for scionwood (moss, sawdust, damp paper) and sealable bag or jar | one per variety | clean damp sacking inside a box |
| Bench, light, clean water, clean cloth, bucket of sand | one set | any table |
| Hand tools for planting: dibber, trowel | 1 each | a pointed stick, a flat spade |
| Wire mesh or hard cloth for vole guards | 1 per tree | a collar cut from birch bark, a tin can with the ends removed, a bundle of spruce boughs |

Make a grafting set in a cloth roll (knife, strop, string, labels). Pick up nothing else until the graft is in.

## 6. Grafting and budding

### 6.1 Raising rootstocks

1. In autumn, collect fruit of hardy crabapples (or wild-type plums, sour or bush cherries) from healthy local trees that have survived the winter. Rot the fruit in a pail for a week, wash out the seed and mix it with damp sand.
2. Hold at 1 to 5 degrees C for 60 to 90 days (cellar, or a buried box that does not freeze solid) to **stratify**; the seed will not sprout without this chill [UNVERIFIED]. Check weekly for mould and for sprouting.
3. Sow in spring in a nursery bed: rows 75 cm apart, plants 20 cm apart in the row. For 100 usable stocks, sow about 240 seeds, because roughly 70 per cent germinate and 60 per cent survive to pencil thickness (script section 4; both figures are assumptions); that is about 50 crabapple fruits at 8 seeds per fruit and 60 per cent filled seed. Nursery area for 100 stocks: 15 m2.
4. Keep the beds weeded and watered; thin to the strongest. By the second or third spring the stems are pencil thick (8 to 12 mm), the size for a whip graft.
5. The seedlings are variable. Choose by hardiness and vigour; discard weak, spiny or thin-barked ones. Keep a record of the source tree for each (section 12).

Rootstocks can also be raised by **stool beds** (mound soil over stumps cut to the ground; the shoots root and are separated) for some selected stocks; a layer-raised stock is a clone and is uniform [UNVERIFIED].

### 6.2 Scionwood: collecting and storing

1. **Choose the parent tree** carefully: healthy, productive, hardy, free of cankers and mottling (section 9). Record its variety name and location.
2. **Collect in winter**, while the tree is fully dormant and before the buds swell, in a period when the wood is not frozen hard (a mild spell; do not cut wood that shatters, which usually means below minus 10 degrees C [UNVERIFIED]). In central Alberta that is typically February to early March [UNVERIFIED]. Choose one-year shoots of the last summer's growth, pencil thick, straight, with plump leaf buds (not flower buds, which are fatter and rounder on pome fruit).
3. **Cut** lengths of 30 to 40 cm. A shoot 40 cm long with a bud every 3 cm has about 13 buds; after discarding the tip (soft, not winter-matured) and keeping pieces of four buds, about two usable pieces per shoot (script section 2). So 30 grafts need about 15 shoots.
4. **Label** every bundle at once with variety, tree, date, and tie in bundles.
5. **Store** wrapped in damp (not wet) moss, sawdust or paper in a closed bag or jar, at 0 to 4 degrees C, away from fruit (ripe fruit gives off a gas that harms buds) and where mice cannot reach them [UNVERIFIED]. A cool unheated cellar suits. Check every week for mould (discard mouldy sticks; wipe the rest) and for dryness (add a little water). A stick that has lost 15 per cent of its mass or has shrivelled bark is dead; for a 20 g stick that is 3 g (script section 13, an illustrative threshold [UNVERIFIED]).
6. Never store scionwood in the same bag as cut flowers, fruit or roots.

### 6.3 Whip-and-tongue graft (the main spring graft)

Use when scion and stock are the same thickness, 8 to 12 mm. Do it indoors at a bench or outside at the stock, in late April to mid May when the stock buds are just beginning to swell and the scion buds are still shut. Tie the date to the plant: the stock's bud scales begin to part. [UNVERIFIED.]

1. Cut the stock off at 20 to 30 cm above the ground (for a field graft) with one clean slanting cut, about 3 to 4 cm long, on a smooth side of the stem. For a stock lifted and grafted indoors ("bench grafting"), do the cut on the stem just above the root collar.
2. Cut the scion in the same way, a matching slanted cut 3 to 4 cm long, the cut face clean, flat and made in one stroke. The scion has three to four buds above the cut. Cut the top to a bud, sloping away.
3. On both cut faces, make a second small cut: a "tongue" cut one third of the way down from the tip of the slanted face, slit along the grain, 1 cm long. Do not cut down into the pith.
4. Slide the tongues into each other so that the two cut faces lock. The cambium (a green line just inside the bark) must meet on **at least one side**. If the scion is thinner than the stock, put it to one side of the stock so one edge lines up.
5. Bind tightly from the bottom upward with waxed string or rubber strips, covering every cut surface. The pressure of the binding is the contact.
6. Seal all exposed cut surfaces, including the scion's top, with wax (not too hot to touch bark: cool melted wax until it is just fluid).
7. Label with the variety. Do not move or knock the graft; a loosened scion fails.
8. Keep the stock watered but not soaked. If you bench-graft, hold the grafts at 18 to 21 degrees C in humid air for three to four weeks to callus [UNVERIFIED], then harden and plant out after frost.

### 6.4 Cleft graft (top-working a larger stock)

Use to convert a young tree or a stump of 20 to 50 mm to a better variety, or to change the top of a seedling. Work in early spring, as for the whip graft.

1. Saw the stock off cleanly and square; trim the surface smooth with the knife.
2. With a hatchet or heavy knife held in the middle of the cut surface, split down 4 to 6 cm. Hold the split open with a small wedge.
3. Shape each scion (two or three buds) into a long, even wedge, 3 to 4 cm, with the bark wider on the outside edge than on the inside.
4. Insert one scion at each side of the split, with the outer edge, with its bark, level to the cambium of the stock. The cambium of the scion must line up with the cambium of the stock; because the stock's bark is thick, set the scion slightly inward.
5. Remove the wedge. The stock grips the scions by its own pressure; bind if the split is wide.
6. Seal the top, the split and every exposed face with wax. Label.
7. Later, if both scions take, remove the weaker.

### 6.5 Budding (chip and T-bud)

Budding uses one bud on a sliver of bark instead of a whole shoot, so a single bud-stick can make several trees. It suits late summer (about late July to mid August [UNVERIFIED]), when the bark "slips" (lifts easily from the wood) and the buds on the current year's shoots are plump.

**T-bud.**
1. Choose a smooth stretch of stock stem near the ground, 10 to 15 cm above the soil, free of thorns.
2. Cut a T into the bark: a cross cut 1 cm wide, a down cut 2 to 3 cm. Lift the bark flaps gently with the back of the knife.
3. From the bud-stick, cut a bud with a thin shield of bark about 2.5 cm long and a thin film of wood. Remove the leaf blade, leaving the leaf stalk as a handle.
4. Slide the shield down under the flaps, all the way, so that the bud sits in the cut. Trim the top of the shield flush with the cross cut.
5. Bind from below to above, covering everything except the bud itself. Label.
6. After three to four weeks the leaf stalk falls away at a touch if the bud has taken (the bud is green and plump). Release the binding then. The bud sleeps through winter. In the following spring, just as growth begins, cut the stock off 5 cm above the bud and train the bud to grow.

**Chip-bud** (works when the bark does not slip, early spring or late summer): cut a shield of bark and wood from the bud-stick and a matching notch in the stock; fit the shield to the notch so the cambium lines up on at least one side; bind. [UNVERIFIED.]

Budding economy: bud sticks 25 cm long with eight usable buds; to put 40 stocks to bud at 70 per cent take, you need 66 buds, which is nine sticks (script section 3).

### 6.6 Bridge grafting and repairs

When rabbits, voles or frost have girdled a young tree (bark gone all round), the tree will die unless sap can still reach the roots. Cut scions long enough to span the wound, with a slanted cut at each end, and slip them under the bark above and below the girdle, with the cambium in contact on both ends; tack down with small nails, bind and wax. Several side by side make a bridge. This is a repair done in spring as sap rises [UNVERIFIED].

### 6.7 Aftercare

1. **Check** at three weeks. A taking graft shows green buds on the scion and a callus ring around the cut. A shrivelled, black or brown scion has failed; cut it off and, if the stock is alive, regraft (whip at lower point) the next season.
2. **Remove suckers** (shoots from the stock below the graft) every week in the first summer. They steal sap.
3. **Release the binding** after about six weeks [UNVERIFIED]; remove any wax, string or tape that would cut into the growing stem, but leave a collar if the graft is not yet firm.
4. **Stake** the first year's shoot against wind.
5. **Protect the base** in autumn. Put a collar of mesh, tin or bark around the lowest 30 cm of trunk and hill earth or snow around it, to keep out voles and mice. Do not wrap the stem in a way that holds water against it.
6. **Choose the union height** so the graft stays above deep snow, not below ground (below ground the scion roots and the stock effect is lost). For hardiness, a graft 30 to 60 cm above the ground is usual [UNVERIFIED].

How many grafts to make. The number needed for N live trees at a given take rate comes from the binomial calculation: to be 95 per cent sure of at least N trees (script section 1):

| Trees wanted | Take 80 per cent | Take 60 per cent | Take 40 per cent |
|---|---|---|---|
| 10 | 16 grafts | 23 grafts | 36 grafts |
| 20 | 29 | 42 | 65 |
| 50 | 69 | 96 | 149 |

The expected number at 60 per cent is 16.7 grafts for 10 trees, so the 23 means that a margin of about a third more protects against an unlucky run. All take rates are assumed [UNVERIFIED]; count your first season's takes and use the figure you observe.

## 7. Cuttings, layering and division

### 7.1 Hardwood cuttings (currant, gooseberry, willow, poplar, red osier dogwood)

1. In early spring (before bud break) or autumn after leaf fall, cut shoots from last year's growth, pencil thick, from healthy plants.
2. Cut into lengths of about 20 cm, with a bud near the top and a bud near the base. Make the top cut square above a bud and the bottom cut slanting below a bud, so that you never plant a cutting upside down.
3. Push into loose soil in a nursery row, two thirds buried (about 13 cm of a 20 cm cutting in the soil, script section 6), with one or two buds above ground. Firm the soil and keep it moist all summer.
4. Mulch to keep the soil from drying. Do not let the cutting dry before planting; wrap in damp sacking.
5. Roots form by midsummer; lift and transplant in autumn or the next spring.

Numbers (script section 6): a 1.5 m cane gives seven 20 cm cuttings; for 60 cuttings you need about nine canes. To get N rooted plants at a strike rate p, stick enough cuttings that the chance of N or more is 95 per cent:

| Rooted plants wanted | Strike 80 per cent | Strike 50 per cent | Strike 30 per cent |
|---|---|---|---|
| 10 | 16 | 28 | 49 |
| 30 | 43 | 74 | 127 |
| 100 | 135 | 224 | 381 |

All strike rates are planning values [UNVERIFIED]. Rooting hormone is not needed for the easy plants. Willow cuttings stood in water soaked with willow twigs are said to help others root [UNVERIFIED; test on a few].

### 7.2 Softwood cuttings (haskap, some shrubs)

Cut tips of the current growth, 10 to 12 cm, in June to July. Remove the lower leaves and half of the top leaves. Insert into a damp, sandy mix in a closed frame (a glass or clear-plastic cover over a box, in shade) that holds humidity. Mist or sprinkle several times a day and shade from midday sun. Roots take three to six weeks [UNVERIFIED]. Harden gradually. Success is lower and more variable than for hardwood cuttings; keep at least three times the number you need.

### 7.3 Layering

Bend a flexible low shoot to the soil, cut or wound a notch in the underside where it will touch soil, pin it down and cover with earth, leaving the tip upward. Keep moist. In a season or two the buried part roots; sever it and move it. Simple layering suits gooseberry and currant, raspberry tips (**tip layering**: bend the shoot tip and bury it), and many shrubs. **Mound (stool) layering** is for a plant cut hard to the ground in spring: as new shoots grow, heap soil to half their height; they root, and are separated the next spring. A stool of five mother plants giving six rooted layers each yields 30 plants a year (script section 7).

### 7.4 Suckers, divisions and root cuttings

- **Raspberry and saskatoon suckers.** Dig new shoots with roots in April or May and replant at once. For raspberry, ten canes per metre of row and a spread of ten new plants per metre per year gives 100 plants from 10 m of row (script section 7; an assumed rate).
- **Rhubarb crowns.** In spring, cut the crown into pieces each with at least one bud, 15 cm of root; replant 1 m apart. Rhubarb leaves are poisonous.
- **Horseradish root cuttings.** Pieces of root about as thick as a pencil, 15 to 20 cm long, planted flat or at a slant [UNVERIFIED]. It becomes a weed; place it where it can be dug out.
- **Strawberry runners.** Peg the runner plantlets; sever when rooted; plant out in August.

## 8. Tubers, cloves and crowns

### 8.1 Potato: seed tubers

The potato is the main calorie crop of Vol 2 Ch 1 and it is a clone. Everything in the plant that came from its parent tuber carries on.

1. **Source.** Use a locally grown tuber of an early to mid variety (library Vol 2 Ch 1 section 6.1), from plants that grew well and had no leaf roll, mosaic, blight or wilt. Grocery potatoes may have been treated with sprout inhibitor and may carry disease (warning 6).
2. **Size.** Seed pieces of 40 to 80 g (egg size) are standard [UNVERIFIED]. Smaller tubers (30 to 50 g) planted whole carry no cutting risk and are the safest seed; larger ones can be cut into pieces with at least two eyes each, of about 60 g.
3. **Chit.** Three to five weeks before planting (March to April), spread seed tubers in a single layer in a cool bright place at 10 to 15 degrees C, eyes up, until sturdy sprouts 1 to 2 cm long form [UNVERIFIED]. Do not use dark long white sprouts; those are from a dark store and are weak.
4. **Cutting.** If you cut, use a knife cleaned between each tuber (section 9), cut once or twice so each piece has at least two eyes and a chunk of flesh, cure the pieces one to two days in a cool airy place so that the cut face dries and forms a skin [UNVERIFIED], then plant. Never store cut seed in a heap.
5. **Planting.** Early to mid May when the soil is workable (about when it reaches 8 degrees C; Vol 2 Ch 1 seed table gives a sprouting minimum of 8 degrees), 8 to 10 cm deep, 30 cm apart in rows 75 cm apart (Vol 2 Ch 1 section 6.1 spacing).
6. **Seed arithmetic.** At 30 by 75 cm, there are 4.44 plants per m2, so 444 plants per 100 m2 (script section 8). The seed needed per 100 m2: 17.8 kg with 40 g pieces, 26.7 kg with 60 g pieces, 35.6 kg with 80 g pieces. At a yield of 2 kg per m2 (the middle of the library range of 1.5 to 3) the plot gives about 200 kg, a ratio of 7.5 kg harvested per kg of seed at 60 g pieces. So 14.7 per cent of the harvest, 10 per cent extra included for rot, must be kept for the next planting (script section 8). That is the seed-is-not-food share: set it aside first (ch 7).
7. **Harvest and store.** Dig after the vines die back; cure the tubers two weeks cool and dark, then store at 3 to 5 degrees C, in the dark, with air [UNVERIFIED]. Green from light: discard. Sort the seed lot at digging: choose tubers from the best plants and the best hills.

### 8.2 Keeping potato disease down

- **Hill selection.** At flowering or just before digging, walk the rows. Mark any plant with curled, crinkled or mottled leaves, stunting or wilt; do not take tubers from those hills. Dig the marked hills separately and eat or discard.
- **Tuber-unit planting.** For a small precious lot, plant the pieces of one tuber in adjacent places and label. If one piece shows symptoms, the whole unit is dropped (**tuber-unit selection**).
- **Late blight.** In cool wet weather, dark blotches with white fuzz underneath: cut and bury the vines at once and wait two to three weeks before digging so the spores on the soil surface die and do not reach the tubers (Vol 2 Ch 1 section 6.1). Do not compost diseased vines. Blighted tubers do not go into seed.
- **Rotation.** Do not plant potatoes on land that carried potatoes or tomatoes the year before (Vol 2 Ch 1 section 5.1 on rotation).
- **True seed.** Potato berries hold true seed. Seedlings are variable and need a full season to make small tubers, but a seed-raised line starts free of virus carried in tubers. Use only as an emergency way to renew stock (Vol 2 Ch 1 section 6.1, low confidence); do not eat the berries.
- **Fresh stock.** Every few years, bring in seed tubers from another community (ch 7) and grow them in isolation first. This is the most reliable cure of a decline in yield.

### 8.3 Cloves of garlic

Garlic is almost always a clone: it makes bulbs of cloves. Plant in late September to early October, 5 to 7 cm deep, mulch heavily (Vol 2 Ch 1 section 6.6). Harvest mid-July to August when the bottom third of the leaves have browned. Cure for two to three weeks in shade with air, then store cool and dry (Vol 2 Ch 1 section 7.3).

Seed stock arithmetic. At 10 cm in the row and 25 cm between rows there are 40 cloves per m2. An average bulb of eight cloves (assumed) planted over 10 m2 needs 400 cloves, or 50 bulbs; with 90 per cent survival you harvest 360 bulbs and keep 50 of the largest for the next planting, or 14 per cent of the crop by number and a larger share by mass (script section 10). For 50 m2: 250 bulbs of stock, 1,800 bulbs harvested.

Choice: plant the **largest cloves from the largest healthy bulbs**; the bulb size increases over the years (Vol 2 Ch 1 section 7.3). Do not plant the small cloves; they are for eating or to be planted as a trial for more.

### 8.4 Bulbils and topsets

Hardneck garlic makes a flower stalk with small bulbils; Egyptian walking onion makes topsets (bulbils at the top) which fall and root. Bulbils from healthy plants give small bulbs the first year and full bulbs the second or third; the virus and nematode loads are lower than the parent's but not zero [UNVERIFIED]. Ten stalks of about 30 bulbils each give about 300 (script section 10, assumed). Use this way to renew a stock after a bad year.

### 8.5 Garlic and onion disease

- **Nematode and white rot.** Some soil-borne diseases and a microscopic stem eelworm remain in the soil for many years. If a bed shows yellow, wilted garlic with white fluffy mould and tiny black seeds on the base of the bulb, do not plant any onion, garlic or leek there for at least several years and do not move soil or tools from that bed [UNVERIFIED]. Burn or deeply bury the plants; never compost.
- **Rot in storage.** Discard soft, mouldy, or shrivelled cloves; do not plant them.
- **Rotation** of three to four years, as for the rest of the alliums.

### 8.6 Other clonal food crops

- **Jerusalem artichoke:** plant tubers 10 cm deep in spring; it spreads and is hard to remove. Save only a few tubers; leave a few in the ground.
- **Horseradish:** see section 7.4.
- **Rhubarb:** division in spring every 5 to 10 years [UNVERIFIED].
- **Egyptian onion:** topsets, section 8.4.
- **Strawberries:** runners; renew the bed from fresh runners every three to four years because virus builds up [UNVERIFIED].

## 9. Disease and hygiene for clonal crops

A clone has no way to shed a disease by reproduction. So the rule is **prevent, rogue and replace.**

1. **Choose clean parents.** Take scionwood, cuttings and tubers only from plants that have been seen healthy through a full season, and record where they came from.
2. **Clean the tools.** Wipe the grafting knife, secateurs and saw with strong spirit or hold the blade for a minute in the flame of a small spirit lamp, between plants and between varieties; cool before cutting. Use a bucket of boiled and cooled water with a cloth. (Spirit strength not verified here.)
3. **Rogue.** Remove at once any plant that is off-colour, stunted, with leaf curl or mottling. Burn it or bury it deep. Never compost virus-affected or blighted material (Vol 2 Ch 1 section 2.5).
4. **Isolate new stock.** A new tuber or plant from outside goes into a quarantine plot, at least 10 m from the main stock, for one full season [UNVERIFIED]. It is observed, then admitted.
5. **Rotate.** Move the plot each year so soil-borne diseases do not build.
6. **Replace.** Renew stock every few years from the cleanest source: new nursery rows from fresh cuttings, fresh seed tubers, fresh bulbils, a trade with another community.

The arithmetic of why this matters is simple. Suppose 2 per cent of a stock is infected and every infected plant infects two more each year (a tripling of infected share, an illustration only [UNVERIFIED]). With no roguing the share runs 6, 18, 54 per cent and then reaches the whole stock in the fourth year. With half the infected plants found and removed each year it goes 3.0, 4.5, 6.8, 10.1, 15.2 per cent in five years. With nine out of ten removed, it falls to 0.6 and then below 0.2 per cent (script section 9). So **good roguing, done every year, is the control**, but it needs plants that you can see; a symptomless virus defeats it.

How many plants must be inspected to find a rare problem. If 2 per cent of a stock is affected, a random sample of 60 plants misses all of them 29.8 per cent of the time; to be 95 per cent sure of seeing at least one you must inspect 149 plants. If 5 per cent are affected, 60 plants miss all of them 4.6 per cent of the time (script section 9). Walk the whole planting, not a sample.

## 10. Recalcitrant seed and living collections

Some crops cannot be kept as seed in a store because their seed cannot be dried (**recalcitrant** seed; ch 1 section 3 gives the test: seed that will not dry below 15 to 20 per cent moisture, soft or fatty, dies if dried). For a central Alberta community these are few: the tree nuts of species that can grow here are mostly of the kind that need to be sown fresh or kept moist and cool [UNVERIFIED]. The same holds for the apple varieties, which cannot be kept as seed anyway, being clonal. The way to keep them is a **living collection**: a plot of live trees or plants, grown and tended, with scionwood or divisions as the way to spread them.

Rules for a living collection:

1. **One tree is not a collection.** Plant each variety at least twice, preferably at least at two separate sites (ch 7 two-site rule), so that fire, flood, a vole attack or a bad winter does not take all.
2. **Risk arithmetic.** Suppose each tree has probability q of dying in any year, and copies die independently (an optimistic assumption). The chance that one copy is dead within ten years is 18 per cent at q = 2 per cent, 40 per cent at 5 per cent and 65 per cent at 10 per cent. The chance that all copies are dead within ten years: with one copy 18, 40 and 65 per cent; two copies 3.4, 16 and 42 per cent; three copies 0.6, 6.5 and 28 per cent (script section 11). Hardiness failure is not independent between trees on the same site, so spread them.
3. **Replace losses at once.** If any copy dies, graft or root a replacement from a survivor in the next spring. With a 5 per cent annual loss and three copies, the chance that all three die in the same year is 0.0125 per cent (script section 11), so with prompt replacement a three-copy collection is very safe from loss by accident.
4. **Keep scionwood alive as a back-up.** A bundle of dormant scionwood in a cold cellar is a clone in a bag (section 6.2). Grafted onto spare stocks in spring, it gives a replacement. Keep two bundles in two places.
5. **A register.** For each variety: name, source, year planted, location, number of copies, last check, losses (section 12 and ch 7).
6. **Rate of new varieties from seed.** Raising seedlings from the best local fruit is the only source of new apple varieties. If 2 per cent of seedlings are worth keeping (an assumption), you must raise 149 seedlings to be 95 per cent sure of at least one and 313 for three (script section 12). The land needed for 150 seedlings at 3 m by 3 m is 1,350 m2, and the first fruit comes after about five to eight years. Do it only if land and years exist; first copy the good varieties you have.

## 11. Step-by-step: a year of clonal work in central Alberta

Dates are planning values [UNVERIFIED]; use the plant signs.

1. **January to February.** Check stored potatoes and garlic for rot, sprouts and drying. Plan the grafts: list the varieties wanted and the stocks available. Sharpen the knives.
2. **Late February to early March.** Cut scionwood on a mild day, label and store (section 6.2). Cut hardwood cuttings of currant and willow if the wood is not frozen; store them in damp sand in a cool place, or cut them just before planting.
3. **March to April.** Chit seed potatoes. Pot rootstock plants lifted for bench grafting. Make wax and tags.
4. **Late April to mid May.** Graft (sections 6.3 and 6.4) when stock buds begin to swell. Plant hardwood cuttings and divisions (section 7). Plant potatoes when the soil is workable.
5. **May to June.** Check grafts at three weeks; remove suckers; water. Hill potatoes. Take softwood cuttings in June.
6. **July.** Harvest garlic when the bottom third of leaves is brown. Bud (section 6.5) in late July where the bark slips. Walk the potato rows and mark sick plants (section 8.2).
7. **August.** Bud; release the string on summer-budded stocks. Dig early potatoes. Peg strawberry runners. Cure garlic.
8. **September to early October.** Dig potatoes before hard freeze; sort seed. Plant garlic. Layer shoots. Plant out autumn cuttings. Guard the trunks against voles.
9. **October to November.** Mulch; hill earth around young trees; put guards on. Store root crops and cloves. Make the register entry for the year.
10. **December.** Write up the take counts for the year (grafts made, grafts living, cuttings stuck, cuttings rooted) and set next year's numbers by them.

## 12. Records and a clone register

Because clones are single plants, the record is the variety. Keep one register in two copies in two places (ch 7).

For each variety or line: name or number; source (who, where, when); date received or made; method (graft, cutting, tuber); parent plant; number of copies and their locations; health notes each year (disease seen, rogue actions); losses and replacements; and a line "purpose" (fruit, fodder, windbreak). For each graft: date, scion variety, stock source, method, binding, wax, take result at three weeks and at the end of the season.

Record the **counts of takes** every season; your own success rate replaces the assumed one of this chapter and sets next year's number of grafts (section 6.7 table).

**Population and clones.** A clone has no genetic variation: one tree has the genes of one tree. The population arithmetic of ch 3 section 8 does not apply to a clone; what protects a clone is **numbers of copies at separate sites** and **a plan for new varieties from seed**. A community that relies on one apple variety, one potato variety or one garlic line has the whole crop on one set of genes, so that a disease that kills one kills all. Hold several varieties of each clonal crop, with different ripening dates and different susceptibilities, and spread them across plots. That is the same lesson as ch 4 section 9 on single pure lines.

## 13. Standard, constrained and emergency variants

- **Standard.** Certified virus-tested stock, tissue-cultured plantlets, heat-treated scionwood, nursery mist beds, standardised rootstocks.
- **Resource-constrained (this chapter).** Local seedling stocks, scionwood from tested trees, hand-sharpened knives, waxed string, healthy-plant selection and quarantine.
- **Emergency.** If you must start with almost nothing: plant seedling crabapple and wild-type plum from local stock now (Vol 2 Ch 6 addendum); they bear sooner as honest trees with unnamed fruit; graft the best of them later. Plant the rhubarb, horseradish, raspberry and Egyptian onion that are already in abandoned gardens (Vol 2 Ch 1 perennial list); take the divisions and tubers before you plan anything bigger. Do not eat the seed potatoes or garlic (warning 5).

## 14. Failure modes and troubleshooting

| Symptom | Likely cause | Action |
|---|---|---|
| Scion dry and shrivelled, buds black | wax missed a cut face; scion dried; stock buds opened before the scion | seal every cut; keep scionwood damp; graft earlier or store scionwood colder |
| Scion buds open then wither | no cambium contact; binding too loose; union dried | redo; cut flat faces; bind tight |
| Scion green but stock shoots take over | suckers below union | remove every week |
| Union breaks in the wind | graft too weak | stake; shorten the top; tie the tip |
| Callus but no growth | scion not dormant; chilling too short | store scion at 0 to 4 degrees C; graft before the scion buds break |
| Stock dies in winter, scion alive | tender rootstock; union too low; voles | use hardy stock; graft higher; guards |
| Bark of a tree eaten all around | rabbits, voles | bridge graft (section 6.6); guard in autumn |
| Cuttings rot | too wet; mould; dead wood | drain the bed; discard mouldy sticks; sharper, cleaner cuts |
| Cuttings green but no roots | too dry or too cold; wrong species | keep moist; mulch; use easy species |
| Potato plants stunted, leaves curled or mottled | virus in seed stock | do not save seed; rogue; bring fresh stock |
| Dark blotches and white fuzz on leaves in cool wet weather | late blight | cut and bury vines; wait 2 to 3 weeks before digging |
| Seed potatoes soft and wet in the pile | blight or bacterial rot; stored warm and wet | discard; cool, dry, dark storage at 3 to 5 degrees C |
| Garlic yellow with white fluffy base | white rot or stem nematode | burn plants; no alliums on the bed for years |
| Garlic bulbs get smaller each year | small cloves planted; virus load | plant the largest cloves; renew from bulbils or from another community |
| Wax burns bark | wax too hot | let it cool until it is just fluid; test on waste |
| Wax cracks off in frost | wax too brittle | add a little more fat; re-seal |
| Fewer takes than the table | skill; cold weather; poor scionwood | count; practise on willow and waste apple wood; change one thing at a time |
| Whole collection lost | one site, one copy | two sites, three copies (section 10) |

## 15. Quick-reference table

| Task | Number or rule | Reference |
|---|---|---|
| Stock size for whip graft | 8 to 12 mm, matched to scion | section 6.3 |
| Scion: buds | 3 to 4 buds per piece | 6.2 |
| Scionwood cut | Feb to early March, mild spell, dormant | 6.2 |
| Scionwood store | 0 to 4 degrees C, damp, weekly check | 6.2 |
| Graft date | late April to mid May, stock buds swelling | 6.3 |
| Bud date | late July to mid August, bark slips | 6.5 |
| Grafts for 10 trees at 60 per cent take | 23 | 6.7 |
| Stratify rootstock seed | 60 to 90 days at 1 to 5 degrees C | 6.1 |
| Seed for 100 stocks | about 240 seeds | 6.1 |
| Hardwood cutting | 20 cm, two thirds buried | 7.1 |
| Cuttings for 30 plants at 50 per cent strike | 74 | 7.1 |
| Potato spacing | 30 cm by 75 cm, 4.44 plants per m2 | 8.1 |
| Potato seed per 100 m2 (60 g pieces) | 26.7 kg | 8.1 |
| Share of harvest kept as seed | about 15 per cent | 8.1 |
| Garlic planting | late Sept to early Oct, 5 to 7 cm deep, 10 by 25 cm | 8.3 |
| Garlic seed cloves per m2 | 40 | 8.3 |
| Plants to inspect for a 2 per cent problem | 149 for 95 per cent certainty | 9 |
| Copies of each variety | at least 3, two sites | 10 |

## 16. Figure list

1. D06-F32. The cambium: a cross section of a woody shoot with the green layer shown, and the contact in a whip-and-tongue graft.
2. D06-F33. A whip-and-tongue graft in six panels: slanted cuts, tongue cuts, joined, bound, waxed, labelled.
3. D06-F34. A cleft graft on a stump: split, wedge, two scions, wax.
4. D06-F35. A T-bud in four panels: T cut, shield bud, shield inserted, bound.
5. D06-F36. A bridge graft over a girdled trunk.
6. D06-F37. A nursery plan: stratified seed beds, rootstock rows at 75 by 20 cm, a graft row and a record board.
7. D06-F38. Hardwood cuttings: the cut tops and bottoms, planted two thirds deep.
8. D06-F39. Chart: grafts needed against take rate for 10, 20 and 50 trees (table in section 6.7).
9. D06-F40. Chart: percentage infected over five years with and without roguing (section 9).
10. D06-F41. Chart: probability that all copies are lost in ten years against copies and annual loss (section 10).
11. D06-F42. A seed potato tuber with eyes marked, cut pieces, and a labelled tuber-unit row.

## 17. Sources and [UNVERIFIED] items

Sources:

- `central-alberta-library/v02-c01-gardening-seeds.md` sections 2.1, 2.5, 5.1, 6.1, 6.6, 6.8, 7 and the perennial and seed-saving lists: potato and garlic spacing, planting dates, safety, blight response, true potato seed caution, the clonal crops list.
- `central-alberta-library/v02-c06-soil-permaculture-pass4-addendum.md` row 7.5: seedling crabapples and wild-type plums now, graft or bud later; varieties listed as a wish list.
- D06 ch 1 section 3 (recalcitrant seed); D06 ch 3 section 8; D06 ch 4 section 9.
- Arithmetic: `manuscript/D06/calc/ch06_calc.py`, `ch06_calc.out.txt`. Binomial counts, seed potato and garlic arithmetic, scion counts, the roguing illustration and the copies-at-sites table are re-computed there. Not re-run by a second person.
- Technique details (graft cuts, bark slip dates, callusing temperatures, stratification, softwood cuttings) were written from general knowledge; no source was opened. No web lookup was made for this chapter (0 of 3 used).

**[UNVERIFIED] items for the verifier task:**

1. All take and strike rates, the seeds per fruit, the filled-seed and germination figures for rootstock raising.
2. The grafting and budding windows for central Alberta, and the plant signs used (bud scales parting, bark slip).
3. The scionwood cutting window (February to early March) and the temperature at which wood is too frozen to cut.
4. Scionwood storage temperature (0 to 4 degrees C), and the 15 per cent mass-loss discard threshold.
5. Stratification (60 to 90 days at 1 to 5 degrees C), bench-callus conditions (18 to 21 degrees C, three to four weeks).
6. Which plants cross-graft (apple not on plum; stone fruit not on pome fruit); hardiness of pear in central Alberta.
7. Cyanogenic compounds in stone-fruit leaves, bark and kernels; toxicity of rhubarb leaves, garlic to pets; fire blight presence in Alberta.
8. Wax composition (resin, beeswax, tallow) and quantity per graft (3 g); tape and string length per graft (15 cm).
9. Potato: seed piece sizes, chitting temperature and duration, curing and storage temperatures, cure time of cut seed.
10. Garlic: bulb size and cloves per bulb, bulbil effect on virus load, white rot and nematode statements.
11. The roguing illustration (tripling infected share); the 2 per cent seedling keep rate; the independence assumption of the loss table.
12. Years to fruit for a seedling apple (five to eight years); frost-free days of central Alberta; the 10 m quarantine distance.
13. Statements on rootstock effects (hardiness, vigour) and union height of 30 to 60 cm.

Chapter status: complete draft, written 2026-12-05 by task T5. Not specialist-reviewed.
