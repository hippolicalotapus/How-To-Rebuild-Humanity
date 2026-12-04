# Vol 5, Ch 6: Communications — Pass-2 Addendum (task T07, 2026-12-04)

*Add-only. Nothing in `v05-c06-communications.md` is removed or edited. Where this addendum and the main chapter differ, **this addendum wins** unless it says otherwise; where either differs from Vol 10 Ch 2 §30 (alarm code) or `ERRATA-qa-major-items.md`, those win. This is the chapter's "Revision pass 3" in the PROGRESS count (the file is named pass 2 because it is the chapter's first addendum).*

**Tags:** **[UNCERTAIN]** best-available figure; **[GEN]** general figure from memory; **[VERIFY]** needs a label, test or reference. **[!]** safety-critical.

---

## Part A. Cross-reference check (against the front-matter chapter map)

I read every "Vol X Ch Y" in the chapter. There is **no wrong "Vol 1 Ch 1 = water" or "Vol 9 Ch 5 = medicines" reference** in this chapter. Targets, with the file each belongs to:

| Chapter text says | Correct target file | Status |
|---|---|---|
| Vol 9 Ch 3 §4–§5 (telegraph, Morse table, crystal set, tubes, radio huts) | `v09-c03-electronics-computing.md` (front matter: telegraph, Morse table, crystal set = Vol 9 Ch 3 §4) | OK |
| Vol 10 Ch 2 §30 (alarm code) | `v10-c02-quick-reference.md` + `-pass2-addendum.md` Section 30 (the table text lives in the pass-2 addendum) | OK; see A1 |
| Vol 6 Ch 6 §2, §8, §9 (firebreak, fire fight, flood) | `v06-c06-settlement-planning-fire-safety.md` | OK; section numbers not re-checked [VERIFY] |
| Vol 8 Ch 1, 3, 4 (alarm plans, roles, trade, name list) | `v08-c01-governance-decision-making.md`, `v08-c03-economy-trade-money.md`, `v08-c04-community-logistics.md` | OK |
| Vol 1 Ch 2–3 (winter bivouac, fire kit) | `v01-c02-shelter.md`, `v01-c03-fire-heat-light.md` | OK |
| Vol 1 Ch 3 (wildfire season risk, §3.4) | Better target: **`v06-c06-settlement-planning-fire-safety.md`** for wildfire, firebreaks and hazard burning; Vol 1 Ch 3 for personal fire-making | Add the Vol 6 Ch 6 pointer |
| Vol 1 Ch 4 (burns, shock) | `v01-c04-first-aid-trauma.md` (CPR is §6.6) | OK |
| Vol 5 Ch 3 §2.3, §8, §9 (solar hours, surplus, lightning/grounds) | `v05-c03-electricity-batteries.md` | OK; sections [VERIFY] |
| Vol 4 Ch 1–2 (casting, steel hardening, screws) | `v04-c01-hand-tools.md`, `v04-c02-blacksmithing-metallurgy.md` | OK. Type-metal alloying is Vol 4 Ch 2; moulds of clay or plaster, if used, Vol 4 Ch 3 |
| Vol 4 Ch 6 (oils, lye) | `v04-c06-basic-chemistry.md` (§14 = lye burns: flush with water, no vinegar) | OK |
| Vol 7 Ch 2 (levers, screws, waves) | `v07-c02-physics-mechanics.md` | OK |
| Vol 7 Ch 6 §5.5, §9.4 (carbon ink, stamps, woodblock) | `v07-c06-literacy-education-records.md` | OK; section numbers not re-checked [VERIFY] |
| Vol 2 Ch 5 (horses) | `v02-c05-livestock.md` | OK |
| Vol 10 Ch 4 §9 (radio troubleshooting tree) | `v10-c04-troubleshooting-decision-trees.md` | OK; §9 number [VERIFY] |

