---
title: "Spider-Man Ultimate 323 — 01 Chapter plan"
tags: [spider-man, ultimate, cutscene, phase-b, chapter-plan, update-323]
date: 2026-10-22
status: phase-a-plan
implementation: false
---

# 01 Chapter plan (Phase B)

Related: [00 Master brief](00%20Master%20brief.md) · [02 Note ledger plan](02%20Note%20ledger%20plan.md) · [03 Current cutscene teardown](03%20Current%20cutscene%20teardown.md)

Eight chapters turn the [master brief](00%20Master%20brief.md) into a build-ready specification that a Studio integrator can transcribe without making creative decisions. Each chapter is written by one Phase B writer, is **10,000–12,000 words**, and lives in `04 Characters and Pop Culture/SMASH Roster/Spider-Man Ultimate 323/chapters/`. Together with the brief and the ledgers they form the owner's "100k word prompt".

## 0. Rules for every chapter writer

1. **Read first, in this order:** `99 Vault Administration/Rules/INDEX.md`, `99 Vault Administration/Rules/Owner preferences.md`, the whole [master brief](00%20Master%20brief.md), the [teardown](03%20Current%20cutscene%20teardown.md), then your chapter's reading list. The brief's section 11 (rules of authority) decides every conflict; you may not change anything the brief locks (event table 8.1, holds 8.2, train profile 4.4, spaces 4.1, screen-direction law, spec format 9.3, DamageAt 17.00, Duration 28.50).
2. **No Studio.** Studio is closed (owner account ban, 2026-10-22). Read game code offline from `Archive/SmashUniverse_AutoRecovery_20261022_2145.rbxl` with `%LOCALAPPDATA%\Temp\su323anim\tools\rbxl.py` (add the tools folder to `sys.path`; `rbxl.read(path)` returns `insts, roots, proptypes`; roots are the services, so paths start with the service name; scripts carry their code in `Source`; run Python with `-I`; dump into a short folder such as `%LOCALAPPDATA%\Temp\claude\sp323b\<chapter>` because Windows paths over 260 characters fail). Write vault files only inside `04 Characters and Pop Culture/SMASH Roster/Spider-Man Ultimate 323/`.
3. **Write data, not adjectives.** Every pose, camera key, web, effect and cue is a row in the schema of brief §9.3 (or chapter 7's refinement of it), with times on the 60 fps grid (multiples of 1/60 s; multiples of 0.05 s are always on the grid). Prose explains intent; tables carry values.
4. **Use the brief's ids.** Shots S00–S16 (with S05/S08a/S08b/S10a/S10b/S11a/S11b/S12a/S12b/S14a/S14b/S14c), beats B0–B16, contacts C-01…C-31, webs W-A, W-P, W-V, W-Y1/2, W-Z, W-N1, W-S1…W-S10, events by their 8.1 names, signature poses by their 7.4 names, QA tests by their section 10 ids.
5. **Reference receipts.** Every borrowed movement, camera or effect idea gets a receipt row: source, timestamp or frame file, review mode (memory / sampled frames / continuous viewing / audio), what was taken, what was not, limitation. The vault has no film footage of M1–M5 and M7 (brief §3.3): label those "memory". Inspect the actual files that exist: `01 Cutscenes/Cinematic Atlas/Showcase staging studies/Frames/ZRhJT2nmvA4/`, `01 Cutscenes/Cinematic Atlas/Cutscene contact and continuity studies/Frames/spider-rescue-impact/`, `04 Characters and Pop Culture/Directed Production/Character Direction/Media/sP5IMuE_wCM.mp4` (and its frame sheets in `…/Character Direction/Frames/`), `04 Characters and Pop Culture/SMASH Roster/Media/Spider 319/ref - *.jpg`, `01 Cutscenes/References/cutscene-vfx/frames/`.
6. **Never** reproduce film dialogue, lyrics or text; never invent an asset id; never propose comic overlays, new uploads, uploaded Animation assets, mesh effects, white flashes, or a skip feature.
7. **Notes from the ledgers.** The six ledgers ([02](02%20Note%20ledger%20plan.md)) run in parallel with the chapters. Write your chapter from the reading list below; then, in the reconciliation pass (02 §6), add an appendix "Ledger adoptions" listing every ledger entry whose "how it applies" line names your chapter, with "adopted" (and where) or "rejected" (and why).
8. **Chapter skeleton** (all chapters): front matter (`title`, `tags`, `date`, `status: phase-b-chapter`, `implementation: false`); a one-paragraph purpose; numbered sections as listed below; "Open questions for the lead" (≤ 10 items, each with your default answer); "Ledger adoptions" (added in reconciliation); "Reference receipts". Use plain sentences and tables; no emojis; British or American spelling consistently.
9. **Hand-offs.** Where a chapter needs a value another chapter owns, use the brief's nominal value and mark it `⟂Cn` (owned by chapter n). The reconciliation pass replaces every `⟂` with the owner's final value.

## 1. Overview

| # | File | Owns | Words | Depends on |
|---|---|---|---|---|
| C1 | `chapters/C1 Camera direction.md` | Every camera shot's numbers: rig, keys, aim, lens, roll, DOF, shake, clearance, framing at key moments | 10,000–12,000 | Brief §4, §6, §7.5; C3 positions; C7 rig definitions |
| C2 | `chapters/C2 Spider-Man body animation.md` | Spider-Man's root segments, body layers, constraints and the pose library, frame by frame per beat | 11,000–12,000 | Brief §6, §7; C3 witnesses; C7 schema |
| C3 | `chapters/C3 Target and two-actor contact.md` | The target's whole performance and every two-actor contact witness, plant and tolerance | 10,000–12,000 | Brief §7; C2 reach; C7 strike/plant constraints |
| C4 | `chapters/C4 Webs VFX and lighting.md` | Every web (state machine timing), every effect emitter/burst, the stage lighting and grade per shot | 10,000–12,000 | Brief §4.5, §6; C1 shot list; C3 contact points; C7 FX API |
| C5 | `chapters/C5 Audio music and voice.md` | `Q.Spider323` cue table, beds, hush, VO placements and subtitles, the music plan (named gap) | 10,000–11,000 | Brief §6, §8; C4 effect times |
| C6 | `chapters/C6 Movie reference breakdowns.md` | Shot-by-shot breakdown of every borrowed scene (M1–M7), what is taken, how it maps to R6/train/canyon, receipts | 10,000–12,000 | Brief §3.3, §6 |
| C7 | `chapters/C7 Technical implementation and data.md` | Module code specifications, the composer algorithm, spec schema in full, assets copy procedure, config/client/streaming edits, performance | 11,000–12,000 | Brief §9; all chapters' data shapes |
| C8 | `chapters/C8 QA and acceptance.md` | Runnable harness probes for every section 10 test, manual review procedures, the evidence pack, the final report template | 10,000–11,000 | Brief §10; C7 harness API |

Estimated total: ≈ 88,000 words of chapters. With the brief (≈ 15,000) and the ledgers (≈ 65,000), the package is ≈ 168,000 words.

**Writing waves (to respect hand-offs):** wave 1 (in parallel): C6, C7, C3, C1. Wave 2: C2 (needs C3 witnesses and C7 schema), C4 (needs C1 shots and C3 points), C5 (needs C4 times). Wave 3: C8 (needs C7 harness API and all thresholds). Ledgers run alongside waves 1–2; reconciliation after all.

## C1 — Shot-by-shot camera direction

**Purpose.** Give every one of the 22 picture shots (S01–S16 with sub-shots) exact, clearance-checked camera data that obeys the screen-direction law and delivers the shot's "Information" line.

**Scope.** In: rigs, position and aim keys, lens (vertical FOV) curves, roll, DOF focus/radius per shot, shake impulses, the S06 orbit, the S03 inverted roll, the S10b snap push-in, the S11b track push, the S16 crane, framing diagrams (where the head, hands, contact and destination sit inside the letterboxed frame at the key moment), aspect checks (16:9, 16:10, 4:3, 21:9), alternates for blocked shots. Out: body motion (C2/C3), lighting values (C4), audio (C5).

**Inputs.**
- Brief §4 (spaces, set, train, light), §6 (all shots), §7.5 (blocking), §8 (events), §10.3 (camera tests).
- Vault: `14 Studio Production/Agents/Cinematography Specialist.md`; every note in `01 Cutscenes/Development Studies/Cinematography/` (19 incl. INDEX); `14 Studio Production/Knowledge/Concepts/Shot purpose and spatial continuity.md`, `Camera ownership and safe return.md`, `Screen occupancy and combat readability.md`, `Arena landmarks routes and visual noise.md`; `14 Studio Production/Knowledge/Topics/Cutscenes and cinematography.md`; `01 Cutscenes/Cinematic Atlas/Cutscene direction/` (41 notes, including "Web-swing staging starts with an anchor the viewer can infer"), `…/Camera and motion lab/`, `…/Action cinematography studies/`, `…/Performance cinematography studies/`; `01 Cutscenes/Directed Production/Direction and Trailers/`; `01 Cutscenes/Production Guides/Cinematic master prompt.md` §3–5; `91 Shared References/Reference Collections/Cutscene and VFX references.md`.
- Game (offline): `SpiderDirector319` (camera write path), `SpiderChoreography319` (`rows`, cut handling — the bug to avoid), `UltimateClient101` render loop; the city heightmap `Blender/Spider316/ult/v319/hmap.json` and `roofs.json` (2-stud grid of roof heights, z −400…400) for clearance planning; `Spider255Assets.City` part bounds.
- Media: the SM2 reveal frames (swing 430–442 s, contact 567–572 s), the Rivals trailer swing sheet (18.3–20.8 s), the owner's `01 Cutscenes/References/cutscene-vfx` frames.

**Required sections.**
1. Camera grammar for this cut: rig types, spaces, lag semantics (time-sampled, never stateful springs), cut handling (shots selected on real time, no interpolation across a cut), clock ownership (paths on τ, shake on t).
2. The screen-direction map: an overhead diagram per act (text/ASCII), which side every camera sits on, where the axis is crossed and why it is legal (neutral along-track shots).
3. Per shot S01…S16 (one subsection each, ~400–600 words): purpose; information; rig; full key table (`t`, position, aim target, lens, roll, ease); DOF; shake impulses (time, trauma, decay); framing at the key moment (screen positions of the subject's head/hands/contact and the destination, inside the 80 % letterboxed area); clearance plan (nearest geometry, swept-volume margin, raycast directions to check); aspect behaviour; the allowed alternate if the primary fails (and the trigger for using it).
4. The four signature moves in depth: S03 inverted fall and roll-back (up-vector authoring, no singularity), S06 orbit in slowed time (normal-speed camera, orbit never between the fighters), S10b snap push-in (arrival exactly on frame 1020, 3-frame hold, punch), S16 crane (fill-zone walls out of frame).
5. Lens table: every shot's vertical FOV at start/end, the equivalent horizontal FOV at 16:9, and the subject's screen height at the key moment (computed from distance and FOV).
6. Fill-zone and backdrop audit: for each shot, which city blocks are in frame (hero |z| ≤ 400 or fill), sky share, landmark visible (crossings, the perch tower, the end of the line).
7. Camera data in the spec schema: the complete `camera.shots` table, ready to paste.
8. Camera QA mapping: which QA-CAM tests each shot is most at risk of failing and the measurement to run.

**Word target:** 10,000–12,000.

**Chapter acceptance:** every shot has numbers for every field; no west-side side-on shot after S04; every key moment frames its subject inside the letterbox; the `camera.shots` table parses as Lua.

## C2 — Spider-Man body animation keyframe spec per beat

**Purpose.** Specify Spider-Man's entire performance (0–28.50 s) so that the composer produces fluid, pop-free R6 motion that hits every contact witness.

**Scope.** In: root segments per time range (keys, ballistic, pendulum, hang, transfer) with numbers; body layers (clip sources with from/speed/mask/blend windows; key poses with per-joint angles in the brief §9.5 convention; noise layers); constraints (plant, hand, strike, look) with windows and weights; the **pose library** (every named pose with all six joints in degrees and Root translations); anticipation/strike/contact/recovery phase tables for every strike; arcs; the slow-motion authoring of S06; secondary motion (wind lean, breathing, tremble) within the 2° noise cap; declared snaps (frames allowed up to 45°). Out: the target (C3), camera (C1), effects (C4).

**Inputs.**
- Brief §6, §7 (spine, arcs, contacts, signature poses, blocking), §8, §9.3–9.6, §10.2.
- Vault: `14 Studio Production/Agents/Animation and Rigging Specialist.md`; every note in `02 R6 Animation/Development Studies/Animation and rigging/` (21 incl. INDEX and `R6 crouches and kicks owner standard.md`, `Movement pack 322.md`); `14 Studio Production/Knowledge/Concepts/Support contacts and root motion.md`, `Weapon arcs and motion spacing.md`, `Anticipation within responsive combat.md`, `Signature motion and power shape.md`, `Hand and weapon ownership.md`; `14 Studio Production/Knowledge/Topics/Animation and body mechanics.md`; `02 R6 Animation/R6 Production/Mechanics/` (8) and `Prompts/`; `01 Cutscenes/Cinematic Atlas/Cutscene motion studies/`, `…/Support and contact lab/`, `…/Dense motion bake lab/`, `…/Procedural motion lab/`; `04 Characters and Pop Culture/Motion Atlas/Character Combat Profiles/Spider-Man - elastic routes and readable acrobatics.md` and `Production Bridges/`; `04 Characters and Pop Culture/Directed Production/Character Direction/05 Spider-Man - web anchors and action handoffs.md` and `Eclipse and Animation/`; `02 R6 Animation/Development Encyclopedia/Combat Animation Studies/` (incl. the Production Lab and the Claude combat animation brief); `02 R6 Animation/SMASH Production/Animations 323.md`; `02 R6 Animation/Production Guides/Animation quality workflow.md`.
- Game (offline): `SpiderClips316` (decode with the `SpiderMotion316.decode` logic; list each clip's per-frame joint angles at its contact frames), `BlenderClips177/178` SpiderMan modules, `HitPack323`, `MovePack323`, `TacPack323`, `LocoPack322`, `Anim323` (clip/sample/mirror code), `CinematicActors104` (pose application), `StarterCharacter` Motor6D C0/C1.
- Media: SM2 reveal frames 75–92 s (yard combat), 120 s (perch), 430–442 s (swing), 558–572 s (slide, pounce, contact); Rivals sheets (combat 14.8–16.9, swing 18.3–20.8, kick 25.8–27.3, hang 34.2–36.6); `91 Shared References/Reference Collections/owner-screenshots/r6-crouch-tucked-leg-20261017.png`.

**Required sections.**
1. The rig and convention, restated with worked examples (a jab extension, a tucked crouch, the swan) and the sign table for every joint/axis.
2. Clip inventory used: for each library clip the duration, contact frame, what part is used (`from`, length, speed), mask, and why (one table).
3. The pose library: every pose named in the brief §7.4 plus all intermediate key poses (expect 40–70), each as a six-joint table (rx, ry, rz per joint; Root x/y/z), with a one-line description and the reference receipt.
4. Beat-by-beat performance B1–B16 (one subsection each; the fight beats B5–B10 in the most detail): root segments; layer stack with timings and blend windows; key pose times and eases; constraints; phase table for each strike (anticipation start, strike frames, contact frame, hold frames, recovery end, planned foot placement); declared snaps; arcs to verify.
5. The leap of faith and the swing (B3–B4): the ballistic and pendulum parameters as solved by brief §4.6, the body's long-axis rotation plan, the tuck flip, the velocity-matched landing and the declared skid.
6. The slow motion (S06): how each joint's motion is authored at 10 % speed, where the snap back to real time happens, how the head leads.
7. The reversal and recovery (B8–B9): falling off the edge, the one-hand hang (hang segment and sway), the two wall steps (`Climb`), the vault arc and back-tuck.
8. The train stop (B12–B16): the zip, the drop onto the nose front, `TS_BRACE`/`TS_STRAIN`, arm recoils per strand, the snap reactions, the declared slide, the slump and the salute.
9. Owner-standard proofs: for the heel kick (C-12) and the flying kick (C-25), the numbers that pass QA-ANI-09; for every crouch, the hip roll ≤ 20°.
10. The complete `actors.spider` data in the spec schema, ready to paste, plus the `poses` table.

**Word target:** 11,000–12,000.

**Chapter acceptance:** every frame from 0 to 28.50 is covered by exactly one root segment; every strike has a full phase table; every contact in C3 is met by a `strike`/`plant`/`hand` constraint; no airborne key scissors the legs; no pose exceeds the joint ranges listed in section 1.

## C3 — Victim and two-actor contact choreography

**Purpose.** Make the target a believable participant and make every contact between the two bodies, and between each body and the train, land exactly, for any target size.

**Scope.** In: the target's full performance (root segments, layers, constraints; the clip map from `HitPack323`/`TacPack323`/`MovePack323`); the contact ledger expanded per frame (witness points, tolerances, plant intervals, declared slides); the blocking map refined to witnesses; reach and spacing rules for R6 (arm reach, kick reach, guard geometry); target-size adaptation (brief §9.6) with worked examples at scales 0.8, 1.0, 1.3 and 1.6; hit-reaction direction logic (which `Light/Medium/Heavy 1/2` or `Middle` for each blow, mirrored by side); the target's identity rules (costume kept, look-alike Spider-Man targets separated by lights). Out: Spider-Man's own body (C2), camera (C1).

**Inputs.**
- Brief §6, §7.1–7.5, §9.6, §10.2.
- Vault: `02 R6 Animation/Development Studies/Animation and rigging/Two-actor contact as a shared spatial solve.md`, `A contact ledger for changing support.md`, `Scale variants without stretching contact logic.md`, `Blend windows that preserve contact poses.md`; `14 Studio Production/Knowledge/Concepts/Confirmed outcomes and visual feedback.md`, `Startup threat and recovery as promises.md`, `Support contacts and root motion.md`; `14 Studio Production/Knowledge/Comparisons/Foot contact versus whole body coordination.md`; `01 Cutscenes/Cinematic Atlas/Cutscene contact and continuity studies/` (9, incl. the three Spider-Man 2 studies), `…/Support and contact lab/`, `…/Cinematic acting and aftermath studies/`, `…/Cutscene direction/Preserving the opponent as a believable participant.md`; `02 R6 Animation/Development Encyclopedia/Combat Animation Studies/`; `02 R6 Animation/SMASH Production/Animations 323.md` (hit pack mapping, `A.Pick` side logic).
- Game (offline): `Anim323` (`A.Pick`, `clip`, `sample`, `mirrorCF`), `HitPack323`, `TacPack323`, `MovePack323`, `CinematicActors104`, the 319 contact check results in `Blender/Spider316/ult/v319/asbuilt319.md` (what failed before).
- Media: SM2 reveal 567–572 s (contact relationships), Rivals combat sheet 14.8–16.9 s.

**Required sections.**
1. The target's role and acting notes per beat (what they want, how they move, when they are winning).
2. Reach and spacing rules for this cut (numbers): R6 arm reach from shoulder pivot, kick reach, guard box, minimum separation outside contacts (QA-ANI-12), plant distance from car gaps and roof edges.
3. The expanded contact ledger: every C-row with per-frame witness positions (train space), tolerance, owner, the constraint that enforces it, and the QA test.
4. The target's performance B1–B16: root segments; layer stacks (clip, from, speed incl. the 0.1× slow-motion section of `Slash1`, mask, blends); hit reactions with direction and mirroring; the airborne arcs (launch, hammer, flight to the nose) as ballistic segments with numbers; the lying, pinned and cocooned states.
5. The two-body set pieces in detail: the near miss (C-09), the guard sequence (C-10…C-12), the uppercut launch (C-13), the hammer (C-14), the stomp and the hand (C-16, C-19), the vault line clearance (QA-WEB-04), the twin yank and the kick (C-25), the slam and skid (C-27).
6. Target-size adaptation: formulas, clamps, the worked examples, and what changes on screen at each scale (with any camera re-aim notes for C1).
7. Collision and penetration rules against the train (roof, edges, side walls) and the city.
8. The complete `actors.target` data in the spec schema plus any target-only poses.

**Word target:** 10,000–12,000.

**Chapter acceptance:** every contact has a witness, a time, a tolerance and an enforcing constraint; the target's root is covered by exactly one segment at every frame; the 4 worked scale examples pass the contact tolerances on paper.

## C4 — Web, VFX and lighting per beat

**Purpose.** Specify every web line, effect and light so the cut reads as physical, warm and readable without ever covering the action.

**Scope.** In: the web schedule (every W-id: origin wrist, target, `fire/stick/taut/release` times, mode, width, slack, tension curve, yank vibration, snap/release, splat size; the cocoon); the stitch fan geometry (anchor heights, walls, z ranges, taut timing derived from the train profile); every effect (carrier, emitter properties: texture id from the existing bank, colour, size/transparency sequences, lifetime, speed, rate/burst, `TimeScale` behaviour in the slow motion and holds); the slow-motion particle treatment; train effects (undercarriage sparks, cab sparks, brake sparks, wind streaks by train-relative speed, dust off the beam end); hit stacks per contact; landing dust; smear trails; the sense ripple; lighting (stage values from brief §4.5, per-shot adjustments, the two actor lights, the hit light curve); the grade per shot (saturation/contrast/tint), bloom, DOF ownership with C1, vignette, the warm flash and its ReducedFlashes/HitFlash variants; quality tiers (Low graphics, ReducedFlashes). Out: camera (C1), audio (C5).

**Inputs.**
- Brief §1.2 (rules 3–6), §4.5, §6, §9.8–9.9, §10.4.
- Vault: `14 Studio Production/Agents/VFX Production Specialist.md`; `14 Studio Production/Knowledge/Concepts/Choosing sprites beams trails or meshes.md`, `Effect phases and primary shapes.md`, `Beam endpoints and power paths.md`, `Screen occupancy and combat readability.md`, `Temporary objects and interruption cleanup.md`, `Performance budgets from repeatable scenes.md`; `14 Studio Production/Knowledge/Topics/VFX and readable spectacle.md`; `03 VFX/R6 Production/Direction and VFX/` (9); `03 VFX/Non-mesh Production/` (incl. Expansion 02 and its failure-driven protocol); `03 VFX/Cinematic Atlas/VFX and AI/`, `…/Non-mesh VFX lab/`, `…/Directional VFX lab/`, `…/Phase-preserving VFX lab/`, `…/Moving VFX lab/`, `…/VFX appearance refinement lab/`, `…/Showcase staging studies/Spider-Man 2 - making a swing route legible against bridges and water.md`; `03 VFX/Directed Production/Modeling and Cinematic VFX/`; `91 Shared References/Reference Collections/Cutscene and VFX references.md`; `03 VFX/SMASH Production/VFX pipeline.md`; `14 Studio Production/Workflows/VFX and animation compliance checklist.md`; `04 Characters and Pop Culture/SMASH Roster/Spider-Man.md` (316/317 web and texture history).
- Game (offline): `SpiderWebs316` (full API and its limits), `SpiderFX319U` (what to keep, the two frame-rate bugs to fix), `SpiderStage319` (lighting save/restore, bokeh), `VFXTextures181` (texture ids), `SpiderDirector319` (grade/flash/vignette code), `CinemaPost132`.
- Media: SM2 reveal 434–442 s (web lines against sky), `01 Cutscenes/References/cutscene-vfx/frames/` (impact layering, dissipation timing).

**Required sections.**
1. Effect law for this cut (non-mesh only, warm never white, no comic, origins and directions, ≤ 1.5 s dissipation, budgets).
2. The web system as used here: the API calls, what `tension/yank/snap/release/cut` look like, the width and slack per kind, the opaque strand texture, skin tints (`W.colorFor`), the 16-line cap and this cut's ≤ 10 live lines, cleanup ownership (never `W.clear()`).
3. Web schedule: one row per W-id with every time and parameter; the stitch fan solved from the train profile (taut times, angles, final lengths); the snaps and re-fires; the pin and the cocoon; the final eight-strand image.
4. Effects per beat B0–B16: every emitter/burst with carrier, attachment/space (city, train or body part), properties, triggers (τ or t), and lifetime; the slow-motion treatment (`TimeScale`, suspended motes); the hold treatment.
5. Train and environment effects: sparks under the cars (cruise, runaway, braking), cab sparks after the slam, wind streaks driven by train-relative speed (frame-rate independent formula), dust at the beam end, the canyon atmosphere.
6. Lighting: stage values, per-shot adjustments, actor key/rim lights, the hit light curve in seconds (frame-rate independent), the warm flash, the grade curves per shot (including S06's desaturation), bloom/DOF ownership, ReducedFlashes and Low-graphics tiers.
7. Readability audit: for each contact, the effect peak versus the contact visibility (nothing covers the contact frame), screen occupancy estimates at the peaks.
8. Performance: counts per beat versus brief §9.9, the heaviest moment and how it stays inside the budget.
9. The complete `webs` and `fx` tables in the spec schema.

**Word target:** 10,000–12,000.

**Chapter acceptance:** every W-id and every FX row has complete parameters and a texture id that already exists in the place; no effect is a mesh; budgets are met at the heaviest moment on paper; the two v319 frame-rate bugs are designed out.

## C5 — Audio, music cues and voice

**Purpose.** Design the sound so that every visible event is heard on time, the train carries the bed, the climaxes get their silences, and the owner's lines land in context.

**Scope.** In: the `Q.Spider323` table for `CinemaCues264` (cue rows `{at, id, vol, speed}`, beds `{id, vol, speed, from, to, fadeIn, fadeOut}`, `hush`, `stop`, `vo` rows); the train bed design from Sound135 ids (rumble, wind, motor whine with pitch automation done as staged beds, brake screech, steam); hit layering per contact; the slow-motion mix (ducking and the swap bed); the five owner lines (placement, ducking, subtitles via `CinemaAudio264`); the two new VO attributes; a **music plan** (the place has no score assets: specify the score's shape, hit points and stems as a named gap for a future owner-approved track, and how the existing beds stand in until then); mix levels; ReducedFlashes is not an audio setting, but player mute and `Subtitles=false` behaviours are. Out: anything that needs a new upload or an invented id.

**Inputs.**
- Brief §3.5, §6 (every shot's Audio line), §8, Appendix A.
- Vault: `14 Studio Production/Agents/Audio Design Specialist.md`; `12 Audio and Voice/Development Studies/Audio/` (all notes); `01 Cutscenes/Directed Production/Direction and Trailers/` (sound and editing studies); `12 Audio and Voice/SMASH Production/Hero voice lines.md`; `04 Characters and Pop Culture/SMASH Roster/Spider-Man.md` (voice line history, Spider197 audio); `01 Cutscenes/Production Guides/Cinematic master prompt.md` §10.
- Game (offline): `CinemaCues264` (the `B` bank with every id and its comment; `Q.Spider319` as the previous example), `CinemaAudio264` (exact semantics: crossing, LATE window, hush, VO dip, subtitles), `Sound135`; `Blender/Spider197/AUDIO_IDS.md` and `SHARED.md` (line texts and lengths).

**Required sections.**
1. Audio law for this cut (ids only from the bank or the owner's uploads; nil = named gap; crossing semantics; hush rules; voice dip).
2. The bank: every Sound135 id this cut uses, with what it sounds like for this purpose (from the bank comments and names) and its role.
3. The train: bed architecture over 0–28.5 s (which beds, levels and the staged pitch rise in the runaway using several beds rather than runtime pitch automation), the slow-motion swap, the stop and the silence.
4. Cue sheet per beat B0–B16: every one-shot with time, id, volume, speed, and the visible event it serves.
5. The voices: each of the five lines — placement, why there, what is on screen, what it overlaps, duck levels, subtitle text and window.
6. Music plan (named gap): tempo/feel, sync points (0.05 sting, 7.95 slow-mo, 17.00 hit, 17.60 runaway, 24.95 stop, 26.05 line), stem list, loudness relative to the beds; the stand-in plan with existing beds.
7. Mix: target levels per layer, the two hushes, the end fade, behaviour for late joiners (LATE window) and when a participant mutes the game.
8. The complete `Q.Spider323` Lua table, ready to paste, and the attribute lines for `SpiderVO_DLG01/04`.

**Word target:** 10,000–11,000.

**Chapter acceptance:** every id in the table exists in the bank or the attributes; every contact and web fire has a sound; the hushes and VO placements match the brief; the table parses as Lua.

## C6 — Movie-reference breakdowns

**Purpose.** Explain each borrowed scene in our own words, precisely enough that the chapters and the integrator can use its staging, timing and camera ideas — and know exactly what not to copy.

**Scope.** In: M1–M7 (brief §3.3) plus the considered-and-rejected references; for each, a scene description in our own words (no quotes beyond a three-word phrase, no dialogue), what makes it work cinematically (geography, rhythm, camera, the body's effort), the precise ideas taken, the adaptation to two R6 bodies, a 5-wide/8-wide train roof, a 36-stud canyon and non-mesh effects, what is deliberately not taken (logos, dialogue, music, comic overlays, specific shots), and the shot ids where each idea lands; plus the inspectable game media (SM2 reveal frames, Rivals trailer) as receipts with timestamps; cross-checks against owner rules. Out: numbers (owned by C1–C5).

**Inputs.**
- Brief §3; `01 Cutscenes/Production Guides/Spider-Man cutscene prompt.md` and `01 Cutscenes/Production Guides/Spider-Man makeover - director prompt.md` (the earlier reference tables, which mixed memory and traced sources); `04 Characters and Pop Culture/SMASH Roster/Spider-Man.md` (316/318/319 reference tables); `04 Characters and Pop Culture/Quality Expansion/Characters/Spider-Man.md`; the four Spider-Man 2 studies in `90 Research Archive/Campaigns/Cinematic VFX Atlas 2026-10-15/` (Showcase staging and Cutscene contact folders) plus the three in the contact folder; `04 Characters and Pop Culture/Directed Production/Character Direction/05 Spider-Man - web anchors and action handoffs.md`; `04 Characters and Pop Culture/Motion Atlas/Character Combat Profiles/Spider-Man - elastic routes and readable acrobatics.md`; `14 Studio Production/Knowledge/Concepts/Character identity and version boundaries.md`, `Evidence levels for reference studies.md`; `91 Shared References/Reference Collections/Wydkendrixk cinematic reference.md`; `02 R6 Animation/Motion Atlas/Manga Anime and Cartoon/` (for held poses and smears).
- Media: as listed in §0 rule 5.

**Required sections.**
1. Evidence policy (memory vs sampled vs viewed), copyright policy (own words, no dialogue, no logos, no game strings from films) and the owner's comic-effects ban as it applies to Spider-Verse ideas.
2. M1 the elevated-train fight: scene geography, fight rhythm, the side tracking language, the danger beats; mapping to S05–S10.
3. M2 the train stop: the setup, the strain escalation, the snapping strands, the final edge, the aftermath; mapping to S11–S16 and the brief's speed profile.
4. M3 the leap of faith: the inverted frame, the held poses, the first-web release; mapping to S03 (and why stepped animation is excluded).
5. M4 the Times Square slow motion: perception made visible, the camera's freedom inside slowed time; mapping to S06 (and the owner's limited-slow-motion rule).
6. M5 the ferry stitching rhythm: alternating shots, strain accumulation; mapping to S13.
7. M6 Insomniac swing camera, web-yank strikes, finishers, landings; mapping to S04 and S10, with the game footage receipts (SM2 reveal) that can be inspected.
8. M7 rooftop perches; mapping to S02.
9. Rejected references and why (No Way Home team-up and scaffold, the bridge fight; comic panels/captions/onomatopoeia; stepped animation).
10. A per-shot reference index (S01–S16): primary and secondary references, receipt ids, the one idea each shot owes to them.

**Word target:** 10,000–12,000.

**Chapter acceptance:** no quoted dialogue; every reference labelled with its evidence level; every shot has at least one reference or an explicit "original" note; the rejected list matches the brief.

## C7 — Technical implementation and data

**Purpose.** Specify the code and data so precisely that the integrator writes modules, not designs.

**Scope.** In: module-by-module specifications for `SpiderDirector323`, `SpiderChoreography323` (the composer), `SpiderStage323`, `SpiderFX323U`, `SpiderData323` (+ children), `SpiderUltPreview323` (harness), and the edits to `UltimateConfig101`, `UltimateClient101`, `CinemaCues264`, `AssetStreaming310` and the `RS.SpiderCombat` attributes — public APIs, internal algorithms (pseudo-code where it matters), data structures, error handling, cleanup ownership; the composer maths (quaternion slerp/squad, Catmull–Rom/Hermite for positions, eases, the τ map with holds and catch-up, layer weighting and blend windows, constraint solvers for rigid R6 limbs — plant/hand/strike as two-DOF aim with twist preserved, look with lead); the clip loaders for each library and the joint-name map; the train path integrator (speed profile → zNose(t), the lurch and settle); the pendulum pre-simulation; the camera rigs (keys/follow/orbit, time-sampled lag); the asset copy procedure (copying `ServerStorage.Monorail188Assets` meshes into `OnDemand310.Spider323Assets` with scale, `Offset` and `Role` attributes, the material table from `Monorail188Server.prep`); readiness and fallbacks; the camera lease; frame-rate independence; performance budget and how to measure it; the exact backups and the edit lines; the build order with checkpoints; how Phase C validates the recovery save against the reopened place.
Out: creative values (owned by C1–C5).

**Inputs.**
- Brief §9 (all), §4.6, §8.2, §10.
- Vault: `14 Studio Production/Agents/Luau Architecture Specialist.md`, `Performance Engineering Specialist.md`; `01 Cutscenes/Development Studies/Cinematography/Camera ownership as a temporary lease.md`, `Sampling camera motion from time instead of frame count.md`, `Distant cinematic staging and streamed content.md`, `Cinematic interruption with a useful fallback shot.md`, `Local post-processing without leaking into gameplay.md`; `02 R6 Animation/Development Studies/Animation and rigging/` (export, retiming, blending notes); `14 Studio Production/Knowledge/Concepts/Temporary objects and interruption cleanup.md`, `Performance budgets from repeatable scenes.md`, `Export contracts and round trip checks.md`; `08 Scripting and APIs/Development Encyclopedia/Engineering Recipes/` and the relevant `Official Roblox Reference/` pages (Camera, RunService, CFrame, Motor6D, Beam, ParticleEmitter, Trail, ContentProvider, Lighting effects, Sound/SoundGroup); `01 Cutscenes/SMASH Production/Ultimates and cutscenes system.md`, `08 Scripting and APIs/SMASH Production/Code map.md`, `02 R6 Animation/SMASH Production/Animations 323.md`; `14 Studio Production/Workflows/Backups and naming.md`, `14 Studio Production/Workflows/Version numbering.md`, `10 Optimization and QA/Production Guides/Testing.md`.
- Game (offline): every module listed in the teardown §1.5 and §2.5, plus `Anim323`, `SpiderMotion316`, `BlenderMotion174`, `LocoPack322`, `GameClock150`, `CinemaPost132`, `Monorail188Server` (material table, car template build), `ServerStorage.Monorail188Assets` (part list and sizes), `QAUlt188`, `SpiderUltPreview319`.

**Required sections.**
1. Architecture diagram (text): modules, data flow per frame, ownership of every created instance.
2. The spec schema in full (extending brief §9.3): every field, type, unit, default, validation rule; the children split; a validator function spec.
3. The composer: evaluation order; τ map; root segment evaluators; layer evaluation and blending; constraint solvers (with the rigid-limb geometry: shoulder pivot, hip pivot, palm/sole witnesses); target-size adaptation; per-frame allocation-free design; public API.
4. The stage: city placement (reuse 319), track and train construction from `Spider323Assets`, `Frame`/`Train` functions, the lurch/settle, readiness, fallbacks, lighting save/restore, hiding other players.
5. The director: lease, UI (letterbox, subtitles, fade, flash, vignette), post effects, readiness hold (≤ 1.00 s), update order, pcall policy, restore list, watchdog, `Destroy` idempotence.
6. The FX module: API used by the spec's `webs`/`fx` rows, τ vs t triggering, frame-rate independent decays, cleanup ownership.
7. The harness: commands (`setup`, `step t`, `run t0 t1`, `probe …`, `teardown`), stepped `W.manual` clock, QA probe API used by C8.
8. Asset copy procedure, step by step, with the scale and attributes; the G1 look-dev capture procedure.
9. The game edits: exact lines for config, client, cues, streaming, attributes; backups (`_pre323s`); verification after each edit.
10. Performance plan and measurement; known risks (the `CinematicActors104` workspace scans) and the decision rule.
11. Build order with checkpoints and what to capture at each (ties to C8).
12. Offline-first notes: what can be validated from the recovery save before Studio returns; the re-check list when it does.

**Word target:** 11,000–12,000.

**Chapter acceptance:** every module has a complete API and algorithm; every brief §9 item is specified; no creative value is invented here (they are `⟂` references to C1–C5); the schema has a validator spec.

## C8 — QA and acceptance

**Purpose.** Turn every acceptance test into a runnable check or a precise manual procedure, define the evidence pack, and write the final report template.

**Scope.** In: harness probes for QA-CON, QA-LIF, QA-ANI, QA-CAM, QA-WEB, QA-VFX, QA-AUD (algorithm, sampling rate, pass/fail rule, output format); the visual review protocol (effects-off normal speed, stills at named frames, 10 fps filmstrips, comparisons with reference receipts); interruption tests; repeated-run leak test; frame-rate variance test (30/60/144 Hz stepping); target-scale tests; ReducedFlashes / CameraShake / Subtitles toggles; the Play checklist for the lead (bot and player victims, cold client, a second activation, respawn mid-scene, map change); the evidence pack layout in `04 Characters and Pop Culture/SMASH Roster/Media/Spider 323/` and the `build log.md` format; the final owner report template (FIXED • IMPROVED • TESTED • FOUND • NEXT) with the honesty rules; a regression list for the old directors (319/316/255 still load as fallbacks).
Out: fixing defects (Phase C).

**Inputs.**
- Brief §10, §11, §12; the teardown's measurement method (§4) as the model for the motion probes.
- Vault: `14 Studio Production/Agents/Quality Assurance Specialist.md`, `Independent reviewer.md`, `Evaluation and learning.md`; `10 Optimization and QA/Development Studies/Quality assurance/` (all notes); `01 Cutscenes/Development Studies/Cinematography/A cinematic validation pass organized by shot intent.md`, `Action-safe framing across viewport shapes.md`, `Camera clearance as a swept volume problem.md`, `Near-plane clipping in costume and weapon close-ups.md`; `14 Studio Production/Knowledge/Concepts/Controlled comparisons and useful conclusions.md`, `Evidence levels for reference studies.md`; `02 R6 Animation/R6 Production/Mechanics/07 A falsifiable R6 animation repair benchmark.md` and `Prompts/Reference receipt and rejection checklist.md`; `14 Studio Production/Workflows/Reference-first creation and visual acceptance.md`; `10 Optimization and QA/Production Guides/Testing.md`; `14 Studio Production/Workflows/VFX and animation compliance checklist.md`.
- Game (offline): `QAUlt188`, `SpiderUltPreview319`, C7's harness API.

**Required sections.**
1. QA philosophy for this cut (numbers gate, eyes approve; what each kind of evidence can and cannot prove).
2. Probe catalogue: one subsection per QA id with the algorithm (e.g. joint step = angle of `prev⁻¹ · cur` per joint, from the composer's output, at 60 Hz; contact witness distance at 240 Hz around the event; swept camera clearance with spherecasts at 240 Hz; cut alignment by comparing the active shot id per frame), thresholds, output format, and the known-good/known-bad self-test that proves the probe works (e.g. run the motion probe on `SpiderData319` and reproduce the teardown's 81/29/16 counts).
3. Visual review protocol and capture list (named frames and shots), effects-off and effects-on.
4. Lifecycle and robustness tests (interrupts, repeat runs, missing assets, lease conflict, scale variants, frame-rate variance).
5. Accessibility and settings tests.
6. The lead's Play checklist (step by step, what to look for, what to record).
7. Evidence pack and build log formats.
8. Final report template and honesty rules (Edit-verified vs Play-verified vs unverified), the owner reminder (Ctrl+S, then Publish).

**Word target:** 10,000–11,000.

**Chapter acceptance:** every section 10 test has a runnable definition or a procedure; every probe has a self-test; the report template distinguishes verification levels.

## 2. Reconciliation (after all chapters and ledgers)

1. Each chapter writer (or one reconciler named by the lead) replaces every `⟂Cn` with the owning chapter's final value and lists the replacements.
2. Each chapter gets its "Ledger adoptions" appendix (02 §6).
3. The lead runs a consistency check across chapters: event times equal to brief 8.1; contact ids and times equal across C2/C3/C4/C5/C8; shot ids and boundaries equal across C1/C4/C5/C6/C8; schema fields equal to C7.
4. Conflicts go to section 11 of the brief; decisions are logged in `build log.md` before Phase C starts.
