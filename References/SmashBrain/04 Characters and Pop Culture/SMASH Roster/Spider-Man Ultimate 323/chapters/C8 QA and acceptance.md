---
title: "Spider-Man Ultimate 323 — C8 QA and acceptance"
tags: [spider-man, ultimate, cutscene, phase-b, chapter, qa, acceptance, update-323]
date: 2026-10-22
status: phase-b-chapter
implementation: false
---

# C8 — QA and acceptance

Related: [00 Master brief](../00%20Master%20brief.md) · [01 Chapter plan](../01%20Chapter%20plan.md) · [03 Current cutscene teardown](../03%20Current%20cutscene%20teardown.md) · [C7 Technical implementation and data](C7%20Technical%20implementation%20and%20data.md) · [Quality assurance studies](../../../../10%20Optimization%20and%20QA/Development%20Studies/Quality%20assurance/INDEX.md) · [VFX and animation compliance checklist](../../../../14%20Studio%20Production/Workflows/VFX%20and%20animation%20compliance%20checklist.md)

This chapter makes brief §10 executable. Every acceptance test becomes either a harness probe that the lead runs in Studio Edit mode through `SpiderUltPreview323` (algorithm, sampling, pass rule, JSON output, and a self-test proving it can fail) or a click-by-click Play procedure that the owner performs and the lead analyses. It adds the checks the lead named — joint pops, camera cuts, contact distances, 60 and 144 Hz independence, network and late join, interruption, and a per-shot visual sign-off — and defines the evidence pack, the build-log format and the owner report. It changes no creative value and moves no locked event; where its threshold is stricter than a chapter's it wins (brief §11.4), and it loosens nothing in §10. The motion and camera probes were checked offline against the v319 data in the recovery save: they reproduce the teardown's §4 numbers exactly (section 2.7).

## 1. QA philosophy for this cut

Numbers gate, eyes approve, Play confirms. A probe can prove that a sole stayed within 0.05 studs; it cannot prove the kick reads as a kick, and a good still cannot prove the foot did not slide between stills ([validation pass by shot intent](../../../../01%20Cutscenes/Development%20Studies/Cinematography/A%20cinematic%20validation%20pass%20organized%20by%20shot%20intent.md)). Every claim in a report therefore names its evidence:

| Evidence | Proves | Does not prove | Report label |
|---|---|---|---|
| Static check (Source text, fingerprints, config values) | Wiring, contract, protected modules unchanged | That anything runs | static |
| Harness probe in Edit | Timing, poses, contacts, clearance, cuts and determinism of the composed scene | Look; runtime-only failures (Edit has plugin rights, no streaming, no network) | Edit-verified |
| Blender previs (C7 `export`) | Composition and silhouettes of the same transforms | Roblox lighting, materials, particles | previs-reviewed |
| Owner Play session, recorded | The integrated cut on a client: look, timing, damage authority, settings, interruption | Other devices and networks | Play-verified (date) |
| Reviewer judgement against receipts | Each shot's "Information" line | Anything numeric | visually reviewed (mode) |

Rules:

