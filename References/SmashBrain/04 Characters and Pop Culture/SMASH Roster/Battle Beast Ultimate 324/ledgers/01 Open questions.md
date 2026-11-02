---
title: "Battle Beast Ultimate 324 — Ledger open questions"
tags: [battle-beast, ultimate, ledger, update-324]
date: 2026-10-24
---

# 01 Open questions (merged from the ten ledgers)

Each writer's default is given with the question. Decisions: [04 Reconciliation](../04%20Reconciliation.md) §5.

## ledger_01.md

1. **Sprint clip.** Brief §7.1/§7.4 name `LocoPack322/Run2` legs; Movement pack 322 and C2 show Run2 steps 38.9°/frame (QA-ANI-01 fail) and the game runs Battle Beast, a rebased brute, on Run (L01-0058). **Default:** adopt C2: `LocoPack322/Run` at 4/3 on the upper body with keyed legs and 3–4-frame plants; amend the brief's wording in reconciliation.
2. **Voice-clone lines.** C5 places two existing ElevenLabs voice-clone clips (`HeroVO_BattleBeast_Ability2`, and `HeroVO_Thragg_Kill_2` for a Thragg target). Nothing is uploaded, but the owner's account was moderated on 2026-10-22 (`02 R6 Animation/SMASH Production/Animations 323.md`), and these clips are the same kind of asset (L01-0074). **Default:** keep C5's placement with its `BEAST324_VO` gate on, per the owner's recorded "keep the existing voice lines" decision; the lead confirms with the owner before Phase C, and the cut is complete with the gate off.
3. **Checklist timing rules against the locked brief.** TIMING-03 (climax hit-stop ≤ 2 frames, no slowed approach), TIMING-04 (slow motion ≤ 1 s) and TIMING-01/O-09 (about 40 s) conflict with brief §8.2's 3- and 4-frame holds, the 2.35 s slow window and the 18.00 s length (L01-0168). **Default:** the brief stands (the owner asked for this slow motion on 2026-10-24, and §11.1 ranks newer owner instructions and locked items first); the conflicts are recorded as SUPERSEDED for this cut only. If the owner's "boom boom bam" reading is preferred for the hits, the cheapest change is holds of 2 and 3 frames, which moves τ but not any real-time event.
4. **S04 does everything at once.** Between 6.60 and 8.10 the S04 lens orbits 40.7°, changes radius and height, switches aim from a body mix to a fixed point, narrows FOV 56 → 44.1 and rolls 0 → 6.98°, all on one "out" segment; CAMERA-11/E-105 say one dominant change per beat. **Default:** keep C1's arc (slow, smooth, inside the step limits) but stagger it in reconciliation: hold vFOV 56 until 7.60, then ease FOV and roll together into 8.10 while the orbit decelerates, and re-run the splash solver.
5. **Reduced motion and the S04 arc.** C1 keeps S04's orbit and roll under `ReducedMotionEnabled` because they are path, not shake (L01-0124). **Default:** keep them (the arc is the owner-requested splash and moves at ≤ 1.17°/frame); revisit only if the owner asks for a still reduced-motion variant.
6. **The mace detach time.** The brief detaches the mace "at the release frame" (1.80); C2 detaches at the contact (1.50) and releases the hand at 1.80, which the prop-handoff note supports (zero head drift, L01-0061). **Default:** adopt C2 (detach 1.50, release 1.80).
7. **Foreign camera shake at the damage frame.** The gameplay shoulder camera adds shake on FX `HeavyImpact`; whether it stands down while `Cinematic101Active` is set is not recorded (L01-0002). **Default:** C7 reads `CityShoulderCamera` offline; if it does not gate on the attribute, the director's camera write must run after it each frame (render priority after Camera), with no edit to the shoulder camera.
8. **Ground contact tolerance.** QA-ANI-07 allows 0.1 below the sand while planted; ANIM-06 requires ≥ −0.05 on every grounded frame (Appendix A). **Default:** adopt the checklist's 0.05 for non-planted grounded frames (landing compressions, the rim turn) and keep 0.1 for plants on the mound flank where the sand height is measured, not analytic.

## ledger_02.md

