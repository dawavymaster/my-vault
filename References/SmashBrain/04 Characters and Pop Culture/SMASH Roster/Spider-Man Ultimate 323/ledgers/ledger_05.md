---
title: "Spider-Man Ultimate 323 — Ledger 05 (Roblox engine API)"
tags: [spider-man, ultimate, cutscene, phase-b, ledger, update-323, roblox-api, camera, animation]
date: 2026-10-22
status: phase-b-ledger
implementation: false
---

# Ledger 05 — Roblox engine API (batch B05)

Related: [00 Master brief](../00%20Master%20brief.md) · [01 Chapter plan](../01%20Chapter%20plan.md) · [02 Note ledger plan](../02%20Note%20ledger%20plan.md) · [03 Current cutscene teardown](../03%20Current%20cutscene%20teardown.md) · [batch list](../ledger_batches/batch_05.txt)

One entry per path in `ledger_batches/batch_05.txt` (290 paths: `Roblox Development Encyclopedia 2026-10-17\Official Roblox Reference` 102, `Studio Capability Expansion 2026-10-17\Roblox Symbols` 188), in batch order, grouped by folder. Ids, verdicts and fields follow the ledger plan §3; shot, beat, contact, web, module, chapter and QA ids are the master brief's. "Proposal for Cn" marks a change the brief has not made; the chapter decides in reconciliation (brief §11.5).

How this batch was read: every note was opened. Guides, tutorials and class pages were read for their substance (long pages: every section heading plus the sections a 323 module touches, read in full); symbol and enum stubs were judged on their declaration, description, access notes and deprecation/security tags. Statements about what the place does today come from the offline source dump of `Archive/SmashUniverse_AutoRecovery_20261022_2145.rbxl` (brief §0): `SpiderDirector319`, `SpiderFX319U`, `SpiderWebs316`, `SpiderStage319`, `CinematicActors104`, `UltimateClient101`, `ATrainSet163`. No media was viewed and no Studio call was made (owner account ban).

Default verdicts for this batch: `APPLIED` where a 323 module (or the unchanged code path it calls) uses the API, with the exact member and value; `CONSTRAINT` for the animation-asset pipeline the brief forbids (Animation, Animator, AnimationTrack, KeyframeSequence, Pose… — no uploaded Animation assets, the doubles have no Animator and the composer writes joint CFrames directly, brief §1.3/§9) and for engine facts the build must respect; `NOT-APPLICABLE` (`NA-API`, `NA-UI`, `NA-GAMEPLAY`, `NA-DUPLICATE`, `NA-RECORD`) for the rest. Near-identical member stubs of one type are grouped: one full entry, then `NA-DUPLICATE` entries citing it. Totals and open questions for the lead are at the end.

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Code Examples\Subjects

### L05-0001 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Code Examples\Subjects\04 Animation rigs and character presentation.md`
- **Gist:** Index of official rig, animation-event and appearance snippets, warning that R15, facial or creation-tool samples prove nothing about a classic R6 rig.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderChoreography323, CinematicActors104 (unchanged); C2, C7; QA-ANI-01, QA-CON-02
- **How:** The composer works only in the measured R6 convention of brief §9.5 (six keys Root/Neck/Right/Left/RLeg/LLeg on Motor6D edges); no R15, FACS or AnimationConstraint sample from this catalog is adapted. Double poses are cosmetic: the authoritative outcome stays the server's DamageAt 17.00, never a client-side contact test.
- **Check:** QA-ANI-01, QA-CON-02, QA-LIF-07

### L05-0002 · S00–S16
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Code Examples\Subjects\05 Camera viewports and cinematic framing.md`
- **Gist:** Index of camera snippets, warning that sample code neither coordinates camera ownership nor proves cinematic quality; define acquire, release and interruption first.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderDirector323 camera lease (brief §9.7); every shot; C1, C7; QA-LIF-03, QA-LIF-05
- **How:** This is the 323 lease: acquire saves CFrame, Focus, FieldOfView, CameraType, CameraSubject, MouseBehavior and MouseIconEnabled and writes `CameraLease323`; release is idempotent and skips the camera if another lease took over; every exit path restores. Of the listed samples only `Camera:WorldToViewportPoint` is reused (QA-CAM-05 probe); `Camera:Interpolate` (deprecated linear tween) is never used.
- **Check:** QA-LIF-02, QA-LIF-03, QA-LIF-05, QA-CAM-05

### L05-0003 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Code Examples\Subjects\11 Physics movement and spatial contact.md`
- **Gist:** Index of spatial-query, movement and physics snippets: keep cosmetic motion apart from authoritative contact and verify frames and ownership on the real rig.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderStage323 (train), SpiderChoreography323 (city/train spaces, §4.1); C3, C7; QA-ANI-13, QA-LIF-07
- **How:** Contacts in the cut are authored witnesses on anchored, CanCollide-false doubles (CinematicActors104), not physics contacts; HOLD310 and DamageAt stay server-side. Every root, web and camera key names its space. Proposal for C7: `Stage:Train(tau)` moves the ≈ 15 car parts with one `workspace:BulkMoveTo(parts, cframes, Enum.BulkMoveMode.FireCFrameChanged)` (the WorldRoot sample listed here) to protect the §9.9 0.6 ms budget.
- **Check:** QA-ANI-10, QA-ANI-13, QA-LIF-07

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\art\accessories\creating

### L05-0004 · S03, S08b, S10b, S14a
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\art\accessories\creating\test-poses.md`
- **Gist:** Blender clothing step: rotate armature bones through natural poses to confirm a layered shirt deforms well before it goes to Studio.
- **Verdict:** REFERENCE
- **Applies to:** QA-VIS-02; brief rule 1.2.10 (costume integrity); C2
- **How:** Nothing is skinned in 323 (R6 doubles keep the player's costume as rigid parts), but the pose-test habit transfers: the QA-VIS-02 stills at the most extreme poses (`SWAN` 3.30–3.60, `HANG_ONE_HAND` 13.30–14.72, `FLYING_KICK_EXT` 17.00, `TS_STRAIN` 22.90) also check accessories and the mask for clipping or a second head.
- **Check:** QA-VIS-02

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\art\characters

### L05-0005 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\art\characters\export-avatar-animations-from-maya.md`
- **Gist:** Maya export checklist for R15 avatar animations: exact joint names, muted root translation so clips play in place, baked FBX, test in the editor.
- **Verdict:** REFERENCE
- **Applies to:** SpiderChoreography323 root segments vs clip layers (§9.3); C7; QA-ANI-04, QA-ANI-05
- **How:** Nothing is exported from Maya, but the in-place rule is the composer's root-ownership rule (§7.1 "one owner at a time"): clip layers contribute joint rotations and small local Root offsets (crouch drops), while world travel comes only from the actor's root segment (keys, ballistic, pendulum, hang). A clip with baked travel would double-move the root and slide planted feet.
- **Check:** QA-ANI-04, QA-ANI-05

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\art\characters\facial-animation

### L05-0006 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\art\characters\facial-animation\animate-heads.md`
- **Gist:** Animate dynamic heads with FACS tracks, the Face Animation Editor or webcam capture, then publish the head animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Spider-Man's mask is never replaced (rule 1.2.10) and the doubles have no Animator; expression is carried by the Neck key layer (head-first reads, S02 1.85, S06 8.15).
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\avatar

### L05-0007 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\avatar\animation-packs.md`
- **Gist:** How to build and sell Marketplace locomotion packs: nine looping R15 CurveAnimation clips, uploaded and assembled in Studio for a fee.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Marketplace publishing of R15 clips; 323 uploads nothing (§1.3) and its run legs come from `LocoPack322` Run2 through the composer (S12b).
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\avatar\dynamic-heads

### L05-0008 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\avatar\dynamic-heads\facs-poses-reference.md`
- **Gist:** Catalogue of the 50 FACS base poses a dynamic head stores, the 17 required for Marketplace heads, and corrective combinations.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — facial rigs only; the masked double shows no face (rule 1.2.10), so no FaceControls are driven.
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\characters

### L05-0009 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\characters\adaptive-animation.md`
- **Gist:** Adaptive Animation lets custom rigs play R15 animations by mapping joints and a T-pose through HumanoidRigDescription and DigitsRigDescription.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — retargeting for custom/R15 rigs; the doubles are R6 clones posed directly, and other target sizes are handled by the §9.6 `strike` constraints, not by retargeting.
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\creator-programs

### L05-0010 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\creator-programs\brand-developer-directory.md`
- **Gist:** Eligibility and application for Roblox's brand partner programme and developer directory.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — a business programme page (title matched on "directory"); no engine feature or craft content.
- **Check:** —

### L05-0011 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\creator-programs\research-panel.md`
- **Gist:** Invitation-only user research panel run with a survey partner (currently paused).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — platform programme page with no engine or craft content.
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\build-it-play-it-island-of-move

### L05-0012 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\build-it-play-it-island-of-move\adding-animations.md`
- **Gist:** Tutorial wires a published victory animation to touch parts, loading it on the player's Humanoid from a shared module.
- **Verdict:** SUPERSEDED
- **Applies to:** —
- **How:** Superseded by brief §1.3 (no uploaded Animation assets) and §9.4 (clips decoded from in-place libraries): the doubles lose their Animator in `CinematicActors104.new`, and every body motion is a spec layer sampled on τ, not an event-triggered track.
- **Check:** QA-ANI-01

### L05-0013 · S02, S05, S07
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\build-it-play-it-island-of-move\adding-the-second-pose.md`
- **Gist:** Place the second key pose mid-timeline, posing torso-connected parts first and working outward, then loop playback to judge it.
- **Verdict:** REFERENCE
- **Applies to:** `SpiderData323.poses` (§7.4); C2; QA-ANI-01
- **How:** For R6 keys the outward order is Root (drop, lean, yaw) → shoulders and hips → Neck last, so the head can lead the body by the `look` constraint's `lead` frames (S02: head snaps at 1.85, shoulders follow 4 frames later). New keys are judged in motion in the harness, never as stills only.
- **Check:** QA-ANI-01, QA-VIS-01

### L05-0014 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\build-it-play-it-island-of-move\animating-parts.md`
- **Gist:** Tween tutorial: TweenService moves or rotates a part from start to goal with an easing style and direction, optionally repeating and reversing.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderChoreography323, SpiderStage323, SpiderFX323U, SpiderUltPreview323; brief §8.2 clock ownership; C7
- **How:** Nothing on the τ clock (bodies, train, camera paths, web states, FX bursts) may be a TweenService instance: tweens keep their own clock, ignore the hit-stop holds and cannot follow the harness's stepped clock. Eases are evaluated as pure functions of τ (`TweenService:GetValue(alpha, style, direction)` is fine as a maths helper).
- **Check:** QA-VFX-03, QA-LIF-03

### L05-0015 · S07, S08a, S10a, S10b
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\build-it-play-it-island-of-move\animations-and-feedback.md`
- **Gist:** Every player action needs a visible reaction; a hit that produces no response reads as a broken game.
- **Verdict:** REFERENCE
- **Applies to:** C-10…C-14, C-25; C3; QA-ANI-10, QA-VIS-01
- **How:** Supports the owner's "real hit reactions": every contact drives a target reaction from its impact frame — guard recoil plus a 0.3-stud slide at 9.40 and 9.70, `BlockBreak` + `Medium1` at 10.40, `Light2` lurch at 10.85, `Heavy1` launch at 11.25, `Heavy2` on Spider-Man at 12.95, `Light1` stagger at 16.20, `Middle` at 17.00.
- **Check:** QA-ANI-10, QA-VIS-01

### L05-0016 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\build-it-play-it-island-of-move\change-the-animation.md`
- **Gist:** Swap a template's default walk animation id for your published one; troubleshoot loops by matching first and last poses.
- **Verdict:** SUPERSEDED
- **Applies to:** —
- **How:** Superseded by brief §1.3: no AnimationId is published or set anywhere in 323; locomotion in the cut is sampled from `LocoPack322`/`BlenderClips178` by the composer. The loop-seam tip is carried by L05-0021.
- **Check:** —

### L05-0017 · S02–S16
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\build-it-play-it-island-of-move\create-the-first-pose.md`
- **Gist:** Pose the figure by rotating parts with handles, orbiting the view while posing because a pose can read from one side only.
- **Verdict:** REFERENCE
- **Applies to:** §7.4 signature poses; C2; QA-VIS-02
- **How:** Each signature pose is reviewed from its own shot camera and from one perpendicular harness view, since several are seen from two sides: `READY_LOW` side-on in S07 and from the east-rear in S09; `TS_BRACE` from the front in S13 and from high east in S14b; `THREE_POINT_LAND` from behind in S04 and front-east in S10b.
- **Check:** QA-VIS-02

### L05-0018 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\build-it-play-it-island-of-move\creating-animations.md`
- **Gist:** Open the Animation Editor on a provided figure, turn off snapping and use the editor camera keys before posing.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Animation Editor set-up; 323 key poses are spec tables interpolated by the composer (squad/slerp, §9.3), not edited in the editor.
- **Check:** —

