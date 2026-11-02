> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: tuning
phase: 0
status: draft
updated: 2026-10-16
tags: [tuning, ufo-for-eggs]
---
# Tuning - every Part 7 number (all `ASSUMED` starting values)
Source: [[MASTER_PROMPT_FULL]] Part 7 (lines 889-1111). Code home: UfoConfig sections (see [[CONFLICTS]] B). Change values here first, never inline in code. Old design-doc values are in [[CONFLICTS]] C.

## 7.1 Thrust -> max range
`MaxRange(t) = BASE_RANGE + RANGE_COEFF * t ^ RANGE_EXP` x `rangeMultiplier`

| Key | Value |
|---|---|
| BASE_RANGE | 300 |
| RANGE_COEFF | 12 |
| RANGE_EXP | 0.95 |
| rangeMultiplier | 1.0 (field exists now, used later) |

Reference: T 0 = 300, 10 = 407, 25 = 555, 60 = 887, 100 = 1,253, 150 = 1,701, 300 = 3,007, 600 = 5,529, 1,000 = 8,795, 1,150 = 10,002, 1,500 = 12,787, 2,000 = 16,712.
(Superseded past T 10 by 7.1b, 2026-10-16.) Old thrust for zone start on Perfect: Forest 116, Desert 346, Frozen 681, Dino 1,125, Future 1,717. On Yellow: Forest 169, Desert 480, Frozen 935, Dino 1,535.

## 7.1b Zones + piecewise range (2026-10-16, content agent; economy_sim decides - TUNING 7.10 lever 1)
Formula above only up to `KNEE` = 10 Thrust (range 407). Past it MaxRange is log-interpolated through the zone anchors (NeedThrust -> zone Start); past the last zone the last segment's slope continues. Gates ~x4-5 per zone (Steal An Egg shape). Code: `C.ZONES` / `ZONE_DEFS`, `C.RANGE.ANCHORS`, `UfoMath.maxRange` / `thrustFor`.
| # | Id | Name | Emoji | Length (studs, default) | Start | NeedThrust ("Need N Thrust" sign) | RecFlight | Site every |
|---|---|---|---|---:|---:|---:|---:|---:|
| 1 | Farm | Pip Pasture | 🙂 | 1,400 | 0 | 0 | 0 | 200 |
| 2 | Forest | Mossy Hollow | 😮 | 2,000 | 1,400 | **500** (was 2,500) | 10 | 300 |
| 3 | Desert | Sunny Dunes | 😅 | 2,800 | 3,400 | **5,000** (was 13,000) | 50 | 400 |
| 4 | Frozen | Frosty Peaks | 😨 | 3,600 | 6,200 | **30,000** (was 45,000) | 110 | 500 |
| 5 | Dino | Stomp Valley | 😱 | 4,700 | 9,800 | **220,000** (was 120,000) | 200 | 600 |
**Map V4 override (2026-10-16, map agent, `C.ZONE_LENGTHS`): 1,000 / 1,000 / 1,250 / 1,250 / 1,500 -> Starts 0 / 1,000 / 2,000 / 3,250 / 4,500, strip end 6,000** (Throw an Egg rhythm: a 250-stud section each, real border = 12-stud water / lava strip; strip 160 wide, lanes 22 apart).
**2026-10-22 (7.46, TAE first): Frozen 30,000 -> 20,000, Dino 220,000 -> 110,000 (gates now 400 / 4.8K / 20K / 110K / 770K = x12, x4.2, x5.5, x7, then x3.5).**
**2026-10-16 econ agent G (fix round, audit Economy rows 2-3):** NeedThrust front-loaded like Steal An Egg (quick first unlock): 500 / 5K / 30K / 220K (x10, x6, x7.3); RecFlight unchanged (zone_guardian_sim still passes every zone).
First site = Start + 250; last <= End - 100. Lengths are defaults: the map agent may override with `C.ZONE_LENGTHS` (layout section); Start/anchors follow. Zones 6-12+: append a row (+ guardian, odds, species, ZONE_MULT).

## 7.2 Timing (`TIMING`)
| Key | STANDARD | ASSIST |
|---|---|---|
| period (s) | 1.60 | 2.40 |
| startDelay (s) | 0.25 | 0.25 |
| syncBuffer (s, 11.2) | ~0.25 | ~0.25 |
| maxDuration (s) | 6.00 | 6.00 |
| minInputDelay (s) | 0.15 | 0.15 |
| latencyCompCap (s) | 0.12 | 0.12 |
| RED | 0.00-0.35 x0.50 | none (0.00-0.00; floor = GOOD, 2026-10-18 gameplay review) |
| YELLOW | 0.35-0.70 x0.75 | 0.00-0.40 x0.75 |
| GREEN | 0.70-0.90 x0.90 | 0.40-0.75 x0.90 |
| PERFECT | 0.90-1.00 x1.00 | 0.75-1.00 x1.00 |
ASSIST used for first 3 launches and after 3 consecutive WEAK. Triangle wave; half-open bands; 1.0 = PERFECT. Watch: STANDARD uniform taps -> PERFECT ~10 % (timing_sim).

## 7.3 Landing
`intended = MaxRange * rangeMult * timingMult`; `landing = snapDown(max(intended, firstSite))`. Farm sites: 250, 450, 650, 850, 1,050, 1,250 (Part 5.5). Invariant: landing <= MaxRange * rangeMult.

## 7.4 Launch kinematics (`LAUNCH`)
| Key | Value |
|---|---|
| LAUNCH_DURATION(d) | clamp(2.8 + d / 1100, 3.2, 14.0) s |
| MAX_CRUISE_SPEED | 1,100 studs/s |
| ACCEL_FRACTION a | 0.22 |
| DECEL_FRACTION b | 0.28 |
| CRUISE_ALTITUDE | 60 |
| HOVER_HEIGHT | 26 |
| PAD_LIFTOFF_HEIGHT | 6 |
| Quick Launch | duration x 0.65, min 2.5 s (12.6) |
| WINDUP | 2.3 s tap -> liftoff (close over-the-shoulder shot + result word; TAE 4.6-7.9 s; ORDER 2026-10-23b V1) |
Altitude: liftoff -> cruise over first ~35 %, -> hover in decel. `vc = 1/(1 - a/2 - b/2)`.

## 7.5 Escape flight (`FLIGHT`)
`MaxFlightSpeed(fs) = 90 + 12 * fs ^ 0.65` -> fs 0 = 90, 10 = 144, 25 = 187, 50 = 243, 110 = 345, 200 = 466, 300 = 579, 500 = 772.
Recommended FS: Farm 0, Forest 10, Desert 50, Frozen 110, Dino 200.

| Key | Value |
|---|---|
| ACCELERATION | 120 studs/s² (x handling) |
| BRAKE_DECEL | 160 studs/s² |
| TURN_RATE_MAX | 150 deg/s (x handling) |
| ALTITUDE_MIN / MAX | 18 / 90 above ground |
| CLIMB_SPEED | 40 studs/s |
| BANK_MAX | 15 deg |
| CORRIDOR_HALF_WIDTH | 70 UFO centre (soft wall from clamp(|start lane x|, SOFT_WALL_INNER 58, SOFT_WALL_FROM 70): inner lanes 58, outer pads 70 = no pull, R2-D1 2026-10-23; landing clamp 70; validation limit 78); strip walls inner face |x| = 80 (map V4 2026-10-16, was 260 / 230 / 270) |
| THROTTLE_FLOOR / min (14.1) | 0.55 / 0.30 |
| Glide height assist | 35 |
| Farm autopilot blend (first 3 escapes) | 15-20 % |
| Validation (14.3) | maxStep = vmax x 1.12 x dt + 3; VIOLATION_FAIL 12, decay 1/s; no packets 2 s extrapolate 0.5 s, 6 s = Timeout |

## 7.6 Guardians (`GUARDIANS`)
| Zone | Pursuit | Turn | Start gap | Grace | Catch r | Lunge | x | Telegraph | Cooldown | Shield |
|---|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|
| Farm | 63 | 70 | 220 | 2.5 | 16 | none | - | - | - | 1 |
| Forest | 122 | 90 | 200 | 2.0 | 15 | swoop | 1.35 | 0.9 | 7.0 | 0 |
| Desert | 214 | 110 | 190 | 1.8 | 14 | dive | 1.45 | 0.8 | 6.5 | 0 |
| Frozen | 306 | 120 | 180 | 1.6 | 14 | cold-wind sweep | 1.50 | 0.8 | 6.0 | 0 |
| Dino | 416 | 140 | 170 | 1.4 | 13 | screech-dive | 1.55 | 0.7 | 5.5 | 0 |
Catch = 0.20 s inside radius. Shield: slow to 60 % for 1.0 s, guardian Recovering 1.5 s, no stacking within 1.5 s. Lead time 0.35 s; spawn +25 up; grace speed 50 %; Recovering 50 % for 1.2 s; earliest catch >= 4 s. Frustration assist: -8 % after 3 fails in a zone, max -16 % (15.9). Threat HUD: DANGER <= 60, CLOSE <= 130.

### 7.6b Guardian names + lunge (2026-10-16; ASSUMED where marked)
Farm Honkzilla (goose, no lunge, 1 shield) / Forest Grumblehoot (mossy owl, Swoop) / Desert Sandswoop (vulture in sunglasses, Dive) / Frozen Blizzbeak (puffin, WindSweep) / Dino Screechasaurus (pterodactyl, ScreechDive). Looks + behaviour text in `C.GUARDIANS`.
Lunge: Chasing -> Telegraph (x TelegraphSpeed 0.6) -> Lunging (x LungeMult, turn x LungeTurn 0.25, LungeTime 1.0 s) -> Chasing; only within LungeRange 110 and never before EarliestCatch 4 s (no catch either). LungeTime / LungeRange / LungeTurn / TelegraphSpeed / Accel 60: ASSUMED. zone_guardian_sim at RecFlight: Good bot 100 % every zone, Average 98-100 %, Poor 3-100 %; Average at the previous zone's RecFlight 0-7 %.

## 7.7 Egg odds (`EGGS`, % per zone)
| Rarity | Farm | Forest | Desert | Frozen | Dino |
|---|---:|---:|---:|---:|---:|
| Common | 69.95 | 44.9 | 17.8 | 0 | 0 |
| Uncommon | 22 | 33 | 38 | 24.8 | 0 |
| Rare | 7 | 16 | 28 | 38 | 30 |
| Epic | 1 | 5 | 12 | 25 | 40 |
| Legendary | 0 | 1 | 3.6 | 10 | 22 |
| Mythic | 0 | 0 | 0.4 | 1.9 | 7 |
| Secret | 0.05 | 0.1 | 0.2 | 0.3 | 1 |
2026-10-16: every zone got its own Secret (Steal An Egg shape), taken from the commonest row; rows sum to 100 (content test). Mutation: Normal 92 / Golden 7 / Rainbow 1 -> x1 / x2 / x5. Size: Small 15 / Normal 70 / Large 12 / Huge 3 -> x0.8 / x1.0 / x1.35 / x1.8 (model scale same). First egg = guaranteed Wobblechick Normal/Normal; `FIRST_EGG_BOOST` off.

**7.7b (2026-10-20 RC fix, odds fall with rarity - TAE):** Farm Legendary / Mythic / Secret 0.3 / 0.1 / 0.7 -> 0.7 / 0.6 / 0.5 (Common 68.9 -> 68.2); Forest Mythic / Secret 0.4 / 0.7 -> 0.6 / 0.5. Rule (Lune suite `oddsorder`): past a zone's most likely tier every rarer tier <= the one below, for every luck / floor / event combo.

## 7.8 Income (`ANIMALS`)
`income = RARITY_BASE * ZONE_MULT * mutation * size * globalIncomeMult (1)`
RARITY_BASE: Common 1, Uncommon 3, Rare 10, Epic 40, Legendary 160, Mythic 700, Secret 3,000. ZONE_MULT: Farm 1, Forest 2.5, Desert 6, Frozen 15, Dino 40.
Other: release value = income x 30 (Phase 7); offline cap 2 h at 25 % (built 2026-10-16, 7.11); CASH_SOFT_CAP 9e15; PENDING_EGG_CAP 10; animals cap 200.

### 7.8b Species (2026-10-16): 7 per zone, 35 total, list in `C.ANIMALS` (`SPECIES`)
Every rarity a zone can roll has >= 1 species; two species share a rarity by Weight (e.g. Wobblechick 60 / Puddle Piglet 40). Farm: Wobblechick, Puddle Piglet, Buttercup Calf, Fluffle Lamb, Hoppity Hare, Honkling, Starhoof Pony (Secret). Forest: Acorn Squeak, Prickle Pup, Hootlet, Fernfox, Toadstool Toad, Glimmer Stag, Moonmoss Sprite. Desert: Dune Fennec, Prickly Gecko, Humpy Camel, Scorpip, Sunbeam Sphinx, Mirage Jackal, Sunstone Scarab. Frozen: Snowball Seal, Pebble Penguin, Flurry Fox, Mittens Walrus, Aurora Owl, Glacier Mammoth, Crystal Yeti. Dino: Stompy Trike, Pebble Raptor, Leafy Longneck, Spiky Steggo, Rumble Rex, Lava Ptero, Meteor Rex.

## 7.9 Upgrades (`UPGRADES`), cost = round(base x growth ^ level)
| Upgrade | Max | Base | Growth | Effect |
|---|---:|---:|---:|---|
| ThrustTraining | 10 | ladder 7.9c | ~x30 | ladder 7.9c (was 20 / 50 / 1.55 / x(1 + 0.5 L)) |
| FlightTraining | 8 | ladder 7.9c | ~x25-30 | ladder 7.9c (was 20 / 80 / 1.55 / x(1 + 0.5 L)) |
| UFOHandling | 10 | 400 | 1.75 | +4 %/L accel + turn |
| PenCapacity | 8 | 500, 2.5K, 12K, 60K, 300K, 1.5M, 7M, 35M | - | 4 -> 12 slots |
| UFOTier | 5 | 2.5K, 40K, 600K, 8M, 120M | - | x training gain (7.9b) |
Training: THRUST_BASE_PER_SECOND 2.0 (1.0 per 0.5 s tick), FLIGHT_BASE_PER_SECOND 0.8 (0.4 per tick), TICK 0.5 s, TRAINING_MAX_DISTANCE 14, stop after 2 invalid ticks.

### 7.9c Training ladder (2026-10-16, training agent; GAPS #7 = Steal An Egg treadmill SHAPE, our numbers; economy_sim tuned)
Each trainer level = a clearly bigger "+N" per 0.5 s step (~x2-2.5) for a price ~x30 higher. Gain shown/paid = ladder gain x equipped UFO tier Mult. Level shown to players = L + 1 (sign "Level 4 > Level 5  +10 > +20  $1.8M").
| Level L (shown L+1) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Thrust +N per step | 1 | 2 | 5 | 10 | 20 | 48 | 110 | 250 | 560 | 1,250 | 2,800 (max) |
| Thrust price L -> L+1 | $25 (2026-10-17 onboarding: was $60; tutorial "Earn cash: $N / $25") | $2K | $60K | $1.8M | $50M | $1.5B | $45B | $1.3T | $40T | $1.2Qa | - |
| Flight +N per step | 0.4 | 1 | 2 | 4 | 8 | 15 | 25 | 40 | 60 (max) | | |
| Flight price L -> L+1 | $250 | $6K | $150K | $4M | $100M | $3B | $80B | $2T | - | | |
Flight is gentler on purpose: `MaxFlightSpeed` has no cap yet (FS 60/step for an hour = FS ~430K = absurd speed) - cap needed before zones 6+.
Trainer look bands (client-only, `C.TRAINER_LOOKS`): L 0-2 Basic white; L 3-5 Gold + side rails + gold glow; L 6-8 Neon cyan + pylon; L 9+ Cosmic purple + orb. "+N" pops grow 15 % per band.
Sim result (economy_sim, 9 seeds, median): Forest 10.3 min (8-13), Desert 28.3, Frozen 70.1, Dino 126.9 min (90-152); greedy bot ends TT4 FT3 Tier4. Dino is sensitive to Thrust L4 gain (22 -> Dino 103 min, 20 -> 127 min).
**7.9c is SUPERSEDED by 7.9d (no timed training any more).**

