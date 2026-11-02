---
title: "Rick Grimes: Upgrade 324"
tags: [hero, rick-grimes, upgrade-324, animation, vfx, props]
date: 2026-10-24
status: 324i + Rework 324m applied in Studio Edit mode (not saved, not play-tested)
---
# Rick Grimes: Upgrade 324

> Owner: "Improve Rick Grimes moveset and animations and use blender for better props."

Related: [Rick Grimes](../Rick%20Grimes.md) · [Harley Quinn upgrade 324](../Harley%20Quinn/Upgrade%20324.md) · [Animations 323](../../../02%20R6%20Animation/SMASH%20Production/Animations%20323.md) · [VFX pipeline](../../../03%20VFX/SMASH%20Production/VFX%20pipeline.md) · [R6 crouches and kicks owner standard](../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)

## Where his kit lives today (read from the 2026-10-22 21:45 dump and the 323i / 324 staging copies)

| Piece | Source |
|---|---|
| Kit stats, X / C / V / Q handlers | `SSS.NewHeroes084` (`definitions.RickGrimes`, `handlers.RickGrimes`). Durations `.9 .8 .78 1.7 .55`, cooldowns `11 15 12 27 9` (Q runs as a Dash191 "move", 2 s × 1.38). |
| G Last Stand | `SSS.Rework116D` (`RG.Aerial`, through `Rework116.NewHeroOverride`). Six shots at `.32 .46 .6 .74 .88 1.08`, 8 each, the last 12 with a knock. |
| M1 | `RS.SpiderCombat.Guns135` (hold to fire: 8 per shot every 0.74 s, 6 rounds, 1.5 s reload, pose `RickGrimesPunch1-4`, reload pose `RickGrimesReload084`). `CombatTiming324.GUN` treats him as a gun hero (no swing prediction). |
| Catalog | `HeroCatalog084` JSON (no X / C / V descriptions, which is why his card says "unknown"); G text from `CatalogTuning097` `set116`. |
| Poses | `RosterMotion` (generator `actionTrack`), `BlenderClips177.RickGrimes`, `M1Motion310` (gun recoil overlay); `Anim323` GunHold (`PistolIdleB`), Throws (`RickGrimesTornado084` -> pack GrenadeThrow). |
| Revolver | `SSS.Costume084` `pistol("RickSidearm","Right Arm",true)` (BlenderVisuals086 `Rick_Revolver` when present, else part-built); G builds a second part-built `ColtPython116` in `Rework116D`. |
| VFX | Server-built parts in NewHeroes084 / Rework116 (bars, neon flashes, part sparks, a fire ParticleEmitter). No FX135 cues. |
| Balance | `HeroPower323`: `RickGrimes={hp=205, dmg=1.144, ult=.967}`. Abilities also take the global ×0.9. |

**Rule problems found:** V Survival Kick calls `knock(..., 1.2)`, which writes `KnockdownUntil` (only G may knock down; KnockdownGuard206 should already strip it). The X / C / V cards have no descriptions.

## Design per move

Damage below is the **raw** kit value. HeroPower323 (×1.144) and the ability ×0.9 apply on top, exactly as now, so every total is unchanged. No cooldown changes.

### M1: revolver (hold to fire)
- **Gameplay:** unchanged (8 per shot, 0.74 s, 6 rounds, 1.5 s reload).
- **Animation:** the shots keep the live aim layer, which aims the arms at the crosshair; a fixed clip cannot. New clip for the reload, `RickGrimesReload084`, authored at 1.5 s and scaled to the live pose length. The cylinder swings out (0.16 s), the muzzle goes up and the left palm slaps the ejector (0.38–0.42 s, the empties fall), the muzzle comes down, the left hand fetches a speed-loader from the belt and feeds it (0.88 s), twists, then flicks the cylinder shut (1.14 s) and settles.
- **VFX (cue `RG4.shot`, client, non-mesh):**
  - muzzle flash: a flare + 6 spark ParticleEmitter burst on an Attachment at the real muzzle point;
  - a 0.06 s Beam tracer from the muzzle to the hit point;
  - a barrel smoke wisp (smoke particles, Acceleration up, 0.6 s);
  - at the hit: sparks and a dust puff;
  - reload: six brass-coloured shell particles fall from the cylinder at the eject.