1. **Duration against the owner's "~40 s" line (L02-0091).** Owner 2026-10-16 asked for "~40 s each unless told otherwise" for a named queue (Ant-Man → Darth Vader); Battle Beast is not in it, and 2026-10-19 forbids replacing direction with duration. *Default:* keep the locked 18.00 s and mention the choice in the owner report.
2. **The splash may beat the finale (L02-0072).** *Default:* run the unlabelled silhouette strip (S04 splash, S05 K-06, S08b roar, S09) during the QA-VIS pass; if reviewers pick S04 as the culmination, strengthen the roar's scale (FX-ROAR reach, S08b framing), not weaken S04.
3. **Two equal flashes (L02-0004, L02-0055).** QA-VFX-02 allows a flash at 9.00 and at 9.30 with the same limits. *Default:* make the 9.00 flash smaller and fainter (for example transparency 0.85 against 0.75 at 9.30) and FX-CLASH clearly smaller than FX-BOOM, inside QA-VFX-02.
4. **Camera restore rule (L02-0088).** *Default:* at 17.80 restore `CameraType`, FOV and `CameraSubject` to the player's current Humanoid and let the default camera rebuild its CFrame, instead of reapplying the CFrame saved at 0.00.
5. **Shake tail across the 9.55 cut (L02-0067).** The 9.30 impulse sums into the high S06 wide. *Default:* keep the summation only if it is under 10 % of peak by 9.80; otherwise end it at the cut.
6. **Late start inside the slow window (L02-0080).** *Default:* add a late start at 8.0 to QA-NET-02.
7. **Fractional-τ agreement of hanging rocks (L02-0167).** *Default:* add a rock-to-nearest-body distance check (≤ 0.05 studs drift, 6.60–8.50) to QA-FPS-01's irregular pattern.
8. **Permanent regression list (L02-0127, L02-0162).** *Default:* C8 runs a named list every build (ramp breakpoints 6.40/6.60/8.50/8.75, both hold edges, 6.20, 10.20, every cut frame) and each known-bad control states its expected symptom.
9. **Landing rhyme (L02-0140).** *Default:* give S07 a low lens and a body size close to S01's landing only if C1's clearance allows; otherwise leave S07 as written.

## ledger_03.md

1. **Edge-on clash ring (L03-0195).** `CLASH_A` orients its layers by `planeNormal` = the action axis, which the S05 +x lens sees edge-on; a ring in that plane would collapse to a line. *Default:* keep crescents and sparks plane-oriented (the intended thin sheet), make `ringBright` at CLASH_A camera-facing (or tilt its plane ≥ 30° toward the lens), and confirm on the 9.00 / 9.0167 stills; same check for `ringAcross` at 9.30. Proposal for C4.
2. **Hit-stop visibility at 30 Hz (L03-0057, L03-0051).** The 3-frame (0.050 s) and 4-frame (0.0667 s) holds can show as one or two frames on a 30 Hz client. *Default:* accept (holds are locked, brief §8.2); QA-FPS-01 reports the worst case across phase offsets, and the flash latch guarantees at least one drawn flash frame per hit.
3. **The one flipbook id (L03-0006, L03-0048, L03-0054).** `VFX_smoke_flip4x4` has not been cell-inspected for late bright cells or blank lead-in. *Default:* Phase C inspects first/peak/last cells against sky and sand; if it fails, swap the four dust layers to `VFX_smoke_puff` (already in the bank) with blending off.
4. **Dark ring one frame after the hold (L03-0027).** `CLASH_B`/`BOOM_B` open one frame after release. *Default:* keep; stills at 9.0667 and 9.3833 must read as the same hit opening, and nothing new may appear in 9.10–9.28.
5. **Forge version record (L03-0009, L03-0050).** Previewing PRESETS in Forge needs the installed plugin version logged. *Default:* log the visible version and the local package hash in 06 Build log; if Forge cannot be operated, type C4's values directly (Forge stays authoring-only, nothing ships).
6. **Stale locomotion wording in vault notes (L03-0177).** Several directed-production notes still say "preserve Loco190". *Default:* the Movement pack 322 (owner 2026-10-21) governs; this ledger does not edit vault notes, so flag it for the vault-maintenance pass.
7. **Caped targets at K-06 (L03-0020, L03-0024).** A kept cape could cover the chest receiver on the hold frames at some scales. *Default:* nudge the S05 lens (C1) or the cape's settle, never remove the costume; record per-scale stills in the scale matrix.

