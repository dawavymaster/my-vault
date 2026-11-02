---
title: "Spider-Man Ultimate 323 — C7 Technical implementation and data"
tags: [spider-man, ultimate, cutscene, phase-b, chapter, technical, luau, composer, update-323]
date: 2026-10-22
status: phase-b-chapter
implementation: false
---

# C7 Technical implementation and data

Related: [00 Master brief](../00%20Master%20brief.md) · [01 Chapter plan](../01%20Chapter%20plan.md) · [03 Current cutscene teardown](../03%20Current%20cutscene%20teardown.md) · [Ultimates and cutscenes system](../../../../01%20Cutscenes/SMASH%20Production/Ultimates%20and%20cutscenes%20system.md) · [Animations 323](../../../../02%20R6%20Animation/SMASH%20Production/Animations%20323.md) · [Backups and naming](../../../../14%20Studio%20Production/Workflows/Backups%20and%20naming.md) · [Testing](../../../../10%20Optimization%20and%20QA/Production%20Guides/Testing.md)

**Purpose.** This chapter turns brief §9 into module specifications that Phase C can type in without design decisions: names and locations, public APIs, the spec schema and its validator, the composer maths, the train integrator, camera rigs, the timing contract with `UltimateService101`, the camera lease, readiness and fallbacks, the performance budget, the asset copy, the exact edit lines, backups and a kill switch. Creative values belong to C1–C5; where one is needed here it is the brief's nominal value, marked `⟂Cn`. Every code fact was read **offline** from the 21:45 recovery save (§0).

## 0. Basis and evidence status

- **Source.** `Archive/SmashUniverse_AutoRecovery_20261022_2145.rbxl`, read with `%LOCALAPPDATA%\Temp\su323anim\tools\rbxl.py` (`python -I`). The reader parsed 92,069 instances and 6,149 scripts, dumped to `%LOCALAPPDATA%\Temp\claude\sp323b\C7`.
- **Hash check.** The dump is byte-exact. `LocoPack322` hashes to 39,281 B / FNV-1a 2369119185, the same base value that the staged `Pending323/animation/manifest.json` records.
- **Modules read in full:** `UltimateService101`, the SpiderMan blocks of `UltimateConfig101`, `UltimateClient101` (routing, `start`, `stop`, render loop), `SpiderDirector319`, `SpiderChoreography319`, `SpiderStage319`, `SpiderFX319U`, `CinematicActors104`, `SpiderWebs316`, `CinemaAudio264`, `CinemaCues264` (structure and `Q.Spider319`), `AssetStreaming310` (+ server), `CinemaPost132`, `GameClock150` and `GameClockCore150`, `BlenderMotion174`, `SpiderMotion316`, `LocoPack322`, `Anim323` (decoder, `Clip`, `Sample`, `Pick`, mirror), the three 323 pack headers, `SpiderClips316` (clip table), `Monorail188Server` (prep and car templates), `QAUlt188`, `SpiderUltPreview319`.
- **Also read:** `ServerStorage.Monorail188Assets` (74 MeshParts with sizes), the `StarterCharacter` Motor6D C0/C1, workspace streaming settings, the `RS.SpiderCombat` VO attributes, and `Blender/Metro186/import/truth_monorail.json`, which matches the Studio part sizes exactly.
- **Not done:** nothing was run in Studio and nothing was rendered. Every runtime claim below is a specification to be verified by Phase C (§11) and C8.

Vault development notes followed and cited inline:
- Cinematography: [Camera ownership as a temporary lease](../../../../01%20Cutscenes/Development%20Studies/Cinematography/Camera%20ownership%20as%20a%20temporary%20lease.md), [Sampling camera motion from time instead of frame count](../../../../01%20Cutscenes/Development%20Studies/Cinematography/Sampling%20camera%20motion%20from%20time%20instead%20of%20frame%20count.md), [Distant cinematic staging and streamed content](../../../../01%20Cutscenes/Development%20Studies/Cinematography/Distant%20cinematic%20staging%20and%20streamed%20content.md), [Cinematic interruption with a useful fallback shot](../../../../01%20Cutscenes/Development%20Studies/Cinematography/Cinematic%20interruption%20with%20a%20useful%20fallback%20shot.md), [Local post-processing without leaking into gameplay](../../../../01%20Cutscenes/Development%20Studies/Cinematography/Local%20post-processing%20without%20leaking%20into%20gameplay.md).
- Animation and rigging: [Blend windows that preserve contact poses](../../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Blend%20windows%20that%20preserve%20contact%20poses.md), [Retiming an action without moving its meaning](../../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Retiming%20an%20action%20without%20moving%20its%20meaning.md), [Rotation continuity through turns and spins](../../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Rotation%20continuity%20through%20turns%20and%20spins.md), [Separating body motion from travel distance](../../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Separating%20body%20motion%20from%20travel%20distance.md), [Two-actor contact as a shared spatial solve](../../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Two-actor%20contact%20as%20a%20shared%20spatial%20solve.md), [Scale variants without stretching contact logic](../../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Scale%20variants%20without%20stretching%20contact%20logic.md), [R6 crouches and kicks owner standard](../../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md), [Movement pack 322](../../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Movement%20pack%20322.md).
- Luau architecture: [Cancellation tokens across yielding operations](../../../../08%20Scripting%20and%20APIs/Development%20Studies/Luau%20architecture/Cancellation%20tokens%20across%20yielding%20operations.md), [Event subscriptions with explicit ownership](../../../../08%20Scripting%20and%20APIs/Development%20Studies/Luau%20architecture/Event%20subscriptions%20with%20explicit%20ownership.md), [Lifecycle scopes for characters rounds and effects](../../../../08%20Scripting%20and%20APIs/Development%20Studies/Luau%20architecture/Lifecycle%20scopes%20for%20characters%20rounds%20and%20effects.md), [Allocation discipline in repeated combat loops](../../../../08%20Scripting%20and%20APIs/Development%20Studies/Luau%20architecture/Allocation%20discipline%20in%20repeated%20combat%20loops.md), [Error boundaries that preserve useful failure information](../../../../08%20Scripting%20and%20APIs/Development%20Studies/Luau%20architecture/Error%20boundaries%20that%20preserve%20useful%20failure%20information.md).
- Performance: [Client heap pass 322](../../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Client%20heap%20pass%20322.md), [Frame pacing and tail latency](../../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Frame%20pacing%20and%20tail%20latency.md), [Graceful visual quality tiers](../../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Graceful%20visual%20quality%20tiers.md).
- Concepts: [Temporary objects and interruption cleanup](../../../../14%20Studio%20Production/Knowledge/Concepts/Temporary%20objects%20and%20interruption%20cleanup.md), [Performance budgets from repeatable scenes](../../../../14%20Studio%20Production/Knowledge/Concepts/Performance%20budgets%20from%20repeatable%20scenes.md), [Export contracts and round trip checks](../../../../14%20Studio%20Production/Knowledge/Concepts/Export%20contracts%20and%20round%20trip%20checks.md).
- Engineering Recipes 03, 06, 09 and 11 in `08 Scripting and APIs/Development Encyclopedia/Engineering Recipes/`.

## 1. Architecture

### 1.1 Modules

| Instance | Kind | New / edit | Role | Expected size |
|---|---|---|---|---|
| `RS.SpiderCombat.SpiderDirector323` | ModuleScript | new | Participant director: lease, UI, post, readiness, update order, restore, watchdog, 319 fallback. | ≈ 20 KB |
| `RS.SpiderCombat.SpiderChoreography323` | ModuleScript | new | The composer: spec load and validate, τ map, train, actors, camera, beats. Pure functions of (t, τ). | ≈ 60 KB |
| `RS.SpiderCombat.SpiderStage323` | ModuleScript | new | City + track + train placement, golden-hour Lighting, readiness, stand-ins, hides other players. | ≈ 14 KB |
| `RS.SpiderCombat.SpiderFX323U` | ModuleScript | new | Webs via `SpiderWebs316`, bursts, streams, trails, lights, TimeScale. | ≈ 25 KB |
| `SS.OnDemand310.SpiderData323` | ModuleScript + 6 children | new | The spec (§2). Streamed to `RS.SpiderCombat`. | ≤ 190 KB per module |
| `SS.OnDemand310.Spider323Assets` | Folder | new | `Train` (2 car templates, 10 MeshParts) + `Track` (126 MeshParts). Streamed. | 136 parts |
| `SS.SpiderUltPreview323` | ModuleScript | new | Edit-mode harness and probe host (§7). | ≈ 18 KB |
| `RS.SpiderCombat.UltimateConfig101` | ModuleScript | edit | Adds the 323 block (§9.3). | +1 KB |
| `SPS.UltimateClient101` | LocalScript | edit | One line in `V132N` (§9.3). | ±0 |
| `RS.SpiderCombat.CinemaCues264` | ModuleScript | edit | Adds `Q.Spider323` (C5). | +5 KB |
| `RS.SpiderCombat.AssetStreaming310` | ModuleScript | edit | Two list entries (§9.3). | +40 B |
| `RS.SpiderCombat` attributes | attributes | edit | `SpiderVO_DLG01`, `SpiderVO_DLG04`. | — |

The following are **not** changed: `UltimateService101`, `CinematicActors104`, `SpiderWebs316`, `CinemaAudio264`, `CinemaPost132`, every 319/316/255 module, the kit, and other heroes (brief §9.1).

Script limits apply: 200 locals per function, about 195,000 characters per script ([Backups and naming](../../../../14%20Studio%20Production/Workflows/Backups%20and%20naming.md)). The composer keeps under 200 top-level locals by grouping its helpers into tables: `Q` (quaternions), `E` (eases), `Seg` (root evaluators), `Lay` (layers), `Con` (constraints) and `Cam` (rigs).

### 1.2 Data flow per rendered frame

```
UltimateClient101 render (BindToRenderStep "UltimateDirector101", Camera+20)
  t = clamp(GameClock150.Now() - startedAt, 0, 28.5)           -- real cutscene seconds
  director:Update(t, dt)                                      -- wrapped by CinemaAudio264 (step(t) runs after)
    tau            = C.Tau(t)                                  -- hit-stop map (3.3)
    F              = stage:Train(tau)                          -- BulkMoveTo 15 car parts; returns the train frame
    stage:Update(t, tau)                                       -- late asset scan, readiness, lighting keys
    rs, ps         = C.Spider(tau);  rt, pt = C.Target(tau)    -- world root CFrame + reused pose table
    sp:Pose(rs, ps); tg:Pose(rt, pt)                           -- CinematicActors104
    cf, fov, focus = C.Camera(tau, t)                          -- shot chosen by t, path by tau, shake by t
    camera write (only while our lease holds)
    fx:Update(t, tau)                                          -- webs, bursts, streams, lights; W.Step(0) at the end
    UI: grade, flash, vignette, DOF, letterbox, subtitles, fade
SpiderWebs316 RenderStepped: W.Step(dt)                        -- web springs advance once per frame
```

### 1.3 The clocks

| Clock | Source | Used by |
|---|---|---|
| server elapsed | `workspace:GetServerTimeNow() - startedAt` | `UltimateService101`: HOLD310, ImpactAt, DamageAt, Duration |
| **t** (real) | `GameClock150.Now() - startedAt`, clamped 0..28.5 by `RealToAuthored` | cuts (shot choice), audio, subtitles, fade, readiness, shake, drift, screen flash, watchdog |
| **τ** (tau) | `C.Tau(t)` | bodies, train, camera paths, web schedule, FX bursts, grade keys, FOV punch |
| `W.clock` | `os.clock` (stepped clock in the harness) | web spring physics inside `SpiderWebs316` |

`GameClockCore150` slews at most 10 % toward server time and jumps only when the error exceeds 2 s. Every evaluator is a pure function of (t, τ); only the FX cue window keeps state (§6.4).

### 1.4 Ownership of everything created or changed

Everything lives under a name that carries `323`. Per-scene folders also carry the payload id, so an old cleanup can never remove a newer scene's objects ([Temporary objects and interruption cleanup](../../../../14%20Studio%20Production/Knowledge/Concepts/Temporary%20objects%20and%20interruption%20cleanup.md)).

| Object or state | Where | Owner | Removed or restored by |
|---|---|---|---|
| Stage folder `SpiderStage323_<id>` (city 89, track 126, cars 15, stand-ins, carriers) | Workspace | Stage | `Stage:Destroy` |
| Atmosphere `SpiderAir323` | Lighting (folder when parked) | Stage | `Stage:Destroy` |
| Lighting properties (13) | Lighting | Stage | `Stage:_restoreMap` |
| Map Atmosphere/Sky/Clouds (parked, `Parent=nil`) | — | Stage | `Stage:_restoreMap` |
| Other players' parts `LocalTransparencyModifier` | their characters | Stage | `Stage:Destroy` |
| Actors folder `SpiderActors323_<id>` (two doubles, lights, smear attachments) | Workspace | Director | `_restore` |
| Real participants' hidden parts and overlays | characters | `CinematicActors104` | `actor:Destroy` (inside `_restore`) |
| FX folder `SpiderFX323U_<id>` (carriers, emitters, lights) | Workspace | FX | `FX:Destroy` |
| Web lines, splats, cocoon handles | `workspace.SpiderWebs316`, Terrain | FX owns handles; `SpiderWebs316` owns the pools | `FX:Destroy` (never `W.clear()`) |
| ScreenGui `SpiderCinematic323` | PlayerGui | Director | `Destroy` |
| Post effects `SpiderGrade323`, `SpiderBloom323`, `SpiderFocus323` | Lighting | Director | `_restore` |
| Map post effects disabled | Lighting | Director | `_restore` (re-enable) |
| CoreGui (Chat, PlayerList, Backpack, Health, EmotesMenu), other ScreenGuis | — | Director | `_restore` |
| Camera (CFrame, Focus, FOV, Type, Subject), MouseBehavior, MouseIconEnabled | — | Director (lease) | `_restore` if the lease is still ours |
| Player attributes `Cinematic101Active`, `CameraLease323` | LocalPlayer | Director | `_restore` if the lease is still ours |
| Audio folder `CinemaAudio264` | SoundService | `CinemaAudio264` | wrapped `Destroy` |
| Sun rays `CinemaRays132` | Lighting | `CinemaPost132` (UltimateClient101 calls Begin/End) | `CinemaPost.End` (+0.5 s) |
| Connections: PlayerGui.ChildAdded, PlayerAdded/CharacterAdded, SpiderCombat.ChildAdded | — | Director / Stage | `_restore` / `Stage:Destroy` |