**Pointers to add where this chapter touches other topics** (no text moved):
- Hand-washing after handling lead type: **Vol 3 Ch 1** (`v03-c01-infection-hygiene.md`); sanitation and lead-contaminated waste: **Vol 3 Ch 2**.
- Water for the beacon watchers, hut and press shop: **`v01-c01-water.md`** (never "Vol 1 Ch 1").
- Medicines or doses are not given in this chapter; if a hut kit is stocked, doses are in **Vol 3 Ch 3 §1**, not "Vol 9 Ch 5".
- Frostbite and hypothermia for couriers and watchers: **Vol 1 Ch 4** (first aid) and **Vol 1 Ch 2** (shelter).

**A1. Alarm code detail.** Chapter §2.2 and Vol 10 Ch 2 §30 agree on all eight signals. One difference: in §30 the "3 short" row says *help needed (… small fire, flood, anything)* while the chapter keeps "help needed" to injury, lost person, small fire and trouble, and uses "2 short + 1 long" for flood. Both are consistent with each other: **flood = 2 short + 1 long**; if someone is unsure during a flood, 3 short (help) is also correct. Vol 10 Ch 2 §30 wins on any wording difference.

---

## Part B. QA-report and ERRATA items touching this chapter

| Item | Status |
|---|---|
| QA run 3: beacon firebreak 30 m; alarm table = Vol 10 Ch 2 §30 | **Done in the chapter** (§3.4, §10.1, §11). No change. |
| QA run 3 / Vol 10 Ch 2 §30: delete the compressed-gas-cylinder "bell" row | **Done**: §2.1 warns never to cut or strike a cylinder and lists rail, disc or bell instead. No change. |
| QA table: "R = 1, lowest priority" | **This addendum is the chapter's second counted pass; R now = 2.** Open items for pass 3 are listed in Part H. |
| ERRATA items 1–10 | None address this chapter's text. Item 6 (stove clearance 45 cm / 15 cm shielded) matters for a **radio-hut stove**: see B1. |
| Open item in PROGRESS: "verify ranges, speeds, alloy and ink figures" | Partly checked here (Part G); the rest stay [UNCERTAIN]. |

**B1. Radio hut, press shop and station stoves (safer value from ERRATA 6 / Vol 6 Ch 3).** Any stove in a hut must have **at least 45 cm clearance from combustibles for a single-wall stove, 15 cm with a proper shield**, a chimney that clears the roof, and fresh air. **[!] Carbon monoxide kills silently:** never run a stove or generator in a closed hut; keep a vent open; sleep with someone awake or alternate watches. Never run a petrol generator for a radio inside a hut or shed (Vol 5 Ch 4). Printing and boiling varnish need a separate outdoor area (§9.6).

---

## Part C. Duplicate material: single authoritative location

| Topic | Where it is repeated | Authoritative location |
|---|---|---|
| Alarm and signal code | Ch §2.2, Vol 6 Ch 6 §6.5, Vol 10 Ch 2 §18, §30 | **Vol 10 Ch 2 §30** |
| Morse letter table and timing | Ch §6, Vol 9 Ch 3 §4.2 | Letters/timing: **Vol 9 Ch 3 §4.2**; teaching, procedure, messages: **this chapter §6** |
| Dipole formula, power-line warning | Ch §8.1, Vol 9 Ch 3 §4.6 | Same formula in both; **this chapter §8.1** has the band table |
| Beacon firebreak 30 m | Ch §3.4, §10.1, §11; Vol 6 Ch 6; Vol 10 Ch 2 §18, §30 | **Vol 6 Ch 6** (hazard burning) |
| Lightning, grounds, solar, batteries | Ch §5.3, §8.2; Vol 5 Ch 3 | **Vol 5 Ch 3** |
| Paper, ink, woodblock | Ch §9; Vol 7 Ch 6 | **Vol 7 Ch 6** (this chapter keeps only press-specific ink) |
| Boiling fuel, sand-filter, bleach and hand-washing tables | not in this chapter | no action |

