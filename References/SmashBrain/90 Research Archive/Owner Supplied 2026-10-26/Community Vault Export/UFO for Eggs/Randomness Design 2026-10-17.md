> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: design
updated: 2026-10-17
status: build-ready (numbers ASSUMED until economy_sim + zone_guardian_sim pass)
owner-ask: "make the nature of the game not so oriented, make it more random I guess"
tags: [ufo-for-eggs, design, randomness, tuning]
---
# Randomness Design 2026-10-17

DESIGNER seat (Claude, fit). Design only: no code, no Studio. Main reference = Throw an Egg (TAE): luck that rises in flight, size multipliers with a long tail, Gold / Toxic map events, wheel. Adapted to our loop (UFO launch, buried egg, guardian from the ground, held-forward escape).
Current owner rules this respects (DECISIONS 2026-10-17): the guardian bursts out of the ground behind the egg and chases the whole way; the UFO moves only while forward is held; **no dedicated scores** (no NEW BEST, no records); TAE is the main reference, adapted where it fits.

## 0. Why the game feels "oriented" today (code read, VERIFIED by reading)
- `UfoMath.landing` snaps the landing DOWN to the biggest fixed site `<= MaxRange x bandMult` (sites every 200-600 studs, `C.ZONES[z].Sites`). The same Thrust and band always land on the **same spot** in the **same lane** (`M.laneX(run.lane)`).
- `UfoSim.rollEgg`: 4 sizes only (max x1.8) and 3 mutations. Luck comes only from passes or server luck (`F.luck`), so distance never changes anything.
- One guardian per zone with fixed numbers (`C.GUARDIANS`), so every chase in a zone feels the same.
- There are no server events, no daily twist, and reward eggs are always the best zone's plain egg (`P.rewardEggRecord`).

## 1. Fairness contract (applies to every feature)
1. **The server rolls everything** (`F.rng`, one `Random` per server). The client only shows the result. No client value ever feeds a roll.
2. **Random only helps or reshuffles. It never takes away what you trained for.** A random roll never changes the zone you reached, never makes a run longer than MaxRange allows, never lowers a stat.
3. **The guardian stays escapable.** Every guardian variant must pass `zone_guardian_sim` at the zone's RecFlight: Good bot 100 %, Average bot >= 95 %. The held-forward rule and the always-chasing rule are unchanged.
4. **Real odds are shown** wherever a roll gives an item: the Index "?" info, the wheel, the Mystery Egg card, and the event tooltip.
5. **Onboarding is fixed.** The first egg (`C.EGGS.FirstEgg`), the tutorial egg, and the first 3 launches (ASSIST) skip scatter, moods and events, so the tutorial plays the same for every kid.
6. **Pity counters** stop long bad streaks (sizes, golden guardian). They are counted on the server and saved in `d.Stats`.

### Must NOT be random (hard list; test it)
| never random | why |
|---|---|
| Thrust and Flight gains, cradle ticks, Fin and Engine effects, UFO tier multipliers | owner: stats must feel earned; TAE weights are fixed too |
| All prices (upgrades, Active slots, pen, fins, rebirth need, products) | trust plus economy_sim |
| MaxRange, the reached zone, timing band edges, meter speed, ASSIST rules | "train -> fly further" must stay readable |
| Catch radius, catch time, Safe Gate distance, Emerge HOLD, corridor | fairness of the chase |
| Income formula outside the egg's own traits; rebirth multipliers | economy |
| What a paid product contains (except products already flagged `Random = true`: wheel spins, server luck) | paid random rules: PolicyService plus shown odds |
| **Paying never buys an escape**: no paid mood reroll, no paid "sleepy guardian", no paid slower guardian, no event that slows guardians. Server Luck / Luck2x touch egg rolls only | `no_pay_to_escape` (DECISIONS 2026-10-16) |

## 2. The 8 random features