### L05-0019 · S02, S03, S07, S10a
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\build-it-play-it-island-of-move\designing-poses.md`
- **Gist:** Break a move into key poses (rest, anticipation crouch, extreme, return), exaggerate the extreme, add poses for anticipation and retime keys for snap.
- **Verdict:** REFERENCE
- **Applies to:** `LAUNCH_COIL`, `SWAN`, heel and uppercut anticipations, spring 16.60; C2; QA-ANI-09
- **How:** The brief's spine already follows it: a coil before every launch (`LAUNCH_COIL` 2.20–2.50 before the 2.65 step-off, heel coil 9.95–10.24, uppercut crouch 10.95–11.13, two run steps before the 16.60 spring), held exaggerated extremes (`SWAN` arms ±85°, 3.30–3.60) and strike frames retimed to 4–8 (owner rule 7). Moving only the root to drop the whole body matches R6 Root translation.
- **Check:** QA-ANI-09, QA-VIS-02

### L05-0020 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\build-it-play-it-island-of-move\exporting-animations.md`
- **Gist:** Publish the finished animation to Roblox from the Animation Editor and copy its asset id for scripts.
- **Verdict:** SUPERSEDED
- **Applies to:** —
- **How:** Superseded by brief §1.3: no uploaded Animation assets and no new uploads of any kind.
- **Check:** —

### L05-0021 · S01, S05, S07, S11a, S15
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\build-it-play-it-island-of-move\looping-animations.md`
- **Gist:** Copy the first pose to the end before adding the middle pose so a looping animation repeats without a jump.
- **Verdict:** REFERENCE
- **Applies to:** looped clips `StanceA` (S01, S05), `BlockIdle` (S07), Spider316_Idle (S05), `Stunned` 40 % layer (S11a), `HurtIdle` in `SLUMP` (S15); C7; QA-ANI-01
- **How:** Proposal for C7/C8: at `new()` the composer checks each clip it will loop (first vs last frame per joint ≤ the 30°/frame limit) and logs a seam that fails; noise layers are seamless by construction (summed sines).
- **Check:** QA-ANI-01

### L05-0022 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\build-it-play-it-island-of-move\sharing-animations.md`
- **Gist:** Share animations as RBXM files of the rig's AnimSaves KeyframeSequences and import them into other rigs.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no animation file is imported for 323; clip data already lives in SpiderClips316, HitPack323 and the other packs (§9.4). See open question Q2 for an optional Edit-mode pose import.
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\lesson-plans

### L05-0023 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\lesson-plans\animate-in-roblox-lesson.md`
- **Gist:** Lesson plan: plan a motion, gather pictures or act it out, pose key poses, review from several angles, then redesign from feedback.
- **Verdict:** REFERENCE
- **Applies to:** reference receipts (rule 1.2.11, §3.3); C6, C8; QA-VIS-02
- **How:** The same loop as the owner's reference-first rule: every shot keeps a receipt (source, time, review mode, what was taken, limitation); M1–M5 and M7 are memory-level and labelled so; swing, landing, kick and hang poses come from the SM2 and Rivals frames. Review and redesign happen in the harness before any Play test.
- **Check:** QA-VIS-02

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\lesson-plans\digital-citizenship

### L05-0024 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\lesson-plans\digital-citizenship\animating-characters.md`
- **Gist:** Classroom lesson: plan, reference and pose a custom walk, swap it in by script, then improve it from peer feedback.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same lesson structure as L05-0023; the script swap is superseded as in L05-0016.
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\support

### L05-0025 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\support\education-contact-form.md`
- **Gist:** A one-line link to the education team's contact survey.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — contact page with no engine or craft content.
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\includes\studio

### L05-0026 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\includes\studio\camera-controls.md`
- **Gist:** Key and mouse table for flying the Studio editor camera (WASD, Q/E, F focus, orbit, pan, zoom).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — editor navigation; shot cameras are scripted rigs and the Edit-mode harness sets `Camera.CFrame` from the spec instead of flying the editor camera.
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\physics\constraints

### L05-0027 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\physics\constraints\animation.md`
- **Gist:** AnimationConstraint drives two attachments toward an animated transform, either snapping kinematically or following it with limited force and torque.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — the doubles' joints are disabled and their parts anchored and placed by `CinematicActors104.Pose`; the train is placed by CFrame; nothing is simulated (see L05-0032 for the R6 joint check).
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\production\promotion

### L05-0028 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\production\promotion\search-ads.md`
- **Gist:** How keyword search ads promote an experience in Roblox search results.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — advertising product page; no engine feature or craft content.
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes

### L05-0029 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\Animation.md`
- **Gist:** An Animation instance points to an uploaded animation asset through AnimationId; whether its tracks replicate depends on where the Animator was created.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderData323 and every 323 module (brief §1.3); CinematicActors104; C7, C8; QA-ANI-01
- **How:** No Animation instance or animation AnimationId exists in 323: bodies are spec layers over clips decoded from modules already in the place (§9.4). The replication note also explains the design: the doubles are local clones without an Animator, so the scene is per-participant and nothing replicates. Proposal for C8: a spec lint fails if `SpiderData323` or a 323 module creates an `Animation` or holds an `rbxassetid` outside the audio and texture tables.
- **Check:** QA-LIF-01, QA-ANI-01

### L05-0030 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\AnimationClip.md`
- **Gist:** Abstract base of animation data (KeyframeSequence, CurveAnimation) exposing Length (zero until loaded), Loop and Priority.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderChoreography323 clip cache (§9.4); readiness (§9.8); C7
- **How:** 323 clips are decoded once at `new()` from in-place modules (`SpiderMotion316.Clips`, `BlenderMotion174.Data`, `Anim323.Clip`), so their lengths are known at once; an engine AnimationClip reports `Length = 0` until downloaded and would add a second readiness wait like v319's black hold. Loop and priority become the spec's `loop` flag and layer order.
- **Check:** QA-LIF-01

### L05-0031 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\AnimationClipProvider.md`
- **Gist:** Service that downloads AnimationClips by asset id, issues temporary local preview ids and lists a user's animations; it replaces KeyframeSequenceProvider.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderChoreography323, SpiderUltPreview323; brief §1.3; C7
- **How:** Never called: `GetAnimationClipAsync` would yield on the network at scene start and there is nothing uploaded to fetch. The Edit-mode harness previews the composer's own output on a stepped clock, so `RegisterAnimationClip` and `RegisterActiveAnimationClip` temporary ids are not needed either.
- **Check:** QA-LIF-01

### L05-0032 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\AnimationConstraint.md`
- **Gist:** AnimationConstraint replaces Motor6D in upgraded R15 avatar rigs: read-only C0/C1 aliases, Animator-written Transform, optional force-based physics.
- **Verdict:** CONSTRAINT
- **Applies to:** CinematicActors104 (unchanged), SpiderChoreography323; C7, C8; QA-ANI-01
- **How:** `CinematicActors104.new` collects `JointInstance` edges and disables them; an AnimationConstraint is not a JointInstance, so a double built from an upgraded R15 rig would never pose (its limbs would ride the root as loose parts). 323 assumes R6 Motor6D doubles. Proposal for C7/C8: at `new()` assert that RootJoint, Neck, both shoulders and both hips resolve to Motor6D edges on both doubles, and warn once if not.
- **Check:** QA-ANI-01, QA-LIF-01

### L05-0033 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\AnimationController.md`
- **Gist:** A shell that creates an Animator for non-Humanoid models; its own LoadAnimation and GetPlayingAnimationTracks are deprecated.
- **Verdict:** CONSTRAINT
- **Applies to:** CinematicActors104 clone pass; SpiderStage323 (train, cocoon); C7
- **How:** No AnimationController is added to the doubles, the train or the cocoon: it would create an Animator able to write joint transforms. The doubles keep their Humanoid only for appearance (`PlatformStand = true`, `AutoRotate = false`) and are posed solely by the composer.
- **Check:** QA-ANI-01

### L05-0034 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\AnimationNodeDefinition.md`
- **Gist:** One node of an animation graph (clip, blend, mask, speed…), identified by NodeId and wired to others through named input pins.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — animation graphs run on an Animator with uploaded clip ids; the composer's layer stack (clip, keys, noise; masks; speed keys) plays that role (mapping in L05-0058).
- **Check:** —

### L05-0035 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\AnimationRigData.md`
- **Gist:** Child of an AnimationClip recording the R15 rig the clip was authored on.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — R15 authoring metadata; 323 samples R6 clip data in the §9.5 convention.
- **Check:** —

### L05-0036 · S05–S16
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\AnimationTrack.md`
- **Gist:** Playback handle for one animation: priority, weight with fade time, speed, time position, looping, markers and stop events.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderChoreography323 body layers (§9.3); C2, C3, C7; QA-ANI-01, QA-ANI-02
- **How:** No AnimationTrack plays on a double, but its model fixes the meaning of the composer's layer fields, to be stated in C7: `Play(fadeTime, weight, speed)` → `blendIn`, `weight`, `speed`; `Stop(fadeTime)` → `blendOut`; `TimePosition` → `from`; `Priority` → layer order (a later override layer wins on its masked joints). Unlike Roblox, no blend is implicit: every window, including reaction clips started "from their impact frame", is written in the spec.
- **Check:** QA-ANI-01, QA-ANI-02

### L05-0037 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\Animator.md`
- **Gist:** The Animator plays and replicates AnimationTracks; distant characters can be LOD-throttled, reusing the previous frame's pose.
- **Verdict:** CONSTRAINT
- **Applies to:** CinematicActors104 (destroys the Animator), SpiderChoreography323 (sole joint writer); C2, C7, C8; QA-ANI-01
- **How:** `CinematicActors104.new` destroys the clone's Animator with its scripts and overlays, disables every Motor6D and places parts directly each rendered frame, so no throttled evaluation (`EvaluationThrottled`, `PreferLodEnabled`) and no second writer can stutter a joint. Proposal for C8: the QA-ANI-01 probe also asserts that neither double contains an Animator, AnimationController or AnimationTrack.
- **Check:** QA-ANI-01, QA-LIF-01

### L05-0038 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\ArcHandles.md`
- **Gist:** Interactive 3D rotation arcs drawn around an adornee for tools and plugins.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — interactive editing handles; the cinematic has no interactive 3D UI.
- **Check:** —

### L05-0039 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\AudioSearchParams.md`
- **Gist:** Search filters (title, artist, album, duration, subtype) for AssetService audio searches.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — `Q.Spider323` uses only existing Sound135 ids and the owner's VO attributes; nothing is searched or invented (QA-AUD-01).
- **Check:** —

### L05-0040 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\AvatarCreationService.md`
- **Gist:** Service for in-experience avatar creation: auto-setup of custom models, generation, validation and publishing prompts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — the doubles clone the live characters and keep their costume (rule 1.2.10); no avatar is created.
- **Check:** —

### L05-0041 · S00–S16
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\Camera.md`
- **Gist:** The client's view: CFrame, CameraType, CameraSubject, vertical FieldOfView clamped 1–120, Focus for render priority, near plane, projection and ray helpers.
- **Verdict:** APPLIED
- **Applies to:** SpiderDirector323 lease and `Update` (§9.7); every shot; C1, C7; QA-CAM-01…07, QA-LIF-05
- **How:** Each frame the director writes `CameraType = Scriptable`, `CFrame` with the roll baked in (S03's 180°, S08b's 4°; never the outdated `SetRoll`, whose roll is invisible in `CFrame` and lost on a type change), `FieldOfView` = the shot's vertical lens (12° in S01 to 80° in S08b) and `Focus` = the shot's aim point, because Scriptable mode stops Focus updating and the engine prioritises lights near Focus (the doubles' range-7 key and rim PointLights). QA-CAM-05 projects subjects with `WorldToViewportPoint` against the letterboxed frame. `NearPlaneZ` can reach −0.5, so S06's 0.5-stud actor clearance sits on the clipping limit (open question Q3).
- **Check:** QA-CAM-01, QA-CAM-04, QA-CAM-05, QA-CAM-07, QA-LIF-05

### L05-0042 · S00–S16
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\ChatInputBarConfiguration.md`
- **Gist:** Settings of TextChatService's default chat input bar (enabled, colours, font, focus, channel), separate from the chat window's configuration.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderDirector323 UI hide/restore list (rule 1.2.9); C7, C8; QA-LIF-02, QA-VIS-01
- **How:** The place runs TextChatService (`Monetization310Client` hooks `OnIncomingMessage`) while 319 hides chat with `StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.Chat, false)`. C8 checks on a client that this also hides the input bar and window; if either stays visible, the director saves and clears `ChatInputBarConfiguration.Enabled` and `ChatWindowConfiguration.Enabled` and restores them on every exit path.
- **Check:** QA-VIS-01, QA-LIF-02

### L05-0043 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\ConfigSnapshot.md`
- **Gist:** A versioned, possibly per-player snapshot of experience configuration values with refresh and change signals.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — cut timings are fixed in `UltimateConfig101` and `SpiderData323`, not remote configuration.
- **Check:** —

### L05-0044 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\CurveAnimation.md`
- **Gist:** Clip type storing one curve per animated channel (position, Euler or quaternion rotation, FACS floats); it must be uploaded before playback.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderChoreography323 key evaluation (§9.3); C7; QA-ANI-01, QA-ANI-02
- **How:** Not used (it needs an upload, §1.3), but its two rotation channel kinds restate the 323 rule: rotations are quaternions (angle tables converted once, then slerp/squad), never Euler curves — Euler rows re-composed with another decomposition caused v319's 179° hip flip at 12.03.
- **Check:** QA-ANI-01, QA-ANI-02

### L05-0045 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\Keyframe.md`
- **Gist:** A Keyframe holds the Poses for one moment of an animation; its Time places them and its markers fire named events during playback.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderData323 `keys` layers (§9.3); event table (§8.1); C7
- **How:** No Keyframe instance exists at runtime; the spec's `keys = { {t, pose, ease, hold} }` plays the role, with `t` in τ-seconds on the cut clock and every named moment kept in the event table instead of keyframe names.
- **Check:** QA-ANI-01

