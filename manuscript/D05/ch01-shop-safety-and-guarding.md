# D05 Chapter 1: Shop safety, guarding and lock-out

Volume D05 Mechanical Engineering and Precision Manufacturing. Chapter status: complete draft, written 2026-12-05. Not reviewed by a safety officer, an engineer or a clinician. Not field tested. Numbers marked `[UNVERIFIED]` were not checked against a source in the writing run and are listed in section 22 for the verifier. Every worked number in sections 5 to 12 was computed by `manuscript/D05/calc/ch01_shop_safety_calc.py` (output beside it).

Cross-references use the fixed chapter plans: A05 (energy and mechanics), D01 (tools), D04 (electrical), D05 (this volume, "ch 2", "ch 3"...). A01, A03, A04, A06 are cited by volume and the central Alberta library chapter they come from, because their plans were not fixed when this was written. Region: the source text was written for central Alberta; cold-shop notes (brittle steel, ice on floors, dry winter air) are marked "central Alberta".

## Purpose and when to use this chapter

Read this chapter before you run, build or repair any machine in this volume, and again before you let anyone else near one. It does four jobs.

1. It lists **what actually hurts people in a workshop** and the rule that stops each injury (sections 3 and 4).
2. It gives the **numbers behind the rules**: how fast a wheel rim moves, why a spinning wheel is dangerous, how much energy a flywheel stores, how long a machine coasts after the power is off (sections 5 to 8).
3. It gives **guarding, lock-out and emergency-stop methods** that can be built from wood, sheet, wire and rope (sections 9 to 12).
4. It gives **the injury responses that cannot wait for another volume**: crush, amputation, eye, burn, entanglement (section 13).

Nothing in this volume is safe to attempt on the strength of the instructions alone. A workshop is made safe by layout, guards, habits and a second person who is allowed to say stop. This chapter says how to arrange that.

## 1. Warnings first

1. **Rotating machinery does not stop for you.** A shaft, belt, chuck, drill or wheel that catches a sleeve, glove, hair, scarf or cord pulls the person in faster than they can react. A belt at 9 m/s moves a metre in about 0.11 s (T11 of the script). There is no time to pull free. Prevent the catch; you cannot out-run it.
2. **No gloves, rings, watches, loose sleeves, neck cords or loose hair at any rotating machine.** Tie hair back; roll or button sleeves; remove jewellery. Gloves are allowed only for handling hot, sharp or heavy stock away from the machine.
3. **Eye protection is worn at every cutting, grinding, chipping, hammering and casting operation.** Safety spectacles from salvage, a face shield made from clear sheet, or mica or glass goggles with side shields are all better than nothing (section 4.3).
4. **Never use an abrasive wheel that is cracked, chipped, wet on one side, unmarked as to speed, or run above its marked speed** (section 6). A wheel that bursts is a bomb with a flying rim.
5. **Never reach into, across or under a moving belt, chain, shaft or gear.** Stop, lock out, then adjust (section 11).
6. **Never work under a load held only by a jack, a hoist or a rope.** Block it first (ch 2).
7. **Never leave a running machine unattended, and never leave a charged, heated or pressurised object unmarked.** Mark it and say so aloud.
8. **Two people in the shop for any new or dangerous operation**: one works, one watches and holds the right to stop the work. A person alone at a lathe at night is the commonest fatal arrangement.
9. **Fatigue, hunger, cold, haste and alcohol cause more injuries than ignorance.** Stop when tired. Do not start a long cut at the end of a day.
10. **Fire and fumes**: no hot work near fuel, oil rags, sawdust or flammable dust; ventilate when brazing, soldering with fluxes, burning off paint or galvanising (zinc fume fever), grinding lead-bearing or cadmium-plated parts. Carbon monoxide from engines and forges kills silently (A05 ch 5 and ch 10).
11. **Do not use these methods for weapons or explosives.** This volume contains none and the guarding rules do not make such work safe.

## 2. Prerequisites and cross-references

