---
title: "Darth Vader Ultimate 324 — Ledger 05-06 (Roblox engine API and Blender API/manual)"
tags: [darth-vader, ultimate, cutscene, phase-b, ledger, update-324, roblox-api, blender]
date: 2026-10-24
status: phase-b-ledger
implementation: false
---

# Ledger 05-06 — Roblox engine API (B05) and Blender API/manual (B06)

Related: [00 Master brief](../00%20Master%20brief.md) · [01 Chapter plan](../01%20Chapter%20plan.md) · [02 Note ledger plan](../02%20Note%20ledger%20plan.md) · batch lists [batch_05](../ledger_batches/batch_05.txt), [batch_06](../ledger_batches/batch_06.txt) · prior ledgers [Spider-Man 323 ledger 05](../../Spider-Man%20Ultimate%20323/ledgers/ledger_05.md), [ledger 06](../../Spider-Man%20Ultimate%20323/ledgers/ledger_06.md)

One entry per path, in batch order: B05 first (`batch_05.txt`, 290 paths, ids L0506-0001…L0506-0290), then B06 (`batch_06.txt`, 472 paths, ids L0506-0291…L0506-0762), grouped under `##` headings by folder. Fields and verdicts follow the ledger plan §2; shot, beat, contact, effect, module, chapter and QA ids are the master brief's. "Proposal for Cn" marks a change the brief has not made; reconciliation decides.

**How this batch was read.** No Studio, no web, no media viewed. Gists are reused from the Spider-Man 323 ledgers 05/06 where accurate (both cover exactly these paths in this order; checked path by path), and every verdict, "Applies to", "How" and "Check" is written fresh for THE HALLWAY. Stubs and manual pages were judged on title, summary and member description; the notes behind every APPLIED or CONSTRAINT verdict that the 324 modules call (Camera, CameraType/Subject, Workspace.CurrentCamera, Beam.FaceCamera, Trail.FaceCamera, ParticleEmitter.EmissionDirection/Squash, Lighting:GetSunDirection, GuiService.ReducedMotionEnabled, Instance.Archivable, RunService.BindToAnimation/PreAnimation) and the Beyond the Dark architecture page were opened and their descriptions read. Facts about the place come from the brief §2 and the 323 ledgers' offline reading (`UltimateClient101`'s render binding, `CinematicActors104`'s pose path), not from a new read of the place file.

**Default verdicts.** `APPLIED` where a 324 module (or an unchanged module it runs through) uses the API, with the member and value; `CONSTRAINT` for the animation-asset pipeline the brief forbids (rule 1.2.3: no uploaded Animation, Animator writes or tracks; the composer is the only joint writer) and engine facts the build must respect (TweenService clocks, Trails banned, sun leakage); `NOT-APPLICABLE` for the rest. Every Blender page in B06 is `NA-BLENDER` (no Blender use is planned, brief rule 1.2.10), or `NA-DUPLICATE` citing the first full entry of its group; where the 323 ledger found a transferable idea, the reason names where 324 already carries it. Near-identical stubs are grouped the same way; every path still has its own entry.

## Counts

| Batch | APPLIED | CONSTRAINT | REFERENCE | SUPERSEDED | NOT-APPLICABLE | Total |
|---|---|---|---|---|---|---|
| B05 | 11 | 34 | 18 | 5 | 222 | 290 |
| B06 | 0 | 0 | 0 | 0 | 472 | 472 |
| **All** | 11 | 34 | 18 | 5 | 694 | 762 |

| NOT-APPLICABLE reason codes | NA-API | NA-BLENDER | NA-DUPLICATE | NA-UI | NA-GAMEPLAY | NA-RECORD |
|---|---|---|---|---|---|---|
| B05 | 108 | 0 | 100 | 8 | 5 | 1 |
| B06 | 0 | 202 | 270 | 0 | 0 | 0 |
| **All** | 108 | 202 | 370 | 8 | 5 | 1 |

Entry count: 762 = 290 (batch_05.txt) + 472 (batch_06.txt).

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Code Examples\Subjects

### L0506-0001 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Code Examples\Subjects\04 Animation rigs and character presentation.md`
- **Gist:** Index of official rig, animation-event and appearance snippets, warning that R15, facial or creation-tool samples prove nothing about a classic R6 rig.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderChoreography324, CinematicActors104 (unchanged), VaderStage324 trooper rigs; C2, C3, C7; QA-ANI-01, QA-CON-05
- **How:** All seven actors (Vader, the target, T1–T5) are R6 Motor6D rigs posed by the composer in the §9.5 convention; no R15, FACS or AnimationConstraint sample from this index is adapted. Poses are cosmetic: the only gameplay outcome is the server's single DamageAt 19.30.
- **Check:** QA-ANI-01, QA-CON-05

### L0506-0002 · S00–S12
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Code Examples\Subjects\05 Camera viewports and cinematic framing.md`
- **Gist:** Index of camera snippets, warning that sample code neither coordinates camera ownership nor proves cinematic quality; define acquire, release and interruption first.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderDirector324 camera lease (brief §9.7); C1, C7; QA-LIF-03, QA-LIF-05, QA-CAM-05
- **How:** The 323 lease is copied with the attribute `CameraLease324`: acquire saves CFrame, Focus, FieldOfView, CameraType, CameraSubject and mouse state; release is idempotent and skips the camera if a foreign lease took over (QA-LIF-05); the interrupts at 2.0, 4.31, 13.2, 14.07, 19.31 and 23.0 all restore. Of the samples only `Camera:WorldToViewportPoint` is reused (the QA-CAM-05/-10/-11 probes); `Camera:Interpolate` never.
- **Check:** QA-LIF-02, QA-LIF-03, QA-LIF-05, QA-CAM-05

### L0506-0003 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Code Examples\Subjects\11 Physics movement and spatial contact.md`
- **Gist:** Index of spatial-query, movement and physics snippets: keep cosmetic motion apart from authoritative contact and verify frames and ownership on the real rig.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderStage324, VaderChoreography324 (static hall space H, brief §4.1); C3, C7; QA-ANI-12, QA-ANI-13
- **How:** K-01…K-12 and D1–D5 are authored witnesses on anchored, non-colliding doubles in H; nothing is simulated and damage stays server-side. With no moving train the set needs no per-frame moves. Proposal for C7: place each trooper rig's parts with one `workspace:BulkMoveTo(parts, cframes, Enum.BulkMoveMode.FireCFrameChanged)` per frame if seven-actor posing exceeds the §9.8 0.30 ms composer budget.
- **Check:** QA-ANI-12, QA-ANI-13

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\art\accessories\creating

### L0506-0004 · S06, S08, S11
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\art\accessories\creating\test-poses.md`
- **Gist:** Blender clothing step: rotate armature bones through natural poses to confirm a layered shirt deforms well before it goes to Studio.
- **Verdict:** REFERENCE
- **Applies to:** QA-VIS stills; §3.3 costume kept; C2, C3
- **How:** Nothing is skinned, but testing extremes transfers: the QA-VIS stills at `V_PIN`, `V_CATCH`, `V_WINDUP` and the opponent's `TG_CAUGHT` back-arch also check that the kept costume (cape, armour, weapon) does not clip or detach and that Vader's cape clears the blade.
- **Check:** QA-VIS, QA-ANI-12

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\art\characters

### L0506-0005 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\art\characters\export-avatar-animations-from-maya.md`
- **Gist:** Maya export checklist for R15 avatar animations: exact joint names, muted root translation so clips play in place, baked FBX, test in the editor.
- **Verdict:** REFERENCE
- **Applies to:** VaderChoreography324 root segments vs clip layers; C2, C7; QA-ANI-05
- **How:** The in-place rule is the composer's root ownership: clip layers (LocoPack322 Walk legs, MovePack323 Jump/Land, HitPack323) contribute joint rotations only, while travel comes from root segments (V0 → VA → VB → VS keys, the leap and throw ballistics). A clip with baked travel would slide his planted soles (K-07).
- **Check:** QA-ANI-05, QA-ANI-06

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\art\characters\facial-animation

### L0506-0006 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\art\characters\facial-animation\animate-heads.md`
- **Gist:** Animate dynamic heads with FACS tracks, the Face Animation Editor or webcam capture, then publish the head animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no face is animated: Vader's helmet has none and the opponent's kept head reads through Neck keys (scanning at TG0, the K-01 strain).
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\avatar

### L0506-0007 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\avatar\animation-packs.md`
- **Gist:** How to build and sell Marketplace locomotion packs: nine looping R15 CurveAnimation clips, uploaded and assembled in Studio for a fee.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Marketplace publishing of R15 locomotion clips; 324 uploads nothing (rule 1.2.3) and his walk is keyed or read from in-place pack data (§9.4).
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\avatar\dynamic-heads