## 2. The spec schema (`SpiderData323`)

### 2.1 Layout and the children split

```lua
-- SS.OnDemand310.SpiderData323 (streamed to RS.SpiderCombat with the SpiderMan entry)
local function R(n) return require(script:WaitForChild(n, 10)) end
return {
	version = 323, fps = 60, duration = 28.5, contact = 17.0,
	consts = {...}, train = {...}, events = {...},
	snaps = {...}, slides = {...}, timeScale = {...}, grade = {...}, light = {...},
	poses = R("poses"),
	actors = { spider = R("spider"), target = R("target") },
	camera = R("camera"), webs = R("webs"), fx = R("fx"),
}
```

| Child | Owner (values) | Contents |
|---|---|---|
| `poses` | C2 (+ C3 target-only poses) | the pose library |
| `spider` | C2 | Spider-Man's `root`, `body`, `cons`, `witness` |
| `target` | C3 | the target's `root`, `body`, `cons`, `witness`, `scaleShift` |
| `camera` | C1 | `{ shots = {...} }` |
| `webs` | C4 | the web schedule |
| `fx` | C4 | effect rows and `presets` names |

Every child returns one table literal, with comments on their own lines (no `--` mid-line). If a child passes about 180,000 characters, split it into `<child>_1..N` and join them with `table.move`, exactly as `SpiderData319` does.

### 2.2 Units and conventions

- **Units.** Times are in seconds, angles in degrees, distances in studs, and colours are 0–255 triples.
- **Time grid.** Every authored time lies on the 60 fps grid: `|t*60 − round(t*60)| < 1e-6`.
- **Clocks.** Times are τ-times unless the field says `clock = "t"`. Camera `t0`/`t1` and `events.cuts` are real times (brief §8.2).
- **Vectors** are `{x, y, z}` arrays. A space-qualified point is `{space = "city"|"train", pos = {x, y, z}}`.
- **Actor references** are `{actor = "spider"|"target", witness = "<name>"}` or `{actor, part = "<R6 part>", off = {x, y, z}}`. Offsets are in part space at scale 1; the composer scales them (§3.8).
- **Poses.** Joint keys are `Root, Neck, Right, Left, RLeg, LLeg`. Each value is `{rx, ry, rz}` or `{rx, ry, rz, x, y, z}`, applied as `CFrame.new(x, y, z) * CFrame.Angles(rad(rx), rad(ry), rad(rz))` in torso space (Root in root-part space; brief §9.5).
- **Eases** (one vocabulary for the whole spec; the ease named on key *i* shapes the segment that ends at key *i*):

| Name | e(u) | E(u) = ∫₀ᵘ e |
|---|---|---|
| `linear` | u | u²/2 |
| `smooth` | 6u⁵ − 15u⁴ + 10u³ (smootherstep) | u⁶ − 3u⁵ + 2.5u⁴ |
| `smooth3` | 3u² − 2u³ (smoothstep) | u³ − u⁴/2 |
| `in` | u³ | u⁴/4 |
| `out` | 1 − (1 − u)³ | u + ((1 − u)⁴ − 1)/4 |
| `in2` | u² | u³/3 |
| `out2` | 1 − (1 − u)² | u² − u³/3 |
| `hold` | 0 for u < 1 | 0 |

### 2.3 Top level, `consts` and `train`

| Field | Type | Default | Rule |
|---|---|---|---|
| `version` | number | — | must be 323 |
| `fps` | number | 60 | must be 60 |
| `duration` | number | — | must equal 28.5 and `UltimateConfig101.ForHero("SpiderMan").Duration` |
| `contact` | number | — | must equal 17.0, `events.contact` and the profile `DamageAt` (QA-CON-02) |
| `consts.origin` | vec3 | {90000, 1600, −90000} | locked (brief §4.1) |
| `consts.beamTop` | number | 48.0 | locked |
| `consts.zEnd` | number | −400.0 | locked |
| `consts.trainScale` | number | 1.6 | 1.4–1.8 (gate G1 may change it; the copy procedure must match) |
| `consts.roofH` | number | nil | measured in G1; mesh expectation 9.648; nil allowed only in `draft` mode |
| `consts.roofHW` | number | nil | measured in G1; 2.5–4.0 |
| `consts.standPoint` | vec3 (train) | nil | measured (C-30); nil allowed only in draft |
| `consts.gCine` | number | 60 | 60–120 |
| `consts.vC` | number | 36 | 32–40; every cruise speed key must equal it |
| `consts.z0` | number | computed | optional; if given, must match the integrator within 0.01 |
| `train.cars` | {string} | {"Nose","Mid","NoseRear"} | locked |
| `train.carZ` | {number}×3 | {11.386, 34.586, 57.786} | car Root z in train space; Phase C confirms from the copied bounds (§8.3) |
| `train.gap` | number | 0.8 | body-to-body gap |
| `train.stopNoseZ`, `train.stopT` | number | −398.5, 24.95 | locked |
| `train.speed` | {{t, v, ease}} | brief §4.4 | first key at 0, last at ≥ 28.5; v ≥ 0; slow-motion keys = 0.1·vC; runaway peak = 1.5·vC |
| `train.lurch` | {t, pitch, dy, dur, attack} | {17.60, −1.5, −0.3, 0.35, 0.07} | pitch in degrees (negative = nose down) |
| `train.settle` | {t, dz, dur} | {24.95, −0.15, 0.30} | dz < 0 = forward (−z) |

The speed keys for brief §4.4 are written in this vocabulary as:

```lua
speed = { {0, 36}, {7.95, 36}, {8.05, 3.6, "smooth"}, {8.95, 3.6}, {9.05, 36, "smooth"}, {17.60, 36},
	{19.10, 54, "smooth3"}, {20.60, 54}, {22.20, 47}, {22.90, 30, "out2"}, {23.05, 33}, {23.65, 18},
	{23.80, 20}, {24.95, 0, "out2"}, {28.50, 0} },
```

### 2.4 Events, holds and declarations

| Field | Shape | Rule |
|---|---|---|
| `events.<name>` | τ number or {numbers} | names below; locked (`L`) values must equal brief §8.1 exactly; `F±x` values inside their window |
| `events.cuts` | {real t} | equals the shot boundaries (`camera.shots[i].t0`, i ≥ 2), strictly increasing |
| `events.hits` | {τ} | {9.40, 9.70, 10.40, 11.25, 12.95, 17.00} |
| `events.holds` | {{τ, frames}} | locked: {{10.40,2},{11.25,2},{12.95,2},{17.00,3}}; windows must not overlap (§3.3) |
| `snaps` | {{actor, joint, t0, t1}} | declared strike snaps (QA-ANI-02); each ≤ 3 frames |
| `slides` | {{actor, witness, t0, t1, dist, dir = {x,y,z}, space}} | declared slides C-04 (1.2), C-27 (3.0), C-30 (0.4) |
| `timeScale` | {{t, k, ease}} | particle TimeScale for the slow motion; k in [0.05, 1]; holds are added automatically (0.05) |
| `grade` | {{t, sat, con, bri, tint = {r,g,b}, vig}} | τ keys; C4 |
| `light` | {{t, prop = value, ...}} | whitelisted Lighting properties (§4.6); C4 |

Canonical event names (one per brief §8.1 row): `start, sting, fadeUp, headSnap, rise, stepOff, swanHold = {3.30, 3.60}, rollBack = {3.85, 4.20}, webAFire, webAStick, webATaut, releaseA, land, targetTurn = {5.40, 6.00}, steps = {6.60, 6.95}, lungeWind, lunge, slowIn, slowFull, slowOut, realtime, senseRipple, fistPass, jab, cross, heelAnticipation, heel, webPullFire, webPullYank, uppercut, apex, hammer, edgeCatch, webVFire, webVTaut, letGo, stomp, wallSteps = {14.80, 14.90}, releaseV, landBehind, twinFire, yank, spring, contact, spiderLand, noseSlam, lurch, runStart, zipFire, pinShot, noseLand, braced, stitch = {20.70 … 22.10}, snapL1, refireL5, snapR1, refireR5, hushStop, stop, armsDrop, cocoon, salute, bodiesReturn, returnCover, ["end"]`, plus `dlg01 … dlg05` (C5 places VO by name).

### 2.5 Poses

```lua
-- child "poses": name -> joints (omitted joints = identity; Root may carry a translation)
PERCH_CROUCH = { Root = {-18, 0, 0, 0, -1.4, 0}, RLeg = {70, 0, 8, 0, 0.6, 0}, LLeg = {64, 0, -6, 0, 0.5, 0}, ... }, -- ⟂C2
```

Validator: every key is one of the six joints; rotations are finite; Root translation is at most 2.5 studs; hip roll (rz on RLeg/LLeg) is at most 20° whenever Root y ≤ −0.6 (the owner standard, QA-ANI-08).

### 2.6 Actors

**Root segments** (`actors.<a>.root`): sorted by `t0`, tiling [0, 28.5] exactly once (`transfer` entries are boundary directives and are not counted).

| `kind` | Fields | Notes |
|---|---|---|
| `keys` | `space`, `keys = {{t, pos\|"auto", yaw, pitch, roll, ease}}` | Position by centripetal Catmull–Rom; rotation from `CFrame.fromEulerAnglesYXZ(pitch, yaw, roll)` as quaternions, slerped. Consecutive keys at most 150° apart (spins use `ballistic.spin`). `"auto"` = the previous segment's end, converted to this space. |
| `ballistic` | `space`, `t0`, `t1`, `p0\|"auto"`, `v0\|"auto"`, `g` (default `−gCine` on y), `rot0 = {yaw,pitch,roll}\|"auto"`, `spin = {axis = {x,y,z} (root space), turns, ease}`, `orient = "spin"\|"velocity"` | p0 + v0·u + ½·g·u². Spin accumulates angle-axis (multi-turn safe). |
| `pendulum` | `anchor = {space="city", pos}`, `t0`, `t1`(release), `p0\|"auto"`, `v0\|"auto"`, `g`, `shorten` (≤ 0.12), `ease`, `orient = "rope"` | Pre-simulated at 240 Hz at load (§3.5). |
| `hang` | `space`, `hand = "Left"\|"Right"`, `point\|"auto"`, `keys` (orientation as in `keys`), `sway = {amp, hz, decay}` | Root solved after the layers so the palm sits on `point` (§3.5). |
| `follow` | `of = {actor, witness\|part, off}` | Uses the other actor's pass-1 root (no cycles). |
| `transfer` | `t`, `from`, `to` | At t the next segment's `"auto"` values are converted between city and train space, velocity included. |

**Body layers** (`actors.<a>.body`): evaluated in list order. Common fields: `t0, t1, blendIn = 0.1, blendOut = 0.1, mask = "full", weight = 1`.

