---
title: "Invincible: kit upgrade 324j (moveset animation and VFX)"
tags: [hero, invincible, vfx, animation, update-324]
date: 2026-10-24
status: integrated candidate (installed in Studio Edit mode 2026-10-24, not saved); Play test pending
---

# Invincible: kit upgrade 324j

> Owner: "Improve invincibles moveset and animations." Brief: strong flight-combat feel, fast heavy impacts, real hit reactions; non-mesh 3D effects.

Back to [Invincible](../Invincible.md). Sister upgrade: [Goku 324j](../Goku/Upgrade%20324.md) (same files, same kill switch).

## What changes and what does not

| | Changes | Stays exactly as it is |
|---|---|---|
| Animation | New clips for M1 x4, Flying Cross, Relentless, Unbroken, Meteor Justice, Air Brake. All are authored hovering (Root +0.32 like his Hover clip), legs as counterweights | Hover idle and flight locomotion (owner: fliers stay exactly the same), the v279 ultimate |
| VFX | Every kit effect rebuilt from non-mesh layers on the client: air booms, wind, dust and debris, a gold glint at contact | Generic VFX181 M1 slash arcs and M1 hit layer |
| Server | The Neon rings and lines his handler spawned become cues; heavy contacts get a 0.06 s cosmetic pose freeze on both fighters | Damage, ranges, hit times, travel, knockback, healing (16) and guard (x0.65 for 3 s), cooldowns, the FracturedGround slabs (physical debris) |

**Balance.** No number changed (HeroPower323 still applies as before); no cooldown changed. Knockdowns from X / C stay stripped by KnockdownGuard206 (only G knocks down).

**Hit reactions** on the victim are the purchased hit-pack layers (Anim323) driven by the same `Hit` events; the new pose freeze and the heavier impacts land on top of them. Nothing was added to the victim's control.

**Ultimate.** v279 "Meteor Justice" (40 s, 2026-10-17) is a full cinematic and is not touched. Open item: normal-speed review was still pending in its own note.

## Reference receipts

| Move | Viewed (mode) | Taken | Not copied |
|---|---|---|---|
| Flying Cross, M1 | `01 Cutscenes/Cinematic Atlas/Character motion evidence/Frames/R7N_dKZyetI-approach-1.jpg` (Prime Video "Invincible vs. Omni-Man", 108.00–110.75 s, 12 sampled frames) | the arm drawn back with the shoulder turned in before the punch (108.00); the fist fully out with the whole torso behind it (109.00); a short graphic burst on the impact (110.50) → a 2-frame grade, no white frame | blood, the bruised face |
| Flight, booms | `Frames/R7N_dKZyetI-flight-1.jpg` (270–275.5 s) and `flight-2.jpg` (276–278.5 s), sampled | the flying punch silhouette: lead arm forward, body on a diagonal, legs trailing (272.00); a thin bright shock ring with a broken rim around a punch (274.00); a dark, curved ring disturbing the clouds (276.00) → a bright thin ring plus a darker soft ring | the gore |
| Moveset intent | `04 Characters and Pop Culture/Quality Expansion/Characters/Invincible.md` (text) | uppercut opens, body shot compresses, elbow changes the angle, hammerfist finishes; the brake opposes travel with open arms and the legs swinging under; Unbroken as a brace and resolve, not a glow | |
| Overall energy look | `03 VFX/References/vfx-research-20261014/studies/Owner_01` and `Owner_03` contact sheets | curved crescent shapes around the hit, expanding rings, quick dissipation into dust | white blowouts |

Limits: sampled frames only, no continuous playback or audio. The stills of the baked clips were reviewed in Blender; motion at normal speed has not been seen in Studio yet.

## Animation