1. **Independent oracles.** Times come from brief §8.1, geometry from `Blender/Spider316/ult/v319/hmap.json` (a BVH of the real city meshes), contacts from the posed doubles rather than the composer's own tables, self-test expectations from the teardown ([behavior oracles](../../../../10%20Optimization%20and%20QA/Development%20Studies/Quality%20assurance/Behavior%20oracles%20before%20automation.md)).
2. **Every probe must be able to fail.** Its known-bad control (2.7) runs before a green result is trusted.
3. **Review order:** effects-off animatic, camera, final effects, interruption, under matched conditions ([visual regression](../../../../10%20Optimization%20and%20QA/Development%20Studies/Quality%20assurance/Visual%20regression%20with%20matched%20conditions.md), [controlled comparisons](../../../../14%20Studio%20Production/Knowledge/Concepts/Controlled%20comparisons%20and%20useful%20conclusions.md)).
4. **Gates do not average.** Rig, support, continuity, ownership, timing, transfer and behaviour preservation are reported separately; a numeric pass never offsets a visual fail ([falsifiable R6 benchmark](../../../../02%20R6%20Animation/R6%20Production/Mechanics/07%20A%20falsifiable%20R6%20animation%20repair%20benchmark.md)).
5. **Completion levels:** authored candidate, visually reviewed candidate (say Blender or Studio), integrated candidate (Play) ([receipt checklist](../../../../02%20R6%20Animation/R6%20Production/Prompts/Reference%20receipt%20and%20rejection%20checklist.md), [Reference-first workflow](../../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md), [evidence levels](../../../../14%20Studio%20Production/Knowledge/Concepts/Evidence%20levels%20for%20reference%20studies.md)).
6. **Not run is not pass;** a failure stays open until the same scenario is re-run after the fix ([evidence labels](../../../../10%20Optimization%20and%20QA/Development%20Studies/Quality%20assurance/Evidence%20labels%20and%20test%20completion.md)).
7. **Risk order:** contacts and pops first (the owner's standing complaint), then cuts, lifecycle, effects, audio ([risk-based selection](../../../../10%20Optimization%20and%20QA/Development%20Studies/Quality%20assurance/Risk%20based%20test%20selection.md)).

Each v319 defect (teardown §5) has a test that would have caught it (ledger L01-0049):

| v319 defect | Caught by |
|---|---|
| Pops at the strikes | QA-ANI-01/02/16 (the self-test reproduces v319's 81 frames) |
| Camera whips across cuts | QA-CAM-01–03 |
| Rushed follow-through (1.36× catch-up) | QA-FPS-02 (dτ/dt ≤ 1.09) |
| Missed contacts, merged silhouettes | QA-ANI-10/12, QA-CAM-05 |
| Eight empty seconds, small figures, flat light, no movie moment | QA-VIS-01/02 (Information lines, reference comparisons) |
| Black opening | QA-NET-02, QA-LIF-06 (black ≤ 1.00 s) |
| Dialogue out of context | QA-AUD-02, QA-NET-02 |
| Frame-rate-dependent effects | QA-FPS-01 (the self-test reproduces both bugs) |

## 2. Probe catalogue

### 2.1 Running a probe

Every probe runs in **Edit** from `execute_luau` inside one atomic C7 session: setup, commands and teardown in one call, teardown even after a failure (C7 §7.1; brief §1.2 rule 12):

```lua
return require(game.ServerStorage.SpiderUltPreview323:Clone())({ { "setup", { targetScale = 1.0 } }, { "probe", { name = "steps", t0 = 0, t1 = 28.5, hz = 60 } } })
```

C7's `setup` stages the streamed folders as `Archivable = false` clones (in Edit they sit in `ServerStorage.OnDemand310`, so a plain `require` would wait forever), swaps in fresh module clones (Studio caches requires), dresses the doubles (`RosterWardrobe` Spider-Man; a `StarterCharacter` target scaled with `ScaleTo`) and sets the stepped web clock. Its `probe` command calls `QA323[name](ctx, args)`, with `ctx` built from C7's `S` (§7.3).

Studio safety: at most two agents; never while Studio is in Play; probes walk only the cut's own instances (`CinematicActors104.new` keeps its one existing scan per double); keep each call under about 20 s by splitting into the act windows 0–5.35, 5.35–17.55 and 17.55–28.5; Script Analysis stays off (about 15 GB on this place).

| `ctx` | Built from C7's `S` |
|---|---|
| `duration` | 28.5 (26 under `legacy319`) |
| `pose(who, t)` | `S.pose(who, S.C.Tau(t))`: world root CFrame and a copied pose table at real time t |
| `camera(t)` | `S.camera(t)` with shake off: path CFrame, vertical FOV, shot id |
| `train(t)` | `S.train(S.C.Tau(t))`, the world train frame |
| `frame(t)` | the posing lines of the director's `_update` (C7 §5.5: `stage:Train`, both `Pose` calls, `C.Camera` with shake), no FX, UI or audio: `{sp, tg, cam, fov, shot, train, city}` |
| `run(pattern, t0, t1, cb)` | C7's `run`, extended to cycle a dt pattern, land exactly on every k/6 s checkpoint and call `cb(t)` there |
| `roots()`, `folder`, `player` | the cut's own roots (stage, actors, FX, gui, its Lighting effects, `SoundService.CinemaAudio264`, `workspace.SpiderWebs316`); the session folder; `_G.QAPlayer188` |
| `setOverlap`, `setRay` | params over the prepared set, as `S.raycast` uses |

Requested from C7 (⟂C7): the `run` pattern option, `FX:Webs()` (handles by web id), `FX:Stats()` (emission counters) and the Studio-only QA features of section 6.

**Sampling.** 60 Hz at t = (i + 10⁻⁴)/60, so frame i of the event table lands just after its boundary; 240 Hz around contacts and for clearance. Probes sample real time t, the clock the viewer sees; τ freezes in the holds (brief §8.2). Only QA-ANI-14 samples τ directly.

**Precision.** CFrame components are float32, and C7's composer returns world CFrames: near the set origin (x = 90,000) positions move in 0.0078-stud steps. Every position tolerance (≥ 0.05 studs) absorbs that; 60 Hz second differences carry at most about 56 studs/s² of noise against a 400 limit; QA-ANI-14 fits parabolas instead of differentiating.

**Geometry oracle.** In the recovery save all 120 city MeshParts are `CanQuery = false`, `CanCollide = false`, with a 15-byte (box) `PhysicalConfigData`; 118 carry `Fidelity310 = "Default"` (their pre-310 fidelity). Studio raycasts and overlap queries therefore see nothing, or boxes. On its own stage clones only, the harness sets `CanQuery = true` and `CollisionFidelity = Fidelity310` (Edit, plugin rights), then casts eight rays down from y = 600 at city (x, z) cells of `hmap.json` and requires each hit within ±0.5 studs: (−30, 370) 200.0 · (30, 312) 211.2 · (−40, 0) 180.0 · (40, −300) 184.8 · (0, 0) 0.0 · (−30, 150) 0.0 · (−20, 100) 93.5 · (20, −350) 89.6. If any misses, every query-based probe (QA-ANI-07/13, QA-CAM-04/05, QA-WEB-02/03) reports NOT RUN, never pass, and the fallback is an offline 2.5-D check of exported points against `hmap.json` (y ≥ H(x, z) + clearance; conservative under cornices).

**Output.** Each probe returns `{pass, value, limit, worst, n, note}`. The lead saves the JSON as `04 Characters and Pop Culture/SMASH Roster/Media/Spider 323/08 QA reports/<date> <probe> <fixture>.json` and adds one build-log line (section 7).

### 2.2 Contract and static probes

| ID | Check (Edit, one call) | Pass |
|---|---|---|
| QA-CON-01 | `require(game.ReplicatedStorage.SpiderCombat.UltimateConfig101:Clone()).ForHero("SpiderMan")` (pure data) | `Duration = AuthoredDuration = 28.5`; `DamageAt = ImpactAt = 17.0`; `Staging`, `Timing` nil; `Name = "WEB OF MANHATTAN"`; `RealToAuthored` of −1, 17, 30 = 0, 17, 28.5; Range 60, AimDegrees 10, MaxAimOffset 5, Damage 100, SplashDamage 30, SplashRadius 12, DestructionRadius 10, DestructionDamage 100 |
| QA-CON-02 | `require` a clone of `ServerStorage.OnDemand310.SpiderData323` | `contact = events.contact = 17.0`, `duration = 28.5`, `fps = 60`, `events.returnCover = 28.0`; `events.cuts` and `events.holds` equal §8.1/§8.2 element by element |
| QA-CON-03 | `UltimateClient101.Source:gsub("%s", ""):match("SpiderMan=(%b{})")` | `{"SpiderDirector323","SpiderDirector319","SpiderDirector316","SpiderDirector255","SpiderDirector197"}` |
| QA-CON-04 | fingerprint of `ServerScriptService.UltimateService101.Source` | 19,415 bytes, FNV-1a `4ca129e9` |
| QA-CON-05 (C8) | text audit of the four new modules and `SpiderData323`; scan of both doubles at setup | no `CollisionFidelity`/`RenderFidelity` writes, no `RemoteEvent`/`RemoteFunction`, no `W.clear(`, no `Animation` instances or `rbxassetid` outside the audio and texture tables (L05-0029), no `Anchored`/`WalkSpeed`/`PlatformStand` writes on real characters (O-11), no mid-line `--` comment, every `SpiderQA323` feature behind `RunService:IsStudio()`; no `Animator`, `AnimationController` or `AnimationTrack` in either double (L05-0037) |

```lua
local function fnv(s) local h = 2166136261 for i = 1, #s do h = bit32.bxor(h, string.byte(s, i)) h = (bit32.lshift(h, 24) + h * 403) % 4294967296 end return #s, string.format("%08x", h) end
return fnv(game.ServerScriptService.UltimateService101.Source)
```

The multiply by 16,777,619 is split as h·2²⁴ + h·403 so Luau doubles stay exact. The same function produced this baseline from the recovery save. Protected modules must stay equal (QA-REG-02); the four edited modules' `_pre323s` backups must equal their pre-edit values (QA-REG-03).

| Module | Bytes | FNV-1a | Rule |
|---|---|---|---|
| UltimateService101 | 19415 | 4ca129e9 | protected |
| CinematicActors104 | 12176 | 7347a51e | protected |
| SpiderWebs316 | 24275 | 5e27c167 | protected |
| CinemaAudio264 | 7216 | de4dabea | protected |
| GameClock150 | 1805 | 4a1a7db1 | protected |
| CinemaPost132 | 4445 | 0f1207e4 | protected |
| SpiderDirector319, 316, 255, 197 | 16095, 15158, 12175, 13585 | 5d15548c, f2a2d276, e797ede7, 117d3cf0 | protected |
| SpiderChoreography319, SpiderStage319, SpiderFX319U, SpiderData319 | 5139, 9839, 15588, 3183 | a5241831, 9de4e4b4, 1a0e93ed, 4914bdda | protected |
| UltimateConfig101 | 36281 | 9ec71d8a | pre-edit |
| UltimateClient101 | 65955 | c0623515 | pre-edit |
| CinemaCues264 | 82137 | 29be3b40 | pre-edit |
| AssetStreaming310 | 6144 | d146656f | pre-edit |

### 2.3 Motion probes

Both actors over the whole cut. Joint steps come from the composer's pose tables, measured as the teardown did (geodesic angle of prev⁻¹ · cur); witnesses come from the posed doubles. ⟂C2/⟂C3 inputs are read from the spec (2.8).

| ID | Pass | Probe and algorithm | Rate |
|---|---|---|---|
| QA-ANI-00 (C8, L03-0164) | the §9.5 sign convention holds on the real double | one-second witness clip (Right Shoulder X +90°, Right Hip Z +20°, Root moved 2 studs, camera FOV 50°) checked at 0, 0.5, 1 s: far faces within 0.01 studs of the analytic positions | once, before authoring |
| QA-ANI-01 | max joint or root step ≤ 30° per frame outside declared snaps | `steps`: frames whose largest step exceeds 30°; also 240 Hz in ±0.1 s windows around every §8.1 event, segment boundary, snap, hold edge and cut, where 4 × step ≤ 30° (L02-0127) | 60 Hz |
| QA-ANI-02 | declared snaps ≤ 45°, at most 3 consecutive frames over 30° | `steps`: `snap45 = 0`, `snapRun ≤ 3` | 60 Hz |
| QA-ANI-03 | root step ≤ 20° outside declared spins; each spin turns one way through its declared total ±15° | `steps`: `root20 = 0`; spin audit unwraps the root about the spin axis | 60 Hz |
| QA-ANI-04 | no root acceleration over 400 studs/s² outside contacts, landings and holds | `steps`: second difference in the support space (train while on it); exempt c−2…c+4 frames of contacts, ±4 frames of landings 5.10, 13.25, 15.60, 17.30, 17.50, 20.30, each hold to the end of its catch-up | 60 Hz |
| QA-ANI-05 | planted far face ≤ 0.05 studs/frame and ≤ 0.10 total | `plants`: the smallest move among the five far-face witnesses (a pivot on one corner is legal), in the plant's space; must cover C-01, C-02, C-05…C-08, C-15…C-18, C-21…C-24, C-26, C-28…C-31 | 60 Hz |
| QA-ANI-06 | declared slides within ±15 % of their distance and straight | witness travel; straightness = largest perpendicular deviation ≤ 10 % of the length; direction within 15° of −z: C-04 1.2 (5.10–5.25), C-27 3.0 (17.50–17.65, target torso), C-30 0.4 (22.30–23.05) | 60 Hz |
| QA-ANI-07 | soles at most 0.1 below and, while planted, at most 0.06 above the support (L01-0168 hover test) | ray down from 2 studs above each far-face corner against the prepared set whenever a corner is within 0.3 studs of a surface | 60 Hz |
| QA-ANI-08 | hip roll ≤ 20° per leg | frames with a foot planted and the root more than 0.6·s below standing (3·s above the lower sole): roll = asin of the sideways component of the leg's down axis in torso space | 60 Hz |
| QA-ANI-09 | C-12 and C-25: root yaw or torso pitch range ≥ 15° in [c−0.3, c] (C-12 spins: yaw ≥ 30°); support far face ≤ 0.05/frame when planted ≥ 3 frames; owner phases in 30-fps units: anticipation 0.15–0.30 s, strike 0.10–0.20 s (the run of kicking-hip steps ≥ 4° per 60 Hz frame ending at c), witness held through the hold, recovery to a planned plant 0.2–0.4 s after the hold (C-25: the landing) | unwrapped HRP yaw and torso pitch; kick leg right (C-12), both (C-25) | 60 Hz |
| QA-ANI-10 | C-10…C-14, C-25 within the §7.3 tolerance | `contacts`: gap at c within ±tolerance, nothing deeper than tolerance + 0.05 in c ± 0.1 s, witness drift ≤ 0.05 through the hold | 240 Hz |
| QA-ANI-11 | C-09 0.35–0.65 studs of air | `contacts` near-miss row: lowest gap, fist end to head box, over 9.00–9.20 | 240 Hz |
| QA-ANI-12 | inter-actor penetration ≤ 0.2 outside contacts | the 8 corners, centre and far face of each R6 part of one actor against the other's six part boxes, both ways (oriented boxes, not whole-body bounds) | 60 Hz |
| QA-ANI-13 | 0 frames inside set geometry | each R6 part box inset 0.1 per face, `GetPartsInPart` against the prepared set | 60 Hz |
| QA-ANI-14 | ballistic: horizontal acceleration ≤ 0.05 studs/s², residual ≤ 0.02 (2.5 world float32 steps), vertical = g ± 1 %; pendulum: line never lengthens, body axis within 20° of the line; flips exactly one turn | least-squares parabola per axis of the root in the segment's own space, sampled on τ (float32 forbids differences); spacing per frame reported (L06-0006) | 240 Hz |
| QA-ANI-15 | legs together when airborne: leg down axes within 15° unless a key declares otherwise | Spider-Man 2.70–5.10, 12.95–13.30, 15.20–15.60, 16.60–17.30, 19.97–20.30; target 11.25–13.25, 17.00–17.50 | 60 Hz |
| QA-ANI-16 (C8) | no one-frame jitter | `steps`: steps into and out of a frame both over 4° while the skip is under half the smaller | 60 Hz |
| QA-ANI-17 (C8, report) | no tremor outside declared noise | four or more reversals of a joint's frame delta (each ≥ 0.3°) inside a 15-frame window whose range is ≤ 8°; the S14a 9 Hz tremble is declared | 60 Hz |
| QA-ANI-18 (C8, L03-0197) | every target reaction starts at its contact or later, within hold + 2 frames | onset = first frame with torso step over max(3°, 2× baseline) or root speed over max(9 studs/s, 2× baseline), baseline c−10…c−4 | 60 Hz |

Contacts read the doubles' actual parts, so an error in `CinematicActors104` application or in target scaling shows (L01-0016). Run QA-ANI-10/11/12 at target scales 0.8, 1.0, 1.3 and 1.6 (brief §9.6), and once at 2.0, which must clamp to 1.6, log once and finish. Each contact also reports its gap in 1080p pixels through the shot camera, gap ÷ (2·d·tan(vfov/2)) × 1080 (L02-0123); a pass in studs with a visible pixel gap goes to visual review.

### 2.4 Camera probes

Expected first frames of each new shot (60 Hz), S01…S16: **18, 102, 156, 252, 321, 480, 555, 765, 804, 873, 957, 1008, 1053, 1095, 1146, 1194, 1239, 1335, 1383, 1446, 1515, 1593**.

| ID | Pass | Probe and algorithm | Rate |
|---|---|---|---|
| QA-CAM-01 | the shot changes on exactly those frames, in the order S00…S16, and nowhere else; each frame shows its own shot's evaluation | `camera`: `cutsMatch`; a bleed shows as an in-shot step on the frame before or after a cut (v319's failure), caught by CAM-02/03; repeated at 144 Hz (shot = the one whose interval holds t) | 60, 144 Hz |
| QA-CAM-02 | aim step ≤ 6° inside a shot, S10b ≤ 9° | `camera` on the path (shake excluded) | 60 Hz |
| QA-CAM-03 | position step ≤ 2.5 studs inside a shot | `camera`, city space (see Conflicts 1 for S11b) | 60 Hz |
| QA-CAM-04 | swept clearance: 0.6 studs from the set, 0.5 from every visible part of both doubles, 0 violations | rendered camera (shake included); a 1.2-stud ball `GetPartsInPart` against the prepared set plus box distance to each double part, subdivided so tested lens positions are ≤ 0.25 studs apart (swept radius ≥ 0.587; [swept volume](../../../../01%20Cutscenes/Development%20Studies/Cinematography/Camera%20clearance%20as%20a%20swept%20volume%20problem.md), [near-plane](../../../../01%20Cutscenes/Development%20Studies/Cinematography/Near-plane%20clipping%20in%20costume%20and%20weapon%20close-ups.md)) | 240 Hz |
| QA-CAM-05 | each key moment's witnesses (3.2) inside abs(x) ≤ 0.90, −0.70 ≤ y ≤ 0.70 in NDC (inside the 10 % bars with a 5 % margin; y ≥ −0.65 while a subtitle shows) at 16:9, 4:3, 21:9 and 19.5:9; the ray lens→witness not blocked by the set | x = (q.X/−q.Z)/(tan(v/2)·aspect), y = (q.Y/−q.Z)/tan(v/2) from the shot's own FOV and a declared aspect, never the monitor (L06-0209, [action-safe](../../../../01%20Cutscenes/Development%20Studies/Cinematography/Action-safe%20framing%20across%20viewport%20shapes.md)); named landmarks per shot (L02-0015) | key frames |
| QA-CAM-06 | from 5.35 no camera whose horizontal look points more than 30° east of the track axis (look X > 0.5); the S10b target leaves to screen-right (torso x at 17.45 > at 17.05) and the S12a train crosses left to right (L06-0093) | `camera` `west`; projected arcs via `frame` | 60 Hz |
| QA-CAM-07 | roll within ±0.5° except S03 (any) and S08b (4 ± 0.5°) | roll = atan2(Right.Y, Up.Y) | 60 Hz |
| QA-CAM-08 | `CameraShake = false`: rendered = path every frame; `ReducedFlashes`: offset = 0.4 × default (±2 %, same seed); offsets only within [c, c + 0.4 s] of declared impacts | rendered vs path | 60 Hz |
| QA-CAM-09 (C8, L06-0053) | S06 depth of field focuses on his head (FocusDistance within ±0.2 studs of the lens-to-head distance) until 8.90, then pulls to the fist | DOF effect vs measured distance | 60 Hz |

### 2.5 Webs, effects, light and audio

| ID | Pass | Probe and algorithm |
|---|---|---|
| QA-WEB-01 | each web's source end within 0.15 studs of `W.wrist(double, side)` from fire to release | handles from `FX:Webs()` ⟂C7; first attachment's world position, 60 Hz |
| QA-WEB-02 | world anchors within 0.15 of a real vertical face (normal Y within ±0.2); A and V ≥ 20 studs above the hand at taut | ray from anchor + normal along −normal, 2 studs, against the prepared set |
| QA-WEB-03 | 0 blocked samples hand→anchor while held; the line never passes through the caster's own parts except the firing arm (L02-0034) | set raycast, and the segment sampled every 0.1 stud against his part boxes, 60 Hz |
| QA-WEB-04 | web V ≥ 1.0 stud from every target part, 14.63–15.20 | segment samples against target boxes |
| QA-WEB-05 | `W.Count()` lines ≤ 10 at every frame; the eight stitch strands alive and stuck from 23.75 to the restore; after `Destroy` and 0.5 s of stepping, no line of the cut alive, pooled beams disabled, pool size unchanged across runs | 60 Hz |
| QA-VFX-01 | no comic treatment: the only TextLabels are `Subtitle` and the Studio-only QA timecode; every image or texture id used is in the allow-list (VFXTextures181, the SpiderWebs316 strand, splat and streak, the vignette 73347925956974, the set textures) | scan of `ctx.roots()` |
| QA-VFX-02 | the flash frame shows only within 2 frames (0.034 s) after a declared flash hit; colour saturation ≥ 0.25, BackgroundTransparency ≥ 0.75, ColorCorrection Brightness ≤ 0.05; with `ReducedFlashes` or `HitFlash = false` it never shows and the vignette pulses at those hits | 60 Hz |
| QA-VFX-03 | effects identical at 30, 60 and 144 Hz | section 2.6 |
| QA-VFX-04 | enabled lights ≤ 3, each Brightness ≤ 2; Bloom Threshold ≥ 1.25, Intensity ≤ 1; estimated live particles ≤ 600 = bursts within their Lifetime.Max plus Rate × Lifetime.Max of enabled emitters, from `FX:Stats()` ⟂C7 | 60 Hz |
| QA-VFX-05 (C8, L01-0028, L03-0069) | no visible BasePart or MeshPart under the FX folder (invisible carriers excepted); `SpiderWebs316`'s own glob is shared, frozen code and out of scope | scan |
| QA-VFX-06 (C8, L06-0293) | zebra: pixels with every channel ≥ 250 cover ≤ 0.5 % of the picture at 10.40, 11.25, 12.95, 17.00 (±2 frames) and one wide per act | PIL on Play-recording frames |
| QA-AUD-01 | every cue id is in `Sound135.Bank`; each VO attribute matches `^rbxassetid://%d+$`; every `B.<name>` in `Q.Spider323` is a declared key of `CinemaCues264`'s bank (nil keys are named gaps, listed) | require clones; Source parse |
| QA-AUD-02 | a subtitle shows only inside [at, at + length] of a line that actually started (CinemaAudio264 skips lines more than 0.25 s late), text equal to Appendix A, never overlapping, never with `Subtitles = false` | 60 Hz |
| QA-AUD-03 | every `Bed*` Sound has Volume 0 in [16.88, 17.00) and [24.83, 24.95) | 240 Hz |
| QA-AUD-04 (C8, L01-0071) | every one-shot is created within one frame of its cue time outside the holds | harness counts Sounds created per Update |

### 2.6 Frame-rate independence and determinism

**QA-FPS-01 (= QA-VFX-03, extended).** `fps` runs each act window with fresh setups under five patterns: `30 = {1/30}`, `60 = {1/60}`, `144 = {1/144}`, `irregular = {1/30, 1/144}` alternating (L03-0039), and `hitch`, 60 Hz with one 0.25 s step from 9.20 to 9.45 across the S07 cut. At every 1/6 s checkpoint, common to 30, 60 and 144 Hz, it snapshots the cut's light, emitter, trail, beam, UI, grade, depth-of-field and bed-volume properties and the rendered camera, then compares each pattern with 60 Hz. Pass: camera within 0.001 studs and FOV equal; numbers within 10 % (floor 0.02); text equal; the same one-shots fired (the hitch may skip cues more than 0.25 s late: listed, not failed); after the hitch the camera shows S07 with no replay. Web endpoints (0.05 studs) are report-only: `SpiderWebs316` steps its springs per frame in shared, unchanged code, so a difference there is FOUND.

**QA-FPS-02 (C8, L02-0115, L03-0053).** At 240 Hz: dτ/dt = 0 inside each hold, 1.00 ≤ dτ/dt ≤ 1.09 elsewhere, τ = t outside the catch-up windows, and the lag never exceeds the hold length and only shrinks. An event-sync table lists, for every §8.1 event, its τ-time, the real frame where the body or burst shows it and the frame where its sound fires: sound within one frame of the picture everywhere; the picture within one frame of its listed time outside holds and catch-ups, and at most 0.05 s late, shrinking, inside them (C7 §3.3).

**QA-FPS-03 (C8, L03-0049).** Composer poses and camera sampled at 600 random times in random order equal the forward 60 Hz pass within 10⁻⁴. A stateful spring or accumulated lag fails here ([time sampling](../../../../01%20Cutscenes/Development%20Studies/Cinematography/Sampling%20camera%20motion%20from%20time%20instead%20of%20frame%20count.md)).

In Play the summary line logs the client's frame rate; if the in-experience menu offers a frame-rate cap, run at 60 and at 144, else record "not run (harness only)".

### 2.7 Self-tests

The v319 fixture is C7's `legacy319` session: a fresh clone of `SpiderChoreography319` with `SpiderData319` borrowed, and **no `C.Warp`**, because the teardown measured the rows:

```lua
ctx.pose = function(who, t) local _, root, pose = (who == "spider" and C.Spider or C.Target)(t) return root, pose end
ctx.camera = function(t) local _, loc, aim, fov, roll = C.Camera(t) return CFrame.lookAt(loc, aim) * CFrame.Angles(0, 0, roll), fov, C.Shot(t) end
```

```lua
return require(game.ServerStorage.SpiderUltPreview323:Clone())({ { "legacy319" }, { "probe", { name = "steps", hz = 30, accLimit = 600 } }, { "probe", { name = "camera", hz = 30, aimLimit = 8, posLimit = 15 } } })
```

Expected values were computed offline from the recovery save with the same formulas (Python, 2026-10-22); they equal the teardown's §4 table.

| Probe | Known-bad control: must report | Known-good control: must report |
|---|---|---|
| `steps` | v319: Spider-Man f30/f45/f60 = 81/29/16, worst 178.70° Right Hip at 12.033, 115.74° Root at 8.333, 107.03° Right Shoulder at 13.133; target 22/11/3, worst 99.80° Right Shoulder at 12.833; `accSpeed` 17/7 (the teardown's spike count), `accVec` 27/16; `vmax` 138.815/81.042 (angles ±0.05°) | synthetic rotor, Right Shoulder +20°/frame: f30 = 0, jitter 0; with one 40° out-and-back pop: f30 = 2, jitter 1 |
| `camera` | v319: cuts at 66, 90, 137, 167, 203, 249, 299, 377, 432, 494, 528, 576, 627; aim > 8° = 15 (worst 125° at 5.533, 90° at 4.533); pos > 15 studs = 3 (62.5 at 4.533, 55.6 at 5.533, 25.8 at 6.733); FOV 30.0–81.8; a test camera at city x = −10 looking east after 6.0 is flagged `west` | a 2 studs/frame dolly with one hard cut: aim 0, pos 0, one cut on the right frame |
| `contacts` | v319 rows at frame 347 (Right Arm to target Head, ±0.25): gap +0.74 ± 0.02, centre distance 1.44, FAIL; C-25 witness moved 1 stud out of reach reports the residual (L02-0162) | v319 frame 489 (both soles to Torso, ±0.2): −0.13 and +0.04, PASS |
| `plants` | a roof plant measured in world space: ≈ 0.6 studs/frame (36 ÷ 60); a foot creeping 0.03/frame for 10 frames: drift 0.30, FAIL | a 10°/frame pivot about one corner: step 0, PASS |
| QA-ANI-08 | root −1.0 with hip roll 25°: FAIL | 15°: PASS |
| QA-ANI-14 | parabola plus 0.5 studs/s² sideways: FAIL | exact parabola, g = 60: lateral 0, residual < 10⁻⁶ |
| QA-CAM-04 | a lens path through the west block at city (−20, 30, 0), where `hmap.json` reads 115.2: set > 0 | the open avenue above the track, (0, 90, z) at 60 studs/s: 0 |
| QA-CAM-05 | a witness at x = 0.70 (16:9) fails at 4:3 (0.93) | the same witness passes at 16:9 |
| `fps` | the v319 director: the hit light still lit at 16.50 at 30 Hz but dark at 60 and 144 Hz; the wind emitter enabled during the swings at 30 Hz, off at 144 Hz; its `cam.*` keys match | the 323 cut: pass |
| `census` | a Folder left in workspace: `workspace` +1 | setup and teardown without a run: empty diff |
| CON, WEB, VFX, AUD | a reversed V132N line, one changed byte in a copy of the server source, a web fired from the wrong wrist, a TextLabel "POW", an invented id "rbxassetid://1": each FAIL | the delivered build |
| every other probe | a synthetic case breaking its rule by a known margin: a 1.6-stud slide declared 1.2, a sole 0.2 below the roof, a 5° kick, boxes overlapping 0.3, a part inside a wall, legs 30° apart, a reaction 3 frames early, 2° roll in S05, shake with `CameraShake = false`, focus 1 stud off, a 1.2× catch-up, a stateful lag: each FAIL | the delivered build |

### 2.8 Probe inputs from the spec

Probes read their lists from `SpiderData323` (⟂C7 accessors), never from copies typed into a probe: plant constraints (`who, part, t0, t1, space`), declared slides, snaps and spins, airborne intervals, ballistic and pendulum segments (`t0, t1, space, g`), flash hits (⟂C4), stitch strand ids and the key moments of 3.2. Coverage is checked against brief §7: a §7.3 hold row without a matching constraint fails as "uncovered".

### 2.9 The QA323 listing

Paste as `ServerStorage.SpiderUltPreview323.QA323` (or inline, as C7 decides). It parses as Luau (StyLua) and lints clean (selene, custom Roblox std); it has not run in Studio yet.

```lua
--!nocheck
-- ServerStorage.SpiderUltPreview323.QA323 (C8 section 2.9). Pure probes over the harness context ctx (section 2.1).
local Q = {}
local HS = game:GetService("HttpService")
local V3 = Vector3.new
local abs, max, min, deg = math.abs, math.max, math.min, math.deg
-- sample at (i + EPS) / hz so a frame on a cut or event boundary lands on the new side
local EPS = 1e-4

local function r3(x)
	return math.floor(x * 1000 + 0.5) / 1000
end
-- geodesic angle between two rotations, degrees
local function geo(a, b)
	local r = a.Rotation:Inverse() * b.Rotation
	return deg(math.acos(math.clamp((r.XVector.X + r.YVector.Y + r.ZVector.Z - 1) / 2, -1, 1)))
end
-- signed distance to an oriented box, negative inside
local function sdBox(p, cf, half)
	local q = cf:PointToObjectSpace(p)
	local dx, dy, dz = abs(q.X) - half.X, abs(q.Y) - half.Y, abs(q.Z) - half.Z
	local o = V3(max(dx, 0), max(dy, 0), max(dz, 0)).Magnitude
	return o > 0 and o or max(dx, dy, dz)
end
-- palm, fist end or sole centre
local function tip(part)
	return part.CFrame:PointToWorldSpace(V3(0, -part.Size.Y / 2, 0))
end
-- far-face centre and its 4 corners
local function soleSet(part)
	local h, t = part.Size / 2, { tip(part) }
	for _, sx in { -1, 1 } do
		for _, sz in { -1, 1 } do
			table.insert(t, part.CFrame:PointToWorldSpace(V3(sx * h.X, -h.Y, sz * h.Z)))
		end
	end
	return t
end
local function keep(list, item, n)
	table.insert(list, item)
	table.sort(list, function(a, b)
		return a[1] > b[1]
	end)
	if #list > n then
		table.remove(list)
	end
end
Q.geo, Q.sdBox, Q.tip, Q.soleSet = geo, sdBox, tip, soleSet

-- QA-ANI-01..04, QA-ANI-16
function Q.steps(ctx, o)
	local hz, out = o.hz or 60, {}
	for _, who in { "spider", "target" } do
		local s = { f30 = 0, f45 = 0, f60 = 0, snap45 = 0, snapRun = 0, root20 = 0, jitter = 0, accVec = 0, accSpeed = 0, vmax = 0, worst = {} }
		local P, X, run = {}, {}, 0
		for i = math.ceil((o.t0 or 0) * hz), math.floor((o.t1 or ctx.duration) * hz) do
			local t = (i + EPS) / hz
			local root, pose = ctx.pose(who, t)
			local x = (o.support and o.support(who, t) == "train") and ctx.train(t):PointToObjectSpace(root.Position) or root.Position
			local cur = { Root = root }
			for k, v in pose do
				cur[k] = v
			end
			table.insert(P, 1, cur)
			P[4] = nil
			table.insert(X, 1, x)
			X[4] = nil
			if P[2] then
				local m, mj, snapping = 0, nil, false
				for k, v in cur do
					local d = geo(P[2][k], v)
					local ex = o.exempt and o.exempt(who, k, t)
					if ex == "snap" then
						snapping = snapping or d > 30
						s.snap45 += d > 45 and 1 or 0
					elseif not (ex == "spin" and k == "Root") and d > m then
						m, mj = d, k
					end
					if P[3] and d > 4 then
						local d0 = geo(P[3][k], P[2][k])
						if d0 > 4 and geo(P[3][k], v) < 0.5 * min(d0, d) then
							s.jitter += 1
						end
					end
				end
				run = snapping and run + 1 or 0
				s.snapRun = max(s.snapRun, run)
				s.f30 += m > 30 and 1 or 0
				s.f45 += m > 45 and 1 or 0
				s.f60 += m > 60 and 1 or 0
				if mj then
					keep(s.worst, { r3(m), r3(t), mj }, 5)
				end
				if not (o.exempt and o.exempt(who, "Root", t) == "spin") and geo(P[2].Root, root) > 20 then
					s.root20 += 1
				end
				local v1 = (X[1] - X[2]).Magnitude * hz
				s.vmax = max(s.vmax, v1)
				if X[3] and not (o.accExempt and o.accExempt(who, t)) then
					local lim, v0 = o.accLimit or 400, (X[2] - X[3]).Magnitude * hz
					s.accVec += (X[1] - 2 * X[2] + X[3]).Magnitude * hz * hz > lim and 1 or 0
					s.accSpeed += abs(v1 - v0) * hz > lim and 1 or 0
				end
			end
		end
		s.vmax = r3(s.vmax)
		out[who] = s
	end
	return out
end

-- QA-CAM-01/02/03/06/07
function Q.camera(ctx, o)
	local hz = o.hz or 60
	local r = { cuts = {}, aim = 0, pos = 0, aimWorst = {}, posWorst = {}, roll = {}, west = {}, fov = { 1e9, -1e9 } }
	local pc, pshot
	for i = math.ceil((o.t0 or 0) * hz), math.floor((o.t1 or ctx.duration) * hz) do
		local t = (i + EPS) / hz
		local cf, fov, shot = ctx.camera(t)
		local id = tostring(shot)
		r.fov = { min(r.fov[1], fov), max(r.fov[2], fov) }
		if pshot ~= nil and shot ~= pshot then
			table.insert(r.cuts, i)
		elseif pc then
			local a = deg(math.acos(math.clamp(pc.LookVector:Dot(cf.LookVector), -1, 1)))
			local d = (cf.Position - pc.Position).Magnitude
			if a > ((o.aimExceptions or {})[id] or o.aimLimit or 6) then
				r.aim += 1
				keep(r.aimWorst, { r3(a), r3(t), id }, 5)
			end
			if d > (o.posLimit or 2.5) then
				r.pos += 1
				keep(r.posWorst, { r3(d), r3(t), id }, 5)
			end
		end
		local roll, allowed = deg(math.atan2(cf.RightVector.Y, cf.UpVector.Y)), (o.roll or {})[id]
		if allowed ~= "any" and abs(roll - (allowed or 0)) > 0.5 then
			r.roll[id] = r3(roll)
		end
		local h = V3(cf.LookVector.X, 0, cf.LookVector.Z)
		if t >= (o.lawFrom or 1e9) and h.Magnitude > 1e-3 and h.Unit.X > 0.5 then
			r.west[id] = r3(t)
		end
		pc, pshot = cf, shot
	end
	if o.cuts then
		local same = #o.cuts == #r.cuts
		for k, f in o.cuts do
			same = same and r.cuts[k] == f
		end
		r.cutsMatch = same
	end
	r.fov = { r3(r.fov[1]), r3(r.fov[2]) }
	return r
end

-- QA-ANI-10/11 (gap = signed distance from the striking far face to the nearest receiver box)
Q.CONTACTS = {
	{ id = "C-09", t = 9.10, by = "tg", limbs = { "Right Arm", "Left Arm" }, on = "sp", parts = { "Head" }, lo = 0.35, hi = 0.65, hold = 0, near = true },
	{ id = "C-10", t = 9.40, by = "sp", limbs = { "Right Arm" }, on = "tg", parts = { "Right Arm", "Left Arm" }, lo = -0.25, hi = 0.25, hold = 0 },
	{ id = "C-11", t = 9.70, by = "sp", limbs = { "Left Arm" }, on = "tg", parts = { "Right Arm", "Left Arm" }, lo = -0.25, hi = 0.25, hold = 0 },
	{ id = "C-12", t = 10.40, by = "sp", limbs = { "Right Leg" }, on = "tg", parts = { "Right Arm", "Left Arm" }, lo = -0.25, hi = 0.25, hold = 2 },
	{ id = "C-13", t = 11.25, by = "sp", limbs = { "Right Arm", "Left Arm" }, on = "tg", parts = { "Torso", "Head" }, lo = -0.25, hi = 0.25, hold = 2, all = true },
	{ id = "C-14", t = 12.95, by = "tg", limbs = { "Right Arm", "Left Arm" }, on = "sp", parts = { "Torso" }, lo = -0.3, hi = 0.3, hold = 2, all = true },
	{ id = "C-25", t = 17.00, by = "sp", limbs = { "Right Leg", "Left Leg" }, on = "tg", parts = { "Torso" }, lo = -0.2, hi = 0.2, hold = 3, all = true },
}
function Q.contacts(ctx, o)
	local out = {}
	for _, c in o.rows or Q.CONTACTS do
		local function gaps(F)
			local g = {}
			for _, limb in c.limbs do
				local best = 1e9
				for _, rp in c.parts do
					local part = F[c.on]:FindFirstChild(rp)
					best = min(best, sdBox(tip(F[c.by]:FindFirstChild(limb)), part.CFrame, part.Size / 2))
				end
				table.insert(g, best)
			end
			return g
		end
		local lowest, tLow = 1e9, 0
		for k = -24, 24 do
			local t = c.t + (k + EPS) / 240
			for _, x in gaps(ctx.frame(t)) do
				if x < lowest then
					lowest, tLow = x, t
				end
			end
		end
		local F0 = ctx.frame(c.t + EPS / 240)
		local at, w0, drift = gaps(F0), tip(F0[c.by]:FindFirstChild(c.limbs[1])), 0
		local any, all = false, true
		for k, x in at do
			local ok = x >= c.lo and x <= c.hi
			any, all, at[k] = any or ok, all and ok, r3(x)
		end
		for k = 1, c.hold do
			drift = max(drift, (tip(ctx.frame(c.t + (k + EPS) / 60)[c.by]:FindFirstChild(c.limbs[1])) - w0).Magnitude)
		end
		local pass
		if c.near then
			pass = lowest >= c.lo and lowest <= c.hi
		else
			local hit = (c.all and all) or (not c.all and any)
			pass = hit and lowest >= c.lo - 0.05 and drift <= 0.05
		end
		out[c.id] = { pass = pass, gapAt = at, lowest = r3(lowest), tLowest = r3(tLow), holdDrift = r3(drift) }
	end
	return out
end

-- QA-ANI-05; o.plants = {{id, who, part, t0, t1, space}}
function Q.plants(ctx, o)
	local out = {}
	for _, p in o.plants do
		local start, prev, step, drift = nil, nil, 0, 0
		for i = math.ceil(p.t0 * 60), math.floor(p.t1 * 60) do
			local F = ctx.frame((i + EPS) / 60)
			local base, w = p.space == "train" and F.train or F.city, soleSet(F[p.who]:FindFirstChild(p.part))
			for k, v in w do
				w[k] = base:PointToObjectSpace(v)
			end
			if prev then
				local s, d = 1e9, 1e9
				for k = 1, 5 do
					s, d = min(s, (w[k] - prev[k]).Magnitude), min(d, (w[k] - start[k]).Magnitude)
				end
				step, drift = max(step, s), max(drift, d)
			else
				start = w
			end
			prev = w
		end
		out[p.id .. " " .. p.who .. " " .. p.part] = { pass = step <= 0.05 and drift <= 0.10, step = r3(step), drift = r3(drift) }
	end
	return out
end

local PROPS = {
	Light = { "Enabled", "Brightness" },
	ParticleEmitter = { "Enabled", "Rate", "TimeScale" },
	Trail = { "Enabled" },
	Beam = { "Enabled" },
	Frame = { "BackgroundTransparency" },
	ImageLabel = { "ImageTransparency" },
	TextLabel = { "Text", "TextTransparency" },
	ColorCorrectionEffect = { "Brightness", "Contrast", "Saturation" },
	DepthOfFieldEffect = { "FocusDistance", "InFocusRadius" },
}
-- every effect property the cut owns, plus the rendered camera
function Q.snapshot(roots)
	local snap, seen = {}, {}
	for _, root in roots do
		for _, d in root:GetDescendants() do
			local props = d:IsA("Light") and PROPS.Light or PROPS[d.ClassName] or (d:IsA("Sound") and d.Name:match("^Bed") and { "Volume" })
			if props then
				local key = d:GetFullName()
				seen[key] = (seen[key] or 0) + 1
				key ..= "#" .. seen[key]
				for _, p in props do
					local v = d[p]
					snap[key .. "." .. p] = type(v) == "boolean" and (v and 1 or 0) or v
				end
			end
		end
	end
	local cam = workspace.CurrentCamera
	snap["cam.x"], snap["cam.y"], snap["cam.z"], snap["cam.fov"] = cam.CFrame.X, cam.CFrame.Y, cam.CFrame.Z, cam.FieldOfView
	return snap
end
-- QA-VFX-03, QA-FPS-01
function Q.fps(ctx, o)
	local runs, refName = {}, o.ref or "60"
	for name, pattern in o.patterns do
		local cps = {}
		ctx.run(pattern, o.t0, o.t1, function(t)
			cps[string.format("%.4f", t)] = Q.snapshot(ctx.roots())
		end)
		runs[name] = cps
	end
	local out, ref = { mismatches = 0, worst = {} }, runs[refName]
	local function bad(key, a, b)
		if type(a) ~= "number" or type(b) ~= "number" then
			return a ~= b
		elseif key:sub(1, 4) == "cam." then
			return abs(a - b) > 0.001
		end
		return abs(a - b) > max(0.1 * max(abs(a), abs(b)), o.floor or 0.02)
	end
	for name, cps in runs do
		if name ~= refName then
			for tk, snap in cps do
				local base = ref[tk] or {}
				for key in base do
					snap[key] = snap[key] == nil and "missing" or snap[key]
				end
				for key, v in snap do
					if bad(key, base[key], v) then
						out.mismatches += 1
						if #out.worst < 12 then
							table.insert(out.worst, { tk, name, key, tostring(base[key]), tostring(v) })
						end
					end
				end
			end
		end
	end
	out.pass = out.mismatches == 0
	return out
end

-- QA-LIF-02/04/05: compare before setup with after Destroy, and across runs
function Q.census(player)
	local L, cam = game:GetService("Lighting"), workspace.CurrentCamera
	local webs = workspace:FindFirstChild("SpiderWebs316")
	local c = {
		workspace = #workspace:GetChildren(),
		camera = #cam:GetChildren(),
		lighting = #L:GetChildren(),
		sound = #game:GetService("SoundService"):GetChildren(),
		terrain = #workspace.Terrain:GetChildren(),
		webs = webs and #webs:GetChildren() or 0,
		camType = cam.CameraType.Name,
		fov = r3(cam.FieldOfView),
		camPos = tostring(cam.CFrame.Position),
	}
	for _, k in { "ClockTime", "Brightness", "ExposureCompensation", "EnvironmentDiffuseScale", "EnvironmentSpecularScale", "GeographicLatitude", "FogStart", "FogEnd" } do
		c[k] = r3(L[k])
	end
	for _, k in { "Ambient", "OutdoorAmbient", "ColorShift_Top", "ColorShift_Bottom", "FogColor" } do
		c[k] = L[k]:ToHex()
	end
	for _, e in L:GetChildren() do
		if e:IsA("PostEffect") then
			c["post." .. e.Name] = e.Enabled
		end
	end
	if player then
		c.active, c.lease = player:GetAttribute("Cinematic101Active"), player:GetAttribute("CameraLease323")
	end
	return c
end
function Q.diff(a, b)
	local d = {}
	for k, v in a do
		if b[k] ~= v then
			d[k] = { tostring(v), tostring(b[k]) }
		end
	end
	for k, v in b do
		if a[k] == nil then
			d[k] = { "nil", tostring(v) }
		end
	end
	return d
end

function Q.run(ctx, list, o)
	local res = {}
	for _, name in list do
		local ok, r = pcall(Q[name], ctx, o or {})
		res[name] = ok and r or { pass = false, note = "probe error: " .. tostring(r) }
	end
	return HS:JSONEncode(res)
end

return Q
```

The probes not listed here use the same helpers exactly as their table rows state.

## 3. Visual review protocol and capture list

### 3.1 Passes and viewing conditions

1. **Effects-off animatic** at normal speed from the shot cameras (QA-VIS-01). The Studio-only attribute `SpiderQA323FX = false` on `RS.SpiderCombat` turns off particles, trails, flash, vignette pulses, shake, depth of field and grade; bodies, camera, webs, subtitles and letterbox stay (⟂C7). Watch once muted (L04-0016), once with sound.
2. **Diagnostic camera:** a fixed side view (east, 12 studs, contact height, 40°) over every contact and plant, exposing slides the shot camera hides (CAMERA-24; L01-0168); Edit or previs.
3. **Final:** effects and sound on.
4. **Narrow viewport:** 4:3, sound off, subtitles on (L03-0026).
5. **Interruption** cases (sections 4 and 6).

Aids, not verdicts: the strips once flipped horizontally (L06-0033); a previs pass with the actors hidden, to catch effects without a source (L03-0147); no-effect versus full at C-25, plus contact-only if C4 exposes layer switches (L04-0053, L04-0076).

Every capture carries a slate, in the file name or a sidecar line: spec fingerprint, build step, frame rate, graphics level, target hero and scale, shot, t, τ, FOV, aspect, effects on or off (L03-0149, L06-0258). Example: `S10b f1020 t17.000 tau17.000 fov44 16x9 fx-on.png`.

### 3.2 Per-shot sign-off

One row per shot; the reviewer signs each with mode (Play recording, previs, stills), date and verdict. "sub" marks a key moment while a subtitle shows (the CAM-05 lower bound is −0.65). Points marked (pt) are spec points.

| Shot | Must read (brief "Information") | Key frames (stills) | CAM-05 witnesses | Compare with |
|---|---|---|---|---|
| S00 | Black, letterbox, the sting: something is coming | 9 | — | — |
| S01 | A train races through a canyon, enemy on its roof | 60 | target Torso, nose (pt) | M1 (memory) |
| S02 | Spider-Man, very high, has seen it | 111, 135 | his Head | M7 (memory); SM2 `00120.000s.jpg` |
| S03 | The commitment, the height, the train below; the frame rights | 207, 240 | his Torso, Head | M3 (memory) |
| S04 | One web, one swing, a controlled landing on the moving train | 255, 264, 294, 306 | his Torso, anchor A (pt) | M6; Rivals swing sheet 18.3–20.8 s; SM2 `00430–00442` |
| S05 | The opponent, the distance, the threat | 396, 465 (sub) | his Head, target Torso | M1 |
| S06 | He sees everything; he is faster | 481, 546 | his Head, target fist | M4 (memory) |
| S07 | He out-fights the enemy and launches them | 564, 582, 624, 675 (sub), 705 | contact witnesses | M1, M6; Rivals combat 14.8–16.9 s; SM2 `00075–00092` |
| S08a | The enemy hits back; he goes over the side | 777, 798 | target arms, his Torso | M1 |
| S08b | Real danger; the speed is the threat | 834, 864 | his left hand, Head; target Head | M1; Rivals hang 34.2–36.6 s |
| S09 | The train's speed as a weapon; he gets behind | 882, 885 (sub), 912, 936 | his Torso, anchor V (pt) | M6, M1 |
| S10a | He pulls the enemy into the blow | 963, 972, 996 | his Torso, target Torso | M6 |
| S10b | The decisive blow, exactly at damage time | 1019, 1020, 1022, 1026, 1050 | both soles, target Torso | M6; SM2 `00558–00572`; `spider-rescue-impact/contact-1…5`; Rivals kick 25.8–27.3 s |
| S11a | The impact broke something; out of control | 1056 | target Torso | M2 (memory) |
| S11b | The track ends | 1134 (sub) | beam end (0, 48, −400) (pt) | M2 |
| S12a | Scale and speed; he goes for the front | 1170 (sub) | nose (pt), his Torso | — |
| S12b | He secures the enemy and takes the front | 1207 (sub), 1218 | his Torso, target Torso | — |
| S13 | His plan: a web brake | 1242, 1332 | his Torso, both arms | M5, M2 |
| S14a | It costs him everything | 1374, 1380 | his Torso, left arm | M2 |
| S14b | The size of what he holds; still not enough | 1419, 1440 | his Torso, nose (pt) | M2 |
| S14c | He did it, at the very edge | 1497 | his Torso, nose front (pt) | M2 |
| S15 | Exhausted, safe, wry | 1536, 1566 (sub) | his Head, cocoon, beam end (pt) | — |
| S16 | The web over Manhattan; the title; the character | 1644 (sub), 1674 | his Head, right arm, cocoon; all eight strands in frame; fill walls south of z −400 out of frame until 28.00 | — |

A shot fails when its "must read" line does not land at normal speed, whatever its numbers say. QA-VIS-04 is the lead's sign-off on the owner's Play recording of the whole cut at 60 fps.

### 3.3 Captures

- **Contacts (QA-VIS-02):** frames c−1, c, c+2 and c+6 (formation, contact, peak, decay; L03-0051, L03-0070) for C-09…C-14 and C-25, from the shot camera and the diagnostic camera, each with a landmark checklist: mask, striking fist or sole, target head and chest, planted foot. Also frame 1022 (17.033, the first clear frame after the two-frame flash; L04-0120), the swan (207), the brace (1236), the stop (1497) and the final image (1674).
- **Filmstrips (QA-VIS-03):** 10 fps, Act I 0.0–5.3, Act II 5.4–17.5, Act III 17.6–28.5, plus frame 1497 (L03-0033); detail strips start before an action's anticipation and end after its recovery (heel 9.95–10.70, finisher 16.55–17.65).
- **Costume worst case (L01-0160):** `PERCH_CROUCH`, `THREE_POINT_LAND`, `HANG_ONE_HAND`, the heel twist, `TS_STRAIN` and the target's `HAMMER_RAISE` with a caped or bulky target costume.
- **Onion skins and paths (L06-0160, L04-0082):** the dive, heel kick, uppercut launch, vault and flying kick as clones at 0.05 s steps, transparency 0.7, in an Edit preview cleaned up in the same call; witness paths (fist ends, heel circle, soles) from `export`.
- **Reference comparisons:** side by side, and a 50 % overlay at the same aspect where a frame receipt exists (SM2 reveal frames, the Rivals traced sheets in `04 Characters and Pop Culture/SMASH Roster/Media/Spider 319/`; L06-0051). M1–M5 and M7 are memory receipts: compare against C6's written receipt, without an overlay.

Three production routes, in order of preference:

1. **Play recording** (Win+Alt+R). Frames come from the ffmpeg bundled with `imageio-ffmpeg` (`python -I -c "import imageio_ffmpeg; print(imageio_ffmpeg.get_ffmpeg_exe())"`, then `-vf fps=10`); sheets and zebra counts use PIL. The Studio-only QA timecode in the bottom bar (`t`, τ, shot, frame) names every frame.
2. **Blender previs** from C7's `export` command (camera, both doubles' parts, the cars and the web endpoints at chosen frames), rendered in the v319 previs set. Labelled previs.
3. **Edit capture** after `step(t)`, only if the Edit viewport renders; it was reported dark (teardown §0).

**Recording cut audit (QA-CAM-01 in Play).** Mean absolute difference between consecutive 160 × 90 frames; peaks above six times the running median are cuts; read each cut's timecode; each must sit within one recorded frame of its table time.

### 3.4 Defect log

Every finding is one row in `build log.md` (L03-0004); reviewers never move a locked item (§8.1, §8.2, §4.4) to make a frame look better.

| # | First visible frame | Shot | Observation | "Must read" line threatened | Layer (body, contact, camera, VFX, light, audio, stage) | Hypothesis | One-variable retest, same camera | Evidence mode | Status |
|---|---|---|---|---|---|---|---|---|---|

Status: open, fixed-unverified, verified (re-run report path) or accepted-limitation (the lead's reason).

## 4. Lifecycle and robustness

### 4.1 Lifecycle (QA-LIF)

| ID | Procedure | Pass |
|---|---|---|
| QA-LIF-01 | full run 0→28.5 at 60 Hz with `LogService.MessageOut` connected for the call (and disconnected in it) | 0 errors; 0 warnings beyond the spec's declared list |
| QA-LIF-02 | `census` before setup and after `Destroy` plus 0.5 s of web stepping | empty diff, except the web pool (bounded, disabled); no staged folder left in `RS.SpiderCombat`; `OnDemand310` originals unchanged |
| QA-LIF-03 | C7 `interrupt`: `Destroy` at 0.10 (black hold), 3.0, 12.0, 16.98 (L01-0052), 17.02 (inside the hold), 24.0 and 28.40 (after the restore); `Destroy` twice; a fault injected at 15.0 (`C.Camera` errors) | full restore each time: empty diff, saved camera back, `Cinematic101Active` false, no `CinemaAudio264` folder, no burst or sound after `Destroy`; exactly one warning for the fault ([fallback shot](../../../../01%20Cutscenes/Development%20Studies/Cinematography/Cinematic%20interruption%20with%20a%20useful%20fallback%20shot.md)) |
| QA-LIF-04 | two complete runs back to back, then a ten-run soak in five calls (five complete, five interrupted at seeded times; checklist CLEANUP-10, L01-0168) | identical census after each run, Terrain attachments and web pool included |
| QA-LIF-05 | C7 `lease`: at 12.0 write `CameraLease323 = "qa-other"` and a sentinel camera (Custom, FOV 70, at (0, 500, 0)); `Destroy` at 13.0 | sentinel kept; lease and `Cinematic101Active` untouched; all our instances gone ([camera lease](../../../../01%20Cutscenes/Development%20Studies/Cinematography/Camera%20ownership%20as%20a%20temporary%20lease.md)) |
| QA-LIF-06 | C7 `fallback`: without `Spider323Assets` (L04-0121), then without `Spider255Assets` | stand-ins (three grey blocks per car 8 × 9 × 22.4 with a darker stripe, a 5 × 7 beam) or `Fallback316` slabs; one declared warning; black ≤ 1.00 s; LIF-01 passes |
| QA-LIF-07 | Play (section 6) | the client sees the target's health drop at t in [17.00, 17.15], never before 16.983; QA-CON-01/02 pass |

### 4.2 Network and late join (QA-NET, C8)

Roles × stages follow [observation matrices](../../../../10%20Optimization%20and%20QA/Development%20Studies/Quality%20assurance/Multi%20client%20observation%20matrices.md); every role must agree on the outcome.

| ID | Procedure | Pass |
|---|---|---|
| QA-NET-01 (Edit) | bystander: the mock player is neither caster nor target | nothing created, camera untouched, no `CinemaAudio264` folder, `Update` 0→28.5 without error |
| QA-NET-02 (Edit) | late start: first `Update` at 0.6, 3.0, 6.0 and 12.0 (L02-0080), then 2 s at 60 Hz | black only until the earlier of 1.00 s and readiness; the shot is `C.Shot(t_first)`; no one-shot or subtitle older than 0.25 s; at 6.0 the DLG_01 caption stays hidden because its voice was skipped |
| QA-NET-03 (Play) | Studio Settings → Network → Incoming Replication Lag 0.25 s, then 0.75 s (owner; reset to 0 after) | summary `first` ≈ lag − 0.25 (0 when negative); no error; no black beyond 1.00 s |
| QA-NET-04 (Play, optional) | two clients: caster, target player; a bystander; a late joiner at about 10 s if Studio allows | caster and target see the same cuts on their own clocks; the bystander sees only the two bodies leave the arena at about 0.25 s and return at 27.5 s; the late joiner gets no cutscene and no error on `Stop`; damage applied once |
| QA-NET-05 (Play) | the target leaves, or its bot is cleared (F8 → CLEAR MY SPAWNED ENEMIES), mid-scene | server `Stop` ("Participant left") or client "actor removed"; full restore |
| QA-NET-06 (static) | `UltimateClient101` ignores a `Stop` for another id and a `Start` older than `Duration`, and differs from its pre-edit text only in the V132N line | true |

### 4.3 Regression, stage and performance

| ID | Check | Pass |
|---|---|---|
| QA-REG-01 | each fallback director runs headless, QAUlt188-style ([Testing](../../../../10%20Optimization%20and%20QA/Production%20Guides/Testing.md)) with its data staged: SpiderDirector319, 316, 255, 197; plus C7's kill switch (`Spider323 = false`: 319 at 26/16.3) and missing-data delegate (319 remapped, kick at 17.00) | "OK" for each |
| QA-REG-02 | protected fingerprints (2.2) | equal |
| QA-REG-03 | `_pre323s` backups equal the pre-edit fingerprints; edited modules differ from the recovery-save text only in the intended lines | true |
| QA-REG-04 | two heroes sharing `CinemaAudio264` and `CinematicActors104` run headless: GojoDirector315, SukunaDirector314 | "OK" |
| QA-REG-05 (L03-0032) | after any flexible-event move or re-pose, untouched tracks give bit-identical 60 Hz output versus the previous spec | true |
| QA-REG-06 (L04-0005) | the pose set `PERCH_CROUCH`, `FLYING_KICK_EXT`, `HANG_ONE_HAND`, `TS_BRACE` evaluated after any composer change equals the spec values; stills compared | true |
| QA-REG-07 | knockdown, push and refund still come from the unchanged server (QA-CON-04); no added control denial (O-11) | true |
| QA-STG-01 (C8, L06-0017) | train path at 240 Hz: zNose(24.95) = −398.5 ± 0.05; never beyond z = −400; non-increasing except the declared settle; speed within 1 % of §4.4 outside the eases | true |
| QA-PERF-01 (C8) | harness (Edit proxy): `new()` ≤ 60 ms, `Update` average ≤ 0.6 ms and worst ≤ 1.5 ms over 1,710 frames; client: the same from the Play summary line, which is the binding number | labelled proxy or client |

## 5. Accessibility and settings (QA-ACC, C8)

Player attributes from the lobby Settings page (MenuArcade310); in Edit the harness sets them on the mock.

| ID | Setting | Pass |
|---|---|---|
| QA-ACC-01 | REDUCED FLASHES on (`ReducedFlashes = true`) | flash never shows; vignette pulses at the flash hits; shake ×0.4; 2 segments per web line (`W.lowFn`); emissions ≈ 0.5× (±10 %); no hit light |
| QA-ACC-02 | ENEMY HIT FLASH off (`HitFlash = false`) | flash replaced by the vignette pulse; shake unchanged |
| QA-ACC-03 | CAMERA SHAKE off (`CameraShake = false`) | zero shake (QA-CAM-08); the authored S14a drift stays, because it is path |
| QA-ACC-04 | VOICE SUBTITLES off (`Subtitles = false`) | no subtitle ever; voice lines still play |
| QA-ACC-05 | EFFECT DETAIL Low (`EffectsQuality = "Low"`), and in Play Graphics Quality ≤ 3 | halved emissions, no hit light, halved web segments (brief §9.9) |
| QA-ACC-06 | HERO VOICE LINES off (`VoiceLines = false`) | recorded only: cutscene dialogue ignores it (the setting covers spawn, ability, hit and KO lines) |
| QA-ACC-07 | viewport shape | QA-CAM-05 at 16:9, 4:3, 21:9, 19.5:9; in Play optionally Studio's device emulator at a 4:3 tablet |
| QA-ACC-08 | game volume muted | no error; subtitles keep the voice timing |

## 6. The lead's Play checklist

Play is where Edit's plugin rights stop hiding runtime-only failures. No agent starts or stops Play or calls Studio while it runs; the owner does the steps below and says "done".

**Before Play (lead, Edit):** confirm the harness suite and self-tests are green or logged; set `RS.SpiderCombat` attribute `SpiderQA323 = true`. It enables, in Studio only, one summary line per scene and the timecode in the bottom bar:

`[SpiderQA323] id=… role=caster first=0.000 ready=0.300 assets=full end=28.500 lease=ours fps=59.8/57.1 dtmax=21ms upd=0.42/1.10ms lines=9 lights=3 hp=17.016 err=0`

**Owner, before Play:** in Task Manager check at least 8 GB free memory; close the Roblox Player and other Studio windows. Start every run's recording with Win+Alt+R and stop it when control returns.

**Session A (about 10 minutes)**

1. Press **Play** (F5). Pick Spider-Man and join the round.
2. **Cold run:** stand 10–30 studs from a bot (or press F8 → SPAWN COMBAT AI), aim at it, press **T**. Touch nothing until control returns.
3. **First-person run (L05-0238):** zoom fully in, press T on another bot; the perch must show the whole masked Spider-Man.
4. **Esc mid-shot (L01-0026):** press T; at about 6 s press Esc, wait 2 s, press Esc again. The scene keeps playing; no camera jump.
5. **Second T (L01-0026):** during a scene press T again at about 12 s. Nothing changes.
6. **Reset mid-hang (L04-0110):** press T; at about 14 s (he is hanging off the car) press Esc → Reset Character → Reset. The scene ends; after respawn the normal camera, HUD and arena lighting are back; no letterbox, fog or sky left.
7. **After respawn:** press T once more (the third cycle; [respawn testing](../../../../10%20Optimization%20and%20QA/Development%20Studies/Quality%20assurance/Respawn%20and%20character%20replacement%20testing.md)).
8. Press **Stop** (Shift+F5) and say "done".

**Session B (lead first sets `SpiderQA323FX = false`; optional device emulator at 4:3):** one recorded run. **Session C (owner, in the lobby before joining):** Settings → VISUALS: REDUCED FLASHES on, CAMERA SHAKE off; AUDIO: VOICE SUBTITLES off; one recorded run; switch them back in a later lobby visit. **Optional:** session D (two clients, only with at least 12 GB free: Test → Clients and Servers → 2 players; QA-NET-04/05); session E (Incoming Replication Lag, QA-NET-03); session F, last because it may end the round: at about 10 s switch the Test tab to Current: Server and run `workspace:SetAttribute("MapReady", false)` in the command bar, then `true`; both cameras must restore.

**After each session (lead):** once Play has stopped, read the Output through the MCP (`[SpiderQA323]` lines, errors from the 323 modules); move recordings from `%USERPROFILE%\Videos\Captures` to `07 Play/`; make the sheets, cut audit and zebra counts; fill the sign-off (3.2) and defect log; mark every step passed, failed or not run. Clear `SpiderQA323` and `SpiderQA323FX` before the owner saves (the Studio-only gate keeps them inert in live servers).

## 7. Evidence pack and build log

```
04 Characters and Pop Culture/SMASH Roster/Media/Spider 323/
  00 G1 look-dev/            car stills at 4, 12 and 40 studs (C7 gate G1)
  01 Shots effects-off/      key frames per shot (3.2), slate in the name
  02 Shots final/            the same frames, effects on
  03 Contacts/               C-09…C-14, C-25 at c-1, c, c+2, c+6; shot and side cameras
  04 Filmstrips/             10 fps acts, detail strips, frame 1497
  05 Aspect/                 16:9, 4:3, 21:9, 19.5:9 at the key moments
  06 Reference compare/      side by side and 50 % overlays, receipt id in the name
  07 Play/                   recordings, extracted sheets, cut audit, QA summary lines
  08 QA reports/             harness JSON, self-test JSON, census diffs
```

`04 Characters and Pop Culture/SMASH Roster/Spider-Man Ultimate 323/build log.md` holds dated sections with these tables:

| When | Slice (§9.10) | Item | Measured, or before → after | Reason or rule | Evidence path | By |
|---|---|---|---|---|---|---|

Plus a gate table (G1, each slice's harness run: probe, fixture, pass, failed ids, report path), the defect log (3.4), the measured constants (ROOF_H, ROOF_HW, Z0, V_C, P, g_c, anchors, Y_SP), the fingerprints of every 323 module at each run, and the Play sessions (date, steps run, summary lines, recordings).

## 8. Final report template and honesty rules

```
FIXED — <defect>: <what changed> (evidence: <path>, <label>)
IMPROVED — <quality change>, before → after under matched conditions
TESTED — Edit-verified: <probe ids passed> / failed: <ids> / not run: <ids>
         Play-verified (<date>, owner session): <steps> / not run: <steps>
         Visually reviewed (<mode>): <shots signed off>
FOUND — <issue outside scope or unresolved>, severity (blocks play / corrupts state / degrades feedback / noise), mitigation
NEXT — <smallest next step>
Reminder: press Ctrl+S, then Publish.
```

Rules for whoever writes it:

1. Label every claim with its evidence (section 1); a probe pass is never "looks right", a still is never "smooth".
2. List failed and not-run checks beside the passes; a subagent's pass is reported-but-unreviewed until its report file has been opened ([QA Specialist](../../../../14%20Studio%20Production/Agents/Quality%20Assurance%20Specialist.md), [Independent reviewer](../../../../14%20Studio%20Production/Agents/Independent%20reviewer.md), [evaluation](../../../../14%20Studio%20Production/Agents/Evaluation%20and%20learning.md)).
3. No "perfect", "AAA", "zero bugs" or "fully optimized" (checklist PROCESS-06).
4. State the completion level: authored, visually reviewed (Blender or Studio) or integrated (Play).
5. Known limitations stay visible with severity and mitigation ([release acceptance](../../../../10%20Optimization%20and%20QA/Development%20Studies/Quality%20assurance/Release%20acceptance%20with%20unresolved%20defects.md)); publishing is the owner's decision.
6. End with the owner reminder: Ctrl+S, then Publish.

## Open questions for the lead

1. **Kick frame units.** Owner rule 8 ("3–6 strike frames, a 2-frame hold") gives no frame rate; the brief's own kicks pass only in 30 fps units. Default: strike 0.10–0.20 s, hold = the τ hold (2 or 3 frames at 60 Hz).
2. **QA-ANI-01 strictness.** 30° per 1/60 s is half as strict per second as the checklist's ANIM-01 (30° per 1/30 s). Default: the brief's number gates; the 30 fps-equivalent count is reported.
3. **Studio-only QA features in the director** (summary line, timecode, `SpiderQA323FX`). Default: yes, gated by `RunService:IsStudio()` and the attribute (⟂C7).
4. **Geometry oracle.** Default: harness-prepared clones with `Fidelity310`; `hmap.json` 2.5-D fallback.
5. **Late-start captions.** Default: the director hides a caption whose line began more than 0.25 s before its first `Update` (⟂C7, C5).
6. **EFFECT DETAIL Low.** Default: the 323 FX and stage honour `EffectsQuality = "Low"` like `W.lowFn` does (319 ignored it).
7. **Second hush.** `CinemaAudio264` takes one `hush` event. Default: C5 ends every bed at `hushStop` (24.83) for the 24.95 silence.
8. **Two-client Play tests.** Default: optional, only with at least 12 GB free memory.
9. **Contact penetration band.** Default: the brief's ±tolerance gates; the checklist's ANIM-15 band (−0.02 to +0.10) is reported only.

## Conflicts with the master brief

1. **S11b versus QA-CAM-03.** S11b covers 112 studs in 0.85 s (2.2 studs/frame on average) with an ease-out, which starts faster than average (quadratic: 4.4), so it fails ≤ 2.5. Default: the threshold stands; C1 makes the move nearly linear with a short final ease, or about 64 studs long; otherwise the lead declares an exception.
2. **S15 versus the screen-direction law.** The camera at (−5.0, 46.0, −401.5) sits west of the beam and looks about 68° east of the track axis, mirroring screen direction; QA-CAM-06 fails it. Default: C1 mirrors it to x = +5.0.
3. **Rule 8 units versus §0** ("frames are 60 fps"): see open question 1.
4. **QA-LIF-07** asks for a damage number at 17.0 ± 1 frame, but participants' HUD is hidden and the real bodies are parked about 42,000 studs away (HOLD310), so no number is visible; the client sees the health drop one server step plus replication later. Default: static and data equality, plus the client-observed window [17.00, 17.15] (also C7 K10).
5. **QA-ANI-14**'s 0.05 studs/s² is unmeasurable by finite differences of float32 CFrames. Default: the least-squares fit on τ.
6. **QA-ANI-12** "bounding-box overlap" would flag every close exchange. Default: oriented part-box penetration.
7. **Raycast assumptions** (§4.6 step 6, cameras and webs "must raycast"): the live city meshes are `CanQuery = false` with box collision, so Studio raycasts miss them. Default: harness-prepared clones; runtime anchors stay pre-solved in the spec.
8. **QA-AUD-03** needs two hushes; the unchanged `CinemaAudio264` supports one (live code wins). Default: open question 7.
9. **QA-VFX-03 "particle counts"** cannot be read from the engine. Default: emission counters and property curves.
10. **QA-WEB-05/QA-LIF-02 "nothing survives teardown"** versus the shared web pool that the cut must never clear. Default: pooled, disabled instances are excluded and must not grow (QA-LIF-04).

Vault-checklist rules the brief overrides on purpose (reported, not failed): TIMING-04 (S06 camera at full speed; 1.10 s slowed including ramps), ANIM-21 (S14a 9 Hz tremble), ANIM-22 (27.40 salute in the last second), TIMING-08 (DLG_05 under the fade), CAMERA-02 (S03 roll near 16° per 60 Hz frame), CAMERA-06 (S10b −12 % FOV punch).

## Ledger adoptions

Snapshot at 22:40 on 2026-10-22, while the ledgers are still being written; reconciliation (02 §6) completes it.

Adopted: L01-0016 (2.3), L01-0026 (6), L01-0028 (QA-VFX-05), L01-0049 (1), L01-0052 (QA-LIF-03), L01-0071 (QA-AUD-04), L01-0160 (3.3), L01-0168 (QA-ANI-07/16, QA-LIF-04, 3.1), L02-0010 and L02-0162 (2.7), L02-0015 (QA-CAM-05), L02-0034 (QA-WEB-03), L02-0080 (QA-NET-02), L02-0115 (QA-FPS-02), L02-0123 (2.3), L02-0127 (QA-ANI-01), L03-0004 (3.4), L03-0026 (3.1), L03-0032 (QA-REG-05), L03-0033 (3.3), L03-0039 (QA-FPS-01), L03-0049 (QA-FPS-03), L03-0051 and L03-0070 (3.3), L03-0053 (QA-FPS-02), L03-0069 (QA-VFX-05), L03-0147 (3.1), L03-0149 (3.1), L03-0164 (QA-ANI-00), L03-0197 (QA-ANI-18), L04-0005 (QA-REG-06), L04-0016 (3.1), L04-0030 (3.3), L04-0040 (3.3, Edit only), L04-0053 and L04-0076 (3.1, partial: needs C4 layer switches), L04-0082 (3.3), L04-0110 (6, QA-LIF-03), L04-0120 (3.3), L04-0121 (QA-LIF-06), L05-0029 and L05-0037 (QA-CON-05), L05-0238 (6), L06-0006 (QA-ANI-14), L06-0017 (QA-STG-01), L06-0033 (3.1), L06-0051 (3.3), L06-0053 (QA-CAM-09), L06-0093 (QA-CAM-06), L06-0160 (3.3), L06-0209 (QA-CAM-05), L06-0258 (3.1), L06-0293 (QA-VFX-06).

Rejected: L05-0252 ("a single `Update` writes the camera and every root"): a write that repeats the same value cannot be observed without instrumenting the director; QA-FPS-01's exact checkpoints cover the intent.

## Reference receipts

No film or game footage was viewed for this chapter; it borrows no visual idea. Its evidence is data and text.

| Source | Excerpt | Review mode | Taken | Limitation |
|---|---|---|---|---|
| `SpiderData319` rows in `Archive/SmashUniverse_AutoRecovery_20261022_2145.rbxl` (via `rbxl.py`, C7's dump) | all 780 frames; R6 forward kinematics at frames 347 and 489 | data decode and computation, Python | self-test values (2.7); teardown §4 confirmed | rows only, no `C.Warp`; standard R6 part sizes assumed |
| Thirteen module sources named in sections 2–6 (harness, lifecycle, settings, audio) | whole files or the cited functions | code read | harness pattern, lifecycle paths, settings names, LATE and hush rules, fingerprints | recovery save, not the reopened place |
| City and monorail MeshPart properties | `Spider255Assets`, `Monorail188Assets` | property decode | `CanQuery`, collision data, `Fidelity310` | collision geometry inferred from data size |
| `Blender/Spider316/ult/v319/hmap.json` | eight cells | data read | geometry oracle values | 2-stud grid; overhangs flattened |
| Vault notes cited here, all 18 Quality assurance studies, the 19 files of the Cinematography folder, `14 Studio Production/Workflows/Compliance/auto_checks.md` | full notes | note read | method, order, labels, metrics | guidance, not executed tests |