### L0506-0008 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\avatar\dynamic-heads\facs-poses-reference.md`
- **Gist:** Catalogue of the 50 FACS base poses a dynamic head stores, the 17 required for Marketplace heads, and corrective combinations.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — facial-rig pose catalogue; no face rig is driven in the cut (masked Vader, the opponent's head kept as cloned).
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\characters

### L0506-0009 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\characters\adaptive-animation.md`
- **Gist:** Adaptive Animation lets custom rigs play R15 animations by mapping joints and a T-pose through HumanoidRigDescription and DigitsRigDescription.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — retargeting for custom or R15 rigs; the seven rigs are R6 and posed directly, and target scales 0.8–2.0 use the §9.6 solver.
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\creator-programs

### L0506-0010 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\creator-programs\brand-developer-directory.md`
- **Gist:** Eligibility and application for Roblox's brand partner programme and developer directory.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — a business programme page matched on its title; no engine feature or craft content for the cut.
- **Check:** —

### L0506-0011 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\creator-programs\research-panel.md`
- **Gist:** Invitation-only user research panel run with a survey partner (currently paused).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — a paused research-panel programme page with no engine or craft content.
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\build-it-play-it-island-of-move

### L0506-0012 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\build-it-play-it-island-of-move\adding-animations.md`
- **Gist:** Tutorial wires a published victory animation to touch parts, loading it on the player's Humanoid from a shared module.
- **Verdict:** SUPERSEDED
- **Applies to:** —
- **How:** Superseded by brief rule 1.2.3 (no uploads) and §9.4: the doubles have no Animator, and every body motion, the troopers' included, is a `VaderData324` layer sampled on τ, not a touch-triggered track.
- **Check:** QA-CON-05

### L0506-0013 · S03, S06, S07
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\build-it-play-it-island-of-move\adding-the-second-pose.md`
- **Gist:** Place the second key pose mid-timeline, posing torso-connected parts first and working outward, then loop playback to judge it.
- **Verdict:** REFERENCE
- **Applies to:** `VaderData324.poses` (§7.4); C2; QA-ANI-01
- **How:** R6 key order: Root first, then shoulders and hips, Neck last, so the head can lead: the 5.60 head turn in S03 precedes any body change (the dossier's small head turn before action) and `V_PIN`'s arm rises only after his head finds T3. Keys are judged in motion in `VaderUltPreview324`, never as stills only.
- **Check:** QA-ANI-01, QA-VIS

### L0506-0014 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\build-it-play-it-island-of-move\animating-parts.md`
- **Gist:** Tween tutorial: TweenService moves or rotates a part from start to goal with an easing style and direction, optionally repeating and reversing.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderChoreography324, VaderStage324 (panels, strobes), VaderFX324 (blade growth, ripples); brief §8.1 clocks; C4, C7
- **How:** Nothing on τ or real t may be a TweenService tween: tweens keep their own clock, ignore the K-01/K-05 holds and the 12.85–13.90 rate map, and cannot follow the harness's stepped clock. The 0.18 s ignition, 0.15 s retraction, panel deaths and strobe envelopes are pure functions of t or τ; `TweenService:GetValue` is allowed only as an easing helper.
- **Check:** QA-FPS-02, QA-FPS-03, QA-LIF-03

### L0506-0015 · S04, S07, S09, S11
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\build-it-play-it-island-of-move\animations-and-feedback.md`
- **Gist:** Every player action needs a visible reaction; a hit that produces no response reads as a broken game.
- **Verdict:** REFERENCE
- **Applies to:** K-02, K-04, K-06, K-05; C3; QA-ANI-18
- **How:** Every cause gets a visible answer: D3's rebound sparks on C2 and T2 drops (8.05); the push throws T4/T5 into the walls (12.05/12.10); the flick throws the opponent (14.65) onto TL (15.00); K-05 brings sparks and the collapse (19.37). Each reaction starts at least 2 frames after its cause.
- **Check:** QA-ANI-18, QA-VIS

### L0506-0016 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\build-it-play-it-island-of-move\change-the-animation.md`
- **Gist:** Swap a template's default walk animation id for your published one; troubleshoot loops by matching first and last poses.
- **Verdict:** SUPERSEDED
- **Applies to:** —
- **How:** Superseded by rule 1.2.3 and §9.4: no AnimationId is set; gameplay locomotion stays the owner's pack and the cut's walk is spec data. The loop-seam tip is carried by L0506-0021.
- **Check:** —

### L0506-0017 · S03–S12
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\build-it-play-it-island-of-move\create-the-first-pose.md`
- **Gist:** Pose the figure by rotating parts with handles, orbiting the view while posing because a pose can read from one side only.
- **Verdict:** REFERENCE
- **Applies to:** §7.4 signature poses; C1, C2; QA-VIS
- **How:** Each signature pose is reviewed from its shot camera and one perpendicular harness view: `V_CATCH` at both ends of the S08 orbit (about 50° apart), `V_WINDUP` side-on in S11 and frontally as in S10b, `V_FINAL` from the low door lens of S12. A pose that reads from one side only fails.
- **Check:** QA-VIS, QA-CAM-10

### L0506-0018 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\build-it-play-it-island-of-move\creating-animations.md`
- **Gist:** Open the Animation Editor on a provided figure, turn off snapping and use the editor camera keys before posing.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Animation Editor set-up; 324 keys are spec tables interpolated by the composer, with Eclipse used for review only (rule 1.2.10).
- **Check:** —

### L0506-0019 · S07, S09, S11
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\build-it-play-it-island-of-move\designing-poses.md`
- **Gist:** Break a move into key poses (rest, anticipation crouch, extreme, return), exaggerate the extreme, add poses for anticipation and retime keys for snap.
- **Verdict:** REFERENCE
- **Applies to:** `V_PUSH`, `V_FLICK`, `V_WINDUP`, `V_STROKE_END`; C2; QA-ANI-09
- **How:** The brief's phases already follow it: push wind 11.55 before the 11.80 push, the held wind-up 18.45–19.18 before the 7-frame stroke, the flick after the K-01 hold. Extremes are held briefly but not exaggerated into flourishes (the dossier's economical gestures); R6 body drops come from Root translation.
- **Check:** QA-ANI-09, QA-VIS

### L0506-0020 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\build-it-play-it-island-of-move\exporting-animations.md`
- **Gist:** Publish the finished animation to Roblox from the Animation Editor and copy its asset id for scripts.
- **Verdict:** SUPERSEDED
- **Applies to:** —
- **How:** Superseded by brief rule 1.2.3: no animation is published and nothing is uploaded.
- **Check:** —

### L0506-0021 · S01, S02, S10, S12
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\build-it-play-it-island-of-move\looping-animations.md`
- **Gist:** Copy the first pose to the end before adding the middle pose so a looping animation repeats without a jump.
- **Verdict:** REFERENCE
- **Applies to:** breath layer (C2 §6), `TG_GUARD` noise, TacPack323 aim stances; C7; QA-ANI-01, QA-ANI-16
- **How:** Looped layers must close cleanly: the breath layer (in 1.2 s, out 1.6 s, a 2.8 s cycle), the opponent's guard weight shifts and the troopers' aim stances. Proposal for C7: at `new()` compare each looped clip's last and first frame per joint against the QA-ANI-01 limit and log a failing seam; noise layers are seamless as summed sines.
- **Check:** QA-ANI-01, QA-ANI-16

### L0506-0022 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\build-it-play-it-island-of-move\sharing-animations.md`
- **Gist:** Share animations as RBXM files of the rig's AnimSaves KeyframeSequences and import them into other rigs.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — RBXM KeyframeSequence sharing; nothing is imported, the clip data already lives in the place's packs (§9.4).
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\lesson-plans

### L0506-0023 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\lesson-plans\animate-in-roblox-lesson.md`
- **Gist:** Lesson plan: plan a motion, gather pictures or act it out, pose key poses, review from several angles, then redesign from feedback.
- **Verdict:** REFERENCE
- **Applies to:** reference receipts (rule 1.2.9); C6, C8; QA-VIS
- **How:** The same loop as the owner's reference-first rule: M1 (Rogue One) is labelled memory/description because the vault holds no file of it; the M2 corridor evidence sheets and M4 Disorder frames are opened and receipted; review and redesign happen in the harness before any owner Play.
- **Check:** QA-VIS

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\lesson-plans\digital-citizenship

### L0506-0024 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\lesson-plans\digital-citizenship\animating-characters.md`
- **Gist:** Classroom lesson: plan, reference and pose a custom walk, swap it in by script, then improve it from peer feedback.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same lesson loop as L0506-0023; its script swap is superseded as in L0506-0016.
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\support

### L0506-0025 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\support\education-contact-form.md`
- **Gist:** A one-line link to the education team's contact survey.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — a one-line contact link with no engine or craft content.
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\includes\studio

### L0506-0026 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\includes\studio\camera-controls.md`
- **Gist:** Key and mouse table for flying the Studio editor camera (WASD, Q/E, F focus, orbit, pan, zoom).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — editor navigation; shot cameras and harness views are set by script from `VaderData324.camera`, never flown.
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\physics\constraints

### L0506-0027 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\physics\constraints\animation.md`
- **Gist:** AnimationConstraint drives two attachments toward an animated transform, either snapping kinematically or following it with limited force and torque.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — AnimationConstraint simulation; the doubles' joints are disabled and parts placed directly, nothing is simulated (R6 check in L0506-0032).
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\production\promotion

### L0506-0028 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\production\promotion\search-ads.md`
- **Gist:** How keyword search ads promote an experience in Roblox search results.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — an advertising product page with no engine feature or craft content.
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes

### L0506-0029 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\Animation.md`
- **Gist:** An Animation instance points to an uploaded animation asset through AnimationId; whether its tracks replicate depends on where the Animator was created.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderData324 and every 324 module (rule 1.2.3); VaderStage324 trooper rigs; C7, C8; QA-CON-05
- **How:** No Animation or AnimationId exists in 324, and QA-CON-05 fails a build that creates one. The troopers are cloned from `StarterPlayer.StarterCharacter`, which may carry an Animate script and Animator. Proposal for C7/C8: the stage strips Animate, Animator and every script from each trooper clone before posing, and the QA-CON-05 lint covers those rigs too.
- **Check:** QA-CON-05, QA-ANI-01

### L0506-0030 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\AnimationClip.md`
- **Gist:** Abstract base of animation data (KeyframeSequence, CurveAnimation) exposing Length (zero until loaded), Loop and Priority.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderChoreography324 clip cache (§9.4); readiness (§9.7); C7
- **How:** LocoPack322, MovePack323, HitPack323 and TacPack323 data are decoded once at `new()` from in-place modules, so lengths are known at once; an engine AnimationClip reports Length 0 until downloaded and would eat into the ≤ 1.00 s black readiness hold.
- **Check:** QA-LIF-01

### L0506-0031 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\AnimationClipProvider.md`
- **Gist:** Service that downloads AnimationClips by asset id, issues temporary local preview ids and lists a user's animations; it replaces KeyframeSequenceProvider.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderChoreography324, VaderUltPreview324; rule 1.2.3; C7
- **How:** Never called: there is nothing uploaded to fetch, a network yield would delay the first frame past the 1.00 s readiness cap, and the harness previews the composer's own output on a stepped clock, so temporary preview ids are not needed.
- **Check:** QA-LIF-01

### L0506-0032 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\AnimationConstraint.md`
- **Gist:** AnimationConstraint replaces Motor6D in upgraded R15 avatar rigs: read-only C0/C1 aliases, Animator-written Transform, optional force-based physics.
- **Verdict:** CONSTRAINT
- **Applies to:** CinematicActors104 (unchanged), VaderStage324 trooper rigs, VaderChoreography324; C7, C8; QA-ANI-01
- **How:** The pose path disables JointInstance edges; an AnimationConstraint is not one, so a rig from an upgraded R15 avatar would not pose. Proposal for C7/C8: at `new()` assert that RootJoint, Neck, both shoulders and both hips resolve to Motor6D on all seven rigs, and swap a failing trooper for a stand-in.
- **Check:** QA-ANI-01, QA-LIF-06

### L0506-0033 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\AnimationController.md`
- **Gist:** A shell that creates an Animator for non-Humanoid models; its own LoadAnimation and GetPlayingAnimationTracks are deprecated.
- **Verdict:** CONSTRAINT
- **Applies to:** CinematicActors104 clone pass, VaderStage324 (troopers, door, crates); C7
- **How:** No AnimationController is added to a double, a trooper or any set piece: it would create an Animator able to write joints. Trooper Humanoids exist for appearance only (or are removed) and the composer is the only joint writer.
- **Check:** QA-ANI-01, QA-CON-05

### L0506-0034 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\AnimationNodeDefinition.md`
- **Gist:** One node of an animation graph (clip, blend, mask, speed…), identified by NodeId and wired to others through named input pins.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — animation graphs need an Animator and uploaded clips; the composer's layer stack plays that role (mapping in L0506-0058).
- **Check:** —

### L0506-0035 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\AnimationRigData.md`
- **Gist:** Child of an AnimationClip recording the R15 rig the clip was authored on.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — R15 authoring metadata; 324 samples R6 clip data in the §9.5 convention.
- **Check:** —

### L0506-0036 · S01–S12
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\AnimationTrack.md`
- **Gist:** Playback handle for one animation: priority, weight with fade time, speed, time position, looping, markers and stop events.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderChoreography324 body layers (§9.3); C2, C3, C7; QA-ANI-01, QA-ANI-02
- **How:** No track plays, but its model names the layer fields C7 documents: Play(fade, weight, speed) → blendIn, weight, speed; Stop(fade) → blendOut; TimePosition → from; Priority → layer order. Layer time runs on τ, so the 0.2 rate of S08 slows every clip at once; no blend is implicit, so each deflection layer over the walk declares its window.
- **Check:** QA-ANI-01, QA-ANI-02, QA-ANI-19

### L0506-0037 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\Animator.md`
- **Gist:** The Animator plays and replicates AnimationTracks; distant characters can be LOD-throttled, reusing the previous frame's pose.
- **Verdict:** CONSTRAINT
- **Applies to:** CinematicActors104 (destroys the Animator), VaderStage324 troopers, VaderChoreography324 (sole joint writer); C7, C8; QA-ANI-01
- **How:** CinematicActors104 destroys the clone's Animator and disables its Motor6Ds, so no throttled evaluation or second writer can stutter a joint. The troopers are built by the stage, not by that module. Proposal for C8: the QA-ANI-01 probe asserts that none of the seven rigs holds an Animator, AnimationController or AnimationTrack.
- **Check:** QA-ANI-01, QA-CON-05

### L0506-0038 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\ArcHandles.md`
- **Gist:** Interactive 3D rotation arcs drawn around an adornee for tools and plugins.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — interactive 3D editing handles; the cinematic has no interactive 3D UI.
- **Check:** —

### L0506-0039 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\AudioSearchParams.md`
- **Gist:** Search filters (title, artist, album, duration, subtype) for AssetService audio searches.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — `Q.Vader324` uses only `CinemaCues264` bank ids and existing `HeroVO_DarthVader_*` attributes; breath and saber are bank approximations (C5), never searched.
- **Check:** —

### L0506-0040 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\AvatarCreationService.md`
- **Gist:** Service for in-experience avatar creation: auto-setup of custom models, generation, validation and publishing prompts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — avatar creation; the doubles clone the live characters and keep their costumes (§3.3).
- **Check:** —

### L0506-0041 · S00–S12
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\Camera.md`
- **Gist:** The client's view: CFrame, CameraType, CameraSubject, vertical FieldOfView clamped 1–120, Focus for render priority, near plane, projection and ray helpers.
- **Verdict:** APPLIED
- **Applies to:** VaderDirector324 lease and `Update` (§9.7); every shot; C1, C4, C7; QA-CAM-01…07, QA-CAM-11
- **How:** Each frame the director writes Scriptable, CFrame with roll baked in (never `SetRoll`), FieldOfView (S01 52 → 48, S02 ~30–34°) and Focus. Scriptable stops Focus updating, and the engine prioritises lighting near Focus, which in a hall lit only by strobes and the blade decides how the blade light renders. Proposal for C1: in S02 and S04 put Focus on Vader, about 20 studs out, never at the lens.
- **Check:** QA-CAM-01, QA-CAM-05, QA-CAM-11, QA-VFX-08

### L0506-0042 · S00–S12
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\ChatInputBarConfiguration.md`
- **Gist:** Settings of TextChatService's default chat input bar (enabled, colours, font, focus, channel), separate from the chat window's configuration.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderDirector324 UI hide/restore (rule 1.2.8, HUD hidden); C7, C8; QA-LIF-02
- **How:** The place runs TextChatService, so hiding chat through `SetCoreGuiEnabled` may leave the input bar. C8 checks on a client; if it stays, the director saves and clears `ChatInputBarConfiguration.Enabled` and `ChatWindowConfiguration.Enabled` and restores them on every exit, the fallback and kill-switch paths included.
- **Check:** QA-LIF-02, QA-VIS

### L0506-0043 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\ConfigSnapshot.md`
- **Gist:** A versioned, possibly per-player snapshot of experience configuration values with refresh and change signals.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — cut timings live in the `-- 324y` block of `UltimateConfig101` and in `VaderData324`, not in remote configuration.
- **Check:** —

### L0506-0044 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\CurveAnimation.md`
- **Gist:** Clip type storing one curve per animated channel (position, Euler or quaternion rotation, FACS floats); it must be uploaded before playback.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderChoreography324 key evaluation (§9.3); C7; QA-ANI-01, QA-ANI-02
- **How:** Not used (it needs an upload), but its quaternion channel restates the rule: rotations are quaternions evaluated by slerp/squad, never Euler curves. It matters most in the 7-frame stroke (19.18–19.30), where a long-way spin would break 30°/frame.
- **Check:** QA-ANI-01, QA-ANI-02

### L0506-0045 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\Keyframe.md`
- **Gist:** A Keyframe holds the Poses for one moment of an animation; its Time places them and its markers fire named events during playback.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderData324 `keys` layers (§9.3); event table (§8.3); C7
- **How:** No Keyframe exists at runtime; spec rows `{t, pose, ease, hold}` play the role, body keys in τ and camera, strobe and flash keys in real t (§9.3 item 5), with every named moment in the §8.3 event table rather than keyframe names.
- **Check:** QA-ANI-01, QA-CON-02

### L0506-0046 · S04, S05, S08, S11
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\KeyframeMarker.md`
- **Gist:** A named marker on a keyframe fires an event (with an optional value) whenever playback reaches it.
- **Verdict:** CONSTRAINT
- **Applies to:** clip-layer `from`/`speed` (§9.3); events §8.3; C2, C3, C7; QA-ANI-10
- **How:** Clip-local moments must land on events through the τ map: for a library clip used at a deflection or K-05, `from + ∫speed dτ` from layer start to the event equals the clip's impact time. A clip spanning 12.85–13.90 integrates over τ (rate 0.2), so a start given in real t is converted with `C.Tau` first.
- **Check:** QA-ANI-10, QA-ANI-18

### L0506-0047 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\KeyframeSequence.md`
- **Gist:** Container of Keyframes with Loop and Priority; a temporary hash id allows local preview before upload, and the last keyframe sets the length.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderData324; rule 1.2.10 (Eclipse for review); C7
- **How:** No KeyframeSequence plays or ships. If Eclipse review output is reused, it is read only in Edit mode and converted into `VaderData324.poses`/keys tables; nothing is published.
- **Check:** QA-CON-05

### L0506-0048 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\KeyframeSequenceProvider.md`
- **Gist:** Deprecated service that fetches KeyframeSequences by id, registers temporary preview ids and lists a user's animations.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderChoreography324, VaderDirector324 readiness (§9.7); C7
- **How:** Never called: nothing is uploaded to fetch, and a yielding fetch at start would stretch the black readiness hold beyond its 1.00 s cap. Its successor (L0506-0031) is equally unused.
- **Check:** QA-LIF-01

### L0506-0049 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\NumberPose.md`
- **Gist:** A NumberPose stores one FACS control value (clamped 0–1) inside a facial KeyframeSequence.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — FACS number poses for facial animation; no face rig is animated in the cut.
- **Check:** —

### L0506-0050 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\Pose.md`
- **Gist:** A Pose stores the CFrame the animation system writes into Motor6D.Transform for the joint above its named part, leaving C0 and C1 untouched.
- **Verdict:** CONSTRAINT
- **Applies to:** CinematicActors104 pose path (unchanged); §9.5 pose convention; C2, C7
- **How:** The doubles' Motor6Ds are disabled and parts placed as `Part0 · C0 · (C0rot⁻¹ · pose · C0rot) · C1⁻¹`, so 324 poses live in torso space; a value copied from an editor or Eclipse pose converts by `pose = C0rot · Transform · C0rot⁻¹`. Authored in each actor's own facing frame, since he travels +z (§9.5 note).
- **Check:** QA-ANI-01

### L0506-0051 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\PoseBase.md`
- **Gist:** Base class of Pose and NumberPose, carrying the easing style and direction used to travel to the next pose; its weight is deprecated.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderData324 `keys` `ease` field (§9.3); C2, C3, C7
- **How:** In Roblox the ease stored on a pose shapes the segment leaving it. Proposal for C7: state that a key's `ease` governs the segment from that key to the next, so C2/C3 authors and any Eclipse-derived keys agree.
- **Check:** QA-ANI-01

### L0506-0052 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\ScreenshotCapture.md`
- **Gist:** Result object for a player-facing screenshot taken through CaptureService.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — player screenshot result object; evidence stills come from the Edit-mode harness (L0506-0054).
- **Check:** —

### L0506-0053 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\ScreenshotHud.md`
- **Gist:** Player screenshot overlay with camera and close buttons, experience-name banner and avatar visibility options.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — player screenshot overlay outside the cinematic layer, which hides HUD and other UI (rule 1.2.8).
- **Check:** —

### L0506-0054 · S01–S12
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\StudioScreenshotCapture.md`
- **Gist:** Studio-only (plugin security) capture result holding an RGBA8 or PNG buffer of a viewport screenshot, with status, errors and a resize helper.
- **Verdict:** REFERENCE
- **Applies to:** VaderUltPreview324; C8; QA-VIS
- **How:** A candidate route for the QA-VIS stills (panel deaths, ignition, mask, each deflection, pin, push, clash frame 14.05, throw, walk, stroke, final image): step the harness clock, capture PNG, save under `04 Characters and Pop Culture/SMASH Roster/Media/Darth Vader 324/`. A correct dark frame can look like a failed capture, so each receipt names the route and exposure.
- **Check:** QA-VIS

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\datatypes

### L0506-0055 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\datatypes\CatalogSearchParams.md`
- **Gist:** Parameters for avatar catalogue searches: keyword, price range, sort, category, sales type, asset and bundle types.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — catalogue search; costumes come from the live characters, nothing is searched or bought.
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums

### L0506-0056 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\AnimationClipFromVideoStatus.md`
- **Gist:** Progress and outcome codes for turning a player-uploaded video (one person, at most 15 s) into an AnimationClip on the server.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — video-to-animation creates new animation data and uploads (rule 1.2.3).
- **Check:** —

### L0506-0057 · S02, S05, S08, S10
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\AnimationNodeBlendMode.md`
- **Gist:** How a one-shot graph node layers over its base pose: Over replaces by blend weight, Add stacks additively by weight, Subtract removes.
- **Verdict:** REFERENCE
- **Applies to:** `keys` layer `mode` (§9.3); C2, C7; QA-ANI-01
- **How:** Gives C7 the meaning of the two modes: `override` slerps masked joints toward the layer pose by weight (the deflection arm layers over the walk); `additive` multiplies a rotation delta by weight (the ≤ 2° breath layer, the ≤ 2° K-01 hold tremor, the opponent's guard noise). Subtract has no use.
- **Check:** QA-ANI-01, QA-ANI-19

### L0506-0058 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\AnimationNodeType.md`
- **Gist:** Catalogue of animation-graph node types: clip, select, priority-select, sequences, over/add/subtract, one-shot, 1D/2D blends, mask, speed and output.
- **Verdict:** REFERENCE
- **Applies to:** VaderChoreography324 layer kinds (§9.3); C7
- **How:** The graph needs uploaded clips, but its parts map onto the composer: ClipNode → `clip`, Over/Add → modes, OneShot → reaction clips with blends, Speed → `speed`, Mask → `mask`. Proposal for C7: allow fractional masks (`mask = {Root = .3, Right = 1}`) so a deflection moves the right arm fully and the Root slightly without breaking the walk's hips.
- **Check:** QA-ANI-01, QA-ANI-05

### L0506-0059 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\AnimationPriority.md`
- **Gist:** Concurrent tracks are evaluated per joint from the highest priority down until their weights reach 1; equal priorities blend by weight.
- **Verdict:** REFERENCE
- **Applies to:** VaderChoreography324 layer order (§9.3); C7; QA-ANI-01
- **How:** Spec order is priority (later layers win on masked joints). C7 states it so the stacked walk, deflection, look and breath layers never leave a joint half-owned when D5 (9.55) ends and the walk takes the arm back.
- **Check:** QA-ANI-01, QA-ANI-16

### L0506-0060 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\AnimatorRetargetingMode.md`
- **Gist:** Whether the Animator adapts animations to each character's body proportions (default, disabled, enabled).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no Animator retargets anything; target scales use the §9.6 solver.
- **Check:** —

### L0506-0061 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\AvatarChatServiceFeature.md`
- **Gist:** Bit flags for voice and camera-driven avatar chat features at universe, place, user and moderation level.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — voice and camera chat features; the cut's sound is `Q.Vader324` and existing VO.
- **Check:** —

### L0506-0062 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\AvatarContextMenuOption.md`
- **Gist:** Default actions of the avatar context menu (friend, chat, emote, inspect).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — a player menu outside the cinematic layer.
- **Check:** —

### L0506-0063 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\AvatarSettingsAnimationClipsMode.md`
- **Gist:** Whether an experience overrides individual avatar locomotion clips or leaves them to the pack setting (both items deprecated).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — gameplay locomotion setting; the doubles run no Animate script.
- **Check:** —

### L0506-0064 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\AvatarSettingsAnimationPacksMode.md`
- **Gist:** Which base locomotion pack avatars use: the player's own, or a forced standard R15 or R6 set.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — gameplay avatar locomotion setting; the cut's motion comes from the composer.
- **Check:** —

### L0506-0065 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\CameraMode.md`
- **Gist:** Classic third-person versus locked first-person for Player.CameraMode, and the default controls of each.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — the camera is Scriptable whatever the mode; first-person hiding is handled at clone time (L0506-0238).
- **Check:** —

### L0506-0066 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\CameraNavigationModel.md`
- **Gist:** Studio editor navigation style: classic Roblox or industry-compatible.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Studio editor navigation setting, not a runtime camera.
- **Check:** —

### L0506-0067 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\CameraPanMode.md`
- **Gist:** Mobile pan behaviour of the default camera: swipe to pan or edge bump.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — mobile panning; the Scriptable lease ignores player camera input.
- **Check:** —

### L0506-0068 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\CameraSpeedAdjustBinding.md`
- **Gist:** Which gesture adjusts the Studio camera's fly speed instead of zooming.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Studio editor preference with no runtime effect.
- **Check:** —

### L0506-0069 · S00–S12
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\CameraType.md`
- **Gist:** Camera behaviour modes for the default scripts: Fixed, Attach, Watch, Track, Follow, Custom (default), Scriptable (no default behaviour), Orbital.
- **Verdict:** APPLIED
- **Applies to:** VaderDirector324 lease (§9.7); C7; QA-LIF-02, QA-LIF-05
- **How:** `Enum.CameraType.Scriptable` is written every frame from `new()` until restore, so the PlayerModule never moves the shot camera, the S08 real-clock orbit included; restore writes back the saved type only while `CameraLease324` is still ours.
- **Check:** QA-LIF-02, QA-LIF-05

### L0506-0070 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\ClientAnimatorThrottlingMode.md`
- **Gist:** Workspace-wide switch for client animation throttling: default, disabled or enabled.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — throttling acts on Animators; the rigs have none and are posed every rendered frame (L0506-0037).
- **Check:** —

### L0506-0071 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\ComputerCameraMovementMode.md`
- **Gist:** The desktop camera movement mode in use: classic, follow, orbital or camera toggle.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — a player camera setting, unused while the lease holds a Scriptable camera.
- **Check:** —

### L0506-0072 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\ConfigSnapshotErrorState.md`
- **Gist:** Whether an experience-config snapshot loaded or failed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — remote configuration is not used (L0506-0043).
- **Check:** —

### L0506-0073 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\CustomCameraMode.md`
- **Gist:** Legacy player camera modes: default, classic or follow.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — legacy player camera setting, not read under the Scriptable lease.
- **Check:** —

### L0506-0074 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\DevCameraOcclusionMode.md`
- **Gist:** How the default camera treats obstructions: zoom in past them, or make them locally translucent (Invisicam).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — default occlusion is suspended under Scriptable; corridor clearance is authored and tested instead (QA-CAM-04: 0.6 to the set, 0.5 to actors).
- **Check:** —

### L0506-0075 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\DevComputerCameraMovementMode.md`
- **Gist:** Developer override of the desktop camera movement mode (user choice, classic, follow, orbital, toggle).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — gameplay camera configuration the lease neither reads nor changes.
- **Check:** —

### L0506-0076 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\DevTouchCameraMovementMode.md`
- **Gist:** Developer override of the touch-device camera mode.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — gameplay camera configuration on touch devices.
- **Check:** —

### L0506-0077 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\DialogPurpose.md`
- **Gist:** Icon shown on an NPC Dialog bubble: quest, help or shop.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — NPC dialog bubbles; any line in the cut is existing VO with a plain white subtitle.
- **Check:** —

### L0506-0078 · S01, S03, S10b, S12
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\EasingDirection.md`
- **Gist:** TweenInfo direction: In applies the style forward (slow start), Out in reverse (slow finish), InOut forward then reverse.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderData324 eases; CAM-PRESSURE push-ins (§3.5); C1, C7; QA-CAM-02
- **How:** The spec's `in`/`out` keep TweenService meaning: the S01 52 → 48 push and the S10b pressure push-in arrive with `out`/smooth (no snap), while the S09 and S11 FOV punches are impulses, not eases. C7 defines in = u³ and out = 1 − (1 − u)³ so no author or importer flips them (L0506-0083).
- **Check:** QA-CAM-02, QA-CAM-03

### L0506-0079 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\FacialAnimationStreamingState.md`
- **Gist:** Bit flags telling which audio- or video-driven facial animation streaming is active for a user or place.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — facial animation streaming flags; no face is animated.
- **Check:** —

### L0506-0080 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\FillDirection.md`
- **Gist:** Whether a UI grid or list layout fills horizontally or vertically.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — menu layout; the cinematic UI is letterbox bars, a cover and at most one subtitle label.
- **Check:** —

### L0506-0081 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\HoverAnimateSpeed.md`
- **Gist:** Flash rate of Studio's hover highlight, from 2 s to 0.1 s per cycle.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Studio editor preference.
- **Check:** —

### L0506-0082 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\PathfindingUseImprovedSearch.md`
- **Gist:** Whether PathfindingService uses its improved search algorithm.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — bot navigation; nothing in the cut paths anywhere.
- **Check:** —

### L0506-0083 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\PoseEasingDirection.md`
- **Gist:** Direction of a pose's easing curve; for legacy reasons In and Out mean the opposite of TweenService and most animation tools.
- **Verdict:** CONSTRAINT
- **Applies to:** any timing transcribed from editor or Eclipse data; C2, C7; QA-ANI-01
- **How:** A Roblox pose marked `In` behaves like a TweenService `Out`. Any ease copied into `VaderData324` from editor data swaps In and Out (InOut unchanged) and is re-checked in motion; the spec's own eases keep TweenService meaning (L0506-0078).
- **Check:** QA-ANI-01, QA-ANI-02

### L0506-0084 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\PoseEasingStyle.md`
- **Gist:** Pose interpolation styles: Linear (default), Constant snap, Elastic, Bounce, legacy Cubic with a direction bug between editor and runtime, and CubicV2.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderData324 `ease` vocabulary (§9.3); C2, C3, C7; QA-ANI-01
- **How:** The spec's `hold` acts like Constant, so it is allowed only where the next key repeats the pose or a cut follows. Elastic and Bounce get no spec name (twitch, rule 1.2.6); the opponent's stop at K-01 is a declared 2-frame overshoot-and-settle snap, not an elastic ease.
- **Check:** QA-ANI-01, QA-ANI-02

### L0506-0085 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\RestPose.md`
- **Gist:** Where the mesh importer takes a rig's rest pose from: the first clip, zeroed rotations, or a chosen clip.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — importer rest-pose option; nothing is imported for 324.
- **Check:** —

### L0506-0086 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\ScreenshotCaptureResult.md`
- **Gist:** Outcome of a player screenshot capture: success, generic error, no device support, no storage space.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — player screenshot outcome codes (L0506-0052).
- **Check:** —

### L0506-0087 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\ScrollingDirection.md`
- **Gist:** Axes along which a ScrollingFrame may scroll.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — menu scrolling.
- **Check:** —

### L0506-0088 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\SortDirection.md`
- **Gist:** Ascending or descending order for sorted DataStore and MemoryStore queries.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — data-store query order; the cut stores nothing.
- **Check:** —

### L0506-0089 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\StudioCaptureScreenshotFormat.md`
- **Gist:** Pixel format of a Studio capture buffer: raw RGBA8 (default) or a PNG file.
- **Verdict:** REFERENCE
- **Applies to:** VaderUltPreview324 evidence capture; C8; QA-VIS
- **How:** If the harness captures through `StudioCaptureService` (L0506-0054), it asks for `PNG` so stills save straight into `04 Characters and Pop Culture/SMASH Roster/Media/Darth Vader 324/` without re-encoding raw buffers.
- **Check:** QA-VIS

### L0506-0090 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\SwipeDirection.md`
- **Gist:** Direction of a touch-screen swipe passed by touch swipe events.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — touch swipe input; the cut takes no input.
- **Check:** —

### L0506-0091 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\TextDirection.md`
- **Gist:** Base paragraph direction for text objects: automatic from the first strong character, or forced left-to-right or right-to-left.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — a subtitle label (only if C5 plays a line) keeps the default `Auto` for English text.
- **Check:** —

### L0506-0092 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\TouchCameraMovementMode.md`
- **Gist:** Touch-device camera movement modes: default, classic, follow, orbital.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — player camera setting, unused under the lease.
- **Check:** —

### L0506-0093 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\WaterDirection.md`
- **Gist:** Deprecated enum once used to set terrain water flow direction.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated terrain water; the hall has no terrain or water.
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\resources\beyond-the-dark

### L0506-0094 · S01, S04, S05, S12
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\resources\beyond-the-dark\building-architecture.md`
- **Gist:** A showcase team built its station from a small modular palette of packaged meshes, shared trim sheets and SurfaceAppearances, routing paths around a visible goal.
- **Verdict:** REFERENCE
- **Applies to:** VaderStage324 hall (§4.2); G1; C4, C7
- **How:** A sci-fi station built from a few modular pieces on one grid is our corridor's logic: the v120 builder repeats ribs every 4 studs with recessed panels and ceiling light panels, and dressing comes only from existing `Vader264Assets` pieces. New trim sheets or SurfaceAppearance maps would be uploads (rule 1.2.3); the visible goal is the lit door crack.
- **Check:** QA-VIS, QA-CAM-04

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\tutorials\curriculums\animator

### L0506-0095 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\tutorials\curriculums\animator\play-your-animation.md`
- **Gist:** Publish the animation to get an animation id, then replace the template's default walk animation with it.
- **Verdict:** SUPERSEDED
- **Applies to:** —
- **How:** Superseded by brief rule 1.2.3 (no uploads): the cut's motion is composed at runtime and gameplay locomotion stays the owner's pack.
- **Check:** —

### L0506-0096 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\tutorials\curriculums\animator\work-with-the-animation-editor.md`
- **Gist:** Curriculum chapter: open the Animation Editor, pose a swim pose from several angles, copy it to the end for looping, add a torso-first second pose.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — its posing advice is carried by L0506-0013, L0506-0017 and L0506-0021; the editor itself is not used.
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\tutorials\use-case-tutorials\animation

### L0506-0097 · S04, S05, S10
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\tutorials\use-case-tutorials\animation\create-an-animation.md`
- **Gist:** Walk-cycle tutorial: four key poses per step (contact, low, passing, high), personality through exaggeration, review slowed down and from many angles, then publish.
- **Verdict:** REFERENCE
- **Applies to:** Vader's steps 6.70…9.70 and 15.30…18.30 (K-07); C2; QA-ANI-05
- **How:** Proposal for C2: key his 0.75 s steps with the four-pose breakdown, contact 6.70, low ≈ 6.89, passing ≈ 7.08, high ≈ 7.26, contact 7.45, the weight dropping on the low pose while the planted sole stays fixed. Personality is a level helmet and square shoulders, not bounce; review at 0.25× from two angles.
- **Check:** QA-ANI-05, QA-ANI-07

### L0506-0098 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\tutorials\use-case-tutorials\animation\play-character-animations.md`
- **Gist:** Replace a character's default animations through the Animate script's ids, and trigger published animations from scripted volumes.
- **Verdict:** SUPERSEDED
- **Applies to:** —
- **How:** Superseded by brief rule 1.2.3 and §9.4: the doubles have no Animate script or Animator and no published animation id is used.
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\tutorials\use-case-tutorials\input-and-camera

### L0506-0099 · S00–S12
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\tutorials\use-case-tutorials\input-and-camera\control-the-users-camera.md`
- **Gist:** Tutorial for first-person, side-scrolling and isometric cameras: build a look-at CFrame every frame and bind it to render step after the default camera.
- **Verdict:** APPLIED
- **Applies to:** UltimateClient101 render binding (unchanged), VaderDirector324 `Update`; C1, C7; QA-CAM-01, QA-CAM-07
- **How:** Each shot's CFrame is built look-at style from position, aim and an explicit up vector inside the client's existing `BindToRenderStep("UltimateDirector101", Camera + 20)` binding (as read for 323), so the director writes after the PlayerModule. In S08 the orbit angle runs on real t while the aim follows the τ-driven bodies; `CurrentCamera` is re-read each frame (L0506-0288).
- **Check:** QA-CAM-01, QA-CAM-07, QA-FPS-01

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\ui

### L0506-0100 · S00–S12
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\ui\animation.md`
- **Gist:** Tween GuiObject position, size, rotation, transparency, colour and stroke; chain tweens; pick easing; reveal text typewriter-style.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderDirector324 letterbox, cover (24.30 → black 24.60 → 25.00), flashes, subtitles; rules 1.2.5, 1.2.8; C4, C7
- **How:** Overlays run on real t and are set every `Update` as functions of t (10 % bars from 0.00, cover from 24.30, the dark pulse at 14.05 and warm-red flash at 19.30, transparency ≥ 0.75), not chained tweens that miss the stepped harness and outlive interrupts. Subtitles show whole lines, plain white, only while a line plays.
- **Check:** QA-VFX-02, QA-AUD-02, QA-LIF-03

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\workspace\camera

### L0506-0101 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\workspace\camera\free-camera.md`
- **Gist:** Owner/editor freecam (Left Shift + P) detaches the camera to fly, roll and zoom for captures, with UI hiding and optional cinematic post effects.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — freecam toggled mid-scene would contest the camera lease (QA-LIF-05); every shot is scripted.
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Indexes

### L0506-0102 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Indexes\animation.md`
- **Gist:** Link list of ten official animation guides (editor, graph editor, capture, events, curve editor, IK, usage).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — a retrieval index of animation guides with no content of its own.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationClipProvider

### L0506-0103 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationClipProvider\GetAnimationClipAsync - method.md`
- **Gist:** Yields to download the AnimationClip behind an animation asset id; callers should wrap it in pcall.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderChoreography324 `new()`; rule 1.2.3, §9.7; C7
- **How:** Never called: there is no uploaded clip, and a network yield in `new()` would delay the first frame past the readiness cap (L0506-0031).
- **Check:** QA-LIF-01

### L0506-0104 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationClipProvider\GetAnimationClipById - method.md`
- **Gist:** Deprecated, plugin-security clip download by numeric id with optional caching.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated variant of L0506-0103; never called.
- **Check:** —

### L0506-0105 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationClipProvider\GetAnimations - method.md`
- **Gist:** Deprecated pager over the animations a given user owns.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — browsing a user's owned animations for plugins; nothing is listed or imported.
- **Check:** —

### L0506-0106 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationClipProvider\GetAnimationsAsync - method.md`
- **Gist:** Current pager over a user's owned animations, for browsing and importing in plugins.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same purpose as L0506-0105.
- **Check:** —

### L0506-0107 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationClipProvider\RegisterActiveAnimationClip - method.md`
- **Gist:** Makes a temporary, Studio-only asset id from a local AnimationClip for test playback.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — temporary preview ids feed an Animator; the harness previews the composer on a stepped clock (L0506-0031).
- **Check:** —

### L0506-0108 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationClipProvider\RegisterAnimationClip - method.md`
- **Gist:** Same as the active variant but returns a hash id usable in Animation.AnimationId for Studio tests.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same role as L0506-0107.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationController

### L0506-0109 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationController\AnimationPlayed - event.md`
- **Gist:** Deprecated event fired when an AnimationController starts a track.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no AnimationController exists in the cut (L0506-0033).
- **Check:** —

### L0506-0110 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationController\GetPlayingAnimationTracks - method.md`
- **Gist:** Deprecated list of tracks an AnimationController is playing.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no AnimationController or tracks (L0506-0033).
- **Check:** —

### L0506-0111 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationController\LoadAnimation - method.md`
- **Gist:** Deprecated loader that silently creates an Animator under the controller and returns a track.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — never called; the rule against adding an Animator is L0506-0033 and L0506-0120.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationTrack

### L0506-0112 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationTrack\Animation - property.md`
- **Gist:** Read-only link from a track to the Animation it was loaded from.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no tracks exist on any rig (L0506-0036).
- **Check:** —

### L0506-0113 · S04, S05, S11
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationTrack\GetTimeOfKeyframe - method.md`
- **Gist:** Returns when the first keyframe of a given name occurs in a track; errors on unknown names or before the animation has loaded.
- **Verdict:** CONSTRAINT
- **Applies to:** clip impact metadata in VaderData324; C3, C7; QA-ANI-10
- **How:** There is no track to query, so clip-local moments come from tables already in the place (`Anim323`'s impact table, the pack headers; read-only). C7 copies any it uses, such as the hit frame of a HitPack323 reaction answering K-05, into `VaderData324` clip metadata, and the harness asserts the rule of L0506-0046.
- **Check:** QA-ANI-10, QA-ANI-18

### L0506-0114 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationTrack\KeyframeReached - event.md`
- **Gist:** Fires whenever playback reaches a keyframe with a non-default name; names are set in the Animation Editor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — cues fire by clock crossing (CinemaAudio264 one-shots, FX bursts on τ), not by track callbacks.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Animation

### L0506-0115 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Animation\AnimationContent - property.md`
- **Gist:** Content-typed storage behind AnimationId; needs Animation security and is not reachable from ordinary scripts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no animation reference exists in 324 (rule in L0506-0116).
- **Check:** —

### L0506-0116 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Animation\AnimationId - property.md`
- **Gist:** The asset id of the uploaded animation an Animation object references; it only plays once loaded onto a track.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderData324, all 324 modules; rule 1.2.3; C7, C8
- **How:** No AnimationId is ever set; the QA-CON-05 lint of L0506-0029 enforces it, including on the trooper rigs.
- **Check:** QA-CON-05

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Animator

### L0506-0117 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Animator\AnimationPlayed - event.md`
- **Gist:** Fires for every track the Animator starts playing.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no Animator on any rig; the QA probe checks for the instances instead (L0506-0037).
- **Check:** —

### L0506-0118 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Animator\GetPlayingAnimationTracks - method.md`
- **Gist:** Lists the Animator's active tracks, including ones still fading out.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no Animator on any rig (L0506-0037).
- **Check:** —

### L0506-0119 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Animator\GetTrackByAnimationId - method.md`
- **Gist:** Looks up an already-loaded track by animation id without creating a new one.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no tracks or animation ids (L0506-0116).
- **Check:** —

### L0506-0120 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Animator\LoadAnimation - method.md`
- **Gist:** Loads an Animation onto an Animator and returns a new playable track; on network-owned models it also loads on the server.
- **Verdict:** CONSTRAINT
- **Applies to:** all seven rigs; VaderChoreography324 as sole joint writer; C7; QA-ANI-01
- **How:** Never called in any 324 module: a loaded track would be a second writer on joints the composer owns. A trooper clone's default Animate script would call it, so the script is stripped before posing (L0506-0029).
- **Check:** QA-ANI-01, QA-CON-05

### L0506-0121 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Animator\StepAnimations - method.md`
- **Gist:** Plugin-only call that advances every playing track by a time step, used to preview animations in Studio.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — `VaderUltPreview324` steps the composer clock instead of Animator tracks.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AssetService

### L0506-0122 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AssetService\ComposeDecalAsync - method.md`
- **Gist:** Composites up to eight layered PBR texture sets into an existing Decal.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no texture is composed or uploaded; effects reuse `VFXTextures181` and existing ids (rule 1.2.3).
- **Check:** —

### L0506-0123 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AssetService\PromptImportAnimationClipFromVideoAsync - method.md`
- **Gist:** Server call that prompts a player to upload a video and converts it into an AnimationClip.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — video motion capture means new animation data and uploads (L0506-0056).
- **Check:** —

### L0506-0124 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AssetService\SearchAudio - method.md`
- **Gist:** Deprecated search for audio assets matching AudioSearchParams.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — audio ids come only from the `CinemaCues264` bank and existing VO attributes (QA-AUD-01).
- **Check:** —

### L0506-0125 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AssetService\SearchAudioAsync - method.md`
- **Gist:** Current audio search returning pages of results, rate-limited and to be wrapped in pcall.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same role as L0506-0124.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AvatarEditorService

### L0506-0126 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AvatarEditorService\PromptSaveAvatarCompleted - event.md`
- **Gist:** Fires when a prompt to save an avatar finishes, with the result and description.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — avatar editing; the cut never changes anyone's avatar.
- **Check:** —

### L0506-0127 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AvatarEditorService\SearchCatalog - method.md`
- **Gist:** Deprecated avatar catalogue search returning result pages.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — catalogue browsing (L0506-0055).
- **Check:** —

### L0506-0128 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AvatarEditorService\SearchCatalogAsync - method.md`
- **Gist:** Current avatar catalogue search, including timed-ownership options.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same role as L0506-0127.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam

### L0506-0129 · S02, S04, S05, S08, S11
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\FaceCamera - property.md`
- **Gist:** When true, a Beam's segments always turn toward the current camera, because a flat beam can vanish when seen edge-on.
- **Verdict:** APPLIED
- **Applies to:** FX-BLADE, FX-BOLT, FX-DEFLECT in VaderFX324; C1, C2, C4; QA-CAM-11, QA-VFX-08
- **How:** The blade (core and two glows) and every bolt are Beams with `FaceCamera = true`. A camera-facing ribbon still collapses to a dot seen along its axis: S02 looks −z at V0 while `V_IGNITE` angles the blade down-forward, toward the lens; S04's bolts fly −z away from it. Proposal for C1/C2: keep the blade ≥ 35° off the S02 view axis at 4.30–4.50 and S04's bolt lines ≥ 10° off its axis.
- **Check:** QA-CAM-11, QA-VIS

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera

### L0506-0130 · S00–S12
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\CameraSubject - property.md`
- **Gist:** The Humanoid or part the default camera scripts follow; it cannot be set to nil, and restoring means pointing it back at the local Humanoid.
- **Verdict:** APPLIED
- **Applies to:** VaderDirector324 lease acquire/restore (§9.7); C7; QA-LIF-02, QA-LIF-03
- **How:** The lease saves `CameraSubject` at `new()` and restores it; if the saved subject is gone it falls back to the player's current Humanoid, because a nil write is silently reverted. The subject is never pointed at a double.
- **Check:** QA-LIF-02, QA-LIF-03

### L0506-0131 · S00–S12
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\CameraType - property.md`
- **Gist:** The mode read by the camera scripts: at Scriptable they neither move nor update the camera; in other modes Focus follows CameraSubject.
- **Verdict:** APPLIED
- **Applies to:** VaderDirector324 `Update` and restore; C7; QA-LIF-02, QA-LIF-05
- **How:** Restore order is fixed: CFrame, Focus and FieldOfView, then CameraSubject, CameraType last, performed under black at 24.60, so the PlayerModule resumes from the restored view in one step. Works with the per-frame Scriptable write of L0506-0069.
- **Check:** QA-LIF-02, QA-LIF-03

### L0506-0132 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\SetCameraPanMode - method.md`
- **Gist:** Deprecated setter for the mobile pan mode (swipe or edge bump) of the default camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated mobile pan setter; the lease ignores camera input (L0506-0067).
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\CaptureService

### L0506-0133 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\CaptureService\CaptureScreenshot - method.md`
- **Gist:** Takes a player screenshot and hands back a temporary content id the experience can offer to save or share.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — player-facing capture; QA stills are taken in Edit mode (L0506-0268).
- **Check:** —

### L0506-0134 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\CaptureService\TakeScreenshotCaptureAsync - method.md`
- **Gist:** Starts a player screenshot capture with an optional UI capture mode and a ready callback.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same player capture path as L0506-0133.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ControllerManager

### L0506-0135 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ControllerManager\FacingDirection - property.md`
- **Gist:** Desired facing direction for a physics character controller.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — physics character controllers; the rigs are anchored and posed directly, and the real bodies are held server-side.
- **Check:** —

### L0506-0136 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ControllerManager\MovingDirection - property.md`
- **Gist:** Desired move direction (magnitude 0–1) multiplied by the controller's base speed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same controller system as L0506-0135.
- **Check:** —

### L0506-0137 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ControllerManager\UpDirection - property.md`
- **Gist:** The character's up direction for a physics controller.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same controller system as L0506-0135.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ControllerPartSensor

### L0506-0138 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ControllerPartSensor\LadderSearchHeight - property.md`
- **Gist:** Top of the vertical band a controller sensor scans for climbable ladders.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — ladder sensing; nobody climbs in the cut (T3's lift to the ceiling is a keyed arc).
- **Check:** —

### L0506-0139 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ControllerPartSensor\LadderSearchOffset - property.md`
- **Gist:** Downward offset of the band a controller sensor scans for ladders.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same ladder sensing as L0506-0138.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Dialog

### L0506-0140 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Dialog\Purpose - property.md`
- **Gist:** Chooses the icon (quest, help, shop) of an NPC Dialog bubble.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the property behind L0506-0077 (NPC dialog UI).
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription

### L0506-0141 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Index1TposeAdjustment - property.md`
- **Gist:** CFrame that normalises the first index-finger joint into the canonical T-pose before retargeting or solving.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — finger T-pose correction for Adaptive Animation (L0506-0009); R6 rigs have no finger joints and nothing is retargeted.
- **Check:** —

### L0506-0142 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Index2TposeAdjustment - property.md`
- **Gist:** T-pose normalising CFrame for the second index-finger joint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L0506-0141.
- **Check:** —

### L0506-0143 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Index3TposeAdjustment - property.md`
- **Gist:** T-pose normalising CFrame for the third index-finger joint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L0506-0141.
- **Check:** —

### L0506-0144 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Middle1TposeAdjustment - property.md`
- **Gist:** T-pose normalising CFrame for the first middle-finger joint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L0506-0141.
- **Check:** —

### L0506-0145 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Middle2TposeAdjustment - property.md`
- **Gist:** T-pose normalising CFrame for the second middle-finger joint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L0506-0141.
- **Check:** —

### L0506-0146 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Middle3TposeAdjustment - property.md`
- **Gist:** T-pose normalising CFrame for the third middle-finger joint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L0506-0141.
- **Check:** —

### L0506-0147 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Pinky1TposeAdjustment - property.md`
- **Gist:** T-pose normalising CFrame for the first little-finger joint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L0506-0141.
- **Check:** —

### L0506-0148 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Pinky2TposeAdjustment - property.md`
- **Gist:** T-pose normalising CFrame for the second little-finger joint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L0506-0141.
- **Check:** —

### L0506-0149 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Pinky3TposeAdjustment - property.md`
- **Gist:** T-pose normalising CFrame for the third little-finger joint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L0506-0141.
- **Check:** —

### L0506-0150 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Ring1TposeAdjustment - property.md`
- **Gist:** T-pose normalising CFrame for the first ring-finger joint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L0506-0141.
- **Check:** —

### L0506-0151 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Ring2TposeAdjustment - property.md`
- **Gist:** T-pose normalising CFrame for the second ring-finger joint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L0506-0141.
- **Check:** —

### L0506-0152 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Ring3TposeAdjustment - property.md`
- **Gist:** T-pose normalising CFrame for the third ring-finger joint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L0506-0141.
- **Check:** —

### L0506-0153 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Thumb1TposeAdjustment - property.md`
- **Gist:** T-pose normalising CFrame for the first thumb joint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L0506-0141.
- **Check:** —

### L0506-0154 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Thumb2TposeAdjustment - property.md`
- **Gist:** T-pose normalising CFrame for the second thumb joint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L0506-0141.
- **Check:** —

### L0506-0155 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Thumb3TposeAdjustment - property.md`
- **Gist:** T-pose normalising CFrame for the third thumb joint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L0506-0141.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DraggerService

### L0506-0156 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DraggerService\AnimateHover - property.md`
- **Gist:** Whether Studio's dragger hover highlight pulses instead of staying static.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Studio editing feedback, not runtime.
- **Check:** —

### L0506-0157 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DraggerService\HoverAnimateFrequency - property.md`
- **Gist:** Pulse frequency in hertz of Studio's dragger hover highlight.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same editor feature as L0506-0156.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\EditableMesh

### L0506-0158 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\EditableMesh\GetFacsCorrectivePose - method.md`
- **Gist:** Returns the bone ids and CFrames stored for one FACS corrective pose of an editable head mesh.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — runtime face-rig editing; no face is animated and no mesh is edited.
- **Check:** —

### L0506-0159 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\EditableMesh\GetFacsCorrectivePoses - method.md`
- **Gist:** Lists every FACS corrective pose defined on the mesh.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same FACS editing API as L0506-0158.
- **Check:** —

### L0506-0160 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\EditableMesh\GetFacsPose - method.md`
- **Gist:** Returns bone ids and CFrames for one FACS action unit.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same FACS editing API as L0506-0158.
- **Check:** —

### L0506-0161 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\EditableMesh\GetFacsPoses - method.md`
- **Gist:** Lists the FACS action units that have poses on the mesh.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same FACS editing API as L0506-0158.
- **Check:** —

### L0506-0162 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\EditableMesh\SetFacsBonePose - method.md`
- **Gist:** Sets one virtual bone's CFrame within a FACS action-unit pose.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same FACS editing API as L0506-0158.
- **Check:** —

### L0506-0163 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\EditableMesh\SetFacsCorrectivePose - method.md`
- **Gist:** Sets all bone transforms of a corrective pose that overrides two or three combined action units.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same FACS editing API as L0506-0158.
- **Check:** —

### L0506-0164 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\EditableMesh\SetFacsPose - method.md`
- **Gist:** Sets all bone transforms of one FACS base pose from bind pose to target.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same FACS editing API as L0506-0158.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\GuiService

### L0506-0165 · S01–S12
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\GuiService\ReducedMotionEnabled - property.md`
- **Gist:** Read-only flag that is true when the player turned on the Reduce Motion accessibility setting, asking for fewer motion effects.
- **Verdict:** APPLIED
- **Applies to:** VaderDirector324 shake, FOV punches (S09, S11), CAM-PRESSURE (§3.5); C1, C7; QA-CAM-08
- **How:** With `GuiService.ReducedMotionEnabled` true the director acts as with CameraShake off: no K-05 directional shake, no S09/S11 FOV punch, no 0.15° drift; push-ins and the S08 orbit stay (paths, QA-CAM-08). Proposal for C1: classify the sub-perceptual breath dolly as drift, so it is removed too.
- **Check:** QA-CAM-08

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidDescription

### L0506-0166 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidDescription\ClimbAnimation - property.md`
- **Gist:** Animation id an applied HumanoidDescription gives the Humanoid for its climbing state.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — state animations of the Animate script; the doubles have none, and no description is applied (it could rebuild the costume the cut keeps, §3.3).
- **Check:** —

### L0506-0167 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidDescription\FallAnimation - property.md`
- **Gist:** Animation id for the freefall state of an applied HumanoidDescription.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L0506-0166; falls are ballistic root segments (the throw, T4/T5 flights).
- **Check:** —

### L0506-0168 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidDescription\IdleAnimation - property.md`
- **Gist:** Animation id for standing still in an applied HumanoidDescription.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L0506-0166; Vader's idle is the breath layer.
- **Check:** —

### L0506-0169 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidDescription\JumpAnimation - property.md`
- **Gist:** Animation id for the jumping state of an applied HumanoidDescription.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L0506-0166; the 12.75 leap is a ballistic root in τ.
- **Check:** —

### L0506-0170 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidDescription\MoodAnimation - property.md`
- **Gist:** Asset id of the mood animation that sets a dynamic head's resting expression.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — dynamic-head mood; no face is animated.
- **Check:** —

### L0506-0171 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidDescription\RunAnimation - property.md`
- **Gist:** Animation id for running at moderate speed in an applied HumanoidDescription.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L0506-0166; the opponent's two charge strides are keyed (K-09).
- **Check:** —

### L0506-0172 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidDescription\StaticFacialAnimation - property.md`
- **Gist:** When true, a dynamic head shows a static mood pose instead of facial animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — dynamic-head setting; no face is animated.
- **Check:** —

### L0506-0173 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidDescription\SwimAnimation - property.md`
- **Gist:** Animation id for swimming in an applied HumanoidDescription.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L0506-0166; there is no water in the hall.
- **Check:** —

### L0506-0174 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidDescription\WalkAnimation - property.md`
- **Gist:** Animation id for walking at low speed in an applied HumanoidDescription.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L0506-0166; Vader's walk is keyed (L0506-0097).
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription

### L0506-0175 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\ChestTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's chest joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Adaptive Animation T-pose correction (L0506-0009); R6 rigs have only Root, Neck, shoulders and hips, posed directly (§9.5).
- **Check:** —

### L0506-0176 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\HeadBaseTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's head base joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L0506-0175.
- **Check:** —

### L0506-0177 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\LeftAnkleTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's left ankle joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L0506-0175.
- **Check:** —

### L0506-0178 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\LeftClavicleTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's left clavicle joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L0506-0175.
- **Check:** —

### L0506-0179 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\LeftElbowTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's left elbow joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L0506-0175.
- **Check:** —

### L0506-0180 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\LeftHipTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's left hip joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L0506-0175.
- **Check:** —

### L0506-0181 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\LeftKneeTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's left knee joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L0506-0175.
- **Check:** —

### L0506-0182 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\LeftShoulderTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's left shoulder joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L0506-0175.
- **Check:** —

### L0506-0183 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\LeftToeBaseTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's left toe base joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L0506-0175.
- **Check:** —

### L0506-0184 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\LeftWristTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's left wrist joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L0506-0175.
- **Check:** —

### L0506-0185 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\NeckTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's neck joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L0506-0175.
- **Check:** —

### L0506-0186 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\RightAnkleTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's right ankle joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L0506-0175.
- **Check:** —

### L0506-0187 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\RightClavicleTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's right clavicle joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L0506-0175.
- **Check:** —

### L0506-0188 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\RightElbowTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's right elbow joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L0506-0175.
- **Check:** —

### L0506-0189 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\RightHipTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's right hip joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L0506-0175.
- **Check:** —

### L0506-0190 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\RightKneeTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's right knee joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L0506-0175.
- **Check:** —

### L0506-0191 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\RightShoulderTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's right shoulder joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L0506-0175.
- **Check:** —

### L0506-0192 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\RightToeBaseTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's right toe base joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L0506-0175.
- **Check:** —

### L0506-0193 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\RightWristTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's right wrist joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L0506-0175.
- **Check:** —

### L0506-0194 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\RootTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's root joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L0506-0175.
- **Check:** —

### L0506-0195 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\SpineTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's spine joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L0506-0175.
- **Check:** —

### L0506-0196 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\WaistTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's waist joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L0506-0175.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Humanoid

### L0506-0197 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Humanoid\AnimationPlayed - event.md`
- **Gist:** Deprecated event fired when a track starts on a Humanoid, often used to hook keyframe events for sounds and particles.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no tracks play; sounds and particles fire by clock crossing (L0506-0114).
- **Check:** —

### L0506-0198 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Humanoid\CameraOffset - property.md`
- **Gist:** Root-relative offset the default camera adds to a Humanoid subject's position.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — only the default camera scripts read it; under Scriptable it has no effect.
- **Check:** —

### L0506-0199 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Humanoid\GetPlayingAnimationTracks - method.md`
- **Gist:** Deprecated list of tracks currently playing on a Humanoid.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no tracks on any rig (L0506-0037).
- **Check:** —

### L0506-0200 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Humanoid\LoadAnimation - method.md`
- **Gist:** Deprecated loader that plays an Animation through a Humanoid, returning a track.
- **Verdict:** CONSTRAINT
- **Applies to:** doubles' and troopers' Humanoids (appearance only); C7; QA-ANI-01
- **How:** Never called on any rig: a load through a Humanoid would recreate an Animator as a second joint writer. The QA probe of L0506-0037 catches any Animator that appears, on the doubles and on the stage-built troopers.
- **Check:** QA-ANI-01, QA-CON-05

### L0506-0201 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Humanoid\MoveDirection - property.md`
- **Gist:** Read-only world direction in which a Humanoid is walking, or zero.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — the rigs are anchored and never walk physically; the real bodies are held server-side.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\InputAction

### L0506-0202 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\InputAction\Direction1DState - property.md`
- **Gist:** Studio-only, non-scriptable debug readout of a one-axis input action.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — input system debug readout; the cut takes no input once activated.
- **Check:** —

### L0506-0203 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\InputAction\Direction2DState - property.md`
- **Gist:** Studio-only debug readout of a two-axis input action.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same debug readout as L0506-0202.
- **Check:** —

### L0506-0204 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\InputAction\Direction3DState - property.md`
- **Gist:** Studio-only debug readout of a three-axis input action.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same debug readout as L0506-0202.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Instance

### L0506-0205 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Instance\Archivable - property.md`
- **Gist:** Whether an instance is cloned with its ancestors and saved or published; Clone() on a non-archivable instance returns nil.
- **Verdict:** APPLIED
- **Applies to:** CinematicActors104.new, VaderStage324 trooper and prop clones, VaderUltPreview324; C7, C8; QA-LIF-02, QA-LIF-06
- **How:** `Clone()` returns nil for a non-Archivable instance. CinematicActors104 sets the live character Archivable only for the clone and restores it; the stage's StarterCharacter and `Vader264Assets` clones must check it too, falling back to stand-ins (QA-LIF-06). C8 compares each double's part and accessory counts with its source; harness objects stay Archivable false.
- **Check:** QA-LIF-02, QA-LIF-06, QA-VIS

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\KeyframeSequenceProvider

### L0506-0206 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\KeyframeSequenceProvider\GetAnimations - method.md`
- **Gist:** Deprecated pager over a user's owned animations.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — nothing is listed or imported (L0506-0105).
- **Check:** —

### L0506-0207 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\KeyframeSequenceProvider\GetAnimationsAsync - method.md`
- **Gist:** Pager over a user's owned animations for plugin import browsers.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same purpose as L0506-0206.
- **Check:** —

### L0506-0208 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\KeyframeSequenceProvider\GetKeyframeSequenceAsync - method.md`
- **Gist:** Yielding web call that returns the KeyframeSequence of an uploaded animation; it should be wrapped in pcall.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderChoreography324 `new()`; rule 1.2.3, §9.7; C7
- **How:** Never called: no uploaded animation exists, and a web call inside `new()` would add an uncontrolled wait before the first frame (L0506-0048).
- **Check:** QA-LIF-01

### L0506-0209 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\KeyframeSequenceProvider\GetKeyframeSequenceById - method.md`
- **Gist:** Deprecated, plugin-security fetch of a KeyframeSequence by numeric id with optional caching.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated variant of L0506-0208; never called.
- **Check:** —

### L0506-0210 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\KeyframeSequenceProvider\RegisterActiveKeyframeSequence - method.md`
- **Gist:** Turns a local KeyframeSequence into a temporary `active://` id for Studio-only test playback.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — temporary ids feed an Animator; the harness previews the composer directly (L0506-0107).
- **Check:** —

### L0506-0211 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\KeyframeSequenceProvider\RegisterKeyframeSequence - method.md`
- **Gist:** Same as the active variant but returns a hash id for Studio tests.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same role as L0506-0210.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\KeyframeSequence

### L0506-0212 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\KeyframeSequence\AddKeyframe - method.md`
- **Gist:** Parents a Keyframe into a KeyframeSequence (accepts any instance without error).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no KeyframeSequence is built; key poses live in `VaderData324` tables (L0506-0047).
- **Check:** —

### L0506-0213 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\KeyframeSequence\GetKeyframes - method.md`
- **Gist:** Returns every Keyframe added to a KeyframeSequence.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — not called at runtime; only an Edit-mode Eclipse import would read keyframes (L0506-0047, L0506-0050).
- **Check:** —

### L0506-0214 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\KeyframeSequence\RemoveKeyframe - method.md`
- **Gist:** Unparents a Keyframe from its sequence without destroying it.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same editing API as L0506-0212.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Keyframe

### L0506-0215 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Keyframe\AddPose - method.md`
- **Gist:** Parents a Pose into a Keyframe (accepts any instance without error).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no Keyframe is built at runtime (L0506-0045).
- **Check:** —

### L0506-0216 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Keyframe\GetPoses - method.md`
- **Gist:** Returns every Pose added to a Keyframe.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — runtime never reads poses from instances; an Edit-mode import would convert each per L0506-0050.
- **Check:** —

### L0506-0217 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Keyframe\RemovePose - method.md`
- **Gist:** Unparents a Pose from its Keyframe without destroying it.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same editing API as L0506-0215.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting

### L0506-0218 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\GetMoonDirection - method.md`
- **Gist:** Returns the direction toward the moon, even after it has set.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no moon is placed; the hall is enclosed and its night-light check is L0506-0219.
- **Check:** —

### L0506-0219 · S01–S12
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\GetSunDirection - method.md`
- **Gist:** Returns the unit direction toward the sun for the current time and latitude, even when it is below the horizon.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderStage324 light save/set/restore (§4.4); C4, C8; QA-LIF-02
- **How:** 324 wants no sun (§4.4), unlike 323's golden hour, yet the part-built hall has openings at the door crack and vestibule. Proposal for C4: while the cut runs, set ClockTime so the sun is below the horizon, assert `Lighting:GetSunDirection().Y < 0` once at ready and log it, and restore everything with the saved Lighting snapshot.
- **Check:** QA-LIF-02, QA-VIS

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\LinearVelocity

### L0506-0220 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\LinearVelocity\LineDirection - property.md`
- **Gist:** Axis along which a LinearVelocity constraint limits velocity in line mode.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — physics movers; T3's lift and every flight are keyed or ballistic root segments, not driven by constraints.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\NetworkSettings

### L0506-0221 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\NetworkSettings\ShowActiveAnimationAsset - property.md`
- **Gist:** Debug label above each player character naming the animation its Humanoid is playing.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — a debug overlay naming Humanoid tracks; no rig plays any.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter

### L0506-0222 · S02–S12
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\EmissionDirection - property.md`
- **Gist:** Chooses the face of the parent part that particles leave from; negative speed reverses it, spread varies it, and an attachment can be rotated instead.
- **Verdict:** APPLIED
- **Applies to:** FX-AURA-HAZE, FX-DEFLECT, FX-STROKE, FX-PIN, FX-PUSH in VaderFX324; C4; QA-VFX-03, QA-VFX-07
- **How:** Emitters that must leave in a world direction hang from Attachments with authored orientation, not part faces: deflection sparks along each D1–D5 outgoing direction from the blade contact point, K-05 sparks off the chest, guard and floor (orange-yellow), ceiling dust downward from T3's contact at y 14, haze rising slowly off torso, cape and feet.
- **Check:** QA-VFX-03, QA-VFX-07, QA-VFX-08

### L0506-0223 · S04, S05, S11
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\Squash - property.md`
- **Gist:** A lifetime curve that scales particles unevenly: positive values narrow and lengthen them vertically, negative values widen and flatten them.
- **Verdict:** APPLIED
- **Applies to:** deflection and K-05 spark emitters (VaderFX324); C4; QA-VIS
- **How:** Positive Squash narrows and lengthens particles vertically, so with VelocityParallel it should stretch sparks along their travel: streaks, not blobs, at each deflection and the stroke. 319/323 used negative values. Proposal for C4: confirm the sign with one look-dev still per emitter and record it in the build log.
- **Check:** QA-VIS, QA-VFX-07

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Path2D

### L0506-0224 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Path2D\GetPositionOnCurveArcLength - method.md`
- **Gist:** Returns the UDim2 position at an evenly spaced (arc-length) parameter along a 2D UI spline.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — a 2D UI spline; camera and body paths are 3D splines evaluated in the composer.
- **Check:** —

### L0506-0225 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Path2D\GetTangentOnCurveArcLength - method.md`
- **Gist:** Returns the tangent at an arc-length parameter along a 2D UI spline.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same UI spline as L0506-0224.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\PhysicsSettings

### L0506-0226 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\PhysicsSettings\AreContactForcesShownForSelectedOrHoveredAssemblies - property.md`
- **Gist:** Studio physics debug option that draws contact force vectors on selected or hovered assemblies.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — the cut's contacts are harness witnesses (QA-ANI-10); anchored, non-colliding rigs make no physics contacts to draw.
- **Check:** —

### L0506-0227 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\PhysicsSettings\AreContactIslandsShown - property.md`
- **Gist:** Studio debug option that colours each physics contact island.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same physics debug drawing as L0506-0226.
- **Check:** —

### L0506-0228 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\PhysicsSettings\AreContactPointsShown - property.md`
- **Gist:** Studio debug option that draws spheres at physics contact points.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same physics debug drawing as L0506-0226.
- **Check:** —

### L0506-0229 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\PhysicsSettings\DrawContactsNetForce - property.md`
- **Gist:** Studio debug option that draws the net contact force on selected assemblies.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same physics debug drawing as L0506-0226.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\PlayerScripts

### L0506-0230 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\PlayerScripts\ClearComputerCameraMovementModes - method.md`
- **Gist:** Empties the list of desktop camera modes offered in the in-experience settings menu.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — settings-menu registry; 324's only PlayerScripts change is the `V132N.DarthVader` line in `UltimateClient101`.
- **Check:** —

### L0506-0231 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\PlayerScripts\ClearComputerMovementModes - method.md`
- **Gist:** Empties the list of desktop movement modes offered in the settings menu.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same settings-menu registry as L0506-0230 (movement rather than camera modes).
- **Check:** —

### L0506-0232 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\PlayerScripts\ClearTouchCameraMovementModes - method.md`
- **Gist:** Empties the list of touch camera modes offered in the settings menu.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same settings-menu registry as L0506-0230.
- **Check:** —

### L0506-0233 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\PlayerScripts\RegisterComputerCameraMovementMode - method.md`
- **Gist:** Adds a desktop camera mode to the settings menu's choices (the first call clears the defaults).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same settings-menu registry as L0506-0230.
- **Check:** —

### L0506-0234 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\PlayerScripts\RegisterTouchCameraMovementMode - method.md`
- **Gist:** Adds a touch camera mode to the settings menu's choices (the first call clears the defaults).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same settings-menu registry as L0506-0230.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\PlayerViewService

### L0506-0235 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\PlayerViewService\GetDeviceCameraCFrame - method.md`
- **Gist:** On mobile with the device camera on, returns a world CFrame looking at the player's character; otherwise identity.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — device-camera framing for avatar features, unrelated to the scripted shot camera.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Player

### L0506-0236 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Player\CameraMaxZoomDistance - property.md`
- **Gist:** Furthest the player's default camera may zoom out, defaulting from StarterPlayer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — zoom limits bind only the default scripts; the lease ignores and never changes them.
- **Check:** —

### L0506-0237 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Player\CameraMinZoomDistance - property.md`
- **Gist:** Closest the player's default camera may zoom in, defaulting from StarterPlayer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same zoom limits as L0506-0236.
- **Check:** —

### L0506-0238 · S03, S08
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Player\CameraMode - property.md`
- **Gist:** Sets the player's camera to third person (the default) or locked first person.
- **Verdict:** CONSTRAINT
- **Applies to:** CinematicActors104.new (first-person path, unchanged); C8; QA-VIS, QA-LIF-01
- **How:** In first person the PlayerModule hides the local character through `LocalTransparencyModifier`; CinematicActors104 resets each double part's modifier to 0. Either player may be zoomed in. Proposal for C8: one activation from a first-person caster and one from a first-person target confirm a complete mask in S03 and a complete opponent in S08.
- **Check:** QA-VIS, QA-LIF-01

### L0506-0239 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Player\ClearCachedAvatarAppearance - method.md`
- **Gist:** Drops the cached avatar appearance so the next character load fetches a fresh one.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — the cut never reloads or respawns characters.
- **Check:** —

### L0506-0240 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Player\ClearCharacterAppearance - method.md`
- **Gist:** Removes accessories, clothing, character meshes and body colours from a player's character.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — never called: the opponent's double keeps its costume, cape and weapon (§3.3).
- **Check:** —

### L0506-0241 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Player\DevCameraOcclusionMode - property.md`
- **Gist:** Per-player occlusion behaviour of the default camera, set from StarterPlayer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same setting as L0506-0074.
- **Check:** —

### L0506-0242 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Player\DevComputerCameraMode - property.md`
- **Gist:** Server-set camera movement mode for a player on mouse and keyboard.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same setting as L0506-0075.
- **Check:** —

### L0506-0243 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Player\DevTouchCameraMode - property.md`
- **Gist:** Server-set camera movement mode for a player on a touch device.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same setting as L0506-0076.
- **Check:** —

### L0506-0244 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Player\GetCameraState - method.md`
- **Gist:** Returns the player's camera CFrame, field of view and viewport size; it needs Server Authority and replicates with the input stream.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — server-authority camera state; activation already carries the server payload `{caster, target, id}`.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Players

### L0506-0245 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Players\UseStrafingAnimations - property.md`
- **Gist:** Whether R15 characters strafe and backpedal instead of turning toward their movement.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — R15 gameplay strafing; not part of the cinematic.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Plugin

### L0506-0246 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Plugin\ImportFbxAnimation - method.md`
- **Gist:** Deprecated plugin call that imports an FBX animation onto a rig as a KeyframeSequence in Workspace.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — nothing is imported; Eclipse review values are typed into `VaderData324` (rule 1.2.10).
- **Check:** —

### L0506-0247 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Plugin\ImportFbxAnimationAsync - method.md`
- **Gist:** Current plugin call that imports an FBX animation onto a rig as a KeyframeSequence.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same import as L0506-0246.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Pose

### L0506-0248 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Pose\AddSubPose - method.md`
- **Gist:** Parents a child Pose under a Pose to build the joint hierarchy (accepts any instance).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no Pose hierarchy is built; R6 poses are flat six-key tables (L0506-0050).
- **Check:** —

### L0506-0249 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Pose\GetSubPoses - method.md`
- **Gist:** Returns a Pose's children — including non-Pose instances if any.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — not called at runtime; an Edit-mode importer would filter results by class.
- **Check:** —

### L0506-0250 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Pose\RemoveSubPose - method.md`
- **Gist:** Unparents a child Pose (or any instance passed) without error.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same editing API as L0506-0248.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService

### L0506-0251 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\BindToAnimation - method.md`
- **Gist:** Binds a function at a fixed frequency (default 30 Hz) before Animators under fixed simulation, meant for synchronized physics and prediction code.
- **Verdict:** CONSTRAINT
- **Applies to:** UltimateClient101 render binding, VaderChoreography324, VaderFX324; C7; QA-FPS-01, QA-VFX-03
- **How:** Composer, camera and FX are never bound here: a fixed 30 Hz callback would sample the 7-frame stroke and the 0.18 s ignition at 30 fps and judder against 60/144 Hz rendering. They stay in the render-step binding, evaluated every frame as pure functions of t and τ.
- **Check:** QA-FPS-01, QA-VFX-03

### L0506-0252 · S05, S08, S10b
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\PreAnimation - event.md`
- **Gist:** Fires each frame after rendering and before animations step, for adjusting Animator tracks before joint transforms update.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderDirector324 `Update` ordering; C7, C8; QA-CAM-02
- **How:** Posing after rendering would show bodies a frame behind the camera; the S05 lateral track moves with him and the S08 orbit circles moving bodies, so a one-frame lag reads as judder. Proposal for C8: the harness asserts that one `Update(t)` writes the camera and all seven actor roots.
- **Check:** QA-CAM-02, QA-FPS-01

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SceneAnalysisService

### L0506-0253 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SceneAnalysisService\GetAnimationMemoryAsync - method.md`
- **Gist:** Reports memory used by loaded animation clips, listing every Animator that shares each asset.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no engine clips are loaded; the decoded clip cache is Lua data inside the `new()` 80 ms budget.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ScreenshotHud

### L0506-0254 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ScreenshotHud\CameraButtonIconContent - property.md`
- **Gist:** Image content used for the screenshot overlay's camera button.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — part of the player overlay in L0506-0053.
- **Check:** —

### L0506-0255 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ScreenshotHud\CloseWhenScreenshotTaken - property.md`
- **Gist:** Whether the screenshot overlay closes itself after a capture.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — part of the player overlay in L0506-0053.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ScrollingFrame

### L0506-0256 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ScrollingFrame\ScrollingDirection - property.md`
- **Gist:** Axes along which a ScrollingFrame scrolls (default both).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the property behind L0506-0087 (menu UI).
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky

### L0506-0257 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\StarCount - property.md`
- **Gist:** Number of stars drawn in a Sky's skybox.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no sky is visible in the enclosed hall (§4.4); the map's Sky is parked and restored.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundService

### L0506-0258 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundService\OpenDirectionalCurveEditor - method.md`
- **Gist:** Plugin call that opens Studio's directional curve editor for audio emitters and listeners.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Studio audio tooling; `Q.Vader324` plays non-positional beds and one-shots through CinemaAudio264.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\StarterPlayer

### L0506-0259 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\StarterPlayer\AllowCustomAnimations - property.md`
- **Gist:** Hidden, website-controlled permission for players' custom avatar animations; not writable by scripts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — avatar animation permission for gameplay; no rig plays avatar animations.
- **Check:** —

### L0506-0260 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\StarterPlayer\CameraMaxZoomDistance - property.md`
- **Gist:** Default maximum zoom-out distance copied to each joining player.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the StarterPlayer default of L0506-0236.
- **Check:** —

### L0506-0261 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\StarterPlayer\CameraMinZoomDistance - property.md`
- **Gist:** Default minimum zoom-in distance copied to each joining player.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the StarterPlayer default of L0506-0236.
- **Check:** —

### L0506-0262 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\StarterPlayer\CameraMode - property.md`
- **Gist:** Default first- or third-person camera mode for every player.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the StarterPlayer default of L0506-0238, whose first-person check covers it.
- **Check:** —

### L0506-0263 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\StarterPlayer\DevCameraOcclusionMode - property.md`
- **Gist:** Game-wide occlusion behaviour of the default camera (Zoom by default).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same setting as L0506-0074.
- **Check:** —

### L0506-0264 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\StarterPlayer\DevComputerCameraMovementMode - property.md`
- **Gist:** Game-wide override of the desktop camera movement mode.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same setting as L0506-0075.
- **Check:** —

### L0506-0265 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\StarterPlayer\DevTouchCameraMovementMode - property.md`
- **Gist:** Game-wide override of the touch camera movement mode.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same setting as L0506-0076.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Stats

### L0506-0266 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Stats\ContactsCount - property.md`
- **Gist:** Count of part pairs in physical contact where at least one part is simulated.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — anchored local parts add no physics contacts; the cut's contacts are harness witnesses (L0506-0226).
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\StudioCaptureService

### L0506-0267 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\StudioCaptureService\CanCaptureScreenshot - method.md`
- **Gist:** Plugin-only check that returns false when a Studio screenshot cannot be taken now (wrong DataModel, no permission); true is no guarantee.
- **Verdict:** REFERENCE
- **Applies to:** VaderUltPreview324 evidence capture; C8; QA-VIS
- **How:** If the Studio capture route (L0506-0054) is used, the harness calls this before a filmstrip run and, on false, switches route and names it in the receipt, never reporting missing stills as captured.
- **Check:** QA-VIS

### L0506-0268 · S00–S12
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\StudioCaptureService\CaptureScreenshot - method.md`
- **Gist:** Captures the active place's view into a StudioScreenshotCapture, with region, output size, resample, format and UI-inclusion options.
- **Verdict:** REFERENCE
- **Applies to:** VaderUltPreview324; C8; QA-VIS, QA-CAM-10
- **How:** Captures use `PNG` and the default UI capture, so the 10 % letterbox bars are in the image and framing is judged inside the 80 % band as players see it: the clash-frame thirds (QA-CAM-10) and the ignition centre third (QA-CAM-11) are measured inside the bars.
- **Check:** QA-VIS, QA-CAM-10, QA-CAM-11

### L0506-0269 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\StudioCaptureService\RequestScreenshotPermissionAsync - method.md`
- **Gist:** Yielding plugin call that asks the user to let the plugin capture the Studio 3D view; may answer from an earlier session without prompting.
- **Verdict:** REFERENCE
- **Applies to:** Phase C capture set-up; C8; QA-VIS
- **How:** The permission prompt is the owner's to accept in Studio; Phase C requests it once before the first capture session, never mid-harness, and the build log records the answer and the route used.
- **Check:** QA-VIS

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Studio

### L0506-0270 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Studio\Animate Hover Over - property.md`
- **Gist:** Studio preference that makes the hover selection box flash between hover and select colours.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Studio editor preference with no runtime effect.
- **Check:** —

### L0506-0271 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Studio\Camera Pan Speed - property.md`
- **Gist:** Studio preference for the editor camera's pan speed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — editor-camera preference; shot cameras and harness views are set by script, not flown.
- **Check:** —

### L0506-0272 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Studio\Camera Speed Adjust Binding - property.md`
- **Gist:** Studio preference for the gesture that changes editor fly speed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — editor-camera preference like L0506-0271.
- **Check:** —

### L0506-0273 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Studio\Camera Zoom to Mouse Position - property.md`
- **Gist:** Studio preference to zoom the editor camera toward the cursor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — editor-camera preference like L0506-0271.
- **Check:** —

### L0506-0274 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Studio\CameraNavigationModel - property.md`
- **Gist:** Studio preference choosing the editor camera's navigation model.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — editor-camera preference like L0506-0271 (enum in L0506-0066).
- **Check:** —

### L0506-0275 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Studio\CameraShiftFactor - property.md`
- **Gist:** Studio preference for the speed multiplier while Shift is held.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — editor-camera preference like L0506-0271.
- **Check:** —

### L0506-0276 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Studio\CameraTweenFocus - property.md`
- **Gist:** Studio preference to tween the editor camera when refocusing on a selection.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — editor-camera preference like L0506-0271.
- **Check:** —

### L0506-0277 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Studio\Hover Animate Speed - property.md`
- **Gist:** Studio preference for how fast the hover highlight flashes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same editor preference family as L0506-0270 (enum in L0506-0081).
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\TextBox

### L0506-0278 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\TextBox\TextDirection - property.md`
- **Gist:** Base text direction of a TextBox (Auto by default, or forced LTR/RTL).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — text input boxes; the cinematic has no input fields.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\TextLabel

### L0506-0279 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\TextLabel\TextDirection - property.md`
- **Gist:** Base text direction of a TextLabel, inferred from content by default.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the subtitle label keeps `Auto` (L0506-0091).
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail

### L0506-0280 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail\FaceCamera - property.md`
- **Gist:** When true, a Trail's segments always turn toward the current camera; changing it affects existing segments at once.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderFX324; SaberTrailPolicy133; rule 1.2.4; C4, C8; QA-VFX-01, QA-CON-05
- **How:** Unlike 323's limb smears, 324 creates no Trail at all: saber trails are off by policy and QA-CON-05/QA-VFX-01 fail any Trail instance. Speed reads come from the 7-frame stroke itself, sparks, the FOV punch and the blade light sweeping the walls.
- **Check:** QA-VFX-01, QA-CON-05

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\UIGridLayout

### L0506-0281 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\UIGridLayout\FillDirectionMaxCells - property.md`
- **Gist:** Maximum cells per row or column before a UI grid wraps.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — menu grid layout.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\UIGridStyleLayout

### L0506-0282 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\UIGridStyleLayout\FillDirection - property.md`
- **Gist:** Axis along which a grid or list layout places UI elements.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the property behind L0506-0080.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\UIPageLayout

### L0506-0283 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\UIPageLayout\Animated - property.md`
- **Gist:** Whether a page layout tweens between pages or switches instantly.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — paged menus.
- **Check:** —

### L0506-0284 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\UIPageLayout\EasingDirection - property.md`
- **Gist:** Easing direction of animated page transitions (Out by default).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same paged-menu feature as L0506-0283.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ViewportFrame

### L0506-0285 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ViewportFrame\CurrentCamera - property.md`
- **Gist:** Camera used to render a ViewportFrame's 3D children; its CFrame and field of view are stored with the frame.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no ViewportFrame is used; the cut renders through `workspace.CurrentCamera` (L0506-0288).
- **Check:** —

### L0506-0286 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ViewportFrame\LightDirection - property.md`
- **Gist:** Direction of a ViewportFrame's single light source (default (−1, −1, −1)).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same unused ViewportFrame as L0506-0285.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Workspace

### L0506-0287 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Workspace\ClientAnimatorThrottling - property.md`
- **Gist:** Client throttling of remote models' animations by visibility, frame rate and animation count.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same setting as L0506-0070.
- **Check:** —

### L0506-0288 · S00–S12
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Workspace\CurrentCamera - property.md`
- **Gist:** The local player's active Camera; assigning it destroys other Workspace cameras, and a destroyed or nil camera is replaced by a new one.
- **Verdict:** APPLIED
- **Applies to:** VaderDirector324 `Update` and restore; VaderUltPreview324; C7; QA-LIF-02, QA-LIF-03
- **How:** The director reads `workspace.CurrentCamera` afresh every `Update` and never assigns a new Camera, because assigning destroys the others; a camera replaced mid-scene still gets the lease writes and the restore. Harness objects may sit under the current camera (Archivable false) but the harness never swaps it.
- **Check:** QA-LIF-02, QA-LIF-03

### L0506-0289 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Workspace\ImprovedAnimationConstraint - property.md`
- **Gist:** Rollout switch giving AnimationConstraints separate linear and angular strength and damping.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no AnimationConstraint is simulated; the R6 joint check is L0506-0032.
- **Check:** —

### L0506-0290 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Workspace\PathfindingUseImprovedSearch - property.md`
- **Gist:** Rollout switch for PathfindingService's improved search algorithm.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same setting as L0506-0082 (bot navigation).
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\advanced

### L0506-0291 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\advanced\blender_directory_layout.md`
- **Gist:** Where Blender keeps preferences, startup files, extensions, caches and temporary files on each operating system, and the variables that move them.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender manual page `advanced/blender_directory_layout`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\animation

### L0506-0292 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\animation\animation_editors.md`
- **Gist:** Controls shared by Blender's animation editors: playhead snapping, playback sync modes, keying and auto-keying, transport buttons and the preview range.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender manual page `animation/animation_editors`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: frame-dropping playback is our t/τ sampling (QA-FPS-01).
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\animation\armatures\bones\editing

### L0506-0293 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\animation\armatures\bones\editing\switch_direction.md`
- **Gist:** Edit-mode tool that reverses selected bones so heads become tails, breaking or reversing the chains they belong to.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender manual page `editing/switch_direction`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\animation\armatures\posing\editing

### L0506-0294 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\animation\armatures\posing\editing\pose_library.md`
- **Gist:** Poses stored as one-frame actions, applied whole or to selected bones, blended by a factor, flipped left-right, or exaggerated past full strength.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender manual page `editing/pose_library`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: the pose library is `VaderData324.poses`.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\animation\constraints\motion_tracking

### L0506-0295 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\animation\constraints\motion_tracking\camera_solver.md`
- **Gist:** A constraint that makes a Blender camera follow a camera move reconstructed from tracked live-action footage.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender manual page `motion_tracking/camera_solver`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\animation

### L0506-0296 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\animation\motion_paths.md`
- **Gist:** Motion paths draw a point's position as per-frame dots over a range (bone heads or tails), around the current frame or across a set range.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender manual page `animation/motion_paths`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: the arc check is QA-ANI-14.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\compositing\types\filter\blur

### L0506-0297 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\compositing\types\filter\blur\directional_blur.md`
- **Gist:** A compositor node that smears an image along a direction, rotation or scale, often used to fake motion blur.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender manual page `blur/directional_blur`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\compositing\types\input\scene

### L0506-0298 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\compositing\types\input\scene\active_camera.md`
- **Gist:** Compositor version of the Active Camera node; the page only includes the geometry-nodes description.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender manual page `scene/active_camera`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0299 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\compositing\types\input\scene\camera_info.md`
- **Gist:** Compositor version of the Camera Info node; the page only includes the geometry-nodes description of camera outputs.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender manual page `scene/camera_info`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\compositing\types\transform

### L0506-0300 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\compositing\types\transform\lens_distortion.md`
- **Gist:** A compositor node that simulates barrel or pincushion lens distortion and colour dispersion.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender manual page `transform/lens_distortion`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\compositing\types\utilities\matrix

### L0506-0301 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\compositing\types\utilities\matrix\transform_direction.md`
- **Gist:** Compositor page that includes the geometry-nodes Transform Direction node: a matrix applied to a direction vector.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender manual page `matrix/transform_direction`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0302 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\compositing\types\utilities\matrix\transpose_matrix.md`
- **Gist:** Compositor page that includes the geometry-nodes Transpose Matrix node.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender manual page `matrix/transpose_matrix`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\editors\3dview\animation

### L0506-0303 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\editors\3dview\animation\world_space_animation_copy_paste.md`
- **Gist:** Copies animation between objects or bones in world space so the motion looks identical under different parents; pasting keys every frame.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender manual page `animation/world_space_animation_copy_paste`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: 324 has one static space H, so no space hand-off is needed.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\editors\3dview\navigate

### L0506-0304 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\editors\3dview\navigate\camera_view.md`
- **Gist:** How to view and place the active camera; cameras bound to frames create cuts, and a mirrored view helps check balance.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender manual page `navigate/camera_view`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: cuts are integer-frame events (QA-CAM-01).
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\editors\preferences

### L0506-0305 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\editors\preferences\animation.md`
- **Gist:** Animation preferences: default keyed channels, insert-only-needed, visual keying of constrained results, and default interpolation and handles for new keys.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender manual page `preferences/animation`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: constraints are solved live, never baked (QA-ANI-10).
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\grease_pencil\modes\draw\tools

### L0506-0306 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\grease_pencil\modes\draw\tools\arc.md`
- **Gist:** Grease Pencil drawing tool that creates arc strokes with a chosen brush, subdivisions and thickness profile.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender manual page `tools/arc`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\modeling\curves\properties

### L0506-0307 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\modeling\curves\properties\path_animation.md`
- **Gist:** Path animation moves children along a curve by a keyable evaluation-time value, with optional clamping at the ends and follow rotation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender manual page `properties/path_animation`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: bolts are straight lines evaluated in τ (§7.2).
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\modeling\geometry_nodes\curve\primitives

### L0506-0308 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\modeling\geometry_nodes\curve\primitives\arc.md`
- **Gist:** Geometry-nodes primitive that builds a poly-spline arc from a radius and angles or from three points.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender manual page `primitives/arc`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\modeling\geometry_nodes\input\scene

### L0506-0309 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\modeling\geometry_nodes\input\scene\active_camera.md`
- **Gist:** Geometry-nodes input that outputs the scene's active camera object.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the content included by L0506-0298 (Active Camera node).
- **Check:** —

### L0506-0310 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\modeling\geometry_nodes\input\scene\camera_info.md`
- **Gist:** Geometry-nodes input that outputs a camera's projection matrix, focal length, sensor size, shift, clipping and orthographic settings.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the content included by L0506-0299 (Camera Info node).
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\modeling\geometry_nodes\utilities\matrix

### L0506-0311 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\modeling\geometry_nodes\utilities\matrix\transform_direction.md`
- **Gist:** Geometry-nodes utility that multiplies a direction vector by a transformation matrix.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the content included by L0506-0301.
- **Check:** —

### L0506-0312 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\modeling\geometry_nodes\utilities\matrix\transpose_matrix.md`
- **Gist:** Geometry-nodes utility that flips a matrix over its diagonal.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the content included by L0506-0302.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\movie_clip\tracking\clip\sidebar\track

### L0506-0313 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\movie_clip\tracking\clip\sidebar\track\camera.md`
- **Gist:** Settings of the physical camera that shot tracked footage: sensor width, pixel aspect, focal length, optical centre and distortion model.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender manual page `track/camera`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render

### L0506-0314 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\cameras.md`
- **Gist:** Camera settings: focal length or field of view, sensor fit, shift, clipping, depth of field, safe areas with centre-cut, background images and composition guides.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender manual page `render/cameras`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: vertical FOV and aspect checks live in QA-CAM-05.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\cycles\object_settings

### L0506-0315 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\cycles\object_settings\cameras.md`
- **Gist:** Cycles panoramic camera projections: equirectangular, central cylindrical, cubemap face, fisheye and mirror ball.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender manual page `object_settings/cameras`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\cycles\osl

### L0506-0316 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\cycles\osl\camera.md`
- **Gist:** Cycles custom cameras written as OSL shaders that turn a sensor position into a ray.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender manual page `osl/camera`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\cycles\render_settings

### L0506-0317 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\cycles\render_settings\motion_blur.md`
- **Gist:** Render motion blur integrates movement over a shutter interval measured in frames and placed before, around or after each frame.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender manual page `render_settings/motion_blur`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: Roblox renders no motion blur and 324 uses no Trails (QA-VFX-01).
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\eevee\render_settings

### L0506-0318 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\eevee\render_settings\motion_blur.md`
- **Gist:** EEVEE motion-blur settings: shutter position and time, background bleeding bias, maximum blur and accumulation steps.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same concept as L0506-0317 for the other render engine.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\freestyle\view_layer\line_style\modifiers\alpha

### L0506-0319 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\freestyle\view_layer\line_style\modifiers\alpha\distance_from_camera.md`
- **Gist:** Freestyle alpha-modifier page that includes the shared distance-from-camera description.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender manual page `alpha/distance_from_camera`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\freestyle\view_layer\line_style\modifiers\color

### L0506-0320 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\freestyle\view_layer\line_style\modifiers\color\distance_from_camera.md`
- **Gist:** Freestyle modifier that maps a stroke's distance from the camera onto a property range.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the content included by L0506-0319.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\freestyle\view_layer\line_style\modifiers\thickness

### L0506-0321 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\freestyle\view_layer\line_style\modifiers\thickness\distance_from_camera.md`
- **Gist:** Freestyle thickness-modifier page that includes the shared distance-from-camera description.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same included content as L0506-0319.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\output

### L0506-0322 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\output\animation.md`
- **Gist:** Rendering animations to disk, straight to video or as frame sequences assembled later in the sequencer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender manual page `output/animation`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0323 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\output\animation_player.md`
- **Gist:** Blender's player previews rendered frames at a chosen rate, with frame stepping, ping-pong and horizontal or vertical flipping for fresh eyes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender manual page `output/animation_player`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: flipped-frame review is a QA-VIS aid.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\shader_nodes\input

### L0506-0324 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\shader_nodes\input\camera_data.md`
- **Gist:** Shader node giving the view vector, Z depth and distance from the camera to the shading point.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender manual page `input/camera_data`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\scene_layout\object\editing

### L0506-0325 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\scene_layout\object\editing\animation.md`
- **Gist:** Converts rotation animation between rotation modes while keeping the evaluated orientation, optionally keying every frame; interpolation may change afterwards.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender manual page `editing/animation`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: rotations are evaluated as quaternions (L0506-0044).
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\sculpt_paint\sculpting\brushes

### L0506-0326 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\sculpt_paint\sculpting\brushes\pose.md`
- **Gist:** Sculpt brush that bends mesh regions like a rig, with rotate, scale or squash modes and IK segments.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender manual page `brushes/pose`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\video_editing\setup

### L0506-0327 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\video_editing\setup\directory_structure.md`
- **Gist:** Advice to keep a video project's footage, audio and project files in one numbered folder tree so nothing goes missing.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender manual page `setup/directory_structure`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Routes

### L0506-0328 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Routes\Animation and Timing.md`
- **Gist:** Route page listing manual sections on animation, actions, keyframes, graph editor, dope sheet, NLA and timeline.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender index page `Animation and Timing`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0329 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Routes\Camera and Scene Layout.md`
- **Gist:** Route page listing manual sections on cameras, scenes, objects and the 3D viewport.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender index page `Camera and Scene Layout`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Python API Reference\Subjects

### L0506-0330 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Subjects\Animation and Rigging.md`
- **Gist:** Subject index of Blender animation and rigging API types with one-line descriptions and member counts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender index page `Animation and Rigging`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0331 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Subjects\Rendering Camera and Lighting.md`
- **Gist:** Subject index of Blender rendering, camera and lighting API types with descriptions and member counts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender index page `Rendering Camera and Lighting`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Python API Reference\Types

### L0506-0332 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\ActionKeyframeStrip.md`
- **Gist:** Blender 4.4 layered-action strip holding a bag of F-curves per action slot, with lookup and key-insert functions.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender Python type `ActionKeyframeStrip`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0333 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\ActionPoseMarkers.md`
- **Gist:** An action's own markers, used to label poses or moments inside that action rather than on the scene timeline.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender Python type `ActionPoseMarkers`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: clip markers follow L0506-0046.
- **Check:** —

### L0506-0334 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\AnimData.md`
- **Gist:** An ID's animation container: active action, NLA tracks, the action's blend type and influence, extrapolation past its range, and drivers.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender Python type `AnimData`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: blend types map to layer modes (L0506-0057).
- **Check:** —

### L0506-0335 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\AnimDataDrivers.md`
- **Gist:** The collection of driver curves through which expressions compute a property every frame from other values.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender Python type `AnimDataDrivers`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: speeds come from analytic positions (QA-FPS-03).
- **Check:** —

### L0506-0336 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\AnimViz.md`
- **Gist:** Container of motion-visualisation settings; it holds the motion-path settings.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — motion paths are mapped at L0506-0296.
- **Check:** —

### L0506-0337 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\AnimVizMotionPaths.md`
- **Gist:** Motion-path settings: display type and calculation range, head or tail point, frame step and numbers, keyframe highlighting and camera-space baking.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same settings as the manual page L0506-0296.
- **Check:** —

### L0506-0338 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\BlendDataCameras.md`
- **Gist:** The blend file's camera collection, with functions to add, remove and tag camera data-blocks.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender Python type `BlendDataCameras`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0339 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\BoidRuleFight.md`
- **Gist:** Boid particle rule that makes flock members attack others within a distance and flee to another distance.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender Python type `BoidRuleFight`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0340 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\Camera.md`
- **Gist:** The camera data-block API: lens and sensor, sensor fit, horizontal and vertical angles, clipping, shift, depth of field, safe areas, guides and panoramic types.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender Python type `Camera`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: Roblox FieldOfView is vertical (L0506-0041).
- **Check:** —

### L0506-0341 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\CameraBackgroundImage.md`
- **Gist:** Reference images or clips shown behind or over the camera view, with opacity, fit method, offset, scale, rotation and flips.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender Python type `CameraBackgroundImage`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: a reference overlay is a QA-VIS step.
- **Check:** —

### L0506-0342 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\CameraBackgroundImages.md`
- **Gist:** Collection API to add, remove or clear a camera's background images.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — collection wrapper for L0506-0341.
- **Check:** —

### L0506-0343 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\CameraDOFSettings.md`
- **Gist:** Camera depth-of-field settings: focus object or bone, focus distance, f-stop, aperture blades, rotation and anamorphic ratio.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender Python type `CameraDOFSettings`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: DOF focus distance is written per frame by the director (C1).
- **Check:** —

### L0506-0344 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\CameraSolverConstraint.md`
- **Gist:** API type of the constraint that locks an object to the reconstructed camera motion of a tracked clip.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same feature as L0506-0295.
- **Check:** —

### L0506-0345 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\CameraStereoData.md`
- **Gist:** Stereoscopic camera settings: convergence mode and distance, interocular distance, spherical stereo and pole merging.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender Python type `CameraStereoData`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0346 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\CompositorNodeLensdist.md`
- **Gist:** API type of the compositor lens-distortion node, with projector, jitter and fit options.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same node as L0506-0300.
- **Check:** —

### L0506-0347 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\FCurveKeyframePoints.md`
- **Gist:** Collection API for an F-curve's keys: insert, add, remove, clear, sort chronologically, remove duplicates and recalculate handles.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender Python type `FCurveKeyframePoints`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: key times must strictly increase (C7 validator).
- **Check:** —

### L0506-0348 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\FunctionNodeTransformDirection.md`
- **Gist:** API type of the geometry-nodes Transform Direction node.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same node as L0506-0301.
- **Check:** —

### L0506-0349 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\FunctionNodeTransposeMatrix.md`
- **Gist:** API type of the geometry-nodes Transpose Matrix node.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same node as L0506-0302.
- **Check:** —

### L0506-0350 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\GeometryNodeCurveArc.md`
- **Gist:** API type of the geometry-nodes Arc primitive, with radius or three-point mode.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same node as L0506-0308.
- **Check:** —

### L0506-0351 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\GeometryNodeInputActiveCamera.md`
- **Gist:** API type of the geometry-nodes input that returns the scene's active camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same node as L0506-0298.
- **Check:** —

### L0506-0352 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\Keyframe.md`
- **Gist:** A Bézier keyframe: handle types, per-segment interpolation (constant, linear, Bézier, eased curves, overshooting back/bounce/elastic), easing side and key type.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender Python type `Keyframe`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: the ease vocabulary is L0506-0078 and L0506-0084.
- **Check:** —

### L0506-0353 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\LineStyleAlphaModifier_DistanceFromCamera.md`
- **Gist:** API type of the Freestyle alpha modifier driven by distance from the camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same feature as L0506-0319.
- **Check:** —

### L0506-0354 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\LineStyleColorModifier_DistanceFromCamera.md`
- **Gist:** API type of the Freestyle colour modifier driven by distance from the camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same feature as L0506-0319.
- **Check:** —

### L0506-0355 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\LineStyleThicknessModifier_DistanceFromCamera.md`
- **Gist:** API type of the Freestyle thickness modifier driven by distance from the camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same feature as L0506-0319.
- **Check:** —

### L0506-0356 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\MotionPath.md`
- **Gist:** A cached list of an element's world-space positions per frame, with range, colours, thickness and line options.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the motion-path data behind L0506-0296 (the proposed arc probe stores the same per-frame positions).
- **Check:** —

### L0506-0357 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\MotionPathVert.md`
- **Gist:** One cached point of a motion path, with its location and selection state.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — part of the motion-path data at L0506-0296.
- **Check:** —

### L0506-0358 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\MovieReconstructedCamera.md`
- **Gist:** A camera solved from tracking for one frame: frame number, world matrix and reconstruction error.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender Python type `MovieReconstructedCamera`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0359 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\MovieTrackingCamera.md`
- **Gist:** Tracking-camera intrinsics API: distortion models and coefficients, sensor width, focal length in mm or pixels, optical centre and pixel aspect.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same intrinsics as L0506-0313.
- **Check:** —

### L0506-0360 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\MovieTrackingReconstructedCameras.md`
- **Gist:** Collection of solved tracking cameras, with lookup and an interpolated matrix by frame.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — match-moving output as in L0506-0358.
- **Check:** —

### L0506-0361 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\NodeSocketVectorDirection.md`
- **Gist:** Node socket type for a 3D direction vector with a default value.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender Python type `NodeSocketVectorDirection`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0362 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\NodeTreeInterfaceSocketVectorDirection.md`
- **Gist:** Node-group interface socket for a direction vector, with subtype, default and value limits.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same socket type as L0506-0361.
- **Check:** —

### L0506-0363 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\Pose.md`
- **Gist:** An armature's pose: per-bone channels, IK solver settings, X-mirror options, and functions to apply or blend an action's pose at a chosen time.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender Python type `Pose`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: R6 poses are six-joint tables (L0506-0050).
- **Check:** —

### L0506-0364 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\PoseBone.md`
- **Gist:** One bone's pose channel: location, rotation in quaternion, Euler or axis-angle modes, IK locks, limits and stiffness, and final matrices after constraints.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender Python type `PoseBone`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: hip roll stays ≤ 20° (QA-ANI-08).
- **Check:** —

### L0506-0365 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\PoseBoneConstraints.md`
- **Gist:** A bone's ordered constraint stack, with functions to add, remove, copy and reorder constraints.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender Python type `PoseBoneConstraints`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: constraint order is plant → hand → strike → look.
- **Check:** —

### L0506-0366 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\RetimingKey.md`
- **Gist:** A sequencer key that ties a strip frame to a timeline frame; moving keys changes playback speed between them.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender Python type `RetimingKey`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: retiming is the §8.2 τ rate map.
- **Check:** —

### L0506-0367 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\RetimingKeys.md`
- **Gist:** Collection API to add retiming keys to a strip or reset them.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — collection wrapper for L0506-0366.
- **Check:** —

### L0506-0368 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\ScriptDirectory.md`
- **Gist:** An extra Python script directory with a name and a path laid out like Blender's own script folders.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender Python type `ScriptDirectory`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0369 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\ScriptDirectoryCollection.md`
- **Gist:** Collection API to add or remove extra Python script directories.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — collection wrapper for L0506-0368.
- **Check:** —

### L0506-0370 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\ShaderNodeCameraData.md`
- **Gist:** API type of the shader node that returns view vector, depth and distance from the camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same node as L0506-0324.
- **Check:** —

### L0506-0371 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\TextureNodeCompose.md`
- **Gist:** Legacy texture node that composes a colour from separate channels.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender Python type `TextureNodeCompose`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0372 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\TextureNodeDecompose.md`
- **Gist:** Legacy texture node that splits a colour into separate channels.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — counterpart of L0506-0371.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Subjects

### L0506-0373 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Subjects\Animation and Rigging.md`
- **Gist:** Route page listing the member archive's animation and rigging types with symbol counts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender index page `Animation and Rigging`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0374 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Subjects\Rendering Camera and Lighting.md`
- **Gist:** Route page listing the member archive's rendering, camera and lighting types with symbol counts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender index page `Rendering Camera and Lighting`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Action

### L0506-0375 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Action\function-flip_with_pose.md`
- **Gist:** Mirrors a whole action across the X axis, using a reference armature to pair left and right bones.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `Action.flip_with_pose`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: the clip mirror flag must match the real side (C2).
- **Check:** —

### L0506-0376 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Action\property-pose_markers.md`
- **Gist:** An action's collection of pose markers, used to label poses inside it.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same feature as L0506-0333.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\AdjustmentStrip

### L0506-0377 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\AdjustmentStrip\property-animation_offset_end.md`
- **Gist:** Sequencer adjustment-strip property that trims frames from the end of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `AdjustmentStrip.animation_offset_end`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0378 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\AdjustmentStrip\property-animation_offset_start.md`
- **Gist:** Sequencer adjustment-strip property that trims frames from the start of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — start-side twin of L0506-0377.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\AnimVizMotionPaths

### L0506-0379 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\AnimVizMotionPaths\property-has_motion_paths.md`
- **Gist:** Read-only flag telling whether any bone motion paths need recalculating.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — motion-path setting; the concept is mapped at L0506-0296.
- **Check:** —

### L0506-0380 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\AnimVizMotionPaths\property-show_keyframe_action_all.md`
- **Gist:** Motion-path option that searches the whole action for keyframes to mark instead of the bone's own group.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — motion-path display setting; concept at L0506-0296.
- **Check:** —

### L0506-0381 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\AnimVizMotionPaths\property-show_keyframe_highlight.md`
- **Gist:** Motion-path option that emphasises where keyframes sit along the path.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — motion-path display setting; concept at L0506-0296.
- **Check:** —

### L0506-0382 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\AnimVizMotionPaths\property-show_keyframe_numbers.md`
- **Gist:** Motion-path option that prints frame numbers beside keyframes on the path.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — motion-path display setting; concept at L0506-0296.
- **Check:** —

### L0506-0383 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\AnimVizMotionPaths\property-use_camera_space_bake.md`
- **Gist:** Bakes motion-path points into the active camera's screen space; the result only holds for that camera, not across marker-bound switches.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `AnimVizMotionPaths.use_camera_space_bake`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: screen direction is checked by QA-CAM-06.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\AnimViz

### L0506-0384 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\AnimViz\property-motion_path.md`
- **Gist:** Pointer from the motion-visualisation settings to their motion-path settings.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — motion-path setting; concept at L0506-0296.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Armature

### L0506-0385 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Armature\property-animation_data.md`
- **Gist:** Pointer from an armature data-block to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `Armature.animation_data`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0386 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Armature\property-pose_position.md`
- **Gist:** Shows an armature either in its rest (binding) pose or in its posed state.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `Armature.pose_position`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: a rest-pose test belongs to QA-ANI-01.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\AssetShelf

### L0506-0387 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\AssetShelf\property-search_filter.md`
- **Gist:** Text filter that narrows the assets shown in an asset shelf by name.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `AssetShelf.search_filter`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\BlendData

### L0506-0388 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\BlendData\property-cameras.md`
- **Gist:** The blend file's collection of camera data-blocks.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same collection as L0506-0338.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Bone

### L0506-0389 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Bone\function-convert_local_to_pose.md`
- **Gist:** Converts a bone matrix between local and pose space using caller-supplied rest and parent matrices, honouring inherit-scale and local-location options.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `Bone.convert_local_to_pose`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: joint-space conversion is L0506-0050.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\BrushGpencilSettings

### L0506-0390 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\BrushGpencilSettings\property-fill_direction.md`
- **Gist:** Grease Pencil fill-brush option that fills either the enclosed area or its inverse.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `BrushGpencilSettings.fill_direction`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Brush

### L0506-0391 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Brush\property-grad_spacing.md`
- **Gist:** Brush option setting how far a stroke travels before its colour gradient repeats.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `Brush.grad_spacing`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0392 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Brush\property-pose_deform_type.md`
- **Gist:** Pose-brush deformation type: rotate and twist, scale and translate, or squash and stretch.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — sculpt pose-brush setting, see L0506-0326.
- **Check:** —

### L0506-0393 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Brush\property-pose_ik_segments.md`
- **Gist:** Number of IK chain segments the sculpt pose brush uses to bend the mesh.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — sculpt pose-brush setting, see L0506-0326.
- **Check:** —

### L0506-0394 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Brush\property-pose_offset.md`
- **Gist:** Offset of the sculpt pose brush's origin relative to the brush radius.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — sculpt pose-brush setting, see L0506-0326.
- **Check:** —

### L0506-0395 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Brush\property-pose_origin_type.md`
- **Gist:** How the sculpt pose brush finds the rotation origins of its segments.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — sculpt pose-brush setting, see L0506-0326.
- **Check:** —

### L0506-0396 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Brush\property-pose_smooth_iterations.md`
- **Gist:** Smoothing passes applied to the sculpt pose brush's per-vertex weights.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — sculpt pose-brush setting, see L0506-0326.
- **Check:** —

### L0506-0397 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Brush\property-spacing.md`
- **Gist:** Distance between brush daubs as a percentage of the brush diameter.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — brush stroke spacing, as L0506-0391.
- **Check:** —

### L0506-0398 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Brush\property-use_grab_silhouette.md`
- **Gist:** Grab-brush option that tries to auto-mask the object's silhouette.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `Brush.use_grab_silhouette`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0399 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Brush\property-use_pose_ik_anchored.md`
- **Gist:** Keeps the last segment of the sculpt pose brush's IK chain fixed in place.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — sculpt pose-brush setting, see L0506-0326.
- **Check:** —

### L0506-0400 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Brush\property-use_pose_lock_rotation.md`
- **Gist:** Stops the sculpt pose brush rotating segments while in scale mode.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — sculpt pose-brush setting, see L0506-0326.
- **Check:** —

### L0506-0401 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Brush\property-use_pressure_spacing.md`
- **Gist:** Makes brush spacing follow tablet pressure.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — brush stroke spacing, as L0506-0391.
- **Check:** —

### L0506-0402 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Brush\property-use_scene_spacing.md`
- **Gist:** Measures brush spacing in view space or in scene space at the stroke location.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — brush stroke spacing, as L0506-0391.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\CacheFile

### L0506-0403 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\CacheFile\property-animation_data.md`
- **Gist:** Pointer from a cache-file data-block to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L0506-0385 on another data-block type.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\CameraBackgroundImage

### L0506-0404 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\CameraBackgroundImage\property-use_camera_clip.md`
- **Gist:** Background-image option that shows the movie clip of the active scene camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `CameraBackgroundImage.use_camera_clip`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Camera

### L0506-0405 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Camera\property-animation_data.md`
- **Gist:** Pointer from a camera data-block to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L0506-0385.
- **Check:** —

### L0506-0406 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Camera\property-fisheye_lens.md`
- **Gist:** Focal length in millimetres of the fisheye panoramic lens.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — panoramic lens setting covered by L0506-0315.
- **Check:** —

### L0506-0407 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Camera\property-lens.md`
- **Gist:** Perspective focal length in millimetres, 50 by default.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — lens maths at L0506-0314 (a Blender "50 mm" is ≈ 23° vertical at 16:9).
- **Check:** —

### L0506-0408 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Camera\property-lens_unit.md`
- **Gist:** Whether the lens is edited in millimetres or as a field-of-view angle in the interface.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — lens units are covered by L0506-0314.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\CompositorNodeMask

### L0506-0409 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\CompositorNodeMask\property-motion_blur_samples.md`
- **Gist:** Number of motion-blur samples used by the compositor's mask node.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `CompositorNodeMask.motion_blur_samples`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0410 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\CompositorNodeMask\property-motion_blur_shutter.md`
- **Gist:** Mask-node motion-blur exposure expressed as a factor of the frame rate.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same mask-node blur group as L0506-0409.
- **Check:** —

### L0506-0411 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\CompositorNodeMask\property-use_motion_blur.md`
- **Gist:** Enables multi-sampled motion blur on the compositor's mask node.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same mask-node blur group as L0506-0409.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\CompositorNodePlaneTrackDeform

### L0506-0412 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\CompositorNodePlaneTrackDeform\property-motion_blur_samples.md`
- **Gist:** Number of motion-blur samples on the plane-track deform node.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same setting as L0506-0409 on another node.
- **Check:** —

### L0506-0413 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\CompositorNodePlaneTrackDeform\property-motion_blur_shutter.md`
- **Gist:** Plane-track deform node's motion-blur exposure as a factor of the frame rate.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same setting as L0506-0409 on another node.
- **Check:** —

### L0506-0414 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\CompositorNodePlaneTrackDeform\property-use_motion_blur.md`
- **Gist:** Enables multi-sampled motion blur on the plane-track deform node.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same setting as L0506-0409 on another node.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Curve

### L0506-0415 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Curve\property-animation_data.md`
- **Gist:** Pointer from a curve data-block to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L0506-0385.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Curves

### L0506-0416 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Curves\property-animation_data.md`
- **Gist:** Pointer from a hair-curves data-block to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L0506-0385.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\DopeSheet

### L0506-0417 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\DopeSheet\property-show_cameras.md`
- **Gist:** Dope-sheet filter that includes camera-related animation channels.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `DopeSheet.show_cameras`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\DynamicPaintBrushSettings

### L0506-0418 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\DynamicPaintBrushSettings\property-ray_direction.md`
- **Gist:** Dynamic-paint brush option choosing the projection ray direction, canvas normal or brush normal.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `DynamicPaintBrushSettings.ray_direction`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Event

### L0506-0419 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Event\property-direction.md`
- **Gist:** Direction of a mouse drag event: any, north, east, south or west.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `Event.direction`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ExplodeModifier

### L0506-0420 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ExplodeModifier\property-use_edge_cut.md`
- **Gist:** Explode-modifier option that cuts face edges to make cleaner mesh shrapnel.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `ExplodeModifier.use_edge_cut`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\FCurve

### L0506-0421 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FCurve\function-convert_to_keyframes.md`
- **Gist:** Turns an F-curve's raw per-frame samples back into editable keyframes with linear interpolation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `FCurve.convert_to_keyframes`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: the spec keeps sparse keys, not sampled rows.
- **Check:** —

### L0506-0422 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FCurve\property-keyframe_points.md`
- **Gist:** An F-curve's collection of user-editable keyframes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — key collection mapped at L0506-0347.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\FieldSettings

### L0506-0423 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FieldSettings\property-z_direction.md`
- **Gist:** Force-field option to act along the positive, negative or both Z directions.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `FieldSettings.z_direction`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\FileAssetSelectIDFilter

### L0506-0424 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FileAssetSelectIDFilter\property-experimental_filter_camera.md`
- **Gist:** Asset-browser filter that shows camera data-blocks.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `FileAssetSelectIDFilter.experimental_filter_camera`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\FileSelectIDFilter

### L0506-0425 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FileSelectIDFilter\property-category_animation.md`
- **Gist:** File-browser filter that shows animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `FileSelectIDFilter.category_animation`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0426 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FileSelectIDFilter\property-filter_camera.md`
- **Gist:** File-browser filter that shows camera data-blocks.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same filter as L0506-0424.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\FileSelectParams

### L0506-0427 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FileSelectParams\property-directory.md`
- **Gist:** Directory currently shown in Blender's file browser.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `FileSelectParams.directory`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0428 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FileSelectParams\property-filter_search.md`
- **Gist:** Name or tag filter, with wildcards, in Blender's file browser.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `FileSelectParams.filter_search`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\FluidDomainSettings

### L0506-0429 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FluidDomainSettings\property-cache_directory.md`
- **Gist:** Folder that stores a fluid simulation's cache files.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `FluidDomainSettings.cache_directory`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0430 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FluidDomainSettings\property-noise_time_anim.md`
- **Gist:** Animation time of the noise added to a fluid simulation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `FluidDomainSettings.noise_time_anim`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\FollowTrackConstraint

### L0506-0431 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FollowTrackConstraint\property-camera.md`
- **Gist:** Camera to which a follow-track constraint parents tracked motion, defaulting to the scene camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `FollowTrackConstraint.camera`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\FreestyleLineSet

### L0506-0432 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FreestyleLineSet\property-exclude_silhouette.md`
- **Gist:** Freestyle line-set option that excludes silhouette edges.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `FreestyleLineSet.exclude_silhouette`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0433 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FreestyleLineSet\property-select_silhouette.md`
- **Gist:** Freestyle line-set option that selects silhouette edges between visible and hidden faces.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — counterpart of L0506-0432.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\FreestyleLineStyle

### L0506-0434 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FreestyleLineStyle\property-animation_data.md`
- **Gist:** Pointer from a Freestyle line style to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L0506-0385.
- **Check:** —

### L0506-0435 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FreestyleLineStyle\property-texture_spacing.md`
- **Gist:** Spacing of textures along a Freestyle stroke.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `FreestyleLineStyle.texture_spacing`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\GPencilSculptGuide

### L0506-0436 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GPencilSculptGuide\property-spacing.md`
- **Gist:** Distance between guide lines for Grease Pencil sculpting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `GPencilSculptGuide.spacing`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilFrame

### L0506-0437 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilFrame\property-keyframe_type.md`
- **Gist:** Tags a Grease Pencil frame as key, breakdown, extreme, jitter (filler or baked) or generated, to classify keys visually.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `GreasePencilFrame.keyframe_type`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: key, breakdown and extreme labels may name C2's table rows.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilLineartModifier

### L0506-0438 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilLineartModifier\property-shadow_camera_far.md`
- **Gist:** Far clipping distance of the line-art modifier's shadow camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `GreasePencilLineartModifier.shadow_camera_far`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0439 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilLineartModifier\property-shadow_camera_near.md`
- **Gist:** Near clipping distance of the line-art modifier's shadow camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same line-art modifier group as L0506-0438.
- **Check:** —

### L0506-0440 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilLineartModifier\property-shadow_camera_size.md`
- **Gist:** Orthographic coverage of the line-art modifier's shadow camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same line-art modifier group as L0506-0438.
- **Check:** —

### L0506-0441 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilLineartModifier\property-silhouette_filtering.md`
- **Gist:** Line-art choice between contours, group silhouettes and individual silhouettes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same line-art modifier group as L0506-0438.
- **Check:** —

### L0506-0442 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilLineartModifier\property-source_camera.md`
- **Gist:** Camera object the line-art modifier uses instead of the active camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same line-art modifier group as L0506-0438.
- **Check:** —

### L0506-0443 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilLineartModifier\property-use_custom_camera.md`
- **Gist:** Switch that makes line art use a custom camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same line-art modifier group as L0506-0438.
- **Check:** —

### L0506-0444 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilLineartModifier\property-use_invert_silhouette.md`
- **Gist:** Line-art option that selects anti-silhouette lines.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same line-art modifier group as L0506-0438.
- **Check:** —

### L0506-0445 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilLineartModifier\property-use_offset_towards_custom_camera.md`
- **Gist:** Line-art option to offset strokes toward the custom camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same line-art modifier group as L0506-0438.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilShrinkwrapModifier

### L0506-0446 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilShrinkwrapModifier\property-use_negative_direction.md`
- **Gist:** Grease Pencil shrinkwrap option letting points move in the axis's negative direction.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `GreasePencilShrinkwrapModifier.use_negative_direction`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0447 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilShrinkwrapModifier\property-use_positive_direction.md`
- **Gist:** Grease Pencil shrinkwrap option letting points move in the axis's positive direction.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — counterpart of L0506-0446.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\GreasePencil

### L0506-0448 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GreasePencil\property-animation_data.md`
- **Gist:** Pointer from a legacy Grease Pencil object to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L0506-0385.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilv3

### L0506-0449 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilv3\property-animation_data.md`
- **Gist:** Pointer from a Grease Pencil v3 object to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L0506-0385.
- **Check:** —

### L0506-0450 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilv3\property-onion_keyframe_type.md`
- **Gist:** Filters which key types appear as onion-skin ghosts around the current Grease Pencil frame.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `GreasePencilv3.onion_keyframe_type`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: onion-skin stills are a QA-VIS aid.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\IDOverrideLibrary

### L0506-0451 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\IDOverrideLibrary\property-hierarchy_root.md`
- **Gist:** The library-override ID at the root of the override hierarchy this ID belongs to.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `IDOverrideLibrary.hierarchy_root`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0452 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\IDOverrideLibrary\property-is_in_hierarchy.md`
- **Gist:** Whether a library override belongs to a hierarchy or stands alone.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same override group as L0506-0451.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ID

### L0506-0453 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ID\function-animation_data_clear.md`
- **Gist:** Removes all animation data from an ID.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `ID.animation_data_clear`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0454 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ID\function-animation_data_create.md`
- **Gist:** Creates animation data on an ID type that supports it.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — counterpart of L0506-0453.
- **Check:** —

### L0506-0455 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ID\function-override_hierarchy_create.md`
- **Gist:** Makes an editable local override copy of a linked data-block and most of its dependencies.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same override group as L0506-0451.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ImageStrip

### L0506-0456 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ImageStrip\property-animation_offset_end.md`
- **Gist:** Image-strip property that trims frames from the end of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same sequencer trim as L0506-0377.
- **Check:** —

### L0506-0457 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ImageStrip\property-animation_offset_start.md`
- **Gist:** Image-strip property that trims frames from the start of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same sequencer trim as L0506-0377.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\KeyMapItem

### L0506-0458 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\KeyMapItem\property-direction.md`
- **Gist:** Direction of a key-map drag event: any, north, east, south or west.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same drag direction as L0506-0419.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Key

### L0506-0459 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Key\property-animation_data.md`
- **Gist:** Pointer from a shape-key block to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L0506-0385.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Lattice

### L0506-0460 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Lattice\property-animation_data.md`
- **Gist:** Pointer from a lattice to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L0506-0385.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\LightProbe

### L0506-0461 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\LightProbe\property-animation_data.md`
- **Gist:** Pointer from a light probe to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L0506-0385.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Light

### L0506-0462 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Light\property-animation_data.md`
- **Gist:** Pointer from a light data-block to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L0506-0385.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\MaskStrip

### L0506-0463 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MaskStrip\property-animation_offset_end.md`
- **Gist:** Mask-strip property that trims frames from the end of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same sequencer trim as L0506-0377.
- **Check:** —

### L0506-0464 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MaskStrip\property-animation_offset_start.md`
- **Gist:** Mask-strip property that trims frames from the start of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same sequencer trim as L0506-0377.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Mask

### L0506-0465 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Mask\property-animation_data.md`
- **Gist:** Pointer from a mask data-block to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L0506-0385.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Material

### L0506-0466 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Material\property-animation_data.md`
- **Gist:** Pointer from a material to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L0506-0385.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Mesh

### L0506-0467 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Mesh\property-animation_data.md`
- **Gist:** Pointer from a mesh data-block to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L0506-0385.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\MetaBall

### L0506-0468 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MetaBall\property-animation_data.md`
- **Gist:** Pointer from a metaball data-block to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L0506-0385.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\MetaStrip

### L0506-0469 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MetaStrip\property-animation_offset_end.md`
- **Gist:** Meta-strip property that trims frames from the end of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same sequencer trim as L0506-0377.
- **Check:** —

### L0506-0470 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MetaStrip\property-animation_offset_start.md`
- **Gist:** Meta-strip property that trims frames from the start of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same sequencer trim as L0506-0377.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\MovieClipProxy

### L0506-0471 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieClipProxy\property-directory.md`
- **Gist:** Folder where a movie clip's proxy files are stored.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `MovieClipProxy.directory`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\MovieClipStrip

### L0506-0472 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieClipStrip\property-animation_offset_end.md`
- **Gist:** Movie-clip-strip property that trims frames from the end of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same sequencer trim as L0506-0377.
- **Check:** —

### L0506-0473 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieClipStrip\property-animation_offset_start.md`
- **Gist:** Movie-clip-strip property that trims frames from the start of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same sequencer trim as L0506-0377.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\MovieClip

### L0506-0474 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieClip\property-animation_data.md`
- **Gist:** Pointer from a movie clip to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L0506-0385.
- **Check:** —

### L0506-0475 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieClip\property-use_proxy_custom_directory.md`
- **Gist:** Stores a clip's proxy images in a custom folder instead of beside the movie.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same proxy-path group as L0506-0471.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\MovieStrip

### L0506-0476 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieStrip\property-animation_offset_end.md`
- **Gist:** Movie-strip property that trims frames from the end of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same sequencer trim as L0506-0377.
- **Check:** —

### L0506-0477 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieStrip\property-animation_offset_start.md`
- **Gist:** Movie-strip property that trims frames from the start of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same sequencer trim as L0506-0377.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingMarker

### L0506-0478 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingMarker\property-search_max.md`
- **Gist:** Corner of a tracking marker's search area, normalised and relative to the marker.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `MovieTrackingMarker.search_max`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0479 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingMarker\property-search_min.md`
- **Gist:** Opposite corner of a tracking marker's search area, normalised and relative to the marker.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — counterpart of L0506-0478.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingObject

### L0506-0480 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingObject\property-is_camera.md`
- **Gist:** Marks a tracking object as the camera being solved.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `MovieTrackingObject.is_camera`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0481 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingObject\property-keyframe_a.md`
- **Gist:** First frame used to initialise a tracking reconstruction.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `MovieTrackingObject.keyframe_a`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0482 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingObject\property-keyframe_b.md`
- **Gist:** Second frame used to initialise a tracking reconstruction.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — counterpart of L0506-0481.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingReconstruction

### L0506-0483 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingReconstruction\property-cameras.md`
- **Gist:** Collection of cameras solved by tracking.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same collection as L0506-0358.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingSettings

### L0506-0484 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingSettings\property-default_motion_model.md`
- **Gist:** Default motion model for new tracks, from location only up to perspective variants.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `MovieTrackingSettings.default_motion_model`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0485 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingSettings\property-default_search_size.md`
- **Gist:** Size of the search area for newly created tracks.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same tracking-settings group as L0506-0484.
- **Check:** —

### L0506-0486 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingSettings\property-use_keyframe_selection.md`
- **Gist:** Lets the tracking solver pick its own initial keyframes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same tracking-settings group as L0506-0484.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingTrack

### L0506-0487 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingTrack\property-motion_model.md`
- **Gist:** Motion model one track uses while tracking.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same setting as L0506-0484 on a single track.
- **Check:** —

### L0506-0488 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingTrack\property-select_search.md`
- **Gist:** Whether a track's search area is selected.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `MovieTrackingTrack.select_search`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\MulticamStrip

### L0506-0489 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MulticamStrip\property-animation_offset_end.md`
- **Gist:** Multicam-strip property that trims frames from the end of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same sequencer trim as L0506-0377.
- **Check:** —

### L0506-0490 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MulticamStrip\property-animation_offset_start.md`
- **Gist:** Multicam-strip property that trims frames from the start of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same sequencer trim as L0506-0377.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\NlaStrip

### L0506-0491 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\NlaStrip\property-use_animated_influence.md`
- **Gist:** Lets a keyed F-curve drive an NLA strip's influence instead of its automatic blend-in and blend-out ramps.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `NlaStrip.use_animated_influence`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: blend windows are explicit (L0506-0036).
- **Check:** —

### L0506-0492 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\NlaStrip\property-use_animated_time.md`
- **Gist:** Lets a keyed F-curve drive an NLA strip's local time instead of plain linear playback.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `NlaStrip.use_animated_time`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: slowed playback is the τ rate 0.2 of §8.2.
- **Check:** —

### L0506-0493 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\NlaStrip\property-use_animated_time_cyclic.md`
- **Gist:** Wraps an animated strip time so it cycles between the action's start and end frames.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `NlaStrip.use_animated_time_cyclic`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: loop seams are L0506-0021.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\NodeTree

### L0506-0494 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\NodeTree\property-animation_data.md`
- **Gist:** Pointer from a node tree to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L0506-0385.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\NodesModifierBake

### L0506-0495 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\NodesModifierBake\property-directory.md`
- **Gist:** Disk folder where a geometry-nodes bake is stored.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `NodesModifierBake.directory`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\NodesModifier

### L0506-0496 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\NodesModifier\property-bake_directory.md`
- **Gist:** Disk folder where a nodes modifier stores its bake data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same bake path as L0506-0495.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\NormalEditModifier

### L0506-0497 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\NormalEditModifier\property-use_direction_parallel.md`
- **Gist:** Gives all custom normals one direction, from origin to target, in directional mode.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `NormalEditModifier.use_direction_parallel`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ObjectSolverConstraint

### L0506-0498 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ObjectSolverConstraint\property-camera.md`
- **Gist:** Camera to which an object-solver constraint parents motion, defaulting to the scene camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L0506-0431 on another tracking constraint.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Object

### L0506-0499 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Object\function-calc_matrix_camera.md`
- **Gist:** Builds a camera object's projection matrix for a given render width, height and scale factors.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `Object.calc_matrix_camera`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: projection with declared aspects is QA-CAM-05.
- **Check:** —

### L0506-0500 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Object\function-camera_fit_coords.md`
- **Gist:** Computes where a camera must stand, or its orthographic scale, to see every one of a set of points.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `Object.camera_fit_coords`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: camera fitting for clearance is QA-CAM-04.
- **Check:** —

### L0506-0501 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Object\property-animation_data.md`
- **Gist:** Pointer from an object to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L0506-0385.
- **Check:** —

### L0506-0502 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Object\property-animation_visualization.md`
- **Gist:** An object's motion-visualisation settings (the field reuses the generic animation-data label).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — motion paths are mapped at L0506-0296.
- **Check:** —

### L0506-0503 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Object\property-motion_path.md`
- **Gist:** An object's cached motion path.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — motion paths are mapped at L0506-0296.
- **Check:** —

### L0506-0504 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Object\property-pose.md`
- **Gist:** The current pose of an armature object.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the pose concept is mapped at L0506-0363.
- **Check:** —

### L0506-0505 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Object\property-use_camera_lock_parent.md`
- **Gist:** When the viewport is locked to the camera, moves the camera's parent instead of the camera itself.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `Object.use_camera_lock_parent`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0506 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Object\property-visible_camera.md`
- **Gist:** Whether an object is visible to camera rays when rendering.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `Object.visible_camera`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\OceanModifier

### L0506-0507 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\OceanModifier\property-wave_direction.md`
- **Gist:** Main direction of aligned waves in the ocean modifier.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `OceanModifier.wave_direction`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ParticleSettings

### L0506-0508 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ParticleSettings\property-animation_data.md`
- **Gist:** Pointer from particle settings to their animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L0506-0385.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ParticleSystem

### L0506-0509 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ParticleSystem\property-use_keyed_timing.md`
- **Gist:** Uses key times for a keyed particle system.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `ParticleSystem.use_keyed_timing`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\PointCloud

### L0506-0510 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PointCloud\property-animation_data.md`
- **Gist:** Pointer from a point cloud to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L0506-0385.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\PoseBone

### L0506-0511 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PoseBone\property-motion_path.md`
- **Gist:** A pose bone's cached motion path.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — motion paths are mapped at L0506-0296.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Pose

### L0506-0512 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Pose\function-apply_pose_from_action.md`
- **Gist:** Evaluates an action at a given time and applies the result to the selected bones, or all bones.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — mapped at L0506-0363 (a clip layer sampled at local time).
- **Check:** —

### L0506-0513 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Pose\function-blend_pose_from_action.md`
- **Gist:** Evaluates an action at a given time and blends it into the current pose by a factor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — mapped at L0506-0363 (a clip layer with a weight).
- **Check:** —

### L0506-0514 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Pose\property-animation_visualization.md`
- **Gist:** An armature pose's motion-visualisation settings.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — motion paths are mapped at L0506-0296.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\PreferencesEdit

### L0506-0515 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesEdit\property-keyframe_new_handle_type.md`
- **Gist:** Handle type given to new keyframes, auto-clamped by default.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — handle types are mapped at L0506-0352 (clamped-tangent proposal).
- **Check:** —

### L0506-0516 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesEdit\property-keyframe_new_interpolation_type.md`
- **Gist:** Interpolation for the first key of a new F-curve, Bézier by default, with eased and overshooting alternatives.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — interpolation modes are mapped at L0506-0352.
- **Check:** —

### L0506-0517 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesEdit\property-show_only_selected_curve_keyframes.md`
- **Gist:** Shows and edits keyframes only on selected F-curves.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `PreferencesEdit.show_only_selected_curve_keyframes`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0518 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesEdit\property-use_anim_channel_group_colors.md`
- **Gist:** Colours animation channels by their group, such as bone groups.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `PreferencesEdit.use_anim_channel_group_colors`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0519 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesEdit\property-use_auto_keyframe_insert_needed.md`
- **Gist:** Makes auto-keying skip keys that would not change the animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `PreferencesEdit.use_auto_keyframe_insert_needed`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0520 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesEdit\property-use_duplicate_camera.md`
- **Gist:** Duplicates camera data together with a duplicated camera object.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `PreferencesEdit.use_duplicate_camera`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0521 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesEdit\property-use_keyframe_insert_available.md`
- **Gist:** Inserts keys only on properties that are already animated.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same keying-preference group as L0506-0519.
- **Check:** —

### L0506-0522 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesEdit\property-use_keyframe_insert_needed.md`
- **Gist:** Makes manual keying skip keys that would not change the animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same keying-preference group as L0506-0519.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\PreferencesFilePaths

### L0506-0523 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesFilePaths\property-animation_player.md`
- **Gist:** Path to a custom external player for animations and frame sequences.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `PreferencesFilePaths.animation_player`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0524 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesFilePaths\property-animation_player_preset.md`
- **Gist:** Preset choice of external frame player, the built-in one by default.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same file-path preference group as L0506-0523.
- **Check:** —

### L0506-0525 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesFilePaths\property-font_directory.md`
- **Gist:** Default folder Blender searches for fonts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same file-path preference group as L0506-0523.
- **Check:** —

### L0506-0526 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesFilePaths\property-i18n_branches_directory.md`
- **Gist:** Folder of a local translation checkout used to translate the interface.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same file-path preference group as L0506-0523.
- **Check:** —

### L0506-0527 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesFilePaths\property-render_cache_directory.md`
- **Gist:** Folder where raw render results are cached.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same file-path preference group as L0506-0523.
- **Check:** —

### L0506-0528 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesFilePaths\property-render_output_directory.md`
- **Gist:** Default render output folder for new scenes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same file-path preference group as L0506-0523.
- **Check:** —

### L0506-0529 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesFilePaths\property-sound_directory.md`
- **Gist:** Default folder Blender searches for sounds.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same file-path preference group as L0506-0523.
- **Check:** —

### L0506-0530 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesFilePaths\property-temporary_directory.md`
- **Gist:** Folder for temporary save files, ignored if it does not exist.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same file-path preference group as L0506-0523.
- **Check:** —

### L0506-0531 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesFilePaths\property-texture_directory.md`
- **Gist:** Default folder Blender searches for textures.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same file-path preference group as L0506-0523.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\PreferencesInput

### L0506-0532 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesInput\property-ndof_lock_camera_pan_zoom.md`
- **Gist:** With a 3D mouse, pans and zooms the camera view instead of leaving it when orbiting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `PreferencesInput.ndof_lock_camera_pan_zoom`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0533 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesInput\property-touchpad_scroll_direction.md`
- **Gist:** Traditional or natural touchpad scroll direction on Wayland.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `PreferencesInput.touchpad_scroll_direction`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\PreferencesView

### L0506-0534 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesView\property-pie_animation_timeout.md`
- **Gist:** Time for a pie menu's unfold animation, in hundredths of a second.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `PreferencesView.pie_animation_timeout`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0535 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesView\property-view2d_grid_spacing_min.md`
- **Gist:** Minimum number of pixels between grid lines in 2D editors.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `PreferencesView.view2d_grid_spacing_min`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0536 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesView\property-view_frame_keyframes.md`
- **Gist:** Number of keyframes around the cursor kept in view when framing the timeline.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `PreferencesView.view_frame_keyframes`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Preferences

### L0506-0537 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Preferences\property-use_recent_searches.md`
- **Gist:** Sorts recently searched items to the top of search menus.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `Preferences.use_recent_searches`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Property

### L0506-0538 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Property\property-is_animatable.md`
- **Gist:** Whether an RNA property can be animated.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `Property.is_animatable`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\RegionView3D

### L0506-0539 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\RegionView3D\property-view_camera_offset.md`
- **Gist:** View shift applied while looking through the camera in the viewport.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `RegionView3D.view_camera_offset`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0540 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\RegionView3D\property-view_camera_zoom.md`
- **Gist:** Zoom factor of the viewport's camera view.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same viewport camera-view group as L0506-0539.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\RenderEngine

### L0506-0541 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\RenderEngine\function-camera_model_matrix.md`
- **Gist:** Render-engine call returning a camera's normalised model matrix, optionally for spherical stereo.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `RenderEngine.camera_model_matrix`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0542 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\RenderEngine\function-camera_shift_x.md`
- **Gist:** Render-engine call returning a camera's horizontal lens shift.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same render-engine group as L0506-0541.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\RenderLayer

### L0506-0543 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\RenderLayer\property-use_motion_blur.md`
- **Gist:** Renders motion blur in this render layer when the scene enables it.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — render motion blur, mapped at L0506-0317.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\RenderSettings

### L0506-0544 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\RenderSettings\property-motion_blur_position.md`
- **Gist:** Places the shutter interval at, before or after the current frame.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — render motion blur, mapped at L0506-0317.
- **Check:** —

### L0506-0545 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\RenderSettings\property-motion_blur_shutter.md`
- **Gist:** Shutter time in frames between opening and closing, half a frame by default.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — render motion blur, mapped at L0506-0317.
- **Check:** —

### L0506-0546 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\RenderSettings\property-motion_blur_shutter_curve.md`
- **Gist:** Curve describing how far the shutter is open over time.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — render motion blur, mapped at L0506-0317.
- **Check:** —

### L0506-0547 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\RenderSettings\property-use_motion_blur.md`
- **Gist:** Enables multi-sampled 3D scene motion blur.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — render motion blur, mapped at L0506-0317.
- **Check:** —

### L0506-0548 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\RenderSettings\property-use_stamp_camera.md`
- **Gist:** Writes the active camera's name into the metadata of rendered images.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `RenderSettings.use_stamp_camera`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: stills are named by shot, t and τ in C8's evidence pack.
- **Check:** —

### L0506-0549 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\RenderSettings\property-use_stamp_lens.md`
- **Gist:** Writes the active camera's lens into the metadata of rendered images.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same stamp idea as L0506-0548 (FOV in the still's label).
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SceneDisplay

### L0506-0550 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SceneDisplay\property-light_direction.md`
- **Gist:** Direction of the workbench light used for viewport shadows and highlights.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `SceneDisplay.light_direction`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SceneEEVEE

### L0506-0551 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SceneEEVEE\property-motion_blur_depth_scale.md`
- **Gist:** EEVEE setting that limits background bleeding onto the blurred foreground.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — render motion blur, mapped at L0506-0317.
- **Check:** —

### L0506-0552 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SceneEEVEE\property-motion_blur_max.md`
- **Gist:** Maximum distance in pixels that EEVEE motion blur may spread.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — render motion blur, mapped at L0506-0317.
- **Check:** —

### L0506-0553 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SceneEEVEE\property-motion_blur_steps.md`
- **Gist:** Number of EEVEE accumulation steps used for accurate motion blur.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — render motion blur, mapped at L0506-0317.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SceneRenderView

### L0506-0554 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SceneRenderView\property-camera_suffix.md`
- **Gist:** Suffix that selects the cameras of one view in a stereo or multi-view render.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `SceneRenderView.camera_suffix`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SceneStrip

### L0506-0555 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SceneStrip\property-animation_offset_end.md`
- **Gist:** Scene-strip property that trims frames from the end of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same sequencer trim as L0506-0377.
- **Check:** —

### L0506-0556 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SceneStrip\property-animation_offset_start.md`
- **Gist:** Scene-strip property that trims frames from the start of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same sequencer trim as L0506-0377.
- **Check:** —

### L0506-0557 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SceneStrip\property-scene_camera.md`
- **Gist:** Overrides which camera a sequencer scene strip renders through.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `SceneStrip.scene_camera`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Scene

### L0506-0558 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Scene\property-animation_data.md`
- **Gist:** Pointer from a scene to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L0506-0385.
- **Check:** —

### L0506-0559 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Scene\property-camera.md`
- **Gist:** The scene's active camera used for rendering.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `Scene.camera`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Screen

### L0506-0560 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Screen\property-is_animation_playing.md`
- **Gist:** Read-only flag showing that animation playback is running.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `Screen.is_animation_playing`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ScriptDirectory

### L0506-0561 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ScriptDirectory\property-directory.md`
- **Gist:** Alternate script path with startup, add-on, module and preset subfolders.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same script-path member as L0506-0368.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Sculpt

### L0506-0562 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Sculpt\property-symmetrize_direction.md`
- **Gist:** Source and destination sides for the sculpt symmetrise operator.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `Sculpt.symmetrize_direction`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SequencerTimelineOverlay

### L0506-0563 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SequencerTimelineOverlay\property-show_strip_retiming.md`
- **Gist:** Draws retiming keys on top of sequencer strips.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `SequencerTimelineOverlay.show_strip_retiming`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ShaderNodeTangent

### L0506-0564 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ShaderNodeTangent\property-direction_type.md`
- **Gist:** Method the tangent shader node uses, such as radial around an axis.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `ShaderNodeTangent.direction_type`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ShaderNodeTexBrick

### L0506-0565 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ShaderNodeTexBrick\property-squash.md`
- **Gist:** Width factor for brick rows picked by the offset frequency in the brick texture.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `ShaderNodeTexBrick.squash`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0566 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ShaderNodeTexBrick\property-squash_frequency.md`
- **Gist:** How often rows of the brick texture are squashed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same brick-texture group as L0506-0565.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ShaderNodeTexSky

### L0506-0567 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ShaderNodeTexSky\property-sun_direction.md`
- **Gist:** Direction from which the sky texture's sun shines.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `ShaderNodeTexSky.sun_direction`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ShrinkwrapModifier

### L0506-0568 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ShrinkwrapModifier\property-use_negative_direction.md`
- **Gist:** Shrinkwrap option letting vertices move in the axis's negative direction.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same option as L0506-0446 on the mesh modifier.
- **Check:** —

### L0506-0569 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ShrinkwrapModifier\property-use_positive_direction.md`
- **Gist:** Shrinkwrap option letting vertices move in the axis's positive direction.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same option as L0506-0446 on the mesh modifier.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SoundStrip

### L0506-0570 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SoundStrip\property-animation_offset_end.md`
- **Gist:** Sound-strip property that trims frames from the end of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same sequencer trim as L0506-0377.
- **Check:** —

### L0506-0571 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SoundStrip\property-animation_offset_start.md`
- **Gist:** Sound-strip property that trims frames from the start of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same sequencer trim as L0506-0377.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SpaceClipEditor

### L0506-0572 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceClipEditor\property-show_graph_tracks_motion.md`
- **Gist:** Shows the speed curves of selected tracks in the clip editor's graph.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `SpaceClipEditor.show_graph_tracks_motion`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0573 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceClipEditor\property-show_marker_search.md`
- **Gist:** Shows the search box of tracking markers in the clip editor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same tracking search area as L0506-0478.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SpaceDopeSheetEditor

### L0506-0574 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceDopeSheetEditor\property-show_pose_markers.md`
- **Gist:** Shows the active action's own markers instead of scene markers in the action editor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `SpaceDopeSheetEditor.show_pose_markers`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0575 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceDopeSheetEditor\property-use_auto_merge_keyframes.md`
- **Gist:** Merges keys that land close together after a transform in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `SpaceDopeSheetEditor.use_auto_merge_keyframes`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SpaceGraphEditor

### L0506-0576 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceGraphEditor\property-use_auto_merge_keyframes.md`
- **Gist:** Merges keys that land close together after a transform in the graph editor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same option as L0506-0575 in another editor.
- **Check:** —

### L0506-0577 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceGraphEditor\property-use_only_selected_keyframe_handles.md`
- **Gist:** Shows and edits handles only on selected keys in the graph editor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `SpaceGraphEditor.use_only_selected_keyframe_handles`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SpaceNodeEditor

### L0506-0578 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceNodeEditor\property-insert_offset_direction.md`
- **Gist:** Side to which nodes shift when a node is inserted between them.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `SpaceNodeEditor.insert_offset_direction`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SpaceNodeOverlay

### L0506-0579 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceNodeOverlay\property-show_timing.md`
- **Gist:** Overlay showing each node's last execution time.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `SpaceNodeOverlay.show_timing`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SpaceOutliner

### L0506-0580 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceOutliner\property-use_filter_object_camera.md`
- **Gist:** Outliner filter that shows camera objects.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `SpaceOutliner.use_filter_object_camera`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SpaceProperties

### L0506-0581 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceProperties\property-search_filter.md`
- **Gist:** Live search string in the properties editor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `SpaceProperties.search_filter`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0582 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceProperties\property-tab_search_results.md`
- **Gist:** Whether each visible properties tab holds a search match.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same search feature as L0506-0581.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SpaceSequenceEditor

### L0506-0583 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceSequenceEditor\property-show_overexposed.md`
- **Gist:** Marks overexposed areas of the sequencer preview with zebra stripes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `SpaceSequenceEditor.show_overexposed`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: the zebra test is QA-VFX-06.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SpaceView3D

### L0506-0584 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceView3D\property-camera.md`
- **Gist:** Camera used by one viewport when it is unlocked from the scene camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `SpaceView3D.camera`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0585 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceView3D\property-lens.md`
- **Gist:** Field of view of the free viewport, given as a lens value.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `SpaceView3D.lens`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0586 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceView3D\property-lock_camera.md`
- **Gist:** Lets viewport navigation move the camera while in camera view.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `SpaceView3D.lock_camera`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0587 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceView3D\property-show_camera_path.md`
- **Gist:** Shows the camera path reconstructed by motion tracking.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `SpaceView3D.show_camera_path`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0588 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceView3D\property-show_gizmo_camera_dof_distance.md`
- **Gist:** Viewport gizmo for adjusting the camera's focus distance.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `SpaceView3D.show_gizmo_camera_dof_distance`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0589 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceView3D\property-show_gizmo_camera_lens.md`
- **Gist:** Viewport gizmo for adjusting focal length or orthographic scale.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `SpaceView3D.show_gizmo_camera_lens`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0590 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceView3D\property-show_object_select_camera.md`
- **Gist:** Allows cameras to be selected in the viewport.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `SpaceView3D.show_object_select_camera`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0591 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceView3D\property-show_object_viewport_camera.md`
- **Gist:** Shows camera objects in the viewport.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `SpaceView3D.show_object_viewport_camera`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0592 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceView3D\property-show_stereo_3d_cameras.md`
- **Gist:** Shows the left and right stereo cameras in the viewport.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `SpaceView3D.show_stereo_3d_cameras`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0593 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceView3D\property-use_local_camera.md`
- **Gist:** Uses a viewport-local camera instead of the scene camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `SpaceView3D.use_local_camera`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Speaker

### L0506-0594 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Speaker\property-animation_data.md`
- **Gist:** Pointer from a speaker object to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L0506-0385.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\StripProxy

### L0506-0595 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\StripProxy\property-directory.md`
- **Gist:** Folder where a sequencer strip's proxy files are stored.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same proxy path as L0506-0471.
- **Check:** —

### L0506-0596 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\StripProxy\property-use_proxy_custom_directory.md`
- **Gist:** Stores a sequencer strip's proxy files in a custom folder.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same proxy option as L0506-0471.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Strip

### L0506-0597 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Strip\property-show_retiming_keys.md`
- **Gist:** Shows a strip's retiming keys so they can be moved.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same overlay as L0506-0563.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\TextureNodeBricks

### L0506-0598 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\TextureNodeBricks\property-squash.md`
- **Gist:** Width factor for brick rows in the legacy bricks texture node.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same brick-texture setting as L0506-0565.
- **Check:** —

### L0506-0599 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\TextureNodeBricks\property-squash_frequency.md`
- **Gist:** Squashes every Nth row of the legacy bricks texture.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same brick-texture setting as L0506-0565.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Texture

### L0506-0600 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Texture\property-animation_data.md`
- **Gist:** Pointer from a texture to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L0506-0385.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ThemeClipEditor

### L0506-0601 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeClipEditor\property-path_keyframe_after.md`
- **Gist:** Theme colour of path keyframes after the current frame in the clip editor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `ThemeClipEditor.path_keyframe_after`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0602 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeClipEditor\property-path_keyframe_before.md`
- **Gist:** Theme colour of path keyframes before the current frame in the clip editor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme group as L0506-0601.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet

### L0506-0603 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe.md`
- **Gist:** Theme colour of keyframes in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `ThemeDopeSheet.keyframe`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0604 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe_border.md`
- **Gist:** Theme colour of a keyframe's border in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L0506-0603.
- **Check:** —

### L0506-0605 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe_border_selected.md`
- **Gist:** Theme colour of a selected keyframe's border in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L0506-0603.
- **Check:** —

### L0506-0606 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe_breakdown.md`
- **Gist:** Theme colour of breakdown keys in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L0506-0603.
- **Check:** —

### L0506-0607 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe_breakdown_selected.md`
- **Gist:** Theme colour of selected breakdown keys in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L0506-0603.
- **Check:** —

### L0506-0608 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe_extreme.md`
- **Gist:** Theme colour of extreme keys in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L0506-0603.
- **Check:** —

### L0506-0609 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe_extreme_selected.md`
- **Gist:** Theme colour of selected extreme keys in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L0506-0603.
- **Check:** —

### L0506-0610 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe_generated.md`
- **Gist:** Theme colour of tool-generated keys in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L0506-0603.
- **Check:** —

### L0506-0611 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe_generated_selected.md`
- **Gist:** Theme colour of selected tool-generated keys in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L0506-0603.
- **Check:** —

### L0506-0612 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe_jitter.md`
- **Gist:** Theme colour of jitter (filler) keys in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L0506-0603.
- **Check:** —

### L0506-0613 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe_jitter_selected.md`
- **Gist:** Theme colour of selected jitter keys in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L0506-0603.
- **Check:** —

### L0506-0614 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe_movehold.md`
- **Gist:** Theme colour of moving-hold keys in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L0506-0603.
- **Check:** —

### L0506-0615 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe_movehold_selected.md`
- **Gist:** Theme colour of selected moving-hold keys in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L0506-0603.
- **Check:** —

### L0506-0616 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe_scale_factor.md`
- **Gist:** Scale factor for the drawn height of keyframes in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme group as L0506-0603.
- **Check:** —

### L0506-0617 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe_selected.md`
- **Gist:** Theme colour of selected keyframes in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L0506-0603.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ThemeNLAEditor

### L0506-0618 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeNLAEditor\property-keyframe_border.md`
- **Gist:** Theme colour of a keyframe's border in the NLA editor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L0506-0603.
- **Check:** —

### L0506-0619 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeNLAEditor\property-keyframe_border_selected.md`
- **Gist:** Theme colour of a selected keyframe's border in the NLA editor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L0506-0603.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ThemeSequenceEditor

### L0506-0620 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeSequenceEditor\property-keyframe.md`
- **Gist:** Theme colour of keyframes in the video sequencer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L0506-0603.
- **Check:** —

### L0506-0621 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeSequenceEditor\property-keyframe_border.md`
- **Gist:** Theme colour of a keyframe's border in the video sequencer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L0506-0603.
- **Check:** —

### L0506-0622 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeSequenceEditor\property-keyframe_border_selected.md`
- **Gist:** Theme colour of a selected keyframe's border in the video sequencer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L0506-0603.
- **Check:** —

### L0506-0623 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeSequenceEditor\property-keyframe_breakdown.md`
- **Gist:** Theme colour of breakdown keys in the video sequencer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L0506-0603.
- **Check:** —

### L0506-0624 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeSequenceEditor\property-keyframe_breakdown_selected.md`
- **Gist:** Theme colour of selected breakdown keys in the video sequencer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L0506-0603.
- **Check:** —

### L0506-0625 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeSequenceEditor\property-keyframe_generated.md`
- **Gist:** Theme colour of tool-generated keys in the video sequencer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L0506-0603.
- **Check:** —

### L0506-0626 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeSequenceEditor\property-keyframe_generated_selected.md`
- **Gist:** Theme colour of selected tool-generated keys in the video sequencer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L0506-0603.
- **Check:** —

### L0506-0627 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeSequenceEditor\property-keyframe_movehold.md`
- **Gist:** Theme colour of moving-hold keys in the video sequencer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L0506-0603.
- **Check:** —

### L0506-0628 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeSequenceEditor\property-keyframe_movehold_selected.md`
- **Gist:** Theme colour of selected moving-hold keys in the video sequencer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L0506-0603.
- **Check:** —

### L0506-0629 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeSequenceEditor\property-keyframe_selected.md`
- **Gist:** Theme colour of selected keyframes in the video sequencer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L0506-0603.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ThemeView3D

### L0506-0630 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeView3D\property-bone_pose.md`
- **Gist:** Outline colour of selected pose bones in the 3D viewport.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L0506-0603.
- **Check:** —

### L0506-0631 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeView3D\property-bone_pose_active.md`
- **Gist:** Outline colour of the active pose bone in the 3D viewport.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L0506-0603.
- **Check:** —

### L0506-0632 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeView3D\property-text_keyframe.md`
- **Gist:** Colour of the viewport text that marks keyed objects.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same theme-colour group as L0506-0603.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\TimelineMarker

### L0506-0633 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\TimelineMarker\property-camera.md`
- **Gist:** Camera that becomes active at a timeline marker's frame.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — frame-bound camera switching is mapped at L0506-0304 (cuts as integer-frame events).
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ToolSettings

### L0506-0634 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ToolSettings\property-keyframe_type.md`
- **Gist:** Key type given to newly inserted keys: key, breakdown, extreme, jitter or generated.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — key-type vocabulary mapped at L0506-0437.
- **Check:** —

### L0506-0635 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ToolSettings\property-snap_anim_element.md`
- **Gist:** Chooses what transformed keys snap to: whole frames, whole seconds or the nearest marker.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `ToolSettings.snap_anim_element`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: cuts sit on whole 60 fps frames (QA-CAM-01).
- **Check:** —

### L0506-0636 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ToolSettings\property-use_keyframe_cycle_aware.md`
- **Gist:** Keeps keys inserted into cyclic curves inside the cycle and keeps the loop ends in sync.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — loop seams are mapped at L0506-0493.
- **Check:** —

### L0506-0637 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ToolSettings\property-use_keyframe_insert_auto.md`
- **Gist:** Automatic keying of objects, bones and masks whenever they are transformed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `ToolSettings.use_keyframe_insert_auto`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0638 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ToolSettings\property-use_keyframe_insert_keyingset.md`
- **Gist:** Restricts automatic keying to the active keying set.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same auto-keying group as L0506-0637.
- **Check:** —

### L0506-0639 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ToolSettings\property-use_snap_anim.md`
- **Gist:** Enables snapping while transforming keyframes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — frame snapping is mapped at L0506-0635.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\TransformConstraint

### L0506-0640 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\TransformConstraint\property-use_motion_extrapolate.md`
- **Gist:** Lets a transformation constraint extrapolate beyond its mapped ranges.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `TransformConstraint.use_motion_extrapolate`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\UILayout

### L0506-0641 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\UILayout\function-prop_search.md`
- **Gist:** Interface layout call that draws a property field searchable against a collection.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `UILayout.prop_search`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0642 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\UILayout\function-template_menu_search.md`
- **Gist:** Interface template that adds a menu search field.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same interface-search group as L0506-0641.
- **Check:** —

### L0506-0643 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\UILayout\function-template_operator_search.md`
- **Gist:** Interface template that adds an operator search field.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same interface-search group as L0506-0641.
- **Check:** —

### L0506-0644 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\UILayout\function-template_search.md`
- **Gist:** Interface template drawing a searchable data-block selector with new and unlink buttons.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same interface-search group as L0506-0641.
- **Check:** —

### L0506-0645 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\UILayout\function-template_search_preview.md`
- **Gist:** Searchable data-block selector that shows preview thumbnails in rows and columns.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same interface-search group as L0506-0641.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\UserExtensionRepo

### L0506-0646 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\UserExtensionRepo\property-custom_directory.md`
- **Gist:** Local folder that holds an extension repository's extensions.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `UserExtensionRepo.custom_directory`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0647 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\UserExtensionRepo\property-directory.md`
- **Gist:** Local folder containing an extension repository.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same extension-path group as L0506-0646.
- **Check:** —

### L0506-0648 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\UserExtensionRepo\property-use_custom_directory.md`
- **Gist:** Lets the user set where a repository's extensions are stored.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same extension-path group as L0506-0646.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\UserSolidLight

### L0506-0649 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\UserSolidLight\property-direction.md`
- **Gist:** Direction of one studio light used in solid viewport shading.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `UserSolidLight.direction`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\View3DOverlay

### L0506-0650 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\View3DOverlay\property-show_camera_guides.md`
- **Gist:** Shows camera composition guides in the viewport.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — composition guides are mapped at L0506-0314.
- **Check:** —

### L0506-0651 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\View3DOverlay\property-show_motion_paths.md`
- **Gist:** Shows the motion-path overlay in the viewport.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — motion paths are mapped at L0506-0296.
- **Check:** —

### L0506-0652 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\View3DOverlay\property-use_gpencil_show_directions.md`
- **Gist:** Marks the start and end of Grease Pencil strokes with coloured dots.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `View3DOverlay.use_gpencil_show_directions`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ViewLayer

### L0506-0653 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ViewLayer\property-use_motion_blur.md`
- **Gist:** Renders motion blur in this view layer when the scene enables it.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — render motion blur, mapped at L0506-0317.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Volume

### L0506-0654 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Volume\property-animation_data.md`
- **Gist:** Pointer from a volume data-block to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L0506-0385.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\WindowManager

### L0506-0655 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\WindowManager\function-invoke_search_popup.md`
- **Gist:** Opens a search pop-up over an operator's enum property and runs the operator on confirmation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same interface-search group as L0506-0641.
- **Check:** —

### L0506-0656 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\WindowManager\property-addon_search.md`
- **Gist:** Filters add-ons by name, author and category in the preferences.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `WindowManager.addon_search`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0657 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\WindowManager\property-extension_search.md`
- **Gist:** Filters extensions by name, author and category in the preferences.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same search field as L0506-0656.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\WipeStrip

### L0506-0658 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\WipeStrip\property-direction.md`
- **Gist:** Whether a sequencer wipe transition fades in or out.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `WipeStrip.direction`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\World

### L0506-0659 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\World\property-animation_data.md`
- **Gist:** Pointer from a world data-block to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same member as L0506-0385.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\XrActionMapItem

### L0506-0660 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\XrActionMapItem\property-pose_is_controller_aim.md`
- **Gist:** Uses an action's poses as VR controller aim poses.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender API member `XrActionMapItem.pose_is_controller_aim`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0661 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\XrActionMapItem\property-pose_is_controller_grip.md`
- **Gist:** Uses an action's poses as VR controller grip poses.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same VR group as L0506-0660.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\XrSessionSettings

### L0506-0662 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\XrSessionSettings\property-base_pose_angle.md`
- **Gist:** Rotation about Z to which VR headset rotation changes are applied.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same VR group as L0506-0660.
- **Check:** —

### L0506-0663 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\XrSessionSettings\property-base_pose_location.md`
- **Gist:** Location to which VR headset movement is applied.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same VR group as L0506-0660.
- **Check:** —

### L0506-0664 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\XrSessionSettings\property-base_pose_object.md`
- **Gist:** Object whose transform serves as the base for VR headset movement.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same VR group as L0506-0660.
- **Check:** —

### L0506-0665 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\XrSessionSettings\property-base_pose_type.md`
- **Gist:** Whether the VR view's base pose follows the scene camera, an object or a custom transform.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same VR group as L0506-0660.
- **Check:** —

### L0506-0666 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\XrSessionSettings\property-show_object_select_camera.md`
- **Gist:** Allows camera selection inside the VR session.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same VR group as L0506-0660.
- **Check:** —

### L0506-0667 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\XrSessionSettings\property-show_object_viewport_camera.md`
- **Gist:** Shows cameras inside the VR session.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same VR group as L0506-0660.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\XrSessionState

### L0506-0668 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\XrSessionState\function-controller_pose_actions_set.md`
- **Gist:** Sets which actions define VR controller grip and aim poses.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same VR group as L0506-0660.
- **Check:** —

### L0506-0669 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\XrSessionState\function-reset_to_base_pose.md`
- **Gist:** Resets the VR viewer's accumulated position and rotation changes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same VR group as L0506-0660.
- **Check:** —

### L0506-0670 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\XrSessionState\property-viewer_pose_location.md`
- **Gist:** Last known world location of the VR viewer, between the eyes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same VR group as L0506-0660.
- **Check:** —

### L0506-0671 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\XrSessionState\property-viewer_pose_rotation.md`
- **Gist:** Last known world rotation of the VR viewer, as a quaternion.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same VR group as L0506-0660.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Namespaces

### L0506-0672 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Namespaces\anim.md`
- **Gist:** Index of Blender's anim operators: frame changes, channels, channel baking, drivers, keyframes, keying sets, action slots and the preview range.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender index page `anim`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0673 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Namespaces\camera.md`
- **Gist:** Index of the two camera operators: camera presets and safe-area presets.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender index page `camera`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0674 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Namespaces\export_anim.md`
- **Gist:** Index listing the operator that saves a BVH motion-capture file from an armature.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender index page `export_anim`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0675 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Namespaces\import_anim.md`
- **Gist:** Index listing the operator that loads a BVH motion-capture file.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender index page `import_anim`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0676 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Namespaces\pose.md`
- **Gist:** Index of Blender pose operators, including breakdown, push and relax pose sliders, quaternion flipping, rotation-mode setting, IK and motion-path tools.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender index page `pose`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: the q/−q flip check precedes every slerp.
- **Check:** —

### L0506-0677 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Namespaces\poselib.md`
- **Gist:** Index of pose-library operators: apply, blend, create, modify, copy, paste and convert legacy libraries.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender index page `poselib`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\action

### L0506-0678 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\action\keyframe_insert.md`
- **Gist:** Inserts keys in the action editor for all, selected or grouped channels.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender operator `action.keyframe_insert`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0679 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\action\keyframe_type.md`
- **Gist:** Sets the type of selected keys: key, breakdown, moving hold, extreme, jitter or generated.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — key-type vocabulary mapped at L0506-0437.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\anim

### L0506-0680 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\anim\keyframe_clear_button.md`
- **Gist:** Clears all keys on the property under the cursor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same keying-operator group as L0506-0678.
- **Check:** —

### L0506-0681 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\anim\keyframe_clear_v3d.md`
- **Gist:** Removes all keyframe animation from the selected objects.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same keying-operator group as L0506-0678.
- **Check:** —

### L0506-0682 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\anim\keyframe_delete.md`
- **Gist:** Deletes keys on the current frame for the properties of a keying set.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same keying-operator group as L0506-0678.
- **Check:** —

### L0506-0683 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\anim\keyframe_delete_button.md`
- **Gist:** Deletes the current key of the property under the cursor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same keying-operator group as L0506-0678.
- **Check:** —

### L0506-0684 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\anim\keyframe_delete_by_name.md`
- **Gist:** Keymap alias for deleting keyframes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same keying-operator group as L0506-0678.
- **Check:** —

### L0506-0685 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\anim\keyframe_delete_v3d.md`
- **Gist:** Removes keys on the current frame from the selected objects and bones.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same keying-operator group as L0506-0678.
- **Check:** —

### L0506-0686 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\anim\keyframe_insert.md`
- **Gist:** Inserts keys on the current frame using the active keying set or the preferences.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same keying-operator group as L0506-0678.
- **Check:** —

### L0506-0687 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\anim\keyframe_insert_button.md`
- **Gist:** Inserts a key on the property under the cursor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same keying-operator group as L0506-0678.
- **Check:** —

### L0506-0688 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\anim\keyframe_insert_by_name.md`
- **Gist:** Keymap alias for inserting keyframes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same keying-operator group as L0506-0678.
- **Check:** —

### L0506-0689 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\anim\keyframe_insert_menu.md`
- **Gist:** Inserts keys for a chosen keying set, prompting with a menu when none is set.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same keying-operator group as L0506-0678.
- **Check:** —

### L0506-0690 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\anim\merge_animation.md`
- **Gist:** Merges the selected objects' animation into the active object's action.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender operator `anim.merge_animation`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0691 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\anim\update_animated_transform_constraints.md`
- **Gist:** Updates curves and drivers on transform constraints in files from Blender 2.70 or earlier.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender operator `anim.update_animated_transform_constraints`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\armature

### L0506-0692 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\armature\select_hierarchy.md`
- **Gist:** Selects the parent or children of the selected bones in edit mode.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender operator `armature.select_hierarchy`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0693 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\armature\switch_direction.md`
- **Gist:** Swaps head and tail along a chain of selected bones.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same tool as L0506-0293.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\buttons

### L0506-0694 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\buttons\directory_browse.md`
- **Gist:** Opens a directory browser for a path field, with file-type filters and display modes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender operator `buttons.directory_browse`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\clip

### L0506-0695 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\clip\camera_preset_add.md`
- **Gist:** Adds or removes a preset of tracking-camera intrinsics.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — tracking intrinsics as in L0506-0313.
- **Check:** —

### L0506-0696 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\clip\keyframe_delete.md`
- **Gist:** Deletes a tracking keyframe from the selected tracks at the current frame.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender operator `clip.keyframe_delete`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0697 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\clip\keyframe_insert.md`
- **Gist:** Inserts a tracking keyframe on the selected tracks at the current frame.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — counterpart of L0506-0696.
- **Check:** —

### L0506-0698 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\clip\set_solver_keyframe.md`
- **Gist:** Sets the first or second keyframe the camera solver starts from.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — solver keyframes as in L0506-0481.
- **Check:** —

### L0506-0699 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\clip\solve_camera.md`
- **Gist:** Solves camera motion from tracked points.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the match-moving feature of L0506-0295.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\constraint

### L0506-0700 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\constraint\followpath_path_animate.md`
- **Gist:** Adds default evaluation-time animation to the path a follow-path constraint uses.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — path animation mapped at L0506-0307 (the train's zNose).
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\curve

### L0506-0701 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\curve\switch_direction.md`
- **Gist:** Reverses the direction of the selected curve splines.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender operator `curve.switch_direction`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\curves

### L0506-0702 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\curves\switch_direction.md`
- **Gist:** Reverses the direction of the selected hair curves.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same operation as L0506-0701.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\cycles

### L0506-0703 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\cycles\denoise_animation.md`
- **Gist:** Denoises a rendered animation sequence from multilayer EXR passes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender operator `cycles.denoise_animation`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\file

### L0506-0704 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\file\directory_new.md`
- **Gist:** Creates a new directory from the file browser.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender operator `file.directory_new`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0705 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\file\edit_directory_path.md`
- **Gist:** Starts editing the directory field of the file browser.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same file-browser group as L0506-0704.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\font

### L0506-0706 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\font\change_spacing.md`
- **Gist:** Changes the character spacing of 3D text.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender operator `font.change_spacing`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0707 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\font\text_cut.md`
- **Gist:** Cuts the selected 3D text to the clipboard.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender operator `font.text_cut`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\graph

### L0506-0708 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\graph\keyframe_insert.md`
- **Gist:** Inserts keys in the graph editor on all, selected, active or cursor channels.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same keying-operator group as L0506-0678.
- **Check:** —

### L0506-0709 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\graph\keyframe_jump.md`
- **Gist:** Jumps to the previous or next keyframe in the graph editor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender operator `graph.keyframe_jump`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\grease_pencil

### L0506-0710 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\grease_pencil\bake_grease_pencil_animation.md`
- **Gist:** Bakes a Grease Pencil object's transform into drawing keyframes over a frame range, optionally reprojected.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender operator `grease_pencil.bake_grease_pencil_animation`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0711 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\grease_pencil\primitive_arc.md`
- **Gist:** Draws predefined Grease Pencil strokes such as arcs, boxes, lines and circles.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same drawing tool as L0506-0306.
- **Check:** —

### L0506-0712 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\grease_pencil\stroke_switch_direction.md`
- **Gist:** Reverses the point order of the selected Grease Pencil strokes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same operation as L0506-0701.
- **Check:** —

### L0506-0713 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\grease_pencil\weight_toggle_direction.md`
- **Gist:** Toggles add or subtract for the Grease Pencil weight-paint tool.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender operator `grease_pencil.weight_toggle_direction`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\marker

### L0506-0714 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\marker\camera_bind.md`
- **Gist:** Binds the selected camera to a marker on the current frame.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — frame-bound camera switching mapped at L0506-0304.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\mask

### L0506-0715 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\mask\switch_direction.md`
- **Gist:** Reverses the direction of the selected mask splines.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same operation as L0506-0701.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\mesh

### L0506-0716 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\mesh\loopcut.md`
- **Gist:** Adds new edge loops between existing loops, with smoothness and falloff options.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender operator `mesh.loopcut`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\node

### L0506-0717 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\node\links_cut.md`
- **Gist:** Cuts node links by dragging across them.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender operator `node.links_cut`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\object

### L0506-0718 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\object\anim_transforms_to_deltas.md`
- **Gist:** Moves an object's transform animation onto its delta transforms.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender operator `object.anim_transforms_to_deltas`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0719 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\object\camera_add.md`
- **Gist:** Adds a camera object aligned to the world, the view or the 3D cursor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender operator `object.camera_add`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0720 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\object\posemode_toggle.md`
- **Gist:** Turns pose mode on or off for an armature.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender operator `object.posemode_toggle`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0721 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\object\select_camera.md`
- **Gist:** Selects the active camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender operator `object.select_camera`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0722 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\object\select_hierarchy.md`
- **Gist:** Selects the parent or children of the active object.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same selection operator as L0506-0692, for objects.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\outliner

### L0506-0723 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\outliner\collection_hierarchy_delete.md`
- **Gist:** Deletes the selected collection hierarchies in the outliner.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender operator `outliner.collection_hierarchy_delete`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0724 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\outliner\show_hierarchy.md`
- **Gist:** Expands object entries and collapses everything else in the outliner.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same outliner group as L0506-0723.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\particle

### L0506-0725 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\particle\shape_cut.md`
- **Gist:** Cuts hair particles to match a shape object.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender operator `particle.shape_cut`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\pose

### L0506-0726 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\pose\select_hierarchy.md`
- **Gist:** Selects the parent or children of the selected pose bones.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same selection operator as L0506-0692.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\poselib

### L0506-0727 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\poselib\apply_pose_asset.md`
- **Gist:** Applies a pose asset to the rig, with a blend factor and an optional flip.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the pose library is mapped at L0506-0294.
- **Check:** —

### L0506-0728 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\poselib\blend_pose_asset.md`
- **Gist:** Interactively blends a pose asset into the rig, with a factor and an optional flip.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the pose library is mapped at L0506-0294.
- **Check:** —

### L0506-0729 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\poselib\convert_old_object_poselib.md`
- **Gist:** Turns each pose marker of a legacy object pose library into a pose asset.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender operator `poselib.convert_old_object_poselib`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0730 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\poselib\convert_old_poselib.md`
- **Gist:** Turns each pose marker of the current action into a pose asset.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same legacy conversion as L0506-0729.
- **Check:** —

### L0506-0731 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\poselib\create_pose_asset.md`
- **Gist:** Creates a pose asset from the selected bones, with a name, library and catalogue.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the pose library is mapped at L0506-0294.
- **Check:** —

### L0506-0732 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\poselib\pose_asset_select_bones.md`
- **Gist:** Selects or deselects the bones a pose asset uses, optionally flipped.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — pose library at L0506-0294 (the bones a pose uses = the layer's mask).
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\render

### L0506-0733 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\render\play_rendered_anim.md`
- **Gist:** Plays rendered frames or movies in the built-in or an external player.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the player review idea is mapped at L0506-0323.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\rigidbody

### L0506-0734 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\rigidbody\bake_to_keyframes.md`
- **Gist:** Bakes simulated rigid-body motion of the selected objects into keyframes over a frame range and step.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender operator `rigidbody.bake_to_keyframes`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: ballistics are analytic, never baked simulations.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\screen

### L0506-0735 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\screen\animation_cancel.md`
- **Gist:** Stops playback and optionally returns to the starting frame.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender operator `screen.animation_cancel`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0736 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\screen\animation_play.md`
- **Gist:** Plays the animation forwards or in reverse, optionally synced.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same playback group as L0506-0735.
- **Check:** —

### L0506-0737 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\screen\animation_step.md`
- **Gist:** Steps through the animation by position.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same playback group as L0506-0735.
- **Check:** —

### L0506-0738 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\screen\keyframe_jump.md`
- **Gist:** Jumps to the previous or next keyframe.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same navigation as L0506-0709.
- **Check:** —

### L0506-0739 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\screen\screenshot.md`
- **Gist:** Saves a picture of the whole Blender window.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender operator `screen.screenshot`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0740 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\screen\screenshot_area.md`
- **Gist:** Saves a picture of one editor area.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same screenshot tool as L0506-0739.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\sequencer

### L0506-0741 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\sequencer\retiming_add_freeze_frame_slide.md`
- **Gist:** Adds a freeze frame to a sequencer strip and lets the editor slide it into position.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender operator `sequencer.retiming_add_freeze_frame_slide`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: freeze frames are the K-01/K-05 holds (§8.2).
- **Check:** —

### L0506-0742 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\sequencer\retiming_add_transition_slide.md`
- **Gist:** Adds a smooth speed transition between two retimed segments and lets its duration be dragged.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender operator `sequencer.retiming_add_transition_slide`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: 324 has no catch-up after holds (§8.2).
- **Check:** —

### L0506-0743 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\sequencer\retiming_freeze_frame_add.md`
- **Gist:** Adds a freeze frame of a set duration to a sequencer strip.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the hold mapping is at L0506-0741.
- **Check:** —

### L0506-0744 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\sequencer\retiming_key_add.md`
- **Gist:** Adds a retiming key at a timeline frame.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — retiming keys are mapped at L0506-0366.
- **Check:** —

### L0506-0745 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\sequencer\retiming_key_delete.md`
- **Gist:** Retiming-key delete operator whose installed description reads as deleting the selected sequencer strips.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — retiming keys are mapped at L0506-0366.
- **Check:** —

### L0506-0746 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\sequencer\retiming_segment_speed_set.md`
- **Gist:** Sets the playback speed, in percent, of one retimed segment, optionally keeping the existing retiming.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender operator `sequencer.retiming_segment_speed_set`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check; its transferable idea is already carried: the only speed segment is 12.85–13.90 (§8.2).
- **Check:** —

### L0506-0747 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\sequencer\retiming_show.md`
- **Gist:** Shows retiming keys on the selected strips.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same overlay as L0506-0563.
- **Check:** —

### L0506-0748 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\sequencer\retiming_transition_add.md`
- **Gist:** Adds a smooth transition of a set duration between two retimed segments.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the catch-up mapping is at L0506-0742.
- **Check:** —

### L0506-0749 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\sequencer\text_edit_cut.md`
- **Gist:** Cuts text from a sequencer text strip to the clipboard.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same text-cut operation as L0506-0707.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\sound

### L0506-0750 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\sound\bake_animation.md`
- **Gist:** Refreshes the cache of animated audio settings.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender operator `sound.bake_animation`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\text

### L0506-0751 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\text\cut.md`
- **Gist:** Cuts the selected text in the text editor to the clipboard.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same text-cut operation as L0506-0707.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\view3d

### L0506-0752 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\view3d\camera_background_image_add.md`
- **Gist:** Adds a background image to the active camera from a file.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — reference overlays are mapped at L0506-0341.
- **Check:** —

### L0506-0753 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\view3d\camera_background_image_remove.md`
- **Gist:** Removes a background image from the camera by index.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — reference overlays are mapped at L0506-0341.
- **Check:** —

### L0506-0754 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\view3d\camera_to_view.md`
- **Gist:** Moves the camera to match the current viewport view.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender operator `view3d.camera_to_view`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0755 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\view3d\camera_to_view_selected.md`
- **Gist:** Moves the camera so the selected objects are framed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — camera fitting is mapped at L0506-0500.
- **Check:** —

### L0506-0756 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\view3d\object_as_camera.md`
- **Gist:** Makes the active object the camera for the view or the scene.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender operator `view3d.object_as_camera`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0757 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\view3d\view_camera.md`
- **Gist:** Toggles looking through the camera in the viewport.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender operator `view3d.view_camera`; no Blender step is planned for 324 (brief rule 1.2.10), so it sets no shot, pose, effect or check.
- **Check:** —

### L0506-0758 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\view3d\view_center_camera.md`
- **Gist:** Centres and fits the camera frame in the viewport.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same viewport camera group as L0506-0757.
- **Check:** —

### L0506-0759 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\view3d\zoom_camera_1_to_1.md`
- **Gist:** Zooms the camera view so it matches the render size pixel for pixel.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same viewport camera group as L0506-0757.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\wm

### L0506-0760 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\wm\search_menu.md`
- **Gist:** Pop-up search over all menus in the current context.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same interface-search group as L0506-0641.
- **Check:** —

### L0506-0761 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\wm\search_operator.md`
- **Gist:** Pop-up search over all operators available in the current context.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same interface-search group as L0506-0641.
- **Check:** —

### L0506-0762 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\wm\search_single_menu.md`
- **Gist:** Pop-up search inside one chosen menu.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same interface-search group as L0506-0641.
- **Check:** —

## Totals

- APPLIED: 11
- CONSTRAINT: 34
- REFERENCE: 18
- SUPERSEDED: 5
- NOT-APPLICABLE: 694
- NOT-APPLICABLE by code: NA-API 108, NA-BLENDER 202, NA-DUPLICATE 370, NA-UI 8, NA-GAMEPLAY 5, NA-RECORD 1
- Entries: 762 (B05 290 + B06 472), equal to the two batch files' line counts.

## Open questions for the lead

1. **Ignition blade angle vs the S02 axis lens (L0506-0129).** `V_IGNITE` angles the blade down-forward (toward +z) while S02 looks −z at V0, so the camera-facing Beam is seen close to its own axis and shortens toward a dot just when QA-CAM-11 wants it brightest in the centre third. Default: C2 angles the blade down and to his right, at least 35° off the S02 view axis during 4.30–4.50; the locked ignite time and shot are unchanged.
2. **S04 bolt readability (L0506-0129).** Bolts fired −z away from a lens behind T4/T5 are nearly end-on. Default: C1 offsets the S04 lens on the −x half so every bolt line sits at least 10° off the view axis; C4 keeps bolt length and light as specified.
3. **Breath dolly under ReducedMotion (L0506-0165).** QA-CAM-08 keeps push-ins and removes drift, but does not say which the sub-perceptual breath dolly is. Default: drift (removed with ReducedMotion or CameraShake off).
4. **Sun below the horizon during the cut (L0506-0219).** §4.4 says no sun but not how the stage guarantees it in a part-built hall with openings. Default: the stage sets ClockTime for the cut (sun below the horizon, asserted with `GetSunDirection().Y < 0`) inside the saved/restored Lighting snapshot.
5. **Trooper rigs are a new code path (L0506-0029, -0032, -0037).** T1–T5 are built by `VaderStage324` from `StarterPlayer.StarterCharacter`, not by `CinematicActors104`, so they lack its Animator removal. Default: the stage strips Animate, Animator and every script, asserts six Motor6D edges, and swaps a failing rig for a stand-in.
6. **Camera Focus in the dark hall (L0506-0041).** The engine prioritises lighting near `Camera.Focus`; with at most 8 lights alive, a Focus left at the lens could degrade the blade light at 20+ studs. Default: Focus = the shot's aim point on Vader in every shot (C1 writes it per key).