Authored offline in Blender (`Blender/Kit324J/kit324j.py`, anim178 R6 rig, pose-to-pose, no spring smoothing), baked at 30 fps into `SpiderCombat.InvincibleClips324`, played by `SpiderCombat.HeroMotion324J` (after Anim323, so Anim323's ground fist style no longer replaces his M1 arms while the kit is on). Every clip starts and ends on his Hover frame, so the game's blends meet the same pose. No feet are pinned (he hovers); a floor clamp is used only while he kneels in the Meteor crater.

### M1 x4 (contract: contact lands at CombatTiming324 `T.Windup`, same warp as Goku)

| Pose | Strike | Beats (s, authored) |
|---|---|---|
| Invincible089Melee1 (.46) | left jab | hips load left .07 · torso turns right, left shoulder drives, legs swing back as counterweight · **contact .17** · hold .22 · guard .32 |
| Invincible089Melee2 (.49) | right cross | load right .08 · **contact .18** (torso 32° left, left fist back to the chin) · hold .23 |
| Invincible089Melee3 (.54) | rising left hook-uppercut | sinks 0.22 with knees tucked .10 · rises into the strike **.20** · hold .25 |
| Invincible089Melee4 (.65) | overhand right (finisher) | arm cocked behind the head, leaning back .12–.19 · drives down through the target, body pitched 30° forward, legs kick back **.25** · hold .31 · recover .45 |

### Abilities (absolute time; server beats unchanged)

| Move | Server (unchanged) | Animation beats (s) |
|---|---|---|
| **X Flying Cross** (Invincible089Cross, 1.05) | target pick; launch .19; Travel .35 s; 27 dmg within 6.7 at .55 | coil back, fist pulled behind the hip, knees tucked .12–.19 · **launch**: body flat out 72° forward, lead arm forward, right fist chambered, legs trailing .26 · lead arm comes back mid-flight .48 · **cross .55** (right arm fully out, torso twisted into it) · hold .61 · brake upright, arms out, legs swing under .73 · hover 1.05 |
| **C Relentless** (Invincible089Combo, 1.45) | hits .35 / .57 / .79 / 1.04 (6 / 6 / 6 / 12) | close in .15 · dip .27 → **uppercut .35** (rising, leaning back) · coil left .49 → **body shot .57** (drops, torso turns right) · arm out to the side .70 → **elbow smash .79** (rigid arm sweeps across with the torso; R6 has no elbow) · rise, clasped fists overhead .95 → **hammerfist 1.04** (body pitched 40° forward, legs kick back) · hold 1.10 · hover 1.45 |
| **V Unbroken** (Invincible089Unbroken, 1.0) | heal 16 + guard at .30 | hurt hunch, hand to the ribs .12 · straightens, fists clenched down and out .24 · **resolve bob .30** (chest up) · high counter guard .46, breathing until .84 · hover 1.0 |
| **G Meteor Justice** (Invincible089Meteor, 2.05) | launch .20 (+18 up in .48 s), apex hold to .86, dive .58 s, crater strike ~1.48 (40 dmg, radius 13) | crouch, knees tucked, looking up .14 · arms sweep forward .26 then fists straight up, body stretched .36–.62 · flips head-down at the apex .74–.84 · double fists lead the dive .84–1.36 · fists reach the floor **1.47** · rights himself into a kneeling double-fist slam 1.58–1.72 · rise 1.88 · hover 2.05 |
| **Q Air Brake** (Invincible089Flight, .85) | launch .14; Travel .5 s along the 3D aim | coil, arms back .10 · burst flat out 78°, arms swept back .18–.46 · **brake .56**: body swings upright and leans back 25°, arms flung forward and wide, legs swing under · settle .64 · hover .85 |

### Bake checks (`Blender/Kit324J/out/kit_report.json`, 30 fps)

| Clip | frames | max joint step / frame | steps > 30° | lowest corner above the floor | witness error |
|---|---|---|---|---|---|
| M1 / M2 / M3 / M4 | 15 / 16 / 17 / 21 | 45 / 53 / 59 / 56 | 5 / 6 / 4 / 3 | hovering | 0.16 / 0.16 / 0.39 / 0.13 |
| Flying Cross | 33 | 72 (the cross) | 8 | hovering | 0.12 |
| Relentless | 45 | 76 | 11 | -0.14 (the hammerfist dip, in the air) | 0.40 / 0.15 / 0.18 |
| Unbroken | 31 | 36 | 4 | hovering | |
| Meteor Justice | 62 | 92 (arms on the launch frame) | 7 | 0.0 at the slam (clamped) | |
| Air Brake | 27 | 69 (the brake flip) | 2 | hovering | |

Stills (side and three-quarter at every beat): [Invincible 324j review sheet](../Media/Kit%20324j/Invincible%20324j%20review%20sheet.jpg).

## VFX (non-mesh, client: `SpiderCombat.HeroFX324J`)

Palette: air = pale `C3(226,236,248)` with a darker rim `(64,80,104)` (value contrast on bright maps); contact glint = gold `(251,210,67)` with a warm-pale core `(255,238,196)`; dust and stones take the ground's colour (raycast). No energy aura and no Neon: he is raw force.

### X Flying Cross

| Layer | Carrier / space | Key properties | Trigger |
|---|---|---|---|
| Launch boom | across the travel line, at the start | ring_sharp 1.2 → 9 (0.22 s) + darker ring_soft 1.6 → 11 (0.34 s, LightEmission 0) + 6 crescents | IV.cross |
| Launch dust | ground | 5 smoke puffs flattened outward | IV.cross |
| Wind ribbon | Trail on the torso (2 studs), wind_strip | Life .16, pale air, transparency .45, only during the travel, then Clear() | IV.cross, travel length |
| Wind lines | attachment on the torso, world space | spark_streak backward, Rate 45 (22) | travel |
| Punch air | contact point | soft ring 1 → 5 | IV.crossHit (hit or miss) |
| Impact | victim | gold flare 4.8, 14 streaks along the punch, two rings across it (bright 2 → 12, dark 2.5 → 15), ground shock + dust + 5 stones, light 2.2 / 16, shake; caster or victim: 2-frame warm grade; local caster FOV +6 through the flight | Hit.Invincible (confirmed) + 0.06 s pose freeze |

### C Relentless

| Strike | Always (shape of the strike) | On a confirmed hit |
|---|---|---|
| Uppercut .35 | 4 crescents rising | gold flare + streaks + ring (power 0.5) |
| Body shot .57 | ring around the waist line | same, sound body2 |
| Elbow .79 | 4 crescents sweeping sideways | same |
| Hammerfist 1.04 | 10 streaks driven down | power 1, aimed down, ground shock + dust + 6 stones, shake, grade; 0.06 s pose freeze |

### V Unbroken

| Layer | Carrier | Key properties | Trigger |
|---|---|---|---|
| Resolve ring | chest height, horizontal | ring 1 → 7, warm gold | IV.resolve (0.30) |
| Resolve sparks + floor ring | body / ground | 10 gold sparks; dust ring 1 → 7 | IV.resolve |
| Guard glints | box on the torso | gold-white motes rising slowly, Rate 7 (4), transparency .35 → 1: lower contrast than any hit | while `Defense089Until` is ahead (3 s) |

### G Meteor Justice

| Layer | Carrier | Key properties | Trigger |
|---|---|---|---|
| Take-off blast | ground under him | dust ring 2 → 12, 6 stones, flat smoke, boom ring overhead | IV.up |
| Climb ribbon | torso Trail | Life .2 | climb |
| Apex glint | his position | gold flare 3.4 | climb end |
| Landing telegraph | ground at the target | dust ring opening to the strike's 13-stud radius over the dive, transparency .75 → .55 | IV.dive |
| Dive pressure | attachment ahead of his fists | rings shed back along the dive, Rate 12; wind lines; hot-pale ribbon | dive |
| Crater strike | impact point | gold flare 9, ground shock to 28, dust ring, smoke 14, stones 14, cracks 1.4 s, thin bright ring to 30 (+0.05), dust column, 14 gold sparks, light 2.6 / 26, shake; viewers within 30 studs get a 2-frame warm grade | IV.meteor + 0.06 s pose freeze |

### Q Air Brake

| Layer | Carrier | Key properties | Trigger |
|---|---|---|---|
| Launch boom (small) | start | 0.7-scale boom | IV.brake |
| Ribbon + wind | torso | Trail Life .14; wind lines for the first 75 % | travel |
| Brake push | in front of the chest | 8 crescents thrown forward and out, soft ring 1 → 6 across the line, ground puffs | IV.brake + travel − 0.14 s |

### M1

The generic VFX181 M1 slash arcs and hit layer stay for hits 1–3. The overhand (hit 4) adds a gold hit accent aimed slightly down and a soft air ring on a confirmed hit.

## Sounds (existing Sound135 bank)

sonicBoom (launches; quieter and higher on Air Brake) · air2 (punch air, brake) · cracky / cracky2 / punch2 / body2 / whomp2 (hits) · powerUp (Unbroken) · whomp + quakeDebris (crater). No new audio.

## Performance budget

Shared with Goku (one cap for the kit): 240 carriers, ≤ 3 lights (Brightness ≤ 3, Range ≤ 30), nothing beyond 230 studs, everything gone ≤ 1.6 s after its moment, Rates and bursts halved on ReducedFlashes or low graphics. Estimated peaks: Meteor crater about 180 particles, Flying Cross hit about 90. Not profiled yet (no Play).

## Files and kill switch

Same as [Goku 324j](../Goku/Upgrade%20324.md#files): `HeroMotion324J`, `InvincibleClips324`, `HeroFX324J`, `SSS.Kit324J`, one-line hooks in RosterMotion, FX135Client, Rework116 and CombatFX090. **Kill switch:** `HeroMotion324J` attribute `Invincible = false` returns his old poses, server visuals and effects on the next cast.

## Studio install 324j

Installed with Goku's kit on 2026-10-24 (Edit mode, not saved): same modules, hooks, backups and tests, see [Goku 324j: Studio install](../Goku/Upgrade%20324.md#studio-install-324j-2026-10-24-edit-mode-not-saved). Invincible M1 contact offsets against the windup: -0.004 to +0.024 s. Preview stills of the Flying Cross hit and the Meteor crater are in [Media/Kit 324j](../Media/Kit%20324j).

## Play-test checklist

- **M1:** four hits on a bot, standing and while moving. Expect: jab, cross, rising hook, overhand, each fully out on the damage number; legs swing as counterweights, no foot planting.
- **X:** Flying Cross a bot 15 studs away, then into empty air. Expect: coil, a bright ring with a darker ring behind him at launch, a flat flying pose with a wind ribbon, the cross lands with a gold flash and rings across the punch and a tiny freeze; the miss only puffs air.
- **C:** Relentless a bot. Expect: four different strikes (uppercut, body shot, sideways arm smash, overhead hammerfist), the last slamming dust off the ground.
- **V:** Unbroken after taking damage. Expect: a hunch, then the chest lifts with a gold ring; faint gold glints for the 3 s guard only.
- **G:** Meteor Justice at a bot. Expect: take-off blast, climb, a glint at the apex, a dust ring opening on the target, a head-first dive with pressure rings, a crater strike with dust, stones and a kneeling slam; the arena is clean about 1.5 s later.
- **Q:** Air Brake toward the crosshair. Expect: a small boom, a flat-out burst, then a visible brake with arms thrown forward and air pushed out.
- **Kill switch:** `Invincible = false`. Expect: the old visuals and poses on the next cast.

## Rework 324p (2026-10-24): new moves

> Owner: "rework and make new moves for invincible, better animations, and vfx".

A gameplay rework, not a re-skin. Each slot has its own role, and flight sits at the centre of the kit. Feel reference: The Strongest Battlegrounds.

Show beats, Roblox-safe and without blood:
- supersonic punches;
- grab-and-fly-into-the-ground slams;
- a "Think, Mark!" rush that drags the enemy along;
- a sonic-boom clap;
- a Viltrumite rapid barrage;
- an "I'm still standing" second wind.

Status: integrated candidate (Studio Edit, not saved). The Edit-mode stub tests pass; nothing has run in Play.

### The kit

| Key | Move | Role | What it does (server, SSS.Kit324J `P.*`) | Damage | Cooldown (raw) |
|---|---|---|---|---|---|
| M1 | Viltrumite brawler chain | combo base | lead jab, driving cross, low body hook, double-axe hammer finisher (SpiderCombat owns the hits) | unchanged | unchanged |
| X | **Sonic Clap** | ranged / zoning | at 0.22 s a clap; the shockwave travels 110 studs/s through a 30-stud, 38° cone; each target is hit once and blasted 46 studs/s away (+12 up) | 18 | 10 |
| C | **Viltrumite Barrage** | combo starter / extender | flies into the enemy in front (16 studs; else 8 forward), 8 rapid straights every 0.09 s from 0.26 s, each dragging the target about 1 stud while he presses forward, then a rising hook at 1.00 s that launches them (48 away, 22 up) | 8 × 2.5 + 10 = 30 | 13 |
| V | **Still Standing** | counter + second wind | a 0.75 s counter window (`W.Counters`: the next hit on him is negated). Countered: heal 6, fly to the attacker (≤ 24 studs), launching uppercut. Not countered: second wind, heal 12 and 30 % less damage for 2.5 s | 20 (counter) | 18 |
| G | **Ground Zero** | grab payoff; the only knockdown | grabs the enemy in front (≤ 14 studs), carries them 20 studs up, flips and dives, driving them into the ground; 14 to anyone else within 9. No one in reach: a solo dive onto the aim (≤ 30 studs), 36 in 11 studs. Knockdown 2.2–2.4 s | 8 + 40 = 48 (solo 36) | 25 |
| Q | **Supersonic Burst** | mobility (the special) | breaks the sound barrier 36 studs along the 3D aim (stops short of walls), then brakes. Movement only, no damage (owner Q-dash rule) | 0 | Q dash rules |

**Owner rules kept:**
- Only G knocks down or stuns. X, C and V use launches and drags (velocity) with no control lock; the counter negates one hit and doesn't stun.
- Victims' hit reactions are the Anim323 hit-pack layers, driven by the same Hit events.
- Heavy contacts add the cosmetic 0.06 s pose freeze.

### Damage budget (owner: about equal to today's per cooldown cycle)

The table uses raw catalog cooldowns. CooldownScale214 (×1.38) and HeroPower323 (×1.071) apply equally to both kits, so the comparison holds.

| | X | C | V | G | Total / s |
|---|---|---|---|---|---|
| 324j (before) | 27 / 9 = 3.00 | 30 / 14 = 2.14 | 0 (heal 16) / 20 = 0 | 40 / 25 = 1.60 | **6.74** |
| 324p (now) | 18 / 10 = 1.80 | 30 / 13 = 2.31 | 20 × 0.5 (counter lands about half the time) / 18 = 0.56 | 48 / 25 = 1.92 | **6.59** (98 %) |

Sustain:
- 324j: heals 16 every 20 s, plus a 0.65 guard for 3 s.
- 324p: every 18 s, heals 6 on a counter, or 12 plus a 0.7 guard for 2.5 s.

### Animation (Blender, `kit324j.py`; clips in `InvincibleClips324` next to the 324j ones)

All authored on his hover posture (Root +0.32). Strikes snap in 2–3 frames at 30 fps (4–6 at 60) with 1–2 frame holds and no dead holds.

| Clip | Beats (s) | Bake checks |
|---|---|---|
| Inv324p_M1–M4 (.46 / .49 / .54 / .65) | jab (torso turns into the left shoulder) .17 · cross .18 · body hook dipping low .20 · double-axe hammer from overhead .25 | contacts at the CombatTiming324 windup within 0.010 s; max step 49–64°; witness 0.05–0.22 |
| Inv324p_Clap (.8) | arms flung wide and back .13–.16, palms slam together .22, recoil .30 | max step 96° (the clap frame) |
| Inv324p_Barrage (1.35) | coil .10, flat-out dash .14–.22, 8 alternating straights from .26 every .09, loaded hook 1.00 | 22 steps over 30° (the barrage itself) |
| Inv324p_Counter (1.2) | crossed-arm brace .13, holds with a breath to .75, second-wind pop .84 | |
| Inv324p_CounterHit (.55) | dip .08, uppercut .14, hold .22 | witness 0.07 |
| Inv324p_Slam (2.0) | lunge .12, grab .20, rocket up .20–.58, flip .68, head-first dive .76–1.06, fists to the floor 1.11, kneeling slam 1.22–1.45 | floor-clamped kneel |
| Inv324p_Burst (.7) | coil, flat out with one fist forward .15–.38, brake .46 | |

### VFX (non-mesh, `HeroFX324J`, cues `IV.*`)

| Move | Layers |
|---|---|
| X | gold flash between the palms; a sonic boom (bright ring + dark rim + shock ring) opening down the cone; rings flying forward at the wave's speed; 16 air blades fanning out; a dust wave rolling along the ground at 110 studs/s; light, shake, FOV kick for the caster; on each body hit, air bursting off it |
| C | take-off boom + ribbon; fist blur (streaks off both shoulders) through the barrage; a flash and air ring on every punch; the launch: an upward streak burst, bright + dark rings, gold flash, dust and stones |
| V | brace: slow gold pulses and dust pressed out of the ground. Counter: gold flash and ring where he stood, ribbon to the attacker; the uppercut's launch column of streaks, rings and dust. Second wind: gold flash, ring, rising sparks, then faint glints while guarded |
| G | grab impact; take-off blast, climb ribbon, apex glint (shared with 324j); landing telegraph; dive pressure rings; a crater bigger than 324j's: glow shell, shock and dust rings to 28–36, cracks, 14 + 10 stones, dust column, sparks, grade |
| Q | boom where he breaks through, long ribbon and wind for the flight, brake puff at the end |

**Budget:** inside the kit cap: 240 carriers, ≤ 3 lights, 230-stud cull, everything gone within 1.6 s. Peak is about 160 particles (the Ground Zero crater). Every Rate and burst is halved on reduced effects.

### Kill switch and files

- **Kill switch:** `HeroMotion324J` attribute **`Invincible324p` = false** gives back today's 324j kit.
  - The handlers swap at once.
  - The catalog (names, cooldowns, poses, M1 names) swaps on the next server start or client join, because ExpansionCatalog089 reads the switch once when first required. The bot profile (BotProfiles155) and card colours (AbilityKind192) work the same way.
  - `Invincible = false` still returns the original 089 kit.
- **Changed** (backups `UltimateBackups/*_pre324p`):
  - `HeroMotion324J`: the 324p M1 names.
  - `InvincibleClips324`: +10 clips.
  - `HeroFX324J`: +11 cues and the 324p hit accents.
  - `SSS.Kit324J`: +`P.*`.
  - `ExpansionCatalog089`: the `Invincible324p` entry and the switch shim; every other hero's JSON is untouched.
  - `BotProfiles155` (backup `_pre324p`): Invincible's bot profile follows the switch, the same way as Dexter's 324n entry.
    - On: `r28 m10 d12 a14 g36`. X Clap is cast inside its 30-stud cone. C Barrage is cast within 9 studs. V Counter is cast only when an enemy within 12 is about to swing. G Ground Zero is cast within 14. Q burst sets a 36-stud gap-close dash.
    - Off: the 324j `g26 m10 b26 g26 e12`.
  - `AbilityKind192` (backup `_pre324p`): Invincible's card colours follow the switch. X was already ranged (blue) in 324j and stays that way. G goes from ranged to close up (red), because Ground Zero is a 14-stud grab. C and V stay close up.
- **Left as they were:**
  - DuelCatalog158 (duel mode).

### Tests (Edit, stubs; `game/test_inv324p.lua`, `test_server324j.lua`, `test_motion324j.lua`)

- **X:** 18 damage, no knockdown, the target pushed (0, 12, -46).
- **C:** 30 damage, no knockdown; cues dash, barrage, barrageEnd.
- **V uncountered:** heal and Defense089 0.7 for 2.5 s.
- **V countered:** 20 damage, no knockdown, counter slot cleared.
- **G with a grab:** 8 + 40 damage, carry then release, 1 knockdown.
- **G with no target:** the solo dive and its cues.
- **Q:** no damage.
- **Kill switch:** `Invincible324p = false` runs the 324j wrap. The catalog gives the 324p entry when on and the 324j entry when off.
- **Earlier tests:** the 324j and Goku tests still pass.
- **M1 contract:** all 4 new M1s land within 0.010 s of the windup.
- **Preview stills** (slowed): [Studio 11–14](../Media/Kit%20324j). The barrage's per-punch flashes can't be caught in a still, because the harness schedules them in real time.

### Not verified

Nothing has run in Play. Still unchecked:
- the velocity launches and drags on real players (set the same way R.Knock sets them);
- the Ground Zero carry over uneven ground and near walls;
- the counter against the M1 chain and against projectiles;
- the barrage keeping contact on a moving target;
- bot usage in real fights. In Edit, the new profile was run through ArenaBotBrain's scoring:
  - X scores at 4–25 studs and not at 32.
  - C scores at 4–8 studs and not from 12 on.
  - V scores only when an attack is incoming, within 12 studs.
  - G scores at 4–12 studs and not from 16 on.
  - The brain lowers every ability's score while an M1 string is at hit 1–2. So "C right after a hit" can only mean between strings or from hit 3 on; a profile cannot say more than that.

### Play-test checklist (324p)

1. **M1:** four hits on a bot. Expect a jab, a cross, a low body hook and an overhead hammer, each fully out on the damage number.
2. **X:** clap at a group 10–25 studs away, inside and outside the cone. Inside: 18 and blasted away by an air boom with rings and a dust wave. Outside: untouched.
3. **C:** right after an M1 chain, press C at a bot. He flies in, lands 8 punches that push the bot along, then launches it with a hook. 30 total, no knockdown.
4. **V:** press V and let a bot hit you inside 0.75 s. The hit does nothing, then he flies in and uppercuts the bot into the air. Press V with nobody attacking: a gold second wind, heal 12, less damage taken for 2.5 s.
5. **G:** at a bot within 14 studs: grab, rocket up, dive and crater; 48 and a knockdown. With nobody near: a dive onto the crosshair.
6. **Q:** burst toward the crosshair, including up into the air. No damage; he stops short of walls.
7. **Kill switch:** set `Invincible324p = false` and start a new server. Expect the 324j kit back: Flying Cross, Relentless, Unbroken, Meteor Justice, Air Brake. Also expect the 324j bot profile, with the G card blue again.
8. **Bots and cards:** fight an Invincible bot. It should clap from range, barrage up close, counter your swings and grab within about 14 studs. On your HUD, the X card is blue and the C, V and G cards are red.
