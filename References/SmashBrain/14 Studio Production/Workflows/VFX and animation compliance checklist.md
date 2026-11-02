---
title: VFX and animation compliance checklist
tags: [workflow, vfx, animation, checklist]
date: 2026-10-17
---

# VFX and animation compliance checklist

The authoritative pass/fail list for every Smash Universe cutscene. Merged on 2026-10-17 from 612 distilled vault rules (audit files A 114, B 77, C 170, D 91, E 160) plus the Flash, Superman and Bane requirements and the newest owner lines. Where rules overlapped, the strictest version that does not contradict a newer owner line was kept. Replaced rules are listed under [Superseded](#superseded).

**[AUTO]** marks a rule that can be measured from the baked cutscene data (`Blender/<Hero>/out/<Hero>Cine<NNN>.lua`: 30 fps root and joint rows, camera rows, events, subtitles). The metrics and thresholds are in [auto_checks.md](Compliance/auto_checks.md). An [AUTO] pass is required but never enough: visual acceptance still follows PROCESS-05 and [Reference-first creation and visual acceptance](Reference-first%20creation%20and%20visual%20acceptance.md). This note is guidance. It does not authorize live edits.

**How to audit a cutscene:** owner hard rules, then the [AUTO] checker, then an effects-off frame review of ANIM, TIMING and CAMERA, then VFX and LIGHT with effects on, then CLEANUP runtime tests, then PROCESS evidence. Record every id as pass, fail or not run, with the evidence path.

| Section | Rules | [AUTO] |
|---|---|---|
| Owner hard rules | 14 | (via ANIM/TIMING) |
| ANIM | 43 | 23 |
| TIMING | 20 | 8 |
| CAMERA | 28 | 11 |
| VFX | 44 | 1 |
| LIGHT | 10 | 0 |
| CLEANUP | 19 | 0 |
| PROCESS | 12 | 0 |
| **Total** | **190** | **43** |

**Source keys.** Rule ids A-, B-, C-, D-, E- and F- point to `14 Studio Production/Workflows/Compliance/rules_A_workflows.md` (copies of `Blender/_audit/`), `rules_B_knowledge.md`, `rules_C_r6_nonmesh.md`, `rules_D_atlas.md`, `rules_E_research.md` and `rules_F_heroes.md`. Each id there lists its full vault note path. Note keys below are relative to `SmashBrain/` unless marked:
OP = [Owner preferences](../../99%20Vault%20Administration/Rules/Owner%20preferences.md) · CK = [R6 crouches and kicks owner standard](../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md) · CB = `Blender/CUTSCENE_BRIEF.md` · RF = [Reference-first workflow](Reference-first%20creation%20and%20visual%20acceptance.md) · RI = [Rules](../../99%20Vault%20Administration/Rules/INDEX.md) · CM = [Cinematic master prompt](../../01%20Cutscenes/Production%20Guides/Cinematic%20master%20prompt.md) · VD/AD = [VFX](../../03%20VFX/Production%20Guides/VFX%20deep%20dive.md) / [Animation](../../02%20R6%20Animation/Production%20Guides/Animation%20deep%20dive.md) deep dive · CR = [Cutscene and VFX references](../../91%20Shared%20References/Reference%20Collections/Cutscene%20and%20VFX%20references.md) · R6/ = [R6 Animation and Non-mesh VFX](../../90%20Research%20Archive/Campaigns/R6%20Animation%20and%20Non-mesh%20VFX%202026-10-17/INDEX.md) (PD = its R6 production directive) · NM/ = [Non-mesh VFX Production](../../03%20VFX/Non-mesh%20Production/INDEX.md) · AT/ = [Cinematic VFX Atlas](../../90%20Research%20Archive/Campaigns/Cinematic%20VFX%20Atlas%202026-10-15/INDEX.md) · KA/KV/KC = [Knowledge](../Knowledge/Development/INDEX.md) Animation and rigging / VFX production / Cinematography · IR/ = [Intensive Research](../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/INDEX.md) · DA/ = [Deep Archive studies](../../90%20Research%20Archive/Campaigns/Deep%20Archive/Studies/INDEX.md) · QE/ = [Quality Expansion](../../90%20Research%20Archive/Campaigns/Quality%20Expansion/INDEX.md) · EA/ES/EE = [Encyclopedia](../../90%20Research%20Archive/Campaigns/Roblox%20Development%20Encyclopedia%202026-10-17/INDEX.md) Animation Research / Spatial Non-mesh VFX / Engineering Recipes.

---

## Owner hard rules

Newest owner lines, intent kept verbatim. They override everything below.

- **O-01** (2026-10-17) "Non-mesh 3D VFX for everything except Green Lantern": every effect layer (energy, light, fire, smoke, dust, sparks, streaks, auras, beams, rings, shockwaves, impact stars) is a ParticleEmitter, Beam, Trail or flipbook with a real 3D origin, depth, direction and phase timing.
  Check: code: grep each FX module for Part/MeshPart/SpecialMesh/Neon/ForceField instances doing an effect job; each one must be a GL construct or an O-02 object. Sources: OP 2026-10-17; CB "Owner rules 2026-10-17".
- **O-02** (2026-10-17) Only Green Lantern's constructs and solid physical objects (props, weapons, costume pieces, sets, debris chunks) stay meshes. Energy rings, sheaths, flashes and shock rings are effects, so they are non-mesh.
  Check: code: the VFX-01 layer table justifies every mesh as GL construct or physical object. Sources: OP 2026-10-17; CB.
- **O-03** (2026-10-17) Crouches drop the root and pitch the leg up into the torso so it reads as a bent knee. No splits, no sideways splay, and feet stay planted about hip width apart.
  Check: [AUTO] ANIM-10, ANIM-11; frame: compare with the owner's reference image in CK. Sources: OP 2026-10-17; CK; CB.
- **O-04** (2026-10-17) Kicks are whole-body with anticipation: weight shift, torso coil and knee chamber, then a 3-6 frame strike with hip/torso rotation, counter-lean, support-foot pivot and opposite arm swing, a 2-frame contact, and a 0.2-0.4 s recovery. Never a lone leg raise.
  Check: [AUTO] ANIM-12, ANIM-13; frame: every kick at normal speed. Sources: OP 2026-10-17; CK; CB.
- **O-05** (2026-10-17) "Follow each and every VFX note and each and every animation note": audit every live cutscene against this checklist (Flash, Superman and Bane first), fix every failure, and show evidence.
  Check: an audit table per cutscene with every id as pass, fail or not run, plus evidence paths. Sources: OP 2026-10-17.
- **O-06** (2026-10-17) Green Lantern has no green outline. He gets a green aura instead, built from non-mesh layers.
  Check: code: no Highlight outline on GL, and aura emitters are present (VFX-31). Sources: OP 2026-10-17.
- **O-07** (2026-10-16) No twitchy movement, no improper footwork, and nothing too fast to grasp: no pops, planted feet never slide, key poses are held, big moves get anticipation and settle, and several actions are never crammed into a blink.
  Check: [AUTO] ANIM-01 to ANIM-05, TIMING-05, TIMING-06, then normal-speed review. Sources: OP 2026-10-16; CB owner feedback.
- **O-08** (2026-10-16) Claude must learn from Obsidian and look at the actual footage and images for every visual creation, use rigid-R6 body mechanics and non-mesh effects, and never claim perfection.
  Check: PROCESS-01, PROCESS-05. Sources: OP 2026-10-16 (R6 block); RF; project CLAUDE.md.
- **O-09** (2026-10-16) "Direct everything extremely well, make sure animation is fluid": every queued cutscene runs about 40 s.
  Check: [AUTO] TIMING-01. Sources: OP 2026-10-16.
- **O-10** (2026-10-13, 2026-10-16) Combat is fast and punchy ("boom boom bam"). Short beats and hit-stops replace slow motion, and the final punch is never slowed.
  Check: [AUTO] TIMING-03, TIMING-04. Sources: OP 2026-10-11 (Spider197), 2026-10-13, 2026-10-16 (Flash).
- **O-11** (2026-10-12) Only G abilities stun, knock down, anchor or input-lock. Cutscene staging, hit-stops, effects and markers never add control denial.
  Check: code: grep non-G paths for Anchored, WalkSpeed=0, PlatformStand, ragdoll, input sinks and AlignPosition on opponents. Sources: OP 2026-10-12; A-028, B-044, C-169, D-001, E-147.
- **O-12** (2026-10-11) Subtitles are plain white text, with movie-style black letterbox bars.
  Check: code: subtitle TextColor3 is white, and letterbox frames show during playback. Sources: OP 2026-10-11; A-090.
- **O-13** (2026-10-10) Colours match the element and hero. No blinding white, no heavy bloom, nothing that blocks the screen, and craters and cracks clear fast.
  Check: LIGHT-01, LIGHT-02, VFX-24, CLEANUP-01. Sources: OP 2026-10-10; A-049, A-091, A-098.
- **O-14** (2026-10-10 to 2026-10-16) Approved work stays approved: Loco190 locomotion, the approved sprint clips, Theme089/Inked Steel UI and approved cutscene timings. Every cutscene is original to its hero, and research notes alone never authorize live edits.
  Check: diff locomotion/UI assets; beat structures differ per hero. Sources: OP 2026-10-10, 2026-10-11, 2026-10-12, 2026-10-16; A-023, A-113, A-114, C-012, C-141; RF.

---

## ANIM

- **ANIM-01** [AUTO] No HRP or R6 joint turns more than 30° (geodesic) between consecutive 30 fps frames, except on the 1-2 contact frames of a strike, the climax hit-stop catch-up and declared cuts.
  Check: data: per-frame geodesic step of the HRP and the 6 joints; watch every flagged interval at normal speed (a pass is not visual approval). Sources: A-001, C-042, F-Flash-20, F-Bane-08 · CB owner feedback + R6 block.
- **ANIM-02** [AUTO] No joint makes a single-frame jitter (a step of more than 8° out that comes straight back on the next frame).
  Check: data. Sources: A-001, C-030 · CB; R6/Mechanics 03.
- **ANIM-03** [AUTO] Euler rows stay continuous (no raw channel jump over 180° except authored spins), and every spin keeps its intended direction and total signed travel, encoded with intermediate samples so it never takes the short way round.
  Check: data: channel jumps; for each spin run, a constant yaw-step sign and the summed travel against the declared intent. Sources: B-020, C-048, C-S04, F-Flash-21, F-Superman-08 · CB interpolation and spin caveat; EA/07.
- **ANIM-04** [AUTO] No actor (caster, target or extra R6 actor) pops or teleports on screen: no one-frame translation kick, and no root jump that breaks from its neighbouring frames unless it is on a declared cut or dash. Formation arrivals travel with lean, deceleration and settle.
  Check: data: root step over 0.25 studs and over 3× the neighbour mean; root step over 4 studs and over 3× neighbours while visible and not on a cut or dash. Sources: A-024, C-027, D-015, E-019 · OP 2026-10-16 (GL Corps).
- **ANIM-05** [AUTO] A planted foot never slides: its sole centre moves at most 0.05 studs per frame and drifts at most 0.10 studs in total (or a declared shot tolerance) over the whole support interval. Drift is measured in world space on static ground and in the platform's frame on moving supports.
  Check: data: per-frame and accumulated sole drift per plant from bottom-face witnesses; frame: side view over a ground grid. Sources: A-002, B-014, C-014 to C-017, C-S02, E-004, F-Flash-17, F-Bane-09 · OP 2026-10-16; CB footwork; R6/Mechanics 02.
- **ANIM-06** [AUTO] No leg block dips below the ground: its lowest bottom corner stays at or above ground minus 0.05 studs on every visible frame of a grounded set. This includes swinging legs, kneels and landings (subtract torso lean from leg angles).
  Check: data: lowest of the 4 bottom corners against the set's ground height. Sources: C-015, E-026, F-Flash-19 · CB Invincible279 lessons.
- **ANIM-07** [AUTO] Feet never hover: a standing actor that is not airborne always has at least one leg corner within 0.06 studs of the ground.
  Check: data: flag runs of 6+ frames where root vertical speed is under 0.02 studs/frame, the torso is upright, and both legs are 0.10-1.0 studs above ground outside declared airborne intervals. Sources: A-014, B-019, E-004, E-026.
- **ANIM-08** [AUTO] Body poses are continuous across camera cuts within one set: no joint step over 30° and no root jump over 1 stud on a cut frame unless a time jump is declared.
  Check: data: joint and root steps on cut frames (existing checkers exempt cut frames entirely). Sources: A-022, B-051, C-027, C-075, E-019.
- **ANIM-09** [AUTO] Every step has a purpose and a lift-move-plant arc, and every turn pivots on a declared sole corner or uses a repositioning step. No scraping, skating, pedalling or rotating on two locked feet.
  Check: data: any foot transfer over 0.3 studs lifts its lowest corner at least 0.15 studs; no double-support frame with root yaw over 3°/frame; the ledger names each step's purpose. Sources: C-018 to C-020, E-005, E-041, F-Bane-09, F-Flash-18 · CB footwork.
- **ANIM-10** [AUTO] When the root is more than 0.6 studs below standing height, each leg's sideways hip roll is 20° or less. The drop comes from lowering the root and pitching the hip forward or back, so the leg block tucks into the torso and reads as a bent knee, never the splits.
  Check: data: on crouch frames (root below ground + 3×scale − 0.6, torso upright, a foot planted), the lateral component of each leg axis in torso space is at most sin 20°; frame: compare with the owner reference image. Sources: OP 2026-10-17; CK crouches; CB owner rules 2026-10-17.
- **ANIM-11** [AUTO] During a crouch both feet stay planted under the hips, about hip width apart, and do not slide.
  Check: data: both legs planted, sole separation along the torso's right axis 0.6-2.0 studs × scale, and ANIM-05 drift. Sources: OP 2026-10-17; CK.
- **ANIM-12** [AUTO] Every kick moves the whole body. In the 0.3 s before contact, root yaw or torso pitch changes by 15° or more (30-90° of yaw for roundhouse and spinning kicks), the torso counter-leans, the arms swing opposite, and the support foot pivots in place with under 0.05 studs/frame of slide. A kick whose only large rotation is the hip fails.
  Check: data: per kick, the yaw and pitch ranges over frames c−9 to c and the planted support-foot slide; frame: every kick at normal speed. Sources: OP 2026-10-17; CK kicks; CB owner rules 2026-10-17.
- **ANIM-13** [AUTO] Every kick has 0.15-0.3 s of anticipation (weight shift, torso coil, knee chamber), a 3-6 frame strike, a 2-frame contact hold on the struck point, and a 0.2-0.4 s recovery to a planned foot placement, never snapping back to idle.
  Check: data: strike run length, chamber rotation before it, foot hold over frames c to c+1, and the frames until the kicking foot is planted again. Sources: CK; CB.
- **ANIM-14** [AUTO] Every strike carries a line of action through the hips and chest. The torso or root commits toward the target before contact (the arm never travels with a frozen torso), one mass leads and the others arrive later, and the follow-through leaves on a different path from the approach.
  Check: data: torso world rotation of at least 8° (or a root lunge of at least 0.5 studs) over frames c−8 to c for each single strike; Neck, RootJoint and shoulder key times differ. Sources: B-007, E-014 to E-016, F-Bane-03, F-Superman-05.
- **ANIM-15** [AUTO] At every contact event, the striking limb end (or weapon or prop tip) meets the nearest point of the target's surface at full reach, between 0.02 studs inside and 0.10 studs outside, and never passes through the body. Spacing is fixed in the choreography against the measured target bounds, never by a body-separation pass.
  Check: data: signed distance from the declared striking point to the target's part boxes at the contact frame; frame: shot camera plus one side angle. Sources: A-012, A-029, B-018, B-019, C-025, E-013, F-Flash-16 · CB (BP271 line).
- **ANIM-16** [AUTO] The target reacts after contact, never before: within 2 frames of contact (plus any hit-stop), along the force direction, with the upper body moving before the pelvis and feet.
  Check: data: target reaction onset frame against the contact frame, dot(displacement, strike direction) > 0, and torso onset no later than root onset. Sources: A-013, B-051, C-026, D-023, E-018, F-Flash-12, F-Flash-24.
- **ANIM-17** [AUTO] Outside declared grapples and holds, no limb passes through its own torso or another actor's body, including between keys. Clipping is classified by cause (pose path, rig, grip, root) and fixed in the choreography, not hidden by the camera.
  Check: data: hand points at most 0.2 studs inside the actor's own torso box; limb ends and torso corners at most 0.10 studs inside the other actor's part boxes; frame: worst frames. Sources: A-020, C-009, E-013, E-044.
- **ANIM-18** [AUTO] While a grip, carry or hold lasts, the hand-to-prop or hand-to-target contact point stays within 0.10 studs of its starting offset, grip changes are keyed as visible actions, and the carrier's pelvis, chest, feet and arms adjust to the load.
  Check: data: contact drift over declared hold intervals; frame: grip from the shot camera and a side view. Sources: A-018, B-017, E-009, E-012, E-030, F-Bane-04, F-Bane-13, F-Superman-09.
- **ANIM-19** [AUTO] Each prop or weapon has one motion owner at every beat. At each handoff (throw, catch, placement, release to world) its world position and orientation stay continuous across the frames before, at and after, and on release it continues the body's motion.
  Check: data: prop track (for example slab rows) translation and rotation step at the handoff at most 2× its neighbours; code: one writer per prop. Sources: B-017, C-029, E-010, E-011, F-Bane-13.
- **ANIM-20** [AUTO] A travelling body never translates in a frozen pose. Flights, dashes, swings and arrivals carry lean, banking and torso-hip connection, are led by the chest or shoulder with the head aimed along travel, and end in a braking pose.
  Check: data: no run of 10+ frames with root speed over 0.5 studs/frame and every joint step under 0.5°; frame: travel at normal speed. Sources: D-025, D-029, D-030, E-035, E-036, F-Superman-11, F-Flash-23.
- **ANIM-21** [AUTO] Held poses carry only small purposeful life (breathing, gaze, a weight shift). No per-frame noise, no tremor (about 9-17 Hz buzz), and no random arm cycles.
  Check: data: per joint, flag 4+ velocity sign reversals of at least 0.3° inside a 15-frame window whose total range is 8° or less; frame: holds. Sources: C-058, E-027, F-Superman-13, F-Bane-07 · CB (no jitter to keep moving).
- **ANIM-22** [AUTO] The final pose shows clear support, readable hands, asymmetry and a deliberate eyeline. It is held for at least 1 s before cover with subtle settle, neither frozen nor popping to idle.
  Check: data: over the last 1 s before cover, max joint step 3°/frame, root at most 0.05 studs/frame, and at least 1° of total joint motion. Sources: A-027, E-111, F-Superman-27.
- **ANIM-23** [AUTO] Clean curves are authored instead of runtime smoothing: no multi-pass smoothing or per-frame rate clamp on joint CFrames, smoothing only inside a diagnosed defect interval, and every approved contact and damage time unchanged after a repair.
  Check: code: grep Choreography/Director for smoothing passes and rate limits; data: event times against the approved baseline (for example `*.pre_fluid`). Sources: A-009, B-008, C-042, C-059, F-Bane-24 · OP 2026-10-11 (Spider197).
- **ANIM-24** Only the joints classic R6 has are animated (Neck, shoulders, hips, RootJoint, HRP). No invented knees, elbows or wrists, no Motor6D translation or scale cheat, and no two-bone IK. Each beat has one written line saying how the reference's articulation maps onto torso aim, shoulder arcs, root height, stance or head.
  Check: code: no joint translation writes or elbow/knee lookups; notes: adaptation sheet. Sources: A-004, C-001, C-002, C-005, E-021 · RF; CB R6 block; R6/Mechanics 01.
- **ANIM-25** Every actor has a contact ledger covering the whole clip before the root moves. Per interval it lists start and end seconds, left and right foot state (support, double, pivot, skid, airborne, released), the root-travel owner, torso direction, action, handoff, contact priority and recovery destination.
  Check: files: ledger beside the cutscene data, matching the keyed contacts. Sources: A-003, B-013, C-013, C-019, E-008 · RF step 5; R6/Mechanics 02.
- **ANIM-26** Each action has five distinct silhouette poses (ready, loaded, committed, contact, recovery) that clearly differ from their neighbours. Each pose names its force direction, support leg, attention target, and a purposeful off-arm and head.
  Check: data: key-pose joint diff; frame: flat-black pose sheet from the front, the side and the shot camera, at thumbnail size. Sources: A-015, C-006, C-008, E-002, E-003 · R6/Pose-to-pose.
- **ANIM-27** Body action, contact and direction read with effects, shake, glow, face decals and sound all off, from the real shot camera, at gameplay distance, on the dressed hero (accessories, scale, costume).
  Check: frame: effects-off, shake-off capture of each key pose and contact on the real model. Sources: A-011, B-077, C-007, C-010, C-011, D-009, E-028, E-038.
- **ANIM-28** Two-actor beats are blocked in one scene, at one scale, around a shared staging origin with explicit offsets. Both rigs are keyed on the same contact frames with mutual gaze, and aerial carries keep an explicit grip relation.
  Check: data: both actors derive from one anchor and share contact frames. Sources: B-018, C-044, D-024, E-019.
- **ANIM-29** A weapon tip is tracked as its own path. It never loops, kinks or passes through the wielder or the floor, it reaches its marked contact region, and it travels visibly across the screen in its shot (never straight down the lens).
  Check: data/frame: sampled tip path and its projected travel near contact. Sources: A-017, B-025, B-026, E-013.
- **ANIM-30** Each joint, the root and each prop has exactly one writer. Baked root travel is never also moved by a Director PivotTo/CFrame, procedural offsets compose onto a fresh base in PreSimulation, and no second controller fights the Animator.
  Check: code: ownership table; grep PivotTo/CFrame/Transform writes on actors with baked keys; measured travel matches the intended travel. Sources: A-005, B-015, C-033 to C-036, C-050, C-S06, E-010.
- **ANIM-31** Combos change intention (path, height, rhythm), and each blow starts from the previous blow's ending stance. Barrages keep one stable base with a few chosen accents, without stepping on every hit or vibrating every limb.
  Check: data: each strike's start pose against the previous end pose; frame: effects-off barrage. Sources: A-015, C-021, C-022, F-Flash-13.
- **ANIM-32** Airborne actions have a launch direction, path, orientation, landing and recovery. Takeoff happens when the root rises, flight never reverses or floats without a motivating action, and landings start from the incoming velocity, with one limb making first contact, staggered compression and a settle over the support.
  Check: data: root path and landing frames; frame: low side view. Sources: A-021, C-023, D-030, E-006, E-007.
- **ANIM-33** Recovery keeps weight: contact, compression, then settle or redirect, with no abrupt upright reset. Heavy heroes get longer preparation and visible settling, agile heroes get cleaner redirects, and no two heroes share identical recoil.
  Check: frame: recovery at normal speed; data: settle durations per hero. Sources: A-014, A-016, C-069, D-026, E-001.
- **ANIM-34** Secondary motion (capes, hair, straps, tubes) lags the body with bounded overshoot and settles by an explicit deadline before the next readable pose. Each part has one spring owner, and it never passes through the body or covers the face, hands or contact.
  Check: frame: direction changes and contacts; code: one writer per accessory. Sources: A-019, B-012, D-027, E-016, F-Superman-15, F-Bane-15.
- **ANIM-35** Before a summoned, cast or distant effect, the actor shows the causal link (gaze, pointing hand, facing). Hand casts start from a readable open palm and release on the silhouette change, the casting arm stays clear of torso and cape, and telekinetic objects move on the gesture key.
  Check: frame: no-effects pose pass; data: release marker on the gesture key. Sources: D-028, D-038, E-022, E-029.
- **ANIM-36** Mechanical parts rotate about real pivots. Transformations keep a continuous identity for each major piece with no snap on the reveal frame, and emerging objects meet the floor and open around shared hinges with staggered starts.
  Check: frame: pivots at the extremes; data: CFrames before and after the bright transition. Sources: E-031, E-032, E-033.
- **ANIM-37** Clones, ensembles and extra actors each get a job, lane, height, facing and offset timing (no synchronized identical loops, no evenly spaced identical circles). With three or more active actors, only one primary actor starts a new attention-grabbing move during a decisive beat.
  Check: data: start offsets and poses differ; role/time matrix. Sources: D-036, E-020, E-034.
- **ANIM-38** Blends preserve contact poses (fade-out starts after full extension) and match the support-foot phase. Fades are never lengthened to hide a discontinuity, upper-body actions key no legs, and loops match pose and velocity at the seam.
  Check: code: Play/Stop fade values; frame: entry from each real predecessor. Sources: B-022, B-023, C-040, C-067, E-024.
- **ANIM-39** Approved locomotion (the Loco190 walk/run, speedster runs, and the BlenderClips178 sprint baked into Flash) is never edited or replaced as a side effect of cutscene work, and the reverted animation199 is never reapplied.
  Check: diff locomotion assets and IDs before and after. Sources: A-023, B-024, C-012, F-Flash-03 · OP 2026-10-10.
- **ANIM-40** Animation tracks load once per Animator, keyed by character generation. They never replay while already playing, Length is read only after loading, IK is disabled with Enabled rather than Weight 0, each priority is justified per joint (no blanket Action4 or StopAll), and NPC or dummy tracks play on the server.
  Check: code. Sources: C-028, C-037 to C-039, C-041, C-149, C-167, C-S05, C-S08, E-025.
- **ANIM-41** Blender bakes use visual keying on a copy. The authoring file, the export copy and the runtime animation stay separate, and the bake is compared with the source at anticipation, contact, recovery and between keys, using sole and grip witnesses.
  Check: files: comparison artifact with max pose and contact error. Sources: B-069, C-045 to C-047, C-052, E-037.
- **ANIM-42** Every export path change is proven with a short witness round trip (neutral, raise right hand, head left, a known root distance) and an export receipt (versions, fps, scale, axes, range, root policy) before long clips. Key reduction happens only after that, judged by contact error.
  Check: files: receipt and witness import. Sources: A-025, B-070 to B-072, C-049, C-051, C-053, C-054, E-047.
- **ANIM-43** Each hero stays the in-game Roblox block character in its chosen version. Status and intent come through posture, head turn, weight and timing rather than face microdetail, and each hero has its own signature motion instead of a shared reveal-charge-attack-pose structure.
  Check: frame: grayscale silhouette pass beside neighbouring heroes. Sources: A-026, B-027, D-009, D-010, E-072.

---

## TIMING

- **TIMING-01** [AUTO] A queued cutscene runs about 40 s (1200 frames at 30 fps) with cover at 39.5 s, unless its contract says otherwise (Flash v254: 32 s, cover 31.6). Extra length comes from meaningful beats, not slowed movement.
  Check: data: frames/fps and the cover event. Sources: A-078, D-004, F-Superman-03 · OP 2026-10-16; CB.
- **TIMING-02** [AUTO] Exactly one damage event exists (the climax `contact`) and it matches the server DamageAt. Every other hit is presentation only.
  Check: data: a single `contact` event; code: DamageAt in UltimateConfig/Director. Sources: A-080, F-Flash-01, F-Superman-01, F-Bane-01 · CB.
- **TIMING-03** [AUTO] The climax contact plays at full speed: a hit-stop of at most 2 frames, no slowed approach, and no time-scale change around it.
  Check: data: frozen-pose frames after contact at most 2, and striking-limb speed not decaying over the 6 frames before contact; code: no AdjustSpeed or time scale near contact. Sources: A-082, D-012, F-Flash-02, F-Superman-02 · OP 2026-10-16 (Flash); CB.
- **TIMING-04** [AUTO] Slow motion totals at most 1 s per cutscene. It is declared, it never touches the final punch, and when used it maps animation, camera, particle TimeScale, cues and trails through one time transform.
  Check: data: declared slow-motion intervals; code: AdjustSpeed with matching TimeScale. Sources: A-082, A-083, C-064 · OP 2026-10-11/13/16; CB.
- **TIMING-05** [AUTO] At most one major action happens per 0.5 s, with each barrage counted as one deliberate group.
  Check: data: gaps of at least 0.5 s between declared major actions and single strikes. Sources: A-006, F-Flash-13 · OP 2026-10-16; CB readability.
- **TIMING-06** [AUTO] Every single strike has at least 4 frames of anticipation, a 4-8 frame strike (rush or barrage hits 2-3, kicks 3-6) and at least 6 frames of settle before the next action. Big moves get 0.3-0.6 s, and anticipation starts in the first frames after the cue and points along the true attack direction.
  Check: data: strike start from striking-point speed, the pose change before it, and the gap to the next event. Sources: A-007, A-008, B-007, E-042, F-Bane-02 (superseded value) · CB; CK.
- **TIMING-07** [AUTO] No unmotivated dead holds: no stretch longer than 0.5 s where both actors and the camera are static, unless it is a declared anticipation, tension beat, scale reveal or final hold. No jitter is added just to keep things moving.
  Check: data: static runs of 15+ frames against declared holds. Sources: B-006, D-004, F-Bane-14 · OP 2026-10-11 (Spider197); CB.
- **TIMING-08** [AUTO] Subtitles never overlap, end before cover, show only the words actually played, and end with interrupted audio. Voice lines never overlap and are placed by role (a warning before commitment, a remark after the consequence).
  Check: data: subtitle order and overlap; code: interrupt path. Sources: A-090, E-132, E-133 · OP 2026-10-11; F subtitle lines.
- **TIMING-09** Each action reads as preparation, commitment, contact, consequence and recovery, with unequal phase lengths. Rhythm comes from contrast between purposeful holds and fast transitions, never uniform easing on every key.
  Check: data: beat sheet, with easing that varies per interval; frame: normal speed. Sources: A-010, C-056, C-057, E-001, E-017, E-126, E-127.
- **TIMING-10** The biggest release is preceded by a brief held anticipation or quieter interval (about 0.15-0.3 s, with lower emitter count and brightness).
  Check: data/code: a hold and an emitter drop before the release marker. Sources: A-084, E-054 · CR.
- **TIMING-11** One beat table with shared event IDs drives the Director, Choreography, FX, camera and sound. Contact VFX and audio fire from named cues, never from hard-coded delays copied from older versions.
  Check: code: grep for duplicated literal contact times and wait-then-Emit patterns. Sources: A-079, A-088, B-001, D-043, E-124.
- **TIMING-12** All runtime timing samples one scene clock in elapsed seconds (no per-frame increments, accumulated deltas or chained task.wait). Cues fire on interval crossing, and every duration states seconds, frames and fps.
  Check: code: RenderStepped handlers and cue dispatch; data: event units. Sources: B-009, C-055, C-060 to C-063, D-049, E-125.
- **TIMING-13** AuthoredToReal is applied once, and retimes are phase-specific (never a lone AdjustSpeed over a whole action). Every dependent cue is re-checked after a retime, and the animation or damage time is never moved to suit one slow effect.
  Check: code: AuthoredToReal use; data: event map after retime. Sources: A-081, B-002, B-004, C-059, D-044, E-039.
- **TIMING-14** A hit-stop has an explicit contract (start, end, which layers hold or continue) and touches only presentation clocks. It is added only after the raw motion reads (compare on and off), and it never freezes, anchors or input-locks a live player.
  Check: code; frame: on/off comparison. Sources: C-065, C-066, E-147.
- **TIMING-15** Effect layers use staggered envelopes: a fast contact sparkle, the contour just after, smoke later and longer. Flashes last 2-3 frames at 30 fps, no long fade-in makes the hit late, and the owner's glow ends before the world residue.
  Check: code: per-layer start and duration data. Sources: A-086, A-087, B-011, D-046, E-050 · CR (flash line).
- **TIMING-16** The contact burst, the impact sound transient and the contact pose land on the same frame (±1): never before the striker arrives, never after the target starts reacting.
  Check: code: emit time against the contact event; frame: step through the contact. Sources: B-002, D-043, E-055.
- **TIMING-17** Each ultimate has a one-sentence premise whose beats are visible verbs, and fills its length with distinct chapters (commitment, strategy, change of scale or place, resolution). Density is measured in meaningful events rather than cuts, preludes stay short, and humour stays out of the contact interval.
  Check: data: premise and chapter table; frame: after a silent viewing, a reviewer can recount the events. Sources: D-002, D-004, D-005, D-011, E-128.
- **TIMING-18** Each escalation beat changes the problem (reach, coordination, specificity, consequence) while keeping an anchor, and every payoff echoes a setup that was visibly on screen earlier.
  Check: data: before/after cards and setup/payoff pairs. Sources: D-003, D-008.
- **TIMING-19** Charges lead with one variable, stay bounded during holds, and fire no release effect before the commitment gesture. They run ordered phases (connection, accumulation, release decision, delivery) that do not all pulse together.
  Check: data: phase markers against the gesture key. Sources: D-016, D-048.
- **TIMING-20** Animation markers and cutscene cues are presentation only. They never apply damage or state, never fire twice or after an interruption, and late callbacks check that their presentation is still current.
  Check: code: marker callbacks; cancel just before and after each cue. Sources: A-106, B-068, C-170, E-129.

---

## CAMERA

- **CAMERA-01** [AUTO] The lens is never inside an actor, the ground or a declared solid (such as Superman's Earth), and its swept path clears the real set geometry (manifest boxes don't count).
  Check: data: lens at least 0.3 studs outside every visible actor part box and at least 0.3 studs above the ground; code/frame: sweep against real geometry. Sources: A-060, B-055, E-102, E-107, F-Superman-24, F-Bane-23 · CB.
- **CAMERA-02** [AUTO] Inside a shot the camera has no one-frame jump, horizon flip, unmotivated roll or look-at singularity: aim turns at most 4°/frame, roll at most 5°/frame, the aim stays at least 10° from straight up or down, and establishing shots keep roll at 0.
  Check: data: camera rows per shot. Sources: A-061, B-056, E-108.
- **CAMERA-03** [AUTO] Within a shot, camera paths are continuous and time-based (no repeated start-stop; linear for constant-speed moves). Hard cuts are discrete events and are never interpolated across.
  Check: data: lens acceleration at most 0.06 studs/frame² outside shake windows, and no in-between "fly-through" frame. Sources: A-063, A-S04, B-010.
- **CAMERA-04** [AUTO] Screen direction holds across cuts: the attacker's and target's left/right order does not flip unless the crossing is shown or re-established with a neutral or wide shot.
  Check: data: project both actors on the frames on each side of every cut. Sources: A-062, B-050, C-075, E-100.
- **CAMERA-05** [AUTO] Match cuts and transitions keep the focal point's screen position and travel direction, never reverse motion, and are not covered by a flash.
  Check: data: declared match cuts, with projected subject position and velocity. Sources: D-013, D-032, F-Flash-05, F-Flash-06.
- **CAMERA-06** [AUTO] Field of view is a deliberate value per shot (no frantic zoom pulses or uncontrolled jumps). Blender lenses are converted to Roblox vertical FOV, and close wide-angle lenses never distort hero proportions.
  Check: data: vertical FOV 20-90°, step at most 1.5°/frame, no zoom oscillation; files: lens conversion. Sources: A-064, B-057, B-058, E-108.
- **CAMERA-07** [AUTO] Shake is one short directional impulse per impact. It starts on the contact frame and decays within 0.25-0.4 s. It never anticipates the hit, never runs through the next beat, never buzzes on every hit, and never appears in establishing or final-hold shots.
  Check: data: lens-acceleration and aim-step spikes must fall within 12 frames after a contact; code: runtime shake parameters (for example Flash's 8 Hz push). Sources: A-067, A-068, D-035, E-121, F-Flash-31, F-Superman-26, F-Bane-21 · CB.
- **CAMERA-08** [AUTO] Orbits have a motivated start and end, reveal something, prefer partial arcs, are authored with an explicit angle parameter, and never make a large yaw during a busy impact.
  Check: data: per-shot azimuth at most 360°, and at most 3°/frame around contacts; code: angle variable. Sources: A-073, B-060, E-103, E-104, E-119.
- **CAMERA-09** [AUTO] Every contact reads in one clean shot: no cut within 3 frames of it, the camera has settled on the contact region just before it, and the contact point and target torso sit inside the letterbox- and subtitle-safe frame.
  Check: data: cuts against contacts, aim and lens speed over frames c−3 to c, and the projected contact position. Sources: A-074, B-054, D-034, E-120, F-Superman-25, F-Bane-22 · CB.
- **CAMERA-10** [AUTO] The hero is framed meaningfully: never tiny and centred outside declared scale shots, and about 40% of frame height (a guideline) in non-scale shots.
  Check: data: projected caster height per shot. Sources: A-076 · CR.
- **CAMERA-11** [AUTO] One dominant camera change per beat: never orbit, roll, zoom and retarget at once, and camera acceleration does not pile onto body acceleration, blur and a lens change.
  Check: data: concurrent change flags per frame. Sources: E-105.
- **CAMERA-12** Every shot has a contract (subject, purpose and new fact, action vector, start and end composition, path, look target, FOV, transition, duration). Adjacent shots never share a purpose, and shots shorten as tension rises.
  Check: data: shot table. Sources: A-059, A-085, B-005, D-031, E-099.
- **CAMERA-13** Cameras, actors, contact markers and effect anchors all derive from one stable stage transform. The camera is not welded to a rotating root for the whole scene, and follow targets blend.
  Check: code. Sources: A-065, C-044.
- **CAMERA-14** One camera writer per frame composes the base path and the shake in a documented order: BindToRenderStep after Camera priority, CameraType Scriptable, the current Camera API, no deprecated helpers.
  Check: code: a single writer. Sources: A-066, A-070, C-071, E-114.
- **CAMERA-15** Shake is a separate, toggleable layer added last. The scene reads with CameraShake off and ReducedFlashes on, shake is never the only evidence of a hit, and offsets decay to exactly 0 without redirecting aim.
  Check: code; frame: shake off and on. Sources: A-069, C-071, D-035, E-106, E-121.
- **CAMERA-16** Shots use three scale levels, with the widest view reserved for the biggest escalation. Scale changes keep a followable anchor, giant forms first appear beside a known-scale witness, and street-to-space jumps include a bridge view.
  Check: frame: shot strip. Sources: A-071, B-059, D-037, E-109, E-110.
- **CAMERA-17** Speed reads through foreground parallax and passing landmarks: the camera tracks a runner only partially and keeps one stable landmark for orientation.
  Check: frame: tracking shots. Sources: A-072, E-116.
- **CAMERA-18** Positions are established before the most complex move, a wide shot with actor, target and effect comes before close inserts, and no more than two close-ups run without a spatial reset.
  Check: data: shot order. Sources: B-060, D-037, E-101.
- **CAMERA-19** At the contact or decisive frame, the contact, face, hands and weapon are unoccluded (no cape, particle mass, foreground prop or overlay). Occlusion wipes come from a visible scene actor and fully cover the frame at every aspect ratio.
  Check: frame: contact keyframe and a narrow-aspect capture. Sources: D-033, E-102, E-118.
- **CAMERA-20** Close-ups aim at a shot-specific target (eyes, chest, fist) with deliberate headroom, and depth of field keeps the subject and both contact parties in focus without hunting.
  Check: data: look targets; frame. Sources: A-077, B-049, B-053.
- **CAMERA-21** Faces, striking hands and travel direction stay inside the action-safe area at 16:9, 4:3 and narrow mobile, with letterbox and two-line subtitles on.
  Check: frame: one capture per aspect. Sources: B-054, D-041, E-108, E-120.
- **CAMERA-22** The ending image is designed first: the strongest composition, showing the consequence with the hero visible, and no stronger image comes earlier. Large reveals use a clue ladder, and a brief readable hold follows the strongest event without ending on full-screen brightness.
  Check: frame: silhouette strip of the major beats. Sources: D-006, D-007, E-111.
- **CAMERA-23** The return to gameplay shows the final image first (no black screen, no whip) and hands back a usable orientation. Camera CFrame and FOV stay continuous, and the cutscene does not end on a full-frame emblem or an extreme close-up.
  Check: data/frame: last cinematic frame against the first gameplay frame. Sources: A-075, D-042, E-112.
- **CAMERA-24** Every shot is also reviewed from a fixed neutral diagnostic camera (and on a static proxy) to expose slides, torso snaps, reversals and roll spikes that the hero camera hides. Freeze the camera before blaming the animation.
  Check: frame: fixed side-view pass. Sources: C-074, E-113.
- **CAMERA-25** Slash and beam peaks are filmed more than 20° away from edge-on, and transformation reveals keep the camera on the body.
  Check: data: look vector against the slash plane. Sources: E-115.
- **CAMERA-26** Camera takeover is limited to the cutscene's participants. Uninvolved players keep their gameplay camera.
  Check: code. Sources: E-122.
- **CAMERA-27** Every surface the cinematic camera sees is finished (no voids, empty skybox or unfinished edges), and remote night or void sets set ClockTime/Atmosphere so Roblox's default daytime sky never shows.
  Check: frame: the full camera path; code: Lighting overrides. Sources: E-123, F-Superman-29, F-Bane-26 · CB (DS272).
- **CAMERA-28** Cuts reveal new information. They never hide feet, skating or missing contact, never repeat the strike extension (a double hit), and never show the receiver reacting before the strike commits.
  Check: frame: step across cuts near contacts. Sources: B-051, B-052, C-075.

---

## VFX

- **VFX-01** Each effect layer's representation is recorded in its layer table and obeys O-01: non-mesh carriers for every effect, meshes only for GL constructs and solid physical objects, and a one-line justification for each mesh.
  Check: code: layer table against the instances. Sources: A-030, B-031, C-082, E-065 · OP 2026-10-17.
- **VFX-02** Effects get spatial depth from separated births, parallax, path-following trails and beams, and layering. No single oversized camera-facing image or screen sticker, and planar sprite stacks sit at deliberate depths inside a declared camera envelope.
  Check: frame: side, oblique and orbit captures. Sources: A-031, C-084, D-068 · OP 2026-10-16.
- **VFX-03** Every layer has a table entry: one job, carrier, coordinate space, orientation, texture, birth trigger, lifetime, colour role, cancellation owner and reduced-tier substitute. No two layers carry the same message.
  Check: code: table linked from the FX module. Sources: B-029, C-083, D-050, D-089, E-049.
- **VFX-04** Each effect has one dominant primary shape that matches its meaning (wedge, ring, shell, column), stated in one adjective-free sentence. It reads in silhouette with glow off at combat distance before secondary layers are added, and any layer whose removal does not reduce clarity is cut.
  Check: frame: peak with secondaries hidden; hide-one-layer test. Sources: A-035, B-030, C-086, C-087, E-048, E-084.
- **VFX-05** Effect phases follow the body through a shared phase sheet: buildup where force gathers, the directional layer along the limb path, contact at the authored contact, and residue that decays before the next action. Aftermath never peaks before contact.
  Check: files: phase sheet against the beat sheet. Sources: A-032, C-101, C-102, D-043.
- **VFX-06** Effects originate at the driving hand, weapon, eyes or muzzle (within about 1 stud, along its axis). Attachments are calibrated in the neutral, anticipation, contact and recovery poses, energy joins use a socket aligned to the palm or surface, and lag is never hidden with counter-offsets or early spawns.
  Check: code: attachment parents and offsets; frame: extreme poses. Sources: C-099, C-106, C-107, D-059, E-056, F-Superman-16.
- **VFX-07** Impacts start at the authored contact location, along the force direction, as a compact asymmetric burst (no radial burst from the root, no symmetric starburst for a directional hit). They fire only on a confirmed hit, a near miss has its own presentation, and the brightest ring sits on the correct depth side.
  Check: data/code: impact position matches the contact witness and is gated on the hit; frame: hit versus miss. Sources: C-100, D-052, D-061, E-061.
- **VFX-08** Big hits get a layered non-mesh impact stack (burst, shockwave, arc, sparks, ground cracks, a brief light). The 2026-10-16 "improve vfx" layers (lock-in flares, dissolve motes, muzzle flashes, beam ripples) appear wherever the beat has those sources.
  Check: code: layers per major impact. Sources: A-033, A-034 · OP 2026-10-16 ("improve vfx"); CR.
- **VFX-09** Bursts are explicit: a disabled emitter with Rate 0 and Emit(n) once per event ID. An emitter is never left Enabled for an approximate time, Emit is never called every render frame, and density never builds up on repeat.
  Check: code: grep Enabled=true/wait patterns and per-frame Emit. Sources: A-038, B-003, C-127, D-082.
- **VFX-10** Each emitter's space is chosen on purpose: body-locked charges and auras follow the hero, dust and impacts stay in world space at the contact, VelocityInheritance is set deliberately, and scripted carriers author their own trajectory.
  Check: code: LockedToPart and VelocityInheritance per layer; frame: move-and-stop test. Sources: A-036, B-032, C-089, C-125, E-090.
- **VFX-11** Particle settings stay within engine limits and intent: a BasePart parent for Sphere/Cylinder shapes, Lifetime above 0, FlipbookFramerate at most 30, LightInfluence and TimeScale within 0-1, LightEmission 0 for dark smoke, WindAffectsDrag only with Drag above 0, a deliberate Orientation mode, and mid-cast edits that account for which particles they affect.
  Check: code: property audit. Sources: A-037, A-039, C-122 to C-126, C-S09.
- **VFX-12** Beams start at the real source attachment and end at a defined target anchor, with the attachment X axes setting the curve, enough segments for the colour keys, a stable core with deliberate endpoint animation, and visibly different source and destination ends. Textures are loaded and their TextureMode behaves when the length changes; Beams carry sustained connections and Trails carry motion history.
  Check: code: attachments, CurveSize, Segments, TextureMode; frame: rotating source, short and long spans. Sources: A-040, B-033, B-034, C-128, C-129, D-071, E-057.
- **VFX-13** Lightning keeps one stable dominant trunk between real endpoints, with sparse, dimmer, shorter-lived branches. It refreshes per pulse from a seed (never fully regenerated every frame) and keeps the face and hands clear.
  Check: code: node generation; frame: flicker at normal speed. Sources: A-041, C-092, C-112, D-058, E-058, F-Flash-26, F-Flash-29.
- **VFX-14** Trails are enabled only during the meaningful sweep or dash (weapon smears 0.1-0.2 s). They span the real striking edge without turning edge-on or crossing the torso, are added only after the swing reads on its own, and are never restyled mid-stroke.
  Check: code: Enabled windows against the beat sheet, attachment parents. Sources: A-042, B-035, C-104, C-105, C-130, E-060.
- **VFX-15** Flipbooks have padded cells, a stable pivot and bounds, a coherent shape story, near-empty first and last frames, OneShot timing tied to Lifetime, and essential peaks that span more than one cell. The art is designed in grayscale first with negative space, and the fallback never shows the whole atlas.
  Check: files: atlas strip; code: FlipbookLayout and Mode. Sources: A-044, B-040, B-041, C-108, C-109, D-072, E-069, E-089.
- **VFX-16** Textures have verified transparent alpha, no painted background, and no text, letters, logos, numbers, links or moderation-risk words. Their provenance is known, and they read at the smallest screen size.
  Check: files: alpha preview and moderation review. Sources: A-055, C-110 · RI moderation; CB.
- **VFX-17** Expanding rings keep radius, band thickness and opacity on separate curves. They are built in a declared plane basis with an ordered opening and closing, never become thick opaque walls, and differ per beat instead of repeating one hoop.
  Check: code: separate curves; frame: side view. Sources: A-045, C-113, F-Superman-17.
- **VFX-18** Directional effects lead with their bright head or tip along the direction of travel, taper from head to tail, scroll their texture with the energy flow, and face their path tangent without collapsing when vertical. Curves use arc-length speed with a zero-length guard, projectiles leave the hand without a jump, and diagonal accents point toward the focal point.
  Check: code: orientation and TextureSpeed sign against velocity; frame: vertical and reversal tests. Sources: A-046, C-098, D-060, E-059, E-088, E-097.
- **VFX-19** Randomness is seeded once per cast. It never owns the primary cue, never follows the spectator's camera, and never recomposes the effect every frame.
  Check: code: math.random inside per-frame loops; frame: several casts all show the cue. Sources: A-047, C-080, C-091, C-093.
- **VFX-20** Negative space around the face, hands, the hand-to-target line and the contact stays clear: radial bursts reserve channels, large shapes keep dark interiors with bright edges, and nearer responses never cover the foreground gesture.
  Check: frame: peak captures in grayscale. Sources: A-048, C-090, D-053, D-063, E-062.
- **VFX-21** [AUTO] Impact bursts and rings are sized for the actual camera distance at contact, so their diameter stays under 60% of frame height and the opponent, direction and danger area stay visible at the peak.
  Check: data plus the FX radius: diameter / (2 × distance × tan(vfov/2)); frame: peak at camera distance. Sources: B-037, E-053, F-Flash-28, F-Bane-20 · CB (size bursts for camera distance).
- **VFX-22** Smoke frames the hit but opens around the contact so the target's torso, hands and direction read again quickly. It never sits densely between camera and target and never starts before the contact cue.
  Check: frame: how long the silhouette stays hidden. Sources: B-036, E-071.
- **VFX-23** Concurrent effects stay distinguishable by structure, and overlapping or stacked transparent layers (two crossing casts, a maximum encounter, stacked shells) never merge into a white fog or an opaque patch.
  Check: frame: overlap captures; code: shell count. Sources: B-038, C-117, E-076, E-098.
- **VFX-24** Colours follow the element and hero with at most three roles (core, contact accent, residue), and impact dust takes the colour of the receiving material. Red/black keeps value separation, and every effect reads on dark, mid, bright and busy backgrounds without darkening the arena or raising global brightness.
  Check: code: Color values; frame: background sheet including Gotham and Metropolis. Sources: A-049, A-051, B-047, C-116, E-064, E-073 · OP 2026-10-10.
- **VFX-25** Hero and material identity come from a grammar of shape, motion and timing, so grayscale captures still tell heroes apart and distinguish fire, smoke, water, frost, sand and acid. No package is recoloured for another hero.
  Check: frame: grouping anonymous grayscale clips by hero. Sources: C-111, D-051, E-072, E-083, E-095.
- **VFX-26** Ground effects come from a raycast at the contact witness (sole, blade, impact point), oriented to the hit normal with a guarded tangent, with the perimeter sampled for large rings. They never float, z-fight or paint through walls, an airborne hit leaves no ring, a missed raycast omits the effect (never spawning it at world zero), and they fire only on real ground events from the ledger.
  Check: code: raycast origin, normal and nil branch; frame: slope and step captures. Sources: A-056, B-042, C-095 to C-097, C-114, D-055, E-066, E-087.
- **VFX-27** Visual reach never exceeds the approved move: rings, trails and beams imply no larger area or range than the hit, and harmless spray reads as spray.
  Check: frame: top-down view against the hit radius. Sources: B-043, C-094, E-067.
- **VFX-28** Residue reads as inactive: dimmer, slightly longer-lived, a different contour or motion, and no re-expansion. Every effect has a designed aftermath with no all-layer pop, smoke breaks up rather than fading uniformly, and dissolves move as a frontier.
  Check: frame: scrub the decay. Sources: B-043, D-046, D-065, D-066, E-068, E-069.
- **VFX-29** Debris and sparks come in velocity families (a few heavy carriers, medium connectors, fine agitation) with ranged speed, size and lifetime biased along the force. Heavy chunks move slower than sparks, debris outlasts the brightest light, and nothing forms a repeating flower pattern.
  Check: code: emitters and ranges per family. Sources: A-054, D-054, E-070, E-071.
- **VFX-30** Afterimages, where a hero still uses them, are sparse pose echoes at decisive silhouettes with the oldest echo fading first. Never a row of equally opaque clones lasting long enough to read as a second character.
  Check: code: echo count and transparency by age. Sources: A-052, D-064, E-091.
- **VFX-31** Auras are non-mesh and have three states: a base with no halo, an activated state, and a brief peak with an explicit start and end. They stay lower contrast than contacts and keep the body and feet readable while moving.
  Check: code: aura enable times. Sources: C-090, E-074 · OP 2026-10-17 (GL aura).
- **VFX-32** Green Lantern constructs (and other permitted meshes) keep a recognisable outer silhouette brighter than their interior lines and follow one construction grammar that links back to the ring gesture. Their anchor stays fixed under recoil, they show forming, stable, struck and collapsing states, and they are smooth and thick, with no facets or open backfaces from any camera angle.
  Check: frame: front, back and grazing captures, plus desaturated state captures. Sources: A-053, B-039, D-018, D-056, E-079, E-093 · OP 2026-10-11 (model style).
- **VFX-33** Shells, shields and portals have a firm rim, a softer inner face and ground contact. They respond to impacts locally, stay readable from inside, open by tracing the perimeter, and close cleanly without leaving a dark disc.
  Check: frame: captures from outside, at the rim and inside. Sources: C-079, D-067, E-077.
- **VFX-34** Energy cores show a compact brightest peak, a coloured body and a darker separating band, and they read with bloom off. Escalation starts small (eye glow, palm seam) before any large glow, and charges stay bounded until a visibly different release.
  Check: frame: dark, pale and mid backgrounds with bloom off. Sources: D-048, D-075, D-076, E-054.
- **VFX-35** Material transitions are staged: flame hands off to smoke and ash with staggered lifetimes, water splits into body, edge, droplets and mist, sand impacts are a low dust front with no lingering glow, and ice grows directionally with shards only at the leading edge.
  Check: frame: tinted contact sheet. Sources: D-065, E-078, E-095, E-096 · NM recipes.
- **VFX-36** Structural recipes are followed where used: vortices vary angular phase along one axis, voids show a dark centre with a lit rim, muzzle fire keeps its strongest light inside the aperture along the barrel axis, magnetic effects use a few pieces with readable edges, and strike-throughs show intact, crossing and changed states.
  Check: frame: per recipe. Sources: D-057, E-080, E-081, E-082, E-085.
- **VFX-37** Environmental response is cosmetic and anchored. It follows surface normals and the force, starts after the force arrives, is triggered by contact markers (never at scene start), changes no collision, leaves bounded marks, and never writes global wind or lighting from a local cast.
  Check: code: marker binding; no Workspace.GlobalWind or Lighting writes. Sources: C-121, D-070, E-087.
- **VFX-38** No dust, flash, smoke, bloom or shake is used to hide sliding feet, missing contact, weak poses or unclear geography, and the contact reads with the flash removed.
  Check: frame: effects-off capture of the same interval. Sources: B-052, C-103, C-138 · RF.
- **VFX-39** Every effect is reviewed at combat and cinematic distance from the attacker, target, observer, side, oblique, overhead, close-up and actual cutscene cameras, at minimum and maximum graphics quality. The review includes a camera-entry test, an orbit with the emitter frozen, and the worst frame.
  Check: frame: capture set listed in the review record. Sources: A-058, B-075, C-078 to C-081, C-166.
- **VFX-40** Effects are built in stages: plain shapes proving the space, then timing and contact, then identity, then screen treatment. Each cutscene reads in three passes (opaque characters only, then the largest shape, then fine particles and post) plus a grayscale pass.
  Check: frame: staged captures. Sources: C-088, D-087, E-063.
- **VFX-41** Only one brightest focal accent exists per moment. Layers never all peak on the same frame, preparation stays dimmer than contact, arc cores stay narrow, and in rapid multi-hits only the first connect and the finisher get the full accent.
  Check: frame: the brightest region per key frame; code: prep brightness below contact. Sources: B-011, E-051, E-134.
- **VFX-42** Emissive props and costume accents keep their outline under glow and stay distinct from temporary action energy in area, motion and flicker rate.
  Check: frame: halo off, restrained and final. Sources: D-069, E-086.
- **VFX-43** Engine APIs are used honestly: FaceCamera only where justified, Attachment Orientation instead of deprecated rotation members, Visible false in production, no invented Trail or VFXForge methods, and Forge "Finished" never treated as "residue gone".
  Check: code: grep deprecated members, Visible=true and unverified Forge calls. Sources: A-043, C-118, C-131, C-132, C-152, D-091.
- **VFX-44** The owner-liked direction guides styling: layered red/black or purple effects with curved directional shapes, expanding rings, a brief bright release and quick dissipation, with a dense moving head and a lighter wake.
  Check: frame: compare at normal speed with `03 VFX/References/vfx-research-20261014/videos/Owner_01-03.mp4`. Sources: A-050 · OP 2026-10-14.

---

## LIGHT

- **LIGHT-01** No frame turns blinding white. Screen flashes are hero-tinted, about +0.25-0.4 brightness for 2-3 frames; any whiteout or abstract smear lasts at most 0.1 s and only after the attack direction reads; near-white frames form one short cluster per sequence; bloom stays at Intensity 1 or less with Threshold 0.9 or more.
  Check: code: Bloom and flash values; frame: luminance scrub. Sources: A-091, A-S10, B-047, C-119, D-047, E-052 · OP 2026-10-10; CR (flash line).
- **LIGHT-02** Nothing blocks the screen: no full-screen sheet, smoke or bloom hides the focal silhouette at decisive beats, and exposure recovers right after an impact.
  Check: frame: captures at maximum effect density. Sources: A-092, E-053 · OP 2026-10-10.
- **LIGHT-03** Characters never glow on dark maps. Hit flashes resolve promptly, dark silhouettes are separated by a narrow motivated rim rather than outlines, Highlights or extra bloom, and HighlightDepthMode is chosen deliberately.
  Check: code: Highlight lifetimes and DepthMode. Sources: A-093, C-139, E-139 · OP 2026-10-10 (Gotham).
- **LIGHT-04** Each shot has a value hierarchy and palette plan. The subject owns the brightest region with key and edge separation, each beat keeps a protected value window (hand and face at command, contact and receiver at impact), the hero and nearest background never share hue and value, and depth reads in near, mid and far bands.
  Check: frame: grayscale capture per key frame. Sources: A-094, D-074, E-137, E-138, E-143.
- **LIGHT-05** Major impacts may add a brief, correctly coloured PointLight or SpotLight: at most 3 lights at once, Range 30 or less, Brightness 3 or less, faded within about 0.3 s, and all cleared by 2 s. A light never outlives its effect, and emissive surfaces or LightEmission are never assumed to light the scene.
  Check: code: light spawn, count, range and tween. Sources: A-095, C-134, C-135, E-140, F-Bane-17 · CB.
- **LIGHT-06** Post-processing (grade, bloom, DoF, blur) is cinematic-only. The cutscene creates and owns it through one coordinator and restores it on end and cancel without stale baselines. It never carries an essential cue, ColorGradingEffect goes under Lighting, and nothing is mislabelled (BlurEffect is not motion blur; Saturation −1 also greys Neon).
  Check: code: creation/restore pairs; grep BlurEffect use. Sources: A-096, A-097, A-S06, B-048, C-136, C-137, D-077.
- **LIGHT-07** Colour and brightness build across the sequence, peak saturation is reserved for the finale, and the identity colour stays recognisable throughout.
  Check: frame: colour strip at thumbnail size. Sources: D-073.
- **LIGHT-08** A reduced-flash variant keeps source, direction, contact time and hit/miss. Composite flashes avoid alternating full-screen light and dark and saturated red strobes, and reduced motion (shake, zoom) is a separate setting.
  Check: code: ReducedFlashes and reduced-motion paths; frame: composite review. Sources: A-069, C-140.
- **LIGHT-09** Ordinary attacks use local light. Scene-wide grading is reserved for scoped cinematics, created client-side for participants, and keeps both silhouettes and costume colours readable in Gotham-dark and Metropolis-bright lighting.
  Check: code: Lighting changes only inside the cinematic module; frame: before and peak. Sources: B-047, E-141.
- **LIGHT-10** Glow and bloom never erase identifying detail: eye glow keeps the nose, brow and helmet ridge readable, the character and prop are lit first, and details such as coastlines or weapon silhouettes survive the final bloom.
  Check: frame: close-up at peak, final versus reduced bloom. Sources: D-076, E-142, E-144.

---

## CLEANUP

- **CLEANUP-01** Impact effects clear within about 1.5 s and nothing lingers more than 2 s after its moment, so craters and cracks fade fast. The one exception: a crater stays until the end of the aftermath shot that frames it. The arena looks as before within about 1 s of the cutscene ending.
  Check: code: max lifetime per FX instance; frame: end + 1 s. Sources: A-098, E-153, F-Bane-19 · OP 2026-10-10.
- **CLEANUP-02** Every cast has an identity, a state (pending, active, draining, cancelled, retired) and one cleanup owner. Soft stop (no new births, residue fades) and hard stop (remove now, disconnect, release, block callbacks) are separate, and cancelling one cast never uses a global shutdown (StopAll, destroy-by-name, Forge deinit).
  Check: code. Sources: A-099, C-142, C-143, C-152.
- **CLEANUP-03** Hard stops call both Enabled=false and Clear() on emitters and trails (Enabled=false alone leaves live particles, and Clear() alone does not stop new segments), and cancelled emitters are left non-emitting.
  Check: code: hard-stop paths. Sources: C-144, D-082.
- **CLEANUP-04** At every teleport, set change, cut relocation, respawn or pool reuse, trails are disabled, cleared, rebound while disabled and re-enabled at the new action, so no ribbon bridges two places. Teleports use separate departure and arrival instances.
  Check: code: sequence order; frame: every cut and relocation. Sources: A-042, B-065, C-115, C-145, D-081, F-Flash-27.
- **CLEANUP-05** Every delayed callback, marker handler, tween callback and socket captures the cast ID and generation and re-checks both before changing anything.
  Check: code: generation guard (GenerationScope pattern). Sources: B-066, C-146, D-080, E-129.
- **CLEANUP-06** Pooled effects are reset while disabled using a versioned per-template checklist (attachments, widths, colours, transparency, curves, textures, enabled states, trail history, light range), and a pool never steals a slot holding a live warning cue.
  Check: code: reset function; reuse test. Sources: A-102, B-066, C-147, E-151.
- **CLEANUP-07** The cutscene owns the camera through a lease with a generation token and never overwrites a newer owner. On exit or abort it restores the current character's subject and the normal RMB camera (CameraType Custom), not a captured stale reference.
  Check: code: token check; test death and respawn mid-scene. Sources: B-061, C-070, C-072, C-073, D-079, E-149.
- **CLEANUP-08** On entry the cutscene saves every state it changes (camera, FOV, input, visibility, Lighting, ColorCorrection). One idempotent, finally-style path restores it on finish, skip, target loss, death, reset, cancel and load failure, and Lighting diffs to zero against the snapshot.
  Check: code: one cleanup function; interrupt at 4 points and scan Workspace, Lighting and Camera. Sources: A-101, C-151, E-148.
- **CLEANUP-09** Interruption is tested as a matrix: before release, after release, during residue, during a prop handoff, owner or target removal, respawn with pending callbacks, rapid re-entry and failed load. Each case ends in a useful fallback (a short safe shot or immediate return, no long black screen, no victory pose without a target), and a cancelled charge never plays the confirmed impact.
  Check: code + frame: transition matrix with expected versus observed. Sources: B-063, C-067, C-150, D-078, D-085, E-156.
- **CLEANUP-10** Ten repeated runs, including interrupts, leave no extra emitters, connections, clones, attachments, lights, sounds or camera modifiers, because every Instance.new, Connect, task.delay and Sound:Play is registered with a cleanup owner.
  Check: count Workspace descendants, Lighting children and connections before and after 10 runs. Sources: A-104, B-062, E-150.
- **CLEANUP-11** The HUD hides during the cinematic and comes back after. Letterbox, subtitles and post effects are removed on every exit path, and no VFX routine searches or rewrites PlayerGui.
  Check: code: ScreenGui Enabled restore; no PlayerGui traversal in FX modules. Sources: A-100, B-062, C-141.
- **CLEANUP-12** Beam endpoints, residue and auras have owners: losing the target or caster removes or retargets the beam (never to world zero), residue never outlives its owner, optional objects use bounded waits with per-layer fallbacks, and every looping effect has a maximum lifetime.
  Check: code: nil-endpoint branch and timeouts; frame: remove the target mid-beam. Sources: B-067, C-153, C-155, C-S11, E-152.
- **CLEANUP-13** Cutscene assets are preloaded before the first frame, with failures logged and a validated fallback. Distant or streamed stages are confirmed resident (or Persistent, or RequestStreamAroundAsync) before the camera lease, and a cosmetic dependency never blocks gameplay.
  Check: code: PreloadAsync, readiness check, timeout. Sources: A-105, B-046, B-064, C-076, C-156, E-136, E-159.
- **CLEANUP-14** Lower quality tiers keep source, direction, contact, phase timing, hit/miss and footprint, and drop ornament first (never one global scale factor). A tier switch mid-event keeps the phase and leaves no stale effects or camera offsets.
  Check: frame: tier comparison; code: per-layer removal priority. Sources: A-103, B-045, C-158, C-159, E-075, E-154.
- **CLEANUP-15** Performance is claimed only from a profiled heaviest moment (frame-time distribution and worst frame, first versus repeat run, concurrent casts) with a bounded diagnostic trace. Otherwise the effect is labelled "unprofiled".
  Check: files: MicroProfiler capture and workload recipe. Sources: A-104, C-157, C-160, E-136.
- **CLEANUP-16** Marker connections and animation tracks are made once per occurrence on the current rig instance and disconnected on end, respawn or character swap. No wait on a marker runs without a timeout.
  Check: code: connect/disconnect pairs, CharacterRemoving handling. Sources: C-148, C-149, E-157.
- **CLEANUP-17** Cosmetic debris and hidden carrier parts have CanCollide, CanQuery and CanTouch false and bounded lifetimes. They never block gameplay and never deal damage.
  Check: code: carrier and debris properties. Sources: A-054, A-106, C-133, E-158.
- **CLEANUP-18** Late observers and late events see the current beat (no replayed startup cues, no pile of missed bursts), duplicates are rejected by ID, and effect intent replicates as a catalog ID with validated parameters.
  Check: code: mapping from age to phase. Sources: C-154, C-168, D-084, E-135.
- **CLEANUP-19** Planet-scale and remote cutscenes stage a visual set and never move the authoritative combat actor across huge world coordinates.
  Check: code/data: HRP position before versus after. Sources: E-160.

---

## PROCESS

- **PROCESS-01** Every visual task starts with a reference receipt written before authoring: exact local path or URL, creator, excerpt time or image name, review mode (metadata, thumbnail, sampled frames, continuous playback, audio), observation, adaptation, limitation, three takeaways and one thing not to copy.
  Check: files: receipt in the cutscene package or vault note. Sources: A-108, B-074, C-161, D-086 · project CLAUDE.md; RF; R6/Prompts reference receipt checklist.
- **PROCESS-02** Evidence levels stay honest: a downloaded file, filename, still or contact sheet is never called watched footage, a rendered reference is never claimed to reveal how it was built, and nobody claims to have viewed the whole library.
  Check: notes: the review-mode field matches what was actually done. Sources: B-074, C-162 · RF.
- **PROCESS-03** Work is built and reviewed in stages: rigid R6 blocking, then planted support and steps, then speed, then effects. The review order is the animatic with effects off and a stable camera, then the base camera, camera polish, VFX, sound, and interruption cases.
  Check: staged captures. Sources: A-109, B-076, B-077, D-087 · RF.
- **PROCESS-04** Defects are diagnosed before fixing. Each names its first visible frame, its body part or layer and the failing stage (source, bake, import, runtime, camera). It is fixed at the earliest failing stage, one variable at a time under matched conditions, keeping the before capture and the baseline.
  Check: notes: defect table. Sources: A-111, B-016, B-028, B-076, C-030 to C-032, C-043, D-044, D-088, E-023.
- **PROCESS-05** No visual completion claim comes from code execution, a parser, QAUlt, an [AUTO] pass, a still or a self-score. Motion is accepted only after normal-speed review of the saved or exported candidate plus stepped review of the known failure intervals. Gates are reported separately as passed, failed or not run, and unverified stages are named.
  Check: handoff evidence list and gate table. Sources: A-110, B-073, C-163, C-164, C-S03, E-130, E-155 · project CLAUDE.md; RF completion gate.
- **PROCESS-06** Reports follow Inspect, Fix, Test, Improve, Report and use the labels authored candidate, visually reviewed candidate (Blender or Studio) or integrated candidate. Work is never called perfect, AAA, zero-bug or fully optimized.
  Check: report wording. Sources: A-111, C-165 · RF.
- **PROCESS-07** Every change is recorded in the vault in the same session (the hero note plus a dated `99 Vault Administration/History/Timeline.md` line), and unfinished or unverified work goes to `99 Vault Administration/History/Open issues.md`.
  Check: vault diff. Sources: A-112 · project CLAUDE.md.
- **PROCESS-08** The cinematic master prompt is flexible guidance: shot order, pacing and effects adapt to each hero, and no two heroes get a copy-paste structure.
  Check: compare beat structures across heroes. Sources: A-113, A-114 · OP 2026-10-11, 2026-10-16.
- **PROCESS-09** Safety rules hold: back up each script to UltimateBackups/<Name>_preNNN before editing, never save or publish the place, change only what was asked, keep damage server-authoritative, run Blender headless pinned to E-cores, and stop only your own processes by PID.
  Check: backups exist; no taskkill by image name. Sources: A-106, A-107 · RI; CB process safety.
- **PROCESS-10** Claims use honest wording ("implied volume", "refraction-like"), and a claim ledger separates documented capability, creator testimony, direct observation and proposal.
  Check: notes. Sources: C-085, C-166.
- **PROCESS-11** Effect briefs and manifests list purpose, source joint, phases, camera range, protected behaviour, units and stable layer IDs. Blender scripts probe the installed version, verify the evaluated output and never blindly re-run creation scripts, and generated textures stay concepts until their alpha, bounds and runtime playback are checked.
  Check: manifest fields and Blender logs. Sources: D-089, D-090.
- **PROCESS-12** Reference timings taken from sampled stills are prototype choices only: borrow the relationships (small to large, phase contrast), never a reference's long staged duration or frame-exact timing.
  Check: the receipt lists what was adapted and what was not copied. Sources: C-120, D-086.

---

## Hero-specific

Per-hero requirement tables (ids, checks and reference media) live in [rules_F_heroes.md](Compliance/rules_F_heroes.md). Hero notes: [The Flash](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/The%20Flash.md), [Superman](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Superman.md), [Bane](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Bane.md), [Green Lantern](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Green%20Lantern.md). The per-hero CONTRACT wins over the 2026-10-14 DC package prompts. Summary:

- **The Flash v254** (32 s, only damage at 25.20; F-Flash-01 to 35). The final punch is at full speed with a hit-stop of at most 2 frames, and a 6-frame wind-up ends exactly at 25.20. The run uses the real BlenderClips178 sprint. Echo clones are disabled (2026-10-16); speed comes from lightning, streaks, debris and camera. Continent cuts match stride phase and screen position. The Earth zoom is one unbroken push-in that lands on a runner already mid-stride. Two Earth laps are countable, with the trail head brighter than the decaying ribbon and never drawn across the far side of the planet. Barrage 1 has 10+ contacts with real flinches, barrages group 3-4 jabs plus an accent with at most one dash per 0.6 s, and the yellow-gold lightning (255,199,65) never tints the red suit. Known open: foot slides at frames 16 and 142, run skating, foot dips, fast arm swings, the sky-set head hidden by clouds, short bolts that look thick.
- **Superman v256** (40 s, only damage at 32.40; F-Superman-01 to 30). A 2-frame hit-stop finishing blow, synced with the target reaction, camera impulse, audio and first fracture. Catch, uppercut and aerial contacts are defined, and the 8+ hit flurry stays in one held shot. Spins turn the intended way (watch the 26°/frame limiter), and carries keep hand contact. Heat vision comes from the eye origins. The re-entry sheath appears only in atmosphere. A landmark scale ladder covers ascent and re-entry, and the Earth never jumps between cuts or contains the lens. The final silhouette is held to cover at 39.5. Known open: spin direction, ForceField ring/sheath brightness (now also an O-01 conflict), the orbit seam.
- **Bane v260** (40 s, only damage at the 32.00 Backbreaker; F-Bane-01 to 26). The haymaker chains support, torso, then arm. Grapples keep hand contact. The Venom surge changes posture, not just colour. Scale 1 to 1.6 happens about the right origin (root y = 3 × scale). The foe kick wind-up drops from 46-49° to at most 30°/frame. The closing walk has no scrape. Tumbles stay at or under 1.25 turns, and the overhead hold lasts at most 1 s. Camera uses escalating pushes, not per-hit shake. Craters persist through the framed aftermath. Venom green throughout. Reference gap: the vault holds no inspected Bane footage, so substitute and record a reference per PROCESS-01.
- **Green Lantern** (owner lines). Constructs are the only mesh exception to O-01. No outline, a green non-mesh aura (O-06). The ending is the much larger, longer Mogo blast, shown from an angle that sells its size (2026-10-16, replacing the titan and dragon finales). Corps members travel smoothly into position, and the cutscene is original, not built off Flash v250.
- **Queue and others.** About 40 s each (O-09). Ant-Man needs a smooth quantum-realm transition, rapid shrink/grow combos and a giant finale. Speedster trail colours stay A-Train blue and Reverse-Flash red. Batman vehicle shots mark entry side, closest approach and exit (E-040, E-117, E-118). Candidate heroes (Larfleeze D-019, Omni-Man D-021, Doctor Fate D-022) are research only.
- **First data probe** (2026-10-17, heuristic, read-only): see section 7 of [auto_checks.md](Compliance/auto_checks.md).

Out of scope for cutscene scoring: E-043 (gameplay active window), and E-045, E-046 and E-145 (facial-rig expressions; R6 heroes use decals). Apply them only if a facial rig is introduced.

---

## Superseded

| Superseded rule | Where it came from | Replaced by |
|---|---|---|
| Effects are geometry-built Blender meshes with Figma textures; no flat sprites as the body of an effect | OP 2026-10-10 visual style and the "every ultimate uses Blender models" line; CR playbook; old CB line; A-S01 to S03, B S1, C-S01 | Non-mesh where suitable (2026-10-16), narrowed again by O-01/O-02 (2026-10-17) |
| Choose by visual job, with meshes whenever a solid silhouette, parallax or constructed shape is needed | 2026-10-16: A-030, B-031, C-082, E-065, RF, CB quality rules | For effects, O-01/O-02: meshes only for GL constructs and physical objects (VFX-01) |
| Quad/Quint easing, never linear | CR (A-S04) | CAMERA-03 (linear for constant-speed moves), TIMING-09 |
| No shot longer than 1.5 s unless moving; every shot moves | CR (A-S05) | CAMERA-12, TIMING-07 (purposeful holds allowed) |
| Saturation −1 world with red from Neon | CR (A-S06) | LIGHT-06 |
| 30 s length, 6-9 s shot template, Spider-Man 32 s | CR, CM, Spider-Man prompt (A-S07) | TIMING-01 (about 40 s) |
| Slow motion on impact (AdjustSpeed 0.25-0.4), half-speed passages; "slow it down" for Batman G | CR, Spider-Man prompt, OP (A-S08, A-S09, B S2) | O-10, TIMING-03, TIMING-04 |
| Long reference white-outs (0.25 s to 1 s) | CR, VH (A-S10) | LIGHT-01 (at most 0.1 s) |
| GL finale: battery power-up, then titan, then construct dragon performing the finale; "Mogo's beat is not the climax" | OP 2026-10-16 (A-S11), D-014, D-017 | OP 2026-10-16 (later line): the Mogo blast is the ending, larger, angled, longer |
| Held impact pose of 2-4 frames | CR playbook E (A-008) | 1-2 frames (CK 2-frame contact hold; CB hit-stop at most 2 frames): TIMING-03, ANIM-13 |
| Impact light Range 20-40 | VD (A-095) | LIGHT-05 (Range 30 or less, at most 3 lights, per CB) |
| Bane CONTRACT: 2-4 frames of anticipation | F-Bane-02 | TIMING-06 (at least 4 frames, CB 2026-10-16 owner feedback) |
| "No dead holds" (2026-10-11) against "hold key poses" (2026-10-16) | OP (B S3) | Reconciled in TIMING-07 |
| 8-pass runtime smoothing and low per-frame rate limits | Spider197 (B S4) | ANIM-23 |
| Planted contact always compared in world space | C-S02 | ANIM-05 (support frame on moving platforms) |
| Normal-speed evidence for every visual claim | C-S03 | PROCESS-05 (motion claims only; static work uses stills and views) |
| Blanket shortest-path rotation interpolation in the brief | C-S04 | ANIM-03 |
| AnimationWeightedBlendFix, implicit stacking, Humanoid:LoadAnimation | C-S05, C-S08 | ANIM-40 |
| RunService.Stepped for Transform writes; old AJU advice | C-S06, C-S07 | ANIM-30, ANIM-24 (classic R6 only) |
| VelocitySpread, Attachment.Rotation/WorldRotation/GetAxis/SetAxis | C-S09 | VFX-11, VFX-43 |
| Older hero tables giving non-G moves hooks, knockdowns or stuns | C-S10 | O-11 |
| Acid marks fixed in world space on any support | C-S11 | VFX-26, CLEANUP-12 |
| Old VFXForge package records | C-S12 | VFX-43 (verify the installed version) |
| Highlight limit of 31 | VD (A-S13) | 255 client slots |
| Speedster cutscene afterimages; real-model Flash echoes in the DC package | OP 2026-10-10 speedster lines (for cutscenes), A-052, PKG Prompts/01 | Flash v254 contract (2026-10-16): echo clones disabled; VFX-30 applies only where a hero still uses echoes |
| DC package: Flash 3 laps and a held Mawarikomi beat; Superman 30 s with contact 22.40 and "no heat vision" | PKG Prompts/01-02 | rules_F contracts: 2 laps, no slow motion, 40 s with contact 32.40, heat-vision beat added |
| Approved baselines: Flash v250 30 s, about 277° orbit, 3 laps, contact 23.2; Naruto 34 s / 21.5; Lantern 38.5 s | E-131 | Flash v254 contract; recheck Naruto and Lantern against the current hero notes before use |
| "No avatar copies / generic afterimage rejected" | OP 2026-10-10 dash rule (A-S12) | Not a cutscene rule (Q dashes only) |

Related: [Owner preferences](../../99%20Vault%20Administration/Rules/Owner%20preferences.md) · [R6 crouches and kicks owner standard](../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md) · [Reference-first creation and visual acceptance](Reference-first%20creation%20and%20visual%20acceptance.md)
