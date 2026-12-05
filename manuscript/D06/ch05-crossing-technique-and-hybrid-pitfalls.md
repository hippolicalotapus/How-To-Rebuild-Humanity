# D06 Chapter 5: Crossing technique and hybrid pitfalls

Volume D06, Advanced agriculture, genetics and seed preservation. Arithmetic re-run in code: `manuscript/D06/calc/ch05_calc.py`, output `ch05_calc.out.txt`. Numbers marked `[UNVERIFIED]` are collected in section 17. Not field tested: no cross was made in writing this chapter.

Sources folded in: the hand-pollination passage of the central Alberta library Vol 2 Ch 1 section 7.6 (`central-alberta-library/v02-c01-gardening-seeds.md`), the isolation and F1 passages of D06 ch 3 (sections 3 and 6), and the cross arithmetic of D06 ch 4 (section 7). Everything else here, in particular the crop-by-crop flower handling, is written from the author's general knowledge of plant breeding practice. No source for those details was read in this run and no web lookup was made. The registers (`registers/SOURCE-CACHE.md`) hold no earlier lookup on crossing. Every technique detail below is therefore a working instruction to be tested on a small scale, not a verified standard.

Region: central Alberta baseline (about 53 degrees N). The flowering windows given are planning values for a short season [UNVERIFIED] and change with the year; each is followed by the observation that fixes the real date on your own plants.

## Purpose and when to use this chapter

A cross is a deliberate mating of two chosen parents. You make one for three reasons. You want a trait that one variety has and your good local variety lacks (earliness, a disease tolerance, a seed colour). You want to refresh a line that has become weak from too few parents. Or you want to know what a seed packet or a stored F1 really is, so that you do not plant it and lose a crop to a misunderstanding. This chapter gives the hand methods for the main crop groups, the records that make a cross worth more than a guess, what to do with the first two generations, and why seed saved from a bought hybrid so often disappoints.

Use it after ch 3 (you must already be able to keep a variety pure) and ch 4 (you must know how many plants a cross needs). If you cannot yet keep one variety pure, do not start crossing; you will not be able to tell the results from accidents.

If you have one hour: read sections 3, 4 and 10. If you have a season: make the pea cross of section 7 as a first exercise, because peas are the easiest crop to cross and to check.

## 1. Safety warnings first

1. **Knives, forceps and scissors cut.** Emasculation uses fine pointed tools held near the fingertips. Work seated, with the plant at table height, in good light. Cut and pick away from your fingers and never hold a flower in the hand you cut with. Keep a clean cloth and a wash bottle at the bench. A small cut left unwashed in garden soil can become a serious infection (A03).
2. **Do not cross toxic or wild relatives.** Crops and their wild kin cross: wild oat with oat, wild radish and wild mustard with brassicas, wild cucurbits with squash, wild carrot with carrot, bitter nightshades with tomato and potato. The offspring can carry the toxic bitterness of the wild parent. This chapter uses only food and feed crops with known safe parents (as in ch 4 section 1). Never make a cross with a wild plant of unknown safety.
3. **Never taste-test a bitter squash, cucumber or melon.** Bitter cucurbit fruit can contain toxic compounds [UNVERIFIED; A03]. A bitter fruit from a cross is discarded, not eaten and not saved.
4. **Tomato and potato leaves, stems and green fruit are poisonous** (Vol 2 Ch 1 section 6.1). Wash hands after working tomato flowers before touching the mouth. Do not eat tomato fruit set from a cross until it is ripe.
5. **Pollen can sicken some people.** Maize, grass and cereal pollen, and mould spores on stored heads, cause hay-fever and asthma in some workers. If you wheeze, work with a damp cloth over mouth and nose, work in the morning, and wash hair and clothes after.
6. **Disease travels on tools.** A knife or forceps that touched a plant with bacterial or viral disease carries it to the next flower. Wipe forceps with strong spirit (the strongest drinking spirit or sanitiser you have; the effective strength is not verified here) or dip them in boiled-and-cooled water between plants. This also removes foreign pollen. Do not use any plant showing leaf mottling, wilt or rot as a parent.
7. **Treated seed is poison.** Dyed pink or blue seed is chemically treated and must not be used for any crossing that will be eaten or fed (Vol 2 Ch 2). Never use the seed reserve for experiments; take the experiment seed from a duplicate lot (ch 7).
8. **Do not lose the parents.** Keep seed of both parents, sealed and labelled, until the cross has been repeated and shown better for three seasons (ch 4 section 12).
9. **Bags of paper and string are fire fuel** near flames; keep them away from lamps and stoves.

## 2. Prerequisites and cross-references