---

## Part D. Corrections found while re-computing (add-only; apply in place on assembly)

**D1. Heliograph re-aim interval: SAFER FIGURE. [UNCERTAIN, computed]**
Chapter §3.2 says "re-aim every 5–10 minutes". The sun moves 15° per hour = **0.25° per minute**; the sun's disc is only about 0.5° wide, so the reflected beam drifts across its own width in **about 2 minutes** (at 10 km it moves about 44 m per minute across a 90 m circle). Correct instruction: **re-aim every 1–2 minutes** (watch your spot or shadow and trim continuously), and tell the far station to expect a brief fade. A slightly clouded mirror (wide cone) and a second helper who re-trims the mirror between letters both help. A mirror on a fixed post with a sighting stick or a second mirror (heliostat-style) removes most of the work. **For range, see G2.**

**D2. Radio-hut winter power budget: two arithmetic clarifications. [GEN]**
(a) §5.3 says a 40 W panel in summer "gives ten times the need". With about 5–6 full-sun hours in a central Alberta summer and 70 % system efficiency, 40 W gives roughly 40 × 5.5 × 0.7 ≈ 150 Wh/day against a 35 Wh need: **about 4 times the need, not 10**. Plan to use or dump the surplus (charge handhelds and lamps), not to expect unlimited power.
(b) Battery sizing in §5.3: if "cold cuts capacity to roughly 40 % at −30 °C" is read as *40 % remains*, the 350 Wh requirement becomes ≈ 875 Wh (about 73 Ah at 12 V). If it is read as *40 % is lost* (60 % remains), 350 ÷ 0.6 ≈ 580 Wh ≈ **50 Ah**. **Safer rule:** size for the **50 Ah figure only if the battery sits in an insulated box inside the heated or sheltered hut**; for an unheated shed at −30 °C, plan **75 Ah** (or accept shorter reserve). A discharged lead-acid battery can freeze and split: keep it charged. Capacity at −30 °C: **[VERIFY]** against the battery's own data sheet if one survives.

**D3. Courier winter cancellation: add a wind-chill rule. [GEN] [VERIFY]**
§4.2 cancels runs "below about −30 °C or in whiteout". Add: **cancel or double up (two people, never alone) when the wind chill is −35 or colder**, because exposed skin can freeze within roughly 10 minutes at about −40 wind chill and within about 5 minutes below about −48 (published wind-chill charts; see G1). Riders and runners wear face cover; check each other's cheeks and noses every 10–15 minutes; stations keep a stove, dry socks and a bivouac kit. Cold-injury first aid is Vol 1 Ch 4; shelter and fire kit are Vol 1 Ch 2–3.

**D4. Winter daylight limits courier distance. [GEN]**
§4.2's "80 km in about 9 hours" assumes summer. Around the winter solstice, central Alberta has only about **7½ hours of daylight** (and much less usable light under cloud). Courier rule: **daylight travel only**, so in December a rider relay of 20 km legs at 10–12 km/h covers about **60–70 km** in the daylight window (not 80), and a runner relay about 55 km. Plan the longest legs for the short days with an overnight at the mid-station, and shorten each leg to **15 km** (rider) and **6 km** (runner) in deep snow or very cold weather. See worked example E2.

**D5. Lead exposure first response (printing, §9.5). [GEN] [VERIFY]**
The chapter correctly says to ventilate, wash and keep children and pregnant people away. Add recognition and first response: **early lead poisoning is vague** (tiredness, headache, irritability, metallic taste, constipation, belly cramps, pallor). **Action:** stop casting and handling at once, move the person to fresh air, wash hands, face and hair, change clothes (wash them separately from household laundry), keep them well fed (eat before work; iron- and calcium-containing food), and **do not let the same person cast again until symptoms clear and the work area is cleaned**. Children and pregnant people who have been near casting dust or fumes: remove them from the area permanently. No chelation or other treatment is given here; this is first response only.