| `kind` | Fields |
|---|---|
| `clip` | `src = "<Lib>/<path>"` (§3.2), `T` (s; required for normalized BlenderClips177 clips and abilities), `from` (s, clip-local), `speed` (number or {{t, s, ease}}), `mirror = false`, `loop` (default: the clip's own), `rootMotion = "keep"\|"stripXZ"\|"strip"`, `mode = "override"\|"additive"`, `additiveRef = "first"` |
| `keys` | `keys = {{t, pose = "NAME"\|{joint overrides}, ease, hold = frames}}`, `interp = "squad"\|"slerp"`, `mode = "override"\|"additive"` |
| `noise` | `joints = {...}`, `amp` (deg, ≤ 2), `hz`, `seed` |

`mask` is `"full" | "upper"` (Root, Neck, Right, Left) `| "lower"` (RLeg, LLeg) `| "arms" | "head"`, or a list of joint keys.

**Constraints** (`actors.<a>.cons`). Common fields: `t0, t1, blendIn = 0.05, blendOut = 0.05, weight = 1`.

| `kind` | Fields |
|---|---|
| `plant` | `foot = "RLeg"\|"LLeg"`, `witness = "sole"`, `space`, `at = "auto"\|vec3` |
| `hand` | `hand = "Right"\|"Left"`, `at = point\|actor ref`, `weightKeys = {{t, w}}` |
| `strike` | `limb = "Right"\|"Left"\|"RLeg"\|"LLeg"`, `witness` (effector end), `at = actor ref`, `t`, `window` (s), `hold` (frames) |
| `look` | `at = point\|actor ref`, `lead` (frames), `maxYaw`, `maxPitch`, `rootShare` (≤ 0.3) |

**Witnesses** (`actors.<a>.witness`): `name = {part, off}` at scale 1. Required names: `sole_R, sole_L, toe_R, toe_L, heel_R, heel_L, palm_R, palm_L, fist_R, fist_L, chest, back, head, chin, guard_R, guard_L` (C3 adds more). For example `sole_R = {"Right Leg", {0, -1, 0}}`.

**`scaleShift`** (target only): `{{t, contact = "C-10"}, ...}`. These are the instants where the composer re-solves the target's z shift for the scaled witness (§3.8). Between keys the shift is held, and it may change only inside the target's non-planted intervals.

### 2.7 Camera shots (`camera.shots`)

| Field | Applies to | Meaning |
|---|---|---|
| `id`, `t0`, `t1` | all | real times; the shots tile [0, 28.5] exactly; `S00` uses `rig = "black"` |
| `rig` | — | `keys \| follow \| orbit \| black` (black: the lens waits at the next shot's first key under the fade) |
| `side` | all | `east \| neutral` (screen-direction law; used by validator rule 12) ⟂C1 |
| `space` | keys, orbit | `city \| train` (train shots ride the lurch) |
| `pos = {{t, vec3, ease}}` | keys | lens position keys |
| `follow = {actor, part = "root", off = {{t, vec3, ease}}, frame = "yaw"\|"velocity"\|"train", lag}` | follow | offset in the actor's yaw frame, the actor sampled at τ − lag |
| `orbit = {center = actor ref\|point, keys = {{t, az, radius, height, ease}}, ref = "facing"\|"world"}` | orbit | azimuth in degrees from the reference direction |
| `aim = actor ref with lag \| point \| {keys = {{t, target, ease}}}` | all | look-at point |
| `aimBlend = {{t0, t1, to = target, w}}` | all | weighted blends of the aim (e.g. S04's 30 % toward the anchor) |
| `fov = {{t, deg, ease}}`, `roll = {{t, deg, ease}}`, `up = vec3` | all | vertical FOV; roll about the view axis; authored up (default {0, 1, 0}) |
| `dof = {{t, focus = "aim"\|target, radius, far, near, ease}}` | all | DepthOfFieldEffect |
| `shake = {{t, trauma, decay}}` | all | real-t impulses |
| `punch = {{t, amount, decay}}` | all | τ FOV punch (e.g. −12 % at 17.00) |
| `drift = {amp, hz, seed}` | S14a | real-t smooth noise, counted as shake |
| `speedFov = {actor, vMin, vMax, fovMin, fovMax}` | S04 | FOV from the actor's analytic speed |

### 2.8 Webs (`webs`)

| Field | Meaning |
|---|---|
| `id` | `A, P, V, Y1, Y2, Z, N1, S1 … S10` and `cocoon` |
| `hand` | `"L" \| "R" \| "feet"` or `{part, off}` |
| `kind` | `swing \| pull \| vault \| yank \| zip \| pin \| stitch \| cocoon` |
| `fire`, `stick`, `taut`, `release` | τ; fire < stick ≤ taut < release; `stick − fire` becomes the `travel` passed to `W.fire` |
| `mode` | release style: `snap \| release \| cut \| hold` (hold = alive to the end) |
| `to` | `{space, pos, normal}` (city or train anchor) or an actor ref |
| `width`, `slack`, `fadeT`, `splat` | passed to `W.fire` (`splat` false or a size) |
| `tension = {{τ, k}}` | tension keys (default 0 before `taut`, 1 after) |
| `yanks = {{τ, power}}` | `h:yank(power)` at each crossing |
| cocoon fields | `at`, `actor = "target"`, `life = "end"` |

### 2.9 FX rows (`fx`)

| Field | Meaning |
|---|---|
| `id` | unique |
| `kind` | `burst \| stream \| trail \| light \| screen` |
| `at` (burst, light, screen) or `t0`/`t1` (stream, trail) | τ by default; `clock = "t"` for screen flashes |
| `where` | actor ref, `{space, pos, normal}`, or `"camera"` |
| `preset` | a template name defined in `SpiderFX323U.PRESETS` (values: C4) |
| `scale`, `n`, `rate = {{τ, r}}`, `rateFrom = {actor, vMin, vMax}` | count, rate and speed-driven rate |
| `limbs` (trail) | {"Right Arm", ...} |
| `peak`, `dur` (light) | brightness ≤ 2; duration in s |
| `timeScaled` | follows `C.TimeScale` (slow motion and holds) |

### 2.10 The validator (`C.Validate(spec, mode)`)

`mode` is `"strict"` (the default; runtime and the harness) or `"draft"` (allows a nil `roofH`, `roofHW` or `standPoint` before G1). It returns `ok, errors` (a list of strings). The director refuses a spec that fails strict validation and falls back (§5.8). Checks, in order:

1. **Types and ranges** of every field in §2.3–2.9; unknown fields are reported as warnings.
2. **Grid.** Every time is on the 1/60 grid; keys are strictly increasing in each list.
3. **Locked values.** A table `LOCKED` inside the validator holds brief §8.1 `L` events, the holds, `contact`, `duration`, `stopNoseZ`, `stopT`, `beamTop`, `zEnd` and `origin`; any mismatch is an error. `F±x` events are checked against their windows.
4. **Profile match.** `duration` and `contact` equal `UltimateConfig101.ForHero("SpiderMan")` Duration and DamageAt.
5. **Train.** Speed keys start at 0; cruise keys equal `vC`; the slow-motion level is 0.1·vC; the runaway peak is 1.5·vC; the stop key is 0 at `stopT`; |`z0` − integrator| ≤ 0.01.
6. **Coverage.** For each actor, root segments tile [0, 28.5] with no gap or overlap greater than 1e-6.
7. **Continuity.** At each segment boundary the world position matches within 0.05 studs and the world velocity within 5 % (sampled at ±1/240 s). A failure names both segments.
8. **References.** Every pose name exists; every clip `src` resolves (§3.2); every witness exists; every actor ref names a known actor.
9. **Layers.** Weights are in [0, 1]; blendIn + blendOut ≤ t1 − t0; noise amp ≤ 2; key layers have ≤ 150° per joint between consecutive keys.
10. **Constraints.**
    - No two of plant, hand or strike drive the same limb with overlapping non-zero weight.
    - A cross-actor `at` names a Torso or Head witness, or a limb the other actor is not constraining at that time.
    - A strike's `t` lies within [t0, t1].
11. **Double travel.** A clip layer with Root XZ travel over 0.5 studs and `rootMotion = "keep"`, overlapping a root segment that travels over 0.5 studs in the same window, is a warning.
12. **Camera.**
    - Shots tile [0, 28.5]; cut times equal `events.cuts`.
    - Only S03 and S08b have a non-zero roll (QA-CAM-07).
    - No shot with `space = "city"`/`"train"` and an x < 0 side-on position after S04 (QA-CAM-06; ⟂C1 defines "side-on" per shot with `side = "east"`).
13. **Webs.**
    - Ordering fire < stick ≤ taut < release.
    - Live lines (counting the cocoon as 2) ≤ 10 at every instant, swept with each line alive over [fire, release + 0.2].
    - Eight stitch lines alive from 23.75 to the end.
14. **FX.** Presets exist; light `peak` ≤ 2; at most 3 lights alive at once (two actor lights + one hit light).

The validator itself is a 30-line self-test in the harness (`validate` command). Its checks:
- the shipped spec passes;
- a copy with `events.contact = 17.01` fails on rule 3;
- a copy with a 1-frame gap in the target's root fails on rule 6.

## 3. The composer (`SpiderChoreography323`)

### 3.1 Public API

| Member | Returns | Notes |
|---|---|---|
| `C.Duration`, `C.ImpactAt` | 28.5, 17.0 | constants |
| `C.Load(mode?)` | `ok, err` | finds `SpiderCombat.SpiderData323` with `FindFirstChild` (absent = immediate failure; its children use `WaitForChild(n, 10)`), requires, validates and compiles; cached per client |
| `C.Spec`, `C.Events`, `C.Webs`, `C.Fx` | tables | valid after `Load` |
| `C.EventsReal` | table | the same names mapped to real time with `C.TauToReal` |
| `C.Subtitles` | list | filled by `CinemaAudio264` ({a, b, text} on real t); cleared by `Bind` |
| `C.AudioView` | `{Events = C.EventsReal, Subtitles = C.Subtitles, Duration = 28.5}` | passed to `CinemaAudio264.Attach` so cues follow the visual events |
| `C.Tau(t)` | `tau, holdActive` | §3.3 |
| `C.TauToReal(tau)` | t | inverse map (first real t reaching tau) |
| `C.Train(tau)` | `F, zNose, v` | F = train → world CFrame including lurch/settle |
| `C.Shot(t)` | `index, shot` | binary search on `t0` |
| `C.Bind(spiderModel, targetModel)` | `scene` | captures both rigs and scales, resolves `"auto"` values, clears `C.Subtitles` |
| `C.Spider(tau)`, `C.Target(tau)` | `rootCF, pose` | world root CFrame + a reused table keyed `RootJoint, Neck, Right Shoulder, Left Shoulder, Right Hip, Left Hip`; callers must not keep it |
| `C.Camera(tau, t, flags)` | `cf, fov, focus, shotId, dof` | flags = `{shake = bool, reduced = bool}`; dof is a reused table |
| `C.Beats(t, tau)` | reused `{trauma, flash, punch, pulse}` | for the director UI |
| `C.TimeScale(t)` | k | 0.05 inside holds, else the `timeScale` curve, else 1 |
| `C.Witness(actor, name, tau)` | Vector3 | world point from the composer's own FK (no part reads) |
| `C.AimPoint(actor, name, tau)` | Vector3 | fast path: root + Root/Neck joints only (`root, torso, chest, head`) |
| `C.Velocity(actor, tau)` | Vector3 | (p(τ + h) − p(τ − h)) / 2h, with h = 1/240 |
| `C.Validate(spec, mode)` | `ok, errors` | §2.10 |
| `C.Residuals()` | reused table | last frame's constraint residuals per constraint id (harness and QA) |

Evaluation per frame runs in two passes, so cross-actor contacts stay consistent ([Two-actor contact as a shared spatial solve](../../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Two-actor%20contact%20as%20a%20shared%20spatial%20solve.md)):
- **Pass 1** (both actors): root (non-`follow` roots first, then `follow`), layers, scale, the look root share, then the constraints whose targets are world points or the actor itself.
- **Pass 2:** the constraints whose `at` references the other actor, using that actor's pass-1 FK.

`C.Spider` and `C.Target` share one cached evaluation per τ: the first call computes both actors and the second returns the cache.

### 3.2 Load: clip libraries and decoders

Every library uses the game convention (torso-space values, joint order Root, Neck, Right, Left, RLeg, LLeg). At `Load`, each clip that the spec references is converted once into one internal format:

```
clip = { T = seconds, loop = bool, n = frames, times = {..} or nil (uniform), dt = T/(n-1),
         q = {x,y,z,w per joint per frame}, p = {x,y,z per joint per frame}, keyed = {bool per joint} }
```

| `src` prefix | Loader (reuse, never re-implement) | Time base |
|---|---|---|
| `SpiderClips316/<name>` | `require(SpiderMotion316).Clips()[name]` → `{duration, loop, frames = rows}` | uniform: `(n−1)` intervals over `duration` for non-loops, `n` for loops (as `SpiderMotion316.Sample`) |
| `BlenderClips177/SpiderMan/<clips\|combos\|abilities>/<name>` | `require(BlenderMotion174).Data("SpiderMan")` (flat CFrame arrays) | normalized u ∈ [0, 1] × the `duration` field (combos 0.42; abilities and clips are normalized, so the spec must give `T`) |
| `BlenderClips178/SpiderMan/<name>` | `require(BlenderClips178.SpiderMan).clips[name]` raw base64 → `decodeRows178` | `meta.period[name]` |
| `HitPack323/<key>`, `MovePack323/<key>`, `TacPack323/<key>` | `require(Anim323).Clip(mod, key, mirrored)` | the clip's `Times` (1/1200 s), `T` |
| `LocoPack322/<key>` | `require(LocoPack322).Clips[key]` raw base64 → `decodeRows178`; period `P.Period[key]` | uniform, loop |

`decodeRows178` is a local copy of `SpiderMotion316`'s 16-line decoder: 84 bytes per frame, int16 xyz /2048, quaternion /32767. No module exports it, and `LocoPack322.Load` needs a decoder argument. Mirroring for non-Anim323 sources uses `Anim323`'s formula: `S·cf·S` (the X position negated, plus r01, r02, r10, r20) with the sides swapped `{1, 2, 4, 3, 6, 5}`.

Conversion and storage:
- **To quaternions:** `axis, angle = cf:ToAxisAngle()`, so q = (axis·sin(angle/2), cos(angle/2)).
- **Hemisphere:** consecutive frames are flipped where dot < 0, so the interpolation takes the same short arc as `CFrame:Lerp`.
- **Unkeyed joints** (`false` in Anim323 clips) are stored as `keyed[j] = false`, and those joints pass through untouched.

The `LocoPack322` read stays valid after the staged 323g pass: `Pending323/animation` keeps `P.Clips.Run2` and `P.Period.Run2` and adds directional clips.

The joint map to `CinematicActors104` is `Root → RootJoint, Neck → Neck, Right → Right Shoulder, Left → Left Shoulder, RLeg → Right Hip, LLeg → Left Hip` (brief §9.4).

### 3.3 The τ map (hit-stop holds)

For a hold at h with n frames, let d = n/60, with catch-up length c = 0.5 for 2-frame holds and 0.6 for 3-frame holds.

```
tau(t) = h                                for h <= t < h + d
tau(t) = h + (t - h - d) * (c + d) / c    for h + d <= t < h + d + c     -- constant rate, <= 1.0833x
tau(t) = t                                elsewhere
```

| Hold | Frozen (real) | Catch-up (real) | Rate |
|---|---|---|---|
| 10.40, 2 | 10.4000–10.4333 | 10.4333–10.9333 | 1.0667 |
| 11.25, 2 | 11.2500–11.2833 | 11.2833–11.7833 | 1.0667 |
| 12.95, 2 | 12.9500–12.9833 | 12.9833–13.4833 | 1.0667 |
| 17.00, 3 | 17.0000–17.0500 | 17.0500–17.6500 | 1.0833 |

The rate is constant because no smooth ramp can recover 0.05 s in 0.6 s while staying under the brief's 1.09× cap. The velocity step at the end of a catch-up is at most 8.3 %, which for a body moving at 30 studs/s is 150 studs/s² (under QA-ANI-04's 400).

Brief §8.2 says every event lands within one frame of its real time, but inside the 17.00 catch-up the lag is up to 0.05 s. For example `spiderLand` (τ 17.30) is drawn at real 17.327. `C.EventsReal` carries these mapped times, so audio stays on the picture (conflict K5). The validator checks the holds do not overlap; it also rejects any cut inside a frozen window.

### 3.4 The train integrator

Each speed segment from key i to key i+1 (length T, speeds v0 → v1, ease e) contributes a distance in closed form: D(u) = T·(v0·u + (v1 − v0)·E(u)), using the E column of §2.2. Precompute the cumulative distance at every key at load. Then:

- `zNose(τ) = Z0 − D(τ)`;
- `Z0 = stopNoseZ + D(stopT)`;
- `v(τ)` is read directly from the keys.

Holds need nothing extra: τ is frozen, so the train is too.

Reference values for vC = 36 (computed offline with the C7 eases; the midpoint integral at 2,400 Hz matches the closed form):

| Quantity | Value | Brief expectation |
|---|---|---|
| D(24.95) | 886.008 studs | — |
| Z0 | **487.508** | ≈ 484 |
| nose at z = 372 (under the perch) | τ = 3.209 | ≈ 3.1 |
| Mid car at 5.10 (nominal spans) | city z 327.11 … 349.51 | ≈ 324–346 |
| fighters (train z 32) over the north crossing 140–158 | 10.942 … 11.442 | ≈ 11.0–11.8 |
| nose through the south crossing −178 … −194 | 19.041 … 19.337 | ≈ 19.2 |
| zNose at 20.65 / 22.25 | −264.886 / −345.282 | ≈ −265 / −340 |
| zNose at 24.95 | −398.500 | locked |

The train frame is:

```
F(τ) = O * CFrame.new(0, beamTop + roofH + dy(τ), zNose(τ) + dz(τ)) * P(τ)
P(τ) = CFrame.new(pv) * CFrame.Angles(rad(pitch(τ)), 0, 0) * CFrame.new(-pv),   pv = (0, -roofH, carZ[2])
```

- **Lurch:** u = (τ − 17.60)/0.35. b(u) = smooth3(u/0.2) for u < 0.2, else 1 − smooth3((u − 0.2)/0.8). This gives pitch = −1.5·b and dy = −0.3·b. The peak is at 0.07 s, and both ends have zero slope.
- **Settle:** u = (τ − 24.95)/0.30, dz = −0.15·16u²(1 − u)².

The whole train is one rigid frame pivoting about the Mid car's beam contact. The nose dips at most 0.9 + 0.3 studs for about 0.1 s. Everything in train space (bodies, train cameras) rides the frame, which is how S11a "rides the lurch".

Car parts are placed by the stage at `F(τ) * CFrame.new(0, -roofH, carZ[i]) * yaw_i * partOffset` (yaw = 180° for NoseRear).

### 3.5 Root segment evaluators

| Kind | Evaluation |
|---|---|
| `keys` | Position: **centripetal Catmull–Rom** (α = 0.5, Barry–Goldman pyramid) over keys p₀…pₙ, with phantom end points p₋₁ = 2p₀ − p₁ and pₙ₊₁ = 2pₙ − pₙ₋₁. Within key segment i, u = (τ − tᵢ)/(tᵢ₊₁ − tᵢ), then u' = e(u). Two keys → linear. Rotation: slerp between the key quaternions with the same u'. |
| `ballistic` | p = p0 + v0·u + ½g·u², with u = τ − t0. Orientation: `rot0` × axis-angle(axis, 2π·turns·e(u/(t1 − t0))) for `spin`; for `velocity`, lookAt along v with the root's up kept within 90° of +y. |
| `pendulum` | At load: x₀ = p0 (city), v₀ = v0 (city, so the train velocity is included after a transfer). Steps at h = 1/240: x' = x + v·h + ½g·h²; then project onto the sphere ‖x' − A‖ = L(τ), with L(τ) = L₀·(1 − shorten·e(u)) and L₀ = ‖p0 − A‖; v = (x' − x)/h. Store (x, v) per step. Sample with cubic Hermite between steps. Orientation `rope`: up = unit(A − x), forward = v projected ⊥ up. |
| `hang` | Orientation from the segment keys, plus a sway rotation about the hand point by amp·e^(−(τ−t0)/decay)·sin(2π·hz·(τ − t0)). Solved **after** the layers: compute the palm offset from the root by FK (§3.7), then root position = point − R_root·palmOffset. |
| `follow` | root = (other actor's pass-1 part or witness frame) × off. |
| `transfer` | At t: city ↔ train conversion of the previous end state: p_train = F(t)⁻¹·p_city; v_train = R_F⁻¹·(v_city − v_trainWorld(t)), where v_trainWorld = (0, 0, −v(t)) plus the lurch terms. |

The velocities used by continuity checks, `C.Velocity` and the FX wind streams are central differences of these pure functions, so they do not depend on the frame rate.

### 3.6 Layers and blending

All pose math is done on numbers: each joint is 7 numbers, (qx, qy, qz, qw, px, py, pz) in a preallocated buffer per actor.

1. **Base pose:** identity everywhere.
2. **Layer weight:** w(τ) = weight·smooth3((τ − t0)/blendIn)·(1 − smooth3((τ − (t1 − blendOut))/blendOut)), clamped to [0, 1].
3. **Clip layer.**
   - Local time: `lt = from + ∫ speed dτ`. For speed keys the integral uses the same closed forms as the train, which is how the target's `Slash1` runs at 0.1× through the slow motion.
   - `loop` wraps lt; non-loops clamp to [0, T] and hold the last frame.
   - Sample: binary search on `times`, or index for uniform clips; then slerp/lerp between the two frames.
   - `rootMotion = "stripXZ"` zeroes the Root x/z translation; `"strip"` zeroes all of it. The root track owns travel, per [Separating body motion from travel distance](../../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Separating%20body%20motion%20from%20travel%20distance.md).
   - `additive`: the delta to `additiveRef` is applied.
4. **Key layer.**
   - Pose keys become quaternions through `CFrame.Angles` at load (the engine's own Euler order).
   - `squad`: the control quaternions sᵢ = qᵢ·exp(−(log(qᵢ⁻¹qᵢ₊₁) + log(qᵢ⁻¹qᵢ₋₁))/4) are precomputed. Then squad(u) = slerp(slerp(qᵢ, qᵢ₊₁, u), slerp(sᵢ, sᵢ₊₁, u), 2u(1 − u)), with u eased.
   - `hold = n` keeps the key pose for n frames before the next segment starts.
   - Translations use the same eased u (Catmull–Rom when four keys exist).
5. **Blend.** `override`: acc = slerp(acc, layer, w) per masked joint (same for translation). `additive`: acc = acc·slerp(I, Δ, w) in joint space.
6. **Noise.** Additive small rotation about each of the joint's X/Y/Z axes: amp·(sin(2π·f·τ + φ₁) + 0.5·sin(2π·1.7f·τ + φ₂) + 0.25·sin(2π·2.9f·τ + φ₃))/1.75, where the phases come from `seed`. The bound is |amp|.
7. **slerp.** It flips the sign when dot < 0 and falls back to nlerp when dot > 0.9995.

Squad is used where held key poses must pass through without overshoot. It is deterministic and needs no smoothing pass, so strikes keep their snap ([Preserving snap when smoothing noisy motion](../../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Preserving%20snap%20when%20smoothing%20noisy%20motion.md)).

### 3.7 Rig geometry and constraint solvers

`C.Bind` reads each double's Motor6Ds. `CinematicActors104` disables them, but C0/C1 stay readable. For joint j with Part0 = Torso (HRP for the Root joint):

```
pivot_j  = C0_j.Position                         -- torso space (already scaled with the model)
K_j      = C0_j.Rotation * C1_j:Inverse()          -- so Part1 = Torso * CFrame.new(pivot_j + t_j) * q_j * K_j
reach_j  = K_j * witnessLocal                      -- vector from the pivot to a limb witness
Torso    = rootCF * Root(q, t)                       -- RootJoint C0 = C1 = R, so Torso = HRP * p_Root
```

At scale 1 this reproduces the measured `StarterCharacter`:
- shoulders: pivots (±1, 0.5, 0); palm reach (±0.5, −1.5, 0) for the right and left arm, length 1.581;
- hips: pivots (±1, −1, 0); sole reach (∓0.5, −2, 0), length 2.062;
- head: centre at (0, 1, 0) + q·(0, 0.5, 0).

Pose translations are multiplied by the actor scale s before use. The engine does not scale `Transform`; C0/C1 are already scaled in a scaled clone.

**Two-DOF aim (shared by plant, hand and strike).**

```
d0 = Torso.Rotation * (q_j * reach_j)          -- current limb direction (world)
P  = Torso * (pivot_j + s * t_j)               -- pivot (world)
d1 = unit(X - P)                               -- desired direction to the target point X
D  = Q.between(unit(d0), d1)                   -- shortest-arc quaternion (stable fallback axis near 180 deg)
q_j' = (TorsoRot^-1 * slerp(I, D, w) * TorsoRot) * q_j   -- pre-multiplied in torso space, so twist about the limb axis is kept
residual = | |X - P| - |reach_j| |              -- reported, never hidden
```

- **plant:** X = the plant point (`"auto"` = the sole witness at t0, evaluated at bind). The residual over 0.05 is a QA-ANI-05/07 failure for C2/C3 root keys, not something the solver may stretch.
- **hand:** X = the target point; weight from `weightKeys`.
- **strike:** X = the other actor's witness. The weight is a bell centred on t: w = smooth(1 − |τ − t|/window), and it stays 1 over [t, t + hold/60]. The hit-stop freeze holds the pose there anyway.
- **look:** split in two. The `rootShare` yaw (≤ 30 %) is applied in pass 1 before the plants, because a later Root yaw would move planted feet (conflict K8). The neck aim is applied last, clamped to `maxYaw` and `maxPitch` in torso space. The head leads: the neck aims at target(τ), while the root share aims at target(τ − lead/60).

Residuals per constraint id go to `C.Residuals()`. The harness records them at 240 Hz around contacts for QA-ANI-10.

### 3.8 Target-size adaptation

At `Bind`: s_t = clamp(targetModel:GetScale(), 0.8, 1.6), cross-checked against Torso.Size.Y/2 within 2 %. Outside the range, the clamped value is used and a warning is logged once (brief §9.6). Then:

1. Target witnesses are scaled by s_t (their offsets are part-local at scale 1).
2. Spider-Man's own motion is unchanged; his strike constraints re-aim at the scaled witnesses.
3. At each `scaleShift` key k (contact c), compute w₁ = witness at s = 1 and w_s = witness at s_t, both at τ_c. Then Δz_k = (w₁ − w_s)·ẑ (train z), clamped to ±1.0. Between keys Δz is held and blended with smooth3 over the target's next non-planted interval. A plant interval with a changing Δz is a validator error.
4. The residual target is 0.25 studs at each contact (brief). The worked cases at 0.8/1.0/1.3/1.6 belong to C3.

Spider-Man's own double is handled the same way (s_s from his model; his pose translations scale), though in practice s_s = 1.

### 3.9 Camera rigs

- **Shot choice.** The shot is chosen by real t (binary search), and its paths are evaluated at τ clamped into [t0, t1]. A cut therefore never interpolates across shots (QA-CAM-01), and a shot never extrapolates during a catch-up.
- **Rigs.** Positions use the same centripetal Catmull–Rom and eases as roots:
  - `follow`: the actor root sampled at τ − lag; the offset is rotated by the actor's yaw (or velocity heading).
  - `orbit`: centre + (sin az·r, height, cos az·r) in the reference frame.
- **Aim.** The `aim` target is evaluated with `C.AimPoint`, so the lens never follows limb constraint noise. Lag is time-sampled, never a spring ([Sampling camera motion from time instead of frame count](../../../../01%20Cutscenes/Development%20Studies/Cinematography/Sampling%20camera%20motion%20from%20time%20instead%20of%20frame%20count.md)).
- **Orientation.**
  - base = `CFrame.lookAt(pos, aim, up)`. If |dir·up| > 0.985, `up` becomes the shot's horizontal heading, which is deterministic.
  - Then `* CFrame.Angles(0, 0, rad(roll))`. S03's 180° roll is authored here, about the view axis, with no look-at singularity.
- **Space.** Train shots are composed with F(τ_s).
- **FOV.** keys × (1 + punch(τ)), where punch = Σ amount·e^(−(τ − t)/decay) for τ ≥ t. `speedFov` maps |`C.Velocity`| linearly between (vMin, vMax) to (fovMin, fovMax). Clamped to [8, 100].
- **Shake.** `CinematicMath101.shake(t, seed, 0.2, 0.015, 6, trauma)` (reused; deterministic in t). trauma = Σ trauma·e^(−(t − tᵢ)·decay), capped at 1. It is multiplied by 0 when the player attribute `CameraShake == false` and by 0.4 under `ReducedFlashes` (QA-CAM-08). `drift` adds a 3-sine smooth noise of amplitude ≤ amp degrees under the same flags.
- **DOF.** `FocusDistance` = |lens − focus point|; `InFocusRadius`, `FarIntensity` and `NearIntensity` come from the keys.

### 3.10 Allocation-free design

- Every per-frame table (pose buffers, the two returned pose tables, `dof`, beats, residuals, BulkMoveTo arrays) is created once at `Bind`. The hot path allocates no tables ([Allocation discipline in repeated combat loops](../../../../08%20Scripting%20and%20APIs/Development%20Studies/Luau%20architecture/Allocation%20discipline%20in%20repeated%20combat%20loops.md)).
- CFrame and Vector3 values are not tables. Per actor per frame the composer builds 7 CFrames (root + 6 joints), plus the camera and the train frame.
- Clips are decoded once per client session (cached in `C`), and the pendulums are simulated once per `Load`.

## 4. The stage (`SpiderStage323`)

| API | Behaviour |
|---|---|
| `Stage.new(payload, C, opts)` | Builds the folder `SpiderStage323_<id>` and saves Lighting. Places the city as 319 does (`Spider255Assets.City`, Offset convention: `q.CFrame = O * CFrame.new(Offset) * src.CFrame.Rotation`, the `Role` attribute, the 319 `ROLE` table). Places the track the same way (`Spider323Assets.Track`, 126 parts, city Offsets). Builds the three cars from `Spider323Assets.Train.Nose`/`Mid` (car-local Offsets). Hides other players. Calls `Apply()`. |
| `Stage:Frame("city")` | O |
| `Stage:Frame("train", tau)` | `C.Train(tau)` |
| `Stage:Train(tau)` | Computes F and the 15 part CFrames, then calls `workspace:BulkMoveTo(parts, cframes, Enum.BulkMoveMode.FireCFrameChanged)` (reused arrays). Returns F. |
| `Stage:Update(t, tau)` | Scans late groups every 0.5 s of t (as 319 `_scan`) and applies `light` keys when changed. Stand-ins are swapped for the real train only at a cut (`C.Shot(t)` index change), never mid-shot. |
| `Stage:Ready()` | True when (a) the city is complete (groups = children of `City`), (b) the track parts placed equal `Spider323Assets.Track:GetAttribute("PartCount323")` (126) and the car templates equal `Train:GetAttribute("PartCount323")` (10), and (c) every MeshId placed has a `ContentProvider:GetAssetFetchStatus` other than Loading/None. A failed fetch counts as done. |
| `Stage:Destroy()` | Idempotent. Restores Lighting and the parked map objects, unhides players, disconnects, destroys the folder. |

**Part properties.** Every placed part is set to `Anchored = true, CanCollide = false, CanTouch = false, CanQuery = true, Locked = true`. CanQuery stays true for the harness raycasts. No plugin-only property is written.

**Fallbacks** (brief §9.8). Each is warned once with a reason code (`stage_city_missing`, `stage_train_missing`).
- **City groups missing at 1.00 s:** the 319 `Fallback316` slabs.
- **`Spider323Assets.Train` missing:** per car, three SmoothPlastic blocks. The body is 8.0 × roofH × 22.4, grey RGB(165,168,172), from the beam top to the roof. The stripe is 8.1 × 1.6 × 22.4, RGB(90,94,100), at 3.3 above the beam top. The undercarriage is 7.36 × 2.4 × 22.4 below the beam top.
- **Track missing:** one beam Part 5.12 × 7.36 × 1305 (Concrete material) with its top at y = 48, spanning z −400 … 905, and no pylons.

All of these are degraded modes, not the design ([Cinematic interruption with a useful fallback shot](../../../../01%20Cutscenes/Development%20Studies/Cinematography/Cinematic%20interruption%20with%20a%20useful%20fallback%20shot.md)).

**Lighting** (brief §4.5, applied in `Apply`).
- **Saved and restored:** `ClockTime, Brightness, Ambient, OutdoorAmbient, FogStart, FogEnd, FogColor, EnvironmentDiffuseScale, EnvironmentSpecularScale, GeographicLatitude, ColorShift_Top, ColorShift_Bottom, ExposureCompensation`.
- **Map objects:** the map's Atmosphere, Sky and Clouds are parked by reference (`Parent = nil`, never into our folder).
- **Golden hour:** ClockTime 17.6, latitude 41, Brightness 2.0, Ambient (120,105,110), OutdoorAmbient (165,140,135), ColorShift_Top (255,200,140), ColorShift_Bottom (80,90,140), EnvironmentDiffuseScale .6, EnvironmentSpecularScale 1, FogStart 0, FogEnd 100000, ExposureCompensation 0 ⟂C4.
- **Atmosphere** `SpiderAir323`: Density .30, Offset .12, Haze 1.4, Glare .3, Color (236,182,150), Decay (110,96,150).
- **Sky:** no Sky instance, so the default Roblox sky renders (no new texture).
- **`light` key whitelist:** ClockTime 17.0–18.2, Brightness ≤ 2.2, ExposureCompensation −0.5..0.5, Ambient, OutdoorAmbient, ColorShift_Top, ColorShift_Bottom, plus the Atmosphere's Density, Haze, Glare, Color and Decay.

**Hiding other players.** Every other player's character parts get `LocalTransparencyModifier = 1` at `new`. `CharacterAdded` (for players present) and `PlayerAdded` are hooked so characters that respawn or join during the scene are hidden too. 319 missed these.

## 5. The director (`SpiderDirector323`)

### 5.1 Module top level

The module's top level must never yield or fail. `UltimateClient101`'s `need()` caches the first director that requires; a failure would permanently downgrade every Spider-Man scene on that client to 319.

- `require` only `CinematicActors104`, `SpiderChoreography323`, `SpiderStage323`, `SpiderFX323U`, `CinematicMath101` and `UltimateConfig101`. None of them touches the data at load.
- **Preload:** copy 319's preload for both `Spider255Assets` and `Spider323Assets` (MeshParts, Decals, Textures, SurfaceAppearances → `ContentProvider:PreloadAsync`). Start it when each folder exists, or when it arrives (one `Folder.ChildAdded` connection, disconnected once both are seen).
- **Warm-up:** if `Players.LocalPlayer.Character` has `Hero == "SpiderMan"` (the likely caster), `task.defer(C.Load)`. Other clients load lazily in `new()`, which is hidden under the black cold open. This keeps the 322h client-heap gain for bystanders ([Client heap pass 322](../../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Client%20heap%20pass%20322.md)).
- `player = _G.QAPlayer188 or Players.LocalPlayer` (the harness hook, as 319).

### 5.2 `Director.new(payload)`

1. Create `self` with `participant = player.Character == payload.caster or player.Character == payload.target`, `alive = true`. **Bystanders return here** with no-op `Update`/`Destroy`: no data load, no instances.
2. Decide which cut to play from the effective profile (`UltimateConfig101.ForHero("SpiderMan")`).
   - If `Duration ~= 28.5` (kill switch set, §9.5), return `Fallback319(payload, false)`.
   - If `C.Load("strict")` fails, warn once (`spec_invalid: <first error>`) and return `Fallback319(payload, true)`.
3. Inside `xpcall`:
   1. acquire the lease (§5.3);
   2. `self.stage = Stage.new(payload, C, {low})`;
   3. `self.actors = Folder "SpiderActors323_<id>"`;
   4. `self.sp = assert(Actors.new(payload.caster, self.actors))`, then `self.tg` (the order matters for restore);
   5. `C.Bind(self.sp.model, self.tg.model)`;
   6. dress: the head under the mask (319 `_dress`); the warm key PointLight on Spider-Man (255,196,160), brightness .7, range 7, at Torso (0, 1.2, −3); the cool rim on the target (120,150,255), brightness 1.0, range 7, at Torso (0, 1.8, 2.6) ⟂C4;
   7. `self.fx = FX.new(self.stage, self.sp, self.tg, C, payload, {low})`;
   8. `self:_ui()`.
4. If setup fails: `self:Destroy()` (full restore), warn `setup_failed`, and return `Fallback319(payload, true)`. If that also fails, rethrow.
5. Attach audio: `pcall(CinemaAudio264.Attach, self, C.AudioView, CinemaCues264.Spider323)`.
6. Watchdog (not under the harness): `task.delay(28.5 + 4, function() if self.alive then self:Destroy() end end)`.
7. Record `self.t0clock = os.clock()` and the per-phase timings (§10).

### 5.3 The camera lease

This follows brief §9.7 and the vault's lease contract ([Camera ownership as a temporary lease](../../../../01%20Cutscenes/Development%20Studies/Cinematography/Camera%20ownership%20as%20a%20temporary%20lease.md); Engineering Recipe 06).

- **Acquire.**
  - Save `CFrame, Focus, FieldOfView, CameraType, CameraSubject`, `UIS.MouseBehavior`, `UIS.MouseIconEnabled`.
  - `self.lease = HttpService:GenerateGUID(false)`.
  - `player:SetAttribute("CameraLease323", self.lease)`, `player:SetAttribute("Cinematic101Active", true)`.
  - `MouseBehavior = Default`, `MouseIconEnabled = false`.
- **Update.** If `player:GetAttribute("CameraLease323") ~= self.lease`, another owner took over: set `self.leaseLost = true` and call `self:Destroy()`, which restores everything except the camera (QA-LIF-05). Otherwise write `CameraType = Scriptable`, `CFrame`, `FieldOfView` and `Focus = CFrame.new(focus)` every frame.
- **Release** (inside `_restore`, idempotent). If the lease attribute still equals ours:
  - restore the camera fields (the subject falls back to the current character's Humanoid when the saved one has no parent) and the mouse;
  - clear `CameraLease323` and set `Cinematic101Active = false`.

  Otherwise skip the camera and both attributes.

`UltimateClient101` always calls `stop("replaced")` (our `Destroy`) before the next director's `new`, so in Play the lease mostly guards against harness and future-code orderings.

### 5.4 UI and post

ScreenGui `SpiderCinematic323` (`ResetOnSpawn = false, IgnoreGuiInset = true, DisplayOrder = 200, ZIndexBehavior = Sibling`) under `player.PlayerGui`. Contents (319 values unless marked):

| Element | Z | Properties |
|---|---|---|
| vignette ImageLabel | 8 | `rbxassetid://73347925956974` (319's sheet), ImageColor3 RGB(18,16,26), Size 1.05, alpha from the grade `vig` and the pulses |
| warm flash Frame | 9 | RGB(255,170,110); never white; 2 real frames at the declared hits; transparency .78–.90 ⟂C4 |
| letterbox bars | 20 | black; height = floor(ViewportSize.Y·0.10) each |
| subtitle TextLabel | 25 | Montserrat SemiBold, white, stroke .55, `ExactType224 = true`, UITextSizeConstraint 14–30, anchor (.5, 1) at (.5, .885), size (.8, .05) |
| fade Frame | 40 | black |

**Hidden UI.** CoreGui Chat, PlayerList, Backpack, Health and EmotesMenu are saved and disabled. Every other ScreenGui is disabled, including ones added during the scene (`PlayerGui.ChildAdded`).

**Post effects** (Lighting, our names): `SpiderGrade323` (ColorCorrection), `SpiderBloom323` (Intensity .3, Size 22, Threshold 1.25) and `SpiderFocus323` (DepthOfField). Every other enabled `PostEffect` is disabled and re-enabled at restore ([Local post-processing without leaking into gameplay](../../../../01%20Cutscenes/Development%20Studies/Cinematography/Local%20post-processing%20without%20leaking%20into%20gameplay.md)). `CinemaPost132.Begin` runs after `new` and adds its own `CinemaRays132` (intensity .05); that object belongs to it.

**Flags read each frame:** `ReducedFlashes`, `HitFlash`, `CameraShake`, `Subtitles`, `EffectsQuality` (player attributes written by `UniverseMenu`). `low` = `SavedQualityLevel` 1–3, or `EffectsQuality == "Low"`, or `ReducedFlashes`.

### 5.5 Update order

```lua
function Director:Update(t)                 -- wrapped by CinemaAudio264 (its step uses the same t)
	if not self.alive or not self.participant then return end
	local ok, err = pcall(self._update, self, t)
	if not ok then warn("[SpiderDirector323] update_error: " .. tostring(err)); self:Destroy() end
end
function Director:_update(t)
	if not self:_leaseOk() then return self:Destroy() end
	if t >= RESTORE_AT then return self:_endCover(t) end    -- 5.6
	local tau = C.Tau(t)
	self.stage:Train(tau)
	self.stage:Update(t, tau)
	local rs, ps = C.Spider(tau); self.sp:Pose(rs, ps)
	local rt, pt = C.Target(tau); self.tg:Pose(rt, pt)
	local cf, fov, focus, shot, dof = C.Camera(tau, t, self.flags)
	local cam = workspace.CurrentCamera
	cam.CameraType = Enum.CameraType.Scriptable; cam.CFrame = cf; cam.FieldOfView = fov; cam.Focus = CFrame.new(focus)
	self.fx:Update(t, tau)
	self:_present(t, tau, cf, dof, shot)     -- grade, flash, vignette, DOF, bars, subtitles, fade
end
```

`debug.profilebegin("SpiderDirector323")`/`profileend` brackets `_update` for the MicroProfiler (§10).

### 5.6 Readiness hold and the end cover

**Opening.** Black is always shown in [0, 0.30) (S00). `readyT` = the first t ≥ 0.30 at which `stage:Ready()` and the preload are done, or 1.00, whichever comes first. The fade is 1 − smooth3((t − readyT)/0.20). After 1.00 the scene plays regardless. The clock never waits ([Distant cinematic staging and streamed content](../../../../01%20Cutscenes/Development%20Studies/Cinematography/Distant%20cinematic%20staging%20and%20streamed%20content.md)).

**Late start.** If the first `Update` arrives with t > 1.00 (a late `Start`), there is no hold.

**End.**
- `COVER = 28.00` (`returnCover`).
- The fade goes to black as smooth3((t − 28.00)/0.30).
- `RESTORE_AT = 28.30`: at the first frame with t ≥ 28.30, the fade is opaque, `_restore()` runs, and the letterbox and subtitles are hidden.
- From 28.30 to 28.50 the fade lifts to the restored gameplay view (319's pattern).
- `UltimateClient101` calls `Destroy` at 28.50, and the server's `Stop` follows. The bodies are back from 27.50 (RETURN310).

This resolves the brief's contradiction (conflict K4).

### 5.7 Error policy, restore and `Destroy`

- **Error boundaries.**
  - `new`: one `xpcall` around setup.
  - `Update`: one `pcall` around `_update`.
  - `CinemaAudio264` has its own `pcall`, and the FX wraps each web call in `pcall` (319 pattern).
  - Every warning uses a stable reason code (`update_error`, `setup_failed`, `spec_invalid`, `lease_lost`, `stage_train_missing`, `web_cap_refire`) and is printed at most once per scene ([Error boundaries that preserve useful failure information](../../../../08%20Scripting%20and%20APIs/Development%20Studies/Luau%20architecture/Error%20boundaries%20that%20preserve%20useful%20failure%20information.md); Engineering Recipe 09).
- **`_restore()`** (guarded by `self.restored`; reverse creation order):
  1. disconnect the director's connections;
  2. `fx:Destroy()`;
  3. `tg:Destroy()`, then `sp:Destroy()` (each restores the real body's hidden state);
  4. the actors folder;
  5. our post effects, then re-enable the map's;
  6. `stage:Destroy()`;
  7. re-enable hidden ScreenGuis, restore CoreGui;
  8. the lease release (§5.3).
- **`Destroy()`:** `if not self.alive then return end; self.alive = false; self:_restore(); gui:Destroy()`. A second call is a no-op on every path: completion, server `Stop`, a client failure path (`actor removed`, `respawn`, `render error`, `replaced`, `script removed`), the watchdog, or the harness.

### 5.8 The 319 fallback and the time remap

`Fallback319(payload, remap)` requires `SpiderDirector319` (its data ships in the same SpiderMan stream entry) and returns a thin wrapper:

```lua
local function remapT(t)  -- 323 timing (28.5 / 17.0) onto the 319 cut (26 / 16.3): damage aligned, full length covered
	if t <= 17 then return t * 16.3 / 17 end
	return 16.3 + (t - 17) * 9.7 / 11.5
end
-- wrapper: Update(t) -> d:Update(remap and remapT(t) or t); Destroy() -> d:Destroy(); participant = d.participant
```

- With the remap, 319's kick lands at the server's 17.00, and 319 restores at its 25.65, which is real 28.09 (after the bodies return at 27.50).
- Without the remap (kill switch, config at 26 / 16.3), 319 plays exactly as before.

319 attaches its own audio and runs its own watchdog.

### 5.9 Timing contract with `UltimateService101`

| Server (elapsed = server now − startedAt) | Client |
|---|---|
| `TryActivate`: startedAt = now + 0.25. Freeze both actors: anchored, `CinematicUntil = BusyUntil = startedAt + 29.0`, ForceField. `FireAllClients("Start", {id, hero, caster, target, origin, targetPosition, startedAt, duration = 28.5, impactAt = 17.0, seed, anchor})` | `start()`: waits ≤ 3 s for `AS310.has("SpiderMan")`, then `stop("replaced")`, then `director.new` for **every** client (bystanders return a no-op), then `CinemaPost.Begin` for participants. |
| elapsed < 0 | t clamps to 0: black, letterbox. |
| 0 ≤ elapsed < 27.50: both bodies parked at HOLD310 (12000, 4000, 40000) | Doubles play at O; streaming focus stays near HOLD310 (both actors within 14 studs; `StreamingMinRadius` 64). |
| elapsed ≥ 17.00 (first Heartbeat): `CityDestruction.Blast(targetPosition, …)`; `Combat.Hit(caster, target, 100)`; splash | τ = t = 17.00 is the contact frame C-25. The synced clock error is about RTT/2; the hit lands within one server frame (≤ 1/60 s) of 17.00 server time. Damage numbers and health replicate one-way latency later; participants see no HUD during the scene. |
| 27.50: bodies return to their frames | 28.00 fade, 28.30 restore under black, 28.30–28.50 fade-in. |
| 28.50: `finish("Complete")`: restore, knockdown + push, `FireAllClients("Stop")` | First frame with realElapsed ≥ 28.5: `stop("complete")` → `Destroy`; the later `Stop` is ignored (no active scene). |
| Abort (participant left or changed character, arena changed, death before damage, actor interrupted): `finish(reason)`, refund if not committed | `Stop` → `Destroy` at any t. Client-only exits: `actor removed`, `respawn`, `render error`, `setup error`. |

**Pre-existing edge, not fixed here:** a `Stop` that arrives while `start()` is still waiting in `AS310.await` is ignored, and the scene then plays locally in full. It is recorded for the lead.

**QA-LIF-07 reading:** the server log time of `Combat.Hit` is within one server frame of startedAt + 17.00, and the client contact frame is τ = 17.00 on the synced clock. "± 1 frame" cannot apply to the replicated damage number (conflict K10).

## 6. The FX module (`SpiderFX323U`)

### 6.1 API

| Member | Behaviour |
|---|---|
| `FX.PRESETS` | Table of named templates, filled by C4: `{emitters = {{props = {...}, emit = n, timeScaled = bool}}, light = {color, range}, trail = {...}}`. Textures come only from `VFXTextures181` (17 keys, e.g. `VFX_flare`, `VFX_shockwave_ring`, `VFX_spark_streak`, `VFX_smoke_puff`, `VFX_wind_strip`, `VFX_trail_soft`). |
| `FX.new(stage, sp, tg, C, payload, opts)` | Builds the folder `SpiderFX323U_<id>`, one pooled carrier set per preset (2 carriers each, so bursts can overlap), the limb trails on the doubles (attachments named `Smear323a/b`, tracked for destroy), and one hit PointLight. Web colour = `W.colorFor(payload.caster)`. |
| `FX:Update(t, tau)` | In order: the web schedule; bursts on the τ cue window; streams; trails; lights; TimeScale; the cap watchdog; then `W.Step(0)`. |
| `FX:Destroy()` | Idempotent. Kills every handle we own (`h:kill()` in pcall), releases the cocoon, retires our splats (`life = 0`), destroys our attachments and the folder. **Never** calls `W.clear()`: the pools are shared with the kit. |

### 6.2 Webs

For each row:
- **Fire.** When fire ≤ τ < release and the row has not fired, call `W.fire{from = W.wrist(model, side) | {part, off}, to = point | {model, off}, travel = stick − fire, width, color, normal, slack, splat, tag = "Spider323"}`. If τ − fire > 0.25 (late start), use `travel = 0.01`.
- **Tension.** Follows the tension keys (default 0 before `taut`, 1 after).
- **Yanks.** `h:yank(power)` fires on crossing.
- **Release.** At release: `snap → h:snap()`, `release → h:release(fadeT)`, `cut → h:cut()`, `hold` → nothing.
- **Rewind.** If τ < fire (a scrub or clock jump), the handle is killed and the row re-armed.
- **Cocoon.** `W.cocoon{target = tg.model, life = 28.5 − τ + 1, color}` at its `at`.

`SpiderWebs316` times travel, springs and fades on `W.clock` (real time); with holds of at most 3 frames and no web in the slow motion, the drift stays ≤ 0.05 s.

**Cap watchdog.** `W.CAP` (16) is shared with every kit web on this client. A bystander's swing could otherwise snap one of our strands. Every frame, any row that should be alive (stick ≤ τ < release, not ended by us) whose handle has `alive == false` is re-fired with `travel = 0.01` and its current tension, and `web_cap_refire` is logged once. This keeps QA-WEB-05 true without editing `SpiderWebs316`.

**Endpoint order.** `W.Step` runs on `RenderStepped`. The director runs in `BindToRenderStep`. The imported docs snapshot lists both under Render/PreRender but does not state their relative order. A web resolved before our posing would trail the wrist by v·dt (0.6 studs at 36 studs/s and 60 fps). So `FX:Update` ends with `W.Step(0)`. With dt = 0, the springs, the vibration decay and the k easing are all multiplied by zero. The endpoints and the time-based waves are re-resolved against this frame's poses whatever the order, and dynamics still advance once per frame. In the harness `W.manual = true`, and the harness calls `W.Step(dt)` after `Update`.

### 6.3 Frame-rate independence (the two v319 defects designed out)

- **Hit light.** brightness = peak·(1 − smooth3((τ − τ_hit)/dur)) for 0 ≤ τ − τ_hit ≤ dur, else 0. It is a pure function of time. The light holds during the hit-stop because τ is frozen.
- **Wind and speed streams.** Rate = rateMax·clamp((|v_rel| − vMin)/(vMax − vMin), 0, 1). v_rel comes from `C.Velocity(actor, τ)`, minus the train velocity for train-relative streaks, never from displacement per frame. `ParticleEmitter.Rate` is per second and engine-timed.
- **Trails.** Enabled windows on τ; `Lifetime` is engine-timed.
- **TimeScale.** k = `C.TimeScale(t)` is written to every `timeScaled` emitter only when it changes: 0.05 in holds, the authored curve in the slow motion.
- **QA-VFX-03.** The harness steps the same run at 30, 60 and 144 Hz and compares the number of bursts emitted, the light values at named instants, and the stream rates (within 10 %).

### 6.4 The cue window

Bursts, yanks and screen flashes use the half-open interval (prev, cur]:
- A cue fires when prev < τ_cue ≤ cur and cur − τ_cue < 0.25 (LATE, as `CinemaAudio264`).
- If cur < prev (rewind), every cue with time > cur is re-armed and nothing fires.

This is Engineering Recipe 11's `CueWindow` contract. It is the only state in the presentation path.

## 7. The harness (`SpiderUltPreview323`)

### 7.1 One-call sessions

The rule "Edit-mode previews only, cleaned up in the same call" (brief §1.2-12) makes every harness call **atomic**: setup → commands → teardown in one `execute_luau` call. Teardown runs even if a command fails.

```lua
require(game.ServerStorage.SpiderUltPreview323:Clone())({
	{ "setup", { targetScale = 1.0, flags = { ReducedFlashes = false, CameraShake = true }, audio = false } },
	{ "validate" },
	{ "run", { t0 = 0, t1 = 28.5, hz = 60 } },
	{ "probe", { name = "joints", t0 = 0, t1 = 28.5, hz = 60 } },
	{ "export", { frames = { 612, 1020, 1497, 1680 } } },
	{ "interrupt", { at = 12.0 } },
})  -- returns a JSON string (HttpService:JSONEncode), summary first, at most 150,000 characters
```

### 7.2 Commands

| Command | What it does |
|---|---|
| `setup` | Clones the 323 modules plus `SpiderWebs316`, `CinemaAudio264`, `CinemaCues264` and `CinematicActors104` into `RS.SpiderCombat`, swapping the originals out (the 319 pattern). Borrows `SpiderData323` (+ children), `Spider323Assets` and `Spider255Assets` from `SS.OnDemand310` as `Archivable = false` clones ([Client heap pass 322](../../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Client%20heap%20pass%20322.md) borrowing rule). Snapshots Lighting, post-effect states, the camera, and the child counts of Workspace, Lighting, `workspace.CurrentCamera`, StarterGui and SoundService. Builds a dressed Spider-Man double (`RosterWardrobe.Apply`) and a target from `StarterCharacter`, scaled with `Model:ScaleTo(targetScale)`. Sets the `_G.QAPlayer188` fake player (PlayerGui = a folder under StarterGui, attributes from a Configuration). Sets `W.manual = true; W.clock = function() return S.t end`. Calls `Director.new(payload)` with `startedAt = 0`. |
| `step t` | `S.t = t; dir:Update(t, 1/60); W.Step(1/60)` |
| `run t0 t1 hz` | Loops `step` at `1/hz`. Records per-frame timings (`os.clock`) for `C.Tau..Camera` (composer), `Pose` ×2, `fx:Update` and the whole `Update`, plus the live web line count. |
| `validate` | `C.Validate(spec, "strict")` plus the validator self-test (§2.10). |
| `probe {name, …}` | Runs `PROBES[name](S, args)`; the probe bodies are C8's. |
| `export {frames}` | For each frame: camera CFrame and FOV, each double's six limb + head part CFrames and sizes, the three car root CFrames, and the web endpoints. Used for offline stills (Studio's viewport renders dark). |
| `interrupt {at}` | Runs to `at`, calls `dir:Destroy()`, then compares the snapshot (QA-LIF-02/03). |
| `lease {at}` | Writes a foreign `CameraLease323` at `at`; expects no camera restore and full object cleanup (QA-LIF-05). |
| `fallback {missing = "assets"\|"data"}` | Hides the borrowed folder and expects stand-ins (QA-LIF-06) or the 319 delegate. |
| `legacy319 t` | The 319 rows through a clone of `SpiderChoreography319` (borrowing `SpiderData319`), for C8's probe self-test that must reproduce 81/29/16. |
| `teardown` (implicit) | `dir:Destroy()`. Records `W.Count()` (must be 0, 0 before cleanup), then `W.clear()` (Edit only, no kit webs exist). Destroys every `*323*` / `QA_*` object from this session. Restores Lighting, post effects, the camera and the swapped modules. Clears `_G.QAPlayer188` and `_G.P323`. Compares the counts against the snapshot. |

### 7.3 Probe API given to C8

`PROBES[name] = function(S, args) return resultTable end`. `S` exposes:
- `S.C` (the composer clone, loaded and bound), `S.dir`, `S.stage`, `S.fx`, `S.W`, `S.sp`, `S.tg`;
- `S.pose(actor, tau)` → rootCF and a pose copy;
- `S.witness(actor, name, tau)`;
- `S.camera(t)` → cf, fov, shotId;
- `S.train(tau)`;
- `S.residuals()`;
- `S.counts()`;
- `S.lighting()` (snapshot);
- `S.timeit(fn)`;
- `S.raycast(origin, dir, filter)` (city + track + train only).

The composer is pure, so the motion and camera probes can sample at 240 Hz without stepping the director. The FX and web probes must step in order.

Testing rules ([Testing](../../../../10%20Optimization%20and%20QA/Production%20Guides/Testing.md)): the harness never `require`s live game modules directly (clones only), uses no loops beyond the synchronous command loop, and makes no connections.

## 8. Asset copy procedure and gate G1

### 8.1 Measured inputs (recovery save, identical to `truth_monorail.json`)

| Source | Facts |
|---|---|
| `SS.Monorail188Assets.M188_Monorail` (Model) | 74 MeshParts; all rotated 180° about Y. **Copy, never move**: `Monorail188Server` moves these parts into the Metropolis map at runtime. |
| `M188_MR_Car_Nose_*` (5) and `M188_MR_Car_Mid_*` (5) | Car origin (beam contact) at (0, 0, 0) ± 0.002 (`CAR_CENTRE` check). Body top at 6.03 (both cars). Nose chrome top 6.55. Nose chrome tip z −7.116. Body lengths 13.902 (Nose) and 14.0 (Mid). Undercarriage ends ±7.3. Monorail beam top `YTop = 48`. |
| `M188_MR_Beam_06_Concrete` / `_Steel` | 3.20 × 4.60 × 92.02 and 2.90 × 0.75 × 92.02; Steel centre 0.725 above the Concrete centre. Straight. |
| `M188_MR_Beam_13` | 3.21 × 4.64; nearly straight, not used. |
| `M188_MR_Beam_15` | 3.34 × 4.85; **bent**, excluded (conflict K2). |
| `M188_MR_Pylons_5_Stone/Bronze/Gold` | **A single pylon** at (183, −129): Stone 4.6 × 37.5 × 6.6 (bottom y 3.0), Bronze 4.12 × 39.2 × 5.34 (top 45.8), Gold 2.56 × 1.24 × 1.24 (centre 33.8). |
| `M188_MR_Pylons_4_*` | A 268-stud row mesh that includes a corner pylon and the Bessolo station gap. Not straight (conflict K1). |
| Materials (`Monorail188Server` prep) | Body/Stripe/Undercarriage SmoothPlastic; Chrome Metal, Reflectance .35; Glass Glass, Transparency .1, Reflectance .3; Concrete Concrete; Steel Metal; Stone Limestone; Bronze/Gold Metal. |

### 8.2 The procedure

One Edit-mode `execute_luau` call that builds and checks; Play stopped. It must be idempotent: refuse if `Spider323Assets` exists unless it carries `Built323`, and in that case rebuild it.

1. Assert that the source has 74 MeshParts and that every part named below exists with the sizes in §8.1 (±0.005).
2. Create `SS.OnDemand310.Spider323Assets` (Folder) with attributes `Built323 = "2026-10-xx"`, `Source = "ServerStorage.Monorail188Assets"`, `Scale = 1.6`, `PartCount323 = 136`; children `Train` (`PartCount323 = 10`) with `Nose` and `Mid`, and `Track` (`PartCount323 = 126`) with `Beam` and `Pylons`.
3. **Cars.** For each `M188_MR_Car_<Kind>_<Role>`:
   - `q = src:Clone()`; `q.Size = src.Size * 1.6`; `q.CFrame = CFrame.new(src.Position * 1.6) * src.CFrame.Rotation`;
   - attributes `Offset = src.Position * 1.6`, `Role`, `Car = Kind`, `Src323 = src.Name`;
   - the prep material table; `Anchored, CanCollide = false, CanTouch = false, CanQuery = true, CastShadow = true, Locked = true`;
   - keep the Color and TextureID (the stripe texture is kept; the body stays the mesh's grey);
   - name `T323_<Kind>_<Role>`.
4. **Beam.** For k = 0..14, clone Beam_06 Concrete and Steel:
   - Concrete: Size (5.12, 7.36, 92.02), `Offset = (0, 44.32, −353.99 + 90k)`.
   - Steel: Size (4.64, 1.20, 92.02), `Offset = (0, 45.48, −353.99 + 90k)`.
   - Keep the source rotation. Roles `Concrete`/`Steel`; names `K323_Beam<k>_<Role>`.
   - The segments overlap by 2.02 studs. The south end lies exactly on z_End = −400 (an open stub). The north end (952) is hidden behind FarEndN (890–930). The beam top is at 48.000.
5. **Pylons.** For z_p = −386 + 40k, k = 0..32, **skipping k = 5** (z −186, whose footprint lies inside the south crossing):
   - s_xz = 1.6, s_y = 44.48/42.8 = 1.03925 (the Bronze top meets the scaled beam bottom 40.64 plus the source overlap 2.4 × 1.6).
   - Stone: Size (7.36, 38.972, 10.56), Offset (0, 19.486, z_p).
   - Bronze: Size (6.592, 40.739, 8.544), Offset (0, 24.111, z_p).
   - Gold: Size (4.096, 1.289, 1.984), Offset (0, 32.009, z_p).
   - Names `K323_Pylon<k>_<Role>`.
   - The last pylon's south face is at −391.28, an 8.7-stud stub (brief 6–10). The k = 13 pylon ends at 139.28, 0.72 before the north crossing.
   - The undercarriage bottom (45.60) clears the pylon top (44.48) by 1.12.
6. **Verify and report:** the counts (10/30/96), the beam top max Y = 48.00, no Stone footprint intersecting z ∈ [140, 158] or [−194, −178], and the totals.

### 8.3 Expected placement (verify after copying)

| Car | Part | Scaled size | Offset (car-local) |
|---|---|---|---|
| Nose | Body | 8.000 × 9.453 × 22.243 | (0, 4.922, 0.078) |
| Nose | Chrome | 8.032 × 11.152 × 22.586 | (0, 4.904, −0.093) |
| Nose | Glass | 7.904 × 4.254 × 22.243 | (0, 5.712, 0.078) |
| Nose | Stripe | 8.096 × 3.102 × 22.243 | (0, 3.280, 0.078) |
| Nose | Undercarriage | 7.360 × 10.720 × 22.723 | (0, 2.960, 0.318) |
| Mid | Body | 8.000 × 9.088 × 22.400 | (0, 5.104, 0) |
| Mid | Chrome | 8.032 × 6.112 × 22.400 | (0, 2.384, 0) |
| Mid | Glass | 7.904 × 2.432 × 22.400 | (0, 6.624, 0) |
| Mid | Stripe | 8.096 × 2.592 × 22.400 | (0, 3.536, 0) |
| Mid | Undercarriage | 7.360 × 10.720 × 23.360 | (0, 2.960, 0) |

**Derived layout** (train-space origin = the nose's frontmost point, its chrome tip):
- Car roots at z 11.386 (Nose), 34.586 (Mid) and 57.786 (NoseRear, yaw 180°), all at y = −roofH.
- Body spans: Nose [0.34, 22.59], Mid [23.39, 45.79], Rear [46.59, 68.83]; the rear tip is at 69.17.
- The undercarriages reach 0.48 into each 0.8 gap, so the couplers meet.
- Expected roofH = 9.648 (brief ≈ 9.4).
- The Nose chrome rises to 10.48 (0.83 above the roof plane), so G1 must find the walkable surface on the nose roof (the target lies there from 17.50).

### 8.4 Gate G1 (look-dev)

- **G1-offline (now, optional pre-gate).** Open `Blender/Metro186/Monorail188/out/monorail.blend` (the same meshes; `render.py` is the existing preview script). Scale one Mid car ×1.6 next to a 2×2×1 / 1×2×1 R6 block figure (5 studs tall). Apply sun elevation and azimuth equivalent to ClockTime 17.6 at latitude 41, sun toward −z. Render at 4, 12 and 40 studs to `04 Characters and Pop Culture/SMASH Roster/Media/Spider 323/G1-offline-*.png`. Evidence level: offline render, not the game.
- **G1 (Studio, when it returns).** One atomic harness session:
  - place the copied Mid car and a dressed double under the stage lighting;
  - **measure** roofH and roofHW by downward raycasts every 0.25 studs across x and every 2 studs along z, filtered to the car parts; roofHW = the half-width where the hit height stays within 0.15 of the roof;
  - measure the nose-front stand point (C-30): the lowest surface with slope ≤ 50°;
  - write the values into the build log and `consts`.

  The stills need the scene alive across a separate screenshot call. That bends rule 12, so it needs the lead's approval (open question 5). The default is `export` plus an offline render.
- **Decision rule (brief §4.3).** If the car reads untextured or toy-like, change only `trainScale` (1.4–1.8) and colour. If it still fails, stop and report.

## 9. Game edits

### 9.1 Order

The order prevents a 3-second black wait on every client. `AS310.has` requires every listed folder, so a listed but missing folder would stall every Spider-Man start (see the apply checks in §12).

1. Back up all four scripts.
2. Create the new modules and the assets (§8).
3. Add the two VO attributes.
4. Edit `CinemaCues264`.
5. Edit `AssetStreaming310`.
6. Edit `UltimateConfig101`.
7. Edit `UltimateClient101`.

### 9.2 Backups

`ServerStorage.UltimateBackups.<Name>_pre323s` for `UltimateConfig101`, `UltimateClient101` (Disabled = true), `CinemaCues264` and `AssetStreaming310`. An existing backup is never overwritten. The previous attribute values (absent) go in the build log. Disk copies of the before and after sources go to `RobloxGames/StudioBackups323s/`, following the `StudioBackups322` practice ([Backups and naming](../../../../14%20Studio%20Production/Workflows/Backups%20and%20naming.md); [Movement pack 322](../../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Movement%20pack%20322.md) backup practice).

### 9.3 Exact edits (exact-string `Source` replacement, Edit mode)

**`RS.SpiderCombat.UltimateConfig101`.** Insert after line 480, the `end` of the 319 block and before `-- 314: Sukuna`:

```lua
-- 323 (owner 2026-10-22: "the cutscene for spiderman is terrible, make it better"): "The Last Train", 28.5 s, ONE damage
-- event at the flying kick's contact (17.00 = SpiderData323 contact). SpiderDirector323 presents (UltimateClient101
-- V132.SpiderMan; 319, 316 and 255 stay as fallbacks). Applied after the 319 block, so these values win. No in-arena
-- Staging (HOLD310 trip). KILL SWITCH: attribute Spider323=false on this module skips this block (servers started after
-- the change keep the 319 values, and SpiderDirector323 then plays the 319 cut).
do
	local old = Config.Heroes.SpiderMan
	if old and script:GetAttribute("Spider323") ~= false then
		local n = table.clone(old)
		n.Name = "WEB OF MANHATTAN"; n.AuthoredDuration = 28.5; n.Duration = 28.5; n.ImpactAt = 17.0; n.DamageAt = 17.0; n.Timing = nil
		n.RealToAuthored = function(t) return math.clamp(t, 0, 28.5) end
		n.AuthoredToReal = function(t) return math.clamp(t, 0, 28.5) end
		n.Staging = nil
		Config.Heroes.SpiderMan = n
	end
end
```

**`SPS.UltimateClient101`.** Lines 70–71: replace

```lua
	-- 319: the clean-sheet v319 cut (316, then 255 kept as fallbacks)
	SpiderMan={"SpiderDirector319","SpiderDirector316","SpiderDirector255","SpiderDirector197"},
```

with

```lua
	-- 323: "The Last Train" (319, 316, then 255 kept as fallbacks)
	SpiderMan={"SpiderDirector323","SpiderDirector319","SpiderDirector316","SpiderDirector255","SpiderDirector197"},
```

**`RS.SpiderCombat.CinemaCues264`.** Insert C5's `Q.Spider323 = { hush = "contact", stop = "returnCover", beds = {...}, cues = {...}, vo = {...} }` (with its comment block) immediately before the final `return Q` (line 941).
- Only one `hush` exists in `CinemaAudio264`. The second silence before 24.95 must be bed windows ending at `"hushStop"` with fadeOut 0.01, with new beds from `"stop"` ⟂C5.
- Event names resolve through `C.AudioView.Events` (real-time mapped).

**`RS.SpiderCombat.AssetStreaming310`.**
- Line 25: `SpiderMan={"Spider255Assets"},` → `SpiderMan={"Spider255Assets","Spider323Assets"},`
- Line 45: `SpiderMan={"SpiderData319","SpiderData316","Spider255Data","SpiderData197"},` → `SpiderMan={"SpiderData323","SpiderData319","SpiderData316","Spider255Data","SpiderData197"},`

Both replacements touch only those substrings; the line-25 trailing comment stays.

**`RS.SpiderCombat` attributes** (set only if absent): `SpiderVO_DLG01 = "rbxassetid://77175360359742"`, `SpiderVO_DLG04 = "rbxassetid://111000855586601"` (brief Appendix A; DLG02/03/05 are present in the save).

### 9.4 Verification after each edit

- Re-read `Source`.
- Check `#Source` and FNV-1a against the staged manifest (§12).
- `loadstring` compile check.
- Then: `require(Config:Clone()).ForHero("SpiderMan")` gives 28.5/17.0/17.0/Staging nil (QA-CON-01); `V132N.SpiderMan[1] == "SpiderDirector323"` by text search (QA-CON-03); `UltimateService101` hash unchanged (QA-CON-04); `QAUlt188("SpiderMan", "SpiderDirector323")` returns OK; one harness session with `validate` and `run`.

### 9.5 Kill switch and full revert

- **Kill switch:** set attribute `Spider323 = false` on `RS.SpiderCombat.UltimateConfig101`.
  - Config is required once per server and client, so it takes effect for servers started afterwards (publish, or restart servers).
  - The server then runs 26 / 16.3, and `SpiderDirector323.new` sees Duration ≠ 28.5 and plays the 319 cut unchanged.
  - Both sides key off the same config values, so they cannot disagree. No script edit is needed, and no runtime flag can split the timing contract.
- **Full revert:**
  1. Restore the four `_pre323s` backups.
  2. Set the two VO attributes back to absent (optional; harmless).
  3. Leave or delete the new modules and assets. With the config reverted they are inert, and `AssetStreaming310`'s list must be reverted with them.

## 10. Performance plan and risks

| Item | Budget (brief §9.9) | How measured |
|---|---|---|
| Composer per frame (τ, train, both actors, camera) | ≤ 0.25 ms average (share of the 0.6 ms) | harness `run` at 60 Hz, `os.clock` per call, 1,710 frames: average, p95, max |
| Director total per frame (incl. 2× `Pose`, BulkMoveTo, FX, UI) | ≤ 0.6 ms average, ≤ 1.5 ms worst | harness, then a client: MicroProfiler label `SpiderDirector323`, full frame-time series, cold and warm runs ([Frame pacing and tail latency](../../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Frame%20pacing%20and%20tail%20latency.md)) |
| `new()` | ≤ 60 ms | per phase: Load/compile, stage, `Actors.new` ×2 (each), Bind, FX, UI |
| Live web lines | ≤ 10 (cap 16) | `W.Count()` each frame |
| Particles | ≤ 600; bursts as v319 | the sum of `ParticleEmitter` live counts is not readable, so it is estimated from emit counts × lifetimes per frame (C8 method) |
| Continuous emitters | wind ≤ 45/s, brake sparks ≤ 60/s, motes ≤ 30 live | preset rates |
| Lights | ≤ 3, brightness ≤ 2 | validator + runtime count |
| Local parts | city 89 + track 126 + train 15 + carriers ≈ 260 | stage counts; the 126 track parts use 5 MeshIds and the cars 10 (repeated meshes are GPU-instanced) |
| Low / ReducedFlashes | halve particles, drop the hit light, `W.lowFn` halves web segments | QA-VFX tiers ([Graceful visual quality tiers](../../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Graceful%20visual%20quality%20tiers.md)) |

**Known risks and decision rules.**

1. **`CinematicActors104.new` scans `workspace:GetDescendants()` once per actor.** Studio has 145–165 k instances; a streamed client has fewer. If either call exceeds 25 ms on a client, or `new()` exceeds 60 ms, report the measured numbers to the lead. The shared module is **not** edited in this task (brief §9.9). The hitch falls in the black cold open.
2. **`CinematicActors104.Pose` rewrites every hidden source object each frame** (LocalTransparencyModifier/Enabled), which is O(descendants of both real characters). If the two `Pose` calls average over 0.3 ms, report with the descendant counts.
3. **First-scene compile on non-Spider-Man clients.** Clip decoding and pendulum pre-simulation happen in `new()`. The expected cost is 5–20 ms; it is measured. If it is over 30 ms, warm the composer when any participant is Spider-Man (open question 10).
4. **Asset fetch.** The 136 new MeshParts use 15 MeshIds. Readiness covers the fetches; if the hold reaches the 1.00 s cap on a cold client, record how often in the evidence pack.

Every budget claim names its scenario, device, graphics level and cache state ([Performance budgets from repeatable scenes](../../../../14%20Studio%20Production/Knowledge/Concepts/Performance%20budgets%20from%20repeatable%20scenes.md)); a warm desktop capture proves nothing about a cold client.

## 11. Build order with checkpoints

Each step ends with an atomic harness session. Captures go to `04 Characters and Pop Culture/SMASH Roster/Media/Spider 323/` and the log to `build log.md` (formats: C8).

| Step | Build | Checkpoint (pass to continue) | Capture |
|---|---|---|---|
| 0 | Re-check the place against the recovery save (§12); back up the four scripts | all hashes match or are explained | re-check table into the build log |
| 1 | §8 asset copy; G1-offline, then G1 | counts 10/30/96; roofH, roofHW and stand point measured; G1 accepted | G1 stills or offline renders at 4/12/40 studs |
| 2 | Composer core (τ, train, root kinds, clip loaders, key layers, constraints) + validator + harness | validator self-test passes; train self-check (Z0 = 487.508 at vC 36, zNose(24.95) = −398.5); `legacy319` reproduces 81/29/16 | validator report, integrator table |
| 3 | Stage + camera-only pass (mannequin doubles standing on the roof, all 22 shots) | QA-CAM-01..07 on paper; screen direction and geography reviewed before animation | `export` at every shot's key moment → offline stills |
| 4 | Act II bodies (S05–S10) | QA-ANI-01..15 for 5.35–17.55 | contact stills C-09…C-25 |
| 5 | Act I bodies (S02–S04) | swing solver logged (brief §4.6); QA-ANI on 0–5.35 | swan, swing, landing stills |
| 6 | Act III bodies (S11–S16) | QA-ANI on 17.55–28.5; C-30 slide | brace, stop, final image |
| 7 | Webs and FX; lighting and grade | QA-WEB-01..05, QA-VFX-01..04 (30/60/144 Hz) | effects-on stills |
| 8 | Audio (`Q.Spider323`, VO attributes) | QA-AUD-01..03 | cue log |
| 9 | Config, client and streaming edits; full QA §10 | QA-CON-01..04, QA-LIF-01..06 | evidence pack; Play checklist handed to the lead |

## 12. Offline-first notes

**Staging** (reuse the existing pattern; it already works for 323g and the moderation pass).
- Write every new and edited source as files under `RobloxGames/Pending323/spider323/`, with `manifest.json` (target, class, newLen, FNV-1a newHash, baseLen, baseHash, backup, attributes) built by `su323anim/tools/stage.py`.
- The `apply_spider323.lua` installer comes from `tools/apply_template.lua`. It refuses a target whose base hash differs from the recovery save and compile-checks with `loadstring`.
- Two small template changes are needed:
  - resolve a new module's parent at creation time, so the six `SpiderData323` children can follow their parent;
  - run the §8 asset build as a post-step.
- `selene` and `stylua` (in `~/.rokit/bin`) with `su323anim/lint/selene.toml` lint every staged file offline.

**Base hashes from the recovery save** (`#Source` bytes and FNV-1a 32; equal in Studio with the `fnv` function of `apply_template.lua`):

| Module | Bytes | FNV-1a |
|---|---|---|
| `UltimateService101` (must stay unchanged) | 19,415 | 1285630441 |
| `UltimateConfig101` (edited) | 36,281 | 2663849354 |
| `UltimateClient101` (edited) | 65,955 | 3227661589 |
| `CinemaCues264` (edited) | 82,137 | 700332864 |
| `AssetStreaming310` (edited) | 6,144 | 3511051631 |
| `CinemaAudio264` | 7,216 | 3729632234 |
| `CinematicActors104` | 12,176 | 1934075166 |
| `SpiderWebs316` | 24,275 | 1579663719 |
| `SpiderDirector319` | 16,095 | 1561678988 |
| `SpiderChoreography319` | 5,139 | 2770606129 |
| `SpiderStage319` | 9,839 | 2649023668 |
| `SpiderFX319U` | 15,588 | 437162989 |
| `SpiderUltPreview319` | 6,784 | 4210973188 |
| `Anim323` | 37,746 | 4101298348 |
| `SpiderMotion316` | 7,778 | 3351885010 |
| `LocoPack322` | 39,281 | 2369119185 (or 66,149 / 1130960222 if the staged 323g pass is applied first) |
| `BlenderMotion174` | 10,512 | 631844472 |
| `Monorail188Server` | 29,353 | 3513096444 |

**Already validated offline** (this chapter):
- the edit anchors (config lines 466–480, client lines 70–71, cues line 941, streaming lines 25 and 45);
- the absence of any `*323` Spider module, `Spider323Assets` or `_pre323s` backup;
- the Monorail188 part list and sizes;
- the StarterCharacter rig;
- the VO attributes (DLG02/03/05 present, DLG01/04 absent);
- `StreamingEnabled = true` (target radius 1024, min 64);
- the train integrator.

**Re-check list when Studio returns** (step 0, read-only, one call):
1. the hash table above;
2. `Monorail188Assets` still has 74 MeshParts with the §8.1 sizes;
3. `StarterCharacter` C0/C1 unchanged;
4. no 323 Spider instances exist;
5. the SpiderMan entries in `AssetStreaming310.Folders`/`Data322` unchanged;
6. whether `Pending323/animation` (323g) and `Pending323/moderation` were applied (record which);
7. the `Spider255Assets.City` group count is 24.

Any mismatch: merge by hand, log it, and re-run the C7 self-checks.

## Open questions for the lead

1. **End cover.** The brief's S16 says "to black at 28.50" and also "restores at ≥ 28.15 under black". *Default:* black 28.00 → 28.30, restore at 28.30, fade-in to gameplay by 28.50.
2. **Pylon source.** `Pylons_4` is a curved row with a station gap. *Default:* the single pylon `Pylons_5`, 32 copies every 40 studs.
3. **Beam source.** *Default:* `Beam_06` only (exactly straight), 15 segments at a 90-stud pitch; `Beam_13`/`Beam_15` unused.
4. **Track part budget.** *Default:* accept 126 instanced MeshParts instead of ≈45 and measure the cost in step 9.
5. **Studio stills vs "cleaned up in the same call".** *Default:* atomic sessions plus `export` and offline renders; one approved two-call G1 capture if the lead wants real Studio pixels.
6. **Lurch model.** *Default:* one rigid train frame pivoting about the Mid car's beam contact (nose dips ≤ 1.2 studs for about 0.1 s).
7. **Train-space origin.** *Default:* the nose's chrome tip; car spans sit +0.19 from the brief's nominal values. C3 confirms plants against the measured gaps [22.59, 23.39] and [45.79, 46.59].
8. **QA-LIF-07 wording.** *Default:* server `Combat.Hit` time within one server frame of 17.00; client contact at τ = 17.00 on the synced clock.
9. **Second silence (24.83–24.95).** *Default:* C5 authors it with bed windows (one `hush` only in `CinemaAudio264`).
10. **Composer warm-up.** *Default:* warm only on clients whose hero is Spider-Man; others compile in `new()` under the black opening.

## Conflicts with the master brief

| Id | Brief | Finding (offline) | C7 default |
|---|---|---|---|
| K1 | §4.3 pylons `M188_MR_Pylons_4_*` "a straight row" | Pylons_4 is a 268-stud row mesh with a corner pylon and a station gap; `Pylons_5` is one straight pylon | Pylons_5 × 32 |
| K2 | §4.3 beams `Beam_06/13/14/15` straight | Beam_15 is 3.34 × 4.85 (bent); Beam_13 3.21 × 4.64; Beam_14 is 90.02 long | Beam_06 × 15 |
| K3 | §9.9 track ≈ 45 parts | 15 × 2 beam + 32 × 3 pylon = 126 | 126 (5 shared MeshIds) |
| K4 | §6 S16 fade "to black at 28.50" vs "restores at ≥ 28.15 under black" | self-contradictory | 28.00 → black 28.30, restore, fade-in to 28.50 |
| K5 | §8.2 "every event lands within one frame of its real time" | inside the 17.00 catch-up the lag reaches 0.05 s (`spiderLand` drawn at 17.327) | `C.EventsReal` keeps audio on the picture |
| K6 | §4.1 car spans Nose [0, 22.4], Mid [23.2, 45.6], Rear [46.4, 68.8] | measured bodies: Nose 22.243 long with a 0.34 chrome tip, so Nose [0.34, 22.59], Mid [23.39, 45.79], Rear [46.59, 68.83] | measured layout; C3 checks gap clearances |
| K7 | §4.3 car "≈ 10.7 tall" | 12.9 (Nose incl. chrome) / 12.05 (Mid) incl. undercarriage; roof 9.648 above the beam top | measured roofH in G1 |
| K8 | §9.3 constraint order plant, hand, strike, look | a Root-yaw share applied after plants would move planted feet | look split: root share before plants, neck last |
| K9 | §9.9 `new()` ≤ 60 ms incl. both `CinematicActors104.new` | two `workspace:GetDescendants()` scans may exceed it | measure and report; no shared-module edit |
| K10 | QA-LIF-07 "damage number at 17.0 s ± 1 frame" | the number replicates one-way latency after the server hit | judge server hit time and client contact frame |
| K11 | §9.1 config block (no kill switch) | the brief has no kill switch for a timing contract that both sides load once | `Spider323` attribute in the 323 block; director keys off the profile |

## Ledger adoptions

To be added in the reconciliation pass (01 §2), listing every ledger entry whose "how it applies" line names C7, with "adopted" (and where) or "rejected" (and why).

## Reference receipts

No film or game idea is borrowed here; the sources are code and vault text.

| Source | Review mode | Taken | Not taken / limitation |
|---|---|---|---|
| `UltimateService101` (recovery save) | offline read, full | startedAt + 0.25, HOLD310/RETURN310, DamageAt/ImpactAt per Heartbeat, `finish`, Stop payload | no server run |
| `UltimateClient101` | offline read (routing, start, stop, render) | `need()` caching, director contract, t = clamp(realElapsed), stop paths, the Stop-during-await edge | not run |
| `SpiderDirector319`, `SpiderStage319`, `SpiderFX319U`, `SpiderChoreography319` | offline read, full | restore list, readiness gate, preload, `_place` Offset convention, web state machine, the two FX defects, cut bug | their timing values (replaced) |
| `CinematicActors104` | offline read, full | `Pose` maths, joint names, workspace scan cost risk | runtime cost unmeasured |
| `SpiderWebs316` | offline read, full | API, `W.Step(dt)` behaviour at dt = 0, CAP 16 shared, `W.clock` | not run |
| `CinemaAudio264`, `CinemaCues264` | offline read | `Attach` contract, one `hush`, LATE 0.25, VO attributes, `return Q` anchor | audio not heard |
| `BlenderMotion174`, `SpiderMotion316`, `LocoPack322`, `Anim323` + packs, `SpiderClips316` | offline read | decoders, clip formats, durations, contacts, mirror formula, kill-switch attributes | clip poses not rendered |
| `Monorail188Server`, `Monorail188Assets`, `truth_monorail.json`, `Monorail188Path` | offline read + measurement | sizes, origins, materials, YTop 48 | appearance at ×1.6 unknown until G1 |
| `QAUlt188`, `SpiderUltPreview319`, `Pending323/animation` tooling | offline read | harness pattern, borrowing rule, staging/apply/hash pattern | not run |
| Vault notes cited in §0 | text | lease, time sampling, readiness, fallback, post scope, cleanup, allocation, error boundaries, budgets, cue windows | research guidance, not runtime evidence |
| `Official Roblox Reference` (RunService, task scheduler, microprofiler tag table) | imported docs snapshot | render-step binding semantics | relative order of `BindToRenderStep` and `RenderStepped` not stated, so it is designed around (§6.2) |