- None to start. Chapters 2 and 3 of this volume build on this one.
- A05 ch 4 (shafts, bearings, belts, driven machines) designs the lineshaft; this chapter guards it. A05 ch 5 and A05 ch 10 give carbon monoxide, fuel, fire and steam safety; this chapter points to them and does not repeat boiler rules (see ch 2 for pressure vessels in general).
- D01 ch 9 (the forge and the smith's own tools) and ch 10 (heat treatment) cover forge burns, quench fires and hot-metal handling. D01 ch 4 covers the bench.
- D04 ch 1 gives electrical isolation, lock-and-tag and proving dead. Electric motors in a shop are locked out by the procedure there plus section 11 here. Work above extra-low voltage needs the trained person that D04 requires.
- A01 (survival, first aid, central Alberta library vol 1 ch 3 to ch 4) and A03 (medicine, vol 3 ch 1) for wound care. Section 13 here is the short form.
- A06 (building; library vol 6 ch 6 settlement planning and fire safety) for shop building, exits and fire separation.
- A08 (society) for who may authorise a lock-out and who keeps the incident log.

## 3. The hazards, with the rule that answers each

| Hazard | What happens | Rule |
|---|---|---|
| Entanglement in shaft, belt, chuck, drill, feed screw | Clothing or hair wraps in under a second; limbs are drawn in and broken or torn off | No loose items; guard every rotating part; stop before touching; no emery cloth wrapped round the fingers on turning work (ch 9) |
| Nip points (belt on pulley, gear mesh, chain on sprocket, roller pair) | Fingers or hands drawn in and crushed | Fixed guard at each nip; no belt shifting by hand while running; use a fork or shifter |
| Flying parts | Chips, sparks, broken wheel, broken tool, thrown chuck key | Eye protection; screens; shields; chuck key never left in the chuck; wheel guards |
| Burst of rotating mass (grinding wheel, cast flywheel or pulley, grindstone) | Fragments leave at rim speed | Rated wheels, speed limit, ring test, guard, stand out of line (section 6) |
| Crush and drop | Load slips; jack tips; bench collapses; stacked stock rolls | Cribbing, rated tackle, never under, ch 2 |
| Hot metal and fire | Forging, brazing, quench oil flash, sparks in rags | Fire bucket and sand, no oil near forge, wet floor never near hot work, D01 ch 9 |
| Pressure | Hoses, receivers, hydraulics, boilers | Ch 2 and ch 11; water-test, never air-test |
| Cuts and punctures | Files without handles, burrs, wire, chisel heads mushroomed | Handle every file and tang; dress mushroomed heads; deburr; sheath edges |
| Noise | Hearing loss from hammering, grinding, engines | Section 8 |
| Dust and fume | Metal fume fever, silica, lead, wood dust, grinding dust | Ventilation, damp methods, mask or wet cloth, not eating in the shop |
| Electricity | Shock, burn, motor starts unexpectedly | D04 ch 1; lock-out at section 11 |
| Ergonomic and lifting | Back injury, hernia | Team lift (section 12), height of bench and trestle, rest breaks |
| Cold, central Alberta | Steel becomes brittle at very low temperature; ice on floors; numb hands | Warm steel before striking or testing; sand the entrance; keep hands warm so feel is not lost; do not strike hardened tools that have been outside at −30 °C until warmed [UNVERIFIED temperature threshold, see section 22] |

## 4. The shop itself

### 4.1 Layout

1. **Machines apart.** Leave at least the length of the longest workpiece plus 1 m of clear floor on the operator side of any machine, and a clear walkway of at least 1 m between machine rows [planning figure, UNVERIFIED as a standard].
2. **Two exits**, not through the same room, not blocked by stock. A door that opens outwards and a window that can be opened or broken.
3. **Hot work and fuel on one side**, machine tools on the other. Forge, brazing hearth and quench tanks sit near the door and away from sawdust, oil, and the lineshaft.
4. **The power source (water wheel, engine, motor) outside or behind a wall where possible**, with a main stop that can be reached without crossing the machines.
5. **Floors**: dry, level, swept, and free of oil. Oil on a floor is a fall waiting. A packed earth floor with sand or a plank floor is usable. Concrete is cold and hard on the body; stand on a wooden grating at long jobs.
6. **Lighting**: bright, shadow-free, from two sides. A target of about 500 lux at a fine-bench or lathe work point is common in modern practice [UNVERIFIED]. Under the A05 power budget you may only have daylight and oil lamps: place machines at windows, face north to avoid glare from sun on bright steel, and put a lamp where the cutting is. Never carry a naked flame near oil, solvent or sawdust.
7. **Heat**: in winter keep the shop at least cold enough that you remain alert, but warm enough that hands keep feel. A small stove outside the machine area with a fenced chimney is better than a brazier among the machines.

### 4.2 Housekeeping rules

1. Clean chips with a hook or brush, never bare hands; swarf wraps and cuts.
2. Rags with oil or linseed oil can heat and ignite by themselves; keep them in a closed metal can, burn or wash them at day end [fire practice; see A06/A01 fire safety].
3. Every tool has a place; a tool left on a machine bed or table is thrown or jammed.
4. Spills: sand or sawdust for oil, then sweep up and discard away from fire.
5. Fire kit at each exit: two 10 L buckets of dry sand (about 16 kg each at 1.6 kg per litre of dry sand), a bucket of water for wood and paper, a damp blanket or wet sack for clothing fires, a shovel. Water never goes on oil, hot oil, hot fat or burning metal chips.

### 4.3 Personal protection from salvage

| Need | Source | Note |
|---|---|---|
| Eye | Safety glasses, welding goggles with clear lenses, face shield of clear sheet (celluloid is flammable; use glass or hard plastic from salvage) | Replace if scratched; test by a blow with a light hammer only on a spare |
| Ear | Closed-cell foam plugs from salvage, wax and cotton, or ear muffs made from wool-lined cups | Must seal; a loose plug does little |
| Dust | Damp cloth folded over mouth and nose; masks from salvage | A damp cloth is a poor but real filter for coarse dust and is useless for fume; ventilate instead |
| Hand | Leather gloves for hot, sharp stock only; never at rotating machines | |
| Foot | Leather boots with steel toecaps if salvaged; otherwise stout boots; no sandals | |
| Body | Close-fitting cotton or wool overalls or apron; synthetic fabrics melt and stick to skin from sparks | Leather apron for grinding and hot work |
| Head | Hair tied; cap | A cap that covers long hair is the best answer at a lathe |

## 5. Quantities used in this chapter

- **Peripheral (rim) speed** v = π D n / 60, with D in m, n in rev/min, v in m/s.
- **Kinetic energy of a rotating rim** E = ½ m v² (thin rim) or ½ I ω² (general), with ω = 2πn/60.
- **Centrifugal hoop stress in a thin spinning ring** σ = ρ v² (ρ = density in kg/m³, v in m/s, σ in Pa). It does **not** depend on the ring's diameter; only on rim speed.
- **Coast-down time** under a constant retarding torque: t = I ω / T.
- **Noise level**: levels add logarithmically; two equal sources add 3.0 dB; level falls about 6 dB for each doubling of distance outdoors or in a large room [free-field idealisation].

## 6. Abrasive wheels, grindstones and flywheels

### 6.1 Why speed matters

A spinning ring is pulled apart by its own mass. For a thin ring the pull per unit area is σ = ρ v². For a cast-iron rim (ρ about 7200 kg/m³) at 25 m/s that is 4.5 MPa, which is small compared with the strength of sound cast iron (of the order of 100 to 200 MPa in tension, UNVERIFIED). At 100 m/s it is 72 MPa. Stress rises with the **square** of speed: doubling speed quadruples stress (script T2).

Why then limit a flywheel to about 25 m/s rim speed, as the central Alberta text (library vol 5 ch 4, §4.2) does? Because real wheels are not thin rings. Arms, hub, casting porosity, cooling cracks, repairs and old flaws raise local stress many times above the ring figure, and a crack that starts at a flaw runs at once. The speed limit protects against what you cannot see. Treat 25 m/s as a **firm limit** for cast iron and for anything not made from a known, sound, uniform material [UNVERIFIED as a standard figure; source is the central Alberta text, itself marked CHECK].

### 6.2 Vitrified or bonded abrasive wheels

1. **A wheel is rated for a maximum speed in rev/min; the rating is on the label, the blotter or the flange.** If there is no marking, treat it as unrated and **do not run it above 15 m/s rim speed** until you have tested it, and never above the speed at which the wheel was designed to run [UNVERIFIED; planning figure for unmarked old wheels, chosen as conservative].
2. **Ring test.** Hang the wheel on a finger through the bore (or a cord), tap it with a wooden handle of a screwdriver or a light wooden mallet at 45° on each side about 25 to 50 mm from the rim. A sound wheel gives a clear ring. A dull thud or a rattle means a crack. Do this every time a wheel is mounted. Test wheels that are dry; a wheel wet inside rings dull.
3. **Mounting.** Use flanges at least one third the wheel diameter [UNVERIFIED], recessed and equal, with blotting-paper or soft gasket washers between flange and wheel. Tighten the nut only enough to hold, not hard. A bore that is loose on the spindle should be fitted with a bushing, never a wedge.
4. **Run a new wheel at full speed for at least a minute with everyone out of line of the wheel and the guard in place.** A standing person is never in the plane of the wheel.
5. **Guard.** The guard covers at least the upper half and the back of the wheel and is strong enough to hold a fragment; steel plate about 6 mm thick for a 200 mm wheel is a reasonable start [UNVERIFIED]. The opening should be as small as the work allows.
6. **Tool rest.** The gap between rest and wheel stays about 2 to 3 mm [UNVERIFIED]. Adjust with the machine stopped. A work piece caught in a larger gap is jammed and breaks the wheel or the hand.
7. **Stand to the side** during starting, and never grind on the side of a straight wheel unless it is built for it.
8. **Wet grinding** (grindstone running in water): do not leave a stone standing in water; the wet portion softens and the stone goes out of balance and can burst.

### 6.3 Grindstones (sandstone) and hand-turned stones

Hand stones and water-wheel-driven stones run slowly (the worked example below is 3.1 m/s for a 1 m stone at 60 rpm, script T1). They burst rarely but crush and entangle. Keep the crank handle shielded so that a loose hand cannot be dragged. Never drive a large stone from a high-speed motor or engine without rated speed reduction.

### 6.4 Worked example: wheel and flywheel speeds

| Item | Diameter, rpm | Rim speed |
|---|---|---|
| Bench grinder wheel | 200 mm at 2800 rpm | 29.3 m/s |
| Grindstone | 1.0 m at 60 rpm | 3.1 m/s |
| Cast flywheel | 0.6 m at 800 rpm | 25.1 m/s |
| Flat-belt pulley | 0.15 m at 1200 rpm | 9.4 m/s |
| Cast pulley | 0.45 m at 400 rpm | 9.4 m/s |

The cast flywheel is exactly at the 25 m/s limit; it must never go faster. To raise speed by 10 % you need either a lighter, solid steel disc that is known to be sound, or a smaller wheel. For a steel ring, stress at 60 m/s is 28 MPa; if the steel is sound, that is far below yield, but welds, rivets and unknown stock still call for the same caution.

### 6.5 Stored energy

A cast-iron rim of 50 kg at 25 m/s holds E = ½ × 50 × 25² = 15,625 J. That equals dropping the same 50 kg from 31.9 m (script T3). A 200 mm grinding wheel of about 1.9 kg at 2800 rpm holds roughly 420 J (T5): enough to break bones, which is why it is guarded even though the energy is small compared with the flywheel.

## 7. Coasting, braking and stopping

A rotating mass does not stop when the power is cut. For the 50 kg rim of radius 0.3 m at 800 rpm, I = m r² = 4.5 kg m², ω = 83.8 rad/s, and the coast-down time with friction torque T is I ω / T:

| Retarding torque | Time to stop |
|---|---|
| 2 N m (a free-running shaft) | 188 s |
| 10 N m | 38 s |
| 50 N m (brake applied) | 8 s |

(script T4). So a flywheel can keep turning for three minutes after the engine is shut off. **Rules:**

1. A flywheel is fenced or fenced and has a hand brake or clutch where it is used with machines.
2. After "stop", wait until motion has stopped completely; do not guess by eye. Watch a reference mark on the rim.
3. A belt-driven machine is stopped by shifting the belt to a loose pulley or by a clutch, never by stuffing wood into the spokes.
4. An emergency stop must be reached within one stride of the operator and must stop **power**. Rope-pull stops along a lineshaft (a cord that drops the belt or lifts the shifter) are described in section 10.

## 8. Noise, dust and fume

### 8.1 Noise

Hammering, grinding, engines and sawing are loud enough to damage hearing over years. Two equal sources add 3 dB; ten equal 90 dB machines together produce 100 dB (script T6). Moving a worker from 1 m to 2 m from a source reduces the level by about 6 dB, and to 4 m by about 12 dB. A shop with three machines running at once is much louder than one. **Run only the machines you need, put the loudest outside or behind a wall, and wear ear protection for any job that makes you raise your voice to be heard at arm's length.** A damaged ear does not recover. [The 85 dB and 3 dB exchange figures used in modern regulation are not quoted here; UNVERIFIED.]

### 8.2 Dust and fume

- Grinding steel and brass creates fine metal dust; stone and brick create silica dust. Work outdoors or at an open door; wet the work where possible.
- Brazing, soldering and hot-cutting galvanised or plated steel produces zinc or cadmium fume. Zinc fume gives "metal fume fever" (chills, headache hours later); cadmium is more dangerous. Do not braze or burn cadmium-plated parts. Cut galvanised parts outdoors with a mask or a damp cloth and wind behind you.
- Lead (solder, babbitt, batteries) is a cumulative poison. Do not eat, drink or smoke in the shop; wash hands before food; do not file or sand lead dry; pour only in ventilated air. Cross-reference D01 ch 5 and A03.
- Solvents (petrol, paraffin, thinners): ventilate, no flame, no skin soaking. Do not use petrol to wash hands.

## 9. Guarding: what to build

### 9.1 What a guard is for

A guard is a barrier that prevents a body part from reaching a hazard. It must be **fixed** (needing a tool to remove), **sound**, **not create a new hazard**, and **not be removable in use**. A guard that is taken off "for a minute" is a guard that has failed.

### 9.2 Rules for opening size

A guard of mesh or bars must be tight enough that fingers cannot reach the hazard. Modern safety standards give gap sizes against distance (a finger can reach through a small gap only a short distance); the exact values were not read for this chapter. Use this conservative method instead:

1. If the guard edge is **closer than about 100 mm** to a nip or moving part, the guard must be **solid** (sheet, board) or the openings **no wider than 6 mm** [UNVERIFIED planning figure].
2. If the edge is **further than about 300 mm**, openings up to about 25 mm may be used for mesh [UNVERIFIED planning figure].
3. Between 100 and 300 mm, interpolate in steps; when in doubt use solid plate.
4. A guard is **never** a place to hang tools or rags.

### 9.3 Guard types from salvage

| Hazard | Guard | Material | Notes |
|---|---|---|---|
| Belt and pulley | Box guard fully enclosing belt run and pulleys; hinged inspection door that can be opened only with a tool | Planks, sheet iron, wire mesh | Leave a gap at the bottom for belt to enter, narrow, with a closing sheet |
| Lineshaft | Cover boards or a tube (a half-round sheet) along the whole exposed shaft where people pass within about 2.5 m of the floor or work platform | Planks, tin plate | Collars, set screws, keys are the worst snag points; cover them with a loose sleeve |
| Gear mesh | Solid cover over the teeth, with a window for oiling | Wood or sheet | Never run unguarded wooden or iron gears; see ch 7 |
| Chain and sprocket | Full enclosure | Sheet | |
| Flywheel | Rail or fence at least 1 m away, or a solid cover; a brake | Rail and posts | Ice or mud near the fence is a slip risk |
| Lathe chuck and spindle | A guard over the chuck or a shield; a sleeve for the leadscrew and feed rod; chuck key hung on a string and chain from the headstock so it cannot be left in | Sheet, chain | Ch 9 |
| Drill press | Chuck guard; clamp the work, do not hold it in the hand | Tube, vice | A drill catching sheet metal will spin it into the operator's hand; use a stop or clamp |
| Grinder | Wheel guard and tool rest (section 6) | Plate | |
| Saws | Blade guard; riving knife; push stick | Board | See A04 vol 4 ch 1 |
| Trip hammer, press | Fixed guard that closes the opening before the stroke, or a two-hand control | Board, lever | Never hold work by hand under a falling hammer; use tongs |

### 9.4 Safe positions and distances

- A person who needs to put hand near a moving hazard uses **a tool**, never a hand: push stick, brush, hook, tongs.
- Place machines so that **a rotating part never points at a doorway, a walkway or a seat**.

## 10. Emergency stops and starting

1. **Every belt-driven machine has a loose pulley or fork shifter** that can be moved while running. A shifter fork with a lever arm of 0.6 m to the hand and 0.1 m to the fork multiplies a 250 N hand force to 1500 N at the belt (script T7).
2. **A "kill cord"**: a rope running along a lineshaft or across the shop, attached to a lever that drops the main belt off its pulley or opens a clutch. Pulling it anywhere stops the shop. Test weekly.
3. **Starting**: shout "starting" and wait for "clear" from the watcher, with the guard in place and the chuck key out.
4. **Restart after stoppage**: never resume without first finding why it stopped. A stopped machine is often stopped for a good reason.
5. **Water-wheel drive**: the headgate (A05 ch 2) is the main stop. A runaway wheel is stopped by closing the gate, not by touching the wheel.
6. **Engine drive**: the main stop is the engine's own stop, plus a bypass clutch.

## 11. Lock-out

The lock-out procedure makes a machine **safe to reach into**. It is used before any adjustment, clearing of a jam, belt change, oiling of moving parts, or repair.

### 11.1 The procedure

1. **Announce** the intention to the person in charge and anyone nearby.
2. **Stop** the machine by its normal control.
3. **Isolate** every energy source:
   - mechanical: belt off to a dead pulley, clutch out, shaft disconnected, or a physical pin through the line;
   - electrical: main switch off, **locked open**, and a tag (D04 ch 1);
   - water: headgate closed and pinned, or a plank across the race;
   - fuel and engine: engine stopped, spark-plug lead or magneto disconnected, fuel valve closed;
   - stored energy: springs relaxed, loads lowered to the ground or blocked, air and hydraulic pressure released, flywheel stopped;
   - gravity: loads on a hoist or press ram lowered to rest.
4. **Lock and tag**: each person who works on the machine puts **their own padlock and a tag with name and date** on the isolating point. The machine cannot be started until every lock is removed by its owner. Where padlocks are not available, use a pin through the clutch lever tied with the worker's own cord, and a board across the belt, **and** a person stationed at the control.
5. **Test**: try to start the machine by the normal control. It must not move. Return control to off.
6. **Work**, using a second person as a watcher on any job inside the guard.
7. **Restore**: tools out, guards back, everyone clear, locks removed by their owners, announce, start.

### 11.2 Special cases

- **A jam in a machine under load** (a stalled saw, a stuck press): the energy stored in the jam may release when you free it. Lower or support loads first; free with a lever from a distance.
- **Adjusting a running machine** is never accepted. If a job cannot be done stopped, the machine needs redesigning (for example, a grease nipple moved to the outside).

## 12. Lifting people, loads and the body

1. **One person lifting alone: plan for about 25 kg as a comfortable limit [UNVERIFIED planning figure; real limits depend on the lift].** Teams of n people with an efficiency of 0.8 can lift about 40 kg (two), 60 kg (three), 80 kg (four) (script T10). Above that use a hoist or levers (ch 2).
2. Lift with the legs, back straight, load close; do not twist while carrying.
3. **Agree a signal** before a team lifts; one person calls the lift.
4. **Bench height** about at the height of the elbow for light work; lower for heavy filing, so you can use body weight.
5. **Rest breaks** at least every hour for repetitive or strenuous tasks.

## 13. Injury response in the shop

These are the short forms. For full care consult A01 and A03.

**Entanglement.** Stop the machine **first** by the nearest stop. Do not pull the person. Cut or open the belt if needed. Support the trapped part; control bleeding; keep the person warm and calm. A crush of a limb for more than about 15 minutes can cause poisoning when released (crush syndrome); this needs a doctor, if there is any, and is a reason to keep the person under observation and give plenty of fluid by mouth if they are alert [UNVERIFIED time; see A03 for the care of crush injury].

**Amputation.** Press firmly on the stump with a clean cloth; raise the limb; if bleeding is life-threatening and does not stop, use a tourniquet two fingers' width above the wound, tightened until bleeding stops, note the time, and do not release it. Wrap the severed part in a clean damp cloth, place it in a plastic bag, and keep it cool, not frozen and not in direct contact with ice.

**Eye injury.** Do not rub. For dust or small loose particles, irrigate with clean water for at least 15 minutes while holding the eyelids open. For a penetrating object, **do not remove it**; shield the eye with a cup taped to the face (do not press), keep the person still and get help. Chemical splashes: flood with clean water for at least 15 to 20 minutes, continuing on the way to help.

**Burns.** Cool with cool running water for 20 minutes; remove rings and watches before swelling; cover loosely with clean cloth. Do not use butter or oil. Hot-metal burns and steam burns are deep; treat for shock. Chemical burns (lye, acid, flux): flood with water for at least 20 minutes.

**Electric shock.** D04 ch 1 section 6.1.

**Fire in clothing.** Stop, drop, roll; smother with a blanket. Water on skin after the flames are out.

**Hand-wound and puncture.** Wash well with clean, boiled and cooled or clean running water; look for embedded metal; do not close dirty wounds tightly. Tetanus is a risk after a rusty or dirty-tool wound; see A03.

## 14. Materials and tools

| Item | Substitute | How to make |
|---|---|---|
| Padlock and tag | Wooden peg through hasp with a name carved and a cord | A hole in a clutch lever and a tapered hardwood peg; or a bolt through a loose pulley bracket |
| Machine guard | Planks 25 mm thick nailed to a frame; sheet iron from drums; fence wire with 6 mm squares (hardware cloth) | Frame from 40 × 40 mm timber, panels held by screws not nails if they must be removed |
| Eye protection | Glass from clear window pane cut to a frame with a headband; mica | Leave an air gap at top to prevent fogging; check a spare for impact |
| Wheel guard | 6 mm steel plate, bent or bolted | See section 6.2 |
| Chuck key tether | Light chain and ring fixed to headstock | |
| Stop cord | Rope or wire along the shop roof | Pulleys at corners, a lever and spring to throw the belt off |

## 15. Condition tiers

- **Standard** (supplies work): bought guards, rated wheels, locks, labels, first-aid kit. Follow the manufacturer's data on speed, flanges and guard strength where they exist.
- **Resource-constrained** (a shop with salvaged and made machines): section 6 speed limits apply strictly; build the guards of section 9; keep a lock-out log of who locked what.
- **Emergency** (a few people, days): choose the **fewest machines**; run only those you can watch; avoid abrasive wheels of unknown rating (file instead); no unguarded belts; no lathe or drill work alone.

## 16. Inspection and tests

Daily, before start: floor clear; guards in place; chuck key out; wheel ring-tested on first use of the day if it has been moved; belts sound; stop cord free; fire kit in place; first-aid kit stocked.

Weekly: test the stop cord; look at set screws, keys and collars; check belt laces and flat-belt joints; look at all wheels for cracks; check guards for loose screws and wear; tidy.

Monthly: check ladders, trestles and benches for rot, loose joints and cracks; check lifting tackle (ch 2); check the sand and water supply.

After any incident or near miss: stop the shop; write down what happened, with time and place; fix the cause; the next person to use the machine must be told.

## 17. Failure modes and troubleshooting

| Symptom | Likely cause | Check or fix |
|---|---|---|
| Wheel vibrates, pulses | Out of balance, glazed face, loose flange, worn bearing | Stop; true the face; check the flange; replace |
| Guard removed "to work faster" | Guard in the way of a normal task | Redesign the guard; do not accept the removal |
| Belt jumps off | Pulleys out of line, loose belt, wrong crown | Align pulleys (ch 6); fix; guard still on |
| Machine starts when supposed to be locked out | Single isolation; control not tested | Always test after locking |
| Chuck key flies off | Key left in chuck | Tether it; make it a habit |
| Hearing ringing at end of day | Noise exposure | Hearing protection, fewer machines |
| Near misses never reported | People fear blame | Make the log a place for learning, not punishment (A08) |

## 18. Maintenance

Keep a **machine log** for each machine: date, what was done, who, what is next. It should record guard state, wheel changes and ring tests, belt replacements and any incident. Oil bearings on a schedule (ch 5). Replace worn or damaged guards at once. Keep the lock-out locks tagged and counted.

## 19. Worked example: setting the guard and speed for a new grinder

A 200 mm wheel with no marking is found. The motor-drive (or belt drive) gives 2800 rpm.

1. Rim speed = π × 0.200 × 2800 / 60 = 29.3 m/s. This is above the 15 m/s cap that section 6.2 sets for an unmarked old wheel.
2. To bring the wheel to 15 m/s the drive must give n = 15 × 60 / (π × 0.200) = 1432 rpm [simple algebra], or the wheel diameter must come down to 100 mm at 2800 rpm.
3. Choose a pulley ratio of about 2:1 (belt rule from section 5 and A05 ch 4): 2800 rpm → 1400 rpm.
4. Ring test; fit flanges and washers; fit the guard (6 mm plate, covering the upper half and the back); set the rest at 2 to 3 mm; run empty for one minute with the shop cleared of people in the plane of the wheel.
5. Record the wheel, speed and test in the machine log.

## 20. Quick-reference table

| Quantity | Value | Where |
|---|---|---|
| Rim speed | v = π D n / 60 | s5 |
| Hoop stress of ring | σ = ρ v² | s5, s6.1 |
| Cast flywheel speed limit | about 25 m/s [UNVERIFIED] | s6.1 |
| Unmarked wheel cap | about 15 m/s [UNVERIFIED] | s6.2 |
| Tool-rest gap | 2 to 3 mm [UNVERIFIED] | s6.2 |
| Guard opening near hazard | 6 mm or solid [UNVERIFIED] | s9.2 |
| Coast-down time | t = I ω / T | s7 |
| Noise doubling | +3 dB per equal source | s8 |
| Team lift | 25 kg per person × 0.8 [UNVERIFIED] | s12 |
| Burn cooling | 20 minutes | s13 |
| Eye irrigation | at least 15 minutes | s13 |

## 21. Figure list

1. **F-D05-01.** Plan view of a small shop: machines, exits, power source outside, fire kit, kill cord line.
2. **F-D05-02.** A belt box guard: side and end elevation, hinge, inspection door and fixing screws.
3. **F-D05-03.** Wheel guard and tool rest: section through wheel, flange, guard and rest, with the 2 to 3 mm gap marked.
4. **F-D05-04.** Ring test of a wheel: finger through bore, tap points at 45°, good and bad sounds noted.
5. **F-D05-05.** Lock-out board: tag with name and date, peg through clutch lever, belt on dead pulley.
6. **F-D05-06.** Kill cord arrangement: rope, pulleys, spring and belt-throw lever.
7. **F-D05-07.** Flywheel fence: rail, posts and brake lever, with a reference mark on the rim.

## 22. Sources, verification notes and open items

- Source for rules and the shop table: `central-alberta-library/v05-c04-engines-machines.md` Part 0 (safety table), §1.3 (shop minimum), §4.2 (belts, flywheels, rim speed 25 m/s marked CHECK), §5 (boiler rules, handled in ch 2 here). Rules on crank handling, chuck gloves and grinders come from Part 0 there.
- The formulas in sections 5 to 8 are standard mechanics (rim speed, ring stress, kinetic energy) and the arithmetic was re-run by script. Their use as limits is judgement, not a standard.
- **Open [UNVERIFIED] items for the verifier**: strength of sound cast iron in tension; 25 m/s flywheel limit; the 15 m/s cap for unmarked wheels; flange size (one third of diameter); the 2 to 3 mm tool-rest gap; guard plate thickness; gap sizes of guards; lighting (500 lux); layout clearances; lifting limit of 25 kg; the temperature at which steel becomes brittle in cold; the 3 dB exchange rate and 85 dB limit; crush syndrome time (15 minutes); the tourniquet distance; first-aid practice in section 13 should be checked against A03 once its chapter is fixed.
- **No web lookups were made in this run.** No test result, standard or regulation has been read. No part of this chapter has been tried in a workshop.
- Not covered here and sent to others: boiler and pressure-vessel rules (ch 2 here, A05 ch 10); electrical isolation (D04 ch 1); forge safety (D01 ch 9); fire in buildings (A06).