**D6. Quick note on salvaged radio frequencies to avoid. [GEN] [VERIFY]**
§7.3 says "avoid known emergency and shipping frequencies". Make that concrete: **121.5 MHz** (civil aviation emergency), **156.8 MHz** (marine channel 16, distress and calling), **243 MHz** and **406 MHz** (distress beacons), **2182 kHz** (old marine distress), and **146.52 MHz** (a common amateur simplex calling frequency; fine to use but expect others). Use your own agreed frequency, keep power low, and **never transmit a false distress call**.

**D7. One-time-pad wording. [GEN]**
§6.6 step 3 is correct. Add: write the sheet in **groups of five digits**; cross out each group as it is used; the sender and the receiver each keep a **running "next group" mark**; keep the sheets dry, in a sealed pouch, never in the radio hut; if a sheet is lost, treat all messages sent on its pages as readable by others.

---

## Part E. Worked examples for central Alberta (all [UNCERTAIN] unless stated)

**E1. Choosing a mirror link between two ridges. [GEN, computed]**
Two hills 60 km apart, each with a lookout 80 m above the surrounding prairie.
- Horizon each: 3.57 × √80 = 32 km. Two stations: **64 km** line of sight, so 60 km is just inside the geometric limit; trees and haze will cut it.
- A 12 cm mirror gives a bright flash at 10–30 km in clear air; at 60 km it is borderline. **Use a relay hill halfway** (two 30 km hops), or raise the station (a 20 m tower adds about 8 km each way), or use a lamp at night.
- Re-aim every 1–2 minutes (D1). Send at 5–8 wpm (§3.2).
- Test: the far station keeps a log of "flash seen / not seen" with weather and time. If no flash is seen on three clear tests, move the near station before blaming the equipment.

**E2. A courier line of 150 km in December. [UNCERTAIN, computed]**
Daylight window ≈ 7.5 h (D4). Legs of 15–20 km at 10 km/h (snow, cold) take 1.5–2 h each; 150 km needs **8–10 legs**. Result: even with a fresh rider at every station, one letter takes **about 2 days** in December (a night at the mid-station), against **one long summer day** with 17 h of light. Build **8–10 stations** (each a stove, water, hay, bed, log) and plan **two** couriers per station. Letters are in **duplicate** and sealed (§4.2); the receipt rides back with the return mail.

**E3. First-net example, two stations 60 km apart. [GEN]**
Night band about 3.6 MHz, day band about 7.1 MHz, fallback about 5.3 MHz (§8.3). NVIS dipoles 6–10 m high. Schedule: **sunset ±30 min** switch to the night crystal; **sunrise +60 min** switch to the day crystal. Practice at 5–8 wpm first; do not speed up before copy is 90 %. If nothing is heard after three scheduled listens, send a courier and treat the radio as failed until proven otherwise (aurora or a solar storm can black out HF for hours: §8.3).

---

## Part F. New one-page cards, dimensioned diagrams and fillable planners

### F1. One-page card: Signals Keeper (copy to the hall wall)

```
SIGNALS KEEPER CARD                       Station: __________  Date: ________
ALARM CODE (Vol 10 Ch 2 s.30 wins):
  1 long every 10 s ........ assemble          3 short, repeat ........ HELP
  continuous ringing ........ EMERGENCY        3 long, repeat ......... FIRE
  2 short + 1 long .......... FLOOD            2 long + 1 short ....... strangers
  1 short every minute ...... lost person      4 long ................. ALL CLEAR
EVERY DAY:  [ ] bell/horn tested    [ ] log signed   [ ] signal book present
SUN MIRROR: never look at the sun in the mirror.  Re-aim every 1-2 min.
BEACON:     30 m bare ground, water on site, 2 people, light ONLY on the signal.
RADIO:      listen 1 min before sending.  Never transmit with no antenna/load.
            Disconnect antenna if lightning is near.   Keep away from power lines.
COURIER:    duplicate letter, sealed, dated, priority 1/2/3, receipt returns.
            Cancel or pair up at wind chill -35 or colder, or in a whiteout.
EMERGENCY:  write time + words; relay by a second route; courier confirms any order.
TWO trained people per role: ____________ and ____________
```

