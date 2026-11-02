---
title: "Spider-Man Ultimate 323 — C4 Webs, VFX and lighting"
tags: [spider-man, ultimate, cutscene, phase-b, chapter, webs, vfx, lighting, non-mesh, update-323]
date: 2026-10-22
status: phase-b-chapter
implementation: false
---

# C4 — Web, VFX and lighting per beat

Related: [00 Master brief](../00%20Master%20brief.md) · [01 Chapter plan](../01%20Chapter%20plan.md) · [03 Current cutscene teardown](../03%20Current%20cutscene%20teardown.md) · [C7 Technical implementation and data](C7%20Technical%20implementation%20and%20data.md) · [C5 Audio music and voice](C5%20Audio%20music%20and%20voice.md) · [Hero record](../../Spider-Man.md) · [Owner preferences](../../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) · [VFX and animation compliance checklist](../../../../14%20Studio%20Production/Workflows/VFX%20and%20animation%20compliance%20checklist.md)

This chapter specifies every web line, effect and light in "The Last Train" so the cut reads as physical, warm and readable without an effect covering the action: the web states for all seventeen web ids, the stitch fan solved from the train's speed profile, every emitter and burst, the lighting, flash and grade per shot, a readability audit, a budget, and the `webs` and `fx` data in C7's schema. Everything is non-mesh, every texture already exists in the place, and nothing is white.

**How to read it.** Times are τ seconds (the choreography clock) on the 60 fps grid unless a row says "real t"; 14.6333 means frame 878/60. Spaces are **city** (set frame O), **train** (roof y = 0, +z toward the rear, origin at the nose's chrome tip, C7 §8.1) and **actor** (a double's part plus an offset). Values owned by another chapter carry the brief's nominal and a hand-off mark: ⟂C1 camera, ⟂C2 Spider-Man's body, ⟂C3 contacts and the target, ⟂C5 audio, ⟂C7 code. C7's measured constants: roof 9.648 above the beam top, Nose body z [0.34, 22.59], Mid [23.39, 45.79], car half-width 4.0, skirt 2.4 below the beam top (`skirtY` = −12.05), Z0 = 487.51 at V_C = 36.

## 1. Effect law for this cut

### 1.1 What an effect may be

1. **Carriers.** Every effect layer is a ParticleEmitter (some flipbook), a Beam, or the shared web system's Beams. Each sits on an invisible anchored carrier Part (Size 0.2, Transparency 1, CanCollide, CanQuery and CanTouch false, CastShadow false, as in `SpiderFX319U.carrier`), on an Attachment, or inside `SpiderWebs316`. This is owner rule 3 (brief §1.2) and checklist O-01/O-02.
2. **No Trail instances.** A Trail records world positions, and every body here rides a train at 36–54 studs/s, so it would draw the train's travel instead of the limb's arc (§1.4); §4.5's Beam ribbon replaces it.
3. **Inherited parts.** The only Part-based visuals are the kept web system's own: the travelling glob (a 0.42-stud ball, at most 0.15 s) and the splat decal, owner-accepted in 316/317 and unchanged (brief §9.1).
4. **Lights.** PointLights only, at most three at once: Spider-Man's key, the target's rim and one FX light (§6.4). Brightness never exceeds 2.
5. **Screen layers.** Only the director's: vignette, the warm flash frame, letterbox, subtitles and fade (C7 §5.4). There is no other GUI and no BillboardGui (QA-VFX-01).
6. **Physical set.** The train, track and city are meshes and are not effects (brief §4.3).

### 1.2 Warm, never white

| Role | Colour (RGB) | Where | Cap |
|---|---|---|---|
| Contact flare | 255,178,110 | every strike | transparency ≥ 0.15, LightEmission 0.6 |
| Shock ring | 255,236,200 | medium and big stacks | transparency ≥ 0.25 at birth, ≥ 0.7 once the ring passes 60 % of frame height |
| Hit sparks | 255,240,200 → 255,214,72 | strikes | thin streaks, 0.4 studs wide at most |
| Metal sparks | 255,236,180 → 255,170,80 → 220,90,40 | skids, stomp, scrape, undercarriage, brakes | LightEmission 0.55 |
| Arcing sparks (cab) | 214,228,255 → 255,200,140 → 255,150,80 | after the slam only | small; the cool start lasts 40 % of life |
| Dust and grit | 186,176,164 (roof), 190,178,160 (beam concrete) | contacts, landings | LightInfluence 1 (lit by the scene) |
| Brake smoke | 150,140,132 | the stop | transparency ≥ 0.65 |
| Wind streaks | 244,236,224 | train air | transparency ≥ 0.55 |
| Motes | 255,214,170 | air | size 0.18 |
| Smear ribbons | 255,244,232 → the suit accent | strike sweeps | transparency ≥ 0.35 |
| Sense ripple | 255,240,220 | 8.02 | transparency ≥ 0.75 (brief S06) |
| Webs | `W.colorFor(caster)` (off-white #F2F2EE, symbiote black, Noir warm grey) | all webs | system values |
| Warm flash | 255,170,110 frame at 0.78 | 17.00 only | 2 frames (§6.5) |

Nothing is pure white; the brightest additive element is a 0.6-emission flare at ≥ 0.15 transparency, sized to the camera (§7); Bloom 0.3, 22, 1.25 (LIGHT-01 passes).

### 1.3 No comic treatment

Banned (owner 317, brief rule 4): the 316 halftone, star, squiggle and crack textures, the `HA_*` textures (letters) and symmetric starbursts such as `VFX_impact_burst` (VFX-07, VFX-16). Hits read through a contact flare, ring, directional sparks, dust, the hit light and a camera punch (⟂C1); spider-sense is one pale ring.

### 1.4 Origins, directions and the moving train

From 5.10 s every body rides a train at 36–54 studs/s; an emitter that ignores this drags its particles along like an accessory or leaves its accents sliding off the contact, so each layer names its space ([Emission space and inherited motion on moving heroes](../../../../03%20VFX/Development%20Studies/VFX%20production/Emission%20space%20and%20inherited%20motion%20on%20moving%20heroes.md); [Specify particle birth and carrier motion separately](../../../../03%20VFX/Non-mesh%20Production/Engine%20and%20Lifecycle/01%20Specify%20particle%20birth%20and%20carrier%20motion%20separately.md)).

| Space | Mechanism | Used for | Why |
|---|---|---|---|
| **T** (train-locked) | The carrier is placed each frame at `TrainFrame(τ) * localPoint`; `LockedToPart = true`. For residue, the global `Acceleration` adds a headwind of +z × 0.6·v(τ). | contact flares, rings, hit sparks, hit dust, landing dust, skids, the ripple | A ring born on the roof must stay on the roof. A world-space ring would slide 11 studs rearward in its 0.3 s life at 36 studs/s. The train frame has the city's axes (except the 1.5° lurch), so a global acceleration on z is a train-frame headwind. |
| **W** (world-shed) | The carrier follows the train, but particles are world-space (`LockedToPart = false`, no velocity inheritance) | wind streaks, undercarriage and brake sparks, the cab trickle, brake smoke, motes on the train | These are "air at rest" or sparks the train leaves behind. Relative to a riding camera they stream backward at v(τ) on their own, which is exact and frame-rate independent. |
| **City** | The carrier is fixed in city space | facade splats, perch and end motes, beam-end dust | world objects |
| **Body** | The carrier is placed at a double's witness each frame | Act I body wind (S03–S04) | He moves through still air |

**Bursts capture their anchor once.** A burst row's anchor (a contact witness or a part) is sampled at its τ, converted to train space, and held there. The sparks then do not ride a launched target into the sky.

**Trail failure, measured.** A heel kick sweeping at about 25 studs/s for 0.06 s draws a 1.5-stud arc, but a world Trail adds a 2.2-stud rearward shear at 36 studs/s; on the target's fist at 9.05 the tail even lands **ahead** of the fist.

**Directions.** Every burst has a force direction `dir` in train space (§9). Sparks leave along it in a 25–50° cone, never radially from a root (VFX-07). Dust is biased away from the active camera, so residue clears the lens instead of filling it (VFX-22).

### 1.5 Clocks

| Runs on | What |
|---|---|
| **τ** (`C.Tau`) | the web schedule and its tension and yank keys, bursts, streams, smear ribbons, the FX light curves, carrier positions, the grade keys (C7 §2.4) |
| **real t** | the screen flash, the vignette pulse, the fade (C7 §1.3) |
| `W.clock` (os.clock) | the web system's internal springs and fades (not editable). The drift is ≤ 0.05 s across a hold (C7 §6.2). |
| particle **TimeScale** | 0.1 in the S06 slow motion (the `timeScale` keys), 0.05 during each hold, 1 otherwise, written only on change (C7 §6.3) |

A burst fires when τ crosses its time in the half-open window (prev, cur], never more than 0.25 s late (C7 §6.4) and never twice, even after a clock jump (CLEANUP-18).

### 1.6 Lifetimes and dissipation

Every impact layer is gone within 1.5 s (CLEANUP-01; owner "no lingering effects"): flare 0.10 s, ring 0.34, sparks ≤ 0.34, dust ≤ 0.85, beam-end dust and brake smoke ≤ 1.6. Only story objects live long: the eight strands, their splats, the pin splat and the cocoon, removed under black at C7's restore (28.30). Residue is dimmer and slower than the contact and never re-expands ([Effect phases and primary shapes](../../../../14%20Studio%20Production/Knowledge/Concepts/Effect%20phases%20and%20primary%20shapes.md); VFX-28).

### 1.7 Budgets and tiers (brief §9.9)

Live web lines ≤ 10 (cap 16), particles ≤ 600, wind ≤ 45/s, brake sparks ≤ 60/s, motes ≤ 30, lights ≤ 3, brightness ≤ 2; Low and ReducedFlashes halve particles, drop the FX light and halve web segments (§6.8 tiers, §8 heaviest moment).

### 1.8 The texture bank

Only ids already in the place: following C7 §6.1, `VFXTextures181` plus the web system's own constants.

| Key | Id | Source in the place | Job here |
|---|---|---|---|
| `VFX_flare` | 112302757110696 | `RS.SpiderCombat.VFXTextures181` | contact flare (the 319 flare) |
| `VFX_shockwave_ring` | 138379578608249 | same | shock ring, flat dust ring, sense ripple |
| `VFX_spark_streak` | 82565522853558 | same (also `SpiderWebs316` STREAK) | hit, metal, arcing and shed sparks |
| `VFX_spark_dot` | 118726235410111 | same | motes, the arc glint |
| `VFX_smoke_puff` | 136510543292223 | same | hit dust, brake smoke |
| `VFX_smoke_flip4x4` | 86117271417708 | same (1024 px, Grid4x4) | landing, slam and beam-end dust (OneShot flipbook) |
| `VFX_wind_strip` | 102376697308765 | same | wind streaks |
| `VFX_trail_soft` | 135891064698088 | same | smear ribbons (Beam) |
| `STRAND` | 80963139231692 | `SpiderWebs316` (`W.STRAND`) | web lines (system) and the cab-corner wrap beams |
| `SPLAT` | 108696183532523 | `SpiderWebs316` (`W.SPLAT`) | splats (system) |
| vignette | 73347925956974 | `SpiderDirector319` | the director's vignette (C7) |

I inspected the 181 sources (`Blender/VFX181/tex_sheet.jpg`) and measured the PNGs; the flip sheet is 1024² RGBA, an exact Grid4x4 multiple. `VFXTextures165`'s useful textures (`spark_thin`, `orb`, `smoke_a`) duplicate these, and one bank keeps C7's loader simple.

## 2. The web system as used here

### 2.1 Calls used

All webs go through `RS.SpiderCombat.SpiderWebs316`, read in full from the recovery save (24,275 bytes).

| Call | Used for | Our parameters |
|---|---|---|
| `W.fire{from, to, travel, width, color, splat, normal, slack, tag, onStick}` | every line | `from = W.wrist(double, "Left"/"Right")`; `travel = stick − fire`; `color = W.colorFor(payload.caster)`; `tag = "Spider323"` |
| `h:tension(k)` | the slack-to-taut ramp, the S15 sag | per-frame target from the row's tension keys |
| `h:yank(p)` | the bites, the yanks at 10.85 and 16.20, the strain pulses | see §3.2 |
| `h:snap()` | W-A, W-V, the stitch snaps (22.90, 23.65) | — |
| `h:release(fadeT)` | W-P, W-Y1, W-Y2, W-Z, W-N1 | fadeT 0.12 |
| `W.splat(pos, normal, {size, color, life, follow})` | every sized or long-life splat (§2.3) | in `onStick`, the line fired with `splat = false` |
| `W.cocoon{target, life, color}` | 25.60 | life 3.9 (past the end; released at restore) |
| `W.Step(0)` | end of `FX:Update` | C7 §6.2: re-resolves endpoints after posing |
| `W.Count()` | the line budget probe | QA-WEB-05 |

Not used: `W.net`, `h:cut()`, `h:retarget`, `W.surface` (§2.5) and **never** `W.clear()`, whose pools every kit web shares (C7 §6.1).

### 2.2 What each state looks like (from the code)

- **Fire.** The glob flies from the wrist with an ease-out cubic over `travel`. A side wave of amplitude min(1.1, 0.06·L + 0.15) decays on a spring (k 40, ζ 0.55).
- **Stick.** A splat disc squashes in (0 → 1.25 → 1 over 0.13 s), 9 streak particles burst along the normal (4 on Low), and a recoil packet runs back along the line for 0.2 s.
- **Tension k.** The line thins to (1 − 0.2k) of its width. The sag target is (1 − k)·slack·L·0.11, reached on a spring (k 110, ζ 0.32), and k eases toward its target at 1 − e^(−14·dt).
- **Yank p.** A 23 Hz and 31 Hz vibration of amplitude 0.22·p decays as e^(−7t), and k is forced to 1.
- **Snap.** The hand end recoils to the anchor with an overshoot (back-out, s = 1.9) over 0.18 s, fades from 0.03 to 0.18 s, and is killed at 0.2 s: the brief's whip back to the wall (S09, S14a).
- **Release t.** A plain fade over t, killed at t + 0.02.
- **Width.** The anchor end is 1.35 × width and the hand end 0.8 × width (a taper toward the hand).
- **Segments.** 4 Beams × 10 segments (2 × 6 on Low).

### 2.3 Width, slack and travel per kind

| Kind | Width | Slack | Travel (stick − fire) | Splat | Why |
|---|---|---|---|---|---|
| swing (W-A) | 0.30 | 0.45 | 0.10 | 2.2 | the anchor must read at about 38 studs from the S04 lens ([Web-swing staging starts with an anchor the viewer can infer](../../../../01%20Cutscenes/Cinematic%20Atlas/Cutscene%20direction/Web-swing%20staging%20starts%20with%20an%20anchor%20the%20viewer%20can%20infer.md)) |
| pull (W-P), yank (W-Y1/2) | 0.28 | 0.35 | 0.05 | 1.1 (follows the torso) | short, close lines |
| vault (W-V) | 0.30 | 0.45 | 0.0833 | 1.6 | — |
| zip (W-Z) | 0.30 | 0.20 | 0.0167 | 1.3 (follows the Nose body) | the stick lands before the zip pull at 19.97 (cause before effect) |
| pin (W-N1) | 0.30 | 0.10 | 0.05 | 2.0, life to the end | the splat is the pin (brief S12b) |
| stitch (W-S1…S10) | 0.34 | 0.30 | 0.0833 | 1.8, life to the end | long lines in the final image; slack 0.30 keeps the S15 sag ≤ 0.033·L |

**Splat sizes (C6 question 7).** `W.fire`'s own splat is fixed at 1.5 studs for 1.6 s (1.1 for 1.0 s on a body), so every row with another size or life fires with `splat = false` and calls `W.splat` itself; only W-P and W-Y keep the built-in. So yes: the stitch anchors reuse the existing splat (`W.SPLAT`; its squash-in and 9-streak burst give M5's spread) at 1.8 studs, up to 2.4 if the S16 stills need it. No new texture, no lattice.