## ledger_04.md

1. **FX-CLASH is edge-on in S05** (L04-0093, L04-0135). CLASH_A lays the ring, crescents and sparks in the plane with normal (0, 0, 1); the S05 lens on +x looking −x sees that plane exactly edge-on, so the ring reads as a vertical line between the fists. *Default:* keep crescents and sparks in-plane (the sharp sheet), make `ringBright` camera-facing (as BOOM_FRONT already is), and check the S05 still at 9.0667 in QA-VIS.
2. **Sand collars for torn rocks** (L04-0095). C4 has no socket dust where slabs and debris leave the sand at 6.20. *Default:* one low `dustPuff` per heave socket on the launch frame, counted inside FX-LAUNCH's existing particle allowance (no budget increase).
3. **Per-layer timing chart for FX-BOOM and FX-CRASH** (L04-0092). *Default:* C4 publishes onset, peak, decay and end per layer in reconciliation; C8 adds a manual QA-VIS line that no two primary layers peak on the same frame.
4. **Diagnostic faces on harness stand-ins** (L04-0134). *Default:* `ActorsShim324` mannequins for the camera-only pass get distinct part colours on front, back and sides (part `Color` only, no textures, no uploads), removed with the harness.
5. **"Ends because / must match next" per shot** (L04-0002). *Default:* add both lines to each S01–S09 row of the 05 build sheet as review comments; no data change.
6. **Foe head response at K-06** (L04-0079, L04-0116). *Default:* C3 declares a neck snap row at K-06 (≤ 45°, ≤ 3 τ-frames, starting one τ-frame after the chest response) so QA-ANI-02 treats it as declared, not as a pop.
7. **Emitter orientation inside the S04 orbit** (L04-0135). *Default:* C4 marks every emitter visible in S04 as directional (VelocityParallel, for wakes and streaks) or decorative (camera-facing, for motes and haze) and C8 reviews S04 at its start, middle and end azimuths.

## ledger_05-06.md

None of these entries argues against a locked brief item. The open points are engine behaviours that only G1 or Phase C can measure, each with my default.

1. **Does particle `TimeScale` slow emission as well as motion?** (L0506-0366, -0335; C4 §1.5 rule 2.) The reference only says it controls the speed of the effect. If emission does not slow, the 2.35 s slow window holds about ten times the stream particles and breaks the ≤ 600 budget. *Default:* G1 counts one stream's live particles over 1 s at TimeScale 0.1 vs 1; if they are equal, `BeastFX324` multiplies each stream's `Rate` by TimeScale every frame, as C4 proposes.
2. **`Squash` sign** (L0506-0223). C4 uses −2, −1.5 and −3 on VelocityParallel streaks; by the documented sign, negative values widen. *Default:* one G1 still per emitter; keep whichever sign stretches the streak along its travel and log it in the build log.
3. **Sun gate misses 5°** (L0506-0219; C4 §2.3). If no ClockTime/latitude pair puts `GetSunDirection()` within 5° of Ŝ_A: FX-SUN is placed from the constant Ŝ_A anyway, so the splash composition (QA-CAM-10) still holds; only the engine shading and shadows disagree. *Default:* accept the best pair up to 10°, log the error, and come back to the lead only beyond 10° (shadows would then visibly contradict the flare).
4. **A foe rig without the six Motor6D edges** (L0506-0032). An upgraded R15 roster rig would carry AnimationConstraints that `CinematicActors104` does not pose. *Default:* the composer asserts the edges at `new()`, warns once and continues (323 behaviour); if the K-05/K-06 witnesses cannot be built, it takes the brief §9.7 minimal fallback.
5. **FX-SUN Beam fallback** (L0506-0129). *Default:* only if the particle sun is invisible at both D 300 and D 160 in G1; the Beam core stays LightEmission 0 in (255, 232, 190).
6. **Chat input bar during the cut** (L0506-0042). *Default:* Phase C checks on a client whether `SetCoreGuiEnabled(Chat, false)` also hides the TextChatService input bar; the director saves, clears and restores `ChatInputBarConfiguration.Enabled` only if it stays visible.
7. **Eclipse Animator output entering the spec** (L0506-0047, -0083, -0421). *Default:* converted in Edit mode only, to sparse keys in torso space (`pose = C0rot · Transform · C0rot⁻¹`), with In/Out swapped for Roblox pose eases; nothing it produces ships as an instance.
8. **The splash has no reference file** (L0506-0341, -0023). *Default:* the S04 review uses a drawn composition guide (thirds, sun 14° under the lens axis, the fist gap) over the stills, and the receipt is labelled memory-level.