- **Prop:** the new revolver (below) replaces `RickSidearm`'s geometry.

### X Dead Eye (cooldown 11, unchanged)
- **Gameplay:** two aimed shots, **12 + 12** (unchanged). The cast is shorter: 0.9 → **0.7 s**, with the shots at 0.23 / 0.47 → **0.20 / 0.38**.
- **Change:** each shot now uses the G's target pick (`H.pick(ctx, 100, 10)`, leading the target 0.03 s), so "Dead Eye" earns its name. Range stays 100.
  - Balance note: the cast is 0.2 s shorter. That is a tiny uptime gain, inside HeroPower323's rounding. Its 15.0 s kit time is unchanged.
- **Animation (`Rick324_X`, 0.70 s, 21 frames):**
  - the gun hand draws first (0.08 s); the left hand meets it in a Weaver two-hand grip (0.15 s), the body bladed right and the knees soft;
  - shot 1 at 0.20: a muzzle flip of 13° that the shoulders absorb;
  - the left thumb rides up over the hammer (0.31 s);
  - shot 2 at 0.38 (16°), then he lowers to the low ready (0.58 s) and settles.
- **VFX:** the two `RG4.shot` cues, plus a brief "focus" glint (one flare particle at the eye line) at 0.15 s.

### C Incendiary Bottle (cooldown 15, unchanged)
- **Gameplay:** unchanged: an arc to the aim point (speed 48), then **10** on impact (radius 4), then a fire patch of 4 ticks × **4** (radius 5, 2 s). Total 26.
- **Animation (`Rick324_C`, 0.80 s):**
  - the left hand pulls the bottle off the belt (0.06 s); the rag is lit (0.12 s);
  - the bottle is cocked high and back as the body coils right, the lead leg lifts (free leg 0.12–0.32) and the weight sits on the back foot;
  - the whip over the top releases at **0.28 s**, the leg steps down, the arm follows through across the body, and he comes back to the low ready watching the landing.
  - The new pose name `Rick324_C` sidesteps Anim323's GrenadeThrow overlay (which keys on `RickGrimesTornado084`), so this authored throw plays as built.
- **VFX:**
  - wick: fire + ember particles on the rag Attachment while it is in the hand and in flight, plus a small orange PointLight (brightness ≤ 3);
  - the bottle flies as the real Blender mesh on the server's arc;
  - shatter: glass-shard particles (Glass-tinted spark texture), a fireball burst (core + fire + billow), a short shake;
  - fire patch: 7 fire emitters spread over the radius-5 disc (one centre, six round the edge), embers, a smoke column and a ground heat-shimmer ring made of particles. They stop emitting with the last tick and are gone 0.5 s later (owner: no lingering).
- **Props:** the bottle (glass, fuel, rag).

### V Boot & Hatchet (was Survival Kick; cooldown 12, unchanged)
- **Gameplay:** two hits instead of one, the same **22** total:
  - he lunges to a target within 10 studs (0.14 s) and push-kicks it: **8**, a short shove with no stun or knockdown;
  - he steps in and chops with the hatchet: **14**, contact 0.56, a 6.5-stud, 70° arc.
  - Duration 0.78 → **0.9 s**.
  - The knockdown the old kick asked for is gone. This follows the owner rule that only G may knock down.
- **Animation (`Rick324_V`, 0.90 s):** follows the owner kick standard.
  - Anticipation (0–0.14 s): the weight goes onto the left leg, the torso coils back, and the right knee chambers into the torso while the arms load.
  - The kick: a 4-frame push-kick to the belly with a 20° counter-lean (contact 0.26, a 2-frame hold), then re-chamber and set down (0.42).
  - The chop: the hatchet comes off the hip and up (0.48); the overhead chop lands at **0.56** (4 frames at 60 fps); a short hold in the hit, then he pulls it back.
  - Measured: support-sole drift 0.001–0.002 studs; kick witness error 0.21 studs.
- **VFX:**
  - kick: a dust puff at the support foot, plus a shock ring of flat particles and streaks at the contact;
  - chop: a short Trail on the hatchet head (steel → transparent) and a spark + dust hit burst on the cut line.
- **Props:** the hatchet (hickory handle, leather wrap, forged head, honed edge). It is drawn in the left hand from 0.40 to 0.82 s.