### 7.9e Speed L1 cheaper (2026-10-20, Claude, TAE first, audit Polish row 1)
FlightTraining Costs L1 $250 -> **$80**, L2 $6K -> **$3.5K** (L3+ unchanged; ratios x44 / x43 / x27 / x25 ...). Why: run 2 at Speed 0 is a sure Farm catch (guardian_sim FS 0 caught 100 %, by design), and $250 was ~100 s of the tutorial animal's $2.4/s; $80 = ~25 s after the tutorial hatch ($19 held). economy_sim PASS (Forest 4.8, Desert 13.9, Dino 116.3, Candy 351.2 min, all inside +-10 %). No after-catch hint (owner rejected).

### 7.9d Buy-only ladder (2026-10-18, config seat; owner order DECISIONS 2026-10-18 "REMOVE the Thrust trainer and the Speed trainer")
Decision: the trainer stations are gone, so a stand buy (Cash or Robux step) is the ONLY Thrust / Speed source (+ Index rewards). Gain per buy = `M.buyGain` = `BUY_SECONDS / TICK x Gains[new L + 1] x UFO tier Mult` (Thrust also x `F.thrustMult` = rebirth x boosts x ThrustMult product, UfoPlotServer `P.grantBuyGain`). `BUY_SECONDS` stays **5** (x10) and `TICK` 0.5; the **Gains** ladder carries the old trained amounts instead (each buy pays the whole step at once). Thrust prices L4+ re-cut so each buy lands at its zone time (the old price gaps were sized for minutes of training); Flight prices unchanged. `C.TRAINING` keeps only `TICK` + `BUY_SECONDS` (THRUST / FLIGHT / MAX_DISTANCE / BAD_TICKS removed); `C.TRAINER_LOOKS` / `TRAINER_RECOLOUR` / `TRAINER_SIGN` removed (no reader). Max 14 / 8, `C.STEP_ORDER` + Robux step bands unchanged.
Design: buy L3 -> Forest, L4 -> first rebirth (need 1.36K), L5 Desert, L6 Frozen, L7 Dino, L8 Lagoon, L9 Jungle, L10 Candy, L11-14 feed the rebirth chain (R25 need 22.8B).
| Thrust L (bought) | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Gains[L+1] before | 1.4 | 2 | 3.2 | 5 | 10 | 20 | 56 | 130 | 250 | 560 | 1,250 | 2,800 | 6,200 | 13,500 |
| Gains[L+1] after | 1.5 | 3.5 | 42 | 65 | 370 | 1,600 | 7,400 | 26K | 70K | 280K | 950K | 3.2M | 11M | 37.5M |
| price before | 15 | 90 | 500 | 2K | 60K | 1.8M | 50M | 1.5B | 25B | 200B | 2T | 18T | 180T | 1.6Qa |
| price after | 15 | 90 | 500 | **3K** | **22K** | **800K** | **15M** | **110M** | **800M** | **9B** | **80B** | **750B** | **7T** | **60T** |
Gains[1] stays 1 (level 0, never paid). Flight Gains[L+1] (L 1-8): before 1 / 2 / 4 / 8 / 15 / 25 / 40 / 60, after **1.2 / 2.9 / 4.1 / 5.8 / 27 / 67 / 142 / 199** (cumulative Speed after buy ~ the old trained FS at that zone: L1 12, L2 ~55, L5 ~1.5K, L6 ~5.5K).
Test bands re-cut (local/run_tests content): Thrust price ratio L4+ x7-45 (was x20-45 for L4-7), gain step x1.4-12 (was x1.4-3). Sims: no "train" action any more (run, or wait for Cash), Thrust buy x paid tm and x rebirthThrustMult (= live P.grantBuyGain).
Sim lines (2026-10-18, check.ps1 CHECK PASS; before = timed training at 5 s buy gain):
- economy_sim before: Forest 4.7, Desert 15.5, Frozen 54.0, Dino 110.1, Lagoon 174.5, Jungle 257.5, Candy 357.4 min.
- economy_sim after: `PASS median first egg: Farm 0.4 min (0-0), Forest 4.7 min (3-7), Desert 15.4 min (13-39), Frozen 59.7 min (47-77), Dino 119.6 min (97-160), Lagoon 182.1 min (145-234), Jungle 263.4 min (213-320), Candy 355.4 min (300-416) | end T 23685820 FS 5510 TT10 FT6 Pen8 Tier5 Active15 $10005024/s | vs before: Candy -2%, Desert -2%, Dino +4%, Forest -4%, Frozen +7%, Jungle +2%, Lagoon +4% || paid x4 Thrust: Dino 51.6 min, Candy 3.0 h` (randomness gate +-10 % kept, not re-baselined).
- pacing_sim after: Speedrunner F2P Candy 280.8m, Good 328.5m (Forest 3.8, Desert 13.4, Frozen 62.1, Dino 133.1), Kid 412.1m. Rebirth: first Speedrunner 0.12 h, **Good 0.14 h (8.4 min), Kid 0.15 h (9 min)** (owner 7-10 min: OK; before Good 0.12 h); by 10 h / 24 h / 72 h = 23 / 24 / 24 for all three (before Good 18 / 22 / 24). **Index 100 %: Good 44.82 h, Kid 46.88 h** (owner ~50 h: OK; before 39.89 h / 54.23 h). Speedrunner Thrust x4: Candy 2.07 h. Rebirth need R1 1.3K ... R25 22.8B; top buy (TT14, tier 6) = +2.2B Thrust before rebirth mult. Open (other seats): quest `Train60` (Stat TrainSec) and tutorial step `FirstTrain` have no trainer any more.
Migration: none needed. Saves keep `d.Thrust`, `d.FlightSpeed` (the time-trained amounts already sit in them) and `d.Upgrades` levels (UfoPlotServer `F.fill` only clamps them to 0..Max, and Max is unchanged); a player at L4+ just sees the cheaper next price.

### 7.9b UFO tiers (2026-10-16, DECISIONS 2026-10-16 = GAPS #8): bought with Cash, Mult x Thrust AND Flight training gain
| Tier | Id | Name | Mult | Cost |
|---|---|---|---:|---:|
| 1 | TinSaucer | Tin Saucer | x1 | owned |
| 2 | ZippyDisc | Zippy Disc | x1.5 | 2,500 |
| 3 | StarCruiser | Star Cruiser | x2 | 40,000 |
| 4 | CometClipper | Comet Clipper | x3 | 600,000 |
| 5 | GalaxyGlider | Galaxy Glider | x4 | 8,000,000 |
| 6 | NovaMothership | Nova Mothership | x6 | 120,000,000 |
`trainTick = ladder Gains[L + 1] (7.9c) x tierMult` (`UfoMath.trainTick(stat, level, tierLevel)`; the old `1 + 0.5 L` formula is superseded).

## 7.10 Pacing targets
First Thrust <= 10 s; first launch <= 60-90 s; first hatch <= 3 min; **first Forest egg ~5 min (4-6.5, 2026-10-16 fix round: Steal An Egg quick first unlock)**; Desert ~15-20 min; Frozen ~1 h; **Dino ~2 h** (2026-10-16 owner task; was 6-10 h). If sim/playtest is > 2x off, retune here. **Known tension (18.3):** pure training reaches Dino in ~9 min at x1 -> levers in order: piecewise range, diminishing Thrust gain, guardian speeds, upgrade growth. Sim decides.

## 7.11 Hatch timers / Index rewards / offline income (`HATCH`, `INDEX`, `OFFLINE`; GAPS 4-6, 2026-10-16, ASSUMED)
Hatch seconds by egg rarity: Common 5 (2026-10-23b V7, TAE 5 s), Uncommon 45, Rare 90, Epic 165, Legendary 900, Mythic 1800, Secret 3600; very first egg 3 s; free TUTORIAL COMPLETE egg 10 s (`C.HATCH.TUTORIAL`, 2026-10-17 onboarding); unknown rarity 60; hold-to-hatch 0.4 s. Eggs keep growing while offline.
Index one-time reward per new species (x ZONE_MULT of its zone): Cash Common 50, Uncommon 150, Rare 500, Epic 2K, Legendary 8K, Mythic 35K, Secret 150K; Thrust 5 / 12 / 30 / 80 / 200 / 500 / 1500.
Offline: income/s x min(away, 2 h) x 25 %, nothing under 60 s away; server-computed on join, collected from the welcome-back card.

## 7.12 Sell / Active pets / tutorial egg (`SELL`, `ACTIVE`, `TUTORIAL_EGG`; GAPS 9 / 10 / 13, 2026-10-16, ASSUMED)
Sell value = animal income/s x RELEASE_MULT 30 (7.8), at least $1; up to 200 animals per sell.
Active pets: only Active animals earn (live + offline). Start 3 Active slots; "+1 SLOT" prices (Cash): 500, 2.5K, 12K, 60K, 300K, 1.5M, 7.5M, 40M, 200M -> max 12 (= max pen slots). New hatched animals start Active while a slot is free; older profiles get Equip Best on load.
Tutorial complete: one free Farm Uncommon egg (pending egg), once per profile.

## 7.13 Pet look: Golden / Rainbow / size kg (`PET_LOOK`, client-only, 2026-10-16, ASSUMED)
Golden: 3 gold tones (dark B07812 / mid FFC42E / light FFEC8C) by part brightness, Reflectance 0.18, sparkles 3/s, life 1.1 s, size 0.12 x model height, at most **6** emitters at once (was 12; perf fix 2026-10-16). Rainbow: hue cycle 0.25 per s, updated 15 Hz, 48-step palette, saturation 0.75, value 0.78 dark / 1 light, no updates past 120 studs. Weight kg = base by rarity (Common 1.2, Uncommon 2, Rare 3.5, Epic 6, Legendary 12, Mythic 25, Secret 60) x zone (Farm 1, Forest 1.5, Desert 2.2, Frozen 3.2, Dino 5) x Size Mult ^ 2, +-12 % per animal.