### L05-0046 · S05, S06, S07, S10b
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\KeyframeMarker.md`
- **Gist:** A named marker on a keyframe fires an event (with an optional value) whenever playback reaches it.
- **Verdict:** CONSTRAINT
- **Applies to:** clip-layer `from` and `speed` (§9.3); events §8.1; C3, C7; QA-ANI-10, QA-ANI-11
- **How:** Clip-local moments must land on the brief's event times: for every strike clip, `from + ∫speed` between `t0` and the event equals the clip's impact time. The fight clips satisfy it (M1 from 9.30 → 9.40 = 0.10 s local; M4 from 11.13 → 11.25 = 0.12 s), but TacPack `Slash1` (impact 0.392 s local) played at 1× from 7.30 would strike at 7.69, before the slow motion and 1.4 s ahead of fistPass 9.10 (open question Q1).
- **Check:** QA-ANI-10, QA-ANI-11

### L05-0047 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\KeyframeSequence.md`
- **Gist:** Container of Keyframes with Loop and Priority; a temporary hash id allows local preview before upload, and the last keyframe sets the length.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderData323; C7
- **How:** No KeyframeSequence plays in 323 and none is uploaded. If the lead adopts open question Q2, a KeyframeSequence is read only in Edit mode (`GetKeyframes`, `GetPoses`) and converted into `SpiderData323.poses`; it never ships.
- **Check:** QA-LIF-01

### L05-0048 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\KeyframeSequenceProvider.md`
- **Gist:** Deprecated service that fetches KeyframeSequences by id, registers temporary preview ids and lists a user's animations.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderChoreography323, SpiderDirector323 readiness (§9.8); C7
- **How:** Never called: nothing is uploaded to fetch, and a yielding fetch at scene start would recreate the v319 black hold (teardown §5.6). Its replacement, AnimationClipProvider (L05-0031), is equally unused.
- **Check:** QA-LIF-01

### L05-0049 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\NumberPose.md`
- **Gist:** A NumberPose stores one FACS control value (clamped 0–1) inside a facial KeyframeSequence.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — facial animation data; the masked doubles have no face rig (rule 1.2.10).
- **Check:** —

### L05-0050 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\Pose.md`
- **Gist:** A Pose stores the CFrame the animation system writes into Motor6D.Transform for the joint above its named part, leaving C0 and C1 untouched.
- **Verdict:** CONSTRAINT
- **Applies to:** CinematicActors104.Pose (unchanged); §9.5 pose convention; C2, C7
- **How:** The doubles' Motor6Ds are disabled, so no Transform is written: `CinematicActors104` places each part as `Part0 · C0 · (C0rot⁻¹ · pose · C0rot) · C1⁻¹`, so 323 poses live in torso space while a Roblox Pose lives in joint (C0) space. Any value copied from an editor Pose must be converted with `pose = C0rot · Transform · C0rot⁻¹` before it enters `SpiderData323.poses`.
- **Check:** QA-ANI-01

### L05-0051 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\PoseBase.md`
- **Gist:** Base class of Pose and NumberPose, carrying the easing style and direction used to travel to the next pose; its weight is deprecated.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderData323 `keys` `ease` field (§9.3); C2, C3, C7
- **How:** In Roblox the ease stored on a pose governs the segment leaving it; the brief only says "`ease` per segment". Proposal for C7: state that a key's `ease` shapes the segment from that key to the next, so C2/C3 authors (and any imported pose) agree on which segment an ease belongs to.
- **Check:** QA-ANI-01

### L05-0052 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\ScreenshotCapture.md`
- **Gist:** Result object for a player-facing screenshot taken through CaptureService.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — player capture feature; evidence stills are captured in Edit mode by the harness (L05-0054).
- **Check:** —

### L05-0053 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\ScreenshotHud.md`
- **Gist:** Player screenshot overlay with camera and close buttons, experience-name banner and avatar visibility options.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — a player-facing overlay outside the cinematic layer, which hides HUD and other UI anyway (rule 1.2.9).
- **Check:** —

### L05-0054 · S00–S16
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\StudioScreenshotCapture.md`
- **Gist:** Studio-only (plugin security) capture result holding an RGBA8 or PNG buffer of a viewport screenshot, with status, errors and a resize helper.
- **Verdict:** REFERENCE
- **Applies to:** SpiderUltPreview323; C8; QA-VIS-02, QA-VIS-03
- **How:** A candidate Edit-mode route for QA-VIS-02 stills and QA-VIS-03 10 fps filmstrips: step the harness clock, capture as PNG through `StudioCaptureService:CaptureScreenshot`, save into `04 Characters and Pop Culture/SMASH Roster/Media/Spider 323/`. Each receipt names the capture route, because earlier agents reported a dark Studio viewport (teardown §0).
- **Check:** QA-VIS-02, QA-VIS-03

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\datatypes

### L05-0055 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\datatypes\CatalogSearchParams.md`
- **Gist:** Parameters for avatar catalogue searches: keyword, price range, sort, category, sales type, asset and bundle types.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — the doubles take their costume from the live character; nothing is searched or bought.
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums

### L05-0056 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\AnimationClipFromVideoStatus.md`
- **Gist:** Progress and outcome codes for turning a player-uploaded video (one person, at most 15 s) into an AnimationClip on the server.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — video capture would create new animation data and uploads (§1.3); 323 poses come from clip packs and spec keys.
- **Check:** —

### L05-0057 · S05, S11a, S14a
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\AnimationNodeBlendMode.md`
- **Gist:** How a one-shot graph node layers over its base pose: Over replaces by blend weight, Add stacks additively by weight, Subtract removes.
- **Verdict:** REFERENCE
- **Applies to:** SpiderChoreography323 `keys` layer `mode` (§9.3); C7; QA-ANI-01
- **How:** Gives the meaning C7 should write down for the spec's two modes: `override` slerps each masked joint from the layers below toward the layer's pose by `weight` (e.g. S11a's 0.4 `Stunned` upper body), `additive` multiplies in the layer's rotation delta scaled by `weight` (e.g. S05's 8° Neck tilt at 7.00, S14a's tremble). Subtract has no use in the cut.
- **Check:** QA-ANI-01

### L05-0058 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\AnimationNodeType.md`
- **Gist:** Catalogue of animation-graph node types: clip, select, priority-select, sequences, over/add/subtract, one-shot, 1D/2D blends, mask, speed and output.
- **Verdict:** REFERENCE
- **Applies to:** SpiderChoreography323 layer kinds (§9.3); C7
- **How:** The graph itself is unusable (ClipNode needs an uploaded `AnimationId`), but its parts map onto the composer: ClipNode → `clip` layer, Over/Add → `keys` modes, OneShotNode → reaction clips with `blendIn`/`blendOut`, SpeedNode → `speed` keys, MaskNode → `mask`. Proposal for C7: MaskNode's per-joint fractional weights suggest allowing `mask = {Root = .3, Neck = 1, …}`, which the `look` constraint's "up to 30 % Root yaw" already implies.
- **Check:** QA-ANI-01

### L05-0059 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\AnimationPriority.md`
- **Gist:** Concurrent tracks are evaluated per joint from the highest priority down until their weights reach 1; equal priorities blend by weight.
- **Verdict:** REFERENCE
- **Applies to:** SpiderChoreography323 layer order (§9.3); C7; QA-ANI-01
- **How:** The composer's equivalent is spec order (later layers win): a weight-1 override hides everything beneath it on its masked joints. C7 states this so the overlapping S07 layers (READY base, M1–M4 strikes, `look`, reactions) can never leave a joint half-owned by a layer that has already ended.
- **Check:** QA-ANI-01

### L05-0060 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\AnimatorRetargetingMode.md`
- **Gist:** Whether the Animator adapts animations to each character's body proportions (default, disabled, enabled).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no Animator on the doubles; other target sizes are handled by the §9.6 `strike` constraints.
- **Check:** —

### L05-0061 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\AvatarChatServiceFeature.md`
- **Gist:** Bit flags for voice and camera-driven avatar chat features at universe, place, user and moderation level.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — voice/video chat features; the cut's sound is CinemaAudio264 cues and the owner's recorded lines.
- **Check:** —

### L05-0062 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\AvatarContextMenuOption.md`
- **Gist:** Default actions of the avatar context menu (friend, chat, emote, inspect).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — a player menu outside the cinematic layer.
- **Check:** —