### G Last Stand (cooldown 27, unchanged)
- **Gameplay:** unchanged: 6 shots, 8 × 5 + **12**, the last one knocking back (G may), guard 1.5 s, a 1.25 s cast.
- **Change:** the shot times become **0.30 / 0.46 / 0.62** (deliberate) and **0.80 / 0.90 / 1.00** (fanned). The part-built second gun (`ColtPython116`) is no longer built: he fires the real revolver.
- **Animation (`Rick324_G`, 1.25 s):**
  - he plants and sinks (hips down 0.32 per the crouch standard, no leg splay) into the two-hand aim;
  - three deliberate shots;
  - then the gun drops to the hip (0.72) and the left palm fans the hammer on each of the last three shots;
  - the last shot rocks him back; he rises and lowers.
  - Recoil per shot: 12–18° muzzle flip, settling in about 0.08 s.
- **VFX:**
  - each shot: an `RG4.shot` cue;
  - the gun smoke builds up shot by shot (the wisp rate rises);
  - the last shot gets a bigger flash, a flat shock ring of particles at the muzzle, a dust kick at his feet and a camera shake for nearby players.

### Q Combat Roll
Unchanged (Dash191 "move", owner-approved).

## Props (Blender, `RobloxGames/Blender/Heroes324`)

- **Build script:** `props/props324.py`, run headless and pinned to the E-cores (`props/run.cmd props324.py`).
- **FBX:** `RickGrimes/Rick324_Props.fbx`. Manifest: `RickGrimes/Rick324_Props_manifest.json` (true Roblox-space centre and size, material, colour and triangles for each mesh).
- **Review renders:** `review/Python_*.png`, `Hatchet_*`, `Bottle_*`, `sheet0.png`, `sheet2.png`, all rendered with backface culling on.

| MeshPart | Tris | Roblox material / colour | Notes |
|---|---|---|---|
| `Rick324_Python_Steel` | 3,107 | Metal 168,172,180, refl .15 | frame, 6-flute cylinder, round barrel with a full underlug, ventilated rib (7 posts), ramp front sight, rear sight, trigger guard |
| `Rick324_Python_Dark` | 816 | Metal 48,50,56 | hammer spur, trigger, bore, 6 chamber mouths |
| `Rick324_Python_Grip` | 1,288 | Wood 104,62,36 | a big target grip with three finger grooves; no medallion, logo or lettering |
| `Rick324_Hatchet_Handle` | 432 | Wood 168,122,76 | a turned hickory handle with a flared butt |
| `Rick324_Hatchet_Wrap` | 2,784 | Leather 58,38,26 | grip wrap rings |
| `Rick324_Hatchet_Head` | 348 | Metal 70,72,78 | forged head; the thickness tapers toward the edge; eye collar |
| `Rick324_Hatchet_Edge` | 156 | Metal 200,204,210, refl .1 | honed bearded edge |
| `Rick324_Bottle_Glass` | 832 | Glass 150,92,40, transparency .35 | amber bottle, lip and shoulder |
| `Rick324_Bottle_Fuel` | 128 | SmoothPlastic 222,150,52, transparency .25 | fuel inside |
| `Rick324_Bottle_Rag` | 156 | Fabric 196,178,146 | twisted plug and hanging flap |

**Total and modelling notes:**
- 10,047 triangles over 10 MeshParts.
- Smooth shading with angle-limited hard edges.
- Box-projected UVs at 1 UV unit = 2 studs, so Roblox's material textures tile at a sensible size.
- No image textures, so the import uploads meshes only.

**Grip frames (arm space):**
- **Revolver:** modelled gun-style (barrel −Z, sights +Y), with the grip centre at (0, −.13, .17). It attaches exactly like `Costume084` does: `base = CFrame.new(0, -.86, -.08) * Angles(-90°, 0, 0)` on the Right Arm.
- **Hatchet:** origin at the centre of the fist; the handle runs along −Y from the fist and the edge faces arm +Z (down at the bottom of an overhead chop). It attaches to the Left Arm at `CFrame.new(0, -.95, 0)`.
- **Bottle:** origin at the body's centre. Left Arm `CFrame.new(0, -1.25, -.1)`.

## Animation data (offline)