- D06 ch 1 and 2: dry, store and test seed. You will need a germination figure for every parent lot.
- D06 ch 3: how a plant makes seed (section 4), selfers and crossers (section 4), isolation (section 6). A cross is the one case where you deliberately break isolation, and everything else must stay isolated.
- D06 ch 4: Mendel arithmetic, F2 sizes, backcross shares (section 7), selection method (sections 8 and 9), testing gains with a control (section 10).
- D06 ch 7: duplicate lots and a store for parents; ch 11: making forceps, bags, tags and a lens; ch 6: crossing is for seed crops; for a tree, shrub or tuber you propagate the good plant itself.
- A02 (library Vol 2 Ch 1 sections 6, 7 and 7.6): the garden crops and squash hand pollination in short form.
- A07 ch 2: percentage, power and logarithm arithmetic; A07 ch 1 for a balance.
- A04 for sharpening and for making fine tools; A03 and D03 for wounds and poisoning.
- B02 and B03 for frost dates and season length.

## 3. What a cross is, and what an F1 is

Each plant carries two copies of every gene, one from each parent. Where a variety is a long-maintained **inbred line** or a self-pollinating pure line (wheat, barley, peas, many tomatoes), nearly all its plants have the same two copies at nearly every gene; it is **homozygous**. A cross between two such lines gives seed whose plants are all alike (every plant gets one copy from each parent) and all heterozygous at the genes where the parents differ. These plants are the **F1** (first filial generation). Because F1 plants are alike, an F1 field looks uniform, and the F1 often shows **hybrid vigour**: taller, earlier or higher-yielding than either parent. That is the entire commercial basis of F1 seed.

When F1 plants are left to pollinate themselves or each other, the next generation, **F2**, is not alike. The gene copies re-sort. At one gene where the parents differed, the F2 is a quarter like one parent, a quarter like the other and half like the F1 (for a plain dominant and recessive pair, three quarters show the dominant look). At many genes the combinations multiply (section 9, table). Breeders use the F2 and later generations as the raw material from which to select (ch 4 section 7); a farmer who plants saved F1 seed unprepared simply gets a mixed crop.

Three consequences shape the rest of the chapter.

1. A cross is a gamble with numbers. The wanted combination may be one plant in 47 or one in 191 (ch 4 section 7 and calc). You will need space for hundreds of F2 plants.
2. A cross takes years. Even a simple cross of a self-pollinating crop needs the F1 year, the F2 year, and four or five years of selecting before the line is stable (ch 4 section 9).
3. A cross must be proved to be a cross. A flower you bagged can still have selfed. You need a marker (section 6.1) to know which F1 seedlings are real.

## 4. Choosing parents and what to expect

Choose two parents that are both good where you live. A cross of a good variety with a poor but "interesting" one gives mostly poor plants. Keep the aim to one or two traits (ch 4 section 5). Write the aim, the parents and the way you will judge success in the notebook before the first flower is opened.

Check that the parents can cross. Within a crop species most varieties do; across species mostly they do not, and the exceptions (rye with wheat, the several cabbage-family crops with each other) are noted in the crop sections. A cross that "will not take" after a fair number of flowers usually means the parents are too distant, or the flowers were at the wrong stage.

Choose the mother (**female parent**, which receives pollen and makes the seed) and the father (**male parent**, the pollen donor) with the marker rule of section 6.1 in mind. Where possible make the cross both ways (reciprocal) so that a mother effect, such as the seed-coat colour that is always the mother's, does not mislead you.

How many crosses to make. The arithmetic of the calculation script, with success rates assumed from experience rather than measured here:

| Crop and assumption | Target | Flowers to cross |
|---|---|---|
| Pea, 5 seeds per pod, half of crosses set | 100 F1 seeds | 40 flowers |
| Pea, same, but only 30 per cent set | 100 F1 seeds | 67 flowers |
| Wheat, 15 florets crossed per head, 1 grain per floret, 30 per cent set | 100 F1 seeds | 23 heads |
| Tomato, 40 seeds per fruit, half of pollinations set | 100 F1 seeds | 5 pollinations |
| Maize, 300 kernels set per ear, 70 per cent of bagged ears pollinated | 2,000 kernels | 10 plants bagged (7 ears needed) |

(Script, sections 1 and 7. The seed numbers per pod, per head and per fruit and the success rates are illustrations [UNVERIFIED].) Always make more than the minimum, because tag loss, wind, hail and your own early mistakes will cost a third of the crosses. As a rule, make **at least 20 attempts per crop** the first year, so that the chance of three or more successes is high: at a 30 per cent set, 20 attempts give 96.5 per cent chance of three or more crosses that set, 30 attempts give 99.8 per cent (script section 2).

## 5. General method and materials

### 5.1 What the flower tells you

Every crossing method rests on four facts about the flower of the mother.

- **When it sheds pollen.** In selfing crops the anthers shed onto the stigma at or before the flower opens, so the mother must be opened and cleaned of anthers before that moment.
- **When the stigma is receptive.** Usually it is receptive from a day before opening to two or three days after. A receptive stigma is moist, glistening or feathery; a dry brown stigma is finished.
- **How to keep other pollen away.** The flower must be covered from the moment it is emasculated (or from before it opens, for flowers that need no emasculation) until the stigma is no longer receptive.
- **How long the pollen stays alive.** Fresh pollen is best; most pollen is dead within hours in hot dry sun [UNVERIFIED]. Collect pollen in the morning, after dew has dried, and use it the same day. Shaded pollen kept cool in a closed vial may last a day or two [UNVERIFIED].