### F2. Dimensioned text diagram: inverted-V dipole on a 10 m pole (7.1 MHz) [GEN]

```
                       feed point (centre insulator)
                       top of pole, 10 m above ground
                              /\
               leg 1         /  \        leg 2
         (about 9.8-10 m)   /    \   (about 9.8-10 m)
                           /      \
        insulator ------- /        \ ------- insulator
        (ends 2.5 m+ above ground, out of reach)
        rope to stake                      rope to stake
     <---- about 14-16 m end to end (legs ~120 degrees apart) ---->

  Cut each leg 10.3 m (0.2 m long), then trim 5 cm at a time for best signal.
  An inverted V resonates 3-5 % lower than a flat dipole; the table value
  143/f = 20.1 m total is the flat-wire start. 50-ohm coax or ladder line down.
  NVIS height: about 0.1-0.25 wavelength = 4-10 m at 7 MHz, 8-20 m at 3.6 MHz.
```

### F3. Dimensioned text diagram: guyed mast, top view and side view (10 m mast) [GEN]

```
  TOP VIEW (3 guy anchors, 120 degrees apart)        SIDE VIEW
            anchor A  (7 m from base)                    | top (10 m)
                 \                                       |-- upper guys at 8 m
                  \                                      |   (3 ropes)
        mast ------ o ------ anchor B                    |-- middle guys at 4 m
                  /                                      |   (optional, tall masts)
                 /                                       |
            anchor C                                  ground, base on a plank
  Anchor distance = 0.5 to 1 x mast height; each anchor a buried log or deadman
  at least 1 m deep. Minimum clearance from any power line = 1.5 x mast height
  plus the length of the antenna wires.
  Raise with 3+ people, a tag line at the top, and one person per guy.
```

### F4. Dimensioned text diagram: beacon tower and firebreak (30 m) [GEN]

```
  top view, not to scale                      side view
  +--------------------------------+         roof (green-bough smoke pile beside)
  |   cleared bare ground          |         ___________
  |   >= 30 m in EVERY direction   |        |  fuel pile |  stone/earth base
  |        +--------------+        |        |   2-3 m    |  2-3 m wide
  |        | tower 2-3 m  |        |   shelter, water barrel, log book 5 m away,
  |        +--------------+        |   upwind of the tower when lit
  |   shelter + water 8-10 m away  |   no grass, brush or trees in the cleared ring
  +--------------------------------+
```

### F5. Fillable planner 1: signal and range-test log

```
SIGNAL TEST LOG
Date | Time | Device (whistle/horn/bell/mirror/lamp/beacon) | From | To | Distance (km)
Weather (wind dir/speed, haze, snow) | Heard/seen? Y/N | Operator | Notes
____ | ____ | ______________________________________ | ____ | ____ | ______
____ | ____ | ______________________________________ | ____ | ____ | ______
Best distance achieved by each device (summary line): _____________________
```

### F6. Fillable planner 2: radio net schedule and log

```
NET SCHEDULE (written, two copies; one kept off site)
Station A: ______ Station B: ______   Distance: ____ km
Night crystal/band: ________ MHz (switch at sunset +/- ____ min)
Day crystal/band:   ________ MHz (switch at sunrise + ____ min)
Fallback band: ________ MHz   Courier backup (days): _____
Challenge words list sent by courier on: ________  by: ________
NET LOG
Date | Time in | Time out | Freq | Station heard | Signal 1-5 | Msg no. | Operator | Remarks
```