### 2.4 Strand look and skins

The strand is the 317 opaque off-white texture (`80963139231692`, `#F2F2EE`, LightEmission 0.04, LightInfluence 0.9), never overridden (316/317 history in [Spider-Man](../../Spider-Man.md)). The lines take the golden light: front-lit (S13, S15, S16) they read cream against cooler facades; backlit (S14b) they read darker against a bright sky, as the SM2 reveal frames show (R1, R2). Skins come through `W.colorFor(payload.caster)`; the ribbon tail uses `SkinVFXColor` or RGB(255,64,64), as in 319.

### 2.5 Endpoints

- **Wrist.** `W.wrist(model, side)` is 0.12 studs from the end of the rigid arm block (the arm's local (0, −0.88, −0.02)); with the arm out sideways it sits about 2.4 studs from the torso centre, which drives §3.4.
- **Order-independent resolution.** `FX:Update` ends with `W.Step(0)` (C7 §6.2), re-resolving every endpoint against this frame's posed doubles without advancing the springs, so no web trails the wrist by v·dt (0.6 studs at 36 studs/s and 60 fps); probe: root-to-wrist ≤ 0.15 studs on rendered frames (§7).
- **World anchors are pre-solved; nothing raycasts at runtime.** The 120 city MeshParts are CanQuery- and CanCollide-false with box collision (C8's geometry oracle); even with C7's CanQuery = true, a ray meets each mesh's bounding box, not its wall. Each city row's `pos` and `normal` are baked into the spec and only read, and no row reaches `W.fire`'s `W.surface` fallback (an unfollowed splat without a normal). Phase C confirms each anchor on C8's prepared clones (QA-WEB-02, ≤ 0.15) with `pos` on the face or up to 0.1 in front, never behind (the decal sits 0.03 off `pos`), and logs any move. My offline check is R13.
- **Train anchors** (W-Z) are `{part = Nose Body, off}`, `off` computed once from the train-space point, so the line and its splat (`follow = Nose Body`) ride the car; a Vector3 anchor would leave the splat in the air behind a 54 studs/s train.
- **Body anchors** (W-P, W-Y, W-N1) are `{part = target Torso, off}`. They are scaled by the target's scale through C3's witnesses (`chest`) where one exists.

### 2.6 Line budget and ownership

C7's validator sweeps each line over [fire, release + 0.2], the cocoon counting 2. The peak is **10** (eight strands plus the cocoon from 25.60); the snap and re-fire overlaps (23.00–23.10, 23.75–23.85) reach 9 (R12). Six of `W.CAP`'s 16 slots stay free for other players' kit webs; if one still forces a snap of our oldest strand, C7's cap watchdog re-fires it (C7 §6.2). On `Destroy` FX kills only its own lines (`h:kill()` in pcall), releases the cocoon (0.05), sets its splats' `life = 0` and destroys its carriers and corner beams ([Temporary objects and interruption cleanup](../../../../14%20Studio%20Production/Knowledge/Concepts/Temporary%20objects%20and%20interruption%20cleanup.md)).

## 3. Web schedule

### 3.1 Master table

Frames are n/60. City anchors are the pre-solved values of §2.5; only Phase C's clone check may move them.

| Id | Hand | Kind | Fire | Stick | Taut | Release | Mode | Target |
|---|---|---|---|---|---|---|---|---|
| W-A | L | swing | 4.25 (255) | 4.35 (261) | 4.40 (264) | 4.90 (294) | snap | east tower face above the 179-high setback, city (25.0, 185, 312), normal (−1, 0, 0); `hmap.json` puts the face at 24 < x ≤ 26, so the brief's 23.9 floats; §4.6 step 4 finalises |
| W-P | R | pull | 10.70 (642) | 10.75 (645) | 10.85 (651) | 11.00 (660) | release 0.12 | target chest witness (⟂C3) |
| W-V | R | vault | 14.55 (873) | 14.6333 (878) | 14.70 (882) | 15.20 (912) | snap | west facade, city (−17.9, 86, 59.1): z = his hand's city z (29.1 at 14.55) + 30; y 86 because the block is 90 high here (the brief's ≈ 100 is in the air), ≥ 22 above a hand at ≤ 64 (⟂C2); normal (+1, 0, 0) |
| W-Y1 | R | yank | 16.05 (963) | 16.10 (966) | 16.20 (972) | 16.80 (1008) | release 0.12 | target Torso (+0.45, 0.4, −0.5) |
| W-Y2 | L | yank | 16.05 (963) | 16.10 (966) | 16.20 (972) | 16.80 (1008) | release 0.12 | target Torso (−0.45, 0.4, −0.5) |
| W-Z | R | zip | 19.95 (1197) | 19.9667 (1198) | 19.9667 | 20.30 (1218) | release 0.12 | Nose roof front edge, train (0, 0, 0.84) (the brief's (0, 0, 0.5) plus C7's 0.34 chrome tip), normal up |
| W-N1 | L | pin | 20.1167 (1207) | 20.1667 (1210) | 20.1667 | 20.20 (1212) | release 0.12 | target Torso front (0, 0, −0.5); splat 2.0 to the end |
| W-S1 (R1) | R | stitch | 20.70 (1242) | 20.7833 | 21.1333 | 23.65 (1419) | snap | east wall (18, 76, −268.8) |
| W-S2 (L1) | L | stitch | 20.90 (1254) | 20.9833 | 21.3333 | 22.90 (1374) | snap | west wall (−18, 72, −279.4) |
| W-S3 (R2) | R | stitch | 21.10 (1266) | 21.1833 | 21.5333 | end | hold | (18, 84, −289.8) |
| W-S4 (L2) | L | stitch | 21.30 (1278) | 21.3833 | 21.7333 | end | hold | (−18, 82, −300.1) |
| W-S5 (R3) | R | stitch | 21.50 (1290) | 21.5833 | 21.9333 | end | hold | (18, 61, −310.2) |
| W-S6 (L3) | L | stitch | 21.70 (1302) | 21.7833 | 22.1333 | end | hold | (−18, 57, −320.1) |
| W-S7 (R4) | R | stitch | 21.90 (1314) | 21.9833 | 22.3333 | end | hold | (18, 56, −329.9) |
| W-S8 (L4) | L | stitch | 22.10 (1326) | 22.1833 | 22.5333 | end | hold | (−18, 62, −339.5) |
| W-S9 (L5) | L | stitch | 23.00 (1380) | 23.0833 | 23.4333 | end | hold | (−18, 70, −372.2) |
| W-S10 (R5) | R | stitch | 23.75 (1425) | 23.8333 | 24.1833 | end | hold | (18, 66, −391.0) |
| cocoon | — | cocoon | 25.60 (1536) | — | — | end | hold | target model |

Fire times equal brief §8.1; off-grid brief times round to the nearest frame, as in C5 (stick 14.63 → 878/60, pin 20.12 → 1207/60). W-Z sticks one frame after its fire, before the zip pull starts at 19.97 (⟂C2), so C5's `goo` and `rope` at 20.00 move to 1198/60 (⟂C5). Every other stick and taut equals C5's rows; the stitch bites are stick + 21 frames, C5's placeholder exactly: 1268, 1280, 1292, 1304, 1316, 1328, 1340, 1352, 1406 and 1451 (/60).

### 3.2 Tension and yank curves

| Id | Tension keys (τ, k) | Yanks (τ, power) | Notes |
|---|---|---|---|
| W-A | (4.35, 0) → (4.40, 1, smoothstep) → hold to 4.90 | — | taut before the pendulum's loaded arc (⟂C2) |
| W-P | (10.75, 0.3) … (10.8333, 0.3) → (10.85, 1) | (10.85, 1.3) | the yank lurches the target (⟂C3) |
| W-V | (14.6333, 0) → (14.70, 1, smoothstep) | — | the train carries him away; taut at 14.70 |
| W-Y1/Y2 | (16.10, 0.3) … (16.1833, 0.3) → (16.20, 1) | (16.20, 1.3) | both arms pull back at 16.20 (⟂C2) |
| W-Z | (19.9667, 1) | — | taut on arrival of the glob |
| W-N1 | (20.1667, 0.9) | — | the line fades at 20.20 and the splat stays |
| W-S (each) | (stick, 0.15) … (taut − 0.1333, 0.15) → (taut, 1, smoothstep) → (25.30, 1) → (25.60, 0, smoothstep) | (taut, 0.6) the bite; strain pulses from 22.30 to 24.90 every 0.20 s at 0.45, each strand offset by (index − 1)/60 | the bite jerks his arm (2–4° recoil, ⟂C2) |

**Strain.** From 22.30 to 24.90 every live stitch strand receives `yank(0.45)` every 0.20 s, strand *k* offset by (k − 1) frames so the lines buzz out of phase. The amplitude is 0.22 × 0.45 ≈ 0.10 studs at mid-span, decaying as e^(−7t) between pulses, and lines under full tension are 20 % thinner: the brief's "strands thinning and vibrating" (S14a) with no new mechanism. The pulses stop at 24.90, before the stop at 24.95, so the stillness reads.

### 3.3 The stitch fan, solved from the train profile

**Method.** I integrated the brief §4.4 profile on τ (1/2400 s steps; smoothstep on the eased rows, C7's `out2` on the two ease-out rows): Z0 = 487.51 (C7: 487.508), zNose(24.95) = −398.5. Each strand is anchored **abeam of its wrist at fire** (wall plane |x| = 18) and sticks 5 frames later, the wrist 4 studs past; it bites 21 frames after the stick (0.35 s, mid-range of the brief's 0.3–0.4 s, C5's figure), swung about 50° back, then lengthens as the elastic brake. Anchor z rises in fire order, so the fan never crosses itself.

**Stand point.** The brief §7.4's preferred stand point is assumed: soles on the nose front, back to the windshield, wrists at train (±2.4, about −2.1, −1.2), city y ≈ 55.5 (⟂C2; Phase C measures).

| Strand | Fire | Wrist city z at fire | Anchor (city) | Line at stick | at bite | at the stop | Wraps the cab corner at | Angle back from abeam at the stop |
|---|---|---|---|---|---|---|---|---|
| S1 R1 | 20.70 | −268.8 | (18, 76, −268.8) | 26.1 | 34.4 | 133.4 (snaps 23.65) | 20.921 | 79° |
| S2 L1 | 20.90 | −279.4 | (−18, 72, −279.4) | 23.1 | 31.9 | 122.4 (snaps 22.90) | 21.125 | 79° |
| S3 R2 | 21.10 | −289.8 | (18, 84, −289.8) | 32.8 | 39.3 | 114.6 | 21.329 | 74° |
| S4 L2 | 21.30 | −300.1 | (−18, 82, −300.1) | 31.0 | 37.6 | 104.2 | 21.533 | 73° |
| S5 R3 | 21.50 | −310.2 | (18, 61, −310.2) | 17.1 | 27.0 | 91.0 | 21.737 | 80° |
| S6 L3 | 21.70 | −320.1 | (−18, 57, −320.1) | 16.2 | 26.1 | 81.1 | 21.942 | 79° |
| S7 R4 | 21.90 | −329.9 | (18, 56, −329.9) | 16.1 | 25.5 | 71.5 | 22.146 | 77° |
| S8 L4 | 22.10 | −339.5 | (−18, 62, −339.5) | 17.4 | 24.8 | 62.6 | 22.362 | 74° |
| S9 L5 | 23.00 | −372.2 | (−18, 70, −372.2) | 21.5 | 24.8 | 34.7 | 23.392 | 52° |
| S10 R5 | 23.75 | −391.0 | (18, 66, −391.0) | 18.9 | 19.9 | 20.7 | never | 25° |

Lengths are in studs from the wrist. Heights alternate high and low inside the brief's 55–85 band so strands on one wall never stack; a search over height permutations showed the camera matters far more than the order (§3.7).

**Offline check (R13).** In `hmap.json` every stitch anchor sits on an |x| = 18 face with at least 16 studs of wall above it and open sidewalk in front (no cornice at these z), and no line sample from stick to release enters a building column. Phase C may move an anchor ±4 in y and ±6 in z on the clones, keeping z order, and logs it.

**Load.** The two oldest strands are the longest (122–133 studs at the stop), so they snap first (L1 22.90, R1 23.65, locked). The re-fires stay short (L5 35, R5 21 studs) because the train is nearly stopped.

### 3.4 The cab-corner wrap (why and how)

**The problem.** A rigid R6 wrist reaches about 2.4 studs from the torso centre; the Nose car's half-width is 4.0. From the preferred stand point his wrists are 1.6 studs inside the car's outline and about 2 below the roof, so once an anchor falls about 11.7 studs behind the wrist the straight line enters the cab through its front corner: 0.14 s after the stick, for every strand but R5 (QA-WEB-03 fails).

**The wrap.** Each frame, for each strand, find where the line from wrist W to anchor A crosses the side plane |x| = hw (measured, 4.0 nominal). If that crossing lies behind the measured front outline (z > z_front(y)) and between the body's bottom and the roof, the strand becomes two parts:

1. **The long line.** Its near end becomes the corner point C on the cab's outermost front vertical edge (crossing height clamped to the edge), as `{part = Nose Body, off}`. FX re-points the handle's `from` field; `SpiderWebs316` resolves `from` every step, and the switch happens when the line passes exactly through C, so nothing jumps.
2. **The corner beam.** A 2–3 stud Beam from the wrist to C in the web look (`cornerBeam`, §9). It is not a `SpiderWebs316` line and does not count toward the cap.

Once wrapped, a strand stays wrapped; a snap or kill hides its corner beam on the same frame. It reads as webs leaving his spread hands, biting around the train's front corners and fanning back to the walls, close to how the strands load the train in M2 (R7). With the fallback stand point (wrists about 3.4 above the roof) the test never wraps. Re-pointing `from` is the only internal field used; C7's validator asserts by source hash that `Line:step` still resolves it (⟂C7; open question 2).

### 3.5 Snaps, re-fires and the strain

| τ | Event | Web calls | Body (⟂C2) | Effect |
|---|---|---|---|---|
| 22.30–24.90 | strain | `yank(0.45)` every 0.20 s per strand, phased | TS_STRAIN tremble | — |
| 22.30–23.05 | declared slide 0.4 | — | soles slide | SOLE_SLIDE metal sparks, 24/s |
| 22.90 | L1 snaps | S2 `snap()` | left arm flies back and out (22.90–23.00) | the line whips back to its wall in 0.18 s |
| 23.00 | re-fire L5 | S9 fire | left arm snap | splat at 23.0833, bite at 23.4333 |
| 23.65 | R1 snaps | S1 `snap()` | right arm flies back | whip |
| 23.75 | re-fire R5 | S10 fire | right arm snap | splat 23.8333, bite 24.1833 |
| 24.90 | last strain pulse | — | — | the lines settle before the stop |
| 25.30–25.60 | sag | tension 1 → 0 (smoothstep) | arms drop | each strand sags to 0.033·L (≤ 3.8 studs on S3) |

### 3.6 The pin and the cocoon

- **Pin (20.1167).** The left wrist fires at the lying target's chest (⟂C3: train (0, 0, 16), on its back); it sticks at 20.1667 and fades from 20.20. In `onStick`, FX calls `W.splat(chestPoint, chestNormal, {size = 2.0, life = 28.5 − τ + 1, follow = target Torso})`, with the line's own splat disabled so two decals never z-fight. The splat holds the target until the cocoon. W-Z passes 1.1 studs above the lying target (⟂C3 confirms a lying height of 1.5).
- **Cocoon (25.60).** `W.cocoon{target = tg.model, life = 3.9, color}`: 5 bands (3 on Low) × 6 sides tighten from radius 2.6 to 1.15 with an overshoot and turn slowly. On a body lying on its back the lower arcs dip about 0.4 below the roof, reading as the web gluing him to the car; the 1.15 radius passes through the arms, so C3's cocooned pose keeps them close (⟂C3). It counts as 2 lines.

### 3.7 The final eight-strand image

From 23.75 to the end, eight strands are alive (S3–S10, four per hand; QA-WEB-05), their wall splats marking the anchors. Projected into the S16 start (0, 62, −420), the right spokes span 87–121° and the left 76–92° on screen, his head at y −0.30 (S15: 290–344°). Running 20–115 studs back, the strands converge toward the canyon's vanishing point and read as webs stretched back along the avenue to both walls (the M2 picture) more than as a radial web; no anchor-height permutation (55–85, 60–120, 70–160) separates the closest spokes by more than 3°, only the viewpoint does. Two findings go to C1: the fan reads as spokes only from near his height or the side, and the S16 keys put him under the bottom bar from mid-crane (head at screen y −0.86 at about 27.5, −1.07 at 28.0, against ±0.8), during the 27.40 salute (⟂C1; open question 3).

## 4. Effects per beat B0–B16

### 4.1 Layer library (summary; full values in §9 `LAYERS`)

| Layer | Texture | Space | Job and key settings |
|---|---|---|---|
| flare | VFX_flare | T | contact accent, 0.10 s; placed 0.6–0.8 studs **behind** the contact along the camera ray (ZOffset −0.5), so the contact silhouette reads in front of it |
| ring | VFX_shockwave_ring | T | camera-facing shock ring, 0.34 s; radius, band and opacity on separate curves (VFX-17) |
| ringFlat | VFX_shockwave_ring | T | dust ring lying flat on the roof (`VelocityPerpendicular`, speed 0.01 up), lit |
| sparks | VFX_spark_streak | T | hit sparks along `dir` in a 35° cone, 28–60 studs/s, 0.26 s |
| metal, shed | VFX_spark_streak | T / W | friction sparks (metal, locked) and sparks the train leaves behind (shed, world) |
| arc, arcW, glint | VFX_spark_streak, VFX_spark_dot | T / W | electrical arcing after the slam: cool start, warm end |
| dust, dustFlip, dustFall | VFX_smoke_puff, VFX_smoke_flip4x4 (Grid4x4 OneShot) | T / city | contact dust with a 0.6·v headwind; a Disc/Outward dust front that breaks up (VFX-28); falling beam-end dust |
| ripple | VFX_shockwave_ring | T | the sense ring, transparency ≥ 0.78, not time-scaled |
| wind, windBody, motes | VFX_wind_strip, VFX_spark_dot | W / body / city | train air, his Act I wind, warm motes |
| brakeSmoke | VFX_smoke_puff | W | grey brake smoke, transparency ≥ 0.65 |
| smear, cornerBeam | VFX_trail_soft, STRAND (Beams) | train | smear ribbons (§4.5) and the stitch wrap (§3.4) |

### 4.2 Beat by beat

Row ids are those of §9. "Hold" marks a hit-stop (§4.4).

| Beat (shot) | τ | Rows | What reads, and why |
|---|---|---|---|
| B0 (S00) | 0.00–0.30 | — | Black. Everything is built disabled at `new()`, the FX light at 0; if readiness holds black to 1.00, the streams run behind it. |
| B1 (S01) | 0.30–1.70 | AIR_EDGE_E/W, AIR_HIGH, MOTES_TRAIN, UNDER_N1/N2/M1/M2 | Air 22.5/s and motes 10/s are sub-pixel at 120–170 studs. The undercarriage gives 8/s faint orange flecks under the cars (brief cap). |
| B2 (S02) | 1.70–2.60 | MOTES_PERCH | 8/s in a 30 × 110 × 40 box around the perch and the dive path: depth past the 50° lens. Nothing else, so the perch hold stays clean. |
| B3 (S03) | 2.60–4.20 | AIR_BODY from 2.70, MOTES_PERCH | Streaks read from about 3.0 as his speed passes 25 studs/s. The falling camera makes the motes stream upward. No trail (brief S03). |
| B4 (S04) | 4.20–5.35 | W-A, AIR_BODY to 5.05, LAND_C04, SKID_C04 | 5.10: flat ring 2.6, 8 flipbook puffs and 8 sparks thrown rearward and up at train (−0.4, 0, 37). 5.10–5.25: 50 sparks/s and 30 dust/s along the declared 1.2-stud skid (⟂C2/C3). |
| B5 (S05) | 5.35–8.00 | train air, motes, undercarriage | Nothing else; during DLG_01 his face stays clear (the wind hugs the roof edges, x ±4.8; the high band starts 6 above the roof). |
| B6 (S06) | 8.00–9.25 | RIPPLE 8.0167, T_FIST 9.05–9.1167 | TimeScale follows v/36 (§4.3). One ring from his head; the fist ribbon at the snap back. Grade §6.6; DOF ⟂C1. |
| B7 (S07) | 9.25–12.75 | BLOCK_C10 9.40, BLOCK_C11 9.70, T_HEEL, HEEL_C12 10.40 (hold), W-P, T_UPPER, UPPER_C13 11.25 (hold) | Blocks: flare 0.9 and 6 sparks only, so they stay lesser events. Heel: flare 1.4, ring 3.0, 12 sparks, 4 dust. Uppercut: 14 sparks thrown up, dir (0, 0.9, −0.43). |
| B8 (S08a/b) | 12.75–14.55 | T_HAMMER 12.80–12.95, HAMMER_C14 12.95 (hold), SCRAPE 13.15–13.35, TG_LAND_C15 13.25, AIR_SIDE_E 13.40–14.55, TOE_1 13.6167, TOE_2 14.0833 | The hammer ribbon, this chapter's addition (dropped on Low), makes the downward strike read; the stack's sparks fly down and east like the blow. Scrape: 40 sparks/s at the east roof edge. Side wind: 20/s. Toe sparks: 6 per brush (⟂C2: toes within 0.3 of the skirt). |
| B9 (S09) | 14.55–15.95 | W-V, STOMP_C19 14.75, WALL_1/2 14.80/14.90, T_SOMER, LAND_1560 15.60 | The stomp on empty metal gets 10 sparks and 3 puffs, but no flare and no ring: a miss has its own smaller presentation (VFX-07). |
| B10 (S10a/b) | 15.95–17.55 | W-Y1/Y2, STEP_1/2, SPRING, T_KICKLEG, T_KICKARM, KICK_C25 17.00 (hold), LIGHT_HIT, FLASH, SPLAND_C26 17.30, SLAM_C27 + SKID_C27 17.50 | The finisher: flare 1.3 behind the chest, ring 3.2, **23 sparks** toward the nose, 9 dust puffs away from the lens, the light (§6.4) and the flash (§6.5). The slam: 18 sparks, 8 puffs and ring 3.0 at train (0, 0, 19), then the 3-stud skid. |
| B11 (S11a/b) | 17.55–19.10 | CAB_1 17.60, CAB_2 17.6667, CAB_TRICKLE, LIGHT_CAB | Arcing bursts at the cab seams beside the lying target, then a world-shed 20/s trickle. Train air rises with v (22.5 → 45/s, brief "double"). Every T carrier rides the 17.60 lurch with the cars. S11b adds nothing: the beam end and the haze carry it. |
| B12 (S12a/b) | 19.10–20.65 | CAB_TRICKLE, W-Z, W-N1, NOSE_LAND_C29 20.30 | In S12a the shed sparks trail behind the passing train. The pin splat stays on the target's chest. Landing: ring 2.0 and 5 puffs at the front edge. |
| B13 (S13) | 20.65–22.25 | S1–S8, BRAKE_E/W/F, LIGHT_BRAKE from 21.80 | Each stick adds the system's splat burst and our long-life splat; each wrap starts its corner beam. Brakes ramp 0 → 60/s by 22.40. |
| B14 (S14a/b/c) | 22.25–25.25 | strain, SOLE_SLIDE, S2 snap 22.90, S9 23.00, S1 snap 23.65, S10 23.75, BRAKE_SMOKE, MOTES_END from 24.10, BEAM_END and SETTLE at 24.95 | Brakes hold to 24.30 and stop at 24.80, so the last spark dies by 25.10 (brief). Train air is at rate 0 once v < 18 and ends at 24.95. Beam-end dust falls through 26.5. |
| B15 (S15) | 25.25–26.55 | sag 25.30–25.60, cocoon 25.60, MOTES_END | The brake smoke has cleared by 26.4. Nothing loud (brief S15). |
| B16 (S16) | 26.55–28.50 | MOTES_END | The final image: eight strands, their splats, the cocoon. No burst; the grade warms. FX:Destroy hard-stops everything under black at 28.30. |

### 4.3 The slow-motion treatment (S06)

- **The world slows, the perception does not.** The `timeScale` keys {(7.95, 1), (8.05, 0.1, smooth), (8.95, 0.1), (9.05, 1, smooth)} equal v(τ)/V_C, so particles slow exactly as much as the train; streaks drift past at about 4 studs/s and the motes hang, then resume (brief S06, M4).
- **The ripple is exempt** (timeScaled = false): it expands in real time over 0.55 s (0.6 → 7.5 studs, transparency never below 0.78) from his head at 8.0167, camera-facing, clear of the target's arm.
- **The fist ribbon at 9.05** starts at the snap back; it is a Beam and is not time-scaled.
- **Verification.** Whether `TimeScale` also slows emission is open question 8 (QA-VFX-03).

### 4.4 The hold treatment

At each hold (10.40, 11.25 and 12.95: 2 frames; 17.00: 3 frames), τ stops.

Every T carrier freezes with the train; every time-scaled emitter (bursts and streams) drops to TimeScale 0.05, holding the stack's first frame; the ribbons freeze (they sample τ) and the hit light holds its peak. The shake (C1) and the flash run on real t; web springs drift on `W.clock` for those 2–3 frames, negligibly. After the hold τ catches up at ≤ 1.09× and particles trail it by ≤ 0.05 s. Brief §8.2 names only the bursts; freezing the streams too makes the world hold as a whole ([Diagnose twitching before adding hit stops](../../../../03%20VFX/R6%20Production/Direction%20and%20VFX/Diagnose%20twitching%20before%20adding%20hit%20stops.md): a hit-stop needs an explicit contract of what holds).

### 4.5 Smear ribbons (the Trail replacement)

For each `trail` row, during [t0, t1]:

- **History.** Sample the limb's far-end witness (part offset (0, −1, 0); the heel (0, −1, 0.3)) in **train space** at ages a = 0, 0.03, 0.06 and 0.09 s from the composer at τ − a (⟂C7: `C.Witness(actor, part, off, τ)`, pure, so scrubbable). Clamp each age to τ − t0, so the ribbon grows from nothing and never bridges to a pre-window pose ([Clearing trail history at discontinuous movement](../../../../03%20VFX/Development%20Studies/VFX%20production/Clearing%20trail%20history%20at%20discontinuous%20movement.md)).
- **Drawing.** Map the four points through the **current** TrainFrame(τ) onto four attachments (X axis along the Catmull–Rom tangent, CurveSize = |tangent|/3, as `SpiderWebs316` does) and draw three `VFX_trail_soft` Beams (§9 `smear`): widths 0.55 → 0.06 × the actor's scale, transparency 0.35 → 1, warm white at the head to the suit accent at the tail. Fade out over 0.05 s at t1; disabled outside the window.
- **Cost and tiers.** Three extra one-limb composer samples per limb, only inside 1.4 s of windows; on Low, two beams.

Each window (T_FIST, T_HEEL, T_UPPER, T_HAMMER, T_SOMER, T_KICKLEG, T_KICKARM) starts at its sweep and ends at or after its contact, never during the anticipation (VFX-14).

## 5. Train and environment effects

### 5.1 Wind streaks by train-relative speed

Three world-shed volumes ride the train (the roof edges at x ±4.8, y 0–3.2, z 11–57, and a band 6–9 above the roof), plus the east car side in S08b. Particles leave rearward at (0.25–0.45)·v(τ) in **world** space, so they rush past a riding camera at (1.25–1.45)·v and drift slowly in world cameras: air at rest. The rate is 18·clamp((v − 18)/36, 0, 1) per edge and half that for the band: 22.5/s at 36, 45/s at 54 (the brief's cap). With v from `C.Train(τ)` and engine-timed `Rate`, v319 defect 2 (speed from per-frame displacement: half speed at 60 Hz, no streaks at 144 Hz; teardown §2.4) cannot recur.

### 5.2 Undercarriage sparks

Four world-shed points at the skirt's lower edge (`skirtY`), alternating sides at the bogies (Nose z 4.79 and 18.14, Mid 27.87 and 41.31), throw sparks down, out and back at 10–24 studs/s. The rate is 2·(v/36)² per point, capped at 4: 8/s in cruise (brief S01) and 16/s in the runaway. A riding camera sees them peel away under the cars; a world camera sees them fall behind the train.

### 5.3 Cab sparks after the slam

Bursts at 17.60 and 17.6667 come from the roof's side seams beside the lying target (7 or 5 arcing streaks and a glint per side; the cool-to-warm colour sets arcing apart from friction). The world-shed trickle then runs at 20/s to 19.90 and fades by 20.20 with the cab glow, since S12a asks for "sparks trailing from the cab" after S11a's "until 19.1" (conflict 3).

### 5.4 Brake sparks, smoke and glow (the stop)

| Layer | Points (train) | Rate envelope | Notes |
|---|---|---|---|
| BRAKE_E, BRAKE_W | (±3.4, skirtY, 3.0) | 0 → 24/s each (21.80–22.40), held to 24.30, → 0 at 24.80 | world-shed, cone (±0.3, −0.55, 0.78): a shower peeling back under the nose |
| BRAKE_F | (0, skirtY, 0.6) | 0 → 12/s, the same envelope | cone forward and down (0, −0.7, −0.7): the front edge throwing sparks ahead, read in S14c |
| BRAKE_SMOKE | (0, skirtY, 4.0) | 0 → 6/s (22.25–22.60), held to 24.30, → 0 at 24.80 | grey, low, drifting back and slightly up, mostly hidden by the nose; dropped on Low |
| LIGHT_BRAKE | (0, skirtY, 2.0) | §6.4 | warm uplight on the nose front and his legs |

The total is ≤ 60/s (brief S14a). Sparks fall under gravity (−50), so none rises across his silhouette (brief §11: effects never cover the train-stop silhouette).

### 5.5 Beam-end dust and the settle

At 24.95 six `dustFall` puffs leave the beam's stub top edge (city (0, 48, −400)), fall at −4 studs/s² for 1.2–1.6 s and drift below his figure in S14c and S15; SETTLE adds 3 puffs from the nose skirt.

### 5.6 Canyon atmosphere and motes; no bokeh

The air is the stage's Atmosphere (brief §4.5: Density 0.30, Offset 0.12, Haze 1.4, Glare 0.3). The only free-floating particles are the warm motes (MOTES_TRAIN, MOTES_PERCH, MOTES_END), under 30 alive. The 319 city-light bokeh, a blue-hour lit-window device, is **not** recreated.

### 5.7 Body wind in Act I

AIR_BODY rides his root along his analytic velocity (C7 `C.Velocity`, never a frame difference), emitting opposite his motion at (0.6–1.0)·s, 40·clamp((s − 25)/45) per second, from 2.70 to 5.05. After the landing the train air takes over.

## 6. Lighting and grade

### 6.1 Stage values

The brief §4.5 values apply through `SpiderStage323` (C7 §4): ClockTime 17.6, latitude 41, Brightness 2.0, the golden-hour ambients and shifts, the §5.6 Atmosphere, the default sky, Bloom (0.3, 22, 1.25) and the base grade (+0.08, +0.08, Tint (255,244,232)). Two values the brief omits: **ExposureCompensation = 0** (saved and restored; 319 used 0.2, and the map's value must not leak in) and CinemaPost132's own sun rays at 0.05, accepted and never raised. The `light` keys (C7 §2.4) are empty by default.

### 6.2 Light per shot

The sun is low toward −z, down the avenue (the v255 and 319 notes).

| Shots | Camera looks | Light on the subject | Watch for |
|---|---|---|---|
| S01 | north at the oncoming train | front-lit nose and target, sun behind the lens | the target reads by the cool rim and silhouette |
| S02–S04 | east, south-east, down | side and back light on him | the warm key keeps his front from going flat |
| S05–S10 | west (east-side law) | sun from screen right, travel left to right; his front lit, the target backlit | separation by the warm key and cool rim (brief §3.5) |
| S11b | south along the beam | **into the sun** | the sun disc and glare in frame (G1 check; open question 6) |
| S12a | west | side | — |
| S13–S14a | north, back at him | front-lit him and strands | the strands read cream against the facades |
| S14b | south-west, toward the nose | backlit strands | the strands read darker against the sky |
| S14c–S16 | north | front-lit | the final warmth |

### 6.3 Actor lights

Spider-Man's warm key (255,196,160), 0.7, range 7, at Torso (0, 1.2, −3), and the target's cool rim (120,150,255), 1.0, range 7, at Torso (0, 1.8, 2.6), as brief §4.5 and C7 §5.2, stay on all cut, unflickering. From 17.50, with the target on its back, the original rim offset would sit inside the roof, so the rim moves to Torso (0, 0.6, −2.4), a cool top-light 2.4 studs above the chest (conflict 6).

### 6.4 The FX light (one PointLight, three uses)

One PointLight, `Shadows = false`, moved only at brightness 0: the third light, dropped on Low and with ReducedFlashes.

| Use | τ window | Place | Colour, range | Brightness curve (pure function of τ) |
|---|---|---|---|---|
| HIT | 17.00–17.30 | the C-25 contact | (255,170,110), 18 | 2.0 for 17.00 ≤ τ < 17.0333, then 2.0·(1 − u)², u = (τ − 17.0333)/0.2667, so 0 at 17.30. τ is frozen 17.00–17.05 real, so the peak shows for about 5 rendered frames at 60 Hz. |
| CAB | 17.60–20.20 | train (0, 0.4, 15.0), above the cab seam | (255,150,90), 10 | env(τ)·(0.75 + 0.15·n(τ)), n = 0.6·sin(2π·2.3τ + 1.1) + 0.4·sin(2π·3.7τ + 2.3); env 0 → 1 (17.60–17.70), 1 to 19.90, → 0 by 20.20 |
| BRAKE | 21.80–25.10 | train (0, skirtY, 2.0), under the nose | (255,150,80), 12 | env(τ)·(0.95 + 0.12·n₂(τ)), n₂ with 2.9 and 4.1 Hz; env 0 → 1 (21.80–22.40), 1 to 24.30, 0.4 at 24.80, → 0 by 25.10 |

All three curves are analytic in τ, which removes v319 defect 1 (a per-call decrement whose "0.3 s" fade lasted 0.15 s at 60 Hz and 0.06 s at 144 Hz; teardown §2.4). The flickers stay at 0.6–0.9 and 0.83–1.07 below 4.1 Hz, a local glow and not a strobe ([Design accessible impact and record quality evidence](../../../../03%20VFX/Non-mesh%20Production/Expansion%2002/Engine%20and%20Lifecycle/07%20Design%20accessible%20impact%20and%20record%20quality%20evidence.md)); range ≤ 18 is inside LIGHT-05.

### 6.5 The warm flash (17.00 only)

| Path | Frames (real t) | What shows |
|---|---|---|
| **Default** (17.000 ≤ t < 17.0333) | frame 1020 / frame 1021 | the warm frame (255,170,110) at transparency 0.78 / 0.84; ColorCorrection Brightness +0.04 / +0.02 and Tint (255,228,200), then back to the shot grade |
| **ReducedFlashes**, or `HitFlash == false` | starting at 17.000 | no frame. The vignette pulses to ImageColor3 (60,20,20) at alpha 0.8, decaying to the shot's vignette as e^(−(t − 17.00)/0.08) |

The window is two 60 fps frames of real time, latched so the first rendered frame with t ≥ 17.000 always shows it (30 Hz clients see one frame, 144 Hz about five). It is the cut's only screen flash, the "brief bright release" the owner likes ([Owner preferences](../../../../99%20Vault%20Administration/Rules/Owner%20preferences.md), 2026-10-14), inside LIGHT-01 and never white; the medium hits get none (VFX-41).

### 6.6 The grade per shot (τ keys; steps at cuts, ramps inside shots)

| Shot | From | Sat | Con | Tint | Vignette | Intent |
|---|---|---|---|---|---|---|
| S01 | 0.30 | +0.06 | +0.10 | 255,242,228 | 0.28 | long-lens haze: a little contrast to lift the train |
| S02 | 1.70 | +0.08 | +0.08 | 255,244,232 | 0.32 | the perch, framed |
| S03 | 2.60 | +0.10 | +0.08 | base | 0.28 | — |
| S04 | 4.20 | +0.10 | +0.10 | base | 0.28 | — |
| S05 | 5.35 | +0.08 | +0.08 | base | 0.28 | — |
| S06 | ramp 7.95 → 9.00 | −0.17 (base −0.25) | +0.12 | 246,246,255 | 0.45 | the sense (brief S06); released by 9.15 |
| S07 | 9.25 | +0.10 | +0.10 | base | 0.28 | — |
| S08a | 12.75 | +0.10 | +0.12 | base | 0.30 | — |
| S08b | 13.40 | +0.06 | +0.12 | 250,240,232 | 0.34 | peril |
| S09 | 14.55 | +0.10 | +0.10 | base | 0.28 | — |
| S10a | 15.95 | +0.12 | +0.10 | 255,242,230 | 0.28 | build |
| S10b | 16.80 | +0.13 | +0.12 | 255,240,226 | 0.28 | the strike |
| S11a | 17.55 | +0.10 | +0.12 | 255,238,224 | 0.30 | — |
| S11b | 18.25 | +0.08 | +0.10 | 255,240,228 | 0.30 | — |
| S12a–S13 | 19.10 | +0.10 | +0.10 | 255,242,230 | 0.28 | — |
| S14a | 22.25 | +0.08 | +0.14 | 255,238,224 | 0.36 | strain |
| S14b | 23.05 | +0.10 | +0.12 | 255,240,226 | 0.30 | — |
| S14c | 24.10; ramp 24.83 → 25.25 | +0.10 → +0.06 | +0.12 → +0.08 | 255,240,226 | 0.30 → 0.26 | the hush; the grade breathes out with the silence |
| S15 | 25.25 | +0.06 | +0.08 | 255,244,234 | 0.26 | — |
| S16 | 26.55; ramp to 27.40 | +0.06 → +0.14 | +0.08 → +0.10 | 255,240,226 | 0.24 | the payoff: saturation peaks in the final image (LIGHT-07) |

Steps at cuts are a key one frame before the cut and one at it (C7 needs strictly increasing keys). ColorCorrection Brightness is 0 except in the flash. The letterbox stays at 10 % (319's wider freeze bars are dropped; C1 composes inside the fixed 80 %).

### 6.7 Bloom, DOF and sun rays

Bloom is fixed (0.3, 22, 1.25), sun rays 0.05. C1 owns every focus key (S06's head focus and its pull to the fist at 8.9, any close-up); the limits: FarIntensity ≤ 0.3 (0 when no key applies), NearIntensity 0 (near blur would smear motes and contacts), InFocusRadius ≥ 1.2, pulls ≥ 0.3 s, and no contact witness blurred on its contact frame.

### 6.8 Quality tiers and settings

| Setting | Particles | FX light | Flash | Webs | Ribbons | Dropped layers |
|---|---|---|---|---|---|---|
| Full | as specified | on | warm frame | 4 beams × 10 segments | 3 beams | — |
| Low (`SavedQualityLevel` 1–3 or `EffectsQuality == "Low"`) | counts and rates × 0.5, rounded up, minimum 1 for flare, ring and the first spark family | off | warm frame | `W.lowFn`: 2 × 6 | 2 beams | AIR_HIGH, BRAKE_SMOKE, WALL_1/2, SETTLE, T_HAMMER; motes × 0.33 |
| ReducedFlashes | × 0.5 (as Low) | off | vignette pulse | as Low (`W.lowFn` reads it) | 2 beams | as Low; also flare transparency +0.2 and ring +0.15 |
| `HitFlash == false` | full | on | vignette pulse | full | 3 | — |
| `CameraShake == false` | — | — | — | — | — | shake off (C1); effects unchanged |

The lower tiers keep every contact's source, direction, timing and hit or miss distinction. The flare, the first sparks and the ring stay (only the light goes); ornament goes first ([Quality tiers that preserve phase and threat meaning](../../../../03%20VFX/Development%20Studies/VFX%20production/Quality%20tiers%20that%20preserve%20phase%20and%20threat%20meaning.md); [Measure non-mesh cost without erasing the attack](../../../../03%20VFX/Non-mesh%20Production/Engine%20and%20Lifecycle/06%20Measure%20non-mesh%20cost%20without%20erasing%20the%20attack.md)).

## 7. Readability audit

**Method.** Frame height at the contact is H = 2·d·tan(FOV/2), with d (camera to contact) and FOV from the brief's camera keys (⟂C1); the visible band is 0.8·H. "Peak" is an element's largest size while more opaque than 0.5. With `fit = true`, FX recomputes H from the live camera at the burst and scales the row down if needed (flare ≤ 0.45·H, opaque ring ≤ 0.55·H, dust ≤ 0.35·H), so a C1 change can only shrink effects (VFX-21: under 60 % of frame height).

| Contact | Shot | d | FOV | H | Peak elements (share of H) | What stays readable at the contact frame |
|---|---|---|---|---|---|---|
| C-04 land 5.10 | S04 | 7.4 | ~64° | 9.3 | flat ring 2.6 (28 %, edge-on), dust 1.8 (19 %) | palm and soles; the dust is low and blown rearward |
| C-10 jab 9.40 | S07 | 11.5 | 30° | 6.2 | flare 0.9 (15 %) behind the guard | the fist on the forearm |
| C-11 cross 9.70 | S07 | 11.5 | 30° | 6.2 | the same | the same |
| C-12 heel 10.40 | S07 | 11.5 | 30° | 6.2 | flare 1.4 (23 %); ring opaque ≤ 1.45 (24 %); dust 1.6 (26 %) | heel on the guard; the ring passes 0.6·H only above 0.7 transparency |
| C-13 uppercut 11.25 | S07 | 12.1 | ~33° | 7.2 | flare 1.5 (21 %); ring opaque ≤ 1.6 (23 %); dust 1.8 (25 %) | both fists under the chin; sparks go up, away from the target's face |
| C-14 hammer 12.95 | S08a | 12.7 | 42° | 9.8 | flare 1.8 (18 %); ring opaque ≤ 2.0 (21 %); dust 2.0 (21 %) | the fists on his back; the sparks fly down and east, the same way as his fall |
| C-19 stomp 14.75 | S09 | 12 | 55° | 12.5 | sparks; dust 1.2 (10 %) | the empty-metal miss: no flare, no ring |
| **C-25 kick 17.00** | S10b | 4.2 | 38.7° (punched) | 2.9 | flare 1.3 (44 %, its core occluded by the soles); ring 0.45 during the hold, opaque ≤ 1.55 (53 %); dust 1.2 (41 %), biased away from the lens | both soles on the chest; the dust drifts west and rearward out of the frame as the camera pulls back from 17.05 |
| C-27 slam 17.50 | S10b | ~12 | 44° | 9.7 | dust 2.2 (23 %), flat ring 3.0 (31 %, edge-on) | the target's back on the roof |
| C-29 nose 20.30 | S12b | 10.5 | 45° | 8.7 | dust 1.6 (18 %), ring 2.0 (23 %) | feet on the front edge |
| beam end 24.95 | S14c | 4.5 | 44° | 3.6 | dust 1.6 (44 %) falling below him | his silhouette above the dust |

**Faces and silhouettes.** Nothing is emitted within 2 studs of either head during DLG_01, DLG_02, DLG_04 or DLG_05 (the wind keeps to the roof edges; stacks sit at the guard and chest; sparks fly away from heads). In S13–S14c the brake sparks start below the skirt and fall, the smoke stays low behind the nose and the corner beams follow his arms, so the train-stop silhouette stays clear (brief §11). Every contact reads with effects off (ANIM-27, VFX-38), and the flare-behind rule makes the contact silhouette, not the glow, the first read.

**Two probes for C8.**
1. Web root-to-wrist distance on rendered frames ≤ 0.15 studs (§2.5).
2. At each `fit` burst, the flare's projected diameter ≤ 0.45·H and its centre lies on the far side of the contact witness from the camera.

## 8. Performance

Steady-state live particles are about Σ rate × life plus burst counts, with the half-life of each burst family counted at peak (the C8 method, as in C7 §10).

| Window | Live particles (est.) | Web lines | Beams (webs + corner + ribbons) | Lights | Notes |
|---|---|---|---|---|---|
| B1–B2 | ≈ 30 | 0 | 0 | 2 | air 6, motes 16, sparks 2, perch motes 6 |
| B3–B4 | ≈ 70 | 1 | 4 | 2 | body wind 8, landing 25 |
| B6 | ≈ 25 (+1 ripple) | 0 | 3 (fist ribbon) | 2 | the count is unchanged by TimeScale |
| B7 | ≈ 55 | 1 | 4 + 6 | 2 | two medium stacks never overlap |
| B8 | ≈ 70 | 0 | 6 | 2 | hammer stack, scrape, side wind, toe sparks |
| B9 | ≈ 60 | 1 | 4 + 6 | 2 | — |
| **B10–B11 (17.50–17.70)** | **≈ 105** | 0 | 6 | 3 | **the heaviest**: C-25 dust residue 9, slam 27, skid 14, cab bursts 26, air 12, motes 16, sparks 3 |
| B13 | ≈ 50 | 8 | 32 + 7 | 3 | stitch splat bursts never more than 2 overlapping |
| B14 | ≈ 60 | 9 | 36 + 8 | 3 | brake sparks ≈ 16 alive at 60/s, smoke 8, slide 6 |
| B15–B16 | ≈ 15 | 10 (8 + cocoon) | 32 + 30 (cocoon) + 8 | 2 | — |

The heaviest moment (about 105 particles) is under a fifth of the brief's 600; lights peak at 3 with brightness ≤ 2; FX parts are about 30 carriers plus at most 10 long-life splats. Frame-rate independence (QA-VFX-03): bursts count per τ crossing, streams use engine-timed Rate with analytic inputs, lights and ribbons are pure functions of τ, and TimeScale is keyed; the harness compares 30, 60 and 144 Hz within 10 % (C7 §6.3). FX's sub-budget is ≤ 0.15 ms average inside C7's `SpiderDirector323` MicroProfiler label, reported "unprofiled" until captured (CLEANUP-15).

## 9. The complete `webs` and `fx` data (C7 schema)

The data follows C7 §2.8 and §2.9, plus the C4-owned top-level keys `timeScale`, `grade` and `light` (C7 §2.4); fields marked (ext) are proposals to C7. The block parses (`stylua`), and a self-check (R12) confirmed that:

- the ordering is fire < stick ≤ taut < release;
- every time is on the 1/60 grid;
- live lines peak at 10 and eight strands are alive from 23.75;
- every preset and layer reference resolves;
- every texture key is in `VFXTextures181` or is `W.STRAND`.

`LAYERS` and `PRESETS` are the values C7 places in `SpiderFX323U.PRESETS`.

```lua
-- ===== SpiderData323 child "webs" (C4). tau seconds on the 60 fps grid; a four-decimal time such as 14.6333 means frame n/60 (878/60).
-- Schema: C7 section 2.8. Extensions marked (ext) are proposals to C7: splatLife, wrap, strain, sag.
local webs={
  {id="A",hand="L",kind="swing",fire=4.25,stick=4.35,taut=4.40,release=4.90,mode="snap",
    to={space="city",pos={25.0,185,312},normal={-1,0,0}},width=0.30,slack=0.45,splat=2.2,
    tension={{4.35,0},{4.40,1,"smooth3"}}},
  {id="P",hand="R",kind="pull",fire=10.70,stick=10.75,taut=10.85,release=11.00,mode="release",fadeT=0.12,
    to={actor="target",witness="chest"},width=0.28,slack=0.35,splat=1.1,
    tension={{10.75,0.3},{10.8333,0.3},{10.85,1}},yanks={{10.85,1.3}}},
  {id="V",hand="R",kind="vault",fire=14.55,stick=14.6333,taut=14.70,release=15.20,mode="snap",
    to={space="city",pos={-17.9,86,59.1},normal={1,0,0}},width=0.30,slack=0.45,splat=1.6,
    tension={{14.6333,0},{14.70,1,"smooth3"}}},
  {id="Y1",hand="R",kind="yank",fire=16.05,stick=16.10,taut=16.20,release=16.80,mode="release",fadeT=0.12,
    to={actor="target",part="Torso",off={0.45,0.4,-0.5}},width=0.28,slack=0.35,splat=1.1,
    tension={{16.10,0.3},{16.1833,0.3},{16.20,1}},yanks={{16.20,1.3}}},
  {id="Y2",hand="L",kind="yank",fire=16.05,stick=16.10,taut=16.20,release=16.80,mode="release",fadeT=0.12,
    to={actor="target",part="Torso",off={-0.45,0.4,-0.5}},width=0.28,slack=0.35,splat=1.1,
    tension={{16.10,0.3},{16.1833,0.3},{16.20,1}},yanks={{16.20,1.3}}},
  {id="Z",hand="R",kind="zip",fire=19.95,stick=19.9667,taut=19.9667,release=20.30,mode="release",fadeT=0.12,
    to={space="train",pos={0,0,0.84},normal={0,1,0},follow="Nose.Body"},width=0.30,slack=0.20,splat=1.3,
    tension={{19.9667,1}}},
  {id="N1",hand="L",kind="pin",fire=20.1167,stick=20.1667,taut=20.1667,release=20.20,mode="release",fadeT=0.12,
    to={actor="target",part="Torso",off={0,0,-0.5}},width=0.30,slack=0.10,splat=2.0,splatLife="end",
    tension={{20.1667,0.9}}},
  -- the stitch: anchor abeam of the wrist at fire; stick +5 frames; bite (taut) +21 frames after stick; wrap at the cab corner
  {id="S1",hand="R",kind="stitch",fire=20.70,stick=20.7833,taut=21.1333,release=23.65,mode="snap",
    to={space="city",pos={18,76,-268.8},normal={-1,0,0}}},
  {id="S2",hand="L",kind="stitch",fire=20.90,stick=20.9833,taut=21.3333,release=22.90,mode="snap",
    to={space="city",pos={-18,72,-279.4},normal={1,0,0}}},
  {id="S3",hand="R",kind="stitch",fire=21.10,stick=21.1833,taut=21.5333,release=28.50,mode="hold",
    to={space="city",pos={18,84,-289.8},normal={-1,0,0}}},
  {id="S4",hand="L",kind="stitch",fire=21.30,stick=21.3833,taut=21.7333,release=28.50,mode="hold",
    to={space="city",pos={-18,82,-300.1},normal={1,0,0}}},
  {id="S5",hand="R",kind="stitch",fire=21.50,stick=21.5833,taut=21.9333,release=28.50,mode="hold",
    to={space="city",pos={18,61,-310.2},normal={-1,0,0}}},
  {id="S6",hand="L",kind="stitch",fire=21.70,stick=21.7833,taut=22.1333,release=28.50,mode="hold",
    to={space="city",pos={-18,57,-320.1},normal={1,0,0}}},
  {id="S7",hand="R",kind="stitch",fire=21.90,stick=21.9833,taut=22.3333,release=28.50,mode="hold",
    to={space="city",pos={18,56,-329.9},normal={-1,0,0}}},
  {id="S8",hand="L",kind="stitch",fire=22.10,stick=22.1833,taut=22.5333,release=28.50,mode="hold",
    to={space="city",pos={-18,62,-339.5},normal={1,0,0}}},
  {id="S9",hand="L",kind="stitch",fire=23.00,stick=23.0833,taut=23.4333,release=28.50,mode="hold",
    to={space="city",pos={-18,70,-372.2},normal={1,0,0}}},
  {id="S10",hand="R",kind="stitch",fire=23.75,stick=23.8333,taut=24.1833,release=28.50,mode="hold",
    to={space="city",pos={18,66,-391.0},normal={-1,0,0}}},
  -- shared by every kind="stitch" row (ext)
  stitch={width=0.34,slack=0.30,splat=1.8,splatLife="end",tensionStick=0.15,biteLead=0.1333,biteYank=0.6,
    strain={from=22.30,to=24.90,period=0.20,power=0.45,phaseStep=1/60},sag={from=25.30,to=25.60,ease="smooth3"},
    wrap={car="Nose",hull="measured",beam="cornerBeam"}},
  {id="cocoon",kind="cocoon",at=25.60,actor="target",life="end"},
}

-- ===== FX.PRESETS values (C4): LAYERS are single emitter/beam/light templates; PRESETS name the layer sets a row uses.
-- SpiderFX323U converts them to Roblox types once at new().
-- tex = VFXTextures181 key; seq = {{time,value}}; col = {{time,r,g,b}}; space T = train-locked carrier (LockedToPart),
-- W = world emission from a carrier, B = body. Sizes in studs at scale 1 (rows override with size = {...}).
local LAYERS={
  flare={tex="VFX_flare",space="T",life={0.08,0.10},speed={0,0},rot={0,360},orient="FacingCamera",
    size={{0,0.55},{0.3,1},{1,0.7}},col={{0,255,178,110}},transp={{0,0.15},{1,1}},emission=0.6,influence=0,zoffset=-0.5},
  ring={tex="VFX_shockwave_ring",space="T",life={0.30,0.34},speed={0,0},orient="FacingCamera",
    size={{0,0.14},{1,1}},col={{0,255,236,200}},transp={{0,0.25},{0.4,0.7},{1,1}},emission=0.4,influence=0},
  ringFlat={tex="VFX_shockwave_ring",space="T",life={0.34,0.40},speed={0.01,0.01},face="Top",orient="VelocityPerpendicular",
    size={{0,0.2},{1,1}},col={{0,205,192,176}},transp={{0,0.45},{1,1}},emission=0,influence=1},
  sparks={tex="VFX_spark_streak",space="T",life={0.14,0.26},speed={28,60},spread={35,35},drag=6,orient="VelocityParallel",
    size={{0,0.4},{1,0.08}},squash=-2,col={{0,255,240,200},{1,255,214,72}},transp={{0,0},{1,1}},emission=0.6,influence=0,accel={0,-30,0}},
  metal={tex="VFX_spark_streak",space="T",life={0.18,0.30},speed={14,30},spread={25,25},drag=3,orient="VelocityParallel",
    size={{0,0.3},{1,0.06}},squash=-1.5,col={{0,255,236,180},{0.5,255,170,80},{1,220,90,40}},transp={{0,0},{0.7,0.3},{1,1}},
    emission=0.55,influence=0,accel={0,-55,0}},
  arc={tex="VFX_spark_streak",space="T",life={0.12,0.22},speed={18,34},spread={50,50},drag=4,orient="VelocityParallel",
    size={{0,0.26},{1,0.05}},squash=-1.5,col={{0,214,228,255},{0.6,255,200,140},{1,255,150,80}},transp={{0,0.05},{1,1}},
    emission=0.5,influence=0,accel={0,-45,0}},
  glint={tex="VFX_spark_dot",space="T",life={0.06,0.10},speed={0,0},orient="FacingCamera",size={{0,0.6},{1,1.1}},
    col={{0,226,236,255},{1,255,196,150}},transp={{0,0.3},{1,1}},emission=0.5,influence=0},
  dust={tex="VFX_smoke_puff",space="T",life={0.45,0.80},speed={4,9},spread={60,60},drag=5,rot={0,360},rotSpeed={-40,40},
    size={{0,0.5},{1,1}},col={{0,186,176,164}},transp={{0,0.4},{0.6,0.65},{1,1}},emission=0,influence=1,accel={0,1,0},headwind=0.6},
  dustFlip={tex="VFX_smoke_flip4x4",flipbook={"Grid4x4","OneShot"},space="T",life={0.55,0.85},speed={5,9},
    shape={"Disc","Outward","Surface"},drag=4,rot={0,360},size={{0,0.35},{1,1}},col={{0,190,180,168}},transp={{0,0.35},{1,1}},
    emission=0,influence=1,accel={0,0.8,0},headwind=0.6},
  ripple={tex="VFX_shockwave_ring",space="T",life={0.55,0.55},speed={0,0},orient="FacingCamera",size={{0,0.6},{1,7.5}},
    col={{0,255,240,220}},transp={{0,0.78},{0.4,0.82},{1,1}},emission=0.3,influence=0,timeScaled=false},
  wind={tex="VFX_wind_strip",space="W",life={0.22,0.34},speedOfV={0.25,0.45},spread={4,4},face="Back",orient="VelocityParallel",
    shape={"Box","Outward","Volume"},size={{0,1.2},{1,0.6}},squash=-3,col={{0,244,236,224}},transp={{0,1},{0.2,0.55},{0.8,0.6},{1,1}},
    emission=0.25,influence=0.4},
  windBody={tex="VFX_wind_strip",space="W",life={0.16,0.26},speedOfV={0.6,1},spread={24,24},face="Back",orient="VelocityParallel",
    size={{0,1.4},{1,0.7}},squash=-3,col={{0,244,236,228}},transp={{0,1},{0.2,0.5},{1,1}},emission=0.3,influence=0.3},
  motes={tex="VFX_spark_dot",space="W",life={1.2,2.0},speed={0.2,0.8},spread={180,180},orient="FacingCamera",
    shape={"Box","Outward","Volume"},size={{0,0},{0.2,0.18},{0.8,0.18},{1,0}},col={{0,255,214,170}},
    transp={{0,1},{0.3,0.45},{0.7,0.5},{1,1}},emission=0.35,influence=0.2},
  shed={tex="VFX_spark_streak",space="W",life={0.18,0.34},speed={10,24},spread={20,20},drag=1.5,orient="VelocityParallel",
    size={{0,0.3},{1,0.06}},squash=-1.5,col={{0,255,232,170},{0.5,255,160,70},{1,210,80,36}},transp={{0,0},{0.7,0.35},{1,1}},
    emission=0.55,influence=0,accel={0,-50,0}},
  arcW={tex="VFX_spark_streak",space="W",life={0.16,0.28},speed={10,22},spread={40,40},drag=2,orient="VelocityParallel",
    size={{0,0.26},{1,0.05}},squash=-1.5,col={{0,214,228,255},{0.6,255,200,140},{1,255,150,80}},transp={{0,0.05},{1,1}},
    emission=0.5,influence=0,accel={0,-40,0}},
  dustFall={tex="VFX_smoke_flip4x4",flipbook={"Grid4x4","OneShot"},space="W",life={1.2,1.6},speed={1,2},spread={30,30},drag=1,
    rot={0,360},size={{0,0.5},{1,1}},col={{0,190,178,160}},transp={{0,0.45},{1,1}},emission=0,influence=1,accel={0,-4,0}},
  brakeSmoke={tex="VFX_smoke_puff",space="W",life={1.0,1.6},speed={2,4},spread={30,30},drag=2,rot={0,360},rotSpeed={-20,20},
    size={{0,1.5},{1,4}},col={{0,150,140,132}},transp={{0,0.65},{1,1}},emission=0,influence=1,accel={0,0.3,0}},
  smear={beam="VFX_trail_soft",ages={0,0.03,0.06,0.09},width={0.55,0.40,0.22,0.06},transp={0.35,0.55,0.78,1},
    head={255,244,232},tail="accent",segments=4,faceCamera=true,emission=0.2,influence=0.3,fadeOut=0.05},
  cornerBeam={beam="W.STRAND",textureMode="Wrap",textureLength=1.6,segments=2,faceCamera=true,emission=0.04,influence=0.9,
    color="webColor",width={0.24,0.26}},
  lightHit={light={color={255,170,110},range=18},peak=2.0,hold=2/60,decay="quad",dur=0.30},
  lightCab={light={color={255,150,90},range=10},base=0.75,noise=0.15,hz={2.3,3.7}},
  lightBrake={light={color={255,150,80},range=12},base=0.95,noise=0.12,hz={2.9,4.1}},
  flashWarm={screen={color={255,170,110},transp={0.78,0.84},ccBrightness={0.04,0.02},ccTint={255,228,200}},
    reduced={vignetteColor={60,20,20},vignette=0.8,decay=0.08}},
}
local PRESETS={
  hitBlock={"flare","sparks"},hitMedium={"flare","ring","sparks","dust"},hitBig={"flare","ring","sparks","dust",light="lightHit"},
  landDust={"ringFlat","dustFlip","metal"},landSmall={"ringFlat","dustFlip"},slam={"metal","dustFlip","ringFlat"},
  skid={"metal","dust"},puff={"dust"},metalBurst={"metal","dust"},arcBurst={"arc","glint"},arcTrickle={"arcW"},
  beamEndDust={"dustFall"},ripple={"ripple"},wind={"wind"},windBody={"windBody"},motes={"motes"},shed={"shed"},
  brakeSmoke={"brakeSmoke"},smear={"smear"},cornerBeam={"cornerBeam"},lightHit={"lightHit"},lightCab={"lightCab"},
  lightBrake={"lightBrake"},flashWarm={"flashWarm"},
}

-- ===== SpiderData323 child "fx" (C4). Schema: C7 section 2.9; (ext) fields: layers, size, dir, behind, fit, mirror, env, lowTier.
local fx={
  -- Act I
  {id="AIR_BODY",kind="stream",t0=2.70,t1=5.05,where={actor="spider",part="HumanoidRootPart",align="velocity"},preset="windBody",
    rate={{2.70,40}},rateFrom={actor="spider",vMin=25,vMax=70}},
  {id="MOTES_PERCH",kind="stream",t0=1.70,t1=4.40,where={space="city",pos={-12,150,360},box={30,110,40}},preset="motes",rate={{1.70,8}}},
  {id="LAND_C04",kind="burst",at=5.10,where={space="train",pos={-0.4,0,37.0}},preset="landDust",
    layers={ringFlat=1,dustFlip=8,metal=8},size={ringFlat=2.6,dustFlip=1.8},dir={0,0.4,0.9},fit=true},
  {id="SKID_C04",kind="stream",t0=5.10,t1=5.25,where={actor="spider",witness={"palm_R","sole_L","sole_R"}},preset="skid",
    rate={{5.10,50}},layers={metal=50,dust=30},dir={0,0.4,0.9}},
  -- train air, motes and running gear (whole cut)
  {id="AIR_EDGE_E",kind="stream",t0=0.30,t1=24.95,where={space="train",pos={4.8,1.6,34},box={1.6,3.2,46}},preset="wind",
    rate={{0.30,18}},rateFrom={actor="train",vMin=18,vMax=54},timeScaled=true},
  {id="AIR_EDGE_W",kind="stream",t0=0.30,t1=24.95,where={space="train",pos={-4.8,1.6,34},box={1.6,3.2,46}},preset="wind",
    rate={{0.30,18}},rateFrom={actor="train",vMin=18,vMax=54},timeScaled=true},
  {id="AIR_HIGH",kind="stream",t0=0.30,t1=24.95,where={space="train",pos={0,7.5,30},box={12,3,50}},preset="wind",
    rate={{0.30,9}},rateFrom={actor="train",vMin=18,vMax=54},timeScaled=true,lowTier="drop"},
  {id="AIR_SIDE_E",kind="stream",t0=13.40,t1=14.55,where={space="train",pos={5.2,-4.5,36},box={1.4,7,30}},preset="wind",
    rate={{13.40,20}},rateFrom={actor="train",vMin=18,vMax=36},timeScaled=true},
  {id="MOTES_TRAIN",kind="stream",t0=0.30,t1=24.95,where={space="train",pos={0,4,30},box={16,8,40}},preset="motes",rate={{0.30,10}},timeScaled=true},
  {id="UNDER_N2",kind="stream",t0=0.30,t1=24.80,where={space="train",pos={-3.6,"skirtY",18.14}},preset="shed",dir={-0.35,-0.6,0.7},
    rate={{0.30,2}},rateFrom={actor="train",law="v2",ref=36,cap=4},timeScaled=true},
  {id="UNDER_N1",kind="stream",t0=0.30,t1=21.80,where={space="train",pos={3.6,"skirtY",4.79}},preset="shed",dir={0.35,-0.6,0.7},
    rate={{0.30,2}},rateFrom={actor="train",law="v2",ref=36,cap=4},timeScaled=true},
  {id="UNDER_M1",kind="stream",t0=0.30,t1=24.80,where={space="train",pos={3.6,"skirtY",27.87}},preset="shed",dir={0.35,-0.6,0.7},
    rate={{0.30,2}},rateFrom={actor="train",law="v2",ref=36,cap=4},timeScaled=true},
  {id="UNDER_M2",kind="stream",t0=0.30,t1=24.80,where={space="train",pos={-3.6,"skirtY",41.31}},preset="shed",dir={-0.35,-0.6,0.7},
    rate={{0.30,2}},rateFrom={actor="train",law="v2",ref=36,cap=4},timeScaled=true},
  -- B6 the sense
  {id="RIPPLE",kind="burst",at=8.0167,where={actor="spider",witness="head"},preset="ripple",n=1},
  {id="T_FIST",kind="trail",t0=9.05,t1=9.1167,where={actor="target"},limbs={"Right Arm"},preset="smear"},
  -- B7 the exchange
  {id="BLOCK_C10",kind="burst",at=9.40,where={contact="C-10"},preset="hitBlock",layers={flare=1,sparks=6},size={flare=0.9},
    dir={0,0.2,-0.98},behind=0.6,fit=true},
  {id="BLOCK_C11",kind="burst",at=9.70,where={contact="C-11"},preset="hitBlock",layers={flare=1,sparks=6},size={flare=0.9},
    dir={0,0.2,-0.98},behind=0.6,fit=true},
  {id="T_HEEL",kind="trail",t0=10.2333,t1=10.5167,where={actor="spider"},limbs={"Right Leg"},preset="smear"},
  {id="HEEL_C12",kind="burst",at=10.40,where={contact="C-12"},preset="hitMedium",layers={flare=1,ring=1,sparks=12,dust=4},
    size={flare=1.4,ring=3.0,dust=1.6},dir={-0.3,0.15,-0.94},behind=0.8,fit=true},
  {id="T_UPPER",kind="trail",t0=11.1333,t1=11.3333,where={actor="spider"},limbs={"Right Arm","Left Arm"},preset="smear"},
  {id="UPPER_C13",kind="burst",at=11.25,where={contact="C-13"},preset="hitMedium",layers={flare=1,ring=1,sparks=14,dust=4},
    size={flare=1.5,ring=3.4,dust=1.8},dir={0,0.9,-0.43},behind=0.8,fit=true},
  -- B8 the reversal
  {id="T_HAMMER",kind="trail",t0=12.80,t1=12.95,where={actor="target"},limbs={"Right Arm","Left Arm"},preset="smear",lowTier="drop"},
  {id="HAMMER_C14",kind="burst",at=12.95,where={contact="C-14"},preset="hitMedium",layers={flare=1,ring=1,sparks=14,dust=5},
    size={flare=1.8,ring=4.2,dust=2.0},dir={0.5,-0.86,0},behind=0.8,fit=true},
  {id="SCRAPE",kind="stream",t0=13.15,t1=13.35,where={space="train",pos={"roofHW",0,33.0}},preset="skid",
    rate={{13.15,40}},layers={metal=40,dust=20},dir={0.6,0.5,0.6}},
  {id="TG_LAND_C15",kind="burst",at=13.25,where={actor="target",witness={"sole_L","sole_R"}},preset="puff",layers={dust=2},size={dust=1.2}},
  {id="TOE_1",kind="burst",at=13.6167,where={actor="spider",witness={"toe_L","toe_R"}},preset="metalBurst",layers={metal=6},dir={0.3,-0.3,0.9}},
  {id="TOE_2",kind="burst",at=14.0833,where={actor="spider",witness={"toe_L","toe_R"}},preset="metalBurst",layers={metal=6},dir={0.3,-0.3,0.9}},
  -- B9 the vault
  {id="STOMP_C19",kind="burst",at=14.75,where={contact="C-19"},preset="metalBurst",layers={metal=10,dust=3},size={dust=1.2},dir={0.3,0.95,0}},
  {id="WALL_1",kind="burst",at=14.80,where={contact="C-20a"},preset="puff",layers={dust=2},size={dust=0.9},dir={1,0.2,0.2},lowTier="drop"},
  {id="WALL_2",kind="burst",at=14.90,where={contact="C-20b"},preset="puff",layers={dust=2},size={dust=0.9},dir={1,0.2,0.2},lowTier="drop"},
  {id="T_SOMER",kind="trail",t0=15.20,t1=15.55,where={actor="spider"},limbs={"Right Leg","Left Leg"},preset="smear"},
  {id="LAND_1560",kind="burst",at=15.60,where={space="train",pos={-0.6,0,42.0}},preset="landSmall",layers={ringFlat=1,dustFlip=5},
    size={ringFlat=2.2,dustFlip=1.6}},
  -- B10 the finisher
  {id="STEP_1",kind="burst",at=16.30,where={actor="spider",witness="sole_R"},preset="puff",layers={dust=2},size={dust=0.9}},
  {id="STEP_2",kind="burst",at=16.45,where={actor="spider",witness="sole_L"},preset="puff",layers={dust=2},size={dust=0.9}},
  {id="SPRING",kind="burst",at=16.60,where={actor="spider",witness="toe_L"},preset="puff",layers={dust=3},size={dust=1.1}},
  {id="T_KICKLEG",kind="trail",t0=16.60,t1=17.05,where={actor="spider"},limbs={"Right Leg","Left Leg"},preset="smear"},
  {id="T_KICKARM",kind="trail",t0=16.60,t1=16.85,where={actor="spider"},limbs={"Right Arm","Left Arm"},preset="smear"},
  {id="KICK_C25",kind="burst",at=17.00,where={contact="C-25"},preset="hitBig",layers={flare=1,ring=1,sparks=23,dust=9},
    size={flare=1.3,ring=3.2,dust=1.2},dir={0,0.27,-0.96},behind=0.8,fit=true,ringFadeAbove=0.6},
  {id="LIGHT_HIT",kind="light",at=17.00,where={contact="C-25"},preset="lightHit",peak=2.0,dur=0.30},
  {id="FLASH",kind="screen",at=17.00,clock="t",preset="flashWarm"},
  {id="SPLAND_C26",kind="burst",at=17.30,where={space="train",pos={-0.3,0,35.0}},preset="landSmall",layers={dustFlip=4},size={dustFlip=1.4}},
  {id="SLAM_C27",kind="burst",at=17.50,where={space="train",pos={0,0,19.0}},preset="slam",layers={metal=18,dustFlip=8,ringFlat=1},
    size={dustFlip=2.2,ringFlat=3.0},dir={0,0.5,-0.86}},
  {id="SKID_C27",kind="stream",t0=17.50,t1=17.65,where={actor="target",witness="back"},preset="skid",rate={{17.50,60}},
    layers={metal=60,dust=30},dir={0,0.5,0.86}},
  -- B11 the runaway
  {id="CAB_1",kind="burst",at=17.60,where={space="train",pos={3.7,-0.3,14.0}},mirror=true,preset="arcBurst",layers={arc=7,glint=1},dir={0.5,0.7,0.5}},
  {id="CAB_2",kind="burst",at=17.6667,where={space="train",pos={3.7,-0.3,17.0}},mirror=true,preset="arcBurst",layers={arc=5,glint=1},dir={0.5,0.7,0.5}},
  {id="CAB_TRICKLE",kind="stream",t0=17.70,t1=20.20,where={space="train",pos={3.7,-0.3,15.5}},mirror=true,preset="arcTrickle",
    rate={{17.70,10},{19.90,10},{20.20,0,"smooth3"}},dir={0.5,0.6,0.6},timeScaled=true},
  {id="LIGHT_CAB",kind="light",t0=17.60,t1=20.20,where={space="train",pos={0,0.4,15.0}},preset="lightCab",
    env={{17.60,0},{17.70,1,"smooth3"},{19.90,1},{20.20,0,"smooth3"}}},
  -- B12 the run
  {id="NOSE_LAND_C29",kind="burst",at=20.30,where={space="train",pos={0,0,0.84}},preset="landSmall",layers={ringFlat=1,dustFlip=5},
    size={ringFlat=2.0,dustFlip=1.6}},
  -- B13-B14 the stitch and the stop
  {id="BRAKE_E",kind="stream",t0=21.80,t1=24.80,where={space="train",pos={3.4,"skirtY",3.0}},preset="shed",dir={0.3,-0.55,0.78},
    rate={{21.80,0},{22.40,24,"smooth3"},{24.30,24},{24.80,0}},timeScaled=true},
  {id="BRAKE_W",kind="stream",t0=21.80,t1=24.80,where={space="train",pos={-3.4,"skirtY",3.0}},preset="shed",dir={-0.3,-0.55,0.78},
    rate={{21.80,0},{22.40,24,"smooth3"},{24.30,24},{24.80,0}},timeScaled=true},
  {id="BRAKE_F",kind="stream",t0=21.80,t1=24.80,where={space="train",pos={0,"skirtY",0.6}},preset="shed",dir={0,-0.7,-0.7},
    rate={{21.80,0},{22.40,12,"smooth3"},{24.30,12},{24.80,0}},timeScaled=true},
  {id="BRAKE_SMOKE",kind="stream",t0=22.25,t1=24.80,where={space="train",pos={0,"skirtY",4.0}},preset="brakeSmoke",dir={0,0.3,0.95},
    rate={{22.25,0},{22.60,6,"smooth3"},{24.30,6},{24.80,0}},timeScaled=true,lowTier="drop"},
  {id="LIGHT_BRAKE",kind="light",t0=21.80,t1=25.10,where={space="train",pos={0,"skirtY",2.0}},preset="lightBrake",
    env={{21.80,0},{22.40,1,"smooth3"},{24.30,1},{24.80,0.4},{25.10,0,"smooth3"}}},
  {id="SOLE_SLIDE",kind="stream",t0=22.30,t1=23.05,where={actor="spider",witness={"sole_L","sole_R"}},preset="metalBurst",
    rate={{22.30,24}},layers={metal=24},dir={0,0.3,0.95}},
  {id="MOTES_END",kind="stream",t0=24.10,t1=28.50,where={space="city",pos={0,58,-395},box={30,20,30}},preset="motes",rate={{24.10,6}}},
  {id="BEAM_END",kind="burst",at=24.95,where={space="city",pos={0,48.0,-400.0}},preset="beamEndDust",layers={dustFall=6},
    size={dustFall=1.6},dir={0,-0.7,-0.7}},
  {id="SETTLE",kind="burst",at=24.95,where={space="train",pos={0,"skirtY",1.0}},preset="puff",layers={dust=3},size={dust=1.4},
    dir={0,-0.3,-0.95},lowTier="drop"},
}

-- ===== top-level spec keys owned by C4 (C7 section 2.4): timeScale, grade (tau keys), light
local timeScale={{7.95,1},{8.05,0.1,"smooth"},{8.95,0.1},{9.05,1,"smooth"}}
local grade={
  {0.30,sat=0.06,con=0.10,bri=0,tint={255,242,228},vig=0.28},
  {1.6833,sat=0.06,con=0.10,bri=0,tint={255,242,228},vig=0.28},{1.70,sat=0.08,con=0.08,bri=0,tint={255,244,232},vig=0.32},
  {2.5833,sat=0.08,con=0.08,bri=0,tint={255,244,232},vig=0.32},{2.60,sat=0.10,con=0.08,bri=0,tint={255,244,232},vig=0.28},
  {4.1833,sat=0.10,con=0.08,bri=0,tint={255,244,232},vig=0.28},{4.20,sat=0.10,con=0.10,bri=0,tint={255,244,232},vig=0.28},
  {5.3333,sat=0.10,con=0.10,bri=0,tint={255,244,232},vig=0.28},{5.35,sat=0.08,con=0.08,bri=0,tint={255,244,232},vig=0.28},
  {7.95,sat=0.08,con=0.08,bri=0,tint={255,244,232},vig=0.28},{9.00,sat=-0.17,con=0.12,bri=0,tint={246,246,255},vig=0.45,"smooth3"},
  {9.05,sat=-0.17,con=0.12,bri=0,tint={246,246,255},vig=0.45},{9.15,sat=0.10,con=0.10,bri=0,tint={255,244,232},vig=0.28,"smooth3"},
  {12.7333,sat=0.10,con=0.10,bri=0,tint={255,244,232},vig=0.28},{12.75,sat=0.10,con=0.12,bri=0,tint={255,244,232},vig=0.30},
  {13.3833,sat=0.10,con=0.12,bri=0,tint={255,244,232},vig=0.30},{13.40,sat=0.06,con=0.12,bri=0,tint={250,240,232},vig=0.34},
  {14.5333,sat=0.06,con=0.12,bri=0,tint={250,240,232},vig=0.34},{14.55,sat=0.10,con=0.10,bri=0,tint={255,244,232},vig=0.28},
  {15.9333,sat=0.10,con=0.10,bri=0,tint={255,244,232},vig=0.28},{15.95,sat=0.12,con=0.10,bri=0,tint={255,242,230},vig=0.28},
  {16.7833,sat=0.12,con=0.10,bri=0,tint={255,242,230},vig=0.28},{16.80,sat=0.13,con=0.12,bri=0,tint={255,240,226},vig=0.28},
  {17.5333,sat=0.13,con=0.12,bri=0,tint={255,240,226},vig=0.28},{17.55,sat=0.10,con=0.12,bri=0,tint={255,238,224},vig=0.30},
  {18.2333,sat=0.10,con=0.12,bri=0,tint={255,238,224},vig=0.30},{18.25,sat=0.08,con=0.10,bri=0,tint={255,240,228},vig=0.30},
  {19.0833,sat=0.08,con=0.10,bri=0,tint={255,240,228},vig=0.30},{19.10,sat=0.10,con=0.10,bri=0,tint={255,242,230},vig=0.28},
  {22.2333,sat=0.10,con=0.10,bri=0,tint={255,242,230},vig=0.28},{22.25,sat=0.08,con=0.14,bri=0,tint={255,238,224},vig=0.36},
  {23.0333,sat=0.08,con=0.14,bri=0,tint={255,238,224},vig=0.36},{23.05,sat=0.10,con=0.12,bri=0,tint={255,240,226},vig=0.30},
  {24.8333,sat=0.10,con=0.12,bri=0,tint={255,240,226},vig=0.30},{25.25,sat=0.06,con=0.08,bri=0,tint={255,244,234},vig=0.26,"smooth3"},
  {26.5333,sat=0.06,con=0.08,bri=0,tint={255,244,234},vig=0.26},{26.55,sat=0.06,con=0.08,bri=0,tint={255,240,226},vig=0.24},{27.40,sat=0.14,con=0.10,bri=0,tint={255,240,226},vig=0.24,"smooth3"},
}
local light={}
return {webs=webs,LAYERS=LAYERS,PRESETS=PRESETS,fx=fx,timeScale=timeScale,grade=grade,light=light}
```

**Resolution rules for C7** (⟂C7):
- **Positions.** `"skirtY"` = −(roofH + 2.4) and `"roofHW"` = the measured walkable half-width.
- **`where = {contact = "C-xx"}`** resolves to C3's struck-surface witness at τ = at, captured in train space. `witness = {...}` lists emit from each witness.
- **Bursts.** `mirror = true` emits a twin at −x; `layers` gives per-layer counts (bursts) or rates per second (streams); `size` scales the layer's size curve; `behind` offsets the flare away from the camera; `fit` applies §7's caps; `ringFadeAbove` forces ring transparency ≥ 0.7 above that fraction of H.
- **Rates and envelopes.** `rateFrom.law = "v2"` means rate = min(cap, rate·(v/ref)²). `env` on lights is the brightness envelope. `lowTier = "drop"` removes a row on Low and ReducedFlashes.
- **Grade keys.** `[1]` = τ, the named fields are the values, and `[2]` (when present) is the ease that ends at that key.

## Open questions for the lead

1. **The cab-corner wrap (§3.4).** With the brief's preferred stand point, straight stitch lines pass through the Nose car. *Default:* wrap at the cab's front corners (`from` re-pointed plus a corner Beam); with the roof-edge fallback it never triggers.
2. **Writing a web handle's `from` field.** This is an internal field of the unedited `SpiderWebs316`. *Default:* allowed, guarded by C7's source-hash check of `SpiderWebs316` (24,275 B, FNV-1a 1579663719). If the hash changes, fall back to straight lines and log `web_wrap_unavailable`.
3. **S16 framing.** The brief's keys put Spider-Man under the bottom bar from about 27.5. *Default:* C1 lowers or re-aims the crane end so his head stays at screen y ≥ −0.6 through 28.00; the strands are unchanged.
4. **Trails become train-space ribbons.** This changes the brief's wording (S06, S07, S09, S10) and C7's `Smear323a/b` Trail plan. *Default:* ribbons as in §4.5, with C7 exposing `C.Witness(actor, part, off, τ)`.
5. **The cab trickle end (19.10 in S11a vs "trailing" in S12a).** *Default:* the trickle runs to 19.90 and fades by 20.20.
6. **G1 bloom checks.** *Default:* no change. If the sun disc blooms near white in S11b, add a `light` key of ExposureCompensation −0.15 there only (inside C7's ±0.5); if the Neon `GlassLit` windows (319: 0.12) bloom, that role becomes Glass, reflectance 0.3 (⟂C7).
7. **Web V's height.** *Default:* city y 86 on the 90-high west block (§3.1), not the brief's ≈ 100, which is in the air; C2 re-solves the pendulum on the shorter line and C3 rechecks QA-WEB-04.
8. **TimeScale and emission.** *Default:* assume `TimeScale` also scales emission. QA-VFX-03 verifies this, and if the engine does not slow emission, FX multiplies Rate by TimeScale.
9. **One flash only.** *Default:* the warm screen flash only at 17.00; the three medium hits get the stack without it.
10. **Stitch bite timing.** *Default:* the bite comes 21 frames after the stick (0.35 s), matching C5's `rope` rows. A different value moves C5's rows in reconciliation.

## Ledger adoptions

To be added in the reconciliation pass (01 §2; 02 §6). It will list every ledger entry whose "how it applies" line names C4 (most of batch B03 and the VFX entries of B01, B05), each marked adopted (with the section) or rejected (with the authority rule).

## Reference receipts

| Id | Source | Review mode | Taken | Not taken / limitation |
|---|---|---|---|---|
| R1 | *Marvel's Spider-Man 2* gameplay reveal, `01 Cutscenes/Cinematic Atlas/Showcase staging studies/Frames/ZRhJT2nmvA4/00434.000s.jpg`, `00435.000s.jpg` | sampled frames (viewed) | a thin, opaque, near-white line holds value against bright sky and dark water; the line, not a glow, carries the connection | the HUD, the vehicle; stills only |
| R2 | the same, `00438.000s.jpg`, `00442.000s.jpg` | sampled frames | golden backlight with haze; warm orange spark flecks low in frame; an elevated train on a bridge in warm light (palette for S01 and S11) | Miles' green electric trails, the red laser, the sun bloom level |
| R3 | `01 Cutscenes/Cinematic Atlas/Cutscene contact and continuity studies/Frames/spider-rescue-impact/00566.250s.jpg` | sampled frame | a hand-planted landing makes a low, flat dust front (C-04, C-29); a dense fan of opaque strands at varied angles (the final image) | the motion blur, the suit; one frame |
| R4 | `01 Cutscenes/References/cutscene-vfx/frames/chromatic/chromatic-02.57s.jpg`, `chromatic-03.58s.jpg` (owner quality-bar videos) | sampled frames | layer separation at 0.2 s (core, ground ring, low smoke) and clearance by about 1.2 s (my 0.1/0.34/0.8 s envelopes) | the white bloom impact frame and chromatic fringes (owner: never white) |
| R5 | `Blender/VFX181/tex_sheet.jpg`; a contact sheet I built of `VFX_Textures/upload/*.png` (the 165 bank) | static images (viewed) | the texture choice of §1.8; flipbook layout and sizes measured | `HA_*` (letters), `impact_burst` (symmetric), `explosion` (a picture); in-engine look untested |
| R6 | the brief's M4 (*The Amazing Spider-Man 2*, the Times Square spider-sense sequence) | memory | suspended debris while perception runs at full speed: motes and streaks at TimeScale 0.1, the ripple in real time | no footage in the vault; no frames, no music |
| R7 | M2 (*Spider-Man 2*, 2004, the train stop) | memory | sparks pouring from under the decelerating train; strands taking load, thinning, then snapping back one at a time; the stillness at the stop | no footage in the vault; no dialogue, score or shot copied |
| R8 | M5 (*Spider-Man: Homecoming*, the ferry) | memory | alternating web shots across a gap, each adding strain (the 0.2 s stitch rhythm and the out-of-phase strain pulses) | no footage; the lattice is not copied |
| R9 | `SpiderWebs316`, `SpiderFX319U`, `SpiderStage319`, `SpiderDirector319`, `CinemaPost132`, `VFXTextures181/165` (recovery save dump `su323anim/work/rbxl2145`, sizes as the teardown) | offline code read, full | web API and state numbers; 319 flare and ring values; the two frame-rate defects; flash and vignette values; sun rays 0.05 | nothing run; Studio closed (owner ban) |
| R10 | `ServerStorage.Monorail188Assets` sizes (offline parse); C7 §8.1 measurements | offline measurement | car width 8.0 at ×1.6, skirt 2.4 below the beam top, body spans, which drive §3.4 and §5.2 | the look at ×1.6 waits on G1 |
| R11 | `08 Scripting and APIs/Development Encyclopedia/Official Roblox Reference/` (ParticleEmitter LockedToPart, Acceleration (global axes), VelocityInheritance, TimeScale, flipbook rules; Beam; Trail) | imported documentation | the §1.4 space policy; the flipbook size rule | not runtime evidence; render-step order unstated (C7 §6.2 designs around it) |
| R12 | my offline scripts (scratch folder `%LOCALAPPDATA%/Temp/claude/sp323b/c4`): train profile integration (Z0 487.51), the stitch solver, fan projection, burst sizing, and the spec self-check `check_spec.py` (passed: 17 webs, peak 10 lines, 23 layers, 24 presets) | executed numeric checks | every number in §3.3, §3.7 and §7 | numbers only; no rendering |
| R13 | `Blender/Spider316/ult/v319/hmap.json` (2-stud heights and mesh bounds; orientation fitted to C8's eight oracle cells) and my `anchors_hmap.py` | offline data check, executed | §2.5, §3.1, §3.3: ten stitch anchors and lines clear; the W-A and W-V corrections | 2.5-D: overhangs flattened, faces known to ±1 stud; the clones decide |

Vault notes applied (text): [VFX Production Specialist](../../../../14%20Studio%20Production/Agents/VFX%20Production%20Specialist.md); [Choosing sprites beams trails or meshes](../../../../14%20Studio%20Production/Knowledge/Concepts/Choosing%20sprites%20beams%20trails%20or%20meshes.md); [Beam endpoints and power paths](../../../../14%20Studio%20Production/Knowledge/Concepts/Beam%20endpoints%20and%20power%20paths.md); [Screen occupancy and combat readability](../../../../14%20Studio%20Production/Knowledge/Concepts/Screen%20occupancy%20and%20combat%20readability.md); [Performance budgets from repeatable scenes](../../../../14%20Studio%20Production/Knowledge/Concepts/Performance%20budgets%20from%20repeatable%20scenes.md); [VFX and readable spectacle](../../../../14%20Studio%20Production/Knowledge/Topics/VFX%20and%20readable%20spectacle.md); [Game/VFX pipeline](../../../../03%20VFX/SMASH%20Production/VFX%20pipeline.md); [Cutscene and VFX references](../../../../91%20Shared%20References/Reference%20Collections/Cutscene%20and%20VFX%20references.md); [Non-mesh 3D effects are spatial assemblies](../../../../03%20VFX/R6%20Production/Direction%20and%20VFX/Non-mesh%203D%20effects%20are%20spatial%20assemblies.md) and [Camera tests for beams particles and trails](../../../../03%20VFX/R6%20Production/Direction%20and%20VFX/Camera%20tests%20for%20beams%20particles%20and%20trails.md); [Claude non-mesh VFX production brief](../../../../03%20VFX/Non-mesh%20Production/Prompts/Claude%20non-mesh%20VFX%20production%20brief.md) and [Claude non-mesh failure-driven authoring protocol](../../../../03%20VFX/Non-mesh%20Production/Expansion%2002/Prompts/Claude%20non-mesh%20failure-driven%20authoring%20protocol.md); [Surface effects need contact frames and missing-hit policies](../../../../03%20VFX/Non-mesh%20Production/Expansion%2002/Engine%20and%20Lifecycle/02%20Surface%20effects%20need%20contact%20frames%20and%20missing-hit%20policies.md); [Own screen feedback lights and highlights without hijacking the scene](../../../../03%20VFX/Non-mesh%20Production/Expansion%2002/Engine%20and%20Lifecycle/03%20Own%20screen%20feedback%20lights%20and%20highlights%20without%20hijacking%20the%20scene.md); [Blade speed contact sparks and ground dust](../../../../03%20VFX/Non-mesh%20Production/Design%20Recipes/06%20Blade%20speed%20contact%20sparks%20and%20ground%20dust.md); [Logical timing does not guarantee identical rendering](../../../../03%20VFX/Non-mesh%20Production/Lab/Logical%20timing%20does%20not%20guarantee%20identical%20rendering.md); Cinematic VFX Atlas labs: [A 150 millisecond accent delay can split one action into two events](../../../../03%20VFX/Cinematic%20Atlas/Directional%20VFX%20lab/A%20150%20millisecond%20accent%20delay%20can%20split%20one%20action%20into%20two%20events.md), [Aftermath uses a separate clock from the main streak](../../../../03%20VFX/Cinematic%20Atlas/Directional%20VFX%20lab/Aftermath%20uses%20a%20separate%20clock%20from%20the%20main%20streak.md), [Sparks follow birth and age instead of frame counters](../../../../03%20VFX/Cinematic%20Atlas/Non-mesh%20VFX%20lab/Sparks%20follow%20birth%20and%20age%20instead%20of%20frame%20counters.md), [Emission cadence belongs to effect time rather than update count](../../../../03%20VFX/Cinematic%20Atlas/Moving%20VFX%20lab/Emission%20cadence%20belongs%20to%20effect%20time%20rather%20than%20update%20count.md), [A deposited segment belongs to its birth position](../../../../03%20VFX/Cinematic%20Atlas/Moving%20VFX%20lab/A%20deposited%20segment%20belongs%20to%20its%20birth%20position.md), [A stronger trail body can compete with its moving head](../../../../03%20VFX/Cinematic%20Atlas/VFX%20appearance%20refinement%20lab/A%20stronger%20trail%20body%20can%20compete%20with%20its%20moving%20head.md), [Capture timestamps and playback clocks are different contracts](../../../../03%20VFX/Cinematic%20Atlas/Phase-preserving%20VFX%20lab/Capture%20timestamps%20and%20playback%20clocks%20are%20different%20contracts.md); VFX and AI: [Negative space channels inside radial bursts](../../../../03%20VFX/Cinematic%20Atlas/VFX%20and%20AI/Negative%20space%20channels%20inside%20radial%20bursts.md), [Fragment velocity families that explain force](../../../../03%20VFX/Cinematic%20Atlas/VFX%20and%20AI/Fragment%20velocity%20families%20that%20explain%20force.md), [Energy transfer joints and contact sockets](../../../../03%20VFX/Cinematic%20Atlas/VFX%20and%20AI/Energy%20transfer%20joints%20and%20contact%20sockets.md), [Interrupted effect endings as authored states](../../../../03%20VFX/Cinematic%20Atlas/VFX%20and%20AI/Interrupted%20effect%20endings%20as%20authored%20states.md); [Spider-Man 2 - making a swing route legible against bridges and water](../../../../01%20Cutscenes/Cinematic%20Atlas/Showcase%20staging%20studies/Spider-Man%202%20-%20making%20a%20swing%20route%20legible%20against%20bridges%20and%20water.md); Directed Production [Spatial non-mesh VFX as shot composition](../../../../03%20VFX/Directed%20Production/Modeling%20and%20Cinematic%20VFX/06%20Spatial%20non-mesh%20VFX%20as%20shot%20composition.md) and [Lighting readability and overdraw budgets](../../../../03%20VFX/Directed%20Production/Modeling%20and%20Cinematic%20VFX/08%20Lighting%20readability%20and%20overdraw%20budgets.md); [Disconnected surfaces need separate emission domains](../../../../03%20VFX/Development%20Encyclopedia/Spatial%20Non-mesh%20VFX/03%20Disconnected%20surfaces%20need%20separate%20emission%20domains.md).

## Conflicts with the master brief

| # | Brief | Finding | C4 resolution |
|---|---|---|---|
| 1 | §7.4 preferred stand point with §6 S13 strands from the hands to both walls | the wrists reach about 2.4 studs from centre, the car half-width is 4.0: every line but R5 enters the Nose car 0.14 s after its stick (QA-WEB-03) | The cab-corner wrap (§3.4); the fallback stand point needs none (open question 1). |
| 2 | §6 S06, S07, S09, S10a/b: "limb Trails", "Trail, 0.06 s life" | a Trail records world history; on the train it shears rearward and can lead the fist | Train-space Beam ribbons (§4.5), same look and windows; also differs from C7 §6.1's `Smear323a/b` Trails. |
| 3 | §6 S11a cab trickle "until 19.1" against S12a "sparks trailing from the cab" (19.10–19.90) | the brief contradicts itself | The trickle runs to 19.90 and fades by 20.20. |
| 4 | §6 S16 crane keys | Spider-Man leaves the visible band from about 27.5 (head at screen y −0.86, then −1.07 at 28.0), and the fan converges toward the vanishing point from that camera | Reported to C1. The webs are unchanged (open question 3). |
| 5 | §9.9 "bursts as v319 (flare 1, dots ≤ 9, ring 1, sparks ≤ 26 at scale 1.45)" | 319's flare peak (8.7 studs at scale 1.45) is three times the S10b push-in's 2.9-stud frame height | Counts as the brief; sizes camera-fitted (§7). |
| 6 | §4.5 target rim "behind the torso" | when the target lies on its back from 17.50, that offset sits inside the roof | Moved to a top-light 2.4 studs above the chest from 17.50 (a per-shot adjustment within bounds). |
| 7 | §4.5 does not list ExposureCompensation | v319 set 0.2, and a map value could leak in | Set to 0 (saved and restored; C7 agrees). |
| 8 | §8.2 TimeScale 0.05 for "the FX bursts" during holds | streams left at 1 would keep moving while the world freezes | All time-scaled emitters take 0.05 in holds (§4.4). An extension, not a change. |
| 9 | Off-grid brief times (8.02, 9.12, 10.24, 10.52, 11.13, 11.33, 14.63, 20.12; "stick 0.08 s later") | not multiples of 1/60 (plan rule 3) | Rounded to the nearest frame, as C5 did; stitch sticks at +5 frames (0.0833). |
| 10 | Checklist TIMING-04 (slow motion ≤ 1 s in total) against the brief's 7.95–9.05 slow motion (1.1 s eased, 0.9 s full) | a vault-rule tension, not a C4 change | The brief's locked profile wins (§11.3); particles follow it. |
| 11 | §4.2 "webs must raycast" the cornices; §4.6 step 6; §7.3 "ends on a raycast-valid surface" | C8: the city MeshParts are CanQuery-false with box collision, so runtime rays see nothing or boxes | Anchors pre-solved and baked (§2.5), verified on C8's prepared clones; no runtime snap. |
| 12 | §6 S09 web V at ≈ (−17.9, 100, z + 30); §4.6 step 4's W-A guess (23.9, 185, 312) | `hmap.json`: the west block is 90 high at z 40–80, so y 100 is in the air; the tower face lies at 24 < x ≤ 26, so x 23.9 floats | V baked at y 86 (open question 7); A at x 25.0, finalised by step 4. |