### 5.2 Emasculation: three ways

1. **Removing the anthers (hand emasculation).** Open the flower bud at the right stage, lift out the anthers with fine forceps before they split, leave the pistil untouched, cover. This is the method for peas, wheat, barley, oats and tomato.
2. **Using a flower that does not need it.** Squash, cucumber and maize have separate male and female flowers (monoecious), so only the female flower needs protecting. Brassica crops that are self-incompatible reject their own pollen, so little or no emasculation is needed.
3. **Letting the plant do it.** Some lines are male-sterile and make no viable pollen; they are used as mothers. You will meet them only by accident, in plants that flower but set no seed unless crossed.

### 5.3 Materials

Quantities are for a first season of about 60 crosses across two or three crops (script section 8).

| Item | Quantity | Substitute |
|---|---|---|
| Fine-pointed forceps (jeweller or splinter type) | 2 pairs, one for work, one clean spare | two sewing needles set in cork handles; a sharpened, tempered pair from salvage (ch 11, A04) |
| Small sharp scissors (nail or embroidery type) | 1 | a razor blade held in a split stick, only if you can handle it safely |
| Hand lens, magnification 8 to 10 times | 1 | a glass bead or a drop of water in a loop of wire, weaker but usable |
| Bags to cover flowers | 70 (60 crosses plus 10 spare) | glassine or thin paper folded as a cone and tied with thread; muslin or fine cloth; for peas and beans a short paper tube over the bud; use bags that let air through but keep pollen out |
| Unpollinated control bags | 12 (one fifth of the crosses) | any of the above, tied on bare flowers that are not touched |
| Tags | 120 (one per cross, one for the record card) | thin wooden label with pencil or scratched writing; paper tag tied with thread, written in pencil, which survives rain better than most inks |
| Thread or soft wire | 30 m | strips of cloth, string, twist ties |
| Fine paintbrush or a rolled strip of paper | 4 | the open male flower itself, brushed on the stigma; a clean feather |
| Small closed vials or twist-papers for pollen | 12 | clean glass vials, lidded tins; label each |
| Strong spirit and a small cup | 100 mL | boiled-and-cooled water, changed each hour |
| Notebook, pencil, ruler | 1 | bound sheets (A07 ch 1) |
| Flat shaded tray for tools | 1 | a board with a cloth |
| Stakes of known height | 20 | sticks, cut to 1 m |

Pollen-donor plants are not purchased: you need one donor plant for about every five flowers crossed in a crop where you take whole flowers (script section 8: 12 donor plants for 60 crosses).

### 5.4 The record of a cross

Fill this card at the time, not later. One card per flower or per head.

- Cross number (a serial number written on the tag and the card).
- Date and hour; weather (sun, wind, temperature).
- Mother: variety, plant number, row. Father: variety, plant number.
- What was done (emasculated, bagged, pollinated) and by whom.
- Stage of the flower (bud length, anther colour, stigma moist or dry).
- Later notes: bag removed (date), pod or fruit set (yes or no), date harvested, seeds counted.
- A line of **doubt** (for example "bag slipped", "wind strong at pollination").

A cross without a card is lost. Copy the cards into the main notebook at the end of each week. Tag every parent plant with the same number in the notebook.

## 6. Crop by crop

All the stages are planning descriptions, from memory and not source-checked [UNVERIFIED]. Where a flower stage is given in days, read it as "about" and judge by the flower, not the number.

### 6.1 The marker rule

Choose parents that differ in one trait that is **dominant** in the F1 and easy to see in the seedling or the flower. Use the plant carrying the recessive form as the mother and the plant carrying the dominant form as the father. Then every true F1 plant shows the dominant trait, and any plant that shows the recessive form is a selfed seedling (an escape) and can be pulled out.

Examples: in the pea, purple flower is dominant to white, and tall is dominant to dwarf [UNVERIFIED but classical]. A white-flowered mother crossed with a purple-flowered father gives F1 plants with purple flowers; a white-flowered "F1" plant is a self. In wheat and barley, awned or awnless, hairy or bare, red or white grain can serve as markers, though many are not simple dominants. In maize, yellow kernel is dominant to white; use a white-seeded mother and a yellow-seeded father and the kernels on the mother's ear tell you at harvest which kernels were crossed. Tomato: potato-leaf is recessive to normal leaf; a potato-leaf mother gives F1 seedlings with normal leaves [UNVERIFIED].

A marker costs nothing in seed and saves you from planting a hundred false hybrids. At a 5 per cent escape rate, 50 F1 seedlings have only a 7.7 per cent chance of containing no selfed plant, and you must grow 59 seedlings to be 95 per cent sure of seeing at least one off-type (script section 3). Without a marker you cannot find them.

### 6.2 Peas (the easiest first cross)

Peas self-pollinate in the closed flower, often a day before the flower opens, so the cross must be made on a bud.