### R1. Scatter landing + buried-egg scan
- **What the player sees:** each launch ends at a slightly different spot along the strip and off to the side. The hovering UFO sweeps a scanner cone, and 3 glowing ground cracks light up for 0.6 s. The scanner locks on the nearest one, the UFO slides over it, and extraction starts (the existing 3.0 s beat sheet). Every run, the egg comes out of a different place.
- **Server rule (UfoMath, pure):** `M.scatterLanding(thrust, mult, zoneId, u1, u2, u3)` takes `u1..u3` from `F.rng:NextNumber()`.
  1. `intended = maxR x mult` (same as today). `zone = M.zoneAt(intended)` (same as today, so the zone never changes).
  2. `lo = max(intended x (1 - SCATTER.BACK), zone.Start + SCATTER.ZONE_MARGIN, firstSite)` and `hi = intended`. If `lo > hi`, then `lo = hi`.
  3. Scan spots: `SCAN_SPOTS` candidate distances `lo + (hi - lo) x u` (one u per spot) with lateral `x = (u - 0.5) x 2 x SCATTER.LATERAL`. Landing = the candidate whose distance is closest to `hi` (the "nearest to where you aimed").
  4. Assert `landing <= maxR` and `zoneAt(landing) == zone`.
  5. The fixed `Sites` table is kept only as the floor (`firstSite`) and for the selftest. Snapping is removed. This is mean-neutral: snapping lost about half a site spacing, and scatter loses about `BACK / 4`.
- **Config (`C.SCATTER`, new section, TUNING 7.24):** `BACK = 0.12` (land up to 12 % short of intended), `LATERAL = 30` studs (corridor 70, walls 80), `ZONE_MARGIN = 60` studs, `SCAN_SPOTS = 3`, `SCAN_SECS = 0.6`, `OFF_FIRST_LAUNCHES = 3`.
- **Pacing:** safe. The zone is fixed before scatter, so zone pacing is unchanged. Mean landing changes by about +-3 % against snapping. Escape length moves by up to 12 %, and that is always shorter (scatter only goes back toward home).
- **Analytics:** `Launch` already uses its 3 fields (band, zone, profile), so new event `Scatter`, value = scatter % (0-12), field `{zone}`.
- **Fit:** YES. TAE's egg "lands anywhere on the lane and makes a crater" (Map ref). The buried-egg scan is our UFO version of that.