### F7. Fillable planner 3: courier station waybill and log

```
LETTER NO. ____  PRIORITY 1 / 2 / 3     FROM: ______________  TO: ______________
DATE/TIME SENT: ____________   SEAL MARK: __________   COPY KEPT BY: __________
Station | Time in | Time out | Rider/runner | Animal | Condition | Signature
______  | ______  | _______  | ____________ | ______ | _________ | _________
RECEIPT RECEIVED (date/time): ____________   If not within 2x expected time: RESEND
```

### F8. Fillable planner 4: type, crystal and equipment inventory

```
EQUIPMENT LOG
Item | Make/number | Tested date | Power used | Works? | Location | Notes
CRYSTALS (label every one):  Freq (MHz) | Marked on case? | Used for night/day | Tested
TYPE INVENTORY (per case):  letter | count at start | count now | missing/damaged
Lead-handling check:  wash basin [ ]  no food [ ]  wet-wipe bench [ ]  hands washed [ ]
```

---

## Part G. Verification (web access was available this run; results recorded)

**G1. Wind-chill frostbite thresholds (for D3).** Searched 2026-12-04. The US National Weather Service Wind Chill Temperature Index chart (weather.gov, "wind-chill-brochure.pdf") shows frostbite times of about 30 minutes, 10 minutes and 5 minutes in its three shaded bands, with the colder bands near −40 and below; other Canadian municipal cold-weather notices (a Rocky Mountain House-area page) give "wind chill −25 to −44: danger of skin freezing, exposed skin may freeze in mere minutes". Environment Canada's own page was **not** opened this run. **Status: [GEN] [VERIFY]** against Environment Canada's wind-chill hazard table; the −35 rule in D3 is a deliberately conservative library choice.

**G2. Heliograph range (chapter §1, §3.2 and Vol 10 Ch 2).** Searched 2026-12-04. The US National Park Service (Fort Bowie) states the greatest recorded heliograph distance was **183 miles (about 295 km)** between mountain peaks in Colorado and Utah during 1890s US Army trials. A secondary summary gives a rule of thumb of **about 10 miles of range per inch of mirror diameter** under good conditions. The chapter's "10–30 km realistic, 50 km or more reported" is therefore **conservative and consistent**; **replace "links over 100 km are recorded [?]" with: the recorded maximum is about 295 km (183 mi) with large mirrors, from mountain peaks, in very clear air.** A 10–15 cm mirror (4–6 in) might in theory reach 60–100 km on a mountain, but **in central Alberta parkland haze, trees and low relief make 10–30 km the planning figure**. [UNCERTAIN: secondary sources].

**G3. Items on the standing verify list that do NOT appear in this chapter:** bleach and chlorine doses, canning times, cure ratios, magnetic declination, ice thickness, selenium/copper for forage, varroa. The chapter has none of these, so nothing to check. (Ice values: the library standard is in `00-front-matter.md`; courier routes over ice: use 15 cm one person on foot, 20 cm group, 25–30 cm horse and sled, 40 cm+ loaded team.)

**G4. Computed values re-checked this pass (all agree with the chapter, within rounding):** horizon table (3.57 √h); radio horizon (4.12 √h; 30 m + 2 m = 28.4 km; 100 + 100 m = 82 km); dot length 1200 ÷ wpm; dipole and quarter-wave lengths (143/f, 71.5/f); coil turns by Wheeler (0.0172 n² µH on the 1-inch form) and the 200 pF table; pi-filter C (1 ÷ 2π fc R) and L (2R ÷ 2π fc) for 3.6, 7.1, 10.1 and 14.2 MHz; press mechanical advantage (2π × 1,000 ÷ 50 = 126, so a 200 N push at 20 % efficiency ≈ 5,000 N); 470 Ω × 10 in parallel = 47 Ω, 10 W; battery sizing 175 Wh ÷ 0.5 = 350 Wh ≈ 29 Ah. **Not verified by test:** the circuits (regenerative receiver, Pierce oscillator, antenna tuner), type-metal pour temperatures, roller recipe, press dimensions. These stay [UNCERTAIN] until tested on real parts.