- **Script:** `Blender/Heroes324/kit/hero324_kit.py`.
  - The baker is `kitcore324.py`, copied from the Spider316 / Gojo315 baker: rigid-leg solver, planted soles and contact witness.
  - Output: `kit/out/Kit324Clips.lua` (30 fps rows in HRP space, the GojoClips315 / SpiderClips316 format) and `kit/out/kit_report.json`.
- **Review:** `kit/review324.py` renders the baked rows (exactly what the game samples) on an R6 block rig with the real prop meshes attached the game's way, plus a target dummy. Sheets: `review/anim/Rick324_*_sheet.png`, `RickGrimesReload084_sheet.png`.

| Clip | Length | Contacts / events | Max joint step | Sole drift | Notes |
|---|---|---|---|---|---|
| `Rick324_X` | 0.70 | shots .20 / .38 | 51°/frame (left hand joining the grip) | 0.001 | |
| `Rick324_C` | 0.80 | release .28 | 66° (the throwing arm whipping over the top) | 0.001 | free lead leg .12–.32 |
| `Rick324_V` | 0.90 | kick .26, chop .56 | 77° (the chop) | 0.002 | kick witness 0.21 studs |
| `Rick324_G` | 1.25 | shots .30 .46 .62 .80 .90 1.00 | 40° | 0.011 | lowest corner −0.018 (a hair under the floor in the sink) |
| `RickGrimesReload084` | 1.50 (scaled) | eject .42, load .88, shut 1.14 | 62° | 0.001 | |

**Limits stated honestly:**
- These are stills rendered offline at sampled times. They are not a continuous Play-mode review.
- The shot clips (X / G) point the arms straight down the line of fire; they do not follow a high or low crosshair. The server still aims each bullet at the target.
- The left-hand joins and the chop reach 51–77° per 30 fps frame. That is the strike itself, but it needs the owner's eye in Play.

## Reference receipt

- **Kick:** `Research/.../Combat Animation Studies/Evidence/WAvVdlrHAKA-kick-sheet-00.jpg` (sampled stills, 39.5–41.4 s; viewed).
  - Taken: the knee chambers before extension; the counter-lean against the leg; the arms swing opposite; the hit spark lands at the contact point; the foot is set back down.
  - Limit: sampled stills only.
- **Injustice 2 trailer frames sheet** (`07 Game Design and Combat/SMASH Systems/Media/MVP 314/references`, viewed): weighty silhouettes and readable key poses. General style only; it shows no revolver.
- **Revolver form:** the classic six-inch target revolver silhouette (vent rib, full underlug, fluted cylinder, target grip), modelled from general knowledge. No vault image of the gun exists. It is original geometry with no marks.
- **Existing kit timing:** NewHeroes084, Rework116D and Guns135 (read).

## Staged code (Phase 2, needs Studio and main's go)

All of it sits behind kill switches: the `Rick` attribute on `RS.SpiderCombat.Kit324Clips` (both client and server read it).