### R2. Egg size long tail (up to 100x)
- **What the player sees:** at extraction the egg rises and its size counts up from "x1.00": "x1.18", "x2.4", and very rarely "x24 TITAN!". Big eggs are carried bigger, and the pen tag shows "Titan Egg x24". Giant and above get a short gold burst plus a server shout (only from Titan up, so chat isn't spammed).
- **Server rule:** sizes become tiers with a range. `rollEgg` picks a tier by weight, then a log-uniform `SizeX` inside `[Min, Max)`, rounded to 0.01. The egg record keeps `Size = tierId` (old data stays valid) plus the new number `SizeX`. Income uses `SizeX` if it is present and inside its tier's range, else the tier `Mult`. **Luck does not change size.** Only events (R6) and the featured zone (R7) do.
- **Config (`C.EGGS.Sizes` replaced; the `Mult` field stays for old records):**

| Id | Weight % | Min | Max | Mult (old/fallback) | Label |
|---|---|---|---|---|---|
| Small | 20 | 0.80 | 0.95 | 0.8 | Small |
| Normal | 64 | 0.95 | 1.15 | 1.0 | - |
| Large | 12 | 1.15 | 1.60 | 1.35 | Large |
| Huge | 3.2 | 1.60 | 3.0 | 1.8 | Huge |
| Giant | 0.65 | 3.0 | 10 | 5 | GIANT |
| Titan | 0.13 | 10 | 30 | 18 | TITAN |
| Colossal | 0.02 | 30 | 100 | 58 | COLOSSAL |

  Expected size multiplier is about 1.16 (today 1.04). 1 in 125 eggs is Giant or bigger, about 1 in 670 is Titan or bigger, and 1 in 5,000 is Colossal. `SIZE_PITY = 40`: if 40 eggs in a row are below Huge, the next one is at least Huge (`d.Stats.SizePity`). Carry visual: `scale = clamp(1 + 0.5 x log10(SizeX), 0.8, 2.0)` (replaces `CARRY_EGG_MAX_MULT`). `SHOUT_SIZE = "Titan"`.
- **Pacing:** income about +11 % on average. Watch it, see section 4.
- **Analytics:** new custom event `BigEgg`, value = floor(SizeX), fields `{tier, zone, source}`, logged from Giant up only.
- **Fit:** YES. This is TAE's signature (1.18x ... 24x ... 100x+). Our numbers, their shape.

### R3. More mutations (Diamond plus event-only)
- **What the player sees:** an egg sometimes comes out shining: Diamond (ice-blue sparkle), Golden, or Rainbow. During events the event colour also shows up (Toxic green bubbles, Ruby red glint, Cosmic starry purple). The Index gets one tab per mutation (TAE layout).
- **Server rule:** `C.EGGS.Mutations` gets 4 normal mutations plus 3 `EventOnly` rows with base weight 0. An event row's weight becomes nonzero only while its event runs (R6). Event rows must be in the list so `P.cleanEgg` / `inList` accept saved animals after the event ends.
- **Config:** Normal 90 (x1), Diamond 5 (x1.5), Golden 4.2 (x2), Rainbow 0.8 (x5). Event-only: Toxic (x3), Ruby (x4), Cosmic (x6). Expected multiplier is 1.10 (today 1.11), so it is neutral.
- **Pacing:** neutral outside events. During events, see R6.
- **Analytics:** the existing `Hatch` event already carries the mutation field. No new event.
- **Fit:** YES. These are TAE's Index tabs. Cosmic is our UFO twist and replaces their Inverted.

### R4. Luck rises in flight + luck rings
- **What the player sees:** during the automatic launch a white-outlined "Luck x1.0" label sits under the left end of the zone bar and ticks up as the UFO flies deeper into the zone ("x1.1 ... x1.4"). It pulses when the zone changes. Now and then the UFO flies through a floating ring on its path ("2x Luck!", cyan, yellow or pink, about 15 studs across) with a chime. Kids see the next egg getting luckier while they watch, even though the launch is automatic.
- **Server rule (at `R.resolve`, before `rollEgg`):**
  - `depth = clamp((landing - zone.Start) / zone.Length, 0, 1)` and `distLuck = 1 + LUCK.DEPTH_MAX x depth`.
  - Rings: `n = 0..RINGS_MAX` rings, each appearing with chance `RING_CHANCE`. Each ring sits at a random distance along `[SafeGate, landing]` and multiplies luck by `RING_MULT`. Positions are sent in the Launching Fx so the client draws exactly the server's rings.
  - `luck = F.luck(p) x distLuck x ringLuck`, clamped to `S.LUCK_MAX`.
  - The final luck goes in the Launching Fx (`luck`, plus `luckSteps` for the count-up). The label shows what the server already decided, so the client never rolls anything.
- **Config (`C.LUCK`, TUNING 7.25):** `DEPTH_MAX = 0.5` (x1.0 at the zone start to x1.5 at the end), `RINGS_MAX = 2`, `RING_CHANCE = 0.18`, `RING_MULT = 1.25`, `RING_SIZE = 15`, `LABEL_DECIMALS = 1`. Luck still multiplies only non-Common rarity weights (the current rule).
- **Pacing:** income about +10-20 % at deep landings. This gives a reason to push Thrust inside a zone, not just to the next zone. Covered in section 4.
- **Analytics:** `EggSecured` already uses its 3 fields (zone, rarity, mutation), so new event `EggLuck`, value = floor(luck x 10), field `{zone}`. New event `LuckRing`, value = rings hit, logged only when it is above 0.
- **Fit:** YES (TAE "Luck x1.1 -> x1.8", luck rings TAEMAP_08). One change: TAE's luck grows over the whole throw. Ours resets per zone, because our zones already raise the odds table.

### R5. Guardian moods + rare Golden Guardian
- **What the player sees:** the guardian bursts out behind the egg with a mood tag next to its name for 2.5 s (`EMERGE.TAG_SECS`): "Sleepy Honkzilla" (yawns, half-closed eyes, a slow first second), "Grumpy" (default, no tag), or "Hyper Grumblehoot" (red eyebrows, a speed-line puff). Colours vary (3 palette swaps per guardian, cosmetic only). Rarely: **"GOLDEN Honkzilla!"**. It is shiny gold with a crown and a sparkle trail. If you escape it, the egg you carry upgrades on the spot to a guaranteed Golden-or-better mutation with luck x3, shown as a "GOLDEN EGG!" burst at the Safe Gate.
- **Server rule (`UfoSim.newGuardian(zone, pos, now, variant)`; `UfoGuardianServer` rolls the variant at Extracting):** the mood multiplies only `Pursuit`, `Grace`, `Telegraph`, and `Cooldown`, inside hard bounds. Catch radius, catch time and EarliestCatch never change. The Golden Guardian uses the **Grumpy numbers** (same danger) and changes only the reward. The upgrade happens server-side in `R.succeed` before `addPendingEgg`.

| mood | weight | Pursuit x | Grace x | Telegraph x | Cooldown x |
|---|---|---|---|---|---|
| Sleepy | 25 | 0.94 | 1.25 | 1.15 | 1.15 |
| Grumpy | 55 | 1.00 | 1.00 | 1.00 | 1.00 |
| Hyper | 20 | 1.05 | 0.85 | 0.90 | 0.90 |

  Bounds: Pursuit mult stays in [0.92, 1.06], or **the build fails** in the config test. `GOLDEN_CHANCE = 0.02`, `GOLDEN_PITY = 75` runs, `GOLDEN_LUCK = 3`, `GOLDEN_MIN_MUTATION = "Golden"`. Hyper is off for Farm and for a player's first 10 launches (`HYPER_FROM_LAUNCH = 10`). `COLOURS = 3` per guardian (the model agent makes palette swaps, same parts).
- **Pacing:** neutral by design. The average Pursuit mult is 0.995. Hyper at the previous zone's RecFlight catches a little more, which helps the open "Flight Speed barely gates zones 6-8" issue (TUNING 7.20), but it is not the fix.
- **Fairness gate:** run `zone_guardian_sim` once per mood per zone at RecFlight. Hyper must reach Good 100 % / Average >= 95 %. If it fails, lower Hyper Pursuit to 1.03 before anything else.
- **Analytics:** new event `GuardianMood`, value = escape seconds, fields `{mood, zone, result Safe|Caught}`. New event `GoldenGuardian`, value 1, fields `{zone, result}`. The existing `RunFailed` keeps its fields.
- **Fit:** YES, adapted. TAE has no moods (one animal per zone, tsunami). Variety in the chaser is the main "random" a chase game can offer, and the mood ranges keep the owner's "if Flight Speed is too low it catches you" readable.

### R6. Server events on a timer
- **What the player sees:** the orange arch board over the lane mouth counts down ("METEOR SHOWER IN 3:12"). When an event starts, everyone gets a top banner plus a sound, a bottom-right timer icon appears ("Meteor 5:59", TAE style), and the map changes:
  - **Meteor Shower:** shooting-star streaks in the sky and a purple tint. Luck x2, Cosmic mutation weight 1.5 %, and Giant+ size weights x2.
  - **Gold Rush:** the whole map tints yellow, client-side only and never through Lighting (TAE Gold event). Golden weight x4.
  - **Toxic Fog:** a green-grey tint and bubbles. Toxic mutation weight 3 %.
  - **Ruby Night:** a red tint. Ruby weight 2 %.
  - **2x Hatch:** no tint, an egg icon timer. Grow timers run 2x for eggs placed during the event.
- **Server rule (new plug-in `UfoEventServer`):** every `EVERY_MIN`, pick a random event by weight that is not the same as the last one. Set the `RS` attributes `EventId` / `EventUntil` / `NextEventAt`, which every client reads. A run uses the event that was live at **its `R.resolve` moment**, so an event ending mid-flight never takes anything away. Events never touch guardians, the meter, stats, or prices. Admin `UfoTest` can force an event for tests.
- **Config (`C.EVENTS`, TUNING 7.26):** `EVERY_MIN = 20`, `DURATION_MIN = 6`, `FIRST_AFTER_MIN = 8` (after server start, so a fresh server shows one early), `NO_REPEAT = true`. `LIST = {Meteor {Weight 25, Luck 2, Mutation "Cosmic" 1.5, BigSizeMult 2}, GoldRush {Weight 25, MutBoost {Golden = 4}}, Toxic {Weight 20, Mutation "Toxic" 3}, Ruby {Weight 15, Mutation "Ruby" 2}, Hatch2x {Weight 15, HatchSpeed 2}}`, `TINT` colours per event (client), `BOARD_TEXT`.
- **Pacing:** events run 30 % of the time. Average gain is about +5 % income. It is spiky, which is the point: "stay for the next event" is a session hook (Session funnel Min20 / Min30).
- **Analytics:** new event `ServerEvent` (one per server per event, sent from the first player present), value = players in server, field `{kind}`. Mutation results already come in via `Hatch`.
- **Fit:** YES. These are TAE events, copied in shape. The Meteor Shower is our space-themed event and stands in for their admin-abuse egg rain.

### R7. Daily Lucky Zone (per player)
- **What the player sees:** a clover badge on one segment of the zone bar plus one line in the HUD tooltip: "Lucky Zone today: Mossy Hollow - luck x1.5, bigger eggs!". The zone's sign on the strip gets a clover too (client, from the attribute).
- **Server rule:** `zone = unlocked[1 + hash(utcDay, userId) % #unlocked]`, where `unlocked` = the zones this player has secured an egg in, up to their best zone. Every kid can reach their lucky zone, the pick is stable all day across servers, and nobody can reroll it. Eggs from that zone get `luck x LUCKY.LUCK` and the Giant+ size weights x `LUCKY.SIZE`. It is stored as `player:SetAttribute("LuckyZone")`, nothing extra is saved, and it is recomputed on join and at UTC midnight.
- **Config (`C.LUCKY_ZONE`):** `LUCK = 1.5`, `SIZE = 1.5`, `MIN_UNLOCKED = 2` (off until the player has 2 zones, so it is not in the tutorial).
- **Pacing:** small (about +3-6 %). It pulls players back into older zones now and then, which also feeds the Index collection goals.
- **Analytics:** new event `LuckyZoneEgg`, value 1, fields `{zone, rarity}`, logged when an egg from the lucky zone is secured. (`Launch` and `EggSecured` already use all 3 fields.)
- **Fit:** YES (adapted). TAE has no daily zone. It is a cheap "today is different" reason to log in, and it never blocks anyone.

### R8. Mystery Eggs + wheel tweaks
- **What the player sees:** reward eggs (the tutorial-complete egg, the wheel "Mystery Egg" slice, Daily days, playtime gifts, the R5 Golden bonus excluded) arrive as a purple "?" egg with a question-mark shell. The rarity is shown only when it hatches. An info button shows the real odds of the egg. The wheel stays random (server roll, `C.wheelPick`), and its cash slices scale with the player's income (already `IncomeMin`).
- **Server rule (`P.rewardEggRecord` with `spec.Mystery = true`):** zone = weighted pick among unlocked zones (`BEST_WEIGHT = 60` for the best zone, the rest split evenly). Then rarity via `rollEgg` with `MYSTERY.LUCK` and floor `MinRarity`, then mutation and size via the normal rolls (events and the lucky zone apply). The record is stored complete at grant time, so a rejoin can't reroll it. `Mystery = true` is saved only to show the "?" until the egg hatches.
- **Config (`C.MYSTERY`):** `LUCK = 2`, `BEST_WEIGHT = 60`, `MIN_RARITY = "Uncommon"`. Tutorial egg = `{Mystery = true, Zone = "Farm", MinRarity = "Uncommon"}` (keeps `C.TUTORIAL_EGG` Farm-only, so the result is predictable enough). Wheel: the Egg slice becomes `{Egg = {Mystery = true}}`. Daily day 7 / 14 / 31: `{Egg = {Mystery = true, MinRarity = "Rare"}}`. Paid spins stay `Random = true` (PolicyService block plus odds shown, unchanged).
- **Pacing:** neutral. This is the same reward count as today with a different look and a slightly better floor.
- **Analytics:** new event `MysteryEgg`, value 1, fields `{source, rarity}`, logged at hatch.
- **Fit:** YES (TAE "Mystery Egg" on the tutorial complete screen and the Daily).

## 3. Not doing (considered, rejected)
- Random timing-meter speed or band sizes: this breaks "skill = distance", and kids would read it as a bug.
- Random guardian catch radius, random Safe Gate, random corridor walls: unfair to read.
- Random stat gains ("crit training"): owner rule plus the hard list.
- A random zone order per server, or random strip obstacles: the map is a real built Studio map (Part 2 rule), so that is out of scope. The idea goes to IDEAS_BACKLOG as "obstacle variants" only.
- Shown streak / record counters: owner "no dedicated scores".

## 4. Pacing check (gate before any of this ships)
Combined mean income change, estimated: sizes +11 %, distance luck +10-20 %, events +5 %, lucky zone +3-6 %, mutations 0, moods 0. **That is about +30-45 %.** TUNING 7.10 says progress is Thrust-time bound, so zone times move less than income does. Still:
1. Add every roll to `local/economy_sim` (sizes with pity, depth luck, ring chance, an event share of 30 %, lucky zone for 1 of the unlocked zones).
2. Target: the median first egg per zone stays within **+-10 %** of the current results (Forest 5.2, Desert 18.3, Frozen 57.3, Dino 125.5, Lagoon 192, Jungle 269, Candy 375 min).
3. Lever, in this order: (a) `C.ANIMALS.GLOBAL_INCOME_MULT` down (expect about 0.8); (b) `LUCK.DEPTH_MAX` 0.5 -> 0.35; (c) Giant+ size weights x0.7. Never touch the hard list.
4. `zone_guardian_sim` per mood (R5 gate). Scatter shortens escapes by up to 12 %, so the sim runs at both `BACK = 0` and `BACK = 0.12`.
5. Log the results in TUNING Measurements, labelled SIM.

## 5. Build tasks by file ownership
All numbers go in TUNING first (new 7.24-7.27), then UfoConfig. Every `.luau` edit needs `local\check.ps1` -> CHECK PASS. Studio steps go to the lock holder only, then save.

### A. Config: `UfoConfig.luau` (+ `TUNING.md` 7.24-7.27)
- A1 `C.SCATTER` (R1). A2 replace `C.EGGS.Sizes` with tier rows `{Id, Weight, Min, Max, Mult, Label}` plus `C.EGGS.SIZE_PITY = 40`, `SHOUT_SIZE = "Titan"`, `CARRY_SCALE = {K = 0.5, MIN = 0.8, MAX = 2.0}` (R2).
- A3 `C.EGGS.Mutations`: add Diamond, plus Toxic / Ruby / Cosmic with `Weight = 0, EventOnly = true`. `C.PET_LOOK` / `C.EGG_LOOK` colours for the 4 new mutations (R3).
- A4 `C.LUCK` (R4). A5 `C.GUARDIAN_MOODS = {LIST, BOUNDS = {0.92, 1.06}, GOLDEN_CHANCE, GOLDEN_PITY, GOLDEN_LUCK, GOLDEN_MIN_MUTATION, HYPER_FROM_LAUNCH, HYPER_OFF_ZONES = {"Farm"}, COLOURS = 3}` (R5).
- A6 `C.EVENTS` (R6). A7 `C.LUCKY_ZONE` (R7). A8 `C.MYSTERY`; set wheel Egg prize, the Daily 7/14/31 eggs and `C.TUTORIAL_EGG` to Mystery (R8).
- A9 config selftest: mood Pursuit inside BOUNDS; the size weights sum to 100 and the ranges are contiguous; the mutation weights excluding EventOnly sum to 100; every EventOnly mutation named by an event exists.

### B. Pure modules: `UfoMath.luau`, `UfoSim.luau` (+ Lune suites in `local/`)
- B1 `M.scatterLanding(thrust, mult, zoneId, u1, u2, u3) -> (dist, x, intended, spots)`. Lune tests: never > maxR, never leaves the zone, `BACK = 0` gives `dist == intended` (or the firstSite floor), and the same u values give the same result. Keep `M.landing` for old callers and tests.
- B2 `M.luckFor(landing, zoneId, rings, baseLuck)` plus `M.ringRoll(u list, landing)`, both pure.
- B3 `S.rollEgg(zone, rng, firstEgg, luck, mods?)`: `mods = {mutBoost = {Id = mult}, eventMut = {Id, pct}, bigSize = mult, minMutation?, sizePityHit?}`. Size = tier pick, then log-uniform SizeX (`exp(ln Min + u x (ln Max - ln Min))`, 2 decimals). Return `SizeX`. **Keep the draw order stable**: rarity, mutation, size tier, SizeX, species.
- B4 `S.sizeMult(size, sizeX?)`: valid SizeX inside the tier range, else the tier Mult. `M.income(rarity, zone, mutation, size, sizeX?)`.
- B5 `S.newGuardian(zone, pos, now, variant?)`: apply the mood mults to a **copy** of cfg (never mutate `C.GUARDIANS`), clamping Pursuit to BOUNDS. `S.rollMood(zone, rng, launches, pity) -> {mood, colour, golden}`.
- B6 `local/guardian_sim` per mood, and `local/economy_sim` with all rolls (section 4).

### C. `UfoRunServer.luau`
- C1 `R.resolve`: if `s.Launches > SCATTER.OFF_FIRST_LAUNCHES`, use `M.scatterLanding` with 3 `F.rng` draws, else `M.landing`. `run.launch.landX` and `spots` go into the Launching Fx and RunCast `info`. The escape start in `R.startEscape` uses `landX`, not `M.laneX(lane)`.
- C2 Luck: rings (`M.ringRoll`), `M.luckFor`, the current event's luck (`F.eventMods()`), and the lucky zone. Pass `mods` to `rollEgg`. Sizes pity uses `d.Stats.SizePity`. Send `luck`, `luckSteps` and `rings` in the Launching Fx.
- C3 Golden guardian reward in `R.succeed`: if `run.guardianVariant.golden`, re-roll the mutation with `minMutation`, multiply luck by GOLDEN_LUCK, and re-roll the rarity once, **keeping the better one**, before `addPendingEgg`. This is idempotent per runId.
- C4 Egg record carries `SizeX` (and `Mystery` stays nil). Carry scale from `CARRY_SCALE`. Shout from `SHOUT_SIZE`.
- C5 Analytics: `Scatter`, `EggLuck`, `LuckyZoneEgg`, `BigEgg`, `LuckRing`. Update the Analytics Plan rows.
- C6 Selftest rows: scatter never > maxR and never leaves the zone; first 3 launches unscattered; the luck Fx equals the luck the server used; the golden reward never lowers rarity or mutation.

### D. `UfoGuardianServer.luau`
- D1 At `F.guardianStart`, roll `S.rollMood` (no Hyper in Farm or before launch 10, golden pity in `d.Stats.GoldenPity`). Store it in `run.guardianVariant` and pass it to `S.newGuardian`.
- D2 Snap / Fx carry `mood`, `colour` and `golden` once at the start (not per tick).
- D3 Analytics `GuardianMood` and `GoldenGuardian` at the end of the chase.
- D4 Selftest: mood Pursuit inside BOUNDS on the live cfg; a golden guardian has the same Pursuit as Grumpy; `C.GUARDIANS` is unchanged after 100 rolls.

### E. `UfoPlotServer.luau`
- E1 `P.cleanEgg`, `P.income` and the animal / growing / pending records keep `SizeX` (number, validated against the tier range, else dropped -> tier Mult). There is no data migration: old records have no SizeX.
- E2 `P.rewardEggRecord`: `spec.Mystery` path (zone pick over unlocked, `MYSTERY.LUCK`, floor), saving `Mystery = true` until hatch. The `MysteryEgg` event fires at hatch.
- E3 2x Hatch: an egg placed while `EventId == "Hatch2x"` gets its grow time / `HatchSpeed`, fixed at place time.
- E4 `P.bestZone` / unlocked-zone helper exported as `F.unlockedZones(d)` (used by R7 and R8).
- E5 Sell / auto-sell (when built): Giant+ and mutated eggs are always kept (TAE rule).

### F. New `UfoEventServer.luau` (new plug-in, own file; Install.luau + `C.Features.Events` + CONTRACT plug-in row)
- F1 Timer loop: `FIRST_AFTER_MIN`, then every `EVERY_MIN`, a weighted no-repeat pick. Set the RS attributes `EventId`, `EventUntil`, `NextEventAt`. `F.eventMods()` returns the live mods table (empty when no event).
- F2 Lucky zone: `F.luckyZone(p)` (hash of UTC day and userId over `F.unlockedZones`), player attribute, refresh at UTC midnight.
- F3 Admin `UfoTest` hooks: `forceEvent(kind)`, `clearEvent()`. Selftest: no repeat; mods are empty after the event ends; events never return guardian or meter keys.
- F4 Analytics `ServerEvent`.

### G. Client files (`UfoRun.luau`, `UfoEscape.luau`, `UfoHud.luau`, `UfoPlot.luau`, `UfoIndex.luau`, `UfoEggLook.luau`, `UfoWheel.luau`)
- G1 UfoRun: launch path to `landX` (a gentle S-curve in the last 25 %), luck rings drawn at the Fx positions, the "Luck xN" label under the zone bar counting up through `luckSteps`, and the 3-crack scanner sweep (0.6 s) before the existing extraction beats. Size count-up to `SizeX` with Giant / Titan / Colossal callouts. **No "best" or record text anywhere.**
- G2 UfoEscape: mood tag plus palette swap from the Fx, the golden sparkle trail, and the "GOLDEN EGG!" burst at the Safe Gate.
- G3 UfoHud: bottom-right event timer icons (TAE "Gold 6:29"), the event banner, the clover on the lucky zone's bar segment, and a local map tint per event (Atmosphere / ColorCorrection tween only during the event, per D-08; never Lighting properties the owner set). Tint goes off with the Show VFX setting.
- G4 UfoPlot / UfoEggLook: tier labels ("Titan Egg x24"), "?" Mystery shell until hatch, and the 4 new mutation looks. UfoIndex: mutation tabs (Normal / Diamond / Golden / Rainbow / Toxic / Ruby / Cosmic). UfoWheel: the Egg slice shows the "?" egg plus its odds.
- G5 `roblox-ui-checker` after G3 / G4 (timer icons must not overlap the right column or thumbstick, >= 44 px).

### H. World / models (`UfoWorldBuilder.luau` edit-only, `UfoModelBuilder.luau`)
- H1 Arch board: a live text label part (`World.Hub.Arch.EventBoard.Text`) that the client fills from `NextEventAt` / `EventId`.
- H2 Models: a ground-crack decal/mesh set (3 sizes, stud texture), a luck ring (torus-like blocky ring, 3 colours, Neon <= 2 parts), a guardian palette swap table (3 per guardian, same parts), a golden guardian material set plus crown, a Mystery egg shell, and Diamond / Toxic / Ruby / Cosmic egg and pet looks. Checkered Studs on all faces (owner 2026-10-17).
- H3 `roblox-map-checker` after H1.

### Order
A -> B (+ sims, section 4 gate) -> C + D + E in parallel (separate owners) -> F -> G -> H -> Studio install / selftest / play each feature / save. Owner plays it before any tuning is called done.

## Gate re-baseline 2026-10-18 (owner: pen cap 6/14)
- Owner OK'd the growing-egg cap 4/12 -> 6/14 with ~11-14 % faster pacing (DECISIONS 2026-10-18). The economy_sim randomness gate (+-10 %) BEFORE table now = economy_sim at 6/14: Forest 4.9, Desert 15.7, Frozen 55.7, Dino 115.6, Lagoon 174.9, Jungle 257.6, Candy 361.0 min (old 9c23082 baseline: 5.2 / 18.3 / 57.3 / 125.5 / 192.3 / 269.2 / 374.5, kept as a comment in local/run_tests.luau).