### L05-0063 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\AvatarSettingsAnimationClipsMode.md`
- **Gist:** Whether an experience overrides individual avatar locomotion clips or leaves them to the pack setting (both items deprecated).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — gameplay locomotion (the owner's BZ1 pack, 2026-10-21); the doubles run no Animate script.
- **Check:** —

### L05-0064 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\AvatarSettingsAnimationPacksMode.md`
- **Gist:** Which base locomotion pack avatars use: the player's own, or a forced standard R15 or R6 set.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — a gameplay avatar setting; the cut's motion comes from the composer.
- **Check:** —

### L05-0065 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\CameraMode.md`
- **Gist:** Classic third-person versus locked first-person for Player.CameraMode, and the default controls of each.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — the scene camera is Scriptable whatever the mode; the first-person hiding side effect is handled at clone time (L05-0238).
- **Check:** —

### L05-0066 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\CameraNavigationModel.md`
- **Gist:** Studio editor navigation style: classic Roblox or industry-compatible.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Studio editor setting, not a runtime camera.
- **Check:** —

### L05-0067 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\CameraPanMode.md`
- **Gist:** Mobile pan behaviour of the default camera: swipe to pan or edge bump.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — player panning; the Scriptable lease ignores player camera input.
- **Check:** —

### L05-0068 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\CameraSpeedAdjustBinding.md`
- **Gist:** Which gesture adjusts the Studio camera's fly speed instead of zooming.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Studio editor preference.
- **Check:** —

### L05-0069 · S00–S16
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\CameraType.md`
- **Gist:** Camera behaviour modes for the default scripts: Fixed, Attach, Watch, Track, Follow, Custom (default), Scriptable (no default behaviour), Orbital.
- **Verdict:** APPLIED
- **Applies to:** SpiderDirector323 lease (§9.7); C7; QA-LIF-02, QA-LIF-05
- **How:** `Enum.CameraType.Scriptable` is written every frame from `new()` until `_restore()` (as 319's `Update` does), so the PlayerModule never moves the shot camera; restore writes back the saved type (normally `Custom`) only while `CameraLease323` is still ours.
- **Check:** QA-LIF-02, QA-LIF-05

### L05-0070 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\ClientAnimatorThrottlingMode.md`
- **Gist:** Workspace-wide switch for client animation throttling: default, disabled or enabled.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — throttling acts on Animators; the doubles have none and are posed every rendered frame (L05-0037).
- **Check:** —

### L05-0071 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\ComputerCameraMovementMode.md`
- **Gist:** The desktop camera movement mode in use: classic, follow, orbital or camera toggle.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — a player camera setting, unused while the lease holds a Scriptable camera.
- **Check:** —

### L05-0072 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\ConfigSnapshotErrorState.md`
- **Gist:** Whether an experience-config snapshot loaded or failed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — remote configuration is not used (L05-0043).
- **Check:** —

### L05-0073 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\CustomCameraMode.md`
- **Gist:** Legacy player camera modes: default, classic or follow.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — legacy player camera setting, not read under the Scriptable lease.
- **Check:** —

### L05-0074 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\DevCameraOcclusionMode.md`
- **Gist:** How the default camera treats obstructions: zoom in past them, or make them locally translucent (Invisicam).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — default occlusion runs inside the camera controller update that Scriptable suspends; set clearance is authored and tested (QA-CAM-04), and `CinematicActors104` resets every double part's `LocalTransparencyModifier` to 0.
- **Check:** —

### L05-0075 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\DevComputerCameraMovementMode.md`
- **Gist:** Developer override of the desktop camera movement mode (user choice, classic, follow, orbital, toggle).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — gameplay camera configuration; the lease neither reads nor changes it.
- **Check:** —

### L05-0076 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\DevTouchCameraMovementMode.md`
- **Gist:** Developer override of the touch-device camera mode.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — gameplay camera configuration on touch devices.
- **Check:** —

### L05-0077 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\DialogPurpose.md`
- **Gist:** Icon shown on an NPC Dialog bubble: quest, help or shop.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — NPC dialog bubbles; the cut's lines are recorded VO with plain subtitles.
- **Check:** —

### L05-0078 · S10b, S11b, S16
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\EasingDirection.md`
- **Gist:** TweenInfo direction: In applies the style forward (slow start), Out in reverse (slow finish), InOut forward then reverse.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderData323 eases `in`/`out` (§9.3); S10b push-in, S11b push, S16 crane; C1, C7; QA-CAM-02
- **How:** The spec's names keep TweenService meaning: `in` accelerates into its end key — S10b's cubic push-in arrives at full speed exactly on frame 1020 (17.00), the "snap" for which QA-CAM-02 allows 9°/frame — while `out` settles to rest (S11b 18.25–19.10, the S16 crane). C7 defines them by formula (in = u³, out = 1 − (1 − u)³) so no author or importer can flip them (see L05-0083).
- **Check:** QA-CAM-02, QA-CAM-03

### L05-0079 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\FacialAnimationStreamingState.md`
- **Gist:** Bit flags telling which audio- or video-driven facial animation streaming is active for a user or place.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — face streaming; the masked doubles show no face (rule 1.2.10).
- **Check:** —

### L05-0080 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\FillDirection.md`
- **Gist:** Whether a UI grid or list layout fills horizontally or vertically.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — layout of menus; the cinematic UI is bars, a fade, a vignette and one subtitle label.
- **Check:** —

### L05-0081 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\HoverAnimateSpeed.md`
- **Gist:** Flash rate of Studio's hover highlight, from 2 s to 0.1 s per cycle.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Studio editor preference.
- **Check:** —

### L05-0082 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\PathfindingUseImprovedSearch.md`
- **Gist:** Whether PathfindingService uses its improved search algorithm.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — bot navigation; nothing in the cut paths anywhere.
- **Check:** —

### L05-0083 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\PoseEasingDirection.md`
- **Gist:** Direction of a pose's easing curve; for legacy reasons In and Out mean the opposite of TweenService and most animation tools.
- **Verdict:** CONSTRAINT
- **Applies to:** any timing transcribed from Animation Editor, KeyframeSequence or Eclipse data (open question Q2); C2, C7; QA-ANI-01
- **How:** A Roblox pose marked `In` behaves like a TweenService `Out` (it turns linear as it nears the next key). Any ease copied into `SpiderData323` from editor data swaps In↔Out (InOut unchanged) and is re-checked in motion; the spec's own `in`/`out` keep TweenService meaning (L05-0078).
- **Check:** QA-ANI-01, QA-ANI-02

### L05-0084 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\PoseEasingStyle.md`
- **Gist:** Pose interpolation styles: Linear (default), Constant snap, Elastic, Bounce, legacy Cubic with a direction bug between editor and runtime, and CubicV2.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderData323 `ease` vocabulary (§9.3); C2, C7; QA-ANI-01
- **How:** The spec's `hold` behaves like Constant (no motion, then a jump at the next key), so C7 allows it only where the next key repeats the held pose or a cut follows. Elastic and Bounce get no spec name because overshoot springs read as twitch (rule 1.2.7); imported legacy `Cubic` keys are treated as CubicV2 after the In/Out swap of L05-0083.
- **Check:** QA-ANI-01, QA-ANI-02

### L05-0085 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\RestPose.md`
- **Gist:** Where the mesh importer takes a rig's rest pose from: the first clip, zeroed rotations, or a chosen clip.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — mesh/rig import; nothing is imported for 323 (the train meshes are copies of `Monorail188Assets`).
- **Check:** —

### L05-0086 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\ScreenshotCaptureResult.md`
- **Gist:** Outcome of a player screenshot capture: success, generic error, no device support, no storage space.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — player capture feature (L05-0052).
- **Check:** —

### L05-0087 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\ScrollingDirection.md`
- **Gist:** Axes along which a ScrollingFrame may scroll.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — menu scrolling.
- **Check:** —

### L05-0088 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\SortDirection.md`
- **Gist:** Ascending or descending order for sorted DataStore and MemoryStore queries.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — data storage queries; the cut stores nothing.
- **Check:** —

### L05-0089 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\StudioCaptureScreenshotFormat.md`
- **Gist:** Pixel format of a Studio capture buffer: raw RGBA8 (default) or a PNG file.
- **Verdict:** REFERENCE
- **Applies to:** SpiderUltPreview323 evidence capture; C8; QA-VIS-02, QA-VIS-03
- **How:** If the harness captures through `StudioCaptureService` (L05-0054), it requests `PNG` so stills and filmstrip frames can be saved straight into `04 Characters and Pop Culture/SMASH Roster/Media/Spider 323/` without re-encoding RGBA8 buffers.
- **Check:** QA-VIS-02, QA-VIS-03

### L05-0090 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\SwipeDirection.md`
- **Gist:** Direction of a touch-screen swipe passed by touch swipe events.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — touch input; the cut takes no input.
- **Check:** —

### L05-0091 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\TextDirection.md`
- **Gist:** Base paragraph direction for text objects: automatic from the first strong character, or forced left-to-right or right-to-left.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — the subtitle label shows the owner's English lines and keeps the default `Auto`.
- **Check:** —

### L05-0092 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\TouchCameraMovementMode.md`
- **Gist:** Touch-device camera movement modes: default, classic, follow, orbital.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — player camera setting, unused under the lease.
- **Check:** —

### L05-0093 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\WaterDirection.md`
- **Gist:** Deprecated enum once used to set terrain water flow direction.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated terrain water; the canyon set has no water.
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\resources\beyond-the-dark

### L05-0094 · S01, S11b, S12a
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\resources\beyond-the-dark\building-architecture.md`
- **Gist:** A showcase team built its station from a small modular palette of packaged meshes, shared trim sheets and SurfaceAppearances, routing paths around a visible goal.
- **Verdict:** REFERENCE
- **Applies to:** §4.3 set dressing (`Spider323Assets` Train/Track), gate G1; SpiderStage323; C1
- **How:** The elevated line follows the same modular logic with existing art only: one straight `M188_MR_Beam` segment repeated to z −400, a pylon row every ≈ 40 studs, three cars from two car meshes, copied with `Offset` attributes. New trim sheets or SurfaceAppearance maps would be uploads (§1.3), so G1 may change only scale (1.4–1.8) and colour; the "visible goal" idea is S11b's reveal of the track's end.
- **Check:** QA-VIS-01, QA-VIS-02

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\tutorials\curriculums\animator

### L05-0095 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\tutorials\curriculums\animator\play-your-animation.md`
- **Gist:** Publish the animation to get an animation id, then replace the template's default walk animation with it.
- **Verdict:** SUPERSEDED
- **Applies to:** —
- **How:** Superseded by brief §1.3 (no uploaded Animation assets): the cut's motion is composed at runtime and gameplay locomotion stays the owner's BZ1 pack.
- **Check:** —

### L05-0096 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\tutorials\curriculums\animator\work-with-the-animation-editor.md`
- **Gist:** Curriculum chapter: open the Animation Editor, pose a swim pose from several angles, copy it to the end for looping, add a torso-first second pose.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — its posing advice is carried by L05-0013 (torso first), L05-0017 (orbit while posing) and L05-0021 (loop seam); the editor UI itself is not used.
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\tutorials\use-case-tutorials\animation

### L05-0097 · S05, S10a, S12b
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\tutorials\use-case-tutorials\animation\create-an-animation.md`
- **Gist:** Walk-cycle tutorial: four key poses per step (contact, low, passing, high), personality through exaggeration, review slowed down and from many angles, then publish.
- **Verdict:** REFERENCE
- **Applies to:** target steps 6.60 and 6.95 (C-05…C-08), stagger steps 16.20–16.55 and run steps 16.30/16.45 (C-21…C-24), S12b run; C2, C3; QA-ANI-05
- **How:** Proposal for C3: key-authored steps use the four-pose breakdown with the plant on the contact pose — the target's 0.35-s steps run contact 6.60, low ≈ 6.69, passing ≈ 6.78, high ≈ 6.86, contact 6.95 — and the body drops on the low pose while the planted sole stays put. Review in the harness at 0.25× and from a second angle; the publish step is superseded (§1.3).
- **Check:** QA-ANI-05, QA-VIS-01

### L05-0098 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\tutorials\use-case-tutorials\animation\play-character-animations.md`
- **Gist:** Replace a character's default animations through the Animate script's ids, and trigger published animations from scripted volumes.
- **Verdict:** SUPERSEDED
- **Applies to:** —
- **How:** Superseded by brief §1.3 and §9.4: the doubles have no Animate script or Animator, and no published animation id is used.
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\tutorials\use-case-tutorials\input-and-camera

### L05-0099 · S00–S16
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\tutorials\use-case-tutorials\input-and-camera\control-the-users-camera.md`
- **Gist:** Tutorial for first-person, side-scrolling and isometric cameras: build a look-at CFrame every frame and bind it to render step after the default camera.
- **Verdict:** APPLIED
- **Applies to:** UltimateClient101 render binding (unchanged), SpiderDirector323 `Update`; C1, C7; QA-CAM-01, QA-CAM-07
- **How:** The cut uses this pattern: `UltimateClient101` binds `RunService:BindToRenderStep("UltimateDirector101", Enum.RenderPriority.Camera.Value + 20, …)`, so the director's camera write lands after the PlayerModule's camera step on every rendered frame, and each shot's CFrame is built look-at style from position, aim and an explicit up-vector (needed for S03's inverted roll). Unlike the tutorial, 323 does not cache `workspace.CurrentCamera` across frames (L05-0288).
- **Check:** QA-CAM-01, QA-CAM-07

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\ui

### L05-0100 · S00, S05–S16
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\ui\animation.md`
- **Gist:** Tween GuiObject position, size, rotation, transparency, colour and stroke; chain tweens; pick easing; reveal text typewriter-style.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderDirector323 letterbox, fade (cover 28.00 → black 28.50), vignette, flash, subtitles; rule 1.2.9; C7; QA-AUD-02, QA-VIS-03
- **How:** The overlays run on real time t, so the director sets them every `Update` as functions of t (bars present from 0.00, cover from 28.00, the two-frame warm flash) instead of chained tweens, which would not follow the stepped harness used for QA-VIS-03 and could outlive an interrupted scene. Subtitles show whole lines only — no typewriter reveal — in plain white text (rule 1.2.9).
- **Check:** QA-AUD-02, QA-LIF-03, QA-VIS-03

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\workspace\camera

### L05-0101 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\workspace\camera\free-camera.md`
- **Gist:** Owner/editor freecam (Left Shift + P) detaches the camera to fly, roll and zoom for captures, with UI hiding and optional cinematic post effects.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — the shots are scripted; freecam toggled mid-scene would contest the camera lease (covered by QA-LIF-05), and its post effects must not leak into QA stills.
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Indexes

### L05-0102 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Indexes\animation.md`
- **Gist:** Link list of ten official animation guides (editor, graph editor, capture, events, curve editor, IK, usage).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — a retrieval index with no content of its own.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationClipProvider

### L05-0103 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationClipProvider\GetAnimationClipAsync - method.md`
- **Gist:** Yields to download the AnimationClip behind an animation asset id; callers should wrap it in pcall.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderChoreography323 `new()`; §1.3, §9.8; C7
- **How:** Never called: there is no uploaded clip to fetch, and a network yield in `new()` would delay the first frame like v319's readiness hold (teardown §5.6); see L05-0031.
- **Check:** QA-LIF-01

### L05-0104 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationClipProvider\GetAnimationClipById - method.md`
- **Gist:** Deprecated, plugin-security clip download by numeric id with optional caching.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated variant of L05-0103; never called.
- **Check:** —

### L05-0105 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationClipProvider\GetAnimations - method.md`
- **Gist:** Deprecated pager over the animations a given user owns.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — inventory browsing for animation plugins; no animation is listed or imported.
- **Check:** —

### L05-0106 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationClipProvider\GetAnimationsAsync - method.md`
- **Gist:** Current pager over a user's owned animations, for browsing and importing in plugins.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same purpose as L05-0105.
- **Check:** —

### L05-0107 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationClipProvider\RegisterActiveAnimationClip - method.md`
- **Gist:** Makes a temporary, Studio-only asset id from a local AnimationClip for test playback.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — previews clips on an Animator; the harness previews the composer's own output on a stepped clock (L05-0031).
- **Check:** —

### L05-0108 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationClipProvider\RegisterAnimationClip - method.md`
- **Gist:** Same as the active variant but returns a hash id usable in Animation.AnimationId for Studio tests.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same role as L05-0107.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationController

### L05-0109 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationController\AnimationPlayed - event.md`
- **Gist:** Deprecated event fired when an AnimationController starts a track.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no AnimationController exists in the cut (L05-0033).
- **Check:** —

### L05-0110 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationController\GetPlayingAnimationTracks - method.md`
- **Gist:** Deprecated list of tracks an AnimationController is playing.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no AnimationController or tracks (L05-0033).
- **Check:** —

### L05-0111 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationController\LoadAnimation - method.md`
- **Gist:** Deprecated loader that silently creates an Animator under the controller and returns a track.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — never called; the rule against adding an Animator is L05-0033 and L05-0120.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationTrack

### L05-0112 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationTrack\Animation - property.md`
- **Gist:** Read-only link from a track to the Animation it was loaded from.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no tracks exist on the doubles (L05-0036).
- **Check:** —

### L05-0113 · S05, S06, S07
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationTrack\GetTimeOfKeyframe - method.md`
- **Gist:** Returns when the first keyframe of a given name occurs in a track; errors on unknown names or before the animation has loaded.
- **Verdict:** CONSTRAINT
- **Applies to:** clip impact metadata in SpiderData323; C3, C7; QA-ANI-10
- **How:** The composer has no track to query, so clip-local moments come from tables already in the place: `Anim323`'s local `IMPACT` (Slash1 0.392 s, used to 0.9 s, "measured on Roblox's own playback") and `SpiderMotion316`'s header (M1–M4 contacts 0.10/0.11/0.16/0.12 s). C7 copies them into the spec's clip metadata (neither module is edited) and the harness asserts the mapping rule of L05-0046.
- **Check:** QA-ANI-10, QA-ANI-11

### L05-0114 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationTrack\KeyframeReached - event.md`
- **Gist:** Fires whenever playback reaches a keyframe with a non-default name; names are set in the Animation Editor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — 323 fires cues by clock crossing (CinemaAudio264 one-shots, FX bursts on τ), not by track callbacks.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Animation

### L05-0115 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Animation\AnimationContent - property.md`
- **Gist:** Content-typed storage behind AnimationId; needs Animation security and is not reachable from ordinary scripts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no animation reference exists in 323 (rule in L05-0116).
- **Check:** —

### L05-0116 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Animation\AnimationId - property.md`
- **Gist:** The asset id of the uploaded animation an Animation object references; it only plays once loaded onto a track.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderData323, all 323 modules; brief §1.3; C7, C8
- **How:** No AnimationId is ever set: there are no uploaded Animation assets (§1.3). The C8 spec lint of L05-0029 enforces it.
- **Check:** QA-LIF-01

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Animator

### L05-0117 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Animator\AnimationPlayed - event.md`
- **Gist:** Fires for every track the Animator starts playing.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — the doubles have no Animator; the QA probe checks for instances instead (L05-0037).
- **Check:** —

### L05-0118 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Animator\GetPlayingAnimationTracks - method.md`
- **Gist:** Lists the Animator's active tracks, including ones still fading out.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no Animator on the doubles (L05-0037).
- **Check:** —

### L05-0119 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Animator\GetTrackByAnimationId - method.md`
- **Gist:** Looks up an already-loaded track by animation id without creating a new one.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no tracks or animation ids (L05-0116).
- **Check:** —

### L05-0120 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Animator\LoadAnimation - method.md`
- **Gist:** Loads an Animation onto an Animator and returns a new playable track; on network-owned models it also loads on the server.
- **Verdict:** CONSTRAINT
- **Applies to:** doubles, train, cocoon; SpiderChoreography323 as sole joint writer; C7; QA-ANI-01
- **How:** Never called in any 323 module: a loaded track would be a second writer on joints the composer owns (the doubles' Animator is destroyed in `CinematicActors104.new`), and the doubles are local clones with nothing to replicate.
- **Check:** QA-ANI-01

### L05-0121 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Animator\StepAnimations - method.md`
- **Gist:** Plugin-only call that advances every playing track by a time step, used to preview animations in Studio.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — `SpiderUltPreview323` steps the composer clock (and `W.manual`/`W.clock` for webs) instead of Animator tracks.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AssetService

### L05-0122 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AssetService\ComposeDecalAsync - method.md`
- **Gist:** Composites up to eight layered PBR texture sets into an existing Decal.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no texture is composed or uploaded; effects reuse existing ids (§1.3).
- **Check:** —

### L05-0123 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AssetService\PromptImportAnimationClipFromVideoAsync - method.md`
- **Gist:** Server call that prompts a player to upload a video and converts it into an AnimationClip.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — video motion capture would mean new animation data and uploads (§1.3; see L05-0056).
- **Check:** —

### L05-0124 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AssetService\SearchAudio - method.md`
- **Gist:** Deprecated search for audio assets matching AudioSearchParams.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — audio ids come only from the Sound135 bank and the owner's VO attributes (QA-AUD-01).
- **Check:** —

### L05-0125 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AssetService\SearchAudioAsync - method.md`
- **Gist:** Current audio search returning pages of results, rate-limited and to be wrapped in pcall.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same role as L05-0124.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AvatarEditorService

### L05-0126 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AvatarEditorService\PromptSaveAvatarCompleted - event.md`
- **Gist:** Fires when a prompt to save an avatar finishes, with the result and description.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — avatar editing; the cut never changes anyone's avatar.
- **Check:** —

### L05-0127 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AvatarEditorService\SearchCatalog - method.md`
- **Gist:** Deprecated avatar catalogue search returning result pages.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — catalogue browsing (L05-0055).
- **Check:** —

### L05-0128 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AvatarEditorService\SearchCatalogAsync - method.md`
- **Gist:** Current avatar catalogue search, including timed-ownership options.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same role as L05-0127.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam

### L05-0129 · S04, S07, S09, S10a, S12b, S13–S16
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\FaceCamera - property.md`
- **Gist:** When true, a Beam's segments always turn toward the current camera, because a flat beam can vanish when seen edge-on.
- **Verdict:** APPLIED
- **Applies to:** SpiderWebs316 (unchanged) through SpiderFX323U; webs W-A, W-P, W-V, W-Y1/Y2, W-Z, W-N1, W-S1…W-S10; C4; QA-WEB-05, QA-VIS-02
- **How:** Every strand is a `Web316` Beam built with `FaceCamera = true` (TextureMode Wrap, TextureLength 1.6, LightEmission .04, LightInfluence .9), so the opaque #F2F2EE strands keep their width from every shot camera, including S13's front view and the S16 crane. A camera-facing ribbon still foreshortens to a point when seen straight along its axis, so C1/C4 keep every lens off a strand's line, above all for the eight-strand fan in S14b and S16.
- **Check:** QA-VIS-02, QA-WEB-05

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera

### L05-0130 · S00–S16
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\CameraSubject - property.md`
- **Gist:** The Humanoid or part the default camera scripts follow; it cannot be set to nil, and restoring means pointing it back at the local Humanoid.
- **Verdict:** APPLIED
- **Applies to:** SpiderDirector323 lease acquire/restore (§9.7); C7; QA-LIF-02, QA-LIF-03
- **How:** The lease saves `CameraSubject` at `new()` and restores it in `_restore()`; if the saved subject is gone (respawn) it falls back to `player.Character:FindFirstChildOfClass("Humanoid")`, as 319 does, because a nil write is silently reverted. The subject is never pointed at a double, so the default scripts have nothing to follow while the camera is Scriptable.
- **Check:** QA-LIF-02, QA-LIF-03

### L05-0131 · S00–S16
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\CameraType - property.md`
- **Gist:** The mode read by the camera scripts: at Scriptable they neither move nor update the camera; in other modes Focus follows CameraSubject.
- **Verdict:** APPLIED
- **Applies to:** SpiderDirector323 `Update` and `_restore()`; C7; QA-LIF-02, QA-LIF-05
- **How:** Restore order is fixed: CFrame, Focus and FieldOfView first, then CameraSubject, and CameraType last (as in 319), so the PlayerModule resumes from the restored view with the right subject in one step. Together with the per-frame Scriptable write of L05-0069.
- **Check:** QA-LIF-02, QA-LIF-03

### L05-0132 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\SetCameraPanMode - method.md`
- **Gist:** Deprecated setter for the mobile pan mode (swipe or edge bump) of the default camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — player panning; the Scriptable lease ignores camera input (L05-0067).
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\CaptureService

### L05-0133 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\CaptureService\CaptureScreenshot - method.md`
- **Gist:** Takes a player screenshot and hands back a temporary content id the experience can offer to save or share.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — player-facing capture; QA stills are taken in Edit mode (L05-0268).
- **Check:** —

### L05-0134 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\CaptureService\TakeScreenshotCaptureAsync - method.md`
- **Gist:** Starts a player screenshot capture with an optional UI capture mode and a ready callback.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same player capture path as L05-0133.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ControllerManager

### L05-0135 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ControllerManager\FacingDirection - property.md`
- **Gist:** Desired facing direction for a physics character controller.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — physics character controllers; the doubles are anchored and posed directly, and the real bodies are frozen and parked by HOLD310.
- **Check:** —

### L05-0136 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ControllerManager\MovingDirection - property.md`
- **Gist:** Desired move direction (magnitude 0–1) multiplied by the controller's base speed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same controller system as L05-0135.
- **Check:** —

### L05-0137 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ControllerManager\UpDirection - property.md`
- **Gist:** The character's up direction for a physics controller.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same controller system as L05-0135.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ControllerPartSensor

### L05-0138 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ControllerPartSensor\LadderSearchHeight - property.md`
- **Gist:** Top of the vertical band a controller sensor scans for climbable ladders.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — climbing in S09 is keyed (`Climb` clip, wall contacts C-20 at 14.80/14.90), not sensed by a controller.
- **Check:** —

### L05-0139 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ControllerPartSensor\LadderSearchOffset - property.md`
- **Gist:** Downward offset of the band a controller sensor scans for ladders.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same ladder sensing as L05-0138.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Dialog

### L05-0140 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Dialog\Purpose - property.md`
- **Gist:** Chooses the icon (quest, help, shop) of an NPC Dialog bubble.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the property behind L05-0077 (NPC dialog UI).
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription

### L05-0141 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Index1TposeAdjustment - property.md`
- **Gist:** CFrame that normalises the first index-finger joint into the canonical T-pose before retargeting or solving.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — finger T-pose correction for Adaptive Animation (L05-0009); R6 doubles have no finger joints and nothing is retargeted.
- **Check:** —

### L05-0142 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Index2TposeAdjustment - property.md`
- **Gist:** T-pose normalising CFrame for the second index-finger joint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L05-0141.
- **Check:** —

### L05-0143 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Index3TposeAdjustment - property.md`
- **Gist:** T-pose normalising CFrame for the third index-finger joint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L05-0141.
- **Check:** —

### L05-0144 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Middle1TposeAdjustment - property.md`
- **Gist:** T-pose normalising CFrame for the first middle-finger joint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L05-0141.
- **Check:** —

### L05-0145 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Middle2TposeAdjustment - property.md`
- **Gist:** T-pose normalising CFrame for the second middle-finger joint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L05-0141.
- **Check:** —

### L05-0146 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Middle3TposeAdjustment - property.md`
- **Gist:** T-pose normalising CFrame for the third middle-finger joint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L05-0141.
- **Check:** —

### L05-0147 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Pinky1TposeAdjustment - property.md`
- **Gist:** T-pose normalising CFrame for the first little-finger joint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L05-0141.
- **Check:** —

### L05-0148 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Pinky2TposeAdjustment - property.md`
- **Gist:** T-pose normalising CFrame for the second little-finger joint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L05-0141.
- **Check:** —

### L05-0149 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Pinky3TposeAdjustment - property.md`
- **Gist:** T-pose normalising CFrame for the third little-finger joint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L05-0141.
- **Check:** —

### L05-0150 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Ring1TposeAdjustment - property.md`
- **Gist:** T-pose normalising CFrame for the first ring-finger joint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L05-0141.
- **Check:** —

### L05-0151 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Ring2TposeAdjustment - property.md`
- **Gist:** T-pose normalising CFrame for the second ring-finger joint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L05-0141.
- **Check:** —

### L05-0152 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Ring3TposeAdjustment - property.md`
- **Gist:** T-pose normalising CFrame for the third ring-finger joint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L05-0141.
- **Check:** —

### L05-0153 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Thumb1TposeAdjustment - property.md`
- **Gist:** T-pose normalising CFrame for the first thumb joint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L05-0141.
- **Check:** —

### L05-0154 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Thumb2TposeAdjustment - property.md`
- **Gist:** T-pose normalising CFrame for the second thumb joint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L05-0141.
- **Check:** —

### L05-0155 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Thumb3TposeAdjustment - property.md`
- **Gist:** T-pose normalising CFrame for the third thumb joint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L05-0141.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DraggerService

### L05-0156 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DraggerService\AnimateHover - property.md`
- **Gist:** Whether Studio's dragger hover highlight pulses instead of staying static.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Studio editing feedback, not runtime.
- **Check:** —

### L05-0157 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DraggerService\HoverAnimateFrequency - property.md`
- **Gist:** Pulse frequency in hertz of Studio's dragger hover highlight.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same editor feature as L05-0156.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\EditableMesh

### L05-0158 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\EditableMesh\GetFacsCorrectivePose - method.md`
- **Gist:** Returns the bone ids and CFrames stored for one FACS corrective pose of an editable head mesh.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — runtime face-rig editing; the masked doubles show no face and no mesh is edited (rule 1.2.10).
- **Check:** —

### L05-0159 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\EditableMesh\GetFacsCorrectivePoses - method.md`
- **Gist:** Lists every FACS corrective pose defined on the mesh.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same FACS editing API as L05-0158.
- **Check:** —

### L05-0160 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\EditableMesh\GetFacsPose - method.md`
- **Gist:** Returns bone ids and CFrames for one FACS action unit.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same FACS editing API as L05-0158.
- **Check:** —

### L05-0161 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\EditableMesh\GetFacsPoses - method.md`
- **Gist:** Lists the FACS action units that have poses on the mesh.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same FACS editing API as L05-0158.
- **Check:** —

### L05-0162 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\EditableMesh\SetFacsBonePose - method.md`
- **Gist:** Sets one virtual bone's CFrame within a FACS action-unit pose.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same FACS editing API as L05-0158.
- **Check:** —

### L05-0163 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\EditableMesh\SetFacsCorrectivePose - method.md`
- **Gist:** Sets all bone transforms of a corrective pose that overrides two or three combined action units.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same FACS editing API as L05-0158.
- **Check:** —

### L05-0164 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\EditableMesh\SetFacsPose - method.md`
- **Gist:** Sets all bone transforms of one FACS base pose from bind pose to target.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same FACS editing API as L05-0158.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\GuiService

### L05-0165 · S10b, S14a
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\GuiService\ReducedMotionEnabled - property.md`
- **Gist:** Read-only flag that is true when the player turned on the Reduce Motion accessibility setting, asking for fewer motion effects.
- **Verdict:** APPLIED
- **Applies to:** SpiderDirector323 shake and FOV punch; S10b punch and trauma, S14a handheld drift; C1, C7; QA-CAM-08
- **How:** Proposal for C1/C7: when `GuiService.ReducedMotionEnabled` is true the director behaves as with `CameraShake = false` — no impulse shake, no S10b −12 % FOV punch, no S14a drift — while cuts, camera paths and event times stay unchanged (S03's authored roll is the shot itself, not an effect). QA-CAM-08 gains a third case: ReducedMotion → zero shake.
- **Check:** QA-CAM-08

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidDescription

### L05-0166 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidDescription\ClimbAnimation - property.md`
- **Gist:** Animation id an applied HumanoidDescription gives the Humanoid for its climbing state.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — state animations of the Animate script; the doubles are clones without Animate or Animator, no description is ever applied to them (re-applying could rebuild the costume, rule 1.2.10), and S09's wall climb uses MovePack323 `Climb` through the composer.
- **Check:** —

### L05-0167 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidDescription\FallAnimation - property.md`
- **Gist:** Animation id for the freefall state of an applied HumanoidDescription.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L05-0166; falls in the cut are ballistic root segments with keyed or clip poses.
- **Check:** —

### L05-0168 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidDescription\IdleAnimation - property.md`
- **Gist:** Animation id for standing still in an applied HumanoidDescription.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L05-0166; Spider-Man's idle is the Spider316_Idle layer (S05).
- **Check:** —

### L05-0169 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidDescription\JumpAnimation - property.md`
- **Gist:** Animation id for the jumping state of an applied HumanoidDescription.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L05-0166; leaps are keyed (`LAUNCH_COIL`, the 16.60 spring).
- **Check:** —

### L05-0170 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidDescription\MoodAnimation - property.md`
- **Gist:** Asset id of the mood animation that sets a dynamic head's resting expression.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — facial mood; the doubles are masked (rule 1.2.10).
- **Check:** —

### L05-0171 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidDescription\RunAnimation - property.md`
- **Gist:** Animation id for running at moderate speed in an applied HumanoidDescription.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L05-0166; S12b's run uses `LocoPack322` Run2 legs.
- **Check:** —

### L05-0172 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidDescription\StaticFacialAnimation - property.md`
- **Gist:** When true, a dynamic head shows a static mood pose instead of facial animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — dynamic-head setting; masked doubles.
- **Check:** —

### L05-0173 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidDescription\SwimAnimation - property.md`
- **Gist:** Animation id for swimming in an applied HumanoidDescription.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L05-0166; there is no water in the set.
- **Check:** —

### L05-0174 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidDescription\WalkAnimation - property.md`
- **Gist:** Animation id for walking at low speed in an applied HumanoidDescription.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L05-0166; the target's steps are keyed or clip steps (L05-0097).
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription

### L05-0175 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\ChestTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's chest joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Adaptive Animation T-pose correction (L05-0009); R6 doubles have only Root, Neck, shoulder and hip joints, posed directly by `CinematicActors104.Pose` (§9.5), and nothing is retargeted.
- **Check:** —

### L05-0176 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\HeadBaseTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's head base joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L05-0175.
- **Check:** —

### L05-0177 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\LeftAnkleTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's left ankle joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L05-0175.
- **Check:** —

### L05-0178 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\LeftClavicleTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's left clavicle joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L05-0175.
- **Check:** —

### L05-0179 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\LeftElbowTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's left elbow joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L05-0175.
- **Check:** —

### L05-0180 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\LeftHipTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's left hip joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L05-0175.
- **Check:** —

### L05-0181 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\LeftKneeTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's left knee joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L05-0175.
- **Check:** —

### L05-0182 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\LeftShoulderTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's left shoulder joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L05-0175.
- **Check:** —

### L05-0183 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\LeftToeBaseTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's left toe base joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L05-0175.
- **Check:** —

### L05-0184 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\LeftWristTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's left wrist joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L05-0175.
- **Check:** —

### L05-0185 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\NeckTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's neck joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L05-0175.
- **Check:** —

### L05-0186 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\RightAnkleTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's right ankle joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L05-0175.
- **Check:** —

### L05-0187 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\RightClavicleTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's right clavicle joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L05-0175.
- **Check:** —

### L05-0188 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\RightElbowTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's right elbow joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L05-0175.
- **Check:** —

### L05-0189 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\RightHipTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's right hip joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L05-0175.
- **Check:** —

### L05-0190 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\RightKneeTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's right knee joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L05-0175.
- **Check:** —

### L05-0191 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\RightShoulderTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's right shoulder joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L05-0175.
- **Check:** —

### L05-0192 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\RightToeBaseTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's right toe base joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L05-0175.
- **Check:** —

### L05-0193 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\RightWristTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's right wrist joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L05-0175.
- **Check:** —

### L05-0194 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\RootTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's root joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L05-0175.
- **Check:** —

### L05-0195 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\SpineTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's spine joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L05-0175.
- **Check:** —

### L05-0196 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\WaistTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's waist joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same template as L05-0175.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Humanoid

### L05-0197 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Humanoid\AnimationPlayed - event.md`
- **Gist:** Deprecated event fired when a track starts on a Humanoid, often used to hook keyframe events for sounds and particles.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no tracks play on the doubles; sounds and particles fire by clock crossing (L05-0114).
- **Check:** —

### L05-0198 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Humanoid\CameraOffset - property.md`
- **Gist:** Root-relative offset the default camera adds to a Humanoid subject's position.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — only the default scripts read it; under the Scriptable lease it has no effect, so the lease neither changes nor saves it.
- **Check:** —

### L05-0199 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Humanoid\GetPlayingAnimationTracks - method.md`
- **Gist:** Deprecated list of tracks currently playing on a Humanoid.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no tracks on the doubles (L05-0037).
- **Check:** —

### L05-0200 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Humanoid\LoadAnimation - method.md`
- **Gist:** Deprecated loader that plays an Animation through a Humanoid, returning a track.
- **Verdict:** CONSTRAINT
- **Applies to:** doubles' Humanoid (kept by `CinematicActors104` for appearance only); C7; QA-ANI-01
- **How:** Never called on a double: the cloned Humanoid is kept with `PlatformStand = true`, `AutoRotate = false` and no Animator, and a load through it would recreate an Animator as a second joint writer. The QA probe of L05-0037 catches any Animator that appears.
- **Check:** QA-ANI-01

### L05-0201 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Humanoid\MoveDirection - property.md`
- **Gist:** Read-only world direction in which a Humanoid is walking, or zero.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — the doubles are anchored and never walk physically; the real bodies are frozen (WalkSpeed 0) and parked by HOLD310.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\InputAction

### L05-0202 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\InputAction\Direction1DState - property.md`
- **Gist:** Studio-only, non-scriptable debug readout of a one-axis input action.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — input system; the cut takes no input once activated.
- **Check:** —

### L05-0203 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\InputAction\Direction2DState - property.md`
- **Gist:** Studio-only debug readout of a two-axis input action.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same debug readout as L05-0202.
- **Check:** —

### L05-0204 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\InputAction\Direction3DState - property.md`
- **Gist:** Studio-only debug readout of a three-axis input action.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same debug readout as L05-0202.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Instance

### L05-0205 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Instance\Archivable - property.md`
- **Gist:** Whether an instance is cloned with its ancestors and saved or published; Clone() on a non-archivable instance returns nil.
- **Verdict:** APPLIED
- **Applies to:** CinematicActors104.new (both doubles), SpiderUltPreview323; rules 1.2.1, 1.2.10, 1.2.12; C7, C8; QA-LIF-02, QA-VIS-02
- **How:** `CinematicActors104.new` sets the live character's `Archivable = true` only for the `Clone()` call and restores it; descendants still marked `Archivable = false` would silently vanish from the double, so C8 compares part and accessory counts of each double with its source (costume integrity). `SpiderUltPreview323` copies 319's habit of marking every preview-created instance `Archivable = false`, so an accidental save can never keep preview objects.
- **Check:** QA-LIF-02, QA-VIS-02

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\KeyframeSequenceProvider

### L05-0206 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\KeyframeSequenceProvider\GetAnimations - method.md`
- **Gist:** Deprecated pager over a user's owned animations.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — nothing is listed or imported (L05-0105).
- **Check:** —

### L05-0207 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\KeyframeSequenceProvider\GetAnimationsAsync - method.md`
- **Gist:** Pager over a user's owned animations for plugin import browsers.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same purpose as L05-0206.
- **Check:** —

### L05-0208 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\KeyframeSequenceProvider\GetKeyframeSequenceAsync - method.md`
- **Gist:** Yielding web call that returns the KeyframeSequence of an uploaded animation; it should be wrapped in pcall.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderChoreography323 `new()`; §1.3, §9.8; C7
- **How:** Never called: no uploaded animation exists to fetch, and a web call inside `new()` would add an uncontrolled wait before the first frame (L05-0048).
- **Check:** QA-LIF-01

### L05-0209 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\KeyframeSequenceProvider\GetKeyframeSequenceById - method.md`
- **Gist:** Deprecated, plugin-security fetch of a KeyframeSequence by numeric id with optional caching.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated variant of L05-0208; never called.
- **Check:** —

### L05-0210 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\KeyframeSequenceProvider\RegisterActiveKeyframeSequence - method.md`
- **Gist:** Turns a local KeyframeSequence into a temporary `active://` id for Studio-only test playback.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — temporary ids feed an Animator; the harness previews the composer directly (L05-0107).
- **Check:** —

### L05-0211 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\KeyframeSequenceProvider\RegisterKeyframeSequence - method.md`
- **Gist:** Same as the active variant but returns a hash id for Studio tests.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same role as L05-0210.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\KeyframeSequence

### L05-0212 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\KeyframeSequence\AddKeyframe - method.md`
- **Gist:** Parents a Keyframe into a KeyframeSequence (accepts any instance without error).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no KeyframeSequence is built; key poses live in `SpiderData323` tables (L05-0047).
- **Check:** —

### L05-0213 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\KeyframeSequence\GetKeyframes - method.md`
- **Gist:** Returns every Keyframe added to a KeyframeSequence.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — not called at runtime; it would only serve the Edit-mode pose import of open question Q2 (sorted by `Keyframe.Time`, poses converted per L05-0050).
- **Check:** —

### L05-0214 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\KeyframeSequence\RemoveKeyframe - method.md`
- **Gist:** Unparents a Keyframe from its sequence without destroying it.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same editing API as L05-0212.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Keyframe

### L05-0215 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Keyframe\AddPose - method.md`
- **Gist:** Parents a Pose into a Keyframe (accepts any instance without error).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no Keyframe is built at runtime (L05-0045).
- **Check:** —

### L05-0216 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Keyframe\GetPoses - method.md`
- **Gist:** Returns every Pose added to a Keyframe.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — runtime never reads poses from instances; only the optional Q2 import would, converting each per L05-0050.
- **Check:** —

### L05-0217 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Keyframe\RemovePose - method.md`
- **Gist:** Unparents a Pose from its Keyframe without destroying it.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same editing API as L05-0215.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting

### L05-0218 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\GetMoonDirection - method.md`
- **Gist:** Returns the direction toward the moon, even after it has set.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — golden hour has no moon to place; the sun check is L05-0219.
- **Check:** —

### L05-0219 · S01, S05–S16
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\GetSunDirection - method.md`
- **Gist:** Returns the unit direction toward the sun for the current time and latitude, even when it is below the horizon.
- **Verdict:** APPLIED
- **Applies to:** SpiderStage323 lighting (§4.5); S01 (sun behind the camera on the train's face), the warm key from the south; C4, C8; QA-VIS-01
- **How:** Proposal for C4/C8: after the stage sets `ClockTime 17.6` and `GeographicLatitude 41`, it reads `Lighting:GetSunDirection()` once and logs it; §4.5's intent (sun low and straight down the avenue toward −z) passes if the horizontal direction is within ±25° of −z and the elevation 5–20°. `ATrainSet163` already measures its sun this way to rotate its set, but here the set frame is locked (§4.1), so a failure goes to the lead (open question Q4).
- **Check:** QA-VIS-01, QA-VIS-02

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\LinearVelocity

### L05-0220 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\LinearVelocity\LineDirection - property.md`
- **Gist:** Axis along which a LinearVelocity constraint limits velocity in line mode.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — the train is placed by CFrame from the speed profile (`Stage:Train(tau)`), not driven by physics movers.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\NetworkSettings

### L05-0221 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\NetworkSettings\ShowActiveAnimationAsset - property.md`
- **Gist:** Debug label above each player character naming the animation its Humanoid is playing.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — a debug overlay for Humanoid tracks; the doubles play none and the real bodies are hidden and parked.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter

### L05-0222 · S01, S04, S08b, S10b, S13, S14a–S14c
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\EmissionDirection - property.md`
- **Gist:** Chooses the face of the parent part that particles leave from; negative speed reverses it, spread varies it, and an attachment can be rotated instead.
- **Verdict:** APPLIED
- **Applies to:** SpiderFX323U (wind, dust, sparks, brake sparks), SpiderWebs316 splat sparks; C4; QA-VFX-03, QA-VFX-04
- **How:** 319's settings carry over: wind streaks `EmissionDirection = Back` with `VelocityParallel` (speed 70–110, spread 26), dust `Top` with −2 studs/s² gravity, web-splat sparks `Top` (spread 70). Proposal for C4: the S13–S14 brake sparks (≤ 60/s) hang from an Attachment under the nose whose orientation is authored in train space (backward and down) instead of relying on a part face, so they keep their direction through the 17.60 lurch and the 24.95 settle.
- **Check:** QA-VFX-03, QA-VFX-04

### L05-0223 · S01, S03, S04, S07, S08b, S10b, S13–S14c
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\Squash - property.md`
- **Gist:** A lifetime curve that scales particles unevenly: positive values narrow and lengthen them vertically, negative values widen and flatten them.
- **Verdict:** APPLIED
- **Applies to:** SpiderFX323U spark and wind-streak emitters; C4; QA-VIS-02
- **How:** 319 sets `Squash = −2` on hit sparks and `−3` on wind strips, both `VelocityParallel` — by the documented sign that flattens rather than lengthens. Proposal for C4: confirm the sign at look-dev with one still per emitter in its own shot (S04 wind, S10b sparks at scale 1.45) and keep whichever sign stretches the streak along its travel; record the value in the build log.
- **Check:** QA-VIS-02

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Path2D

### L05-0224 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Path2D\GetPositionOnCurveArcLength - method.md`
- **Gist:** Returns the UDim2 position at an evenly spaced (arc-length) parameter along a 2D UI spline.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — a 2D UI spline; camera and body paths are 3D Catmull–Rom/Hermite in the composer (§9.3), which does its own reparameterisation if a move needs constant speed.
- **Check:** —

### L05-0225 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Path2D\GetTangentOnCurveArcLength - method.md`
- **Gist:** Returns the tangent at an arc-length parameter along a 2D UI spline.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same UI spline as L05-0224.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\PhysicsSettings

### L05-0226 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\PhysicsSettings\AreContactForcesShownForSelectedOrHoveredAssemblies - property.md`
- **Gist:** Studio physics debug option that draws contact force vectors on selected or hovered assemblies.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — the cut's "contacts" are authored witnesses measured by the harness (QA-ANI-10); anchored, non-colliding doubles make no physics contacts to draw.
- **Check:** —

### L05-0227 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\PhysicsSettings\AreContactIslandsShown - property.md`
- **Gist:** Studio debug option that colours each physics contact island.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same physics debug drawing as L05-0226.
- **Check:** —

### L05-0228 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\PhysicsSettings\AreContactPointsShown - property.md`
- **Gist:** Studio debug option that draws spheres at physics contact points.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same physics debug drawing as L05-0226.
- **Check:** —

### L05-0229 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\PhysicsSettings\DrawContactsNetForce - property.md`
- **Gist:** Studio debug option that draws the net contact force on selected assemblies.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same physics debug drawing as L05-0226.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\PlayerScripts

### L05-0230 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\PlayerScripts\ClearComputerCameraMovementModes - method.md`
- **Gist:** Empties the list of desktop camera modes offered in the in-experience settings menu.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — settings-menu registry; 323's only PlayerScripts change is the one-line `V132N.SpiderMan` routing in `UltimateClient101` (§9.1), and the lease never alters player camera options.
- **Check:** —

### L05-0231 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\PlayerScripts\ClearComputerMovementModes - method.md`
- **Gist:** Empties the list of desktop movement modes offered in the settings menu.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same settings-menu registry as L05-0230 (movement rather than camera modes).
- **Check:** —

### L05-0232 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\PlayerScripts\ClearTouchCameraMovementModes - method.md`
- **Gist:** Empties the list of touch camera modes offered in the settings menu.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same settings-menu registry as L05-0230.
- **Check:** —

### L05-0233 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\PlayerScripts\RegisterComputerCameraMovementMode - method.md`
- **Gist:** Adds a desktop camera mode to the settings menu's choices (the first call clears the defaults).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same settings-menu registry as L05-0230.
- **Check:** —

### L05-0234 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\PlayerScripts\RegisterTouchCameraMovementMode - method.md`
- **Gist:** Adds a touch camera mode to the settings menu's choices (the first call clears the defaults).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same settings-menu registry as L05-0230.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\PlayerViewService

### L05-0235 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\PlayerViewService\GetDeviceCameraCFrame - method.md`
- **Gist:** On mobile with the device camera on, returns a world CFrame looking at the player's character; otherwise identity.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — device-camera framing for avatar features, unrelated to the scripted shot camera.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Player

### L05-0236 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Player\CameraMaxZoomDistance - property.md`
- **Gist:** Furthest the player's default camera may zoom out, defaulting from StarterPlayer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — zoom limits bind only the default scripts; the Scriptable lease ignores them and never changes them, so there is nothing to restore.
- **Check:** —

### L05-0237 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Player\CameraMinZoomDistance - property.md`
- **Gist:** Closest the player's default camera may zoom in, defaulting from StarterPlayer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same zoom limits as L05-0236.
- **Check:** —

### L05-0238 · S02, S04
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Player\CameraMode - property.md`
- **Gist:** Sets the player's camera to third person (the default) or locked first person.
- **Verdict:** CONSTRAINT
- **Applies to:** CinematicActors104.new (317 first-person path); C8; QA-LIF-07, QA-VIS-02
- **How:** In first person the PlayerModule hides the local character through `LocalTransparencyModifier`; `CinematicActors104.new` (317) spots the hidden head, skips whole-body hides when cloning and resets every double part's modifier to 0, so the caster's double stays visible. Proposal for C8: QA-LIF-07 adds one activation from a fully zoomed-in camera and checks that the S02 perch shows a complete, masked Spider-Man.
- **Check:** QA-LIF-07, QA-VIS-02

### L05-0239 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Player\ClearCachedAvatarAppearance - method.md`
- **Gist:** Drops the cached avatar appearance so the next character load fetches a fresh one.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — the cut never reloads or respawns characters.
- **Check:** —

### L05-0240 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Player\ClearCharacterAppearance - method.md`
- **Gist:** Removes accessories, clothing, character meshes and body colours from a player's character.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — never called: the double must keep the selected costume, mask and eyes (rule 1.2.10).
- **Check:** —

### L05-0241 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Player\DevCameraOcclusionMode - property.md`
- **Gist:** Per-player occlusion behaviour of the default camera, set from StarterPlayer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same setting as L05-0074.
- **Check:** —

### L05-0242 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Player\DevComputerCameraMode - property.md`
- **Gist:** Server-set camera movement mode for a player on mouse and keyboard.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same setting as L05-0075.
- **Check:** —

### L05-0243 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Player\DevTouchCameraMode - property.md`
- **Gist:** Server-set camera movement mode for a player on a touch device.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same setting as L05-0076.
- **Check:** —

### L05-0244 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Player\GetCameraState - method.md`
- **Gist:** Returns the player's camera CFrame, field of view and viewport size; it needs Server Authority and replicates with the input stream.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — the owner ruled out place-wide Server Authority for the arena (2026-10-18), and activation already sends `{origin, direction}` explicitly to `Ultimate101`.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Players

### L05-0245 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Players\UseStrafingAnimations - property.md`
- **Gist:** Whether R15 characters strafe and backpedal instead of turning toward their movement.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — R15 gameplay locomotion; not part of the cinematic.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Plugin

### L05-0246 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Plugin\ImportFbxAnimation - method.md`
- **Gist:** Deprecated plugin call that imports an FBX animation onto a rig as a KeyframeSequence in Workspace.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — nothing is imported for 323; the exported-bake route is what produced v319's Euler pops (teardown §2.2).
- **Check:** —

### L05-0247 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Plugin\ImportFbxAnimationAsync - method.md`
- **Gist:** Current plugin call that imports an FBX animation onto a rig as a KeyframeSequence.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same import as L05-0246.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Pose

### L05-0248 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Pose\AddSubPose - method.md`
- **Gist:** Parents a child Pose under a Pose to build the joint hierarchy (accepts any instance).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no Pose hierarchy is built; R6 poses are flat six-key tables (L05-0050).
- **Check:** —

### L05-0249 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Pose\GetSubPoses - method.md`
- **Gist:** Returns a Pose's children — including non-Pose instances if any.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — not called at runtime; an Edit-mode importer (open question Q2) would filter the result by class.
- **Check:** —

### L05-0250 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Pose\RemoveSubPose - method.md`
- **Gist:** Unparents a child Pose (or any instance passed) without error.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same editing API as L05-0248.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService

### L05-0251 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\BindToAnimation - method.md`
- **Gist:** Binds a function at a fixed frequency (default 30 Hz) before Animators under fixed simulation, meant for synchronized physics and prediction code.
- **Verdict:** CONSTRAINT
- **Applies to:** UltimateClient101 render binding, SpiderChoreography323, SpiderFX323U; teardown §2.2 item 4; C7; QA-VFX-03, QA-ANI-01
- **How:** The composer, camera and effects are never bound here: a fixed 30 Hz callback would bring back v319's 30-fps sampling under fast motion and judder against 60/144 Hz rendering. They stay in `BindToRenderStep("UltimateDirector101", Camera + 20)`, evaluated every rendered frame as pure functions of t and τ.
- **Check:** QA-VFX-03, QA-ANI-01

### L05-0252 · S04, S12b
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\PreAnimation - event.md`
- **Gist:** Fires each frame after rendering and before animations step, for adjusting Animator tracks before joint transforms update.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderDirector323 `Update` ordering; C7, C8; QA-CAM-02, QA-VIS-04
- **How:** Bodies, train, camera and effects are written in one render-step callback before the frame is drawn; posing in PreAnimation (after rendering) would show bodies a frame later than the camera, so a follow shot at 36–90 studs/s (S04, S12b) would judder by 0.6–1.5 studs per frame. Proposal for C8: the harness asserts that a single `Update(t)` writes the camera and every actor root.
- **Check:** QA-CAM-02, QA-VIS-04

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SceneAnalysisService

### L05-0253 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SceneAnalysisService\GetAnimationMemoryAsync - method.md`
- **Gist:** Reports memory used by loaded animation clips, listing every Animator that shares each asset.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no engine clips are loaded; the composer's decoded clip cache is Lua data, measured inside the §9.9 `new()` budget.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ScreenshotHud

### L05-0254 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ScreenshotHud\CameraButtonIconContent - property.md`
- **Gist:** Image content used for the screenshot overlay's camera button.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — part of the player overlay in L05-0053.
- **Check:** —

### L05-0255 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ScreenshotHud\CloseWhenScreenshotTaken - property.md`
- **Gist:** Whether the screenshot overlay closes itself after a capture.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — part of the player overlay in L05-0053.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ScrollingFrame

### L05-0256 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ScrollingFrame\ScrollingDirection - property.md`
- **Gist:** Axes along which a ScrollingFrame scrolls (default both).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the property behind L05-0087 (menu UI).
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky

### L05-0257 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\StarCount - property.md`
- **Gist:** Number of stars drawn in a Sky's skybox.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — a night-sky setting; the stage parks the map's Sky and adds none, using the default sky at golden hour (§4.5).
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundService

### L05-0258 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundService\OpenDirectionalCurveEditor - method.md`
- **Gist:** Plugin call that opens Studio's directional curve editor for audio emitters and listeners.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Studio audio tooling; `Q.Spider323` plays non-positional one-shots and beds through CinemaAudio264.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\StarterPlayer

### L05-0259 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\StarterPlayer\AllowCustomAnimations - property.md`
- **Gist:** Hidden, website-controlled permission for players' custom avatar animations; not writable by scripts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — avatar animation permission for gameplay; the doubles play no avatar animations.
- **Check:** —

### L05-0260 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\StarterPlayer\CameraMaxZoomDistance - property.md`
- **Gist:** Default maximum zoom-out distance copied to each joining player.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the StarterPlayer default of L05-0236.
- **Check:** —

### L05-0261 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\StarterPlayer\CameraMinZoomDistance - property.md`
- **Gist:** Default minimum zoom-in distance copied to each joining player.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the StarterPlayer default of L05-0236.
- **Check:** —

### L05-0262 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\StarterPlayer\CameraMode - property.md`
- **Gist:** Default first- or third-person camera mode for every player.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the StarterPlayer default of L05-0238, whose first-person check covers it.
- **Check:** —

### L05-0263 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\StarterPlayer\DevCameraOcclusionMode - property.md`
- **Gist:** Game-wide occlusion behaviour of the default camera (Zoom by default).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same setting as L05-0074.
- **Check:** —

### L05-0264 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\StarterPlayer\DevComputerCameraMovementMode - property.md`
- **Gist:** Game-wide override of the desktop camera movement mode.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same setting as L05-0075.
- **Check:** —

### L05-0265 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\StarterPlayer\DevTouchCameraMovementMode - property.md`
- **Gist:** Game-wide override of the touch camera movement mode.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same setting as L05-0076.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Stats

### L05-0266 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Stats\ContactsCount - property.md`
- **Gist:** Count of part pairs in physical contact where at least one part is simulated.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — the set, train and doubles are anchored local parts, so they add no physics contacts; the cut's contacts are harness witnesses (L05-0226).
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\StudioCaptureService

### L05-0267 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\StudioCaptureService\CanCaptureScreenshot - method.md`
- **Gist:** Plugin-only check that returns false when a Studio screenshot cannot be taken now (wrong DataModel, no permission); true is no guarantee.
- **Verdict:** REFERENCE
- **Applies to:** SpiderUltPreview323 evidence capture; C8; QA-VIS-02, QA-VIS-03
- **How:** If the Studio capture route (L05-0054) is used, the harness calls it before a filmstrip run and, on false, switches to the MCP screen capture and names that route in the receipt, never reporting missing stills as captured.
- **Check:** QA-VIS-02, QA-VIS-03

### L05-0268 · S00–S16
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\StudioCaptureService\CaptureScreenshot - method.md`
- **Gist:** Captures the active place's view into a StudioScreenshotCapture, with region, output size, resample, format and UI-inclusion options.
- **Verdict:** REFERENCE
- **Applies to:** SpiderUltPreview323; C8; QA-VIS-02, QA-VIS-03
- **How:** For QA-VIS-02/03 the call would use `Format = PNG` and keep the default `UICaptureMode = All`, so the letterbox bars and subtitles are in the image and framing is judged inside the 80 % band as players see it; one capture per stepped harness frame at 10 fps makes the filmstrips. A region that does not fit fails instead of clipping, so sizes are taken from the live viewport.
- **Check:** QA-VIS-02, QA-VIS-03

### L05-0269 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\StudioCaptureService\RequestScreenshotPermissionAsync - method.md`
- **Gist:** Yielding plugin call that asks the user to let the plugin capture the Studio 3D view; may answer from an earlier session without prompting.
- **Verdict:** REFERENCE
- **Applies to:** Phase C capture set-up; C8; QA-VIS-02
- **How:** The permission prompt is the owner's to accept in Studio; Phase C requests it once before the first capture session (never mid-harness), and the build log records the answer and which capture route was used.
- **Check:** QA-VIS-02

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Studio

### L05-0270 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Studio\Animate Hover Over - property.md`
- **Gist:** Studio preference that makes the hover selection box flash between hover and select colours.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Studio editor preference with no runtime effect.
- **Check:** —

### L05-0271 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Studio\Camera Pan Speed - property.md`
- **Gist:** Studio preference for the editor camera's pan speed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — editor-camera preference; shot cameras and harness views are set by script, not flown.
- **Check:** —

### L05-0272 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Studio\Camera Speed Adjust Binding - property.md`
- **Gist:** Studio preference for the gesture that changes editor fly speed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — editor-camera preference like L05-0271.
- **Check:** —

### L05-0273 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Studio\Camera Zoom to Mouse Position - property.md`
- **Gist:** Studio preference to zoom the editor camera toward the cursor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — editor-camera preference like L05-0271.
- **Check:** —

### L05-0274 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Studio\CameraNavigationModel - property.md`
- **Gist:** Studio preference choosing the editor camera's navigation model.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — editor-camera preference like L05-0271 (enum in L05-0066).
- **Check:** —

### L05-0275 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Studio\CameraShiftFactor - property.md`
- **Gist:** Studio preference for the speed multiplier while Shift is held.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — editor-camera preference like L05-0271.
- **Check:** —

### L05-0276 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Studio\CameraTweenFocus - property.md`
- **Gist:** Studio preference to tween the editor camera when refocusing on a selection.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — editor-camera preference like L05-0271.
- **Check:** —

### L05-0277 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Studio\Hover Animate Speed - property.md`
- **Gist:** Studio preference for how fast the hover highlight flashes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same editor preference family as L05-0270 (enum in L05-0081).
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\TextBox

### L05-0278 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\TextBox\TextDirection - property.md`
- **Gist:** Base text direction of a TextBox (Auto by default, or forced LTR/RTL).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — text input boxes; the cinematic has no input fields.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\TextLabel

### L05-0279 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\TextLabel\TextDirection - property.md`
- **Gist:** Base text direction of a TextLabel, inferred from content by default.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the subtitle label keeps `Auto` (L05-0091).
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail

### L05-0280 · S06, S07, S09, S10a, S10b
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail\FaceCamera - property.md`
- **Gist:** When true, a Trail's segments always turn toward the current camera; changing it affects existing segments at once.
- **Verdict:** APPLIED
- **Applies to:** SpiderFX323U limb smear Trails (S06 fist blur 9.05–9.12, S07 heel 10.24–10.52 and uppercut 11.13–11.33, S09 somersault, S10a–S10b kick); C4; QA-VIS-02
- **How:** Each smear keeps 319's set-up — two attachments 0.55 and 1.0 studs down the limb, `FaceCamera = true`, lifetime 0.12 s (0.06 s for the S06 fist blur), LightEmission .2, width 1 → .2 — so the arc stays a readable ribbon from the east-side cameras whatever the limb's roll. Smears stay short limb trails, never comic smear frames (rule 1.2.4).
- **Check:** QA-VIS-02, QA-VFX-01

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\UIGridLayout

### L05-0281 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\UIGridLayout\FillDirectionMaxCells - property.md`
- **Gist:** Maximum cells per row or column before a UI grid wraps.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — menu grid layout.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\UIGridStyleLayout

### L05-0282 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\UIGridStyleLayout\FillDirection - property.md`
- **Gist:** Axis along which a grid or list layout places UI elements.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the property behind L05-0080.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\UIPageLayout

### L05-0283 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\UIPageLayout\Animated - property.md`
- **Gist:** Whether a page layout tweens between pages or switches instantly.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — paged menus.
- **Check:** —

### L05-0284 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\UIPageLayout\EasingDirection - property.md`
- **Gist:** Easing direction of animated page transitions (Out by default).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same paged-menu feature as L05-0283.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ViewportFrame

### L05-0285 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ViewportFrame\CurrentCamera - property.md`
- **Gist:** Camera used to render a ViewportFrame's 3D children; its CFrame and field of view are stored with the frame.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no ViewportFrame is used: the cut renders through `workspace.CurrentCamera` (L05-0288) and evidence comes from Studio capture (L05-0268).
- **Check:** —

### L05-0286 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ViewportFrame\LightDirection - property.md`
- **Gist:** Direction of a ViewportFrame's single light source (default (−1, −1, −1)).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same unused ViewportFrame as L05-0285.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Workspace

### L05-0287 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Workspace\ClientAnimatorThrottling - property.md`
- **Gist:** Client throttling of remote models' animations by visibility, frame rate and animation count.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same setting as L05-0070; the doubles have no Animator to throttle.
- **Check:** —

### L05-0288 · S00–S16
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Workspace\CurrentCamera - property.md`
- **Gist:** The local player's active Camera; assigning it destroys other Workspace cameras, and a destroyed or nil camera is replaced by a new one.
- **Verdict:** APPLIED
- **Applies to:** SpiderDirector323 `Update` and `_restore()`; SpiderUltPreview323; C7; QA-LIF-02, QA-LIF-03
- **How:** The director reads `workspace.CurrentCamera` afresh every `Update` (as 319 does) and never assigns a new Camera to it, so a camera replaced mid-scene still receives the lease writes and the restore. The 319 harness parents its preview objects under `workspace.CurrentCamera` (Archivable false); 323's harness may keep that, but must never swap the camera, which would destroy the old one with everything under it.
- **Check:** QA-LIF-02, QA-LIF-03

### L05-0289 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Workspace\ImprovedAnimationConstraint - property.md`
- **Gist:** Rollout switch giving AnimationConstraints separate linear and angular strength and damping.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no AnimationConstraint is simulated; the R6 joint check is L05-0032.
- **Check:** —

### L05-0290 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Workspace\PathfindingUseImprovedSearch - property.md`
- **Gist:** Rollout switch for PathfindingService's improved search algorithm.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same setting as L05-0082 (bot navigation).
- **Check:** —

## Totals (batch B05)

Entries written: **290**; paths in `ledger_batches/batch_05.txt`: **290**. Ids L05-0001…L05-0290 follow batch order one-to-one (checked by script against the batch file after the last append).

| Verdict | Count |
|---|---|
| APPLIED | 13 |
| CONSTRAINT | 32 |
| REFERENCE | 18 |
| SUPERSEDED | 5 |
| NOT-APPLICABLE | 222 |
| **Total** | **290** |

| NOT-APPLICABLE reason | Count |
|---|---|
| NA-API | 108 |
| NA-DUPLICATE | 100 |
| NA-UI | 8 |
| NA-GAMEPLAY | 5 |
| NA-RECORD | 1 |

- **APPLIED:** L05-0041, 0069, 0099, 0129, 0130, 0131, 0165 (proposal), 0205, 0219 (proposal), 0222, 0223, 0280, 0288.
- **CONSTRAINT:** L05-0001, 0002, 0003, 0014, 0029, 0030, 0031, 0032, 0033, 0036, 0037, 0042, 0044, 0045, 0046, 0047, 0048, 0050, 0051, 0078, 0083, 0084, 0100, 0103, 0113, 0116, 0120, 0200, 0208, 0238, 0251, 0252.
- **REFERENCE:** L05-0004, 0005, 0013, 0015, 0017, 0019, 0021, 0023, 0054, 0057, 0058, 0059, 0089, 0094, 0097, 0267, 0268, 0269.
- **SUPERSEDED** (all by brief §1.3, no uploaded Animation assets, and §9.4): L05-0012, 0016, 0020, 0095, 0098.

## Entries that most change the build

1. **Clip-local impact times must land on event times** (L05-0046, L05-0113): `from + ∫speed` must put each strike clip's impact on its event; TacPack `Slash1` at 1× breaks fistPass 9.10 (Q1).
2. **Ease semantics are fixed by formula** (L05-0078, L05-0083, L05-0084, L05-0051): `in` = TweenService In (S10b's push-in arrives at full speed on frame 1020); Roblox Pose In/Out are reversed; `hold` snaps like Constant and is allowed only before an identical key or a cut; a key's ease shapes the segment leaving it.
3. **One render-step writer per frame** (L05-0252, L05-0251, L05-0099): camera, bodies, train and FX are written together in `BindToRenderStep(Camera + 20)`; never in PreAnimation (one-frame body lag against the camera) or a fixed 30 Hz binding.
4. **Camera details** (L05-0041, L05-0131, L05-0288): Focus written every frame at the aim point so the doubles' lights render; roll baked into CFrame, never `SetRoll`; restore order CFrame/Focus/FOV → subject → type; `workspace.CurrentCamera` re-read each frame; near plane vs S06 clearance (Q3).
5. **No Animator anywhere, R6 Motor6D assumed** (L05-0037, L05-0032, L05-0120, L05-0200): QA probe for Animator/AnimationController/AnimationTrack instances on the doubles, and an assertion that the six joint keys resolve to Motor6D edges.
6. **Costume integrity at clone time** (L05-0205, L05-0238): non-archivable costume pieces would vanish from the double (count check); first-person activation added to QA-LIF-07; harness objects stay `Archivable = false`.
7. **Checks the brief does not have yet:** sun direction via `Lighting:GetSunDirection()` (L05-0219, Q4); TextChatService input bar actually hidden (L05-0042); `GuiService.ReducedMotionEnabled` treated like `CameraShake = false` (L05-0165); Squash sign and brake-spark attachment orientation at look-dev (L05-0222, L05-0223); no TweenService instances on τ or on the overlays (L05-0014, L05-0100); `BulkMoveTo` for the train cars (L05-0003).

## Open questions for the lead

**Q1 — Slash1 timing in S05/S06 (brief §6 S05, §7.1 "Slash1 at 1× then 0.1× then 1×").** `Anim323`'s `IMPACT` table puts Slash1's strike at 0.392 s local (used window to 0.9 s, measured on Roblox playback). Played at 1× from 7.30, the strike lands at 7.69 — before the 7.75 lunge and the 7.95 slow-in — and by fistPass 9.10 (locked) the clip is ≈ 0.90 s in, the very end of its used window. *Default answer:* keep 9.10 and 7.75; C3 retimes the clip so local 0.392 falls on 9.10. With the world-slow profile, local(9.10) ≈ 0.80·s + 0.10, so s ≈ 0.37× for 7.30–7.95, ≈ 0.037× inside the slow motion, 1× from 9.05; or C3 keys the striking arm and keeps Slash1 for the legs and torso only. C3 confirms against the clip's look and logs the choice.

**Q2 — Eclipse Animator (owner tool rule, `99 Vault Administration/Rules/INDEX.md`, 2026-10-17) versus the runtime composer (brief §1.3, §9).** The owner names Eclipse the primary animation authoring tool; the brief composes everything in Luau and the B03 guidance marks Eclipse "not used". *Default answer:* keep the composer for 323 (no uploads; the doubles have no Animator to play Eclipse output; one joint writer). If the lead wants the owner's tool in the loop, allow an Edit-mode-only import of key poses: read the KeyframeSequence (`GetKeyframes`, `GetPoses`), convert each Pose with `pose = C0rot · Transform · C0rot⁻¹` (L05-0050), swap In/Out and treat legacy Cubic as CubicV2 (L05-0083, L05-0084), write the result into `SpiderData323.poses`; nothing is uploaded or played. Record the decision in the build log.

**Q3 — S06 lens-to-actor clearance (brief §6 S06 "≥ 0.5 studs from the target's arm", QA-CAM-04 "0.5 vs actors").** `Camera.NearPlaneZ` lies between −0.1 and −0.5 depending on platform, so a part held at exactly 0.5 studs can be cut by the near plane on some devices while the fist crosses between face and lens at 9.10. *Default answer:* tighten the actor clearance to 0.6 studs in S06 and in QA-CAM-04 (a tightening, which §11.4 allows); the 3.2–3.6-stud orbit has room for it.

**Q4 — Sun direction (brief §4.5).** The brief assumes `ClockTime 17.6` and `GeographicLatitude 41` put the sun low and straight down the avenue (toward −z, behind S01's camera); nothing in the vault measured it, and the set frame cannot turn (§4.1), unlike `ATrainSet163`, which rotates its set to match the measured sun. *Default answer:* measure with `Lighting:GetSunDirection()` at stage build (L05-0219). If it misses (±25° of −z, 5–20° elevation), the intent wins over the two numbers: C4 picks the nearest golden-hour ClockTime/latitude pair that meets it and logs it; if none does, keep 17.6/41, re-aim the per-shot warm key, and report to the lead.