## ledger_07a.md

No note in this batch argues against a locked brief item. These are the proposals this ledger makes, each with the default I would take if reconciliation does not decide otherwise.

1. **Seeded randomness in the spec** (L07a-0138, L07a-0063). Should `BeastData324.fx` name one seed per random family (torn rocks, slabs, particle spread) and should the `each` step pitch spread be seeded per run? *Default: yes; C7 adds a `seeds` table; otherwise QA-FPS-03 and QA-LIF-04 can fail on harmless jitter.*
2. **Desaturated splash still** (L07a-0028). Add a greyscale copy of the 8.25 splash frame to the QA-VIS pack to prove the composition reads by value, not hue? *Default: yes, one extra still; no new probe.*
3. **Baked sky glow versus FX-SUN** (L07a-0159). Add a QA-VIS still per sun-facing shot (S02, S04, S09) checking that the 281 sky's baked glow sits behind FX-SUN, so the screen never shows two suns? *Default: yes; if G1 cannot get within 5°, C4 moves FX-SUN onto the baked glow rather than the other way round.*
4. **Clearance against visual geometry** (L07a-0156). QA-CAM-04 and QA-ANI-13 should measure against mesh-accurate bounds (manifest or precise queries), not default collision proxies? *Default: yes; C8 notes the query mode in each probe result.*
5. **Undersides of hanging props** (L07a-0164). Add a backface check of `BB281_Slab1–8`, `BB281_Debris1–4` and the crater meshes from below to G1, since S04 and S08a look up at them? *Default: yes, part of G1's set copy; fix by rotation or variant swap, never by upload.*
6. **Phone-speaker listening as a gate** (L07a-0058, L07a-0050). Is a phone-speaker pass required before QA-AUD sign-off, or is headphones-only acceptable with the gap reported? *Default: required for K-05, K-06 and the roar; a desktop mono downmix is labelled "simulated" and does not close the item.*
7. **Roster slice for owner Play session A** (L07a-0129). Fix the target set as Thragg, one 0.8 hero, one 2.0 hero, one caped hero, one bulky armoured hero and one bot? *Default: yes, using whichever roster heroes C3 names for those scales; record each target's costume version.*

## ledger_07b.md

1. **Sprint clearance at the NW column (L07b-0140).** On x = 0, Battle Beast's left arm at sB 1.5 reaches about x −3.0, the column's surface. *Default:* C2 bows the sprint path to x ≈ +1.0 between z 52 and 40 (back on x = 0 by z 30), unless G1's measured shaft radius and sB leave ≥ 0.3.
2. **`ringGroundBig` against the podium (L07b-0132).** A 120-stud ground ring centred near the arena centre reaches the podium wall at r 60. *Default:* it is ≥ 0.9 transparent before its edge passes r 58; FX-ROAR's flat rings spread only over the +z half, away from the crater hollow.
3. **ReducedMotion and the S04 orbit (L07b-0036).** C8 keeps the slow-motion arc under ReducedMotion because it is path, not shake. *Default:* keep it (it carries the splash composition); only shake and FOV punch go to zero.
4. **Subtitle placement (L07b-0109).** C5 §8.7 keeps 323's "bottom centre inside the letterbox" over a bright sky. *Default:* draw the line on the black bottom bar, sized to fit at 4:3 and 21:9.
5. **Gameplay subtitle lane during the cut (L07b-0121).** *Default:* the director suppresses the bottom-right gameplay voice-caption lane while active, so only the cinematic caption appears.
6. **Costume Trails and emitters on the doubles (L07b-0128).** Clones moved to O324 can draw trails across the world, and a red costume aura would trip QA-VFX-07. *Default:* Trails on doubles are disabled for the scene; costume ParticleEmitters are cleared after placement but kept (identity), and QA-VFX-07 applies to the cut's own emitters only.
7. **Tail frames near contacts (L07b-0018).** *Default:* in Edit, any frame over 1.5 ms within ±3 frames of 6.20, 9.00, 9.30 or 9.55 is flagged for a Play re-measure rather than excused; in the owner's Play summary it blocks enabling the switch.
8. **Kill-switch default (L07b-0058).** *Default:* a missing `BattleBeast324` attribute means enabled; only an explicit `false` skips the 324v block.
9. **Lineage and safety of the asset copy (L07b-0069, L07b-0104, L07b-0027).** *Default:* every part copied into `Beast324Assets` carries `From281` (source path); the copy asserts zero Script descendants; set parts get `CanCollide`/`CanTouch` false and Box collision, keeping `CanQuery` only if C8's geometry oracle raycasts.
10. **Cancellation matrix additions (L07b-0073, L07b-0082).** *Default:* QA-LIF-03 adds interrupts at 0.15 and 17.85, caster leave, target leave and a foreign lease; Session C repeats the mid-scene reset three times.