1. In early to mid June to July in central Alberta [UNVERIFIED], pick plants that are flowering, well branched and healthy. Select the mother plant first. Choose buds on the lowest part of the flowering stem: the best bud is plump, not yet open, the standard petal still folded, the keel closed, the anthers yellow-green and not yet shedding. Usually that is the bud one day before it would open.
2. Remove all other buds and open flowers on that node and the nodes above it. Leave two or three buds to cross, spaced apart.
3. Hold the bud with the clean fingers of one hand. With the forceps in the other, open the keel at the top, peel back the standard and the wings, and lift out the ten anthers one by one without touching the stigma. Count them: nine joined and one free. Missing one is the commonest cause of an unwanted self. Check under the lens that none is left.
4. Wipe the forceps. Apply pollen: from a freshly opened flower of the father, take an anther that is shedding yellow powder and brush it across the stigma, or strip the anther onto the stigma. Do it at once.
5. Tie a bag or a paper tube over the bud and tag it with the cross number. Leave the bag on for four to five days [UNVERIFIED] until the pod starts to swell.
6. Check the pod at about a week. If it swells, the cross took. Pull the other flowers on that plant that you have not crossed, or leave them but know that pods you did not tag are selfs.
7. Harvest the pod when fully dry and keep its seeds in a labelled envelope: these are F1 seeds.

At 5 seeds per pod and half the crosses setting, 40 flowers give about 100 F1 seeds (section 4). Expect to ruin the first ten.

Peas and field beans: **faba (broad) beans** are different: insects open the flower and cross-pollinate it; they need a cage or a bag and open-flower emasculation, and success is low. Do not begin with fababeans. **Common beans** (Phaseolus) have a small flower that self-pollinates in the bud; the cross is done like the pea but the flower is much smaller and the success rate is low [UNVERIFIED]; they are a crop for a second or third year, and in central Alberta they are marginal for season length anyway (Vol 2 Ch 1).

### 6.3 Cereals: wheat, barley, oats

All three self-pollinate; the florets are in a head (wheat, barley) or a panicle (oats). Anthers are small and yellow-green when young; they turn plump and yellow just before they shed.

1. Choose a head on the mother plant that is just emerging from the sheath and not yet shedding pollen. The best stage is when the head is fully formed but the anthers are still green and have not yet turned yellow; the middle florets are the most advanced. In central Alberta that is late June or July [UNVERIFIED]; check the plants daily.
2. Trim the head. With scissors, remove the top third of the head and the bottom third, so that about 15 florets are left in the middle (wheat; barley has three florets on each side of the rachis and only the central one is fertile in two-row types [UNVERIFIED]); for oats keep about 10 to 15 spikelets and cut off the tip of every floret scale. Take off all awns if present.
3. With the forceps, open each floret by lifting the scale (wheat, barley) and take out the three anthers without crushing them. Crushed anthers release pollen on to the stigma and waste the cross. Discard them on the cloth, not on the ground near the plant.
4. Tie a bag over the head, tag it, and write the number of florets emasculated on the card.
5. Two to four days later [UNVERIFIED], the stigma is feathery and receptive. Take a freshly opened flower from the father, shake it over the bagged head, or lift the bag briefly and brush the stigmas with an anther. Re-cover at once.
6. Keep the bag on for a week, then remove it. Harvest the head when ripe. The expected set is 20 to 40 per cent of florets [UNVERIFIED].

A 30 per cent set on 15 florets per head means 4 to 5 seeds per head; 100 F1 seeds need about 23 heads (section 4). Ripening is slow: cross heads are the last to dry on the plant; bring the whole stalk indoors if the weather turns.

Rye is a wind crosser and cannot be crossed simply; barley and oats are less sensitive. Wheat and barley do not cross with each other. Wheat and rye can be crossed with difficulty and the hybrids are sterile unless chromosome-doubled, which is beyond this volume (tissue culture and chemistry; see "limits" in the PLAN).

### 6.4 Squash and cucumber

Both have separate male and female flowers on one plant, so no emasculation is needed, only protection.