1. `RS.SpiderCombat.Kit324Clips`: the clip data (new ModuleScript).
2. `RS.SpiderCombat.Motion324`: wraps `M.Sample` for Rick (`Rick324_*`, `RickGrimesReload084`) and Harley. Installed by one line at the very end of `RosterMotion`, after Anim323.
3. `SSS.Rick324`: new X / C / V / G server handlers, plugged into `Rework116D`'s `RG` table, so `NewHeroOverride` routes all four. Each handler falls back to the old one when the switch is off.
4. `RS.SpiderCombat.Cues324`: Rick's and Harley's client VFX cues, merged by two lines at the end of `Cues135L` (Harley's cue file), so FX135Client is not edited.
5. `SSS.Costume084` (Rick branch only): the new revolver MeshParts replace the sidearm geometry when the switch is on and the assets exist.
6. `CatalogTuning097`: Rick's X / C / V names and descriptions; V renamed "Boot & Hatchet".
7. Assets: the `ServerStorage.OnDemand310.Rick324Assets` folder, plus `AssetStreaming310.Folders.RickGrimes = {"Rick324Assets"}`.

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
1. **X:** shoot a bot. Expect a two-hand draw, two quick shots with a muzzle flip and flash, a tracer and a spark at the bot, about 12 a shot (before multipliers).
2. **C:** throw at the floor near a bot. Expect the lit rag in his hand, the bottle arcing, a glass and fire burst, and a fire patch about 10 studs wide that is gone within about 0.5 s of the last tick.
3. **V:** at close range, expect a chambered push-kick (the bot slides back a little, no knockdown), then a hatchet chop that lands. The hatchet shows only during the move.
4. **G:** six shots, the last three fanned from the hip; the last one knocks back with a ring of smoke; the revolver is the new model and no second gun appears.
5. **M1 reload:** empty the cylinder. Expect the swing-out, the ejected shells, the speed-loader and the flick shut.
6. **Kill switch:** set `Kit324Clips` attribute `Rick=false` mid-round. The next cast plays the old kit.
7. Afterwards press **Ctrl+S**, then **Publish**.

## Rework 324m: gameplay rework (2026-10-24, applied in Studio Edit mode, not saved, not play-tested)

> Owner: "REwork the movesets of Dexter and Rick please. Make them better, same with Harley."

**Design goal (Battlegrounds feel, The Strongest Battlegrounds as reference):**
- every move has one job;
- moves chain into each other;
- startups are readable;
- a whiff is punishable.

**What it is not allowed to break:** knockdown stays G-only. KnockdownGuard206 cancels any X/C/V knockdown or stun, so these moves use slows, a 0.34 s grab hold, short pulls and velocity launches. The owner caps grab freezes at 0.35 s.

### What each move does now

| Key | 324i (before) | 324m (now) | Role | Why it is better |
|---|---|---|---|---|
| X | Dead Eye: two picked shots, 12 + 12 | **Counter-Shot**: a hip-ready stance. Any hit from the front between 0.10 and 0.75 s is cancelled; Rick slips 3 studs right, untouchable for 0.25 s, and fires point-blank: **20**, a shove and a 1 s slow. A whiff ends in a quick hip shot (**8**) at 0.78 s. | counter | He had two "shoot them" buttons (M1 and X). Now X answers rushdown, a gunslinger's read-and-punish, and a whiff isn't wasted. |
| C | Incendiary Bottle (area fire) | **Hatchet Throw / Recall**: throws the hatchet (release 0.24 s, flies about 45 studs): **14** and a 0.8 s slow, and it sticks in whatever it hits. Press C again within 4.5 s to rip it back: **8** to anyone on its path, and an enemy it is stuck in is yanked to 3.5 studs in front of him (0.3 s hold). | ranged poke + setup | It is a poke that sets up the next move (recall pull, then V). Not recalling costs the rest of the cooldown, so it's a real decision. |
| V | Boot & Hatchet (kick + chop) | **Tackle & Pistol-Whip**: a shoulder tackle to the nearest enemy within 14 studs (else 10 studs ahead). On contact: **6** and a 0.34 s hold, a pistol-whip (**8**, 0.42 s), then a point-blank shot (**8**, 0.56 s) that launches them for air shots. A miss stumbles for 0.45 s. | grab / combo starter, gap close | It is his true combo starter and gap closer, and he finally gets a melee identity that fits the character. |
| G | Last Stand: six shots | **We Are the Walking Dead**: throws the lit bottle (**8** where it shatters, then a radius-6 fire zone for 2 s, 4 × 2.5). Then three aimed shots (**7** each, each slows 0.5 s), then the hammer fanned from the hip (**7, 7, 13**; the last one KNOCKS DOWN). A speed-loader flourish leaves the cylinder full. Guard 1.8 s. | payoff | The molotov pins them (zone + slows) so the six-shot finale can't be walked out of, and it ends with a full cylinder for M1 pressure. |
| Q | Combat Roll (11 studs) | **Combat Roll + reload**: the same roll, no damage (owner rule), and it slips **2 rounds** into the cylinder (never during a reload). | escape + rhythm | Reloading becomes part of his footwork. |
| M1 | revolver, 8 a shot, 6 rounds | unchanged (owned by Guns135 / GunsServer135 / CombatTiming324) | ranged pressure | |

**Combo routes it enables:**
- C hit → recall (yank) → V tackle → whip → launch → M1 air shots → G.
- M1 shots (hitstun) → V tackle.
- A read: X counter on a rushdown → V.

### Damage budget (raw; HeroPower323 ×1.144 and the ability ×0.9 apply on top, unchanged)

Metric: damage per cast ÷ base cooldown, summed over X/C/V/G (the "per cooldown cycle" output). Cooldowns are unchanged (11 / 15 / 12 / 27, ×1.38 live).

| Move | 324i dmg | 324i dmg/cd | 324m dmg | 324m dmg/cd |
|---|---|---|---|---|
| X | 24 | 2.182 | 20 (counter landed; whiff 8) | 1.818 |
| C | 26 | 1.733 | 14 + 8 = 22 | 1.467 |
| V | 22 | 1.833 | 6 + 8 + 8 = 22 | 1.833 |
| G | 52 | 1.926 | 8 + 10 + 7×5 + 13 = 66 | 2.444 |
| **Sum** | | **7.674** | | **7.562 (−1.5%)** |

- The counter's whiff value (8) is lower. That is the price of a read.
- Q's 2-round top-up adds a little M1 uptime, which is inside the −1.5%.

### Animation (offline, `Blender/Heroes324/kit/hero324_kit.py`, section REWORK 324m)

New clips:
- `Rick324m_X` (1.0 s), `Rick324m_XHit` (0.55 s);
- `Rick324m_C` (0.62 s), `Rick324m_CRecall` (0.45 s);
- `Rick324m_V` (0.95 s), `Rick324m_VMiss` (0.45 s);
- `Rick324m_G` (1.7 s).

Contacts sit on the server beats above.

Checks:
- sole drift 0.01 studs or less, except XHit at 0.07 (its slip);
- the throw and pistol-whip strikes peak at 65–81° per frame (2–4 frames at 60 fps);
- XHit dips a foot corner 0.15 below the floor;
- review sheets are in `review/anim/Rick324m_*_sheet.png`.

### Studio (Edit mode, studio 1a7c8e00, not saved)

**Updated:** `SSS.Rick324` (the REWORK 324m section; X/C/V/G/Q routed through Rework116D's RG table), `RS.SpiderCombat.Kit324Clips` (24 clips), `Motion324`, `Cues324` (RG5.* cues).

**Patched:** `CatalogTuning097` (Rick's 324m names, texts and timings; read at boot).

**Backups (`*_pre324m`):** Kit324Clips, Motion324, Cues324, Rick324, CatalogTuning097, Pack135L, Catalog135L.

**Kill switches (attributes on `RS.SpiderCombat.Kit324Clips`):**
- `Rick324m=false`: the 324i moves at the next cast (the card text follows on the next server boot).
- `Rick=false`: the original kit.

**Edit harness (fresh clones, nil folder; no Play):**
- 24 clips decode with 0 non-finite values.
- The 324m poses play for Rick only.
- RG routing in all three states:
  - 324m: X/C/V/G/Q are the new handlers.
  - `Rick324m=false`: X/C/V/G are 324i's and Q is NewHeroes084's.
  - `Rick=false`: NewHeroes084's X/C/V/Q and Rework116D's original G.
- Catalog text is correct in each state.
- All 12 RG5 cues are registered.
- Every Kit135 / ExpansionRuntime089 / Rework116 function the new code calls exists live.

**Not verified (needs Play):** the counter trigger from real attacks, the hatchet's flight, lodging and recall pull, the tackle hold and launch, the G zone plus shots, the roll top-up, and how the VFX look.

### Owner play-test checklist (324m)
1. **X:** stand in front of a punching bot. Expect the stance, then on its hit a slip right, a point-blank shot and the bot shoved back and slowed. With no attack: a hip shot at the end.
2. **C:** hit a bot from range. Expect the hatchet stuck in it. Press C again: the hatchet flies back and drags the bot to you. Throw at a wall, then recall: it comes back and hits anyone on the line. Don't recall: it returns by itself after 4.5 s and the cooldown runs.
3. **V:** tackle a bot. Expect the hold, the whip and a launching shot (no knockdown). Tackle nothing: he stumbles.
4. **G:** the bottle lands and burns, three shots slow, three fanned shots, the last knocks down, and the ammo counter reads 6 afterwards.
5. **Q:** fire two shots, then roll. The ammo goes up by 2.
6. **Kill switch:** `Rick324m=false` gives the 324i kit; `Rick=false` gives the original.
7. Afterwards press **Ctrl+S**, then **Publish**.