## ledger_08a.md

1. **Voice clips and the 2026-10-22 bans.** C5 reuses existing Battle Beast `Ability2` and Thragg `Kill_2` clips, which are voice-clone recordings. *Default:* reuse only ids already live, upload nothing new, keep the `BEAST324_VO` gate so the lead can switch VO off.
2. **Effects stills need Play.** Edit captures do not render particles and the lobby preview does not draw stages near O324 (Open issues 2026-10-17). *Default:* QA-VIS-01…04 effects stills come from one owner Play recording session with a checklist.
3. **Reused BB281 debris and crater meshes** may look faceted at the close S03, S07 and S08a lenses. *Default:* a QA-VIS-01 still per shot; hide offending pieces rather than replace them.
4. **RISE_WAKE orientation** is near-degenerate when the rise velocity is almost vertical. *Default:* fall back to a fixed world axis below a threshold angle.
5. **Beams and Trails ignore TimeScale.** *Default:* particles only inside the 6.40–8.75 slow window (QA-VFX-09).
6. **QA-VFX-07 checks colours, not textures.** A warm-hued emitter could still carry a reddish texture. *Default:* neutral greyscale textures only, listed by id in C4's receipt.
7. **Interrupt restore without a generation token** (CLEANUP-07 history). *Default:* restore keyed by the cut's generation, so a late cleanup from an old run cannot undo a new one.
8. **No reviewed Battle Beast motion evidence** exists in the vault. *Default:* pose from the comic description, the existing kit and M2, with the owner's QA-ANI-09 sign-off.
9. **DestructionRadius and Damage** in the new config block. *Default:* copy the roster default; the server damage path stays unchanged (QA-CON-04, QA-DMG-01).
10. **Workspace.GlobalWind.** *Default:* leave it alone; banner and sand motion come from our own emitters.
11. **Caped and very tall or small opponents** (L08a-0181, 0182, 0237). *Default:* add one caped target and the smallest and tallest roster rigs to the C8 target matrix for K-05, K-06 and mane clearance.

## ledger_08b.md