1. In the evening, find a female flower (it has a swelling fruit at its base) that will open next morning, and a male flower from the father plant that will open next morning (a fat bud with orange petals showing). Close both with a loop of tape, thread or a clothespin so that insects cannot enter (Vol 2 Ch 1 section 7.6). Tag the female.
2. In the morning (before about ten o'clock), pick the male flower, peel its petals back and touch the pollen directly to the open stigma of the female. Brush so that all three or more lobes of the stigma are dusted.
3. Close the female flower again with the tape or clothespin and leave it closed for a day. Tie a coloured string to the stem of the fruit. Keep the tag on the stalk.
4. Let the fruit ripen fully. Bitterness: cut the fruit, taste only a tiny sliver of flesh from the interior. If it is bitter, spit it out and discard the fruit and its seeds (warning 3).

Only varieties of the same species cross (Cucurbita pepo, maxima, moschata, argyrosperma are separate species; pumpkins and zucchini are mostly pepo; hubbard types are mostly maxima [UNVERIFIED]). Each fruit holds hundreds of seeds, so one successful fruit gives plenty of F1 (script section 1: 100 seeds need only one fruit at 200 seeds per fruit assumed; make three for safety). In a short season squash may not set from the first flowers; hand-pollinate the first three or four female flowers of the year (they are the only ones with time to ripen), which also fits the squash hand-pollination rule of Vol 2 Ch 1.

### 6.5 Brassicas (cabbage, kale, turnip and relatives)

Most brassica varieties are **self-incompatible**: the stigma rejects pollen from the same plant. That helps crossing and hinders selfing; it also means a plant must have partners (ch 3 section 8) and a biennial must overwinter (ch 3 section 10).

1. Brassicas flower in the second year (the biennial species of cabbage, kale and turnip); grow, store and replant the plants in the spring so that they flower. Brassicas flower from May to July [UNVERIFIED].
2. Choose a flowering branch of the mother plant. Open buds one to three days before opening, remove the youngest and the oldest, leaving only a few buds, and cover the branch with a fine mesh or paper bag.
3. Pollinate by brushing a freshly opened flower of the father over the stigma of each bud or by rubbing the open flower with the pollen. If the line is self-incompatible, the buds need not be emasculated; if the line is partly self-fertile, remove the anthers as for the pea.
4. Re-cover, tag, and leave the bag on until the petals have dropped.
5. Pods ripen from July. Keep the pod's seed separately.

All of *Brassica oleracea* (cabbage, kale, broccoli, kohlrabi, Brussels sprouts) cross with each other freely; *B. rapa* (turnip, Chinese cabbage, turnip rape) cross with each other; *B. napus* (rutabaga or swede, rape or canola) crosses with each other and, less often, with the other two (library Vol 2 Ch 1 corrected the brassica crossing by species). Wild mustard, wild radish and charlock cross with the cultivated forms, so do not make a brassica cross where wild kin flower close by, and rogue them (ch 3 section 6). Brassica seed saving is a two-year crop; a brassica cross takes three years to reach the F2.

### 6.6 Tomato

Tomato self-pollinates; the flower has five to six fused anthers forming a cone around the stigma. The anther cone is easy to remove, but a Central Alberta tomato crop is indoors or in a greenhouse or hotbed in most seasons; a cross also needs a warm space (Vol 2 Ch 1).

1. Choose a flower cluster; pick the largest bud that is still green-yellow and has not opened. The best stage is a day before opening; the petals are just turning yellow.
2. Pull the sepals back, slit the petal tube and remove the anther cone entirely with forceps (anthers are usually still closed). The stigma remains on the style.
3. Cover the cluster with a bag. After one day the stigma is shiny and sticky. Rub a freshly opened flower or a shedding anther of the father over it. Tomato pollen is released by vibration; a gentle tap or a sound near the flower helps.
4. Re-cover and tag. The fruit takes six to eight weeks to ripen [UNVERIFIED]; a cool or short year may give only green fruit, which does not give viable seed. Do not eat unripe tomatoes in quantity.
5. Ferment the ripe seed in its own juice for two to three days [UNVERIFIED], rinse and dry (ch 1 for drying to safe moisture).

At 40 seeds per fruit and half the pollinations setting, five pollinations give about 100 F1 seeds. A marker such as potato-leaf in the mother helps (section 6.1).

### 6.7 Maize (corn)

Maize is monoecious: the tassel (male) is at the top of the plant, the ear (female) at the side. It is wind pollinated, so the cross is a matter of bagging and timing.

1. Before silks show (the silks are the stigmas; they appear after the ear shoot is a few centimetres long), cover the ear shoot of the mother with a paper bag or a short tube tied on with thread, and tag it. The bag must go on **before** any silk shows, otherwise stray pollen has already come in.
2. On the evening before pollination, cut the tip off the shoot and the silk bundle if long, so that all silks are an even 2 to 3 cm [UNVERIFIED] and all become receptive together; re-bag.
3. When the father plant starts to shed (usually morning, after the dew has dried), cover a tassel with a large paper bag, tie it on and shake it a day before or use a branch that is shedding right now. Pollen collects in the bag.
4. In the morning, take the bag off the mother's silks, dust the silks thickly with the pollen from the bag, and re-bag the ear at once. Tag the shoot with the cross number and date.
5. Remove the bag after about a week, when the silks have turned brown. Let the ear ripen and dry on the plant. Husk and dry (ch 1).
6. Seed yield: an ear may carry 300 or more kernels that set [UNVERIFIED], so 7 ears give about 2,000 kernels (script section 7). Bag 10 ears to allow for failures.

Maize in central Alberta is marginal (a short, cool season; Vol 2 Ch 1); silking in late July or August [UNVERIFIED] leaves little time for ripening. Choose early flint or flour types with a short season and plan the cross as a one-year experiment with a spare plot.

For a larger cross, plant mother and father in alternate groups of rows, in the ratio four rows of mother to one of father, and remove the tassels of the mother plants before they shed (**detasseling**). That produces cross seed without bagging, but it takes at least 100 mother plants, a strict check on every tassel, and the escape risk of 5 to 10 per cent is high if one tassel is missed. Use it only when you have worked out the hand method first.

## 7. Step-by-step: a first-season crossing plan (pea, central Alberta)

This is the recommended first exercise (calendar dates are planning values [UNVERIFIED]; fix the real dates by watching the plants).

1. Previous autumn or winter: choose parents: a white-flowered, dwarf (or any recessive-marker) variety as mother and a purple-flowered variety as father, both of which have a germination figure from ch 2 and both of which you hold in a duplicate lot. Write the aim in the notebook.
2. Early May: sow 40 plants of each parent in separate rows, at least 1 m apart, staking the tallest. Sow the parents on two dates, a week apart, so flowering overlaps.
3. Late May: make bags, tags and cards (section 5.3). Test the forceps on spare flowers of an unrelated plant.
4. Mid June (first flowers): inspect daily in the morning. Choose 40 buds on the mother for emasculation (section 6.2). Emasculate and pollinate; tag; fill the card; wipe the forceps between flowers.
5. Late June to July: remove bags after five days, score the swelling pods, record the successes.
6. August: harvest pods separately by cross number; dry them (ch 1); count and record F1 seed per pod.
7. Next May: sow the F1 seed, one seed per hole and spaced widely, with 10 seeds of the white-flowered mother as a self-check beside them. Pull any white-flowered F1 plant (it is a self). Do not rogue anything else.
8. July of year 2: record the F1 plants (flowering date, height), bag a few to self, leave the rest to self-pollinate in the field (peas self freely). Harvest each F1 plant separately; keep the seed separately, labelled by plant.
9. Year 3: sow the F2 (ch 4 section 7: at least 191 plants if you want a combination of three recessive traits). Select as ch 4 sections 8 and 9.

## 8. Handling the F1 and F2

**F1.** Grow a good number (at least 10 plants, ideally 20) so that a stray self or a poor plant does not spoil the check. Space them widely, label each plant, keep each plant's seed separate for the first year. In a selfing crop let the F1 pollinate itself; in a crossing crop (maize, brassica, rye), the F1 must be isolated from other varieties (ch 3 section 6) and may be hand-crossed among its own plants (a sib cross).

**F2.** The F2 shows what your cross is worth. Plant as many as the plot allows. Plant at normal spacing; use rows, not beds, so that plants can be marked. Record the traits you chose in section 4. Do not select too early for yield; select first for the simple, clearly seen traits that you crossed for, and then for yield and sturdiness in the F3 to F5 rows, where each plant's progeny can be compared (ch 4 sections 8 to 10).

How many F2 plants. At a single recessive gene the F2 has a quarter recessive plants: 11 plants for a 95 per cent chance of at least one, 100 plants for 25 plus or minus 8.5 (ch 4 section 7; script sections 4 to 6). At three recessive genes together: one plant in 64, so 191 plants for a 95 per cent chance of one.

**Space.** At pea spacing of 5 cm in the row and rows 30 cm apart, 300 F2 plants need 4.5 square metres; at wheat spacing of 5 cm by 20 cm, 400 plants need 4 square metres (script section 12). Space is not the limit; labelling and record keeping are.

**Seed per generation.** An F1 pea plant sets about 30 seeds [UNVERIFIED], so 10 F1 plants give about 300 F2 seeds.

**Stopping rule.** If after two F2 seasons you have not found a plant clearly better than the better parent in the wanted trait, stop. The cross cost two seasons, and the parents are still in the store.

## 9. Why saved F1 seed fails: hybrid pitfalls

A hybrid in a seed packet or a store sack is usually an F1 made from two inbred lines, often with male-sterile parents or bagged hands. It performs well the first year because the F1 is uniform and vigorous. Its seed does not "come true" for four reasons.

1. **Segregation.** The F2 is a mixture. For n genes that differ, only (1/2)^n of F2 plants are heterozygous at every gene like the F1, and only 2 x (1/4)^n are homozygous exactly like one of the two parents. The table (script section 4) shows how quickly the F1 is lost:

| Genes differing | F2 like the F1 at every gene | F2 showing the all-dominant look | F2 exactly like one parent | Genotype classes |
|---|---|---|---|---|
| 1 | 50 per cent | 75 per cent | 50 per cent | 3 |
| 2 | 25 per cent | 56 per cent | 12.5 per cent | 9 |
| 3 | 12.5 per cent | 42 per cent | 3.1 per cent | 27 |
| 5 | 3.1 per cent | 24 per cent | 0.2 per cent | 243 |
| 10 | 0.1 per cent | 5.6 per cent | 0.0002 per cent | 59,049 |

   The "all dominant look" column is about the visible form, not the genes.

2. **Loss of hybrid vigour.** In the simple textbook model the F2 keeps half of the F1's advantage over the parents. If the F1 outyields the better parent by 20 per cent, the F2 averages about 10 per cent above (script section 13) [UNVERIFIED]. For many crops the measured loss in the F2 is larger or smaller; do not plan on a figure.
3. **Contamination and off-types.** Commercial hybrids may contain parents carrying traits (short stalks, lodging, poor flavour, bitterness) that were masked in the F1. The F2 brings them out.
4. **Special hybrid systems.** Some hybrids, in maize, onion, sunflower and canola (a rapeseed), use male sterility so that the seed company controls the cross. The F2 of those can be partly sterile or inconsistent [UNVERIFIED]; do not plan a harvest from it.

What to do with a hybrid you hold.

- **One crop of the F1 for food.** The F1 crop is the best you will get; eat it. If your seed is limited and you cannot buy a second lot, the F1 is a good one-year crop.
- **Do not save seed from it as the reserve.** Never place F1 or F2 seed from a hybrid in the seed reserve (ch 7) as if it were an open-pollinated variety.
- **If you want a line from it.** Grow at least 200 F2 plants (ch 4 section 7), select the best 10 per cent, and carry them as a pure-line or bulk programme for five to seven years, with a control (ch 4 sections 8 to 10). Expect fewer wins than from a cross you designed, because you do not know the parents. Do not tell others the result is "the same variety".
- **Never sell or label a saved-F2 lot as the named variety.** Label it "F2 of [variety], not true to type".

### Other pitfalls

- **Accidental crosses** from a neighbour's patch, a wild relative or your own two varieties flowering together are the commonest source of "my seed went bad". The isolation rules of ch 3 section 6 apply; a cross is accidental when you did not record it.
- **Wide crosses** (distant species) give weak, sterile or toxic offspring; do not attempt them.
- **Treated "hybrid" seed** is poison (warning 7).
- **Overselecting from the F2.** Taking only the single best plant of an F2 gives a line from one plant and the inbreeding loss of ch 3 section 8. Keep at least 20 to 50 parents unless the crop is a strict selfer you are pure-lining (ch 4).
- **Bagging that kills the flower.** Plastic held tight in sun overheats; use paper or thin cloth; air must pass.
- **Cross-pollination between your crossed lines** while the bag is off. Keep the bag on until the stigma has withered.
- **Forgetting the control bags.** One in five crosses should get a bag but no pollen. If the control sets seed, the emasculation failed and the whole series is doubtful.

## 10. Tools to make for crossing

See ch 11 for a fuller description.

- **Forceps** with matched, sharp points (A04 for sharpening; D05 for the hardening).
- **Bag frames and sleeves**: paper bags folded on a former, tied with thread; muslin hoods for brassica branches; paper tubes for pea buds.
- **Wooden tags** cut from thin board and rubbed with pencil; or paper tags dipped in wax (wax blocks ink).
- **Pollen vial rack**, a board with holes.
- **A work tray** that catches anthers and keeps them off the ground.
- **A label key**: a numbered list tying tag numbers to the notebook.

Test every tool on spare flowers before using it on a parent. Time yourself: a first pea emasculation takes ten minutes, a practised one two [UNVERIFIED].

## 11. Standard, constrained and emergency variants

- **Standard.** Glasshouse crosses, controlled-temperature pollen storage, markers confirmed by seedling tests, replicated F2 trials, molecular markers.
- **Resource-constrained (this chapter).** Hand crosses in the open with paper bags, a visible marker, controls, a notebook.
- **Emergency.** If you have no spare plot and no time, do not cross. Mass-select the best of what you have (ch 4 section 8) and bring in a new line only from another community's seed exchange (ch 3 section 11, ch 7). Cross only when the crop is failing for lack of a trait that another lot has and you can spend two seasons on it.

## 12. Failure modes and troubleshooting

| Symptom | Likely cause | Action |
|---|---|---|
| No seed set at all from many crosses | wrong flower stage; stigma dry; pollen dead; rain or heat | emasculate younger buds; collect pollen in the morning and use at once; shelter plants |
| Control bags (no pollen) set seed | emasculation missed anthers or flower had already selfed | emasculate earlier; count anthers; discard the series if the control sets more than a few |
| Many F1 plants look like the mother | self-pollination before emasculation | use the marker rule; cross the buds a day younger |
| F1 plants look like neither parent | an outside pollen or a wide cross | check records; rogue; try again with tighter bagging |
| Pods drop soon after crossing | handling damage; plant stressed | handle less; water; cross fewer flowers per plant |
| Bags burned or mouldy inside | plastic in sun; wet paper | use dry paper or cloth; remove after the critical days |
| Tags lost | wind and rain | tie two tags to the stem and enter the cross in the book that day |
| F2 shows no wanted type | too few plants; the trait is not simple | grow more plants (ch 4 section 7); check the parents |
| F2 all weak and sick | inbreeding or wide cross | cross wider within the crop; keep more parents |
| Hybrid seed from a store gives a mixed crop | F1 seed saved | expected (section 9); buy or save OP seed |
| Bitter or sick fruit | wild cucurbit or nightshade cross | discard; warning 2 and 3 |
| Cross takes too long | normal | for a selfer plan five to seven years (ch 4 section 9) |

## 13. Quick-reference table

All stages and timings are planning values [UNVERIFIED]; read the flower, not the calendar.

| Crop | Emasculate? | Stage to work | Cover | Pollinate | Cover time | Seed per cross (assumed) |
|---|---|---|---|---|---|---|
| Pea | yes, 10 anthers | bud, one day before opening | bag or tube | same day, fresh pollen | 4 to 5 days | 5 seeds per pod |
| Common bean | yes, small flower | bud, one day before opening | tube | same day | 4 to 5 days | 4 to 6 seeds per pod, low success |
| Wheat, barley | yes, 3 anthers per floret | head just emerged, anthers green | bag over the head | 2 to 4 days later | 1 week | 4 to 5 per head after trimming |
| Oats | yes | panicle in boot to just out | bag | 2 to 4 days later | 1 week | few; many heads |
| Squash, cucumber | no (separate flowers) | evening before; close female and male | tape or clothespin | next morning before about ten | 1 day, then string | hundreds per fruit |
| Brassicas | usually no (self-incompatible) | buds 1 to 3 days before opening | mesh or bag on branch | immediately | until petals fall | many per pod |
| Tomato | yes, remove anther cone | bud, one day before opening | bag on cluster | next day | until fruit set | about 40 per fruit |
| Maize | no (separate sexes); bag ear and tassel | ear shoot before silk; tassel at shed | paper bag | morning, thick pollen | about 1 week | 300 or more kernels per ear |

## 14. Figure list

1. D06-F24. A pea flower in four panels: bud at the right stage, keel opened, the ten anthers lifted out, pollen applied; with a bag and tag.
2. D06-F25. A wheat head: where to trim the top and bottom, one floret opened with its three anthers lifted out.
3. D06-F26. A squash plant with a taped female flower and a male flower, and a tag at the stalk.
4. D06-F27. A maize plant with a bagged ear shoot and a bagged tassel, and the pollen-transfer step.
5. D06-F28. A tomato flower with the anther cone removed, drawn beside an uncut flower.
6. D06-F29. A pedigree diagram: parents, F1 (all alike), F2 (mixed), selection to a stable line (matches D06-F23 in ch 4).
7. D06-F30. A crossing record card, filled in for one pea cross.
8. D06-F31. Chart: proportions of F2 plants like the F1 against number of differing genes (table of section 9).

## 15. Cross-references

D06 ch 1 (drying and storage of cross seed), ch 2 (germination figure of parents), ch 3 (pollination, isolation, parent numbers), ch 4 (selection, F2 sizes, backcross, testing), ch 6 (grafting, for crops that are propagated by pieces), ch 7 (reserves; keep parents), ch 9 (disease and seed hygiene), ch 11 (tools). A02 (Vol 2 Ch 1 sections 6, 7, 7.6; Vol 2 Ch 2). A03 and D03 (wounds, poisoning). A04 and D05 (fine tools). A07 ch 1 and 2 (balance, statistics). A08 (record keeping, seed-keepers' group). B02 and B03 (season).

## 16. Sources

- `central-alberta-library/v02-c01-gardening-seeds.md` section 7.6 (hand-pollinating squash: evening closing, morning pollination, string on fruit), sections 6 and 7 (crop groups, isolation planning values, brassica species).
- D06 ch 3 sections 3, 4 and 6; D06 ch 4 sections 5 and 7. These carry the Mendel arithmetic, quoted here and re-run.
- Arithmetic: `manuscript/D06/calc/ch05_calc.py`, `ch05_calc.out.txt`. The code reproduces the cross numbers, the binomial chances, the F2 genotype table and the space arithmetic. Not re-run by a second person.
- Technique details of sections 5 and 6 (emasculation stages, anther counts, bag times, receptivity periods, pollen life, success rates) were written from general knowledge of breeding practice; no source was opened. No web lookup was made for this chapter (0 of 3 used).

## 17. [UNVERIFIED] items for the verifier task

1. Every flower-stage description and timing (days to receptivity, bag durations, pollen life, tomato fruit time) in sections 5 and 6.
2. Success rates and seeds per pod, head, fruit and ear used in section 4 and the script (all are illustrations).
3. The ten-anther count in pea (nine joined and one free) and the three anthers of a wheat floret; two-row barley with one fertile floret per node.
4. Dominance relations used as markers: purple over white and tall over dwarf in pea, yellow over white kernel in maize, normal over potato leaf in tomato.
5. Species groupings of squash and brassicas; wild-relative cross list.
6. The statement that fababeans are mostly insect-crossed and that common bean crosses have low success.
7. The heterosis model (F2 keeps half of the F1 advantage) and the statement that male-sterile systems make F2 inconsistent in maize, onion, sunflower and canola.
8. Planting and flowering dates for central Alberta (June to July for pea and cereals, late July to August for maize, May to July for brassicas).
9. Strength of spirit that disinfects forceps; that boiled water suffices.
10. Toxicity statements on bitter cucurbits, tomato and potato foliage.
11. Time estimates for first and practised emasculation.
12. The Mendel arithmetic is textbook and written from memory (also in ch 4).

Chapter status: complete draft, written 2026-12-05 by task T5. Not specialist-reviewed.