## 7.14 Plot fix C (`C.PLOT_FIX`, `C.EGG_LOOK`, `C.OFFLINE` override; 2026-10-16, fix agent C; ASSUMED)
- Offline (TAE "$X Offline A Day!"): CAP 86400 s (1 day), RATE 0.1 of income/s (a full day = 2.4 h of live income), MIN_AWAY 60 s. Replaces 7.11's 2 h x 25 %.
- Income = Active animals x F.coinMult (2x Cash pass x2, VIP x1.5) x (1 + Index bonus) x Cash boost. Index milestones per zone: 4 found = +5 %, all 7 = +10 % (best row per zone, zones add up; exclusives don't count).
- Pen billboards 3.6 x 1.9 studs (eggs 3.4 x 1.2), shown within 40 studs; "+$N" pops within 40 studs.
- Growing egg wobble +-4 deg / 1.5 s, 30 Hz, within 60 studs; ready bounce 0.35 studs. Hatch cracks at 0 / 0.25 / 0.5 s (8 / 12 / 16 deg, pitch 1 / 1.05 / 1.1), reveal at 0.8 s; rays 30 deg/s for 1.5 s (Rare+); confetti 25 / 40 (Rare, Epic) / 60 (Legendary+).
- Egg look: ring from Uncommon (0.15 tall, egg W + 0.4), PointLight from Rare (1, range 8), sparkles from Epic (rate 3, size 0.3), gold cap from Legendary, Neon pattern from Mythic; nest 0.35 tall, W x 1.3, 6 twigs.

## 7.15 Retention rewards + products (2026-10-16, econ agent G; Retention and Monetization Plan + DECISIONS 2026-10-16; ASSUMED)
Code: UfoConfig `C.Daily / Gifts / Quests / QuestBonus / Codes / OnlineTrack / Passes / Products / DEALS / REWARD / BOOSTS / SKINS / Badges`. All switched on by ONE flag `C.RETENTION_READY` (integration agent, after the core is verified); Shop stays off. No Gems anywhere.
Reward kinds: `IncomeMin` n = n min of your live income/s (floor $250), `Egg {Zone|"Best", Species?, Rarity?, MinRarity?, Mutation?}`, `Boost {Kind Thrust|Cash|Luck, Mult, Min}` (stack cap 120 min), `GrowAll`, `Skin`, `Animal` (exclusive), `Fallback` (owned skin/animal).
| What | Values |
|---|---|
| Daily (missed day -> Day 1, VIP x2 on IncomeMin / boost minutes) | d1 5 min income, d2 x2 Thrust 15 min, d3 Farm Rare egg, d4 15 min income, d5 Golden egg (best zone, rolled), d6 Grow All, **d7 Moonbeam Saucer skin (exclusive, never sold; owned -> 30 min income)** |
| Playtime gifts (session min) | 2: 2 min income, 5: x2 Thrust 10 min, 10: Farm Uncommon egg, 15: x2 Cash 10 min, 25: Forest egg, 40: Golden egg (best zone), 60: Grow All, 90: Rare+ egg (best zone), **120: Beamling (exclusive animal, Rare x best-zone income; owned -> 30 min income)** |
| Quests (3/day from 8) | Launch 5 (5 min) / Launch 10 (10 min) / 2 GREAT+ (x2 Thrust 10) / 1 PERFECT (10 min) / Bring home 3 (8 min) / 6 (x2 Cash 10) / Hatch 3 (8 min) / Train 60 s (x2 Thrust 10); **all 3 -> Golden egg (best zone)** |
| Codes | WELCOME = 5 min income + x2 Thrust 10 min; RELEASE = Golden Farm egg (ends 2030-01-01) |
| Online (min today) | 5: 2 min, 10: 3 min, 20: x2 Cash 10 min, 30: 5 min, 45: Farm Uncommon egg, 60: 10 min; Group 10 min, Invite 5 min |
| Boards | TOP CASH/S (`d.CashPerSec`), FURTHEST LAUNCH (`d.BestDist`, m) + Spenders / Weekly Spenders |
| Badges (Id 0) | Welcome, First Legendary, First Secret |
| Passes (R$, + Gift product same price) | 2x Cash 149, VIP 249 (x1.5 Cash, 2x daily, gold tag, VIP trail), 2x Luck 199 (Random), Fast Hatch 199 (x0.5 hatch time), Auto Hatch 99, Bigger Pen 99 (+3 cells), +2 Active 149 |
| Products (R$) | Starter 19 (x2 Thrust 30 min + Golden Hoppity Hare egg + 10 min income min $2.5K + Starter Saucer; once, 24 h); Daily Deal 15 (rotates Grow All / x2 Cash 30 / x2 Thrust 30 / 20 min income); Skip Hatch 3/6/9/15/25 (<= 1 m / 5 m / 15 m / 30 m / 1 h left); Grow All 49; x2 Thrust 15 min 9 (HUD side offer); x2 Cash 15 min 9; x2 Luck 15 min 9; 2x Server Luck 15 min 36; Thrust Multiplier T1-T8 5/9/19/29/49/79/129/199 = x1.5/2/3/4/6/8/12/16 training gain; Skip Active slot 1-9 5/9/15/25/36/49/79/99/149; Skip Pen level 1-8 9/15/25/36/49/79/99/149; x3 Offline 12; Claim All Gifts 49; skins 19/29/49/79/129; Cash packs 9/29/89/199 = 10/36/120/300 min income (floors $250/$900/$3K/$7.5K) |
**Never sold or rewarded (Lune `config_g` no_pay_to_escape):** Flight Speed, shields / extra hits, guardian slow / stun, keep-egg / revive, zone unlocks, flat +Thrust, auto-launch / auto-escape, timing help.

## 7.16 Multiplayer (`C.MULTI`, 2026-10-16)
Ghost replicas of other players' runs 10 Hz, 0.15 s interpolation delay, drawn within 600 studs; hatch shout to the server from Epic. Plots per server = 6 (`C.SLICE.Plots`; owner sets Server Size 6).

## 7.17 Juice numbers (`C.SFX`, `C.SOUND_GROUPS`, `C.SFX_RULES`, `C.FX`; Juice Spec 2026-10-16)
Sound groups SFX 0.5 / UI 0.5 / Music 0.45 / Ambience 0.4; max 8 one-shots, pool 3 per key, pitch +-5 %, default per-key cooldown 0.04 s, 3D roll-off 20-200. Every id + volume per beat = Juice Spec section 2 (copied 1:1 into `C.SFX`; Id 0 = owner must supply: Honkzilla screech, wings, hub + escape music, chick cry). VFX budget <= 6 emitters, <= 100 particles/s each, <= 150/s total, <= 8 transient parts, <= 4 lights; LowFx = half counts, no lights; flashes <= 0.15 s and <= 2/s; shake 18 Hz (ignition 0.35/0.25, Perfect 0.6/0.3, caught 0.8/0.3, screech 0.3/0.5, ground 0.25/0.4 studs/s), UI shake 4 px 0.15 s; music duck 0.3 s in / 0.6 s out.
2026-10-22 juice rows 10-11: `C.FX.FOV_PUNCH` PERFECT 8 / GREAT 4 / GOOD 2 / WEAK 0 deg over 0.15 s; `C.FX.MAIN_PULSE` Launch! label idle breathe Amp 0.05, 1.2 Hz (lobby only, off in Reduced Motion).

## Other timings used by the run
Boarding 1.2 s (Quick 0.4 s); LAUNCH_COOLDOWN 1.0 s; PAD_MAX_DISTANCE 12; PLACE_MAX_DISTANCE 40; PLACE EGG button within 30; state timeouts Boarding 5 / Timing 8 / Launching d + 3 / Extracting 8 / Escaping <= 180 s; Safe Gate distance 60; Safe Area WalkSpeed ~22; autosave (template) 60 s; important-event save throttle >= 6 s.

## Measurements (fill in, never invent)
| Metric | Value | How measured |
|---|---|---|
| First egg per zone (economy_sim, median of 9 seeds, greedy "smart kid" bot, 2026-10-16) | Farm 0.4 min, Forest 9.5 (9-10), Desert 28 (20-31), Frozen 52 (41-60), Dino 132 (105-168) | old sim (every pen slot earned, no hatch wait) - superseded |
| First egg per zone, LIVE plot rules (pen slots hold growing eggs + animals, hatch timers, only Active earn, +1 SLOT / pen bought, sell weakest, Index rewards, 6 s walk per activity switch; 2026-10-16 econ agent G) | old gates: Forest 11.7, Desert 35.7, Frozen 57, Dino 102 min. **New gates: Farm 0.4, Forest 5.2 (5-7), Desert 18.4 (17-19), Frozen 61.7 (53-; some seeds jump Frozen), Dino 108 (89-137) min**; bot ends TT4 FT4 Pen7 Tier3 Active9 ~$31.5K/s. Paid Thrust x4: Dino 65 min | `local/run_tests.luau economy_sim` - asserts Forest 4-6.5, Dino 95-150, zones in order (SIM, not a playtest) |
| Real players | NOT MEASURED | - |

## 7.4b Carried egg overhead (`C.RUN`, integration 2026-10-16)
| Key | Value | Why |
|---|---|---|
| CARRY_EGG_SIZE | 3 studs | longest side of the carried zone egg (Steal An Egg holds a head-sized egg overhead) |
| CARRY_EGG_MAX_MULT | 1.5 | size mult kept on the carried egg, capped so Huge/Giant eggs don't cover the camera |
| CARRY_LIFT | 0.5 studs | gap between head top and egg bottom |

## 7.20 Zones wave 1: 6-8 (2026-10-16, zones-wave-1 config agent; spec [[Content Plan Zones 6-12]] sections 1 + 7; ASSUMED until the sims pass - results in Measurements)
Overrides older rows where they clash (7.4 launch max, 7.5 flight formula past FS 200, 7.9c Thrust ladder L6+, 7.11 Index Thrust). StreamingEnabled stays OFF for wave 1 (DECISIONS; map <= 550 parts per new zone).
| # | Id | Name | Emoji | Length | Start-End | NeedThrust | RecFlight | RecSpeed (studs/s at RecFlight) | Site every | Guardian | Floor / Wall / Bar |
|---|---|---|---|---:|---|---:|---:|---:|---:|---|---|
| 6 | Lagoon | Splashy Lagoon | 🤯 | 1,500 | 6,000-7,500 | 770,000 | 800 | 540 | 500 | Splashneck | #9BD9B0 / #F3DFA2 / #3FC7C9 |
| 7 | Jungle | Tumble Jungle | 😤 | 1,500 | 7,500-9,000 | 2,700,000 | 3,200 | 610 | 500 | Tigerfly | #2F8F6B / #4CB34A / #2FA36B |
| 8 | Candy | Sugarpop Land | 🤪 | 1,750 | 9,000-10,750 | 9,400,000 | 13,000 | 680 | 500 | Lollibat | #F7A8D2 / #FFF1F7 / #FF7FC0 |
Zone bar colours 1-5 (moved from UfoRun ZONE_COL into `ZONE_DEFS.Bar`): Farm #5FCD3C, Forest #23A055, Desert #F5BE3C, Frozen #6ECDFF, Dino #FF8C28. Borders: Lagoon recessed pool #4F9FD8 curb #F7EED2; Jungle river #6CBAD2 + 3 stepping stones #8E9A8A; Candy chocolate river #7A4A2E curb #F5D29A.
**Flight curve (stepped):** `MaxFlightSpeed(fs)` = `90 + 12 fs^0.65` up to `FLIGHT.KNEE` 200 (466), then log-interpolated through the zone anchors (RecFlight -> RecSpeed: 800 -> 540, 3,200 -> 610, 13,000 -> 680); past the last anchor the last slope continues; hard cap `FLIGHT.MAX_SPEED` **1,000** studs/s. Zones 1-5 unchanged (all RecFlight <= 200).
**Launch:** `DURATION_MAX` 14 -> **18** s, `MAX_CRUISE_SPEED` 1,100 -> **1,500** studs/s (no change for d <= 6,000; d 10,750 = 12.6 s).
**Guardians** (Shield 0, CatchRadius 13 from a front `CatchPoint`, EarliestCatch 4, fairness floors Telegraph >= 0.6 s, LungeMult <= 1.6, Grace >= 1.0):
| Zone | Name | Pursuit | Turn | StartGap | Grace | Lunge | LungeMult | Telegraph | Cooldown | Telegraph you see / hear |
|---|---|---:|---:|---:|---:|---|---:|---:|---:|---|
| Lagoon | Splashneck (giant swan) | 480 | 145 | 165 | 1.3 | TidalSwoop | 1.55 | 0.70 | 5.25 | wings fold back + water splash ring, honk-splash |
| Jungle | Tigerfly (tiger, leaf-butterfly wings) | 543 | 150 | 160 | 1.3 | PounceDive | 1.57 | 0.70 | 5.00 | crouches mid-air, tail wiggle, eyes flash yellow, growl |
| Candy | Lollibat (candy bat) | 605 | 155 | 160 | 1.2 | SugarSpin | 1.58 | 0.65 | 4.75 | spins in place with a sprinkle swirl ring, rising squeak |
**Egg odds** (Common / Uncommon 0): Lagoon Rare 26 / Epic 40 / Legendary 24 / Mythic 8.5 / Secret 1.5; Jungle 22 / 40 / 26 / 10 / 2; Candy 18 / 40 / 28 / 11.5 / 2.5. Hatch timers unchanged.
**Income** `ANIMALS.ZONE_MULT`: Lagoon 240, Jungle 1,400, Candy 8,500. `PET_LOOK.KG_ZONE`: Lagoon 7, Jungle 9.5, Candy 12.5.
**Index Thrust** `INDEX.THRUST_ZONE` (NEW, replaces ZONE_MULT in the Thrust part of `C.indexReward`; Cash part keeps ZONE_MULT): Farm 1, Forest 2.5, Desert 6, Frozen 15, Dino 40 (= old values), Lagoon 140, Jungle 490, Candy 1,700. A Secret = 1,500 x that (Lagoon 210K, Jungle 735K, Candy 2.55M) stays ~10 % of the next gate gap - a late Secret can never skip a zone.
**Species** (7 per zone: Rare x2 55/45, Epic x2 55/45, Legendary, Mythic, Secret): Lagoon BobberFrog, SnorkelOtter, PufflePuffer, Flamingle, Swanlet, CoralTurtle, PearlNarwhal (Secret). Jungle BongoMonkey, CurlyChameleon, TucaToucan, SnoozySloth, StripeyCub, ShadowPanther, JadeclawTiger (Secret). Candy GumdropBear, MallowBunny, Lollipup, CocoaCow, CupcakeKitty, Fluffcorn (Mythic, showcase), SundaeSupreme (Secret).
**Zone eggs** (`C.EGGS.Look`, data for UfoModelBuilder `Egg_<Zone>`): Lagoon base #9FE3D6, wave rings T2 + T5 #3F9FD8, foam dots T4 #FFFFFF, pink flower cap #FF9EC4; Jungle base #E89A3C, black #1E1E1E vertical stripes T2-T5 (2 per face), 2 leaves on the cap #3FAE3F; Candy base #FFC2DF, sprinkles #FFFFFF / #6FD3FF / #FFE14A / #7ED957 on Shell + T4, frosting drip ring T6 #FFF1F7, cherry ball cap #E0302E.
**Thrust ladder L6+ cheaper (~x9) + 2 levels (Max 10 -> 12):** Gains 1, 2, 5, 10, 20, **56** (was 48), **130** (was 110), 250, 560, 1,250, 2,800, 6,200, 13,500; Costs $60, $2K, $60K, $1.8M, $50M, $1.5B, **$25B** (was 45B), **$200B** (was 1.3T), **$2T** (was 40T), **$18T** (was 1.2Qa), **$180T**, **$1.6Qa** (all < CASH_SOFT_CAP 9e15). Flight ladder unchanged. UFO tiers 7-9 (x8 / x10 / x12): NOT added in wave 1 (the 5 -> 8 windows use tier 6; they come with zones 9+).
Pacing targets (economy_sim greedy bot median, first egg): Lagoon ~2.8 h, Jungle ~3.9 h, Candy ~5.4 h (window +-30 %); zones 1-5 unchanged (Forest ~5 min, Dino 95-150 min).
**Sim results (2026-10-16, VERIFIED by `local/check.ps1` CHECK PASS; SIM, not a playtest):** economy_sim median first egg Farm 0.4 / Forest 5.2 / Desert 18.3 / Frozen 57.3 / Dino 125.5 min, **Lagoon 192 min (3.2 h), Jungle 269 min (4.5 h), Candy 375 min (6.2 h)**; bot ends TT7 FT6 Tier 6 ~$9.4M/s; paid x4 Thrust: Candy 3.3 h. (Dino moved 108 -> 125 min only because the bot bug below was fixed; still inside 95-150.) Bot fix: 10 stale low eggs waiting at the pending cap blocked every later run - a waiting egg that can't beat the weakest animal of a full pen is now sold. Levers tried: TT L6/L7 prices barely move pacing (Thrust-time bound); L5/L6 gains 48/110 -> 56/130 = Jungle -20 min.
zone_guardian_sim at RecFlight (Good / Average / Poor): Lagoon 100 / 100 / 50, Jungle 100 / 100 / 65, Candy 100 / 100 / 92 (spec numbers unchanged). Bot dodge is now a held 30 deg heading offset (a constant full turn at 600+ studs/s swung bots into the wall). **Open design issue:** Average bot at the PREVIOUS zone's RecFlight still escapes 77-93 % (spec wants <= 10 %): RecSpeed steps are only +12 % (cap 1000) and the guardian needs ~4.5 s to accelerate (Accel 60), so Flight Speed barely gates zones 6-8; Thrust gates them. Raising guardian Accel to 150-300 broke escapability at RecFlight (Good 0 %) - needs a real design pass (owner / lead).
Index: worst late Secret = 11.0 % of the next gate gap (content test asserts Secret < 15 %, whole zone < 25 %). All prices < 9e15.

## 7.21 Rebirth "Warp" (`C.REBIRTH`, 2026-10-16, systems agent U3; Retention plan R10; ASSUMED)
| Key | Value | Note |
|---|---|---|
| GATE_ZONES | Lagoon, Dino | first live zone is the gate (zone 6 when built, else Stomp Valley) |
| NEED_MULT / NEED_GROWTH | 2 / 2 | Thrust need = 2 x gate NeedThrust x 2^r (Dino: 440K, 880K, 1.76M ...) |
| CASH_STEP | 0.5 | Cash income x(1 + 0.5 r): x1.5 at 1 ... x6.5 at 11 |
| THRUST_STEP | 0.25 | Thrust training x(1 + 0.25 r) |
| MAX / COOLDOWN | 25 / 2 s | |

## 7.22 Spin wheel (`C.WHEEL`, 2026-10-16, systems agent U3; DECISIONS 2026-10-16; ASSUMED)
Free spin every 15 min of play (bank 5, new player 1), tick 5 s, spin anim 4 s, paid cap 999. Prizes (weight = %): 5 min Cash 26, 15 min Cash 18, 30 min Cash 10, x2 Thrust 10 min 12, x2 Cash 10 min 12, Mystery Egg (best zone) 12, +2 Spins 8, Star Spin Saucer skin 2 (owned -> 60 min Cash). Consolation (egg queue full) 10 min Cash. Products Spins3 R$19 (+3), Spins9 R$89 (+9), Random = paid random (blocked when restricted).

## 7.23 Guardian emerge + hold-to-fly (`C.EMERGE`, `C.extractPlan`, `C.ESCAPE_FLY`, 2026-10-17, RUN coder; TAE Chase Moments; ASSUMED)
| Key | Value | Meaning |
|---|---|---|
| COUNT_AT | 1.6 s | egg shows + count starts (after beam + crack) |
| COUNT_MIN / MAX | 1.5 / 4.5 s | count-up length, linear in size mult SIZE_LO 0.8 .. SIZE_HI 1.8 (Normal 2.1 s, Huge 4.5 s) |
| COUNT_FROM / COUNT_EASE / COUNT_STEP | 0.5 / 2.2 / 0.1 s | count x0.50 -> size mult, ease-in, label step |
| HOLD | 0.8 s | on the final number |
| SHOT | 3.0 s | fixed guardian shot (no input, no catching) |
| SHAKE / RISE | 0.3 / 0.5 s | ground shake before the burst / burst up out of the crack |
| ADVANCE / ADVANCE_TIME | 50 studs / 1.5 s | it flies toward the UFO in the last 1.5 s of the shot |
| DEPTH | 18 studs | rise starts this far under the ground |
| BACK | Farm 90 studs | chase start behind the egg; other zones StartGap x BACK_FRAC 0.6, min 70 (the crack is ADVANCE further out) |
| GRACE_TURN | 1.0 | x 180/Turn s added to the UfoSim grace clock (Farm +2.6 s, Dino +1.3 s): spawning facing the player without it made lunge zones unfair (Dino Good bot 2 %) |
| FORWARD_DEAD | 0.15 | forward input below this = not held (held = vmax, else brake to 0) |
Extracting total = 1.6 + count + 0.8 + 3.0 = 6.9 s (Small/Normal ~7-7.5 s) .. 9.9 s (Huge). Scratch zone_guardian_sim with the emerge spawn + hold-to-fly (seeds 1016/77/4242): Good 100 / Average 100 every zone; Poor Farm 68-75 %, Forest 2-12 %. FS 0 Straight@250/450 100 %.

## 7.24 Pen walk + guardian close-in turn (2026-10-17, integrator; ASSUMED)
| Key | Value | Meaning |
|---|---|---|
| `C.PET_WALK` HZ / CULL | 20 Hz / 120 studs | shared pen-walk loop rate / camera cull (was inline in UfoPlot) |
| SPEED / TURN | 3.2 studs/s / 4.0 | base walk speed + turn rate (`C.PETS_FIX.WALK` SPEED 4.5 overrides) |
| PAUSE_MIN / MAX / MARGIN | 1.5 / 4.5 s / 2.5 studs | stand-still pause, pen-edge margin |
| STEP_HZ / BOB / ROLL / SWING | 2.6 / 0.22 / 5 deg / 30 deg | gait |
| UfoSim close-in turn | radius 0.8 x CatchRadius | inside its own turn circle (speed / Turn) a guardian may turn tight enough to reach a hovering player (fix: it orbited at ~51 studs forever). Lunges excluded. zone_guardian_sim after: Good / Average 100 % every zone. |
| Instant catch (2026-10-17b, owner items 30/42, lead ruling) | CatchTime dwell removed; swept relative path within CatchRadius = Caught that tick | Retune for it: Desert Telegraph 0.9 / LungeMult 1.4; Frozen Pursuit 290, LungeMult 1.4, Telegraph 0.95; Dino Pursuit 380, LungeMult 1.4, Telegraph 0.95; Lagoon Pursuit 400, LungeMult 1.3, Telegraph 0.95; Jungle Pursuit 450, LungeMult 1.3, Telegraph 1.0; Candy Pursuit 495, LungeMult 1.3, Telegraph 1.0 (Farm/Forest unchanged). zone_guardian_sim after: Good / Average 100 % every zone at RecFlight, every mood >= 98 %, hold-W 100 %; Poor bots 0-25 % (was higher). CatchTime kept in config, unused by the catch. While it may not catch (before EarliestCatch, shield recover) the guardian stalks at 2.5 x CatchRadius behind the player (no fly-through). |

## 7.25 Scatter landing (`C.SCATTER`, `C.RANDOM`, 2026-10-17, CODER config; Randomness Design R1; ASSUMED)
| Key | Value | Meaning |
|---|---|---|
| RANDOM.OFF_FIRST_LAUNCHES | 3 | first 3 launches (+ first egg, tutorial egg) skip scatter, rings, moods, events, lucky zone |
| BACK | 0.12 | land up to 12 % short of the aimed spot (never further, never another zone) |
| LATERAL / ZONE_MARGIN | 30 / 60 studs | side offset (corridor 70) / never closer than this to the zone Start |
| SCAN_SPOTS / SCAN_SECS | 3 / 0.6 s | crack candidates; the one nearest the aimed spot wins |

## 7.26 Egg sizes + mutations (`C.EGGS.Sizes`, `.Mutations`, 2026-10-17; R2 / R3; ASSUMED)
| Size | Weight % | SizeX range | Mult (fallback) |
|---|---|---|---|
| Small / Normal / Large / Huge | 20 / 64 / 12 / 3.2 | 0.8-0.95 / 0.95-1.15 / 1.15-1.6 / 1.6-3 | 0.8 / 1 / 1.35 / 1.8 |
| Giant / Titan / Colossal | 0.65 / 0.13 / 0.02 | 3-10 / 10-30 / 30-100 | 5 / 18 / 58 |
SIZE_PITY 40 (next >= Huge), SHOUT_SIZE Titan, CARRY_SCALE clamp(1 + 0.5 log10 SizeX, 0.8, 2.0). Lune: Giant+ 1 in 131 eggs (VERIFIED `random` suite).
Mutations: Normal 90, Diamond 5 (x1.5), Golden 4.2 (x2), Rainbow 0.8 (x5); event-only Toxic x3, Ruby x4, Cosmic x6 (Weight 0). Luck now multiplies every rarity rarer than the zone's most common one.

## 7.27 Luck + guardian moods (`C.LUCK`, `C.GUARDIAN_MOODS`, 2026-10-17; R4 / R5; ASSUMED)
| Key | Value |
|---|---|
| LUCK DEPTH_MAX / RINGS_MAX / RING_CHANCE / RING_MULT / RING_SIZE | 0.5 (x1.0 -> x1.5 through the zone) / 2 / 0.18 / x1.25 / 15 studs; MAX 100 |
| Moods (Weight, Pursuit / Grace / Telegraph / Cooldown x) | Sleepy 25 (0.94 / 1.25 / 1.15 / 1.15), Grumpy 55 (1), Hyper 20 (1.05 / 0.85 / 0.90 / 0.90); BOUNDS 0.92-1.06 |
| Golden Guardian | 2 %, pity 75 runs, Grumpy numbers, reward luck x3 + Golden-or-better; Hyper off in Farm + before launch 10; 3 colours |

## 7.28 Events / Lucky Zone / Mystery (`C.EVENTS`, `C.LUCKY_ZONE`, `C.MYSTERY`, 2026-10-17; R6-R8; ASSUMED)
Events every 20 min, 6 min long, first after 8 min, no repeat: Meteor 25 (luck x2, Cosmic 1.5 %, Big sizes x2), GoldRush 25 (Golden x4), Toxic 20 (Toxic 3 %), Ruby 15 (Ruby 2 %), Hatch2x 15 (grow x2). Lucky Zone: luck x1.5, Big sizes x1.5, from 2 unlocked zones. Mystery: luck x2, best zone 60 %, floor Uncommon.

## 7.29 Pacing tunings (2026-10-17, CODER config; Metrics and Pacing Report + DECISIONS 2026-10-17)
| Key | Was -> now | Why |
|---|---|---|
| ANIMALS.GLOBAL_INCOME_MULT | 1 -> 0.8 | pays for the randomness income (+sizes / luck / events) - +-10 % gate |
| ZONES Forest / Desert NeedThrust | 500 / 5000 -> 400 / 4800 | Active 5 made Forest +13 % slow; Desert a little earlier (11-16 min goal) |
| ThrustTraining.Costs[1] | 25 -> 15 | onboarding: first upgrade ~60 s (Onboarding Timing audit) |
| ACTIVE | BASE 3 +1 x9 -> BASE 5, PER 2, COSTS 1K / 30K / 600K / 12M / 250M (max 15) | TAE "1/5 Active", "+2 EQUIP" |
| REBIRTH.NEED_GROWTH | 2 -> 1.6 | R25 need 25.8T -> 122B (reachable) |
| Secret odds Farm / Forest / Desert | 0.05 / 0.1 / 0.2 -> 0.5 / 0.5 / 0.4 | Index finishable; Farm Mythic 0.1 = Alien Egg (Zorblet) |
| LANDING_CHOICE | new: pick any unlocked zone inside MaxRange (MIN 2 zones, MARGIN 60) | early zones stay huntable |
| Daily | 7 -> 31 days | TAE; 'missing species' eggs on days 3/10/17/23/29 + 25-min gift |
| EMERGE.FIRST / RUN.DELIVER_IDLE_FIRST | COUNT_AT 0.8, HOLD 0.4 / 1 s | first run only (run coder wires) |
| PET_WALK SPEED / PAUSE_MAX | 3.2 / 4.5 -> 4.5 / 4.0 | = the live PETS_FIX.WALK values |
**Measurements 2026-10-17 (SIM, VERIFIED local Lune, commit e94f5c9, every random roll ON):** economy_sim 21 seeds Forest 5.3 / Desert 17.4 / Frozen 55.1 / Dino 115.2 / Lagoon 174.4 / Jungle 252 / Candy 356 min = -9..+2 % vs before (gate +-10 % PASS). zone_guardian_sim every mood x BACK 0 / 0.12 at RecFlight: Good 100 % all, Average >= 95 % (worst Frozen Hyper 95 %). pacing_sim: goals 11-16 min = 3 (UFO Tier 2 at 10.8-13.9 min), max gap 0-20 min still 197 / 211 / 245 s (target 120 not met); Index 100 % with landing choice Good 28.3 h, Kid 38.5 h (reward eggs not counted); rebirth by 72 h 19 (was 13), R25 need 122B.

## 7.24b Pen walk look-around + sell lock (2026-10-17, pets coder handoff 06d1a9a = UfoPetWalk code defaults; ASSUMED)
| Key | Value | Meaning |
|---|---|---|
| `C.PET_WALK` LOOK_CHANCE / LOOK_MIN / LOOK_MAX | 0.55 / 35 / 150 deg | chance to look around per pause, look angle range |
| LOOK_TURN / LOOK_SWING | 2.2 / 0.35 | look turn rate, head swing |
| MIN_STEP / SPEED_JITTER / LOW_QUALITY | 6 studs / +-15 % / 3 | shortest wander step, per-animal speed spread, graphics level at/below which the walk thins out |
| `C.PET_WALK` MARGIN / STEP_HZ | 2.5 / 2.6 | (restored 2026-10-17: a comment had swallowed them for one commit) |
| `C.PETS_FIX` SELL_LOCK / SELL_CONFIRM_TIME | 0.8 s / 4 s | sell button locked after it appears / "tap again" confirm window |

## 7.30 Run coder handoff (9320cc7, 2026-10-17 = code defaults; ASSUMED)
| Key | Value | Meaning |
|---|---|---|
| `C.GUARDIAN_USE_MESH` | true | zone-1 guardian uses the mesh model when present |
| `C.GUARDIAN_PROC` CULL / LOW_QUALITY / RUN_HZ / LUNGE_DIST | 250 studs / 3 / 1.6 Hz / 30 studs | procedural guardian animation |
| `C.RUN.HOME_STUCK` | 2 s | (run coder) home-stuck timer |
| `C.SCALE_FIX.ZONE_BAR_H` | ~~64~~ ~~72~~ **46** px (owner order 2026-10-24 V111: bar ~1/3 smaller, ~5 % of the screen; width 62 % -> 50 %) | run zone bar height |
| `C.EGGS.CARRY_SCALE` MAX / RUN_MAX | 2.0 -> 3.0 / 3 | model study ruling: big eggs carried bigger |
**2026-10-17 dead-stretch ruling (SIM, VERIFIED pacing_sim):** `C.Gifts` + 8 / 12 / 14 / 17 / 19 / 21 min (small IncomeMin / Thrust boost; 25-min gift = Missing-species egg) -> longest no-goal wait 0-20 min = 120 s Speedrunner / Good / Kid (was 197 / 211 / 245 s); goals 11-16 min 6-7. Flight Speed step 2 ($6,000) already lands ~14.6 min (Good), kept. Gifts need `C.RETENTION_READY = true` to exist in the live game.

## 7.31 Overhaul handoff keys (2026-10-17, CONFIG seat = the code defaults, nothing changes in play; ASSUMED until Studio)
| key | value | read by |
|---|---|---|
| `C.RUN.STREAM_TIMEOUT` | 4 s | UfoRunServer RequestStreamAroundAsync |
| `C.EGGS.CARRY_SCALE.MAX` | 3 (checked, already 3.0) | UfoMath / UfoEggLook / UfoPlotServer |
| `C.Features.Events` | true | plug-in loader (UfoEventServer) |
| `C.SCATTER.GLIDE_U` / `C.GUARDIAN_MOODS.HUE_SHIFT` | 0.35 / 0.08 | UfoRun |
| `C.EVENTS.TINT_MIX` / `SWEEP_SECS` / `PARTS_PER_FRAME` | 0.85 / 1.5 s / 300 | UfoHud map recolour |
| `C.GROUP_ID` | 33045014 (Swoozy Games) | UfoFreeRewardsServer |
| `C.INDEX_MUT` | ORDER Normal..Cosmic; GOALS Normal 25/+25 %, Golden + Diamond 15/+15 %, others 10/+10 %; CASH_MULT = mutation Mult | UfoPlotServer Index by mutation |
| `C.PET_WALK` BUCKET / SMOOTH / YAW_SMOOTH / CATCHUP / LOD_NEAR / LOD_HZ / LOW_HZ | 60 s / 0.35 / 0.28 / 1.6 / 60 studs / 15 Hz / 30 Hz | UfoPetWalk |
| `C.PLOT_NAME` UP / W / H / DIST | 18 / 14 / 15 / 300 studs | UfoPlotServer nameplate |
| `C.THRUST_ITEMS` | 13 engines (Tiny Thruster .. Galaxy Engine) = ThrustTraining.Max + 1 | UfoStands Thrust cards |
| `C.FUSE` BETTER_CHANCE / COOLDOWN | 0.1 / 1 s | UfoFuseServer |
| `C.FREE_REWARD` Species / Spins | ButtercupCalf (zone 1's first Uncommon) / 1 | UfoFreeRewardsServer |
| `C.MAX_PLAYERS` | 5 (Creator Hub value; code does not read it; 6 plots stay built) | Lune check: Plots >= MAX_PLAYERS |
Removed: `C.PETS_FIX.FOLLOW` (follow pet removed by the owner).

## 7.32 Robux offers + stat steps (2026-10-17, CONFIG seat; owner OK on stat steps; ALL PRICES = PROPOSAL, owner confirms before Creator Hub; ids 0)
| product | R$ | contents | why this price |
|---|---|---|---|
| Starter Pack (`Starter`, once, 24 h window) | 49 | Golden Rare Hoppity Hare egg (fixed, shown), 25 min x2 Cash, 5,000 Cash, Starter Trail, 1 wheel spin | research section 5: first-buy tier with room for real "3X value"; under 50 for a child's first buy; Experiment 25/49/99 later |
| Pro Pack (`ProPack`, once) | 99 | Rainbow Epic Honkling egg (fixed), 60 min x2 Cash, 60 min of income (>= 25,000), Lava Disc skin (29 R$ alone), 3 spins | TAE Pro Pack shows R$90; charm 99; ~2x the Starter for clearly more |
| x2 Cash 15 min (`BoostCash15`, side offer X2Cash) | 9 | timed boost, stacks to 120 min | existing cheap micro (5-36 R$ band) |
| x2 Hatch 15 min (`BoostHatch15`, side offer X2Hatch) | 9 | growing eggs tick 2x | same as x2 Cash; replaces TAE's "X2 Speed" (walk speed has no use here) |
| Thrust step band 1-4 (`ThrustStep1..4`) | 18 / 36 / 79 / 149 | +1 Thrust training level (= the Cash button's next step) for levels 0-2 / 3-5 / 6-8 / 9-11 | TAE shows R$18 for an early step; each band's Cash price is ~30x the last band's, so Robux doubles per band and stays a convenience, not a must |
| Speed step band 1-4 (`SpeedStep1..4`) | 18 / 36 / 79 / 149 | +1 Speed (FlightTraining) level for 0-1 / 2-3 / 4-5 / 6-7 | same ladder as Thrust |
Rules: one product per price BAND because Roblox product prices are fixed; `C.stepProduct(upgradeId, level)` picks the button. Steps raise the training level only (never flat Thrust, zone unlocks or escapes; Lune no_pay_to_escape still scans everything except a StatStep row's own Upgrade id). PAID RANDOM: the packs' wheel spins - offer must show the wheel odds; restricted players get `NoRandomReward` (Starter IncomeMin 5, Pro IncomeMin 15) instead of the spins.
Economy: non-payer sims unchanged (VERIFIED economy_sim / pacing_sim / zone_guardian_sim identical numbers 2026-10-17). Payer effect ASSUMED small: a step only skips its Cash price, training time still gates Thrust; the all-in payer case stays the existing "paid x4 Thrust" row (Dino 56.9 min, Candy 3.3 h).
Analytics SKUs: +11 product keys -> ~96 of the 100 item-SKU cap (Analytics Plan) - close; merge Gift* SKUs if it goes over.

## 7.33 R4 config seat (2026-10-17; R4 Systems / Run / Pets audits + DECISIONS 2026-10-17)
| key | old -> new | why / evidence |
|---|---|---|
| `C.RETENTION_READY` (+ `Features.Shop`, `.Wheel` follow it) | false -> **true** | DECISIONS 2026-10-17 (397/397 integration). `C.SHOP_GACHA = false`: UfoShopServer refuses the template Roll / StoreBuy acts |
| `C.REBIRTH.GATE_ZONES` / `NEED_GROWTH` | {"Lagoon","Dino"} / 1.6 -> **{"Forest"} / 2.0** | TAE 1k -> 2k -> 4k. pacing_sim (VERIFIED 2026-10-17): first rebirth Good 0.13 h (~8 min) / Kid 0.15 h; Good seed 1 Candy 5.53 h; R25 at 57 h; need R1 800, R5 12.8K, R25 13.4B |
| `C.Daily` days 1-3 | 5 min cash / x2 Thrust / missing-species egg -> **Mystery egg (Uncommon+) / Best-zone Diamond egg / Best-zone Golden egg**; day 5 Golden egg -> x2 Thrust 15 min | TAE Day 1 Mystery Egg, Day 2 Diamond pet. A missed day RESUMES (UfoRewardsServer, Daily V2 migration) |
| `C.LEADERSTATS` | Coins -> **Money / Rebirths / Thrust** (Money + Thrust short text "$5.5M") | TAE player list OVH_03/10/12 |
| `C.Leaderboards` + | **Rebirths**, **TimePlayed** (minutes, board shows hours, `Div 60`) | TAE stone boards OVH_23. World boards needed: `Workspace.World.Leaderboards.Rebirths` and `.TimePlayed` |
| `C.RUN.BOARDING` | 1.2 -> **0.8** (`BOARDING_FIRST` 1.2 for the first `BOARDING_FIRST_N` 3 launches) | R4 Run row 8 |
| `C.TIMING.STANDARD.StartDelay` | 0.25 -> **0.10** (ASSIST keeps 0.25 = the first 3 launches) | R4 Run row 8 |
| `C.FLIGHT.START_BOOST` | new **{MULT 1.6, SECS 1.0}** | R4 Run row 11: first second of holding W accelerates x1.6 (C.escapeFly; 0 -> 90 VERIFIED faster in config_g) |
| Farm `Pursuit` | 63 -> **78** | R4 Run row 12; zone_guardian_sim hold-W bot (C.escapeFly, 0.3 s reaction) at FS 0 = 100 % in every mood + scatter (VERIFIED) |
| `C.Rarities` Epic / Legendary | (170,90,255) / (255,190,40) -> **(225,64,251) magenta / (255,138,30) orange** | TAE colours (R4 Pets row 13) |
| `C.EGGS.PEN_SCALE` + `C.penScale` | new: 1 + 1.2 log10(SizeX), 0.8..3, capped so BASE_STUDS[rarity] x scale <= **24 studs** | R4 Pets rows 1-2: Huge 1.31, Giant 1.84, Colossal 3 (Common); a Colossal Secret 24 studs (was ~57). Pen animals only (UfoPlotServer P.penScale); carried / growing eggs keep CARRY_SCALE |
| `ThrustTraining` | Max 12 -> **14**; Gains {1, **1.4**, 2, **3.2**, 5, 10, ...}; Costs {15, **90**, **500**, 2000, 60000, ...} | R4 Systems row 26: 2nd Thrust buy at **1.7 min** Good / 2.2 Kid (was 6.4 min). economy_sim gate holds (Forest -9 %, Lagoon -10 % vs before; Forest 4.7 min). Two new `C.THRUST_ITEMS` (Puff Jet, Spark Engine); ThrustStep bands -> 0-3 / 4-7 / 8-10 / 11-13 |
| `ThrustMult5..8` (x6-x16) | **removed** (cap x4) | R4 Systems row 13 (all Id 0, never sold) |
| `C.TRAINER_SIGN` | 8 x 5 at 9 -> **4.8 x 3 at 7** | lead dev: TAE pen-sign size (OVH_14/15/18), 60 % |
| sims | pacing_sim Index bonus = `C.INDEX_MUT` goals (dead `PLOT_FIX.INDEX_MILESTONES` no longer read) | R4 Systems row 24 |

## 7.34 Brightness pass (`C.BRIGHT`, 2026-10-18; owner item 56 + TAE R6 #9; ASSUMED until a Studio look)
Colour caps only (UfoWorldBuilder `H.tame`, HSV value; hue + saturation kept; owner Studs / baked checker untouched). Never Lighting / Sky.
| Key | Value | Why |
|---|---|---|
| `SURFACE_MAX_V` / `PALE_MAX_V` | **0.88 / 0.84** (pale = saturation < `PALE_SAT` 0.2) | sand F8DA8E 0.97, gold/yellow 1.0, white/cream/deck/silver glare under the owner's Bloom |
| `NEON_MAX_V` / `NEON_PALE_MAX_V` | **0.82 / 0.74** | Neon glow (safe line FFFDF0, screens, beams, lamps) |
| `SIGN_TEXT_MAX_V` | **0.94** | white SurfaceGui map text |
| `PARTICLE_EMISSION` | 1 -> **0.6** | UfoAlive sparkles / motes / auras |
| `UI_TITLE` | Light 0.12 -> **0.14**, Dark 0.16 -> **0.22** (Shop 0.2 -> **0.26**), StudT 0.5 -> **0.4** | TAE R6 #9: title studs read at phone size, still subtle |

## 7.35 HUD fit pass (`C.HUD_FIT`, 2026-10-18; owner items 54 / 55 + TAE R6 section 2; ASSUMED until a Studio look)
| Key | Value | Why |
|---|---|---|
| `SIDE_TILE` | 114 -> **132** design px (+16 %) | owner 55 "side icons a bit bigger"; phone 0.5 HUD scale = 66 px taps (>= 44), left grid still auto-shrinks to fit |
| `TITLE_BAND` / `TITLE_BAND_WIDE` | **0.60** (short < `TITLE_SHORT_Y` 500 or narrow < `TITLE_NARROW_X` 900) / **0.92** | TAE R6 s2: hatch title covered Index / X2 offer / egg tile on phones; band also shrinks around the real side tiles |
| `TITLE_END_Y` / `TITLE_MIN_PX` | **0.3** of screen height / **24** px | short screens: title ends above the tile band; rarity line stays >= 14 px |
| `SIDE_MARGIN` / `BAND_MIN` | **8** design px / **0.3** of screen | room for corner badges; never a sliver |
| `EGG_ICON_INNER` | **0.86** | owner 54: Growing Eggs icon = the egg render inside a black silhouette (outline ~7 % per side) |
| `PANEL_OFFER_GAP` | **8** design px | Playtest R5 bug 1: Pets / Growing Eggs panel starts under the Offers box when they share columns (was 42 px into the X2 offer at 1080p) |

## 7.37 Playtest R5 index claim + carried egg (`C.INDEX_CLAIM`, `C.CARRY_FIX`, 2026-10-18; bugs 2 + 4; ASSUMED until a Studio look)
| growing-egg cap = the current pen step slot count, `C.UPGRADES.PenCapacity.Slots` | **6 / 9 / 12 / 14** (start to max) | owner ruling 2026-10-18: placing depends on this cap and free floor only, never on pets (pets checked at hatch) | ASSUMED until a Studio place test |
| Key | Value | Why |
|---|---|---|
| `F.cooldown.ClaimIndex` | 0.3 -> **0** (Act gate) | bug 2: a CLAIM tap on a second card within 0.3 s was dropped |
| `INDEX_CLAIM.KEY_COOLDOWN` | **0.3** s per (mutation, species) card; CLAIM ALL / a tab = own key | anti-spam per card; double pay impossible (flag set before paying) |
| `CARRY_FIX.SCALE` | **0.6** x the old carried size | bug 4: egg overhead taller than the torso, hid the UFO dome |
| `CARRY_FIX.MAX_CHAR_H` / `CHAR_H_DEFAULT` | **0.75** of character height / **5** studs | hard cap on the carried egg's height (big eggs still read bigger up to the cap) |
| `CARRY_FIX.ARMS_DEG` | **160** deg | (2026-10-19 egg flow, owner) shoulder swing that holds both arms up over the egg on the head; UfoRunCarry R.armsUp; ASSUMED until a Studio look |
| `EGG_VIS.SCALE` | **1.22** | (2026-10-19 owner) eggs ~20-25 % bigger visually: carried (head cap too), ghost, placed / growing, hatch copy; hitboxes and placement spacing unchanged | ASSUMED until a Studio look |

## 7.36 Free egg placing (`C.PLACE`, 2026-10-18; owner item 53; ASSUMED until a Studio look)
- (2026-10-18 coder seat) `ANIMAL_CLEAR = 8`: a fused / legacy animal on a Pens slot marker moves to a free spot when a placed egg (or placed animal spot) is closer than 8 studs; animals hatched outside the open pen cells stay where they hatched (UfoPetWalk ghost). ASSUMED until a Studio look.
| key | value | why |
|---|---|---|
| `COOLDOWN` | **0.6** s | per-player PlaceEgg rate limit (server) + client send gate |
| `EGG_R` / `SPACING` / `EDGE` | **2** / **5** / **1** studs | egg footprint; min centre distance between growing eggs; inset from the plot floor edge |
| `REACH` / `BUTTON_RANGE` | **150** / **90** studs | player -> spot (max pen diagonal ~160); PLACE EGG button from my plot centre |
| `MAX_LOCAL` / `GRID` | **200** / **0.5** studs | bad-arg bound; ghost + server snap |
| `TOUCH_AHEAD` / `GHOST_T` | **8** studs / **0.45** | phone ghost start in front of the player; ghost transparency |
| `OK_COLOR` / `BAD_COLOR` | (80,230,110) / (240,70,70) | ghost green / red |
| `BLOCKERS` / `KEEP_CLEAR` | stands (trainers, pen sign + post, equip pad, hatch spot, unlock boards) / `Pens` slot spots, `DoorMarker`, `Spawn` | coordinator rule: not inside pens, stands or paths |
| `UPGRADES.PenCapacity.BaseSlots` / `MaxSlots` | 4 / 12 -> **6 / 14** (+1 per level, Max 8, costs unchanged) | owner 2026-10-18 (DECISIONS): higher growing-egg cap, ~11-14 % faster pacing OK. economy_sim at 6/14: Forest 4.9, Desert 15.7, Frozen 55.7, Dino 115.6, Lagoon 174.9, Jungle 257.6, Candy 361.0 min (vs 4/12: -0 / -7 / +2 / +1 / -0 / +5 / +5 %); gate BEFORE re-baselined to these (Randomness Design "Gate re-baseline"). Slots past the 15 map markers / markers in locked cells get a server free spot (`P.autoSpot`, saved as Pos) - no new markers needed |

## 7.37 Guardian under-speed retune (systems review 2026-10-18, VERIFIED in Lune zone_guardian_sim)
Gate: an Average bot at the PREVIOUS zone's RecFlight escapes <= 50 % (zones 2-8), at-speed Good 100 % / Average >= 95 % (all moods), instant catch kept.
Before: under Lagoon 97 %, Jungle 100 %, Candy 100 %.
Changes (UfoConfig.luau C.GUARDIANS / C.ZONES):
- Lagoon Pursuit 400 -> 425
- Jungle Pursuit 450 -> 475
- Candy Pursuit 495 -> 530, LungeMult 1.3 -> 1.05, RecSpeed 680 -> 720 (flight curve anchor at RecFlight 13000)
After (zone_guardian_sim): Dino under 10 %, Lagoon 13 %, Jungle 37 %, Candy 33 %. At-speed G100 / A100 / P7 (Lagoon), P7 (Jungle), P22 (Candy, inside the 0-25 % late-zone band). Every mood S/G/H 100/100 (Dino H 100/98 unchanged). Hold-W unchanged.
Levers tested and rejected: Candy CatchRadius 13 -> 17 (under unchanged 100 %), StartGap 160 -> 80 (unchanged), LungeTime 1.6 + Cooldown 3.5 (under unchanged), Jungle RecSpeed 610 -> 540 (Jungle Average at RecFlight 40 %, fails). Candy Pursuit 530 with LungeMult 1.3 failed Good Hyper (0 %); LungeMult 1.0 failed the content invariant (lunge > 1), so 1.05 is the chosen value.
Economy: economy_sim first-egg medians unchanged (Candy 361 -> 361 min). pacing_sim Candy Good 3.9 h / Kid 7.0 h unchanged.

## 7.38 Save safety (`C.SAVE`, 2026-10-18, save seat; Code Review Full 2026-10-18 M4 / L15 / L16)
| Key | Value | Why |
|---|---|---|
| `LIMIT` | **4,194,304** chars | Roblox DataStore value limit (4 MB of JSON, create.roblox.com DataStore limits; VERIFIED in docs, not measured) |
| `WARN` | **0.6** x LIMIT (~2.5 M chars) | near the limit: the player is warned (toast, `SaveFull` attribute) and Auto Hatch pauses; the save is still written |
| `REFUSE` | **0.95** x LIMIT (~4.0 M chars) | over this the write is skipped (it would fail anyway): the last good save stays, server warn + player toast every time, never silent |
| `WARN_EVERY` | **120** s | min gap between two "save almost full" toasts |
| `CLOSE_WAIT` / `CLOSE_WAIT_STUDIO` | **25** / **5** s | BindToClose waits at most this long for the release saves (Roblox gives 30 s) |
| `SCHEMA_V` | **1** | core profile shape (`d.V`). Older saves migrate up through `F.MIGRATE[v]` on load; a NEWER `d.V` is never claimed or written (player told to join another server) |
| `PLOT_SCHEMA` | **3** | `d.SchemaVersion` written by UfoPlotServer F.fill; same newer-gate. Lune `save` suite keeps it equal to the plug-in's number |
Measured (Lune `save` suite): a full 200-animal profile encodes far below WARN (number printed in the suite line).

## 7.39 Event tint level (`C.EVENTS.TINT_MIX` / `TINT_MIX_BY`, 2026-10-18, TAE R10 item 7 = R5 Whole Game row 40)
| Key | Value | Why |
|---|---|---|
| `TINT_MIX` | **0.6** (was 0.45; the 0.85 in 7.31 above is stale) | R5 row 40: ground tint 55-65 % of the event colour, so the event reads on the map; the value cap below keeps it from going neon |
| `TINT_MIX_BY.Toxic` | **0.55** (was 0.3) | inside the 55-65 % band; the lime neon of R5 is held by `TINT_MAX_V` 0.74 (unchanged) |
| band check | 0.55 <= mix <= 0.65 | Lune run_tests asserts TINT_MIX and every TINT_MIX_BY value are inside the band |

## 7.40 Event tokens (`C.EVENTS.TOKENS`, 2026-10-18, TAE R10 item 9 = R5 Whole Game row 42; ASSUMED until playtest, no Robux)
| Key | Value | Why |
|---|---|---|
| `RUN_OK` | **2** tokens | an egg secured (run reaches the Safe Gate) while an event is live |
| `CAUGHT` | **1** token | caught by the guardian while an event is live (every real try counts; Timeout / Invalid / Aborted give 0) |
| `NEED` | **10** tokens | price of one event egg; ~3-5 runs fit in one 6 min event, so about one egg per 1-2 events |
| `CAP` | **30** tokens | most a profile can hold (3 eggs); kept between events, spent only while an event is live |
| `EGG` | Mystery egg, `MinRarity` **Rare** | the bonus egg: better rarity floor than a normal Mystery egg (Uncommon) |
| `EGG_BY` | Meteor Cosmic, GoldRush Golden, Toxic Toxic, Ruby Ruby, Hatch2x `MinRarity` **Epic** (no mutation) | the event-themed mutation of the live event |
Economy: economy_sim does not model events (no event slots in the bot), so its first-egg medians do not move; the token egg is an extra on top. Owner to judge in play.

## 2026-10-18 SHOP FINISH - contextual Robux buys (contextual-buys seat)
Prices = live Robux price (U.price via GetProductInfoAsync, C.Products Price only until it loads); id 0 = no button. All buys go through U.buy (blocked during a run: "Finish your flight first!").
| Buy | Where (TAE) | Tier picked by | Button (design px) |
|---|---|---|---|
| SkipHatch1-5 | Growing Eggs page, each growing row: rainbow "Hatch R$N" (TAEUI_22 skip button) | cheapest tier with MaxLeft >= time left: <= 1 m T1, <= 5 m T2, <= 15 m T3, <= 30 m T4, <= 1 h T5; > 1 h = no button; redraws when a cheaper tier applies | 190 x 56, row right edge -6; Act HatchWant(eggId) first so that exact egg is skipped |
| SkipPen1-8 | pen-gate "Upgrade Pen" sign, right half beside the green cash price | Level = PenCapacity + 1 (only below max) | each half (0.5, -14) x 66 of the 238 x 150 sign (34 px/stud) |
| SkipActive1-5 | Pets page, top row "+2 Active slots now!" under the "+2 EQUIP [$X]" header | Slot = index of ActiveCost in C.ACTIVE.COSTS (= bought + 1) | 160 x 56 |
| ThrustMult1-4 (x1.5 / x2 / x3 / x4) | Thrust stand window, first card "Super Thrust" (rainbow R$) before the cash engine cards | Tier = ThrustMultTier + 1; all owned = "MAX" chip | 190 x 62 (same as the engine buttons) |
| Skip Rebirth | Rebirth window only (unchanged) | - | - |
Tap targets: touch screens get the U.tapConnect pad to >= 60 px (phones) / 46 px (tablets) real; all four sit inside the side panel / windows / world sign (never under the top bar or in the thumbstick zone).

## 2026-10-18 SHOP FINISH - shop server (gifts, receipts, VIP looks; shop server seat)
| Key | Value | Why |
|---|---|---|
| C.RECEIPT_KEEP | 200 PurchaseIds per profile (was 50) | grant-once memory; ~80 B each (dict + list) = ~16 KB max, 0.4 % of the 4 MB key |
| C.GIFT_PENDING_S | 60 s | one open gift per gifter; a lost prompt-finished signal never blocks longer |
| d.GiftCredits cap | 999 per pass | gift-race credit (target already owned it, buyer too); 1 credit = 1 free gift of that pass |
| C.VIP_LOOK.Color / Stroke | RGB 255,210,60 / 90,50,0 | gold = C.TRAILS.VipTrail |
| C.VIP_LOOK.TagOffset / TagW x TagH / TagMaxDist | 3.2 studs over the head / 7 x 1.3 studs / 120 studs | name tag reads at pen distance, culled past the pet cull |
| C.VIP_LOOK.TrailLife / TrailWidth / TrailHz | 0.7 s / 55 % of the UFO width / 4 Hz scan | visible ribbon, cheap scan |
| C.VIP_LOOK.ResyncS | 5 s | server re-checks VIP attrs (join pass re-sync is async) |
Gift products (all 7, live since 31bd592): Coins2x 149, VIP 249, Luck2x 199, FastHatch 199, AutoHatch 99, BiggerPen 99, ActivePlus2 149 R$ (fallback prices; live price from Roblox).

## 2026-10-18 SHOP FINISH (UI) - shop window, cards, ribbons (shop UI seat; UfoShop.luau; ASSUMED until a Studio look)
| Item | Value | Why |
|---|---|---|
| Shop window (design) | **700 x 465** (was 720 x 780) x the shared window scale (vp.Y/1080 x 1.35) = 945 x 628 px at 1080p = **49 % W x 58 % H** at 16:9 | TAEUI_23 (415/854 x 277/480). Shop only (`U.WINW.Shop` / `U.WINH.Shop` set in UfoShop); other windows keep their rule |
| Layout | ONE vertical scroll, sections Exclusives (Server Luck, UFO skins) / Gamepasses / Booster Packs (Starter, Pro, Daily Deal, then boosts + spins) / Cash; empty section left out | TAE one scroll with headers |
| Narrow break | card width < **560** design px (portrait phones) -> rows stack (button under the text); Booster Packs rewards go under the button when the reward area < 2 x 120 + 8 | audit 2e |
| Pack reward grid | cells **100** tall, gap **8**, 2 columns (narrow: up to 3 under the button); grid height = its rows (no inner scroll); card height = max(234, 14 + grid + 14) (+96 with spin odds) | audit 2b (no empty band) |
| Pass card | 196 tall (narrow 230), +94 with luck odds; picture 170 (narrow 120) | - |
| Wide booster card (x2 Luck, spins) | odds row at y **142** (narrow 190), card = odds y + 98 | - |
| Cash cards | 2 x 2 grid cells **280** tall, gap **16**, top pad **20**; MEGA card = right **36 %** column (grid 64 %), full 2-row height (576) | TAEUI_27 |
| Cash cell stack | ribbon centred ON the top edge (y -17..17, 86 % wide, 34 tall, flat) > title y **22** > picture y 58 (84 px) > "+$X" y **144** > minutes y 184 > button bottom (60 tall, y 210) | ribbon never covers the title, art never covers "+$X" |
| MEGA stack | title y 22 > picture y 90 (200, square, 90 % wide max) > "+$X" y 320 (48) > minutes y 384 > "Most Cash per Robux!" (when best) > button | - |
| Wide-card ribbons | tilted 6 deg on the top-right corner (pos 1,+8 / -8), 170+ wide, 42 tall; titles sit left, clear of it | unchanged |
| `C.Products.Cash5` (MEGA Cash) | Id **0** (hidden), fallback Price 399, IncomeMin **720**, Floor 18000, Mega = true | owner creates the product; cheaper per minute than Cash4 |

## 7.41 TAE tsunami chase (`C.GUARDIANS`, `C.EMERGE`, 2026-10-18, tsunami-chase seat; owner order "act exactly like the Throw an Egg tsunami"; DECISIONS 2026-10-18 "(Claude, TAE tsunami)")
Rule: Flight Speed alone decides. Fresh bot (the Speed a player has before that zone's Speed buy) is caught, upgraded bot (the zone's RecFlight) escapes. The guardian waits `Grace` s at rest after the hand-back, then accelerates like the UFO (`Accel` = `C.FLIGHT.ACCELERATION`) up to `Pursuit` and holds it; no lunges.
| Key | Old | New | Why |
|---|---|---|---|
| `C.GUARDIAN_LUNGE` (new) | (lunges on, zones 2-8) | **false** | TAE tsunami never lunges; lunge numbers kept per zone for a re-enable |
| GUARD_BASE `GraceSpeed` | 0.5 | **0** | starts from rest (the shot's advance ends at rest), no speed pop |
| GUARD_BASE `Accel` | 60 | **= C.FLIGHT.ACCELERATION (120)** | same pick-up as the UFO: the gap only changes once one side tops out (60 = 4-8 s to top speed, nobody was ever caught) |
| GUARD_BASE `EarliestCatch` | 4 | **1** | Farm's first site is a ~2.5 s chase; 4 s made FS 0 uncatchable |
| `Grace` (all zones) | 2.5 / 2.0 / 1.8 / 1.6 / 1.4 / 1.3 / 1.3 / 1.2 | **Farm 0.2, others 0.45** | pause before it moves = the RUN! read + reaction (0.15-0.45 s) |
| `C.EMERGE.GRACE_TURN` | 1.0 | **0** | it already faces the UFO; no turn-round grace without lunges |
| `C.EMERGE.BACK.Farm` | 90 | **30** | Farm chases are short (250-850 studs): a closer start so FS 0 is caught from the first site |
| `Pursuit` Farm | 78 | **135** | FS 0 (90) caught, Speed L1 / RecFlight 10 (144) escapes |
| `Pursuit` Forest / Desert / Frozen | 122 / 214 / 290 | unchanged | already inside their fresh / upgraded window |
| `Pursuit` Dino | 380 | **410** | FS 110 (345) caught, FS 200 (466) escapes |
| `Pursuit` Lagoon | 425 | **520** | FS 200 (466) caught, FS 800 (540) escapes |
| `Pursuit` Jungle | 475 | **605** | FS 800 (540) caught, FS 3,200 (640) escapes |
| `Pursuit` Candy | 530 | **715** | FS 3,200 (640) caught, FS 13,000 (760) escapes |
| `ZONES.Farm.RecFlight` | 0 | **10** | Farm now needs Speed L1 ($250, +12 FS) |
| `ZONES.Jungle.RecSpeed` / `Candy.RecSpeed` | 610 / 720 | **640 / 760** | a 1.13x step left no Pursuit that both catches the fresh and lets the upgraded go; 1.18-1.19x does |
| `C.GUARDIAN_MOODS` Pursuit Sleepy / Hyper | 0.94 / 1.05 | **1.00 / 1.00** | speed decides (TAE); moods keep their tag, colour and Grace x1.25 / x0.85 |
| `CatchRadius` | 14 / 15 / 14 / 14 / 13 / 13 / 13 / 13 | unchanged | instant swept catch (09377d0) kept |
| `C.EMERGE.SHOT` / `SHAKE` / `RISE` / `ADVANCE_TIME` | 3.0 / 0.3 / 0.5 / 1.5 s | **1.8 / 0.2 / 0.4 / 0.8 s** | owner: 1.5-2 s pop-up cutscene (shake, burst + roar, closes in), then RUN! and control |
| `C.EMERGE.RUN_POP` (new) | - | **0.9 s** | the RUN! banner at the hand-back on every escape (the help pill carries it for the first 10) |
Fresh / upgraded Flight Speed per zone (fresh = the highest lower RecFlight before it, Farm / Forest 0): Farm 0 / 10, Forest 0 / 10, Desert 10 / 50, Frozen 50 / 110, Dino 110 / 200, Lagoon 200 / 800, Jungle 800 / 3,200, Candy 3,200 / 13,000.

## 7.42 Guardian spawn + catch rules (`C.GUARDIANS`, `C.EMERGE`, UfoSim.guardianStep, 2026-10-19; DECISIONS "(Claude, TAE tsunami) 2026-10-19 spawn/catch rules"; VERIFIED in Lune, UNVERIFIED in Studio)
Rule: the monster appears clearly behind the UFO, never overlapping it; after the cutscene + `Grace` it charges, and the tick its mouth OR its model bounding box touches the UFO it catches (swept, no teleport, per-step move <= speed x dt). No hold ring, no `EarliestCatch`. The tutorial run keeps its endless shield (applyShield unchanged; the ShieldRecover window is the only no-catch time).
| Key | Old | New | Why |
|---|---|---|---|
| GUARD_BASE `EarliestCatch` | 1 | **removed** | owner: no delay, catch the tick it reaches you |
| UfoSim hold ring (`mayCatch` stalk) | held just outside CatchRadius until EarliestCatch | **removed** (ring kept only inside ShieldRecover after a tutorial shield hit) | it parked the body over the UFO without catching |
| GUARD_BASE `UfoRadius` (new) | - | **8.5** | half of UFO_Tier1's 17-stud width (CONTRACT, built 17x7x17) |
| `CatchRadius` (all zones; Lagoon 11 since R2-D1 2026-10-23: fresh FS 200 caught 94 % -> 98 %, gate 95 %) | 14 / 15 / 14 / 14 / 13 / 13 / 13 / 13 | **10** | mouth sphere = UfoRadius 8.5 + 1.5 mouth pad; the body is the Box below |
| `Box` (new, per zone, mesh extents W x H x L, MouthY) | - | Farm 22.8 x 31.1 x 30.3, 18.6 (ASSUMED); Forest 29.7 x 19 x 14.2, 8.51; Desert 48.5 x 20 x 29.8, 13.69; Frozen 35.4 x 21 x 17.4, 10.49; Dino 45.7 x 22 x 33.4, 13.77; Lagoon 36.8 x 23 x 21.7, 19.65; Jungle 55.7 x 24.5 x 36.3, 11.44; Candy 44.6 x 26 x 15.0, 13.2 | the real Guardian_*_Mesh sizes (CONTRACT); box = mouth front, L back, full span; catch when it touches the UFO sphere |
| `C.EMERGE.BACK.Farm` | 30 | **46** | min = Box.L / 2 + CatchRadius + SPAWN_MARGIN = 15.2 + 10 + 20 = 45.2 |
| `C.EMERGE.SPAWN_MARGIN` (new) + `C.spawnMinBack` | - | **20 studs** | C.emergeOf never starts closer than the min (other zones already 96-120: min 37-48) |
| `Pursuit`, `Grace`, RecFlight | 7.41 | unchanged | sims still hit the targets with the new spawn / catch |
Per-zone targets (zone_guardian_sim, 3 seeds x every site x scatter x mood; guardian_sim Farm 8 seeds): fresh bot caught >= 95 % (every mood >= 90 %), upgraded bot escapes >= 95 %. Result 2026-10-19: every zone fresh caught 100 %, upgraded escapes 100 %; Farm FS 0 (v90) caught 100 %, Speed L1 (FS 12, v150) and L2 (FS 41, v224) escape 100 %. Spawn back: Farm 46, Forest 120, Desert 114, Frozen 108, Dino 102, Lagoon 99, Jungle 96, Candy 96 (+ SpawnUp 25). Report only: a late Farm upgraded bot (react 0.45-0.8 s) escapes 50 %.
- AutoPlace 2026-10-19: C.PLACE.AUTO_EVERY = 2 s (Auto Place tick, UfoPlotServer P.autoPlace). Selftest VERIFIED 2026-10-19 (Studio).

## 7.43 Zone 9 Zorb Moon (`C.ZONES` / `C.GUARDIANS` / `C.EGGS` / `C.ANIMALS` / `C.INDEX` / `C.PET_LOOK`, 2026-10-19, config-designer seat; ZONE9_BRIEF phase a; DECISIONS "(Claude, TAE fit) 2026-10-19 zone 9")
| Key | Was | Now | Why |
|---|---|---|---|
| Zone 9 row `ZorbMoon` "Zorb Moon" (alien emoji), after Candy | - | Length **2000** (Start 10750, End 12750), SiteSpacing 500 | +250 over Candy (lengths grow by sections) |
| `NeedThrust` ZorbMoon | - | **33,000,000** | x3.5 Candy (9.4M), the gate curve |
| `RecFlight` / `RecSpeed` ZorbMoon | - | **52,000 / 880** | RecFlight x4 Candy; RecSpeed +120 (Jungle -> Candy step); under FLIGHT.MAX_SPEED 1000 |
| `C.ZONE_LENGTHS.ZorbMoon`, `C.SLICE.StripBuiltTo`, `C.LAYOUT STRIP_END` | 10750 | **12750** | world-builder builds the strip to it (phase c) |
| `C.GUARDIANS.ZorbMoon` Zorblax | - | Pursuit **850**, Turn 160, StartGap 160, Grace 0.45, Shield 0, Box = alien mesh (22.8 x 31.1 x 30.3, MouthY 18.6), Mesh Guardian_Alien_Mesh, Span 22.8; lunge data SlimeDash 1.05 / Telegraph 1.0 (off, C.GUARDIAN_LUNGE false) | between fresh v760 (Candy RecFlight, caught) and v880 (escapes); 830 caught only 94 % |
| `C.GUARDIANS.Farm` | Zorblax | **Cluckzilla** (rooster), same Pursuit 135 / Accel 200 / Grace 0.2 / Shield 1 / StartGap 220; Box kept (Zorblax's) until the rooster mesh is measured | owner order; model falls back to Zorblax until built |
| `C.EGGS.Odds.ZorbMoon` | - | Rare 0, **Epic 50, Legendary 32, Mythic 13.5, Secret 4.5** | floor = Epic (Candy's floor Rare 17.5); avg RARITY_BASE 301 vs Candy 233 |
| `C.EGGS.Look.ZorbMoon` | - | Base 6A55A0, teal craters 3FA89A, dots B9F2E6, crystal cap 5FD8C4, Glow "Cosmic" | alien egg (data for UfoModelBuilder) |
| `C.ANIMALS.ZONE_MULT.ZorbMoon` | - | **25,000** | x2.9 Candy; with the Epic floor ~x3.8 per egg. 45,000 (full x6 curve) pulled the rebirth chain end from 16 h to 6 h (pacing_sim), 25,000 -> ~8 h |
| `C.INDEX.THRUST_ZONE` | Candy 1700 | **Candy 1350, ZorbMoon 4700** | Candy's 11-species Index Thrust must stay < 25 % of the Candy -> Zorb Moon gap (23.6M): 7.19M -> 5.71M; ZorbMoon x3.5 |
| `C.PET_LOOK.KG_ZONE.ZorbMoon` | - | **16** | continues 9.5 -> 12.5 -> 16 |
| Species | - | 10 alien species (4 Epic, 3 Legendary, 2 Mythic, 1 Secret) | ZONE9_BRIEF 8-12 |
Sims 2026-10-19 (VERIFIED, local/check.ps1 CHECK PASS): economy_sim first-egg medians unchanged for zones 1-8, ZorbMoon 435 min (332-515; target 7.5 h +-30 %, new assert); zone_guardian_sim ZorbMoon P850 FS13000 caught 100 % / FS52000 escapes 100 %; guardian_sim adds a ZorbMoon row (caught 100 % / escapes 100 %). pacing_sim zones 1-8 identical; Good Index 100 % 44.4 h (was 39.6 h, 10 more species), Kid 59 h (was 58 h); rebirth R24 Good 7.8 h (was 16.2 h).

## 7.41 Helper idle loop (2026-10-19, ASSUMED until playtest; source UfoHelperConfig.luau)
- BASE_INTERVAL_S 600; FACTORS {1, 0.85, 0.7, 0.6}; COSTS {1500, 6000, 20000} Cash; MIN_INTERVAL_S 300; FLIGHT_S 20; RETRY_S 30; TICK_S 1; OFFLINE_MAX_TRIPS 6; FASTER_MULT 0.5 (pass placeholder Id 0).

## 7.42 Egg size + count-up (2026-10-19 EGGSIZE, TAE size study; VERIFIED = Lune check.ps1 PASS; feel = UNVERIFIED until owner plays)
- C.EMERGE: COUNT_MIN 1.5 -> 0.5, COUNT_MAX 4.5 -> 1.2, COUNT_AT 1.6 -> 0.6, HOLD 0.8 -> 1.5, BIG_MULT 5 (gold final, 1.5x pop, gold ring, sparkle burst).
- C.EMERGE.FIRST (run 1): COUNT_MIN 1.0 (new floor), COUNT_MAX 1.2 (was 2.1), COUNT_AT 0.8, HOLD 0.4 kept. First-run x1.00 plan 4.0 s (was 5.1).
- (2026-10-20, Claude, TAE first, audit Polish row 5) C.EMERGE COUNT_TOP 3.0 / SIZE_TOP 38: above SIZE_HI 1.8 the count grows with ln(mult): x2.5 1.39 s, x5 1.80 s, x7 2.00 s (TAE GX 7x = 2.0 s), x17 2.52 s, x38+ 3.0 s cap. Below x1.8 unchanged (0.5-1.2 s); HOLD 1.5; first run still clamped 1.0-1.2 s.
- C.EGGS.Sizes: Small 0.50-0.95 (was 0.80-0.95); Normal weight 64 -> 61.6; NEW Mega 5-12, weight 2.4, Big, label MEGA (sits between Giant and Titan). Sum 100.
  >=3x = Giant 0.65 + Mega 2.4 + Titan 0.13 + Colossal 0.02 = 3.2 % (ASSUMED vs TAE 3-5 %; owner approved 2.4).
- C.EGGS.INCOME_SIZE_EXP 0.78: income uses sizeMult ^ 0.78 (income only; the label and model keep the real SizeX). Chosen by economy_sim sweep (0.5 -> Frozen +16 %, 1.0 -> Candy -12 %).
- economy_sim BEFORE re-baselined Desert 15.7 -> 14.0 (owner ruling Option A, the new roll shape). Result: Desert -10.8 % vs 14.0 at all exponents (noise-level), Frozen +9 %, others within 6 %.
- Model scale unchanged: UfoEggLook.visualScale = carryScale(sizeMult) capped at RUN_MAX 3 (already grows with the multiplier).

## 7.44 PENRECT pen steps (2026-10-19, owner: no gaps; VERIFIED in Lune penrect suite 104 checks; Studio UNVERIFIED)
- PenCapacity.Cells {1, 3, 6, 9} (was {1, 4, 7, 9}); Costs and Slots unchanged.
- Cell order = UfoMath.penOrder(gx): middle plot rows (front, middle, back), outer plots columns (start, middle, far).
- SAVE.SCHEMA_V 3 -> 4; F.MIGRATE[4] maps old steps (cells 1 / 4 / 7 / 9) to the nearest new step at or above: 1 -> 1, 4 -> 6, 7 -> 9, 9 -> 9.

## 7.45 Feedback limits (`C.FEEDBACK`, 2026-10-22, config seat; = UfoFeedbackServer's built-in defaults, it falls back to them)
| Key | Value | Meaning |
|---|---:|---|
| MIN_GAP | 60 s | time between two reports from one player |
| PER_DAY | 10 | reports per player per UTC day |
| MAX_CHARS | 200 | report text length |
| DAY_CAP | 2,000 | reports kept per UTC day (store) |

## 7.46 Run + economy pacing (2026-10-22, config seat; Claude, TAE first; audit `audits/TAE Copy Audit 2026-10-22 - Run Economy.md` rows 1-7; VERIFIED in Lune sims, feel UNVERIFIED until the owner plays)
| Key | Was | Now | Why |
|---|---:|---:|---|
| ZONES Frozen / Dino NeedThrust | 30,000 / 220,000 | **20,000 / 110,000** | smoother gate steps (x6.3 / x7.3 -> x4.2 / x5.5 / x7 to Lagoon); TAE: a new zone about one upgrade away |
| ThrustTraining Costs L5->6 / L6->7 / L7->8 | 800K / 15M / 110M | **150K / 1.5M / 67M** | cheaper Frozen + Dino buys fill the 20-60 min drought (step x6.8 / x10 / x45; Lune shape rule: L5-L6 may step x5) |
| FlightTraining Costs L3->4 | 4M | **2.5M** | Frozen Speed buy lands near the earlier Frozen (step x17 / x40; shape rule: L3 may step x15) |
| HATCH.SECONDS Common / Epic | 15 / 300 | **8 / 165** | TAE Common 4-9 s, Epic ~2m45 (Uncommon / Rare / late tiers unchanged: no TAE data / already inside TAE) |
| TIMING.STANDARD Period | 1.6 s | ~~1.4 s~~ **1.33 s** (ORDER 2026-10-24 R11) | TAE one oscillation ~1.3-1.5 s; S1#12 / S5#18 measured 1.33 s |
| TIMING.STANDARD bands (WEAK / GOOD / GREAT edges) | 0.35 / 0.70 / 0.90 | **0.20 / 0.64 / 0.89** | timing_sim mix WEAK 31 -> 20 %, GOOD 36 -> 46 %, GREAT 22 -> 24 %, PERFECT 11 -> 11 % (gate 10 +- 2 kept); ASSIST unchanged |
| RUN.CABIN_GLIDE / CABIN_HOME | 1.2 / 1.6 s | **0.8 / 1.2 s** | arrival 1.55 -> 1.15 s (TAE arrival is instant); "EGG SECURED!" kept (owner COMBINE) |
| Arrival confetti (UfoRun onSucceeded) | 12 | **6** | quieter arrival |
| FX.CAUGHT_POP_HOLD | 1.2 s | **0.8 s** | TAE caught is a short beat; "Caught!" kept (owner) |
| Offers.ORDER | X2Cash, Starter, Pro, X2Hatch | **FirstCash**, X2Cash, Starter, Pro, X2Hatch | new chip "FIRST BUY / +50% CASH!!!" (C.FIRST_CASH_BONUS) while U.S.FirstCash; tap opens the Shop at the Cash row (no price on the chip) |

Unchanged on purpose: Forest 400 (rebirth gate, first rebirth 8-9 min), Desert 4,800, Lagoon+ gates (x3.5), THRUST_ZONE Index row, NEED_GROWTH 2.0.

**Sims (pacing_sim, 9 seeds median; new 0-60 min report "1b"):**
| Profile / model | Goals per 5 min, 0-60 min (before) | (after) | Max gap 0-60 | Zone unlock min before -> after |
|---|---|---|---|---|
| Good no-rebirth | 12 9 9 5 3 2 1 1 2 1 1 2 | 12 9 10 5 7 4 1 2 3 2 2 2 | 10.9 -> 7.2 m | Forest 3.7, Desert 12.5, Frozen 53.2 -> 19.6, Dino 111 -> 53.6, Lagoon 166 -> 110 |
| Good rebirth | 12 15 20 19 5 3 18 11 6 2 2 5 | 12 15 18 20 26 10 13 9 5 2 2 15 | 6.9 -> 4.4 m | Frozen 45.9 -> 22.2, Dino - -> 27.9, Lagoon - -> 44.2 |
| Kid no-rebirth | 10 8 7 7 4 3 2 1 2 1 1 0 | 10 8 7 8 4 4 3 2 3 2 2 2 | 8.8 -> 6.0 m | Frozen 75.6 -> 27.5, Dino 122 -> 58.6 |
| Kid rebirth | 10 9 12 19 11 3 3 3 5 4 10 3 | 10 9 12 19 14 13 11 12 13 13 15 4 | 6.1 -> 3.2 m | Frozen 46.8 -> 36.5, Dino - -> 42.3, Lagoon - -> 56.3 |
| Speedrunner no-rebirth | 14 9 7 6 4 3 2 1 2 2 2 2 | 14 9 9 9 7 3 3 2 3 1 1 1 | 7.8 -> 8.4 m | Frozen 40.7 -> 15.9, Dino 83 -> 45.4 |
Long run: Good Candy 320 -> 245 min, Zorb Moon 434 -> 324 min; first rebirth 0.15 -> 0.14 h; 25 rebirths by 24 h (same); Index 100 % Good 36.5 -> 36.9 h, Kid 49.0 -> 46.2 h (noisy, owner target ~50 h kept). economy_sim re-baselined: Forest 4.8, Desert 14.2, Frozen 27.0, Dino 56.0, Lagoon 116.4, Jungle 184.0, Candy 281.4, Zorb Moon 386.5 min; Dino band 95-150 -> 35-65 min, Lagoon target 2.8 -> 2.2 h (Jungle / Candy / Zorb Moon targets kept). Pacing Kid profile = new timing_sim mix 20/45/24/11.

## 7.47 Pets + rebirth late game (2026-10-22, economy seat; Claude, TAE first + Index fit; audit `audits/TAE Copy Audit 2026-10-22 - Pets Rebirth.md` rows 1, 5, 6; VERIFIED in Lune sims, feel UNVERIFIED until the owner plays)
| Key | Was | Now | Why |
|---|---:|---:|---|
| EGGS.Mutations Mult Golden / Diamond / Ruby / Rainbow / Toxic / Cosmic | 2 / 1.5 / 4 / 5 / 3 / 6 | **3 / 4 / 8 / 10 / 15 / 25** | TAE big jumps (Diamond x4, Ruby x8, Toxic x15); Golden < Diamond like TAE; INDEX_MUT.CASH_MULT follows. Weights unchanged |
| ACTIVE.COSTS slots 4 / 5 | 12M / 250M | **200M / 5B** | TAE late slots climb into the billions (15/15 $5B) |
| UPGRADES.PenCapacity last step | 35M | **2B** | late pen buy is a real cash goal |
| REBIRTH.MAX | 25 | **40** | rebirths last ~40 h (kid), matching the kid Index (~44 h); was over at 15-20 h |
| REBIRTH need step (new LATE_FROM / LATE_GROWTH / TAPER) | x2.0 always | **x2.0 to R20, then eases to x1.15 over 4 rebirths** | smooth curve, no jump; R1-R20 unchanged (first rebirth 0.14 h) |
| Products.SkipRebirth6 Band | 17-24 | **17-39** | covers rebirths up to MAX - 1 (price unchanged) |

Unchanged: GLOBAL_INCOME_MULT 0.8 (trimming it did not move Lagoon; the shift comes from cash going to Thrust before the $2B pen), mutation weights, Robux slot / pen products.

**Sims (pacing_sim seed 1, income per hour; rebirth count by hour):**
| Profile | Income/h 1 h / 5 h / 20 h before | after | Rebirths by 1/2/5/10/20/30/40 h before | after | Last rebirth |
|---|---|---|---|---|---|
| Good | $2.4B / $22.9T / $28.3T | $3.4B / $38.8T / $58.1T | 13/18/23/24/25/25/25 | 13/18/25/28/35/38/40 | 15.4 h -> 34.6 h |
| Kid | $400M / $9.4T / $21.8T | $1B / $31T / $46.4T | 10/15/22/24/25/25/25 | 10/15/24/27/33/37/39 | 20.0 h -> 40.5 h |
| Speedrunner | $19.4B / $21.6T / $23.3T | $27B / $45T / $63.4T | 14/17/23/24/25/25/25 | 14/19/25/28/36/39/40 | 17.1 h -> 32.6 h |
Index 100 %: Good 36.9 h (same), Kid 46.2 -> 43.8 h. First hour (no-rebirth) unchanged to Frozen; economy_sim re-baselined: Dino 56.0 -> 52.6, Lagoon 116.4 -> 95.7, Jungle 184.0 -> 164.9, Candy 281.4 -> 276.6 min.

## 7.48 Owner playtest order 2026-10-23 R1-R5 (run seat; Claude)
| Key | Was | Now | Why |
|---|---|---|---|
| Escape grace (C.RUN.ESCAPE_GRACE 1.0 / FIRST 2.5) | guardian frozen at the emerge spot for the grace, chase after | guardian chases from the escape frame; grace = no-catch window only (UfoGuardianServer Q.applyGrace) | R1: frozen grace = 0 % caught at Farm site 1 (Lune escape_grace); fixed: FS 0 caught 100 % (grace 1.0) / 90 % (grace 2.5, first escapes), Speed L1 escapes 100 % |
| 7.54 Failed result hold (UfoRunServer P.END_HOLD) | 1.5 s, client cut to the pad 0.5 s after the catch | **2.0 s**; client holds the catch shot + "Caught!" + "EGG LOST" + egg name until Idle (ORDER 2026-10-24 H1) | P3#1 "back at the pad in ~3 s with no result"; Studio repro: caught 0.95 s into the escape (grace 0.84 s at Speed 0, Farm site 1), Idle 1.5 s later, only a 0.8 s "Caught!" word |
| C.GUARDIANS[*].Span (giant animals) | old mesh spans (Farm 38.2) | = Box.W | R2: guardian lines up behind outer-lane UFOs (side clamp 60.9 -> 72) |
| C.WALK.BASE | 16 | 22.4 | R5: owner x1.4 |
| C.SFX.RunMusic | 1836101577 | 0 (none) | R4: track did not fit + overlapped the PERFECT stinger |

## 7.50 Owner playtest order 2026-10-23 E1-E6 (egg seat; Claude, TAE first)
| Key | Was | Now | Why |
|---|---|---|---|
| C.HATCH.JOIN_ARM | 2 | removed | E2: eggs never hatch by themselves |
| C.HATCH.HOLD (new) | - | 1.5 s | E2: TAE "E Hatch" hold on Roblox's default ProximityPrompt |
| C.HATCH.PROMPT_DIST (new) | - | 12 studs | E2: hatch prompt reach |
| C.HATCH.ANIM (new) | ~2-3 s build + reveal | 4 s (3.7 Common .. ~4.9 Legendary+) | E2: clean 3-5 s hatch (UfoHatch BUILD = ANIM - 1.6 .. ANIM - 1.0) |
| C.PLACE.AUTO_EVERY | 2 | removed | E3: Auto Place removed |
| C.EGG_TOOL.SIZE / LIFT (new) | - | 2.4 studs / 0 | E1: hand-held egg tool size |
| C.PLOT_SIGNS.EQUIP_LABEL_W / H (new) | 4.5 x 0.9 studs (builder) | 7 x 1.4 studs (client) | E6: EQUIP BEST ANIMALS readable from near |
| C.Passes.PassBundle | Grants 3, ValueOf 447 | Grants Coins2x + FastHatch, ValueOf 348 (Price 349, Id 0) | AutoHatch pass removed - TODO(owner): re-price or add a pass before creating it |

## 7.49 Walk-speed trails (`C.TRAILS` / `C.TRAIL_ORDER` / `C.TRAIL_LOOK`, 2026-10-23, UI-A seat; owner order 2026-10-23 S4, shot 25; Claude, TAE first; ASSUMED until the owner plays)
| Trail | Walk speed | Cash |
|---|---|---|
| Blue | +5 % | 2.5k |
| Mint | +8 % | 15k |
| Sunset | +12 % | 100k |
| Violet | +17 % | 750k |
| Crimson | +23 % | 6M |
| Emerald | +30 % | 50M |
| Gold | +40 % | 500M |
- Bonus ladder = TAE's (audits\TAE Trails Research 2026-10-19.md); prices ~x6-8 per step, first = the old first UFO tier (2.5k). Only the EQUIPPED trail counts (TAE); WalkSpeed x (1 + Pct), still capped at C.WALK.MAX_MULT (2x base).
- Look: Lifetime 0.45 s, attachment gap 1.6 studs, head transparency 0.15 -> tail 1, LightEmission 0.35. Act cooldown 0.4 s.
| C.RUN.CABIN_RISE | 1.6 | 3.1 | R2: Studio-measured, head sat under the UFO_Tier1_Mesh rim; now shoulders at the rim, head inside the dome |
| C.SFX.CircleHum | 9116390056 | 0 (Silent) | R3: the Speed stall hum next to the pads was the "UFO hum" in the lobby |

## 7.51 UFO tiers removed - Thrust / Speed ladders re-tuned (2026-10-23, UI-A seat; lead ruling "instead of different UFOs just add trails"; VERIFIED in Lune economy_sim, feel UNVERIFIED)
- ThrustTraining.Gains L4+ = old gain x the tier Mult owned at that buy (L4-5 x1.5, L6 x2, L7 x3, L8 x4, L9+ x6), trimmed L6 x0.85, L7 x0.76, L8+ x0.95: {1, 1.5, 3.5, 42, 98, 555, 2720, 16900, 99000, 400000, 1.6e6, 5.4e6, 1.8e7, 6.3e7, 2.1e8, 5.1e8, 1.25e9, 3.1e9, 8e9}.
- FlightTraining.Gains x the old tier Mult (L2 x1.5, L3 x2, L4 x3, L5 x4, L6+ x6) = same Flight Speed per zone, escape balance unchanged: {0.4, 1.2, 4.4, 8.2, 17.4, 108, 400, 850, 1200}.
- First hour before -> after (economy_sim median first egg): Forest 4.9 -> 4.9, Desert 13.7 -> 13.3, Frozen 24.6 -> 22.5, Dino 52.6 -> 53.2 min. Later: Lagoon 95.7 -> 100.5, Jungle 164.9 -> 172.2, Candy 276.6 -> 279.6, Zorb Moon 353.7 -> 371.4. guardian_sim / zone_guardian_sim unchanged (all PASS).
- Old saves: tier prices refunded as Cash once (UfoTrainServer T.migrateTiers).

## 7.52 Economy V18-V19 (2026-10-23, economy seat; Claude, TAE first; ORDER 2026-10-23b V18-V19, audit `audits/Playtest P2 Grinder 2026-10-23.md`; VERIFIED in Lune `run_tests.luau v18_sim` / `economy_sim` / `pacing_sim`, feel UNVERIFIED until the owner plays)
Studio grants every pass, so the playtest numbers were best case; tuned for a FREE kid (pacing Kid profile, catch 10 %, AFK breaks).
| Key | Was | Now | Why |
|---|---|---|---|
| `ThrustTraining.Costs` L6->L11 | 1.5M, 67M, 800M, 9B, 80B | 2M, 25M, 300M, 4B, 60B | no wall: each step L6+ <= x16 (was x45 at L7->L8) |
| `ANIMALS.RARITY_BASE` | 1/3/10/40/160/700/3000 | 1/2.5/6/14/30/70/200 | Legendary = 30 Commons of the same zone (was 160) |
| `ANIMALS.ZONE_MULT` Desert..Zorb | 6/15/40/240/1400/8500/25000 | 9/25/90/450/2200/11000/32000 | keeps the mid / late pace after the flatter spread (Index cash follows) |
| `HATCH.SECONDS` Unc/Rare/Epic/Leg/Myth/Secret | 45/90/165/900/1800/3600 | 20/45/90/180/420/1200 | TAE Uncommon 20 s (OBS video), Legendary 15 -> 3 min |
| `REBIRTH` gate / NEED_MULT / GROWTH / CASH_STEP | Forest / 3.4 / 2.0 / 0.5 | Dino / 1.0 / 1.6 / 1.0 | first rebirth ~46 min (was 9), Cash x2 at R1 (was x1.5); R40 still reachable |
| Offline rate (UfoPlotServer `P.offlineRate`, view `OfflinePerDay`) | live rate incl. timed Cash boost + Friend Boost | Active base x passes/rebirth x Index boost | the "A Day" number = the real join credit, no timer jumps (V19) |

v18_sim (Kid, 9 seeds, median, 2 h; Pass = 2x Cash x VIP = cash x3, Fast Hatch, +2 Active; 2x Luck not modelled):
| | Free before | Free after | Pass before | Pass after |
|---|---|---|---|---|
| goals / 5 min, 0-60 m | 10 13 13 21 13 12 12 10 16 11 2 1 | 10 9 7 9 4 4 3 1 4 2 15 11 | 12 21 18 26 23 19 12 4 16 15 16 14 | 11 10 8 10 4 18 12 14 25 17 17 18 |
| goals / 5 min, 60-120 m | 2 0 3 12 1 3 3 2 1 1 15 3 | 3 14 3 13 14 17 16 4 5 16 19 18 | 20 19 4 21 16 18 19 3 18 3 3 4 | 18 18 17 31 18 18 23 20 18 2 2 19 |
| longest gap 0-60 m | 5.1 min | 5.6 min | 4.7 | 4.2 |
| Forest / Desert / Frozen / Dino | 5.8 / 17.1 / 30.2 / 44.1 | 5.8 / 13.7 / 21.8 / 46.0 | 4.6 / 13.0 / 18.3 / 27.6 | 4.1 / 10.0 / 14.6 / 26.9 |
| Lagoon / Jungle / Candy / Zorb | 88 / 103 / - / - | 79 / 101 / 113 / - | 46 / 55 / 68 / 83 | 47 / 68 / 71 / 89 |
| first rebirth (min), rebirths by 2 h | 8.9, 13 | 46.0, 12 | 5.9, 20 | 26.9, 19 |
| Thrust L7 / L8 / L9 bought (min) | 41 / 66 / 110 | 44 / 68 / 105 | 21 / 40 / 56 | 22 / 42 / 58 |
| free, NO rebirth: L7 -> L8 | 46 -> 99 min | 44 -> 77 min | | |
| $/s Desert C/U/R/E/L (free) | 4 / 14 / 48 / 192 / 768 | 7 / 18 / 43 / 100 / 216 | x3 | x3 |
| $/s Dino R/E/L/M/S (free) | 320 / 1.2K / 5.1K / 22K / 96K | 432 / 1K / 2.1K / 5K / 14K | x3 | x3 |
economy_sim (Good, no rebirth) re-baselined: Forest 4.5, Desert 11.5, Frozen 20.3, Dino 39.4, Lagoon 59.8, Jungle 116, Candy 215, Zorb 319 min (targets Lagoon 1.0 h, Jungle 2.0, Candy 3.7, Zorb 5.8 +-30 %). pacing_sim 72 h: rebirths 34-37 (max 40); Kid Index 100 % ~35 h (was ~42; target ~50 h = LEFTOVER).

### 7.52b Round 2 (2026-10-23, lead: free 20-50 min was 4/4/3/1/4/2 goals per 5 min)
Thrust L6->L7 $2M -> $1.2M, L7->L8 $25M -> $18M, L8->L9 $300M -> $250M (all steps still <= x16); Speed Costs {80, 3500, 150K, 2.5M, 1e8, 3e9, 8e10, 2e12} -> {80, 3500, 100K, 1.5M, 4e7, 1.2e9, 5e10, 2e12}; Active slot 3/4 $600K/$200M -> $120K/$25M; Pen step 2 $300K -> $150K; Frozen ZONE_MULT 25 -> 35, Lagoon/Jungle/Candy/Zorb 450/2200/11000/32000 -> 380/1800/9000/28000; playtime gifts +30 min (5 min of income) and +35 min (x2 Cash 5 min); Secret hatch 1200 -> 1800 s; Farm/Forest/Desert Secret odds 0.5/0.5/0.4 -> 0.3 (to Common).
Free v18_sim 0-60 m goals/5m: 10 9 7 9 4 4 7 14 16 4 14 14 (20-50 m: 4 4 7 14 16 4, was 4 4 3 1 4 2), longest gap 5.0 min; Dino 37.7, first rebirth 37.7 min (target 45-60 traded for density, lead priority); L7/L8/L9 at 31/54/81 min. Pass: rebirth 25.9, Zorb 77 min. Kid Index 100 % ~43 h (was 35). economy_sim Dino 32.6 min (assert 30-65).

## 7.53 Money format + small Speed items (2026-10-24, economy seat; Claude, TAE first; ORDER 2026-10-24 C1-C2; VERIFIED in Lune `run_tests.luau speedc2` / `economy_sim` / format suites, feel UNVERIFIED until the owner plays)
- C1 money: lowercase "k", capital M / B / T ("$4.7k", "$36.1M"); one decimal for every value of a suffix, ".0" dropped ("$828.6k", "123.4M", was "828K" / "123M"). `UfoMath M.SUFFIXES` + `UfoConfig C.Short`.
- C2 Speed stand: the 8 big items (+12 for $80, then +44 for $3.5k ...) become 49 small items (TAE "+1 Speed" taps, ~x1.25 a step). Each old item = one block of new items with the SAME total Speed and the SAME total price (exact), block ends at new levels 8 / 16 / 22 / 27 / 33 / 39 / 44 / 49 (`C.UPGRADES.FlightTraining.BLOCK_END`), so Flight Speed per zone, flight time and escape balance are unchanged.
  - Speed per item: 1 1 1 1 2 2 2 2 | 2 3 4 4 5 7 8 11 | 12 12 13 14 15 16 | 20 26 33 42 53 | 72 99 130 180 250 349 | 410 490 590 700 830 980 | 1200 1400 1600 2000 2300 | 2300 2400 2400 2400 2500 (top 25892).
  - Price per item: $4 5 6 8 10 12 15 20 | 34 59 100 170 290 500 860 1487 | 2.6k 4.7k 8.2k 14k 25k 45.5k | 77k 130k 230k 390k 673k | 1.2M 2M 3.4M 5.9M 10M 17.5M | 30M 54M 96M 170M 310M 540M | 1.2B 2.6B 5.7B 13B 27.5B | 58B 120B 250B 510B 1.062T (R9a LOW 2: each block total = the old price exactly).
  - Walk boost at the top Speed level stays 1.6x (`C.WALK.SPEED_PER_LEVEL` = 0.6 / 49). Robux "+1 Speed step" bands 0-11 / 12-23 / 24-35 / 36-48.
  - Saves: `C.SAVE.SCHEMA_V` 4 -> 5, `F.MIGRATE[5]` maps old Speed level L to items 1..BLOCK_END[L] owned; FlightSpeed kept (nobody loses Speed or pays twice).
  - Tutorial "Save for Speed" now saves for the Farm escape speed (Farm RecFlight + 1 = 11, $80 over 8 taps, `M.speedCashTo`).
  - economy_sim Candy 204 -> 183 min (bots stop at the exact need instead of a whole big item); zones 1-7 within 1 %.

### 2026-10-24 V111 (owner order, run seat, edeecdb)
- `C.GUARDIAN_GIANT.VIS` (new) **2.2**: guardians are DRAWN 2.2x their catch Box; `VIS_MAX_W` (new) **64** studs caps the drawn width (Desert x1.48, Dino x1.29, Candy x1.93, rest x2.2). `g.Vis` / `g.Span` derived. Catch Box, MouthY, Pursuit, spawn gap unchanged.
- `C.SCALE_FIX.ZONE_BAR_H` 72 -> **46** px, bar width 62 % -> **50 %** of the screen (`R.BAR_W`), top gap 10 -> 2 px.
- `C.emergeOf` top = ground + Box.MouthY (was UFO height + SpawnUp).

### 7.54 Egg sell share (2026-10-24, economy seat, Claude, TAE first)
| key | was | now | why |
|---|---|---|---|
| `C.SELL.EGG_SHARE` | 0.5 placeholder (UfoPlotServer default) | **0.5** (config) | TAE sell menu "Sell all eggs!" (ba85179). No TAE egg price in the vault (ASSUMED). Half the hatched animal's sell value (C.sellValue = income x RELEASE_MULT 30, by rarity / zone / mutation / size), so hatching always pays more and selling is a quick clear-out. Selftests: UfoPlotTests "sell menu 1-3". |