1. **Batch scope.** The task description for B08b names Non-mesh VFX Production 2026-10-16, Deep Archive, Intensive Research, the Motion Manga atlas (Real Motion, Manga Anime and Cartoon, Production Bridges, Character Combat Profiles) and plugin/showcase studies, but `batch_08b.txt` ends at `03 VFX\Production Guides\VFX deep dive.md` and contains none of them except the Encyclopedia showcase studies. *Default:* the batch file wins; the lead's Application-matrix gap check confirms whether those folders sit in another batch (B03/B04/B08a) or were dropped from the 2,683-note set.
2. **Compliance limits vs locked items.** `auto_checks` and rules A-082, A-S08, B-006, TIMING-03/-04 cap hit-stops at 2 frames, slow motion at 1 s, aim at 4°/frame and ask for ~40 s cuts (A-078, D-004); the brief locks 3/4-frame holds, a 2.35 s slow window, 6°/9° aim and 18.00 s. *Default:* the brief wins (§11.1, owner request); the probes report these as overridden, not failed.
3. **`VFX_smoke_flip4x4` (L08b-0102).** The sample sheet shows variants in a grid, not an ordered sequence. *Default:* G1 checks the 16 cells are time-ordered before C4 locks Grid4x4 OneShot for `dustFront`/`dustWall`/`dustColumn`; otherwise use random-cell, non-OneShot.
4. **Proposal for C4 (L08b-0202):** cap `ringGroundBig` at radius 58 so it stays on the flat floor and never draws across the podium/tiers; column-top peels carry the boom past the edge. *Default:* adopt.
5. **Proposal for C4 (L08b-0053):** one authored wind direction in A shared by FX-WIND drift, the mane and the foe's cape. *Default:* from the sun side (−x) toward +x.
6. **Proposal for C8 (L08b-0044):** an off-axis still at K-05 (τ 7.0875) about 45° from the S05 lens to check the ≤ 0.2 knuckle gap. *Default:* manual QA-VIS still, not an automated probe.
7. **Proposal for C8 (L08b-0114, L08b-0147):** greyscale review of the stills at 8.25, 9.00 and 9.30 (bodies, dark rims, pale rings and the sun core separate by value alone). *Default:* add to QA-VIS.
8. **Proposal for C8 (L08b-0218):** add `auto_checks`' cut-continuity probe (no body snap > 30° or 1 stud across a cut) and final-hold probe (S09). *Default:* yes, as extra QA-ANI probes.
9. **Proposal for C8 (L08b-0168):** run the vault's `support_witness.py` offline on dumped composer plant traces before Studio time. *Default:* optional second opinion, not a gate.
10. **Reason codes.** No NA code exists for "another game's genre or subject" (horror, portals, vehicles, stylised shorts). *Default:* NA-OTHER-HERO for subject, NA-GAMEPLAY for vehicle/system notes.
11. **Cue ids.** C5 defines no `AU-*` ids. *Default:* entries name audio by the brief §8.3 event names until C5 publishes ids.

## ledger_09.md

1. **Map post effects stack with ours** (L09-0013, L09-0015, L09-0037). BloomEffect and ColorCorrectionEffect instances compose, so a map bloom lowers our effective 1.4 threshold and a map grade shifts our real-t keys. *Default:* leave the map's effects as found (as 323 did with `CinemaRays132`); the director logs every enabled map BloomEffect/ColorCorrectionEffect at `new()`, and QA-VFX-06 (zebra) must pass with them present. If it fails, park the map's bloom by reference like the map Atmosphere.
2. **`PreloadAsync` and C7's `want` list** (L09-0168). The reference says SurfaceAppearance is not preloaded and the call yields. *Default:* drop SurfaceAppearances from `want` (a silent no-op; their textures still stream), keep MeshParts, Decals and Textures, and run the preload at module load or in a spawned thread so `new()` stays ≤ 60 ms (QA-PERF-01).
3. **Motor6D superseded by AnimationConstraint** (L09-0024). If AvatarJointUpgrade is enabled in this place, the doubles' body joints may not be Motor6Ds. *Default:* G1 lists the joint classes on both doubles; MaceGrip135F (made by Pack135F) is still found; any other mismatch is reported under FOUND, and the mace falls back to hidden mode per C7 §2.9. `CinematicActors104` is not edited.
4. **Map scripts that write Lighting** (L09-0217). A day/night or zone script reacting to `LightingChanged` or rewriting `ClockTime` would move the sun off the G1 gate mid-cut. *Default:* G1 searches the place for such writers; none expected; if one exists, `BeastStage324` re-applies LOOK whenever `LightingChanged` fires during the cut.
5. **TimeScale and emission** (L09-0249, L09-0260; C4 open question 1). *Default:* as C4: G1 counts births per τ; if `TimeScale` does not slow `Rate` emission, FX writes `Rate × TimeScale` every frame.
6. **`SoundService.AmbientReverb`** (L09-0349) applies to every Sound, including our 2D cues, and is not saved. *Default:* leave it; the Phase C listening pass records the place's value and flags it only if the dry beat after 9.30 is smeared.
7. **Explicit particle defaults** (L09-0262, L09-0264). *Default:* `VelocityInheritance = 0` and `WindAffectsDrag = false` are written explicitly in every PRESET, because Forge-previewed values may carry other defaults (C4 §1.7).
8. **`Camera.FieldOfViewMode`** (L09-0134). The cut assumes Vertical. *Default:* the director reads it at `new()` and logs a non-Vertical value under FOUND; it does not write or save it.
