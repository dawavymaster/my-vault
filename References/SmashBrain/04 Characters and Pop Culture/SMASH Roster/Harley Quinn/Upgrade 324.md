---
title: "Harley Quinn: Upgrade 324"
tags: [hero, harley-quinn, upgrade-324, animation, vfx, props]
date: 2026-10-24
status: 324i + Rework 324m applied in Studio Edit mode (not saved, not play-tested)
---
# Harley Quinn: Upgrade 324

> Owner: "Improve Harley Quinns other moves except for G, use blender to make better models."

**Scope:**
- Every move except **G Mallet Mayhem** (untouched: server, clip `HQN135Mayhem`, cues `HQN.mayhem` / `HQN.smash*`, and the giant mallet).
- Her idle hold (pass 324h, the animation agent's) is untouched too.
- Coordinator, 2026-10-24: 324h dropped the RPG Greatsword set for her. She keeps her own M1 chain. The mallet is welded to the right fist and points straight along the forearm. Fixing the leftover clip of the mallet through her right leg in the Q pose (`HQN135Spring`) is mine.

Related: [Harley Quinn](../Harley%20Quinn.md) · [Rick Grimes upgrade 324](../Rick%20Grimes/Upgrade%20324.md) · [Animations 323](../../../02%20R6%20Animation/SMASH%20Production/Animations%20323.md) · [VFX pipeline](../../../03%20VFX/SMASH%20Production/VFX%20pipeline.md)

## Where her kit lives today

| Piece | Source |
|---|---|
| Catalog | `RS.SpiderCombat.Catalog135L` `K.HarleyQuinn`. M1 durations `.46 .5 .56 .8`, contacts `.19 .21 .25 .4` (these are her `CombatTiming324` windups, since catalog heroes read their m1 contacts), damage 9. Abilities: Zip / Q 0.85 s, Arachnid / X 1.15 s @ .5, Tornado / C 0.8 s @ .3, Pull / V 1.2 s @ .3 / .55 / .8, Aerial / G 3 s. |
| Server | `SSS.Pack135L` `HQ.Zip / Arachnid / Tornado / Pull / Aerial` (on Kit135). |
| Clips | `RS.SpiderCombat.Motion135L` (MotionKit135, W-joint mallet aims). M1 currently comes from `M1Motion310`'s "heavy" family generator. `Anim323` (324h) gives her the Melee Idle 1 ready hold. |
| Cues | `RS.SpiderCombat.Cues135L` (`HQN.*`), with many part-built pieces: `pow` spikes, `F.slash / sphere / dome / shock / ring`, gift box, spring coils and glove built from Parts. |
| Mallet | `SSS.Wardrobe157` `weapon=="hammer"`: `MalletHandle157` (motor `Articulated157`, PoseKey `Weapon`), `MalletHead`, two `MalletRim`. G hides exactly those names and rides the handle. |
| Balance | `HeroPower323`: `HarleyQuinn={hp=200, dmg=.98}`. |

## Design per move

Raw damage, timings and cooldowns are unchanged unless stated, so HeroPower323's normalisation still holds.

### M1, four mallet swings (9 per hit; finisher ×1.25 from CombatTiming324)
Same durations and contacts, so `CombatTiming324` needs no change. New authored clips (`HarleyQuinn135M1-4`) land the mallet head on the windup:

1. **Forehand** (0.46 s, contact 0.19): winds out to her right, then hips and chest open and the mallet sweeps flat across in 7 frames (60 fps), braking past her left.
2. **Backhand** (0.50 s, contact 0.21): the same the other way.
3. **Overhead bonk** (0.56 s, contact 0.25): up on her toes with the mallet straight overhead in both hands, then the whole body folds into the bonk (hips sink per the crouch standard) with a little bounce. The forearm rolls 90° so a striking face, not the barrel side, lands.
4. **"Batter up" finisher** (0.80 s, contact 0.40): drops low with the mallet trailing behind her right foot (its head scrapes the floor by about 0.1 stud, so sparks are drawn there), drives up through the hips, scoops under the chin, follows through overhead and leans back to watch.

**VFX (Cues324 M1 hook; non-mesh):**
- a Trail on two Attachments at the mallet head's ends (pink → blue, 0.12 s life), on only during the swing;
- at the hit: a star-burst particle, a 6-particle confetti pop and a flat "bonk" ring of particles;
- finisher: extra streak particles along the launch, plus sparks where the head scrapes the floor at 0.14–0.30 s.

### Q Springboard (gameplay unchanged: 14 studs, untouchable for the first 0.3 s, Dash191 "move")
- **New clip `HQN135Spring` (0.85 s):** the arms swing down then up (0.18 s), then a one-handed back-handspring (left hand down at 0.30, feet at 0.46), straight into a tucked back flip (0.46–0.74) and a stuck landing.
- **The leg-clip fix:** the mallet arm is held straight out to her right side throughout, along the flip's own axis. Measured: zero mallet penetration into the body over all 26 frames (the old pose swung it through her right leg), and at least 0.04 studs of floor clearance.
- Every frame is grounded on its lowest part, so the handstand really stands on the hand.
- **VFX:** the leg Trails stay. The part-built hop ring becomes a flat particle ring, plus a dust puff at the hand plant (0.30) and the foot plant (0.46).

### X Goodnight! (28, contact 0.50, 1.15 s, cooldown 11)
- **Gameplay:** unchanged, including the launch. `KnockdownGuard206` still decides what a non-G knock may do.
- **New clip (batter's swing):**
  - both hands on the handle, the mallet cocked over her right shoulder; the lead leg lifts as she coils (free leg 0.12–0.44);
  - she strides and plants (0.43); the hips open, then the shoulders, and the mallet comes through flat (0.43 → 0.50, 4 frames at 60 fps);
  - it wraps round over her left shoulder (0.72) and she leans back with a hip-pop to admire it.
- **VFX:** all non-mesh, replacing `F.slash`, `F.sphere`, `F.dome` and the part-spike `pow`:
  - wind-up: pink sparkle particles gather on the mallet head (0.16–0.43);
  - swing: a wide Trail on the head (0.43–0.62);
  - hit: a star-burst particle, streak particles along the launch, a flat shock ring of particles, a confetti pop, the dizzy stars, and the existing home-run star trail on the victim.

### C Jack-in-the-Box (24, launch; cooldown 13)
- **Gameplay:** unchanged.
- **Clip `HQN135Box` (0.80 s):** the left hand leaves the handle (0.06), she bobs down and swings the box underhand from behind her left hip, it leaves the hand at **0.30** as she pops up onto her toes, then a two-beat wave.
- **Props (Blender):**
  - a gift box: body, ribbon, a lid that flies off, a bow, a crank and a knob;
  - a real coil spring, stretched by scaling its height;
  - a boxing glove: mitt and cuff.
  - These replace the part-built box, coils and ball glove. The cue's motion (toss arc, squash, crank turn, lid toss, spring overshoot) stays as authored in Cues135L, just driving the meshes.
- **VFX:**
  - the trigger zone becomes a 16-segment Beam circle on the floor (a non-mesh ring);
  - ticking: a gold sparkle each 0.5 s;
  - pop: confetti, candy smoke, a star-burst and the streak particles.

### V Cartwheel Bombs (8 × 3, cooldown 15)
- **Gameplay:** unchanged.
- **New clip `HQN135Cartwheel` (1.2 s):** she turns side-on, then two cartwheels (0.15–0.95). Every frame is grounded on its lowest part. The mallet is held straight out from her chest like an axle (along the roll axis), so it never sweeps into her legs (0 penetration). It just grazes the floor at the lowest point of each wheel (0.0 clearance). Then a stuck landing and a "ta-da" with the mallet up (1.05).
- **Props:** the cherry bomb (a glossy red body, a green fuse) replaces the part ball, stem and tip.
- **VFX:**
  - fuse: spark particles on an Attachment at the fuse tip, plus a PointLight (≤ 3);
  - pop: a particle explosion (core flash, pink / blue smoke, confetti, a star);
  - the part-built `boom` is not used.

### G Mallet Mayhem
**Untouched.** Clip, server and cues are unchanged. The new mallet keeps the names `MalletHandle157`, `MalletHead` and `MalletRim` (the face caps are renamed `MalletRim` on import), so G still hides it and still rides the giant mallet on the handle.

## Props (Blender, `RobloxGames/Blender/Heroes324`)

- **Build script:** `props/props324.py`.
- **FBX:** `HarleyQuinn/Harley324_Props.fbx`. Manifest: `HarleyQuinn/Harley324_Props_manifest.json`.
- **Review renders:** `review/Mallet_*`, `Box_*`, `Spring_*`, `Glove_*`, `Cherry_*`, `sheet1.png`, `sheet2.png`.

| MeshPart | Tris | Material / colour | Notes |
|---|---|---|---|
| `MalletHandle157` | 2,016 | SmoothPlastic 30,26,32 (lacquer) | pommel knob, ridged grip wrap, collar; the origin is the fist and the shaft runs along −Y into the head |
| `MalletHead` | 672 | SmoothPlastic 255,87,162 (HQ pink) | barrel with a slight bulge; centre (0, −2.3, 0), axis = arm X (the old fit) |
| `MalletRim` | 3,920 | Metal 255,205,80 (gold) | 4 bands with 20 rivets |
| `MalletRimFace` → rename `MalletRim` | 856 | SmoothPlastic 70,170,255 (HQ blue) | domed face caps with a raised four-point diamond (her motif; no lettering) |
| `HQ324_Box_Body / Ribbon / Lid / Bow / Crank / Knob` | 2,300 total | pink / gold / blue / gold / chrome / red | same footprint as the old box (1.5 × 1.3 × 1.5) |
| `HQ324_Spring` | 5,056 | Metal 205,210,218 | 9 turns, unit height (scale Y to stretch) |
| `HQ324_Glove_Mitt`, `HQ324_Glove_Cuff` | 6,162 + 320 | red 226,40,60 / white | sculpted mitt with a thumb; points up (+Y) |
| `HQ324_Cherry_Body`, `HQ324_Cherry_Fuse` | 1,088 + 76 | red / green | 0.96 diameter |

- **Total:** 22,466 triangles; no textures; box-projected UVs.
- **Mallet frame (arm space):** the origin is the closed fist. It attaches where the old motor did: `Articulated157` C0 `CFrame.new(0, -.95, 0)`, C1 identity, with the head, rim and face welded to the handle. The **W = identity** hold is therefore exactly the 324h "straight along the forearm" grip; the weld is not changed.

## Animation data (offline)

- **Script:** `Blender/Heroes324/kit/hero324_kit.py`. Data: `kit/out/Kit324Clips.lua`. Report: `kit/out/kit_report.json`.
- **Review:** `kit/review324.py` renders the baked rows on an R6 rig with the real mallet mesh attached. Sheets: `review/anim/HarleyQuinn135M1-4_sheet.png` and `HQN135*_sheet.png`.
- **Mallet check:** the mallet is sampled every 0.2 studs along the shaft and tested against the torso, legs and head: **0 penetration in every clip**.

| Clip | Length | Contact | Mallet floor clearance | Max step | Sole drift | Notes |
|---|---|---|---|---|---|---|
| `HarleyQuinn135M1` | 0.46 | .19 | 0.66 | 44° | 0.001 | |
| `HarleyQuinn135M2` | 0.50 | .21 | 0.66 | 49° | 0.049 | a left-foot corner dips 0.14 below the floor at the follow-through |
| `HarleyQuinn135M3` | 0.56 | .25 | 0.66 | 58° | 0.001 | |
| `HarleyQuinn135M4` | 0.80 | .40 | −0.12 (scrape) | 51° | 0.038 | a left-foot corner dips 0.12 during the low load |
| `HQN135Goodnight` | 1.15 | .50 | 0.66 | 66° | 0.001 | free lead leg .12–.44 |
| `HQN135Box` | 0.80 | release .30 | 0.20 | 58° | 0.001 | |
| `HQN135Cartwheel` | 1.20 | bombs .30 / .55 / .80 | 0.00 | 83° (whole-body roll) | 0.001 | |
| `HQN135Spring` | 0.85 | hands .30, feet .46 | 0.04 | 77° (flip) | 0.000 | the leg-clip fix |

**Runtime notes:**
- `Motion324` sets the `Weapon` joint to identity whenever it plays one of these clips, so Motion135L's per-key mallet aims don't fight the forearm grip.
- G's `HQN135Mayhem` and the idle are not wrapped.

## Reference receipt

- **Existing authored Harley tracks** (`Motion135L`, read): her beats (forehand / backhand / chop / pirouette, a batter's swing that wraps the left shoulder, an underhand toss, a cartwheel, a back-handspring into a tuck). Kept as the character's vocabulary, re-timed and re-posed to the forearm grip.
- **Kick / strike sheet** `WAvVdlrHAKA-kick-sheet-00.jpg` (viewed): impact layering (a spark core, streaks along the launch, embers), the anticipation-to-snap ratio, and the recovery set-down.
- **Injustice 2 frames sheet** (viewed): weighty, readable key poses.
- **Limits:** sampled stills only, no continuous footage review. No Harley-specific footage exists in the vault.

## Staged code (Phase 2)

All of it sits behind the `Harley` attribute on `RS.SpiderCombat.Kit324Clips`.

1. `Motion324`: her M1 and Q / X / C / V clips (shared with Rick).
2. **No server change.** Her gameplay is unchanged, so `Pack135L` is not edited. The new visuals replace the client handlers of the same cue names.
3. `Cues324`: wraps `HQN.spring / springHop / springLand / goodnight / bonk / boxWind / box / boxGone / pop / glove / cartwheel / cherry / cherryPop`, her M1 swing hook and her hit reaction. When the switch is off, or the streamed assets are missing, Cues135L's own handler runs. G's cues are not wrapped.
4. `SSS.Wardrobe157` (the `hammer` branch only): with the switch on and the assets present, the mallet is built from the four MeshParts with the same names and motor.
5. Assets: `ServerStorage.OnDemand310.Harley324Assets`, plus `AssetStreaming310.Folders.HarleyQuinn = {"Harley324Assets"}`.

## Phase 2: applied in Studio (Edit mode, 2026-10-24, not saved)

Main's go came with approval for the shared-script touches. Nothing was played, saved, published or uploaded.

**New:**
- `RS.SpiderCombat.Kit324Clips` (the 13 clips; attributes `Rick=true`, `Harley=true` are the kill switches).
- `RS.SpiderCombat.Motion324`, `RS.SpiderCombat.Cues324`, `SSS.Rick324`.
- Empty asset folders `ServerStorage.OnDemand310.Rick324Assets` / `Harley324Assets`, which wait for the Import 3D.

**Patched** (each anchor checked unique, each patched source compiled before writing; backups in `ServerStorage.UltimateBackups` as `<Name>_pre324i`):
- `RosterMotion`: the Motion324 install line after Anim323.
- `Rework116D`: `Rick324.Extend(RG, R, H)` before `W.Heroes.RickGrimes=RG`.
- `Cues135L`: the `Cues324.Merge(M)` lines before `return M`.
- `Costume084`: Rick's sidearm becomes the Blender revolver when the switch is on and the meshes exist.
- `Wardrobe157`: the mallet becomes the Blender meshes, with the old handle kept as the invisible motor grip `MalletGrip324`.
- `CatalogTuning097`: Rick's X / C / V / G names, timings and texts, read at boot behind the switch.
- `AssetStreaming310`: `HarleyQuinn={"Harley324Assets"}` merged next to today's Dexter and Spider entries.

**Fallback:** if the asset folders are missing or empty, Costume084 and Wardrobe157 keep the old props and the Harley cues fall back to Cues135L's part-built props. The animations, Rick's server moves and all the non-mesh VFX are live now.

**Edit harness** (fresh clones in a nil-parented folder; no Play):
- Motion324: 13 clips decode with 0 non-finite values. Harley M1 is overridden with Weapon = identity; `HQN135Mayhem` (G) and other heroes pass through; switch off passes through.
- Rick324: with the switch on, RG answers X / C / V / G. Off, X / C / V are nil (so NewHeroes084 runs) and G is the old Last Stand. Back on, they return.
- Cues324: the merge wraps the HQN cues and the M1 / Hit hooks and chains Init; switch off calls the old spring cue and the old M1; G's cues are untouched; Rick's RG4 cues and watchers are present.
- CatalogTuning097 on a stub catalog: switch on gives the new texts and timings, off gives the exact old ones.
- AssetStreaming310 Folders parse: 40 keys; Harley, Dexter and Spider (255 + 323) all present.

**Meshes imported and installed (2026-10-24, same session):**
- Main ran Import 3D. The importer brought everything in at ×100 and turned each mesh 180° about Y: Rick's revolver steel landed on the +Z side of the grip and the rag's X came in mirrored.
- All 25 MeshParts are now in `ServerStorage.OnDemand310.Rick324Assets` (10) and `Harley324Assets` (15). Each has its manifest size, Roblox material, colour, transparency and reflectance, plus CollisionFidelity Box and Anchored / CanCollide off.
- Each also carries:
  - attribute `Local324 = CFrame.new(manifest centre) * Angles(0, π, 0)`, its frame relative to the grip / prop origin (this undoes the importer's yaw);
  - `Size324`;
  - `RobloxName324 = "MalletRim"` on `MalletRimFace`.
- The thrown bottle's clones now keep their layout (`Local324` with the pivot at the bottle's origin). This was fixed in `SSS.Rick324` after the import showed all three parts would otherwise collapse onto one point.

**Weld test (Edit):** the exact installed Wardrobe157 and Costume084 snippet text was run on a temporary R6 rig, `Workspace.Weld324Test`, which was removed afterwards. Workspace is clean.
- **Mallet:**
  - the old handle became the invisible `MalletGrip324` and keeps the `Articulated157` motor (the W joint);
  - the four meshes are named `MalletHandle157`, `MalletHead` and `MalletRim` ×2 and are welded to the grip;
  - the MalletHead centre lands at arm (0, −3.25, 0), as designed.
- **Revolver:** the three meshes replace the sidearm and land exactly on `GUN_BASE * Local324` (0.0000 error).
- **Orientation:** an Edit screen capture with both arms raised forward shows the barrel pointing forward out of the fist, the front sight on top at the muzzle and the hammer back by the hand. The hatchet's edge faces down (correct for the bottom of an overhead chop). So the 180° correction is right.

**Not verified yet:** anything that needs a running server or client (damage, routing in a live cast, cue visuals, prop welds). Those are on the play-test checklist above.

## Owner play-test checklist (after Phase 2)
1. **M1:** a full chain on a bot. Expect forehand, backhand, overhead bonk and a scooping finisher. The mallet face lands as the hit registers, with a pink / blue trail and a star pop.
2. **Q:** springboard backwards and sideways. Expect a handspring on one hand into a tucked flip, with the mallet out to her right. It never passes through her leg.
3. **X:** Goodnight! on a bot. Expect the leg-lift coil, a flat 4-frame swing, the wrap over the shoulder and the bot flying with streaks and confetti.
4. **C:** a box with a ribbon and a crank lands, ticks and pops; a real spring and glove punch up; the lid flies off.
5. **V:** two cartwheels; cherry bombs with sparking fuses pop behind her.
6. **G:** unchanged. The giant mallet still appears, and the new small mallet hides while it is out.
7. **Idle:** unchanged (mallet low in front).
8. **Kill switch:** `Kit324Clips` attribute `Harley=false`. Expect the old moves at once (the mallet model swaps on the next respawn).
9. Afterwards press **Ctrl+S**, then **Publish**.

## Rework 324m: gameplay rework (2026-10-24, applied in Studio Edit mode, not saved, not play-tested)

> Owner: "REwork the movesets of Dexter and Rick please. Make them better, same with Harley."

**Scope:**
- **G Mallet Mayhem:** left exactly as it is (earlier owner rule).
- **Q Springboard:** stays a no-damage movement dash (owner Q rule), with the 324i clip.
- **M1:** the four 324i mallet swings stay. Her M1 numbers and the 4th-hit finisher belong to `CombatTiming324` / ExpansionCombat, which this pass may not edit. Her M1 identity comes from X linking off the chain (below).
- **Knockdown and stun** stay G-only (KnockdownGuard206): launches, a slam-down, slows and a counter only.

### What each move does now

| Key | 324i (before) | 324m (now) | Role | Why it is better |
|---|---|---|---|---|
| X | Goodnight!: a 0.5 s wind-up, 28, sends them flying | **Batter Up!**: a 0.22 s low scoop that links off the M1 chain and catches airborne targets (height 9): **12** and a launch. If it lands, she springs up after them (0.34 s) and spikes them back down (**16**, a slam and a 1 s slow, 0.56 s). A whiff recovers at 0.7 s. | combo starter / extender | Goodnight! was a slow combo ender with a long wind-up. Batter Up! is a fast M1 follow-up with an air juggle and a mallet bounce. |
| C | Jack-in-the-Box: a static trap, pops within 5 | **Surprise Package**: lobs the gift box up to 26 studs. It arms, then **hops toward the nearest enemy within 14 studs** every 0.45 s; within 5 studs (or after 5 s) it pops: **24** within 7 studs and a launch (which X can catch). | zoning trap + setup | The trap now hunts, so it forces movement and covers space, and its launch sets up Batter Up!. |
| V | Cartwheel Bombs: a cartwheel dropping three 8-damage bombs | **Tease!**: she blows a kiss. Any hit from the front between 0.10 and 0.75 s is cancelled; she cartwheels behind the attacker (untouchable 0.45 s) and bonks them (**16**, a 1.2 s dizzy slow) with a cherry bomb at their feet (**8**). A whiff ends in a cherry bomb tossed 10 studs ahead (**8**). | taunt-counter | It is her character (teasing and acrobatic), a real defensive option, and it still uses the cartwheel, bombs and mallet. |
| Q | Springboard | unchanged (no damage, owner rule) | mobility / escape | |
| G | Mallet Mayhem | **untouched** | payoff | |

**Combo routes it enables:**
- M1 ×3 → X Batter Up! (launch, spring, spike).
- C pops (launch) → X catches them in the air.
- V counter (dizzy slow) → M1 chain.

### Damage budget (raw; HeroPower323 ×0.98 and the ability ×0.9 apply on top, unchanged)

| Move | 324i dmg | dmg/cd | 324m dmg | dmg/cd |
|---|---|---|---|---|
| X (cd 11) | 28 | 2.545 | 12 + 16 = 28 | 2.545 |
| C (cd 13) | 24 | 1.846 | 24 | 1.846 |
| V (cd 15) | 8 × 3 = 24 | 1.600 | 16 + 8 = 24 (whiff 8) | 1.600 |
| G (cd 28, untouched) | 46 | 1.643 | 46 | 1.643 |
| **Sum** | | **7.634** | | **7.634 (±0%)** |

Cooldowns are unchanged.

### Animation (offline, `Blender/Heroes324/kit/hero324_kit.py`, section REWORK 324m)

New clips: `HQ324m_X0` (whiff, 0.7 s), `HQ324m_X` (hit: scoop, spring, spike, land; 0.9 s), `HQ324m_V` (tease; 0.9 s) and `HQ324m_VHit` (a one-wheel cartwheel round the attacker, then the bonk at 0.46 s; 0.75 s). The box toss reuses `HQN135Box`.

Checks:
- mallet penetration into her body is 0 in every new clip;
- mallet floor clearance is 0.05 or more (the scoop scrapes the floor, so sparks are drawn there);
- sole drift is 0.05 studs or less;
- review sheets are in `review/anim/HQ324m_*_sheet.png`.

### Studio (Edit mode, studio 1a7c8e00, not saved)

**New:** `SSS.Harley324` (wraps HQ.Arachnid / Tornado / Pull, hooked from `Pack135L` by one line before Poison Ivy).

**Updated:** `Kit324Clips`, `Motion324`, `Cues324` (HQ5.* cues; the gift box now follows server hops with a little arc and carries its Beam trigger ring).

**Patched:** `Catalog135L` (her 324m names and texts; read at boot; poses, durations and contacts unchanged).

**Backups:** `Pack135L_pre324m`, `Catalog135L_pre324m`, plus the shared module backups.

**Kill switches (attributes on `RS.SpiderCombat.Kit324Clips`):**
- `Harley324m=false`: Pack135L's own moves with the 324i visuals, at the next cast.
- `Harley=false`: the original visuals as well.

**Edit harness (stub Kit, stand-in character, fresh clones):**
- with 324m on, X and V run the new handlers (poses HQ324m_X0 / HQ324m_V) and C sends its cues;
- with `Harley324m=false`, Pack135L's X/C/V run;
- G and Q are not wrapped;
- the catalog shows "Batter Up! / Surprise Package / Tease!" (G "Mallet Mayhem") on, and the 324i names off;
- all 7 HQ5 cues are registered.

**Not verified (needs Play):** the launch-and-spike timing against real gravity, the box hopping, the counter trigger and the cartwheel behind the attacker, and how the VFX look.

### Owner play-test checklist (324m)
1. **X:** M1 three times, then X on a bot. Expect the scoop to launch it, Harley to spring up and spike it down (no knockdown, a slow), and a clean landing. Whiff X in the air: a short recovery.
2. **C:** throw the box near a bot. Expect it to hop toward the bot and pop: glove, launch, confetti. Then hit X while the bot is in the air.
3. **V:** let a bot punch her during the kiss. Expect a cartwheel behind it, a bonk (dizzy stars) and a cherry bomb popping at its feet. With no attack: a tossed cherry bomb.
4. **Q and G:** exactly as before (G's giant mallet; Q springboard with the mallet held out).
5. **Kill switch:** `Harley324m=false` gives the 324i moves.
6. Afterwards press **Ctrl+S**, then **Publish**.