**G5. Type metal and casting (chapter §9.5).** Not re-researched this run. Typical alloys named in the chapter (about 60–85 % lead, 10–30 % antimony, 3–12 % tin) match common published foundry and Linotype-style ranges **[GEN]**. **Safety rule stands: casting outdoors, dry metal, face shield, no children or pregnant people, and no eating on site.**

---

## Part H. New content for the chapter (genuinely missing before this pass)

**H1. A complete one-page start card for a village with no radio at all** (extends §10)
1. Week 1: bell or rail; eight-signal code on the hall wall (F1); one Keeper of Signals plus deputy; signal log (F5).
2. Month 1: pick two lookout hills from the horizon table (§3.1); mirror and flag tests on a clear day; log results.
3. Months 2–6: first courier line to the nearest settlement (§4, E2); one waybill pad (F7); winter plan (D3, D4).
4. Months 6–24: salvage radio (§5.1); first net (E3, F6); two operators trained to 10 wpm (§6.1).
5. Year 2+: printing (§9); copies of the survival cards; masters stored in a second building.

**H2. Heliograph troubleshooting table (new)**

| Problem | Likely cause | Fix |
|---|---|---|
| Far station sees nothing | Beam off target, drift, haze | Re-aim every 1–2 min (D1); retest on a clear day; shorten the hop; use a larger or second mirror |
| Flash seen only briefly | Mirror spot smaller than the sun's drift | Re-aim; use a slightly cloudy mirror to widen the cone |
| Watcher cannot read it | Sending too fast; no shutter discipline | Slow to 5 wpm; clearer dot/dash; agree a "slower" signal (3 dots) |
| No sun | Overcast, evening | Lamp (§3.5) or beacon (§3.4); courier |
| Bright flash at someone not intended | Beam swept across road or aircraft | **[!] Never flash toward aircraft or road drivers**; keep the beam low and off public roads |

**H3. Radio first-power-up checklist (one page)**
- [ ] Battery out of case, not swollen or hot (§5.1)
- [ ] Voltage and polarity checked twice against the label
- [ ] Series fuse or lamp in place
- [ ] Listen first with antenna; hear hiss before any transmit
- [ ] Transmit **only** into a dummy load or antenna (§7.3)
- [ ] Antenna 1.5 × mast length from any power line (§8.2)
- [ ] Result logged on the equipment sheet (F8)

**H4. Heritage and alternative signalling (short list, all low-tech, civilian)**
Smoke puffs by day, flag colours agreed by the community, whistle codes for herders and children, drum messages, church-bell and school-bell chimes, lantern or lamp flashes with a hinged shutter, **horn calls for hunters and herders**, ground panels (X = need medical help; arrow = direction travelled), stone cairns and blaze marks on trails (agree one marker per trail and write the meaning in the signal book).

---

## Part I. Open items remaining after this addendum

1. Test circuits on real parts: regenerative receiver, Pierce oscillator, pi filter, antenna tuner. Replace ASCII with drawn diagrams.
2. A verified semaphore chart (only if a printed one survives; otherwise Polybius stays).
3. Tested Stage B power amplifier; tested two-handheld repeater.
4. Environment Canada wind-chill table; battery data sheet for cold derating; section-number check for Vol 6 Ch 6 §2/§8/§9, Vol 5 Ch 3 §2.3/§8/§9, Vol 7 Ch 6 §5.5/§9.4, Vol 10 Ch 4 §9.
5. Vol 10 Ch 1 timeline placement check.
6. Apply Part D corrections (D1, D2, D3, D4) in the main text during assembly.

*End of pass-2 addendum.*
