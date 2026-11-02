---
title: "Battle Beast Ultimate 324 — Ledger 05-06 (Roblox engine API and Blender API/manual)"
tags: [battle-beast, ultimate, cutscene, phase-b, ledger, update-324, roblox-api, blender]
date: 2026-10-24
status: phase-b-ledger
implementation: false
---

# Ledger 05-06 — Roblox engine API (B05) and Blender API/manual (B06)

Related: [00 Master brief](../00%20Master%20brief.md) · [01 Chapter plan](../01%20Chapter%20plan.md) · [02 Note ledger plan](../02%20Note%20ledger%20plan.md) · [batch_05](../ledger_batches/batch_05.txt) · [batch_06](../ledger_batches/batch_06.txt) · precedent [323 ledger 05](../../Spider-Man%20Ultimate%20323/ledgers/ledger_05.md), [323 ledger 06](../../Spider-Man%20Ultimate%20323/ledgers/ledger_06.md)

One entry per path, 762 in all: `L0506-0001…0290` are `batch_05.txt` (290 Roblox engine pages: Official Roblox Reference 102, Roblox Symbols 188) and `L0506-0291…0762` are `batch_06.txt` (472 Blender pages: manual, Python API reference, members and operators), each in batch-file order and grouped under `##` folder headings. Fields, verdicts and reason codes follow the [ledger plan](../02%20Note%20ledger%20plan.md) §2. Shot, beat, contact, effect, module, chapter and QA ids are the master brief's. "Proposal for Cn" marks a change the brief has not made; reconciliation decides.

**How this batch was read.** For every path I read the 323 entry (`ledger_05.md` / `ledger_06.md`) and the note's title and summary. Where the feature is one the 324 modules call (Camera, CameraType/Subject, render-step binding, `Lighting:GetSunDirection`, Sky, ParticleEmitter `EmissionDirection`/`Squash`, Beam `FaceCamera`, `ReducedMotionEnabled`, `Archivable`, WorldRoot `BulkMoveTo`, the animation-asset pipeline the brief forbids), I checked the use against the brief §8–§10, C4 (§1.5, §2, §3.7–3.8, §8, §9) and C7 (§1–§6). Gists reuse the 323 wording where it is accurate; every verdict, "Applies to", "How" and "Check" is written for 324. No Studio call, no web, no media viewed: nothing here claims to have seen frames.

**What changed from 323.** The batches are the same paths, but the cut is not: no train, no webs, no city, one slow-motion window (rate 0.1, real 6.60–8.50) and two hit-stops (9.00 ×3, 9.30 ×4) on the body clock τ, a sun placed by `ClockTime`/`GeographicLatitude`, moving stone props, and a mace on the double. So `BulkMoveTo` (prop tracks), `GetSunDirection` (G1 sun sweep) and `Sky.StarCount` (BeastSky324) become APPLIED; the Trail entry becomes NOT-APPLICABLE (C4 rules out limb smears); retiming, freeze-frame and speed-segment pages become the τ map's references.

**Default verdicts.** B05: `APPLIED` where a 324 module (or the unchanged path it calls) uses the API, with the member and value; `CONSTRAINT` for the animation-asset pipeline the brief forbids and engine facts the build must respect; `REFERENCE` for authoring and review practice; `SUPERSEDED` for upload tutorials; `NOT-APPLICABLE` otherwise. B06: `NA-BLENDER` by default (Blender is interchange only, rule 1.2.10); `REFERENCE` where a Blender concept maps to a composer, FX or QA concept. Near-identical stubs: one full entry, then `NA-DUPLICATE` entries citing it.

**Counts (checked against the batch files at every 100 entries: 100, 200 … 700, 762; ids continuous, paths identical and in order).**

| Batch | Entries | APPLIED | CONSTRAINT | REFERENCE | SUPERSEDED | NOT-APPLICABLE |
|---|---|---|---|---|---|---|
| B05 | 290 | 14 | 31 | 18 | 5 | 222 |
| B06 | 472 | 0 | 0 | 44 | 0 | 428 |
| **Total** | **762** | **14** | **31** | **62** | **5** | **650** |

# Batch B05 (`ledger_batches/batch_05.txt`)

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Code Examples\Subjects

### L0506-0001 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Code Examples\Subjects\04 Animation rigs and character presentation.md`
- **Gist:** Index of official rig, animation-event and appearance snippets, warning that R15, facial or creation-tool samples prove nothing about a classic R6 rig.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastChoreography324, CinematicActors104 (unchanged); C2, C3, C7; QA-ANI-01, QA-CON-02
- **How:** Bodies pose only through the R6 six-key convention of brief §9.5 on the doubles' Motor6D edges. The one extra edge is Battle Beast's `MaceGrip135F` Motor6D, read as data by `C.MaceOf` (C7 §2.9), never posed. No R15, FACS or AnimationConstraint sample is adapted, and the outcome is the server's DamageAt 9.30, never a client contact test.
- **Check:** QA-ANI-01, QA-ANI-10, QA-CON-02

### L0506-0002 · S00–S09
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Code Examples\Subjects\05 Camera viewports and cinematic framing.md`
- **Gist:** Index of camera snippets, warning that sample code neither coordinates camera ownership nor proves cinematic quality; define acquire, release and interruption first.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastDirector324 camera lease (brief §9.7, C7 §5.3); C1, C7; QA-LIF-03, QA-LIF-05
- **How:** The lease `CameraLease324` saves Focus, FieldOfView, CameraType, CameraSubject, MouseBehavior and MouseIconEnabled, releases only while still ours and never writes a stale CFrame. Of the samples only `Camera:WorldToViewportPoint` is reused: it is the projection behind QA-CAM-05 and the S04 splash-thirds test QA-CAM-10. The deprecated `Camera:Interpolate` is never used.
- **Check:** QA-LIF-03, QA-LIF-05, QA-CAM-05, QA-CAM-10

### L0506-0003 · S03, S04, S06
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Code Examples\Subjects\11 Physics movement and spatial contact.md`
- **Gist:** Index of spatial-query, movement and physics snippets: keep cosmetic motion apart from authoritative contact and verify frames and ownership on the real rig.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324 prop tracks (C7 §4.2), BeastStage324; C1, C4, C7; QA-ANI-13, QA-FPS-03
- **How:** The WorldRoot sample is used in 324: every moving prop (≤ 12 torn rocks, the slabs, pillar shards, the crater) is placed each frame by one `workspace:BulkMoveTo(parts, cframes, Enum.BulkMoveMode.FireCFrameChanged)` on reused arrays, as a pure function of τ. Contacts stay authored witnesses on anchored doubles, and C1 bakes clearance offline because the 281 set MeshParts raycast as box hulls.
- **Check:** QA-ANI-13, QA-FPS-03, QA-LIF-02

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\art\accessories\creating

### L0506-0004 · S04, S07, S08
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\art\accessories\creating\test-poses.md`
- **Gist:** Blender clothing step: rotate armature bones through natural poses to confirm a layered shirt deforms well before it goes to Studio.
- **Verdict:** REFERENCE
- **Applies to:** QA-VIS stills; C2, C3; brief §7.4 (costume and mane kept)
- **How:** Nothing is skinned (R6 doubles keep rigid costume parts), but the pose test transfers: the QA-VIS stills at the most extreme poses (`BB_RISE_PUNCH` 8.10–8.40, `BB_FERAL_LAND` 10.70, `BB_ROAR` 13.30–14.20, `TG_DIVE`) also check the mane, the foe's fur collar and the mace for clipping or a doubled accessory.
- **Check:** QA-VIS, QA-ANI-12

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\art\characters

### L0506-0005 · B1, B3
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\art\characters\export-avatar-animations-from-maya.md`
- **Gist:** Maya export checklist for R15 avatar animations: exact joint names, muted root translation so clips play in place, baked FBX, test in the editor.
- **Verdict:** REFERENCE
- **Applies to:** BeastChoreography324 root segments vs clip layers (§9.3); C2, C7
- **How:** The in-place rule is the composer's root-ownership rule: `LocoPack322` Run2 legs drive joints through the 3.40–5.85 sprint while the travel (≈ 26 studs/s along −z) comes only from the root keys, and the vault P0 → L1 and the 6.20 launch are `ballistic` roots. A clip with baked travel would double-move the root and slide the K-03 plants.
- **Check:** QA-ANI-05, QA-ANI-06

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\art\characters\facial-animation

### L0506-0006 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\art\characters\facial-animation\animate-heads.md`
- **Gist:** Animate dynamic heads with FACS tracks, the Face Animation Editor or webcam capture, then publish the head animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — the lion head and mane are rigid costume parts on the double; expression comes from Neck keys (head snap 2.25, roar head-back 13.30), not FACS heads.
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\avatar

### L0506-0007 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\avatar\animation-packs.md`
- **Gist:** How to build and sell Marketplace locomotion packs: nine looping R15 CurveAnimation clips, uploaded and assembled in Studio for a fee.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Marketplace locomotion packs are uploaded and sold; 324 uploads nothing (rule 1.2.3) and leaves his gameplay locomotion untouched.
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\avatar\dynamic-heads

### L0506-0008 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\avatar\dynamic-heads\facs-poses-reference.md`
- **Gist:** Catalogue of the 50 FACS base poses a dynamic head stores, the 17 required for Marketplace heads, and corrective combinations.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — FACS poses need dynamic heads; both doubles carry rigid R6 heads, so the roar's open mouth is read from posture and dust, not face controls.
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\characters

### L0506-0009 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\characters\adaptive-animation.md`
- **Gist:** Adaptive Animation lets custom rigs play R15 animations by mapping joints and a T-pose through HumanoidRigDescription and DigitsRigDescription.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — R15 adaptive retargeting needs an Animator; both doubles are posed directly through Motor6D edges and have none (brief §9.5).
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\creator-programs

### L0506-0010 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\creator-programs\brand-developer-directory.md`
- **Gist:** Eligibility and application for Roblox's brand partner programme and developer directory.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — a creator-program directory page with no engine feature any 324 module calls.
- **Check:** —

### L0506-0011 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\creator-programs\research-panel.md`
- **Gist:** Invitation-only user research panel run with a survey partner (currently paused).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — a research-panel sign-up page with no engine feature any 324 module calls.
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\build-it-play-it-island-of-move

### L0506-0012 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\build-it-play-it-island-of-move\adding-animations.md`
- **Gist:** Tutorial wires a published victory animation to touch parts, loading it on the player's Humanoid from a shared module.
- **Verdict:** SUPERSEDED
- **Applies to:** brief §1.2.3, §9.4; C7 §1.1
- **How:** Superseded by brief §1.2.3 (no uploaded Animation assets) and §9.4 (clips decoded from in-place packs): the doubles lose their Animator in `CinematicActors104.new`, and every body motion is a spec layer sampled on τ, not a touch-triggered track.
- **Check:** QA-CON-05

### L0506-0013 · B1, B8
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\build-it-play-it-island-of-move\adding-the-second-pose.md`
- **Gist:** Place the second key pose mid-timeline, posing torso-connected parts first and working outward, then loop playback to judge it.
- **Verdict:** REFERENCE
- **Applies to:** C2 key poses; BeastChoreography324 look constraint
- **How:** Torso-first order for the R6 keys: Root (drop, lean) → shoulders and hips → Neck last, so the head can lead. The 2.25 head snap to the sky leads the shoulders by the look constraint's lead frames, and the 13.05 inhale lifts the chest before the head goes back for the roar. Keys are judged in motion in the harness, never as stills only.
- **Check:** QA-ANI-16, QA-VIS

### L0506-0014 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\build-it-play-it-island-of-move\animating-parts.md`
- **Gist:** Tween tutorial: TweenService moves or rotates a part from start to goal with an easing style and direction, optionally repeating and reversing.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastChoreography324, BeastFX324, BeastDirector324; C7 §1.3; QA-FPS-02
- **How:** Nothing on τ (bodies, prop tracks, bursts, the FX light) may be a TweenService tween: a tween keeps its own clock and would ignore the rate map (0.1 from 6.60 to 8.50) and the 9.00/9.30 holds. Eases are pure functions of τ; `TweenService:GetValue(alpha, style, direction)` is allowed as a maths helper only.
- **Check:** QA-FPS-02, QA-FPS-03, QA-ANI-19

### L0506-0015 · S05, K-05, K-06
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\build-it-play-it-island-of-move\animations-and-feedback.md`
- **Gist:** Every player action needs a visible reaction; a hit that produces no response reads as a broken game.
- **Verdict:** REFERENCE
- **Applies to:** C3 reactions; brief §7.1, rule 1.2.6
- **How:** Supports "real hit reactions": at K-05 (9.00) the foe's lead arm is driven back and wide, opening the guard; at K-06 (9.30) a HitPack323 Heavy (or KICKED-style key) layer launches him along −z and down at ≈ 45 studs/s. Every reaction starts at or after its contact frame, and the clash itself deals no damage.
- **Check:** QA-ANI-18, QA-ANI-10

### L0506-0016 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\build-it-play-it-island-of-move\change-the-animation.md`
- **Gist:** Swap a template's default walk animation id for your published one; troubleshoot loops by matching first and last poses.
- **Verdict:** SUPERSEDED
- **Applies to:** brief §1.2.3, §9.4
- **How:** Superseded by brief §1.2.3: no AnimationId is published or set; the sprint and rim walk are sampled from `LocoPack322` (Run2, Walk) by the composer. The loop-seam tip is carried by L0506-0021.
- **Check:** QA-CON-05

### L0506-0017 · S04, S05
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\build-it-play-it-island-of-move\create-the-first-pose.md`
- **Gist:** Pose the figure by rotating parts with handles, orbiting the view while posing because a pose can read from one side only.
- **Verdict:** REFERENCE
- **Applies to:** C2, C3 pose review; C1 S04 orbit
- **How:** A pose can read from one side only, and two of ours are seen from several: `BB_RISE_PUNCH` and `TG_DIVE` across S04's ≈ 40° orbit, then side-on from +x in S05. Review each from its shot lens at the start and end of the arc and from one perpendicular harness view.
- **Check:** QA-CAM-10, QA-VIS

### L0506-0018 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\build-it-play-it-island-of-move\creating-animations.md`
- **Gist:** Open the Animation Editor on a provided figure, turn off snapping and use the editor camera keys before posing.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Animation Editor key-posing and publishing; Eclipse Animator is the owner's authoring tool (rule 1.2.10) and the result is typed into BeastData324, never published.
- **Check:** —

### L0506-0019 · B3, B4, B8
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\build-it-play-it-island-of-move\designing-poses.md`
- **Gist:** Break a move into key poses (rest, anticipation crouch, extreme, return), exaggerate the extreme, add poses for anticipation and retime keys for snap.
- **Verdict:** REFERENCE
- **Applies to:** C2 key poses; brief §7.4, rule 1.2.6
- **How:** The spine follows it: crouch-load 5.85–6.20 before the 6.20 launch, the punching arm drawn far back in `BB_RISE_PUNCH` before the 9.00–9.30 whip, and the inhale 13.05–13.30 before the roar. Extremes are held and exaggerated; strikes are retimed to 4–8 frames.
- **Check:** QA-ANI-09, QA-ANI-01

### L0506-0020 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\build-it-play-it-island-of-move\exporting-animations.md`
- **Gist:** Publish the finished animation to Roblox from the Animation Editor and copy its asset id for scripts.
- **Verdict:** SUPERSEDED
- **Applies to:** brief §1.2.3
- **How:** Superseded by brief §1.2.3: no uploaded Animation assets and no uploads of any kind.
- **Check:** QA-CON-05

### L0506-0021 · S03, S08, S09
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\build-it-play-it-island-of-move\looping-animations.md`
- **Gist:** Copy the first pose to the end before adding the middle pose so a looping animation repeats without a jump.
- **Verdict:** REFERENCE
- **Applies to:** BeastChoreography324 clip layers; C2, C7
- **How:** Proposal for C7: at `new()` the composer checks each looped clip (Run2 through the 3.40–5.85 sprint, Walk under the rim steps) for its first-vs-last frame per joint against the 30°/frame limit and logs a failing seam. Breathing and mane-wind noise layers (14.60–18.00) are seamless by construction.
- **Check:** QA-ANI-01, QA-ANI-16

### L0506-0022 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\build-it-play-it-island-of-move\sharing-animations.md`
- **Gist:** Share animations as RBXM files of the rig's AnimSaves KeyframeSequences and import them into other rigs.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — sharing and publishing animation assets; nothing is uploaded or shared (rule 1.2.3).
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\lesson-plans

### L0506-0023 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\lesson-plans\animate-in-roblox-lesson.md`
- **Gist:** Lesson plan: plan a motion, gather pictures or act it out, pose key poses, review from several angles, then redesign from feedback.
- **Verdict:** REFERENCE
- **Applies to:** C6 receipts; rule 1.2.9; QA-VIS
- **How:** The same loop as the owner's reference-first rule: each shot keeps a receipt (source, time, review mode, what was taken). The comic splash was described in words with no file, so the S04 receipt is labelled memory-level; review and redesign happen in the harness before any Play test.
- **Check:** QA-VIS

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\lesson-plans\digital-citizenship

### L0506-0024 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\lesson-plans\digital-citizenship\animating-characters.md`
- **Gist:** Classroom lesson: plan, reference and pose a custom walk, swap it in by script, then improve it from peer feedback.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0023: same lesson structure, with no extra engine content.
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\support

### L0506-0025 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\support\education-contact-form.md`
- **Gist:** A one-line link to the education team's contact survey.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — an education contact form; no engine content.
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\includes\studio

### L0506-0026 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\includes\studio\camera-controls.md`
- **Gist:** Key and mouse table for flying the Studio editor camera (WASD, Q/E, F focus, orbit, pan, zoom).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Studio editor camera navigation; the cut's lens is written by the director every frame.
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\physics\constraints

### L0506-0027 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\physics\constraints\animation.md`
- **Gist:** AnimationConstraint drives two attachments toward an animated transform, either snapping kinematically or following it with limited force and torque.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — physics-driven AnimationConstraints; both doubles are anchored and posed by CFrame (see L0506-0032).
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\production\promotion

### L0506-0028 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\production\promotion\search-ads.md`
- **Gist:** How keyword search ads promote an experience in Roblox search results.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — advertising product page; no engine feature the cut calls.
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes

### L0506-0029 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\Animation.md`
- **Gist:** An Animation instance points to an uploaded animation asset through AnimationId; whether its tracks replicate depends on where the Animator was created.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastData324 and every 324 module; C7 §2.12, C8; QA-CON-05
- **How:** No Animation instance or animation AnimationId exists in 324: bodies are spec layers over clips decoded from in-place packs (§9.4). QA-CON-05's static check fails any 324 module that creates an Animation, Animator or AnimationTrack, or holds an `rbxassetid` outside the audio and texture allow-list.
- **Check:** QA-CON-05

### L0506-0030 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\AnimationClip.md`
- **Gist:** Abstract base of animation data (KeyframeSequence, CurveAnimation) exposing Length (zero until loaded), Loop and Priority.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastChoreography324 clip decoders (C7 §1.1); brief §9.4
- **How:** Clips are decoded once at `new()` from `LocoPack322`, `MovePack323`, `HitPack323` and `TacPack323` as data, so lengths are known at once. An engine AnimationClip reports Length 0 until downloaded and would add a readiness wait beyond the 1.00 s black-hold cap.
- **Check:** QA-LIF-01

### L0506-0031 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\AnimationClipProvider.md`
- **Gist:** Service that downloads AnimationClips by asset id, issues temporary local preview ids and lists a user's animations; it replaces KeyframeSequenceProvider.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastChoreography324, BeastUltPreview324 (QA324)
- **How:** Never called: `GetAnimationClipAsync` yields on the network and there is nothing uploaded to fetch. The Edit harness previews the composer's own output on a stepped clock, so temporary preview ids are not needed either.
- **Check:** QA-CON-05

### L0506-0032 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\AnimationConstraint.md`
- **Gist:** AnimationConstraint replaces Motor6D in upgraded R15 avatar rigs: read-only C0/C1 aliases, Animator-written Transform, optional force-based physics.
- **Verdict:** CONSTRAINT
- **Applies to:** CinematicActors104 (unchanged), BeastChoreography324 `C.Bind`; C3, C7; brief §9.6
- **How:** The foe can be any roster hero (0.8–2.65); an upgraded R15 rig would carry AnimationConstraints, which are not JointInstances, and its limbs would ride the root. Proposal for C7/C8: at `new()` assert RootJoint, Neck, both shoulders and both hips resolve to Motor6D edges on both doubles (plus `MaceGrip135F` on Battle Beast) and warn once.
- **Check:** QA-ANI-01, QA-LIF-01

### L0506-0033 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\AnimationController.md`
- **Gist:** A shell that creates an Animator for non-Humanoid models; its own LoadAnimation and GetPlayingAnimationTracks are deprecated.
- **Verdict:** CONSTRAINT
- **Applies to:** CinematicActors104 (unchanged); BeastStage324 props
- **How:** No AnimationController is added to the doubles or to any prop: it would create an Animator able to write joint transforms. The doubles keep their Humanoid only for appearance and are posed solely by the composer.
- **Check:** QA-ANI-01

### L0506-0034 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\AnimationNodeDefinition.md`
- **Gist:** One node of an animation graph (clip, blend, mask, speed…), identified by NodeId and wired to others through named input pins.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — animation-graph node definitions need an Animator and uploaded clips; the composer's layers replace the graph (L0506-0058).
- **Check:** —

### L0506-0035 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\AnimationRigData.md`
- **Gist:** Child of an AnimationClip recording the R15 rig the clip was authored on.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — rig data for the animation graph; the R6 pose table of brief §9.5 is the only rig description.
- **Check:** —

### L0506-0036 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\AnimationTrack.md`
- **Gist:** Playback handle for one animation: priority, weight with fade time, speed, time position, looping, markers and stop events.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastChoreography324 layer fields; C2, C7
- **How:** No track plays, but its model fixes the layer fields: Play(fade, weight, speed) → `blendIn`, `weight`, `speed`; TimePosition → `from`; priority → layer order. In 324 a clip's local time advances with τ, so a layer slows to 0.1 in S04 and stops in the 9.00/9.30 holds with no extra speed key.
- **Check:** QA-ANI-19, QA-FPS-02

### L0506-0037 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\Animator.md`
- **Gist:** The Animator plays and replicates AnimationTracks; distant characters can be LOD-throttled, reusing the previous frame's pose.
- **Verdict:** CONSTRAINT
- **Applies to:** CinematicActors104 (unchanged); QA324 probe
- **How:** `CinematicActors104.new` destroys the clone's Animator and places parts directly every rendered frame, so no LOD-throttled evaluation or second writer can stutter a joint. Proposal for C8: the QA-ANI-01 probe asserts neither double contains an Animator, AnimationController or AnimationTrack.
- **Check:** QA-ANI-01, QA-CON-05

### L0506-0038 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\ArcHandles.md`
- **Gist:** Interactive 3D rotation arcs drawn around an adornee for tools and plugins.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Studio drag handles for arcs; no editor tooling ships with the cut.
- **Check:** —

### L0506-0039 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\AudioSearchParams.md`
- **Gist:** Search filters (title, artist, album, duration, subtype) for AssetService audio searches.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — audio catalogue search; C5 uses only ids already in the bank or VO attributes (QA-AUD-01).
- **Check:** —

### L0506-0040 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\AvatarCreationService.md`
- **Gist:** Service for in-experience avatar creation: auto-setup of custom models, generation, validation and publishing prompts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — avatar-creation prompts; the doubles clone existing characters only.
- **Check:** —

### L0506-0041 · S00–S09
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\Camera.md`
- **Gist:** The client's view: CFrame, CameraType, CameraSubject, vertical FieldOfView clamped 1–120, Focus for render priority, near plane, projection and ray helpers.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324 `_update`, BeastChoreography324 `C.Camera`; C1; QA-CAM-02, QA-CAM-03
- **How:** Every frame the director writes `CameraType = Scriptable`, `CFrame` (roll baked in), `FieldOfView` (vertical: S01 50 → 42, S03 40 → 70 on the pull-back, S05 52 with −5 % and −10 % punches) and `Focus = CFrame.new(focus)`, because Scriptable stops Focus updating and the engine prioritises lights near Focus (the two actor PointLights).
- **Check:** QA-CAM-02, QA-CAM-03, QA-CAM-05, QA-CAM-07

### L0506-0042 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\ChatInputBarConfiguration.md`
- **Gist:** Settings of TextChatService's default chat input bar (enabled, colours, font, focus, channel), separate from the chat window's configuration.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastDirector324 UI hide/restore; rule 1.2.8
- **How:** HUD hidden includes chat: the 323 path hides it with `StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.Chat, false)`. C8 checks on a client that the TextChatService input bar and window also vanish; if not, the director saves and clears their `Enabled` and restores them on every exit path.
- **Check:** QA-LIF-02, QA-LIF-03

### L0506-0043 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\ConfigSnapshot.md`
- **Gist:** A versioned, possibly per-player snapshot of experience configuration values with refresh and change signals.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — configuration snapshots for experiences; nothing in the cut reads remote config.
- **Check:** —

### L0506-0044 · B1, B5
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\CurveAnimation.md`
- **Gist:** Clip type storing one curve per animated channel (position, Euler or quaternion rotation, FACS floats); it must be uploaded before playback.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastChoreography324; C2, C7
- **How:** Not used (it needs an upload), but it restates the rule: rotations are quaternions (slerp or squad), never Euler curves. It matters most in the vault's flung arms (0.30–1.43) and the haymaker whip 9.00–9.30, where large shoulder swings would flip under a re-composed Euler order.
- **Check:** QA-ANI-01, QA-ANI-02

### L0506-0045 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\Keyframe.md`
- **Gist:** A Keyframe holds the Poses for one moment of an animation; its Time places them and its markers fire named events during playback.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastData324; brief §9.3.5; C7 §6.4
- **How:** No Keyframe instance exists; the spec's `keys = { {τ, pose, ease, hold} }` plays the role, with body times written in τ and camera, audio and flash times in real t. Named moments live in the event table (§8.3) and are converted with `C.Tau`.
- **Check:** QA-CON-02, QA-FPS-03

### L0506-0046 · K-05, K-06
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\KeyframeMarker.md`
- **Gist:** A named marker on a keyframe fires an event (with an optional value) whenever playback reaches it.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastChoreography324 clip metadata; C3, C7
- **How:** Clip-local moments must land on their events: a reaction clip started at K-06 enters at its impact frame on τ 7.3375, and for any strike clip `from + ∫speed dτ` equals its impact time. With the slow map the integral runs in τ, not real t.
- **Check:** QA-ANI-10, QA-ANI-18

### L0506-0047 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\KeyframeSequence.md`
- **Gist:** Container of Keyframes with Loop and Priority; a temporary hash id allows local preview before upload, and the last keyframe sets the length.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastData324.poses; rule 1.2.10
- **How:** No KeyframeSequence plays or ships. If Eclipse Animator output arrives as one, it is read in Edit mode (`GetKeyframes`, `GetPoses`), converted into `BeastData324.poses` and discarded.
- **Check:** QA-CON-05

### L0506-0048 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\KeyframeSequenceProvider.md`
- **Gist:** Deprecated service that fetches KeyframeSequences by id, registers temporary preview ids and lists a user's animations.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastChoreography324
- **How:** Never called: nothing is uploaded to fetch, and a yielding fetch at scene start would stretch the black hold past 1.00 s. Its replacement (L0506-0031) is equally unused.
- **Check:** QA-LIF-01

### L0506-0049 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\NumberPose.md`
- **Gist:** A NumberPose stores one FACS control value (clamped 0–1) inside a facial KeyframeSequence.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — numeric FACS pose channels; the doubles have no face controls.
- **Check:** —

### L0506-0050 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\Pose.md`
- **Gist:** A Pose stores the CFrame the animation system writes into Motor6D.Transform for the joint above its named part, leaving C0 and C1 untouched.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastChoreography324, CinematicActors104; brief §9.5
- **How:** The doubles' Motor6Ds are disabled; parts are placed as `Part0 · C0 · (C0rot⁻¹ · pose · C0rot) · C1⁻¹`, so poses live in torso space. Any editor value is converted with `pose = C0rot · Transform · C0rot⁻¹`. `MaceGrip135F` is absent from the pose table, so the mace rides its static grip until the release at τ 1.80.
- **Check:** QA-ANI-01, QA-ANI-03

### L0506-0051 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\PoseBase.md`
- **Gist:** Base class of Pose and NumberPose, carrying the easing style and direction used to travel to the next pose; its weight is deprecated.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastChoreography324 key eases; C2, C7
- **How:** Proposal for C7: state that a key's `ease` shapes the segment leaving that key (the Roblox pose convention), so C2/C3 authors and Eclipse imports agree on which segment an ease belongs to.
- **Check:** QA-ANI-16

### L0506-0052 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\ScreenshotCapture.md`
- **Gist:** Result object for a player-facing screenshot taken through CaptureService.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — player-facing screenshot capture; QA stills use Studio or the owner's Play recording (C8 §7).
- **Check:** —

### L0506-0053 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\ScreenshotHud.md`
- **Gist:** Player screenshot overlay with camera and close buttons, experience-name banner and avatar visibility options.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — the default screenshot HUD; the HUD is hidden during the cut (rule 1.2.8).
- **Check:** —

### L0506-0054 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\StudioScreenshotCapture.md`
- **Gist:** Studio-only (plugin security) capture result holding an RGBA8 or PNG buffer of a viewport screenshot, with status, errors and a resize helper.
- **Verdict:** REFERENCE
- **Applies to:** BeastUltPreview324 (QA324); C8 §7; QA-VIS
- **How:** A candidate Edit-mode route for QA-VIS stills and 10 fps filmstrips: step the harness clock, capture as PNG, save into `04 Characters and Pop Culture/SMASH Roster/Media/Battle Beast 324/`. Studio is staged, so this is Phase C only, and every receipt names its capture route.
- **Check:** QA-VIS

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\datatypes

### L0506-0055 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\datatypes\CatalogSearchParams.md`
- **Gist:** Parameters for avatar catalogue searches: keyword, price range, sort, category, sales type, asset and bundle types.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — catalogue search parameters; no avatar items are fetched.
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums

### L0506-0056 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\AnimationClipFromVideoStatus.md`
- **Gist:** Progress and outcome codes for turning a player-uploaded video (one person, at most 15 s) into an AnimationClip on the server.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — status of video-to-animation import; no uploads and no capture.
- **Check:** —

### L0506-0057 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\AnimationNodeBlendMode.md`
- **Gist:** How a one-shot graph node layers over its base pose: Over replaces by blend weight, Add stacks additively by weight, Subtract removes.
- **Verdict:** REFERENCE
- **Applies to:** BeastChoreography324 layer modes; C2, C7
- **How:** Gives the meanings C7 writes down: `override` slerps masked joints toward the layer pose by weight; `additive` multiplies in the rotation delta (breathing on the rim, the mane-wind neck sway, the foe's weak head lift at 15.50). Subtract has no use.
- **Check:** QA-ANI-16

### L0506-0058 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\AnimationNodeType.md`
- **Gist:** Catalogue of animation-graph node types: clip, select, priority-select, sequences, over/add/subtract, one-shot, 1D/2D blends, mask, speed and output.
- **Verdict:** REFERENCE
- **Applies to:** BeastChoreography324; C7
- **How:** The graph needs uploaded clips, but its parts map onto the composer: ClipNode → `clip` layer, Over/Add → modes, OneShot → reaction clips, SpeedNode → τ, MaskNode → `mask`. Proposal for C7: allow fractional masks (`{Root = .3, Neck = 1}`), as the look constraint's partial Root yaw implies.
- **Check:** —

### L0506-0059 · S05
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\AnimationPriority.md`
- **Gist:** Concurrent tracks are evaluated per joint from the highest priority down until their weights reach 1; equal priorities blend by weight.
- **Verdict:** REFERENCE
- **Applies to:** BeastChoreography324 layer order; C2, C3
- **How:** Spec order is priority (later layers win). C7 states this so the overlapping B5 layers (rise-punch base, haymaker strike, look, the foe's reaction) never leave a joint half-owned by a layer that has already ended.
- **Check:** QA-ANI-01, QA-ANI-16

### L0506-0060 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\AnimatorRetargetingMode.md`
- **Gist:** Whether the Animator adapts animations to each character's body proportions (default, disabled, enabled).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — retargeting for Animators; neither double has one.
- **Check:** —

### L0506-0061 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\AvatarChatServiceFeature.md`
- **Gist:** Bit flags for voice and camera-driven avatar chat features at universe, place, user and moderation level.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — avatar-chat features; chat is hidden during the cut.
- **Check:** —

### L0506-0062 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\AvatarContextMenuOption.md`
- **Gist:** Default actions of the avatar context menu (friend, chat, emote, inspect).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — avatar context menu; the HUD and menus are hidden.
- **Check:** —

### L0506-0063 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\AvatarSettingsAnimationClipsMode.md`
- **Gist:** Whether an experience overrides individual avatar locomotion clips or leaves them to the pack setting (both items deprecated).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — avatar animation-clip settings for gameplay; not touched.
- **Check:** —

### L0506-0064 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\AvatarSettingsAnimationPacksMode.md`
- **Gist:** Which base locomotion pack avatars use: the player's own, or a forced standard R15 or R6 set.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — avatar animation-pack settings for gameplay; not touched.
- **Check:** —

### L0506-0065 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\CameraMode.md`
- **Gist:** Classic third-person versus locked first-person for Player.CameraMode, and the default controls of each.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — player camera mode enum; see L0506-0238 for the first-person case.
- **Check:** —

### L0506-0066 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\CameraNavigationModel.md`
- **Gist:** Studio editor navigation style: classic Roblox or industry-compatible.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Studio navigation model.
- **Check:** —

### L0506-0067 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\CameraPanMode.md`
- **Gist:** Mobile pan behaviour of the default camera: swipe to pan or edge bump.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Studio pan mode.
- **Check:** —

### L0506-0068 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\CameraSpeedAdjustBinding.md`
- **Gist:** Which gesture adjusts the Studio camera's fly speed instead of zooming.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Studio camera speed binding.
- **Check:** —

### L0506-0069 · S00–S09
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\CameraType.md`
- **Gist:** Camera behaviour modes for the default scripts: Fixed, Attach, Watch, Track, Follow, Custom (default), Scriptable (no default behaviour), Orbital.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324 `_update`, `_restore`; C7 §5.3
- **How:** `Enum.CameraType.Scriptable` is written every frame from `new()` until the restore at 17.80, so the PlayerModule never moves the shot camera; the restore writes back the saved type (normally Custom) only while `CameraLease324` is still ours.
- **Check:** QA-LIF-03, QA-LIF-05

### L0506-0070 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\ClientAnimatorThrottlingMode.md`
- **Gist:** Workspace-wide switch for client animation throttling: default, disabled or enabled.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Animator throttling; the doubles have no Animator.
- **Check:** —

### L0506-0071 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\ComputerCameraMovementMode.md`
- **Gist:** The desktop camera movement mode in use: classic, follow, orbital or camera toggle.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — default-camera movement mode; the lens is Scriptable.
- **Check:** —

### L0506-0072 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\ConfigSnapshotErrorState.md`
- **Gist:** Whether an experience-config snapshot loaded or failed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — config snapshot error state.
- **Check:** —

### L0506-0073 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\CustomCameraMode.md`
- **Gist:** Legacy player camera modes: default, classic or follow.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — default-camera custom mode; the lens is Scriptable.
- **Check:** —

### L0506-0074 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\DevCameraOcclusionMode.md`
- **Gist:** How the default camera treats obstructions: zoom in past them, or make them locally translucent (Invisicam).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — default-camera occlusion; the Scriptable lens ignores it and clearance is baked (QA-CAM-04).
- **Check:** —

### L0506-0075 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\DevComputerCameraMovementMode.md`
- **Gist:** Developer override of the desktop camera movement mode (user choice, classic, follow, orbital, toggle).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — developer camera mode for the default scripts.
- **Check:** —

### L0506-0076 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\DevTouchCameraMovementMode.md`
- **Gist:** Developer override of the touch-device camera mode.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — touch camera mode for the default scripts.
- **Check:** —

### L0506-0077 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\DialogPurpose.md`
- **Gist:** Icon shown on an NPC Dialog bubble: quest, help or shop.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — NPC dialog purpose icons; no dialog UI.
- **Check:** —

### L0506-0078 · S03, S05
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\EasingDirection.md`
- **Gist:** TweenInfo direction: In applies the style forward (slow start), Out in reverse (slow finish), InOut forward then reverse.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastChoreography324 eases; C1, C7
- **How:** The spec's `in`/`out` keep TweenService meaning: S03's pull-back settles `out`; the K-06 FOV punch arrives on 9.30 at full speed. Proposal for C7: define them by formula (in = u³, out = 1 − (1 − u)³). The rate ramps use smootherstep (§8.2), not a tween.
- **Check:** QA-CAM-02, QA-FPS-02

### L0506-0079 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\FacialAnimationStreamingState.md`
- **Gist:** Bit flags telling which audio- or video-driven facial animation streaming is active for a user or place.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — facial streaming; no face capture.
- **Check:** —

### L0506-0080 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\FillDirection.md`
- **Gist:** Whether a UI grid or list layout fills horizontally or vertically.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — UI layout fill direction.
- **Check:** —

### L0506-0081 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\HoverAnimateSpeed.md`
- **Gist:** Flash rate of Studio's hover highlight, from 2 s to 0.1 s per cycle.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Studio hover animation speed.
- **Check:** —

### L0506-0082 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\PathfindingUseImprovedSearch.md`
- **Gist:** Whether PathfindingService uses its improved search algorithm.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — pathfinding search option; the doubles follow authored roots.
- **Check:** —

### L0506-0083 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\PoseEasingDirection.md`
- **Gist:** Direction of a pose's easing curve; for legacy reasons In and Out mean the opposite of TweenService and most animation tools.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastData324 import rule; C7
- **How:** A Roblox pose marked In behaves like a TweenService Out. Any ease copied into `BeastData324` from editor or Eclipse data swaps In↔Out (InOut unchanged) and is re-checked in motion; the spec's own names keep TweenService meaning (L0506-0078).
- **Check:** QA-ANI-16

### L0506-0084 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\PoseEasingStyle.md`
- **Gist:** Pose interpolation styles: Linear (default), Constant snap, Elastic, Bounce, legacy Cubic with a direction bug between editor and runtime, and CubicV2.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastChoreography324; rule 1.2.6
- **How:** The spec's `hold` behaves like Constant and is allowed only where the next key repeats the pose or a cut follows. Elastic and Bounce have no spec name: overshoot springs read as twitches (rule 1.2.6). The 9.00/9.30 hit-stops are τ freezes, not pose holds.
- **Check:** QA-ANI-16, QA-ANI-19

### L0506-0085 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\RestPose.md`
- **Gist:** Where the mesh importer takes a rig's rest pose from: the first clip, zeroed rotations, or a chosen clip.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — rest pose for R15 rigs; the R6 rest is tested per L0506-0386.
- **Check:** —

### L0506-0086 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\ScreenshotCaptureResult.md`
- **Gist:** Outcome of a player screenshot capture: success, generic error, no device support, no storage space.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — player screenshot result.
- **Check:** —

### L0506-0087 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\ScrollingDirection.md`
- **Gist:** Axes along which a ScrollingFrame may scroll.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — scrolling frame direction.
- **Check:** —

### L0506-0088 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\SortDirection.md`
- **Gist:** Ascending or descending order for sorted DataStore and MemoryStore queries.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — sorting enum.
- **Check:** —

### L0506-0089 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\StudioCaptureScreenshotFormat.md`
- **Gist:** Pixel format of a Studio capture buffer: raw RGBA8 (default) or a PNG file.
- **Verdict:** REFERENCE
- **Applies to:** BeastUltPreview324 (QA324)
- **How:** If the harness captures through StudioCaptureService (L0506-0054), it requests PNG so stills and filmstrip frames save straight into `04 Characters and Pop Culture/SMASH Roster/Media/Battle Beast 324/` without re-encoding.
- **Check:** QA-VIS

### L0506-0090 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\SwipeDirection.md`
- **Gist:** Direction of a touch-screen swipe passed by touch swipe events.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — swipe input.
- **Check:** —

### L0506-0091 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\TextDirection.md`
- **Gist:** Base paragraph direction for text objects: automatic from the first strong character, or forced left-to-right or right-to-left.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — text layout direction.
- **Check:** —

### L0506-0092 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\TouchCameraMovementMode.md`
- **Gist:** Touch-device camera movement modes: default, classic, follow, orbital.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — touch camera mode.
- **Check:** —

### L0506-0093 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\WaterDirection.md`
- **Gist:** Deprecated enum once used to set terrain water flow direction.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — terrain water; the arena is sand with no water.
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\resources\beyond-the-dark

### L0506-0094 · S01, S03, S06, S09
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\resources\beyond-the-dark\building-architecture.md`
- **Gist:** A showcase team built its station from a small modular palette of packaged meshes, shared trim sheets and SurfaceAppearances, routing paths around a visible goal.
- **Verdict:** REFERENCE
- **Applies to:** BeastStage324; Beast324Assets (C7 §7); C4 §5
- **How:** Our set is the same modular idea with existing art: 107 `Ruins` MeshParts placed by their `Offset` attributes with the in-place Sand, Stone and Rock textures. The merged `Columns_01…04` meshes cannot crack singly, so FX-PILLAR is a separate prop swap. New trim sheets would be uploads.
- **Check:** QA-VFX-01, QA-LIF-06

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\tutorials\curriculums\animator

### L0506-0095 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\tutorials\curriculums\animator\play-your-animation.md`
- **Gist:** Publish the animation to get an animation id, then replace the template's default walk animation with it.
- **Verdict:** SUPERSEDED
- **Applies to:** brief §1.2.3
- **How:** Superseded by brief §1.2.3: the cut's motion is composed at runtime from data; Battle Beast's gameplay locomotion stays as it is.
- **Check:** QA-CON-05

### L0506-0096 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\tutorials\curriculums\animator\work-with-the-animation-editor.md`
- **Gist:** Curriculum chapter: open the Animation Editor, pose a swim pose from several angles, copy it to the end for looping, add a torso-first second pose.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0013: its posing advice is carried by L0506-0013 (torso first), L0506-0017 (orbit while posing) and L0506-0021 (loop seams).
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\tutorials\use-case-tutorials\animation

### L0506-0097 · B8, K-09…K-11
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\tutorials\use-case-tutorials\animation\create-an-animation.md`
- **Gist:** Walk-cycle tutorial: four key poses per step (contact, low, passing, high), personality through exaggeration, review slowed down and from many angles, then publish.
- **Verdict:** REFERENCE
- **Applies to:** C2 rim walk; QA-ANI-05
- **How:** Proposal for C2: the three rim steps (11.95, 12.45, 12.95; 0.50 s apart) use the four-pose breakdown with the plant on contact (contact, low ≈ +0.13, passing ≈ +0.25, high ≈ +0.38), the body dropping on the low pose while the planted sole stays put. Review at 0.25× and from a second angle.
- **Check:** QA-ANI-05, QA-ANI-07

### L0506-0098 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\tutorials\use-case-tutorials\animation\play-character-animations.md`
- **Gist:** Replace a character's default animations through the Animate script's ids, and trigger published animations from scripted volumes.
- **Verdict:** SUPERSEDED
- **Applies to:** brief §1.2.3, §9.4
- **How:** Superseded: the doubles have no Animate script or Animator, and no published animation id is used.
- **Check:** QA-CON-05

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\tutorials\use-case-tutorials\input-and-camera

### L0506-0099 · S00–S09
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\tutorials\use-case-tutorials\input-and-camera\control-the-users-camera.md`
- **Gist:** Tutorial for first-person, side-scrolling and isometric cameras: build a look-at CFrame every frame and bind it to render step after the default camera.
- **Verdict:** APPLIED
- **Applies to:** UltimateClient101 (render bind, unchanged), BeastDirector324; C7 §1.2
- **How:** The cut uses this pattern: `UltimateClient101` binds `RunService:BindToRenderStep("UltimateDirector101", Enum.RenderPriority.Camera.Value + 20, …)`, so the director's write lands after the PlayerModule every frame. Each CFrame is built look-at style with an explicit up vector, and `workspace.CurrentCamera` is re-read every frame.
- **Check:** QA-CAM-02, QA-FPS-01

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\ui

### L0506-0100 · S00–S09
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\ui\animation.md`
- **Gist:** Tween GuiObject position, size, rotation, transparency, colour and stroke; chain tweens; pick easing; reveal text typewriter-style.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastDirector324 `_present`; C1, C5, C7 §5.6
- **How:** Overlays run on real t and are set every update as functions of t: letterbox from 0.00, the two latched flashes at 9.00 and 9.30, cover 17.50 → black 17.80, fade up to 18.00. No chained tweens, which would ignore the stepped harness and outlive an interrupt. Subtitles show whole lines, plain white.
- **Check:** QA-VFX-02, QA-AUD-02, QA-LIF-03

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\workspace\camera

### L0506-0101 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\workspace\camera\free-camera.md`
- **Gist:** Owner/editor freecam (Left Shift + P) detaches the camera to fly, roll and zoom for captures, with UI hiding and optional cinematic post effects.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — developer free camera; the cut's camera is fully scripted.
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Indexes

### L0506-0102 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Indexes\animation.md`
- **Gist:** Link list of ten official animation guides (editor, graph editor, capture, events, curve editor, IK, usage).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — an index of animation pages; each relevant page has its own entry here.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationClipProvider

### L0506-0103 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationClipProvider\GetAnimationClipAsync - method.md`
- **Gist:** Yields to download the AnimationClip behind an animation asset id; callers should wrap it in pcall.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastChoreography324
- **How:** Never called: there is no uploaded clip, and a network yield in `new()` would delay the first frame beyond the readiness cap (see L0506-0031).
- **Check:** QA-LIF-01

### L0506-0104 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationClipProvider\GetAnimationClipById - method.md`
- **Gist:** Deprecated, plugin-security clip download by numeric id with optional caching.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — fetches clips by id; nothing is uploaded (L0506-0031).
- **Check:** —

### L0506-0105 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationClipProvider\GetAnimations - method.md`
- **Gist:** Deprecated pager over the animations a given user owns.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — lists a user's animations; not needed.
- **Check:** —

### L0506-0106 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationClipProvider\GetAnimationsAsync - method.md`
- **Gist:** Current pager over a user's owned animations, for browsing and importing in plugins.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0105: same listing purpose.
- **Check:** —

### L0506-0107 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationClipProvider\RegisterActiveAnimationClip - method.md`
- **Gist:** Makes a temporary, Studio-only asset id from a local AnimationClip for test playback.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — temporary preview ids; the harness steps the composer instead.
- **Check:** —

### L0506-0108 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationClipProvider\RegisterAnimationClip - method.md`
- **Gist:** Same as the active variant but returns a hash id usable in Animation.AnimationId for Studio tests.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0107: same preview-id role.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationController

### L0506-0109 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationController\AnimationPlayed - event.md`
- **Gist:** Deprecated event fired when an AnimationController starts a track.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — AnimationController event; no controller exists (L0506-0033).
- **Check:** —

### L0506-0110 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationController\GetPlayingAnimationTracks - method.md`
- **Gist:** Deprecated list of tracks an AnimationController is playing.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — AnimationController track listing; no controller exists.
- **Check:** —

### L0506-0111 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationController\LoadAnimation - method.md`
- **Gist:** Deprecated loader that silently creates an Animator under the controller and returns a track.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated AnimationController loader; never called.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationTrack

### L0506-0112 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationTrack\Animation - property.md`
- **Gist:** Read-only link from a track to the Animation it was loaded from.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — a track's Animation reference; no tracks.
- **Check:** —

### L0506-0113 · K-05, K-06, K-08
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationTrack\GetTimeOfKeyframe - method.md`
- **Gist:** Returns when the first keyframe of a given name occurs in a track; errors on unknown names or before the animation has loaded.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastData324 clip metadata; C7
- **How:** No track to query, so clip-local moments come from the packs' own tables (`HitPack323` reaction entries, `MovePack323` Land contact), copied into the spec's clip metadata without editing the packs; the harness asserts the mapping rule of L0506-0046.
- **Check:** QA-ANI-18

### L0506-0114 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AnimationTrack\KeyframeReached - event.md`
- **Gist:** Fires whenever playback reaches a keyframe with a non-default name; names are set in the Animation Editor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — keyframe-reached events; events come from the spec table.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Animation

### L0506-0115 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Animation\AnimationContent - property.md`
- **Gist:** Content-typed storage behind AnimationId; needs Animation security and is not reachable from ordinary scripts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — content form of an animation asset; none exists.
- **Check:** —

### L0506-0116 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Animation\AnimationId - property.md`
- **Gist:** The asset id of the uploaded animation an Animation object references; it only plays once loaded onto a track.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastData324
- **How:** No AnimationId is ever set: there are no uploaded Animation assets (rule 1.2.3). The QA-CON-05 static check of L0506-0029 enforces it.
- **Check:** QA-CON-05

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Animator

### L0506-0117 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Animator\AnimationPlayed - event.md`
- **Gist:** Fires for every track the Animator starts playing.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Animator event; the doubles have no Animator.
- **Check:** —

### L0506-0118 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Animator\GetPlayingAnimationTracks - method.md`
- **Gist:** Lists the Animator's active tracks, including ones still fading out.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Animator track listing; none.
- **Check:** —

### L0506-0119 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Animator\GetTrackByAnimationId - method.md`
- **Gist:** Looks up an already-loaded track by animation id without creating a new one.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Animator track lookup; none.
- **Check:** —

### L0506-0120 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Animator\LoadAnimation - method.md`
- **Gist:** Loads an Animation onto an Animator and returns a new playable track; on network-owned models it also loads on the server.
- **Verdict:** CONSTRAINT
- **Applies to:** CinematicActors104; QA-CON-05
- **How:** Never called in any 324 module: a loaded track would be a second writer on joints the composer owns, and the doubles are local clones with nothing to replicate.
- **Check:** QA-CON-05, QA-ANI-01

### L0506-0121 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Animator\StepAnimations - method.md`
- **Gist:** Plugin-only call that advances every playing track by a time step, used to preview animations in Studio.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — steps Animators in Edit mode; the harness steps the composer clock instead.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AssetService

### L0506-0122 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AssetService\ComposeDecalAsync - method.md`
- **Gist:** Composites up to eight layered PBR texture sets into an existing Decal.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — decal composition creates new images; no textures are made (rule 1.2.11).
- **Check:** —

### L0506-0123 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AssetService\PromptImportAnimationClipFromVideoAsync - method.md`
- **Gist:** Server call that prompts a player to upload a video and converts it into an AnimationClip.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — video import of animation; no uploads.
- **Check:** —

### L0506-0124 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AssetService\SearchAudio - method.md`
- **Gist:** Deprecated search for audio assets matching AudioSearchParams.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — audio search; C5 uses existing ids only.
- **Check:** —

### L0506-0125 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AssetService\SearchAudioAsync - method.md`
- **Gist:** Current audio search returning pages of results, rate-limited and to be wrapped in pcall.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0124: same audio search.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AvatarEditorService

### L0506-0126 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AvatarEditorService\PromptSaveAvatarCompleted - event.md`
- **Gist:** Fires when a prompt to save an avatar finishes, with the result and description.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — avatar editor prompt event.
- **Check:** —

### L0506-0127 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AvatarEditorService\SearchCatalog - method.md`
- **Gist:** Deprecated avatar catalogue search returning result pages.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — catalogue search.
- **Check:** —

### L0506-0128 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AvatarEditorService\SearchCatalogAsync - method.md`
- **Gist:** Current avatar catalogue search, including timed-ownership options.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0127: same catalogue search.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam

### L0506-0129 · S02, S04, S09
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\FaceCamera - property.md`
- **Gist:** When true, a Beam's segments always turn toward the current camera, because a flat beam can vanish when seen edge-on.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324 kind `sky` fallback (C4 §2.4, §8.2); QA-VFX-04
- **How:** FX-SUN fallback: if G1 finds the sun particles invisible at D 300 (then 160), C4 replaces them with three `FaceCamera = true` Beams on the sky carrier, two attachments 2·size apart, so the disc keeps its width from every lens. The core stays LightEmission 0 in pale tawny (255, 232, 190), so it never adds up to white.
- **Check:** QA-VFX-04, QA-VFX-06, QA-CAM-10

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera

### L0506-0130 · S00–S09
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\CameraSubject - property.md`
- **Gist:** The Humanoid or part the default camera scripts follow; it cannot be set to nil, and restoring means pointing it back at the local Humanoid.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324 lease (C7 §5.3)
- **How:** The lease saves CameraSubject at `new()` and restores it at 17.80; if the saved subject is gone (respawn) it falls back to the character's Humanoid, because a nil write is silently reverted. The subject is never pointed at a double.
- **Check:** QA-LIF-03

### L0506-0131 · S00–S09
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\CameraType - property.md`
- **Gist:** The mode read by the camera scripts: at Scriptable they neither move nor update the camera; in other modes Focus follows CameraSubject.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324 `_restore`
- **How:** Restore order is fixed: Focus and FieldOfView, then CameraSubject, then CameraType last, so the PlayerModule resumes from the restored view in one step; with the per-frame Scriptable write of L0506-0069.
- **Check:** QA-LIF-02, QA-LIF-03

### L0506-0132 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\SetCameraPanMode - method.md`
- **Gist:** Deprecated setter for the mobile pan mode (swipe or edge bump) of the default camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — camera pan mode for the default scripts.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\CaptureService

### L0506-0133 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\CaptureService\CaptureScreenshot - method.md`
- **Gist:** Takes a player screenshot and hands back a temporary content id the experience can offer to save or share.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — player screenshot capture.
- **Check:** —

### L0506-0134 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\CaptureService\TakeScreenshotCaptureAsync - method.md`
- **Gist:** Starts a player screenshot capture with an optional UI capture mode and a ready callback.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0133: same player capture path.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ControllerManager

### L0506-0135 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ControllerManager\FacingDirection - property.md`
- **Gist:** Desired facing direction for a physics character controller.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — ControllerManager movement; the doubles have none.
- **Check:** —

### L0506-0136 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ControllerManager\MovingDirection - property.md`
- **Gist:** Desired move direction (magnitude 0–1) multiplied by the controller's base speed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0135: same controller system.
- **Check:** —

### L0506-0137 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ControllerManager\UpDirection - property.md`
- **Gist:** The character's up direction for a physics controller.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0135: same controller system.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ControllerPartSensor

### L0506-0138 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ControllerPartSensor\LadderSearchHeight - property.md`
- **Gist:** Top of the vertical band a controller sensor scans for climbable ladders.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — ladder sensing for character controllers.
- **Check:** —

### L0506-0139 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ControllerPartSensor\LadderSearchOffset - property.md`
- **Gist:** Downward offset of the band a controller sensor scans for ladders.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0138: same ladder sensing.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Dialog

### L0506-0140 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Dialog\Purpose - property.md`
- **Gist:** Chooses the icon (quest, help, shop) of an NPC Dialog bubble.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0077: the property behind the NPC dialog UI.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription

### L0506-0141 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Index1TposeAdjustment - property.md`
- **Gist:** CFrame that normalises the first index-finger joint into the canonical T-pose before retargeting or solving.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — R15 finger T-pose tuning; R6 has no fingers, and both fists are the arm's rigid end.
- **Check:** —

### L0506-0142 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Index2TposeAdjustment - property.md`
- **Gist:** T-pose normalising CFrame for the second index-finger joint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0141: same finger-rig template.
- **Check:** —

### L0506-0143 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Index3TposeAdjustment - property.md`
- **Gist:** T-pose normalising CFrame for the third index-finger joint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0141: same finger-rig template.
- **Check:** —

### L0506-0144 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Middle1TposeAdjustment - property.md`
- **Gist:** T-pose normalising CFrame for the first middle-finger joint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0141: same finger-rig template.
- **Check:** —

### L0506-0145 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Middle2TposeAdjustment - property.md`
- **Gist:** T-pose normalising CFrame for the second middle-finger joint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0141: same finger-rig template.
- **Check:** —

### L0506-0146 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Middle3TposeAdjustment - property.md`
- **Gist:** T-pose normalising CFrame for the third middle-finger joint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0141: same finger-rig template.
- **Check:** —

### L0506-0147 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Pinky1TposeAdjustment - property.md`
- **Gist:** T-pose normalising CFrame for the first little-finger joint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0141: same finger-rig template.
- **Check:** —

### L0506-0148 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Pinky2TposeAdjustment - property.md`
- **Gist:** T-pose normalising CFrame for the second little-finger joint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0141: same finger-rig template.
- **Check:** —

### L0506-0149 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Pinky3TposeAdjustment - property.md`
- **Gist:** T-pose normalising CFrame for the third little-finger joint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0141: same finger-rig template.
- **Check:** —

### L0506-0150 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Ring1TposeAdjustment - property.md`
- **Gist:** T-pose normalising CFrame for the first ring-finger joint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0141: same finger-rig template.
- **Check:** —

### L0506-0151 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Ring2TposeAdjustment - property.md`
- **Gist:** T-pose normalising CFrame for the second ring-finger joint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0141: same finger-rig template.
- **Check:** —

### L0506-0152 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Ring3TposeAdjustment - property.md`
- **Gist:** T-pose normalising CFrame for the third ring-finger joint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0141: same finger-rig template.
- **Check:** —

### L0506-0153 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Thumb1TposeAdjustment - property.md`
- **Gist:** T-pose normalising CFrame for the first thumb joint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0141: same finger-rig template.
- **Check:** —

### L0506-0154 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Thumb2TposeAdjustment - property.md`
- **Gist:** T-pose normalising CFrame for the second thumb joint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0141: same finger-rig template.
- **Check:** —

### L0506-0155 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DigitsRigDescription\Thumb3TposeAdjustment - property.md`
- **Gist:** T-pose normalising CFrame for the third thumb joint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0141: same finger-rig template.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DraggerService

### L0506-0156 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DraggerService\AnimateHover - property.md`
- **Gist:** Whether Studio's dragger hover highlight pulses instead of staying static.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Studio dragger hover animation.
- **Check:** —

### L0506-0157 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DraggerService\HoverAnimateFrequency - property.md`
- **Gist:** Pulse frequency in hertz of Studio's dragger hover highlight.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0156: same dragger feature.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\EditableMesh

### L0506-0158 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\EditableMesh\GetFacsCorrectivePose - method.md`
- **Gist:** Returns the bone ids and CFrames stored for one FACS corrective pose of an editable head mesh.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — EditableMesh FACS editing; no meshes are edited and no dynamic heads exist.
- **Check:** —

### L0506-0159 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\EditableMesh\GetFacsCorrectivePoses - method.md`
- **Gist:** Lists every FACS corrective pose defined on the mesh.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0158: same FACS editing API.
- **Check:** —

### L0506-0160 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\EditableMesh\GetFacsPose - method.md`
- **Gist:** Returns bone ids and CFrames for one FACS action unit.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0158: same FACS editing API.
- **Check:** —

### L0506-0161 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\EditableMesh\GetFacsPoses - method.md`
- **Gist:** Lists the FACS action units that have poses on the mesh.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0158: same FACS editing API.
- **Check:** —

### L0506-0162 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\EditableMesh\SetFacsBonePose - method.md`
- **Gist:** Sets one virtual bone's CFrame within a FACS action-unit pose.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0158: same FACS editing API.
- **Check:** —

### L0506-0163 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\EditableMesh\SetFacsCorrectivePose - method.md`
- **Gist:** Sets all bone transforms of a corrective pose that overrides two or three combined action units.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0158: same FACS editing API.
- **Check:** —

### L0506-0164 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\EditableMesh\SetFacsPose - method.md`
- **Gist:** Sets all bone transforms of one FACS base pose from bind pose to target.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0158: same FACS editing API.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\GuiService

### L0506-0165 · S01, S05, S07
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\GuiService\ReducedMotionEnabled - property.md`
- **Gist:** Read-only flag that is true when the player turned on the Reduce Motion accessibility setting, asking for fewer motion effects.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324 flags; C1 §1.4, C4 §3.8
- **How:** With `GuiService.ReducedMotionEnabled` (or CameraShake off) the director removes the impulse shake and the FOV punches (−3 % land1, −5 % K-05, −10 % K-06, −4 % land2); cuts, paths and events are unchanged, and S04's orbit roll is path, not shake, so it stays.
- **Check:** QA-CAM-08

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidDescription

### L0506-0166 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidDescription\ClimbAnimation - property.md`
- **Gist:** Animation id an applied HumanoidDescription gives the Humanoid for its climbing state.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — avatar default climb animation; gameplay animations are untouched and the doubles use none.
- **Check:** —

### L0506-0167 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidDescription\FallAnimation - property.md`
- **Gist:** Animation id for the freefall state of an applied HumanoidDescription.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0166: same template; falls in the cut are ballistic roots (the vault, the knock-down).
- **Check:** —

### L0506-0168 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidDescription\IdleAnimation - property.md`
- **Gist:** Animation id for standing still in an applied HumanoidDescription.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0166: same template; the rim idle is a noise layer.
- **Check:** —

### L0506-0169 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidDescription\JumpAnimation - property.md`
- **Gist:** Animation id for the jumping state of an applied HumanoidDescription.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0166: same template; leaps are keyed (the 6.20 launch).
- **Check:** —

### L0506-0170 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidDescription\MoodAnimation - property.md`
- **Gist:** Asset id of the mood animation that sets a dynamic head's resting expression.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — mood animation for dynamic heads; none here.
- **Check:** —

### L0506-0171 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidDescription\RunAnimation - property.md`
- **Gist:** Animation id for running at moderate speed in an applied HumanoidDescription.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0166: same template; the sprint uses LocoPack322 Run2 legs.
- **Check:** —

### L0506-0172 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidDescription\StaticFacialAnimation - property.md`
- **Gist:** When true, a dynamic head shows a static mood pose instead of facial animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — static facial animation for dynamic heads; none here.
- **Check:** —

### L0506-0173 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidDescription\SwimAnimation - property.md`
- **Gist:** Animation id for swimming in an applied HumanoidDescription.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0166: same template; there is no water in the arena.
- **Check:** —

### L0506-0174 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidDescription\WalkAnimation - property.md`
- **Gist:** Animation id for walking at low speed in an applied HumanoidDescription.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0166: same template; the rim walk uses Walk or keyed steps (L0506-0097).
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription

### L0506-0175 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\ChestTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's chest joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — R15 T-pose adjustments; both doubles are R6 (brief §9.5).
- **Check:** —

### L0506-0176 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\HeadBaseTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's head base joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0175: same R15 T-pose template.
- **Check:** —

### L0506-0177 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\LeftAnkleTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's left ankle joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0175: same R15 T-pose template.
- **Check:** —

### L0506-0178 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\LeftClavicleTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's left clavicle joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0175: same R15 T-pose template.
- **Check:** —

### L0506-0179 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\LeftElbowTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's left elbow joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0175: same R15 T-pose template.
- **Check:** —

### L0506-0180 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\LeftHipTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's left hip joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0175: same R15 T-pose template.
- **Check:** —

### L0506-0181 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\LeftKneeTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's left knee joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0175: same R15 T-pose template.
- **Check:** —

### L0506-0182 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\LeftShoulderTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's left shoulder joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0175: same R15 T-pose template.
- **Check:** —

### L0506-0183 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\LeftToeBaseTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's left toe base joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0175: same R15 T-pose template.
- **Check:** —

### L0506-0184 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\LeftWristTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's left wrist joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0175: same R15 T-pose template.
- **Check:** —

### L0506-0185 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\NeckTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's neck joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0175: same R15 T-pose template.
- **Check:** —

### L0506-0186 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\RightAnkleTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's right ankle joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0175: same R15 T-pose template.
- **Check:** —

### L0506-0187 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\RightClavicleTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's right clavicle joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0175: same R15 T-pose template.
- **Check:** —

### L0506-0188 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\RightElbowTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's right elbow joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0175: same R15 T-pose template.
- **Check:** —

### L0506-0189 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\RightHipTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's right hip joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0175: same R15 T-pose template.
- **Check:** —

### L0506-0190 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\RightKneeTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's right knee joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0175: same R15 T-pose template.
- **Check:** —

### L0506-0191 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\RightShoulderTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's right shoulder joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0175: same R15 T-pose template.
- **Check:** —

### L0506-0192 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\RightToeBaseTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's right toe base joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0175: same R15 T-pose template.
- **Check:** —

### L0506-0193 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\RightWristTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's right wrist joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0175: same R15 T-pose template.
- **Check:** —

### L0506-0194 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\RootTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's root joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0175: same R15 T-pose template.
- **Check:** —

### L0506-0195 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\SpineTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's spine joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0175: same R15 T-pose template.
- **Check:** —

### L0506-0196 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\HumanoidRigDescription\WaistTposeAdjustment - property.md`
- **Gist:** CFrame that aligns a custom rig's waist joint with the T-pose reference used for retargeting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0175: same R15 T-pose template.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Humanoid

### L0506-0197 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Humanoid\AnimationPlayed - event.md`
- **Gist:** Deprecated event fired when a track starts on a Humanoid, often used to hook keyframe events for sounds and particles.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Humanoid animation event; the doubles' Humanoids play nothing.
- **Check:** —

### L0506-0198 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Humanoid\CameraOffset - property.md`
- **Gist:** Root-relative offset the default camera adds to a Humanoid subject's position.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Humanoid camera offset for the default camera; the lens is Scriptable.
- **Check:** —

### L0506-0199 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Humanoid\GetPlayingAnimationTracks - method.md`
- **Gist:** Deprecated list of tracks currently playing on a Humanoid.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Humanoid track listing; none.
- **Check:** —

### L0506-0200 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Humanoid\LoadAnimation - method.md`
- **Gist:** Deprecated loader that plays an Animation through a Humanoid, returning a track.
- **Verdict:** CONSTRAINT
- **Applies to:** CinematicActors104; QA-CON-05
- **How:** Never called on a double: the cloned Humanoid stays for appearance only, and loading through it would recreate an Animator as a second joint writer; the probe of L0506-0037 catches any that appears.
- **Check:** QA-CON-05, QA-ANI-01

### L0506-0201 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Humanoid\MoveDirection - property.md`
- **Gist:** Read-only world direction in which a Humanoid is walking, or zero.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Humanoid move direction from input; the doubles do not walk by Humanoid.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\InputAction

### L0506-0202 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\InputAction\Direction1DState - property.md`
- **Gist:** Studio-only, non-scriptable debug readout of a one-axis input action.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — input action state; the cut takes no input.
- **Check:** —

### L0506-0203 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\InputAction\Direction2DState - property.md`
- **Gist:** Studio-only debug readout of a two-axis input action.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0202: same input-action family.
- **Check:** —

### L0506-0204 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\InputAction\Direction3DState - property.md`
- **Gist:** Studio-only debug readout of a three-axis input action.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0202: same input-action family.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Instance

### L0506-0205 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Instance\Archivable - property.md`
- **Gist:** Whether an instance is cloned with its ancestors and saved or published; Clone() on a non-archivable instance returns nil.
- **Verdict:** APPLIED
- **Applies to:** CinematicActors104 (unchanged), BeastDirector324 §5.4, BeastUltPreview324 (QA324)
- **How:** `CinematicActors104.new` sets the live character `Archivable = true` only for the `Clone()` call; any descendant still non-archivable (the mane, the mace MeshPart) would vanish from the double and send the director down `mace_missing`. C8 compares part and accessory counts of each double with its source; harness instances are marked non-archivable.
- **Check:** QA-LIF-02, QA-LIF-04

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\KeyframeSequenceProvider

### L0506-0206 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\KeyframeSequenceProvider\GetAnimations - method.md`
- **Gist:** Deprecated pager over a user's owned animations.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated KeyframeSequence listing.
- **Check:** —

### L0506-0207 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\KeyframeSequenceProvider\GetAnimationsAsync - method.md`
- **Gist:** Pager over a user's owned animations for plugin import browsers.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0206: same listing purpose.
- **Check:** —

### L0506-0208 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\KeyframeSequenceProvider\GetKeyframeSequenceAsync - method.md`
- **Gist:** Yielding web call that returns the KeyframeSequence of an uploaded animation; it should be wrapped in pcall.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastChoreography324
- **How:** Never called: no uploaded animation exists, and a web call inside `new()` would add an uncontrolled wait before the first frame (L0506-0048).
- **Check:** QA-LIF-01

### L0506-0209 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\KeyframeSequenceProvider\GetKeyframeSequenceById - method.md`
- **Gist:** Deprecated, plugin-security fetch of a KeyframeSequence by numeric id with optional caching.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated fetch by id.
- **Check:** —

### L0506-0210 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\KeyframeSequenceProvider\RegisterActiveKeyframeSequence - method.md`
- **Gist:** Turns a local KeyframeSequence into a temporary `active://` id for Studio-only test playback.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — temporary KeyframeSequence ids.
- **Check:** —

### L0506-0211 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\KeyframeSequenceProvider\RegisterKeyframeSequence - method.md`
- **Gist:** Same as the active variant but returns a hash id for Studio tests.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0210: same preview-id role.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\KeyframeSequence

### L0506-0212 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\KeyframeSequence\AddKeyframe - method.md`
- **Gist:** Parents a Keyframe into a KeyframeSequence (accepts any instance without error).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — KeyframeSequence editing; none exists at runtime.
- **Check:** —

### L0506-0213 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\KeyframeSequence\GetKeyframes - method.md`
- **Gist:** Returns every Keyframe added to a KeyframeSequence.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — KeyframeSequence reading; only Edit-mode conversion (L0506-0047).
- **Check:** —

### L0506-0214 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\KeyframeSequence\RemoveKeyframe - method.md`
- **Gist:** Unparents a Keyframe from its sequence without destroying it.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0212: same editing API.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Keyframe

### L0506-0215 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Keyframe\AddPose - method.md`
- **Gist:** Parents a Pose into a Keyframe (accepts any instance without error).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Keyframe pose editing; none at runtime.
- **Check:** —

### L0506-0216 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Keyframe\GetPoses - method.md`
- **Gist:** Returns every Pose added to a Keyframe.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Keyframe pose reading; Edit-mode conversion only.
- **Check:** —

### L0506-0217 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Keyframe\RemovePose - method.md`
- **Gist:** Unparents a Pose from its Keyframe without destroying it.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0215: same editing API.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting

### L0506-0218 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\GetMoonDirection - method.md`
- **Gist:** Returns the direction toward the moon, even after it has set.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no moon is shown: `BeastSky324` hides celestial bodies, and the 281 two-moon sky was never uploaded (C7 F4).
- **Check:** —

### L0506-0219 · S02, S04, S09
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\GetSunDirection - method.md`
- **Gist:** Returns the unit direction toward the sun for the current time and latitude, even when it is below the horizon.
- **Verdict:** APPLIED
- **Applies to:** BeastStage324 (`Stage.sun`), BeastUltPreview324 (QA324) G1 sweep; C4 §2.2–2.3
- **How:** G1 sweeps GeographicLatitude and ClockTime (planning 15.9 / −61.3), reads `Lighting:GetSunDirection()`, converts it into A with `CFrame.Angles(0, rad(−33.69), 0):VectorToObjectSpace`, and passes within 5° of Ŝ_A (−0.891, 0.454, −0.023). The pair is written into the stage look and logged; it runs in the harness, never at runtime.
- **Check:** QA-CAM-10, QA-LIF-02

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\LinearVelocity

### L0506-0220 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\LinearVelocity\LineDirection - property.md`
- **Gist:** Axis along which a LinearVelocity constraint limits velocity in line mode.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — LinearVelocity line mode; no physics movers are used.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\NetworkSettings

### L0506-0221 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\NetworkSettings\ShowActiveAnimationAsset - property.md`
- **Gist:** Debug label above each player character naming the animation its Humanoid is playing.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — network diagnostics setting.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter

### L0506-0222 · S01–S09
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\EmissionDirection - property.md`
- **Gist:** Chooses the face of the parent part that particles leave from; negative speed reverses it, spread varies it, and an attachment can be rotated instead.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324 layers (C4 §9.1, §8.4)
- **How:** A row's `face` sets EmissionDirection on the carrier's axes: Top for the disc fans (dustFront, dustWall, roarSheet, roarGrains, roarSky), Back for the dive wake crescents, Right for haze. Rows without `face` aim their Attachment (Front) along `dir`, including `dir = "K-06"`, the foe's launch direction.
- **Check:** QA-VFX-01, QA-VIS

### L0506-0223 · S03–S08
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\Squash - property.md`
- **Gist:** A lifetime curve that scales particles unevenly: positive values narrow and lengthen them vertically, negative values widen and flatten them.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324 PRESETS (C4 §9.1)
- **How:** C4 sets `squash = −2` on sparkSand/sparkDisc, −1.5 on roarGrains and −3 on the slow wakes, all VelocityParallel. By the documented sign a negative value widens rather than lengthens. Proposal for C4: confirm at G1 with one still per emitter and keep the sign that stretches along travel; log it.
- **Check:** QA-VIS, QA-VFX-01

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Path2D

### L0506-0224 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Path2D\GetPositionOnCurveArcLength - method.md`
- **Gist:** Returns the UDim2 position at an evenly spaced (arc-length) parameter along a 2D UI spline.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — 2D path for UI curves; no UI paths.
- **Check:** —

### L0506-0225 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Path2D\GetTangentOnCurveArcLength - method.md`
- **Gist:** Returns the tangent at an arc-length parameter along a 2D UI spline.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0224: same Path2D API.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\PhysicsSettings

### L0506-0226 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\PhysicsSettings\AreContactForcesShownForSelectedOrHoveredAssemblies - property.md`
- **Gist:** Studio physics debug option that draws contact force vectors on selected or hovered assemblies.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Studio physics debug display.
- **Check:** —

### L0506-0227 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\PhysicsSettings\AreContactIslandsShown - property.md`
- **Gist:** Studio debug option that colours each physics contact island.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0226: same physics debug display.
- **Check:** —

### L0506-0228 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\PhysicsSettings\AreContactPointsShown - property.md`
- **Gist:** Studio debug option that draws spheres at physics contact points.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0226: same physics debug display.
- **Check:** —

### L0506-0229 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\PhysicsSettings\DrawContactsNetForce - property.md`
- **Gist:** Studio debug option that draws the net contact force on selected assemblies.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0226: same physics debug display.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\PlayerScripts

### L0506-0230 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\PlayerScripts\ClearComputerCameraMovementModes - method.md`
- **Gist:** Empties the list of desktop camera modes offered in the in-experience settings menu.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — PlayerModule movement-mode registration.
- **Check:** —

### L0506-0231 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\PlayerScripts\ClearComputerMovementModes - method.md`
- **Gist:** Empties the list of desktop movement modes offered in the settings menu.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0230: same movement-mode registration.
- **Check:** —

### L0506-0232 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\PlayerScripts\ClearTouchCameraMovementModes - method.md`
- **Gist:** Empties the list of touch camera modes offered in the settings menu.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0230: same movement-mode registration.
- **Check:** —

### L0506-0233 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\PlayerScripts\RegisterComputerCameraMovementMode - method.md`
- **Gist:** Adds a desktop camera mode to the settings menu's choices (the first call clears the defaults).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0230: same movement-mode registration.
- **Check:** —

### L0506-0234 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\PlayerScripts\RegisterTouchCameraMovementMode - method.md`
- **Gist:** Adds a touch camera mode to the settings menu's choices (the first call clears the defaults).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0230: same movement-mode registration.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\PlayerViewService

### L0506-0235 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\PlayerViewService\GetDeviceCameraCFrame - method.md`
- **Gist:** On mobile with the device camera on, returns a world CFrame looking at the player's character; otherwise identity.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — device camera for VR/AR view.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Player

### L0506-0236 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Player\CameraMaxZoomDistance - property.md`
- **Gist:** Furthest the player's default camera may zoom out, defaulting from StarterPlayer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — zoom distance for the default camera; the lens is Scriptable.
- **Check:** —

### L0506-0237 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Player\CameraMinZoomDistance - property.md`
- **Gist:** Closest the player's default camera may zoom in, defaulting from StarterPlayer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0236: same zoom setting.
- **Check:** —

### L0506-0238 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Player\CameraMode - property.md`
- **Gist:** Sets the player's camera to third person (the default) or locked first person.
- **Verdict:** CONSTRAINT
- **Applies to:** CinematicActors104 (unchanged); QA-LIF-07
- **How:** In first person the PlayerModule hides the local character via `LocalTransparencyModifier`; `CinematicActors104.new` resets every double part's modifier to 0, so Battle Beast's double stays visible. Proposal for C8: one activation from a fully zoomed-in camera, checking his double (mane and mace) in S01.
- **Check:** QA-LIF-07

### L0506-0239 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Player\ClearCachedAvatarAppearance - method.md`
- **Gist:** Drops the cached avatar appearance so the next character load fetches a fresh one.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — clears cached avatar appearance; the doubles copy what the character wears.
- **Check:** —

### L0506-0240 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Player\ClearCharacterAppearance - method.md`
- **Gist:** Removes accessories, clothing, character meshes and body colours from a player's character.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — removes character appearance; never done.
- **Check:** —

### L0506-0241 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Player\DevCameraOcclusionMode - property.md`
- **Gist:** Per-player occlusion behaviour of the default camera, set from StarterPlayer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0236: same default-camera player setting.
- **Check:** —

### L0506-0242 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Player\DevComputerCameraMode - property.md`
- **Gist:** Server-set camera movement mode for a player on mouse and keyboard.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0236: same default-camera player setting.
- **Check:** —

### L0506-0243 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Player\DevTouchCameraMode - property.md`
- **Gist:** Server-set camera movement mode for a player on a touch device.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0236: same default-camera player setting.
- **Check:** —

### L0506-0244 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Player\GetCameraState - method.md`
- **Gist:** Returns the player's camera CFrame, field of view and viewport size; it needs Server Authority and replicates with the input stream.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — camera state query for the default camera.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Players

### L0506-0245 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Players\UseStrafingAnimations - property.md`
- **Gist:** Whether R15 characters strafe and backpedal instead of turning toward their movement.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — strafing animations for gameplay.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Plugin

### L0506-0246 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Plugin\ImportFbxAnimation - method.md`
- **Gist:** Deprecated plugin call that imports an FBX animation onto a rig as a KeyframeSequence in Workspace.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — FBX animation import plugin; Blender is interchange only and no animation import ships.
- **Check:** —

### L0506-0247 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Plugin\ImportFbxAnimationAsync - method.md`
- **Gist:** Current plugin call that imports an FBX animation onto a rig as a KeyframeSequence.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0246: same import plugin.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Pose

### L0506-0248 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Pose\AddSubPose - method.md`
- **Gist:** Parents a child Pose under a Pose to build the joint hierarchy (accepts any instance).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Pose sub-pose editing.
- **Check:** —

### L0506-0249 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Pose\GetSubPoses - method.md`
- **Gist:** Returns a Pose's children — including non-Pose instances if any.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Pose sub-pose reading.
- **Check:** —

### L0506-0250 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Pose\RemoveSubPose - method.md`
- **Gist:** Unparents a child Pose (or any instance passed) without error.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0248: same editing API.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService

### L0506-0251 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\BindToAnimation - method.md`
- **Gist:** Binds a function at a fixed frequency (default 30 Hz) before Animators under fixed simulation, meant for synchronized physics and prediction code.
- **Verdict:** CONSTRAINT
- **Applies to:** UltimateClient101 render bind; BeastChoreography324, BeastFX324
- **How:** Composer, camera and effects are never bound here: a fixed 30 Hz callback would judder against 60/144 Hz rendering. They stay in `BindToRenderStep("UltimateDirector101", Camera + 20)`, evaluated every rendered frame as functions of t and τ.
- **Check:** QA-FPS-01

### L0506-0252 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\PreAnimation - event.md`
- **Gist:** Fires each frame after rendering and before animations step, for adjusting Animator tracks before joint transforms update.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastDirector324 `_update` (C7 §5.5)
- **How:** Bodies, the mace, camera and effects are written in one render-step callback before the frame is drawn; posing in PreAnimation would show bodies a frame after the camera, and the mace write after `Pose` in the same callback would lose its order.
- **Check:** QA-FPS-01, QA-ANI-16

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SceneAnalysisService

### L0506-0253 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SceneAnalysisService\GetAnimationMemoryAsync - method.md`
- **Gist:** Reports memory used by loaded animation clips, listing every Animator that shares each asset.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — scene memory analysis for animations.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ScreenshotHud

### L0506-0254 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ScreenshotHud\CameraButtonIconContent - property.md`
- **Gist:** Image content used for the screenshot overlay's camera button.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0053: same screenshot HUD.
- **Check:** —

### L0506-0255 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ScreenshotHud\CloseWhenScreenshotTaken - property.md`
- **Gist:** Whether the screenshot overlay closes itself after a capture.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0053: same screenshot HUD.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ScrollingFrame

### L0506-0256 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ScrollingFrame\ScrollingDirection - property.md`
- **Gist:** Axes along which a ScrollingFrame scrolls (default both).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0087: same scrolling property.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky

### L0506-0257 · S01–S09
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\StarCount - property.md`
- **Gist:** Number of stars drawn in a Sky's skybox.
- **Verdict:** APPLIED
- **Applies to:** BeastStage324 `BeastSky324` (C4 §2.5, §9.4)
- **How:** `BeastSky324` sets `StarCount = 0` and `CelestialBodiesShown = false` with the stock faces, so only FX-SUN draws a sun; the map's Sky is parked by reference and restored, and C8 fingerprints Sky in the census.
- **Check:** QA-LIF-02

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundService

### L0506-0258 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundService\OpenDirectionalCurveEditor - method.md`
- **Gist:** Plugin call that opens Studio's directional curve editor for audio emitters and listeners.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Studio directional-curve editor for sounds; C5 uses positional settings already in the bank.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\StarterPlayer

### L0506-0259 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\StarterPlayer\AllowCustomAnimations - property.md`
- **Gist:** Hidden, website-controlled permission for players' custom avatar animations; not writable by scripts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — custom animation permission for players.
- **Check:** —

### L0506-0260 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\StarterPlayer\CameraMaxZoomDistance - property.md`
- **Gist:** Default maximum zoom-out distance copied to each joining player.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0236: the StarterPlayer default of a default-camera setting.
- **Check:** —

### L0506-0261 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\StarterPlayer\CameraMinZoomDistance - property.md`
- **Gist:** Default minimum zoom-in distance copied to each joining player.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0236: the StarterPlayer default of a default-camera setting.
- **Check:** —

### L0506-0262 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\StarterPlayer\CameraMode - property.md`
- **Gist:** Default first- or third-person camera mode for every player.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0238: the StarterPlayer default of camera mode.
- **Check:** —

### L0506-0263 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\StarterPlayer\DevCameraOcclusionMode - property.md`
- **Gist:** Game-wide occlusion behaviour of the default camera (Zoom by default).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0236: the StarterPlayer default of a default-camera setting.
- **Check:** —

### L0506-0264 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\StarterPlayer\DevComputerCameraMovementMode - property.md`
- **Gist:** Game-wide override of the desktop camera movement mode.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0236: the StarterPlayer default of a default-camera setting.
- **Check:** —

### L0506-0265 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\StarterPlayer\DevTouchCameraMovementMode - property.md`
- **Gist:** Game-wide override of the touch camera movement mode.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0236: the StarterPlayer default of a default-camera setting.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Stats

### L0506-0266 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Stats\ContactsCount - property.md`
- **Gist:** Count of part pairs in physical contact where at least one part is simulated.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — physics contact statistics; no physics contacts.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\StudioCaptureService

### L0506-0267 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\StudioCaptureService\CanCaptureScreenshot - method.md`
- **Gist:** Plugin-only check that returns false when a Studio screenshot cannot be taken now (wrong DataModel, no permission); true is no guarantee.
- **Verdict:** REFERENCE
- **Applies to:** BeastUltPreview324 (QA324)
- **How:** If the Studio capture route (L0506-0054) is used, the harness calls it before a filmstrip run and, on false, switches route and names it in the receipt, never reporting missing stills as captured.
- **Check:** QA-VIS

### L0506-0268 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\StudioCaptureService\CaptureScreenshot - method.md`
- **Gist:** Captures the active place's view into a StudioScreenshotCapture, with region, output size, resample, format and UI-inclusion options.
- **Verdict:** REFERENCE
- **Applies to:** BeastUltPreview324 (QA324)
- **How:** For QA-VIS stills the call would request PNG and keep UI capture on, so the letterbox and subtitles are in the image and framing is judged inside the 80 % band; sizes come from the live viewport.
- **Check:** QA-VIS, QA-CAM-05

### L0506-0269 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\StudioCaptureService\RequestScreenshotPermissionAsync - method.md`
- **Gist:** Yielding plugin call that asks the user to let the plugin capture the Studio 3D view; may answer from an earlier session without prompting.
- **Verdict:** REFERENCE
- **Applies to:** BeastUltPreview324 (QA324)
- **How:** The permission prompt is the owner's to accept in Studio; Phase C asks once before the first capture session, never mid-harness, and the build log records the answer.
- **Check:** QA-VIS

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Studio

### L0506-0270 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Studio\Animate Hover Over - property.md`
- **Gist:** Studio preference that makes the hover selection box flash between hover and select colours.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Studio hover setting.
- **Check:** —

### L0506-0271 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Studio\Camera Pan Speed - property.md`
- **Gist:** Studio preference for the editor camera's pan speed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Studio camera pan speed.
- **Check:** —

### L0506-0272 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Studio\Camera Speed Adjust Binding - property.md`
- **Gist:** Studio preference for the gesture that changes editor fly speed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0271: same Studio camera setting.
- **Check:** —

### L0506-0273 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Studio\Camera Zoom to Mouse Position - property.md`
- **Gist:** Studio preference to zoom the editor camera toward the cursor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0271: same Studio camera setting.
- **Check:** —

### L0506-0274 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Studio\CameraNavigationModel - property.md`
- **Gist:** Studio preference choosing the editor camera's navigation model.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0271: same Studio camera setting.
- **Check:** —

### L0506-0275 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Studio\CameraShiftFactor - property.md`
- **Gist:** Studio preference for the speed multiplier while Shift is held.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0271: same Studio camera setting.
- **Check:** —

### L0506-0276 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Studio\CameraTweenFocus - property.md`
- **Gist:** Studio preference to tween the editor camera when refocusing on a selection.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0271: same Studio camera setting.
- **Check:** —

### L0506-0277 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Studio\Hover Animate Speed - property.md`
- **Gist:** Studio preference for how fast the hover highlight flashes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0270: same Studio hover setting.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\TextBox

### L0506-0278 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\TextBox\TextDirection - property.md`
- **Gist:** Base text direction of a TextBox (Auto by default, or forced LTR/RTL).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — text direction; subtitles are plain left-to-right lines.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\TextLabel

### L0506-0279 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\TextLabel\TextDirection - property.md`
- **Gist:** Base text direction of a TextLabel, inferred from content by default.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0278: same text property.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail

### L0506-0280 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail\FaceCamera - property.md`
- **Gist:** When true, a Trail's segments always turn toward the current camera; changing it affects existing segments at once.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — 324 has no Trails: C4 §4.9 rules out limb smears, which would draw over the held contacts; effects are emitters and Beams.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\UIGridLayout

### L0506-0281 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\UIGridLayout\FillDirectionMaxCells - property.md`
- **Gist:** Maximum cells per row or column before a UI grid wraps.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — grid layout cells.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\UIGridStyleLayout

### L0506-0282 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\UIGridStyleLayout\FillDirection - property.md`
- **Gist:** Axis along which a grid or list layout places UI elements.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0281: same layout property.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\UIPageLayout

### L0506-0283 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\UIPageLayout\Animated - property.md`
- **Gist:** Whether a page layout tweens between pages or switches instantly.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — page layout animation.
- **Check:** —

### L0506-0284 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\UIPageLayout\EasingDirection - property.md`
- **Gist:** Easing direction of animated page transitions (Out by default).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0283: same layout property.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ViewportFrame

### L0506-0285 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ViewportFrame\CurrentCamera - property.md`
- **Gist:** Camera used to render a ViewportFrame's 3D children; its CFrame and field of view are stored with the frame.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — ViewportFrame cameras; the cut renders in the world, not a frame.
- **Check:** —

### L0506-0286 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ViewportFrame\LightDirection - property.md`
- **Gist:** Direction of a ViewportFrame's single light source (default (−1, −1, −1)).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0285: same ViewportFrame family.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Workspace

### L0506-0287 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Workspace\ClientAnimatorThrottling - property.md`
- **Gist:** Client throttling of remote models' animations by visibility, frame rate and animation count.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0070: the Workspace side of Animator throttling.
- **Check:** —

### L0506-0288 · S00–S09
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Workspace\CurrentCamera - property.md`
- **Gist:** The local player's active Camera; assigning it destroys other Workspace cameras, and a destroyed or nil camera is replaced by a new one.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324, BeastUltPreview324 (QA324)
- **How:** The director reads `workspace.CurrentCamera` afresh every update and never assigns a new Camera, so a replaced camera still gets the lease writes and the restore; the harness may parent preview objects under it but must never swap it.
- **Check:** QA-LIF-03

### L0506-0289 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Workspace\ImprovedAnimationConstraint - property.md`
- **Gist:** Rollout switch giving AnimationConstraints separate linear and angular strength and damping.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — AnimationConstraint upgrade flag; see L0506-0032.
- **Check:** —

### L0506-0290 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Workspace\PathfindingUseImprovedSearch - property.md`
- **Gist:** Rollout switch for PathfindingService's improved search algorithm.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0082: the Workspace side of the pathfinding option.
- **Check:** —

# Batch B06 (`ledger_batches/batch_06.txt`)

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\advanced

### L0506-0291 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\advanced\blender_directory_layout.md`
- **Gist:** Where Blender keeps preferences, startup files, extensions, caches and temporary files on each operating system, and the variables that move them.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\animation

### L0506-0292 · global
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\animation\animation_editors.md`
- **Gist:** Controls shared by Blender's animation editors: playhead snapping, playback sync modes, keying and auto-keying, transport buttons and the preview range.
- **Verdict:** REFERENCE
- **Applies to:** BeastChoreography324, BeastDirector324; C7 §1.2–1.3
- **How:** Blender's sync modes map to our clock: 324 behaves like Frame Dropping, never Play Every Frame. Every body, prop, camera and effect is a function of real t or τ = C.Tau(t), so a slow client skips frames instead of drifting from the audio; the 240 Hz probes are the sub-frames.
- **Check:** QA-FPS-01, QA-FPS-03

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\animation\armatures\bones\editing

### L0506-0293 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\animation\armatures\bones\editing\switch_direction.md`
- **Gist:** Edit-mode tool that reverses selected bones so heads become tails, breaking or reversing the chains they belong to.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\animation\armatures\posing\editing

### L0506-0294 · B1–B9
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\animation\armatures\posing\editing\pose_library.md`
- **Gist:** Poses stored as one-frame actions, applied whole or to selected bones, blended by a factor, flipped left-right, or exaggerated past full strength.
- **Verdict:** REFERENCE
- **Applies to:** BeastData324.poses; brief §7.4; C2, C3
- **How:** The spec's named pose table is the runtime pose library: `BB_VAULT`, `BB_FERAL_LAND`, `BB_LOAD`, `BB_RISE_PUNCH`, `BB_HAYMAKER`, `BB_ROAR`, `TG_APEX`, `TG_DIVE`, `TG_HIT`, `TG_DOWN`. A key layer names the pose, `mask` plays "selected bones" and `weight` the blend factor. Proposal for C2/C7: weights stay within 0–1; Blender's blend past 100 % is not used.
- **Check:** QA-ANI-01, QA-VIS

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\animation\constraints\motion_tracking

### L0506-0295 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\animation\constraints\motion_tracking\camera_solver.md`
- **Gist:** A constraint that makes a Blender camera follow a camera move reconstructed from tracked live-action footage.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — camera solving from footage; 324 matches no live footage, and every lens is authored in C1.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\animation

### L0506-0296 · B1, B3–B7
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\animation\motion_paths.md`
- **Gist:** Motion paths draw a point's position as per-frame dots over a range (bone heads or tails), around the current frame or across a set range.
- **Verdict:** REFERENCE
- **Applies to:** BeastUltPreview324 (QA324) arc probe; brief §7.2; C8
- **How:** Proposal for C8: a harness probe samples each §7.2 arc's witness (vault P0 → L1, launch L → K, dive Apex → K, knock-down K → X, recoil K → L2) at 60 Hz in arena space and reports lateral deviation and spacing, so slow-in/slow-out reads as numbers and as a dotted still. In the slow window the samples are taken per τ-frame.
- **Check:** QA-ANI-14, QA-ANI-19

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\compositing\types\filter\blur

### L0506-0297 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\compositing\types\filter\blur\directional_blur.md`
- **Gist:** A compositor node that smears an image along a direction, rotation or scale, often used to fake motion blur.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — directional blur is a compositor speed-line look; 324 has no speed lines or comic treatment (rule 1.2.8) and renders nothing offline.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\compositing\types\input\scene

### L0506-0298 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\compositing\types\input\scene\active_camera.md`
- **Gist:** Compositor version of the Active Camera node; the page only includes the geometry-nodes description.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

### L0506-0299 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\compositing\types\input\scene\camera_info.md`
- **Gist:** Compositor version of the Camera Info node; the page only includes the geometry-nodes description of camera outputs.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\compositing\types\transform

### L0506-0300 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\compositing\types\transform\lens_distortion.md`
- **Gist:** A compositor node that simulates barrel or pincushion lens distortion and colour dispersion.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — offline rendering or compositing; Roblox renders the cut live under the BeastStage324 light.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\compositing\types\utilities\matrix

### L0506-0301 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\compositing\types\utilities\matrix\transform_direction.md`
- **Gist:** Compositor page that includes the geometry-nodes Transform Direction node: a matrix applied to a direction vector.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender modeling, node or shading tooling; effects are non-mesh emitters and nothing is uploaded.
- **Check:** —

### L0506-0302 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\compositing\types\utilities\matrix\transpose_matrix.md`
- **Gist:** Compositor page that includes the geometry-nodes Transpose Matrix node.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender modeling, node or shading tooling; effects are non-mesh emitters and nothing is uploaded.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\editors\3dview\animation

### L0506-0303 · B1, K-01
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\editors\3dview\animation\world_space_animation_copy_paste.md`
- **Gist:** Copies animation between objects or bones in world space so the motion looks identical under different parents; pasting keys every frame.
- **Verdict:** REFERENCE
- **Applies to:** BeastChoreography324 `C.MaceCF` (C7 §2.9)
- **How:** World-space copy is what the mace release does without baking: at τ 1.80 the mace's arena pose is captured once (`A.spider.maceAt = Ev.full(tr).spider.parts[3] * rig.mace.rel`) and held as a constant, so it stands in the sand exactly where it was released; nothing is re-keyed per frame.
- **Check:** QA-ANI-05, QA-VIS

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\editors\3dview\navigate

### L0506-0304 · S00–S09
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\editors\3dview\navigate\camera_view.md`
- **Gist:** How to view and place the active camera; cameras bound to frames create cuts, and a mirrored view helps check balance.
- **Verdict:** REFERENCE
- **Applies to:** BeastChoreography324 `C.Shot`; C1
- **How:** Frame-bound camera switching is why cuts must be integer-frame events: every 324 cut (0.30, 2.60, 4.40, 6.60, 8.75, 9.55, 10.55, 11.75, 14.60) is selected by `C.Shot(t)` with no cross-cut interpolation. Proposal for C1 review: judge S04's splash balance once mirrored.
- **Check:** QA-CAM-01

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\editors\preferences

### L0506-0305 · K-05, K-06
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\editors\preferences\animation.md`
- **Gist:** Animation preferences: default keyed channels, insert-only-needed, visual keying of constrained results, and default interpolation and handles for new keys.
- **Verdict:** REFERENCE
- **Applies to:** BeastChoreography324 constraints; brief §9.6
- **How:** Visual keying (baking constraint results) is exactly what 324 avoids: plant, hand, strike and look are solved live after the layers, so when the foe is 0.8–2.0 scale the K-05 knuckles and the K-06 chest witness still land within 0.2. A baked pose would miss them at every scale but one.
- **Check:** QA-ANI-10

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\grease_pencil\modes\draw\tools

### L0506-0306 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\grease_pencil\modes\draw\tools\arc.md`
- **Gist:** Grease Pencil drawing tool that creates arc strokes with a chosen brush, subdivisions and thickness profile.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — 2D drawing or line-art tooling; comic treatment is forbidden (rule 1.2.8) and nothing is drawn.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\modeling\curves\properties

### L0506-0307 · S03, S06
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\modeling\curves\properties\path_animation.md`
- **Gist:** Path animation moves children along a curve by a keyable evaluation-time value, with optional clamping at the ends and follow rotation.
- **Verdict:** REFERENCE
- **Applies to:** BeastFX324 prop tracks (C7 §4.2)
- **How:** Path evaluation with clamping is the prop track model: a `ballistic` or `keys` path is evaluated from τ, and the optional `floor = 0` clamps the lowest point to the sand and stops the rock there (Blender's Clamp). No Follow rotation: rocks spin by authored angle-axis turns.
- **Check:** QA-ANI-14, QA-FPS-03

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\modeling\geometry_nodes\curve\primitives

### L0506-0308 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\modeling\geometry_nodes\curve\primitives\arc.md`
- **Gist:** Geometry-nodes primitive that builds a poly-spline arc from a radius and angles or from three points.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender modeling, node or shading tooling; effects are non-mesh emitters and nothing is uploaded.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\modeling\geometry_nodes\input\scene

### L0506-0309 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\modeling\geometry_nodes\input\scene\active_camera.md`
- **Gist:** Geometry-nodes input that outputs the scene's active camera object.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0298, which carries the content; Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

### L0506-0310 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\modeling\geometry_nodes\input\scene\camera_info.md`
- **Gist:** Geometry-nodes input that outputs a camera's projection matrix, focal length, sensor size, shift, clipping and orthographic settings.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0299, which carries the content; Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\modeling\geometry_nodes\utilities\matrix

### L0506-0311 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\modeling\geometry_nodes\utilities\matrix\transform_direction.md`
- **Gist:** Geometry-nodes utility that multiplies a direction vector by a transformation matrix.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0301, which carries the content; Blender modeling, node or shading tooling; effects are non-mesh emitters and nothing is uploaded.
- **Check:** —

### L0506-0312 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\modeling\geometry_nodes\utilities\matrix\transpose_matrix.md`
- **Gist:** Geometry-nodes utility that flips a matrix over its diagonal.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0302, which carries the content; Blender modeling, node or shading tooling; effects are non-mesh emitters and nothing is uploaded.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\movie_clip\tracking\clip\sidebar\track

### L0506-0313 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\movie_clip\tracking\clip\sidebar\track\camera.md`
- **Gist:** Settings of the physical camera that shot tracked footage: sensor width, pixel aspect, focal length, optical centre and distortion model.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — tracked-camera data for footage; no footage is matched.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render

### L0506-0314 · S00–S09
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\cameras.md`
- **Gist:** Camera settings: focal length or field of view, sensor fit, shift, clipping, depth of field, safe areas with centre-cut, background images and composition guides.
- **Verdict:** REFERENCE
- **Applies to:** BeastChoreography324 lens data; C1
- **How:** Roblox FieldOfView is vertical, like Blender's Vertical sensor fit; a reference lens converts as vfov = 2·atan(h/2f). Proposal for C8: QA-CAM-05 also runs inside the 4:3 centre cut, and S04's splash thirds (QA-CAM-10) are checked at 16:9, 4:3, 21:9 and 19.5:9.
- **Check:** QA-CAM-05, QA-CAM-10

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\cycles\object_settings

### L0506-0315 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\cycles\object_settings\cameras.md`
- **Gist:** Cycles panoramic camera projections: equirectangular, central cylindrical, cubemap face, fisheye and mirror ball.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\cycles\osl

### L0506-0316 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\cycles\osl\camera.md`
- **Gist:** Cycles custom cameras written as OSL shaders that turn a sensor position into a ray.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — offline rendering or compositing; Roblox renders the cut live under the BeastStage324 light.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\cycles\render_settings

### L0506-0317 · S03–S06
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\cycles\render_settings\motion_blur.md`
- **Gist:** Render motion blur integrates movement over a shutter interval measured in frames and placed before, around or after each frame.
- **Verdict:** REFERENCE
- **Applies to:** BeastFX324; C4 §4.9
- **How:** Roblox renders no motion blur, and 324 adds no limb smear (C4 §4.9: a ribbon would cover the held contact). Speed is told by VelocityParallel streaks and crescents (sparkSand, wakeCres, roarGrains) whose life is in τ-seconds, so they look the same at 30, 60 and 144 Hz and freeze with the slow motion.
- **Check:** QA-VFX-03

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\eevee\render_settings

### L0506-0318 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\eevee\render_settings\motion_blur.md`
- **Gist:** EEVEE motion-blur settings: shutter position and time, background bleeding bias, maximum blur and accumulation steps.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0317: the same motion-blur setting for the other render engine.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\freestyle\view_layer\line_style\modifiers\alpha

### L0506-0319 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\freestyle\view_layer\line_style\modifiers\alpha\distance_from_camera.md`
- **Gist:** Freestyle alpha-modifier page that includes the shared distance-from-camera description.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Freestyle line art draws comic outlines; rule 1.2.8 forbids comic treatment, and nothing is rendered in Blender.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\freestyle\view_layer\line_style\modifiers\color

### L0506-0320 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\freestyle\view_layer\line_style\modifiers\color\distance_from_camera.md`
- **Gist:** Freestyle modifier that maps a stroke's distance from the camera onto a property range.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0319, which carries the content; 2D drawing or line-art tooling; comic treatment is forbidden (rule 1.2.8) and nothing is drawn.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\freestyle\view_layer\line_style\modifiers\thickness

### L0506-0321 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\freestyle\view_layer\line_style\modifiers\thickness\distance_from_camera.md`
- **Gist:** Freestyle thickness-modifier page that includes the shared distance-from-camera description.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0319, which carries the content; 2D drawing or line-art tooling; comic treatment is forbidden (rule 1.2.8) and nothing is drawn.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\output

### L0506-0322 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\output\animation.md`
- **Gist:** Rendering animations to disk, straight to video or as frame sequences assembled later in the sequencer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — offline render output settings; evidence comes from Play recordings and Edit captures (C8 §7).
- **Check:** —

### L0506-0323 · global
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\output\animation_player.md`
- **Gist:** Blender's player previews rendered frames at a chosen rate, with frame stepping, ping-pong and horizontal or vertical flipping for fresh eyes.
- **Verdict:** REFERENCE
- **Applies to:** C8 review; QA-VIS
- **How:** Proposal for C8 review: play each 10 fps filmstrip (W1, W2, W3) once normally and once flipped horizontally to catch arc and pose errors the eye has adapted to; screen direction (QA-CAM-06) is judged unflipped; step K-05 and K-06 frame by frame at 60 fps.
- **Check:** QA-VIS

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\shader_nodes\input

### L0506-0324 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\render\shader_nodes\input\camera_data.md`
- **Gist:** Shader node giving the view vector, Z depth and distance from the camera to the shading point.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\scene_layout\object\editing

### L0506-0325 · global
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\scene_layout\object\editing\animation.md`
- **Gist:** Converts rotation animation between rotation modes while keeping the evaluated orientation, optionally keying every frame; interpolation may change afterwards.
- **Verdict:** REFERENCE
- **Applies to:** BeastChoreography324; C2, C7
- **How:** Rotation-mode conversion is the classic pop: the same three angles interpolate differently once the order changes. 324 keeps angles only in authoring tables, converts each key once to a quaternion in the documented order and slerps between keys; no Euler is interpolated at runtime.
- **Check:** QA-ANI-01, QA-ANI-02

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\sculpt_paint\sculpting\brushes

### L0506-0326 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\sculpt_paint\sculpting\brushes\pose.md`
- **Gist:** Sculpt brush that bends mesh regions like a rig, with rotate, scale or squash modes and IK segments.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — a sculpting tool; no new mesh is authored (the set is the 281 kit, rule 1.2.3).
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\video_editing\setup

### L0506-0327 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Manual\video_editing\setup\directory_structure.md`
- **Gist:** Advice to keep a video project's footage, audio and project files in one numbered folder tree so nothing goes missing.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Production Reference\Routes

### L0506-0328 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Routes\Animation and Timing.md`
- **Gist:** Route page listing manual sections on animation, actions, keyframes, graph editor, dope sheet, NLA and timeline.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — an index page; its relevant targets have their own entries in this ledger.
- **Check:** —

### L0506-0329 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Production Reference\Routes\Camera and Scene Layout.md`
- **Gist:** Route page listing manual sections on cameras, scenes, objects and the 3D viewport.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — an index page; its relevant targets have their own entries in this ledger.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Python API Reference\Subjects

### L0506-0330 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Subjects\Animation and Rigging.md`
- **Gist:** Subject index of Blender animation and rigging API types with one-line descriptions and member counts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — an index page; its relevant targets have their own entries in this ledger.
- **Check:** —

### L0506-0331 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Subjects\Rendering Camera and Lighting.md`
- **Gist:** Subject index of Blender rendering, camera and lighting API types with descriptions and member counts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — an index page; its relevant targets have their own entries in this ledger.
- **Check:** —

## 05 Models and Materials\Motion Atlas\Blender Python API Reference\Types

### L0506-0332 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\ActionKeyframeStrip.md`
- **Gist:** Blender 4.4 layered-action strip holding a bag of F-curves per action slot, with lookup and key-insert functions.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — video-sequencer editing; the cut is assembled live by `C.Shot(t)`, not edited from clips.
- **Check:** —

### L0506-0333 · K-05, K-06
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\ActionPoseMarkers.md`
- **Gist:** An action's own markers, used to label poses or moments inside that action rather than on the scene timeline.
- **Verdict:** REFERENCE
- **Applies to:** BeastData324 clip metadata; C3
- **How:** Treat each library clip's contact frame as a clip-local marker and solve the layer's `from` so it lands on its event: from = contact − ∫(event τ − τ0)·speed. A HitPack323 reaction started at K-06 thus meets τ 7.3375 exactly; the strike constraint refines the witness.
- **Check:** QA-ANI-18

### L0506-0334 · global
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\AnimData.md`
- **Gist:** An ID's animation container: active action, NLA tracks, the action's blend type and influence, extrapolation past its range, and drivers.
- **Verdict:** REFERENCE
- **Applies to:** BeastChoreography324 layer modes; C7
- **How:** Blend types map onto the layer stack: REPLACE = `override`, COMBINE (quaternion maths) = `additive`. Proposal for C7: a clip sampled past its last frame holds that frame through its blendOut (Hold Forward), so the foe's Downed pose does not snap back after 10.20.
- **Check:** QA-ANI-16

### L0506-0335 · S04
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\AnimDataDrivers.md`
- **Gist:** The collection of driver curves through which expressions compute a property every frame from other values.
- **Verdict:** REFERENCE
- **Applies to:** BeastFX324, BeastChoreography324 drivers; C4 §1.5, C5 R-D8
- **How:** 324's drivers: particle TimeScale = clamp(C.Rate(t), 0.05, 1), stream Rate × TimeScale if G1 shows emission does not slow, and the optional EQ gains driven by the rate. Speed-driven values come from analytic positions over a fixed Δτ, never from per-frame displacement.
- **Check:** QA-FPS-02, QA-VFX-03

### L0506-0336 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\AnimViz.md`
- **Gist:** Container of motion-visualisation settings; it holds the motion-path settings.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0296, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

### L0506-0337 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\AnimVizMotionPaths.md`
- **Gist:** Motion-path settings: display type and calculation range, head or tail point, frame step and numbers, keyframe highlighting and camera-space baking.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0296, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

### L0506-0338 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\BlendDataCameras.md`
- **Gist:** The blend file's camera collection, with functions to add, remove and tag camera data-blocks.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

### L0506-0339 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\BoidRuleFight.md`
- **Gist:** Boid particle rule that makes flock members attack others within a distance and flee to another distance.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender boid fight rules simulate flocks; the clash is authored choreography (K-05, K-06), not a simulation.
- **Check:** —

### L0506-0340 · S04, S05
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\Camera.md`
- **Gist:** The camera data-block API: lens and sensor, sensor fit, horizontal and vertical angles, clipping, shift, depth of field, safe areas, guides and panoramic types.
- **Verdict:** REFERENCE
- **Applies to:** BeastChoreography324; C1
- **How:** Roblox FieldOfView equals Blender's vertical angle. Roblox has no lens shift, so the S04 splash places Battle Beast lower-left and the foe upper-right by aim offsets, and no adjustable clip start, one reason QA-CAM-04 keeps 0.6 studs to the set and 0.5 to actors.
- **Check:** QA-CAM-04, QA-CAM-10

### L0506-0341 · S04
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\CameraBackgroundImage.md`
- **Gist:** Reference images or clips shown behind or over the camera view, with opacity, fit method, offset, scale, rotation and flips.
- **Verdict:** REFERENCE
- **Applies to:** C6, C8 review
- **How:** Roblox has no camera underlay, and the comic splash exists only as a description. Proposal for C8: overlay a composition guide (thirds, the sun 14° under the lens axis, the fist gap) on the S04 stills at 8.10–8.40 instead of an image; frame-receipt shots get a 50 % reference overlay.
- **Check:** QA-CAM-10, QA-VIS

### L0506-0342 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\CameraBackgroundImages.md`
- **Gist:** Collection API to add, remove or clear a camera's background images.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0341: the collection of the same background images.
- **Check:** —

### L0506-0343 · S04, S08, S09
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\CameraDOFSettings.md`
- **Gist:** Camera depth-of-field settings: focus object or bone, focus distance, f-stop, aperture blades, rotation and anamorphic ratio.
- **Verdict:** REFERENCE
- **Applies to:** BeastDirector324 `BeastFocus324`; C1, C4 §3.7
- **How:** Roblox's DepthOfField has no focus object, so any shot with DOF writes FocusDistance = |camera − witness| every frame. C1 keeps DOF off in S01–S04 (the splash is sharp edge to edge); C4 caps FarIntensity ≤ 0.3, NearIntensity 0, and no contact witness is blurred on its contact frame.
- **Check:** QA-VIS

### L0506-0344 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\CameraSolverConstraint.md`
- **Gist:** API type of the constraint that locks an object to the reconstructed camera motion of a tracked clip.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0295, which carries the content; motion tracking of real footage; 324 matches no footage and every lens is authored in C1.
- **Check:** —

### L0506-0345 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\CameraStereoData.md`
- **Gist:** Stereoscopic camera settings: convergence mode and distance, interocular distance, spherical stereo and pole merging.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — offline rendering or compositing; Roblox renders the cut live under the BeastStage324 light.
- **Check:** —

### L0506-0346 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\CompositorNodeLensdist.md`
- **Gist:** API type of the compositor lens-distortion node, with projector, jitter and fit options.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0300, which carries the content; offline rendering or compositing; Roblox renders the cut live under the BeastStage324 light.
- **Check:** —

### L0506-0347 · global
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\FCurveKeyframePoints.md`
- **Gist:** Collection API for an F-curve's keys: insert, add, remove, clear, sort chronologically, remove duplicates and recalculate handles.
- **Verdict:** REFERENCE
- **Applies to:** BeastChoreography324 `C.Validate` (C7 §2.11)
- **How:** Proposal for the validator: every keys table (root, layer, camera, aim, fov, prop path) is strictly increasing in its clock with no duplicate times, which would be zero-length jumps; tangents are recomputed after any edit, as Blender sorts and recalculates handles.
- **Check:** QA-CON-02

### L0506-0348 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\FunctionNodeTransformDirection.md`
- **Gist:** API type of the geometry-nodes Transform Direction node.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0301, which carries the content; Blender modeling, node or shading tooling; effects are non-mesh emitters and nothing is uploaded.
- **Check:** —

### L0506-0349 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\FunctionNodeTransposeMatrix.md`
- **Gist:** API type of the geometry-nodes Transpose Matrix node.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0302, which carries the content; Blender modeling, node or shading tooling; effects are non-mesh emitters and nothing is uploaded.
- **Check:** —

### L0506-0350 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\GeometryNodeCurveArc.md`
- **Gist:** API type of the geometry-nodes Arc primitive, with radius or three-point mode.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0308, which carries the content; Blender modeling, node or shading tooling; effects are non-mesh emitters and nothing is uploaded.
- **Check:** —

### L0506-0351 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\GeometryNodeInputActiveCamera.md`
- **Gist:** API type of the geometry-nodes input that returns the scene's active camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0298, which carries the content; Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

### L0506-0352 · global
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\Keyframe.md`
- **Gist:** A Bézier keyframe: handle types, per-segment interpolation (constant, linear, Bézier, eased curves, overshooting back/bounce/elastic), easing side and key type.
- **Verdict:** REFERENCE
- **Applies to:** BeastChoreography324 eases; C7
- **How:** Proposal for C7: `in`/`out` are cubic, `smooth` is smootherstep (as the rate ramps), `hold` is constant; no overshooting eases. Clamp tangents at local extrema, like Auto Clamped handles, so planted feet cannot dip into the sand (QA-ANI-07) and camera paths cannot overshoot a key.
- **Check:** QA-ANI-07, QA-CAM-02

### L0506-0353 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\LineStyleAlphaModifier_DistanceFromCamera.md`
- **Gist:** API type of the Freestyle alpha modifier driven by distance from the camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0319, which carries the content; 2D drawing or line-art tooling; comic treatment is forbidden (rule 1.2.8) and nothing is drawn.
- **Check:** —

### L0506-0354 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\LineStyleColorModifier_DistanceFromCamera.md`
- **Gist:** API type of the Freestyle colour modifier driven by distance from the camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0319, which carries the content; 2D drawing or line-art tooling; comic treatment is forbidden (rule 1.2.8) and nothing is drawn.
- **Check:** —

### L0506-0355 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\LineStyleThicknessModifier_DistanceFromCamera.md`
- **Gist:** API type of the Freestyle thickness modifier driven by distance from the camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0319, which carries the content; 2D drawing or line-art tooling; comic treatment is forbidden (rule 1.2.8) and nothing is drawn.
- **Check:** —

### L0506-0356 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\MotionPath.md`
- **Gist:** A cached list of an element's world-space positions per frame, with range, colours, thickness and line options.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0296, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

### L0506-0357 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\MotionPathVert.md`
- **Gist:** One cached point of a motion path, with its location and selection state.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0296, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

### L0506-0358 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\MovieReconstructedCamera.md`
- **Gist:** A camera solved from tracking for one frame: frame number, world matrix and reconstruction error.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — motion tracking of real footage; 324 matches no footage and every lens is authored in C1.
- **Check:** —

### L0506-0359 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\MovieTrackingCamera.md`
- **Gist:** Tracking-camera intrinsics API: distortion models and coefficients, sensor width, focal length in mm or pixels, optical centre and pixel aspect.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0313, which carries the content; motion tracking of real footage; 324 matches no footage and every lens is authored in C1.
- **Check:** —

### L0506-0360 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\MovieTrackingReconstructedCameras.md`
- **Gist:** Collection of solved tracking cameras, with lookup and an interpolated matrix by frame.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0358, which carries the content; motion tracking of real footage; 324 matches no footage and every lens is authored in C1.
- **Check:** —

### L0506-0361 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\NodeSocketVectorDirection.md`
- **Gist:** Node socket type for a 3D direction vector with a default value.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender modeling, node or shading tooling; effects are non-mesh emitters and nothing is uploaded.
- **Check:** —

### L0506-0362 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\NodeTreeInterfaceSocketVectorDirection.md`
- **Gist:** Node-group interface socket for a direction vector, with subtype, default and value limits.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0361, which carries the content; Blender modeling, node or shading tooling; effects are non-mesh emitters and nothing is uploaded.
- **Check:** —

### L0506-0363 · global
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\Pose.md`
- **Gist:** An armature's pose: per-bone channels, IK solver settings, X-mirror options, and functions to apply or blend an action's pose at a chosen time.
- **Verdict:** REFERENCE
- **Applies to:** BeastChoreography324 pose table; brief §9.5
- **How:** The R6 equivalent is the six-joint table (Root, Neck, Right, Left, RLeg, LLeg) handed to `actor:Pose()` each frame. Blending an action's pose at a time with a factor is a `clip` layer with a weight; no IK solver runs: rigid limbs are aimed by plant, hand and strike constraints.
- **Check:** QA-ANI-01

### L0506-0364 · B3, B7
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\PoseBone.md`
- **Gist:** One bone's pose channel: location, rotation in quaternion, Euler or axis-angle modes, IK locks, limits and stiffness, and final matrices after constraints.
- **Verdict:** REFERENCE
- **Applies to:** BeastChoreography324; C2; rule 1.2.7
- **How:** Quaternion pose channels match ours. Proposal for C2/C7: per-joint limits written the way Blender writes IK limits, e.g. hip roll ≤ 20° whenever the root is low (`BB_LOAD` 5.85–6.20, `BB_FERAL_LAND` 10.70), the owner's crouch standard (thigh tucked, no splits).
- **Check:** QA-ANI-08, QA-ANI-09

### L0506-0365 · K-01, K-05, K-06
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\PoseBoneConstraints.md`
- **Gist:** A bone's ordered constraint stack, with functions to add, remove, copy and reorder constraints.
- **Verdict:** REFERENCE
- **Applies to:** BeastChoreography324 constraint order; C7
- **How:** Order matters as in Blender's stack: constraints run after all layers as plant → hand → strike → look. Proposal for C7: look is Neck-only inside the strike windows (K-05, K-06) and the mace-head hand plant (K-01, 1.43–1.80), so it cannot move a solved witness.
- **Check:** QA-ANI-10, QA-ANI-05

### L0506-0366 · S03–S05
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\RetimingKey.md`
- **Gist:** A sequencer key that ties a strip frame to a timeline frame; moving keys changes playback speed between them.
- **Verdict:** REFERENCE
- **Applies to:** BeastChoreography324 `C.Tau` (C7 §2.3); brief §8.2
- **How:** τ(t) is a retiming curve: rate 1 to 6.40, smootherstep to 0.1 by 6.60, 0.1 to 8.50, back to 1 by 8.75, then holds of 3 and 4 frames at 9.00 and 9.30, with no catch-up (τ = t − 2.0292 after 9.3667). Cuts, audio, subtitles, fade and shake keep real t.
- **Check:** QA-FPS-02, QA-CON-02

### L0506-0367 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\RetimingKeys.md`
- **Gist:** Collection API to add retiming keys to a strip or reset them.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0366: the collection of the same retiming keys.
- **Check:** —

### L0506-0368 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\ScriptDirectory.md`
- **Gist:** An extra Python script directory with a name and a path laid out like Blender's own script folders.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

### L0506-0369 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\ScriptDirectoryCollection.md`
- **Gist:** Collection API to add or remove extra Python script directories.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0368, which carries the content; Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

### L0506-0370 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\ShaderNodeCameraData.md`
- **Gist:** API type of the shader node that returns view vector, depth and distance from the camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0324, which carries the content; Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

### L0506-0371 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\TextureNodeCompose.md`
- **Gist:** Legacy texture node that composes a colour from separate channels.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender modeling, node or shading tooling; effects are non-mesh emitters and nothing is uploaded.
- **Check:** —

### L0506-0372 · —
- **Path:** `05 Models and Materials\Motion Atlas\Blender Python API Reference\Types\TextureNodeDecompose.md`
- **Gist:** Legacy texture node that splits a colour into separate channels.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0371, which carries the content; Blender modeling, node or shading tooling; effects are non-mesh emitters and nothing is uploaded.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Subjects

### L0506-0373 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Subjects\Animation and Rigging.md`
- **Gist:** Route page listing the member archive's animation and rigging types with symbol counts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — an index page; its relevant targets have their own entries in this ledger.
- **Check:** —

### L0506-0374 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Subjects\Rendering Camera and Lighting.md`
- **Gist:** Route page listing the member archive's rendering, camera and lighting types with symbol counts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — an index page; its relevant targets have their own entries in this ledger.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Action

### L0506-0375 · K-05, K-06
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Action\function-flip_with_pose.md`
- **Gist:** Mirrors a whole action across the X axis, using a reference armature to pair left and right bones.
- **Verdict:** REFERENCE
- **Applies to:** BeastChoreography324 clip `mirror`; C2, C3
- **How:** The spec's `mirror` flag does this for R6. Proposal for C2/C3: mirror only when the side truly changes: Battle Beast's left fist leads K-05 and his right fist lands K-06; the foe's right fist is forward in the dive. Witnesses (`fist_L`, `fist_R`) stay named by the real side.
- **Check:** QA-ANI-10

### L0506-0376 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Action\property-pose_markers.md`
- **Gist:** An action's collection of pose markers, used to label poses inside it.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0333: the same pose markers seen from the Action.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\AdjustmentStrip

### L0506-0377 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\AdjustmentStrip\property-animation_offset_end.md`
- **Gist:** Sequencer adjustment-strip property that trims frames from the end of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — video-sequencer editing; the cut is assembled live by `C.Shot(t)`, not edited from clips.
- **Check:** —

### L0506-0378 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\AdjustmentStrip\property-animation_offset_start.md`
- **Gist:** Sequencer adjustment-strip property that trims frames from the start of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0377, which carries the content; video-sequencer editing; the cut is assembled live by `C.Shot(t)`, not edited from clips.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\AnimVizMotionPaths

### L0506-0379 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\AnimVizMotionPaths\property-has_motion_paths.md`
- **Gist:** Read-only flag telling whether any bone motion paths need recalculating.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0296, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

### L0506-0380 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\AnimVizMotionPaths\property-show_keyframe_action_all.md`
- **Gist:** Motion-path option that searches the whole action for keyframes to mark instead of the bone's own group.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0296, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

### L0506-0381 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\AnimVizMotionPaths\property-show_keyframe_highlight.md`
- **Gist:** Motion-path option that emphasises where keyframes sit along the path.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0296, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

### L0506-0382 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\AnimVizMotionPaths\property-show_keyframe_numbers.md`
- **Gist:** Motion-path option that prints frame numbers beside keyframes on the path.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0296, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

### L0506-0383 · S02–S05
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\AnimVizMotionPaths\property-use_camera_space_bake.md`
- **Gist:** Bakes motion-path points into the active camera's screen space; the result only holds for that camera, not across marker-bound switches.
- **Verdict:** REFERENCE
- **Applies to:** BeastUltPreview324 (QA324); C1, C8
- **How:** Proposal for C8: per shot, project the key arcs onto the screen at the shot's own lens and report their direction, so QA-CAM-06 is numeric: Battle Beast travels left → right and the foe right → left from S02 to S05. As in Blender, a screen-space path holds only inside one shot.
- **Check:** QA-CAM-06

## 05 Models and Materials\Capability Library\Blender Members\Types\AnimViz

### L0506-0384 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\AnimViz\property-motion_path.md`
- **Gist:** Pointer from the motion-visualisation settings to their motion-path settings.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0296, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Armature

### L0506-0385 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Armature\property-animation_data.md`
- **Gist:** Pointer from an armature data-block to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

### L0506-0386 · global
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Armature\property-pose_position.md`
- **Gist:** Shows an armature either in its rest (binding) pose or in its posed state.
- **Verdict:** REFERENCE
- **Applies to:** BeastUltPreview324 (QA324) rest test; brief §9.5
- **How:** Proposal for C7/C8: before choreography, with every joint key zero and the root at standing height, `actor:Pose()` must reproduce the rest pose of both doubles exactly; then one ±30° step per joint axis confirms the §9.5 sign table.
- **Check:** QA-ANI-01

## 05 Models and Materials\Capability Library\Blender Members\Types\AssetShelf

### L0506-0387 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\AssetShelf\property-search_filter.md`
- **Gist:** Text filter that narrows the assets shown in an asset shelf by name.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\BlendData

### L0506-0388 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\BlendData\property-cameras.md`
- **Gist:** The blend file's collection of camera data-blocks.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0338, which carries the content; Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Bone

### L0506-0389 · K-01, K-05, K-06
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Bone\function-convert_local_to_pose.md`
- **Gist:** Converts a bone matrix between local and pose space using caller-supplied rest and parent matrices, honouring inherit-scale and local-location options.
- **Verdict:** REFERENCE
- **Applies to:** BeastChoreography324 constraint solvers
- **How:** The solvers need this change of space: a world target (sole, palm, `maceHead`, fist) is brought into the joint frame through Part0 · C0 before aiming, and written back through C0rot⁻¹ · pose · C0rot. Proposal for C7: one shared, tested conversion for plant, hand, strike and look.
- **Check:** QA-ANI-10, QA-ANI-05

## 05 Models and Materials\Capability Library\Blender Members\Types\BrushGpencilSettings

### L0506-0390 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\BrushGpencilSettings\property-fill_direction.md`
- **Gist:** Grease Pencil fill-brush option that fills either the enclosed area or its inverse.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — 2D drawing or line-art tooling; comic treatment is forbidden (rule 1.2.8) and nothing is drawn.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Brush

### L0506-0391 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Brush\property-grad_spacing.md`
- **Gist:** Brush option setting how far a stroke travels before its colour gradient repeats.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — a sculpting tool; no new mesh is authored (the set is the 281 kit, rule 1.2.3).
- **Check:** —

### L0506-0392 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Brush\property-pose_deform_type.md`
- **Gist:** Pose-brush deformation type: rotate and twist, scale and translate, or squash and stretch.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0326, which carries the content; a sculpting tool; no new mesh is authored (the set is the 281 kit, rule 1.2.3).
- **Check:** —

### L0506-0393 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Brush\property-pose_ik_segments.md`
- **Gist:** Number of IK chain segments the sculpt pose brush uses to bend the mesh.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0326, which carries the content; a sculpting tool; no new mesh is authored (the set is the 281 kit, rule 1.2.3).
- **Check:** —

### L0506-0394 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Brush\property-pose_offset.md`
- **Gist:** Offset of the sculpt pose brush's origin relative to the brush radius.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0326, which carries the content; a sculpting tool; no new mesh is authored (the set is the 281 kit, rule 1.2.3).
- **Check:** —

### L0506-0395 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Brush\property-pose_origin_type.md`
- **Gist:** How the sculpt pose brush finds the rotation origins of its segments.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0326, which carries the content; a sculpting tool; no new mesh is authored (the set is the 281 kit, rule 1.2.3).
- **Check:** —

### L0506-0396 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Brush\property-pose_smooth_iterations.md`
- **Gist:** Smoothing passes applied to the sculpt pose brush's per-vertex weights.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0326, which carries the content; a sculpting tool; no new mesh is authored (the set is the 281 kit, rule 1.2.3).
- **Check:** —

### L0506-0397 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Brush\property-spacing.md`
- **Gist:** Distance between brush daubs as a percentage of the brush diameter.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0391, which carries the content; a sculpting tool; no new mesh is authored (the set is the 281 kit, rule 1.2.3).
- **Check:** —

### L0506-0398 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Brush\property-use_grab_silhouette.md`
- **Gist:** Grab-brush option that tries to auto-mask the object's silhouette.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — a sculpting tool; no new mesh is authored (the set is the 281 kit, rule 1.2.3).
- **Check:** —

### L0506-0399 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Brush\property-use_pose_ik_anchored.md`
- **Gist:** Keeps the last segment of the sculpt pose brush's IK chain fixed in place.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0326, which carries the content; a sculpting tool; no new mesh is authored (the set is the 281 kit, rule 1.2.3).
- **Check:** —

### L0506-0400 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Brush\property-use_pose_lock_rotation.md`
- **Gist:** Stops the sculpt pose brush rotating segments while in scale mode.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0326, which carries the content; a sculpting tool; no new mesh is authored (the set is the 281 kit, rule 1.2.3).
- **Check:** —

### L0506-0401 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Brush\property-use_pressure_spacing.md`
- **Gist:** Makes brush spacing follow tablet pressure.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0391, which carries the content; a sculpting tool; no new mesh is authored (the set is the 281 kit, rule 1.2.3).
- **Check:** —

### L0506-0402 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Brush\property-use_scene_spacing.md`
- **Gist:** Measures brush spacing in view space or in scene space at the stroke location.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0391, which carries the content; a sculpting tool; no new mesh is authored (the set is the 281 kit, rule 1.2.3).
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\CacheFile

### L0506-0403 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\CacheFile\property-animation_data.md`
- **Gist:** Pointer from a cache-file data-block to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0385, which carries the content; Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\CameraBackgroundImage

### L0506-0404 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\CameraBackgroundImage\property-use_camera_clip.md`
- **Gist:** Background-image option that shows the movie clip of the active scene camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Camera

### L0506-0405 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Camera\property-animation_data.md`
- **Gist:** Pointer from a camera data-block to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0385, which carries the content; Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

### L0506-0406 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Camera\property-fisheye_lens.md`
- **Gist:** Focal length in millimetres of the fisheye panoramic lens.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0315, which carries the content; Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

### L0506-0407 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Camera\property-lens.md`
- **Gist:** Perspective focal length in millimetres, 50 by default.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0314, which carries the content; Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

### L0506-0408 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Camera\property-lens_unit.md`
- **Gist:** Whether the lens is edited in millimetres or as a field-of-view angle in the interface.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0314, which carries the content; Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\CompositorNodeMask

### L0506-0409 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\CompositorNodeMask\property-motion_blur_samples.md`
- **Gist:** Number of motion-blur samples used by the compositor's mask node.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — offline rendering or compositing; Roblox renders the cut live under the BeastStage324 light.
- **Check:** —

### L0506-0410 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\CompositorNodeMask\property-motion_blur_shutter.md`
- **Gist:** Mask-node motion-blur exposure expressed as a factor of the frame rate.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0409, which carries the content; offline rendering or compositing; Roblox renders the cut live under the BeastStage324 light.
- **Check:** —

### L0506-0411 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\CompositorNodeMask\property-use_motion_blur.md`
- **Gist:** Enables multi-sampled motion blur on the compositor's mask node.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0409, which carries the content; offline rendering or compositing; Roblox renders the cut live under the BeastStage324 light.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\CompositorNodePlaneTrackDeform

### L0506-0412 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\CompositorNodePlaneTrackDeform\property-motion_blur_samples.md`
- **Gist:** Number of motion-blur samples on the plane-track deform node.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0409, which carries the content; offline rendering or compositing; Roblox renders the cut live under the BeastStage324 light.
- **Check:** —

### L0506-0413 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\CompositorNodePlaneTrackDeform\property-motion_blur_shutter.md`
- **Gist:** Plane-track deform node's motion-blur exposure as a factor of the frame rate.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0410, which carries the content; offline rendering or compositing; Roblox renders the cut live under the BeastStage324 light.
- **Check:** —

### L0506-0414 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\CompositorNodePlaneTrackDeform\property-use_motion_blur.md`
- **Gist:** Enables multi-sampled motion blur on the plane-track deform node.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0411, which carries the content; offline rendering or compositing; Roblox renders the cut live under the BeastStage324 light.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Curve

### L0506-0415 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Curve\property-animation_data.md`
- **Gist:** Pointer from a curve data-block to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0385, which carries the content; Blender modeling, node or shading tooling; effects are non-mesh emitters and nothing is uploaded.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Curves

### L0506-0416 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Curves\property-animation_data.md`
- **Gist:** Pointer from a hair-curves data-block to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0385, which carries the content; Blender modeling, node or shading tooling; effects are non-mesh emitters and nothing is uploaded.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\DopeSheet

### L0506-0417 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\DopeSheet\property-show_cameras.md`
- **Gist:** Dope-sheet filter that includes camera-related animation channels.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\DynamicPaintBrushSettings

### L0506-0418 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\DynamicPaintBrushSettings\property-ray_direction.md`
- **Gist:** Dynamic-paint brush option choosing the projection ray direction, canvas normal or brush normal.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — a Blender simulation; 324 dust, sand and rocks are Roblox emitters and analytic prop tracks on τ.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Event

### L0506-0419 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Event\property-direction.md`
- **Gist:** Direction of a mouse drag event: any, north, east, south or west.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ExplodeModifier

### L0506-0420 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ExplodeModifier\property-use_edge_cut.md`
- **Gist:** Explode-modifier option that cuts face edges to make cleaner mesh shrapnel.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-MESH-VFX — an exploding mesh is a mesh effect; the boom is non-mesh emitters (rule 1.2.4), and the cracked column is a prop swap.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\FCurve

### L0506-0421 · global
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FCurve\function-convert_to_keyframes.md`
- **Gist:** Turns an F-curve's raw per-frame samples back into editable keyframes with linear interpolation.
- **Verdict:** REFERENCE
- **Applies to:** BeastData324; rule 1.2.10
- **How:** Dense per-frame rows interpolate badly through fast motion. 324 stores sparse keys with eases plus clips decoded once at `new()`; only the harness samples, at 60/240 Hz. Proposal for C7: Eclipse Animator output is reduced to sparse keys, never imported as dense rows.
- **Check:** QA-ANI-16

### L0506-0422 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FCurve\property-keyframe_points.md`
- **Gist:** An F-curve's collection of user-editable keyframes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0347, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\FieldSettings

### L0506-0423 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FieldSettings\property-z_direction.md`
- **Gist:** Force-field option to act along the positive, negative or both Z directions.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — a Blender simulation; 324 dust, sand and rocks are Roblox emitters and analytic prop tracks on τ.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\FileAssetSelectIDFilter

### L0506-0424 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FileAssetSelectIDFilter\property-experimental_filter_camera.md`
- **Gist:** Asset-browser filter that shows camera data-blocks.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\FileSelectIDFilter

### L0506-0425 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FileSelectIDFilter\property-category_animation.md`
- **Gist:** File-browser filter that shows animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

### L0506-0426 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FileSelectIDFilter\property-filter_camera.md`
- **Gist:** File-browser filter that shows camera data-blocks.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0424, which carries the content; Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\FileSelectParams

### L0506-0427 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FileSelectParams\property-directory.md`
- **Gist:** Directory currently shown in Blender's file browser.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

### L0506-0428 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FileSelectParams\property-filter_search.md`
- **Gist:** Name or tag filter, with wildcards, in Blender's file browser.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\FluidDomainSettings

### L0506-0429 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FluidDomainSettings\property-cache_directory.md`
- **Gist:** Folder that stores a fluid simulation's cache files.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — a Blender simulation; 324 dust, sand and rocks are Roblox emitters and analytic prop tracks on τ.
- **Check:** —

### L0506-0430 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FluidDomainSettings\property-noise_time_anim.md`
- **Gist:** Animation time of the noise added to a fluid simulation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — a Blender simulation; 324 dust, sand and rocks are Roblox emitters and analytic prop tracks on τ.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\FollowTrackConstraint

### L0506-0431 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FollowTrackConstraint\property-camera.md`
- **Gist:** Camera to which a follow-track constraint parents tracked motion, defaulting to the scene camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — motion tracking of real footage; 324 matches no footage and every lens is authored in C1.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\FreestyleLineSet

### L0506-0432 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FreestyleLineSet\property-exclude_silhouette.md`
- **Gist:** Freestyle line-set option that excludes silhouette edges.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — 2D drawing or line-art tooling; comic treatment is forbidden (rule 1.2.8) and nothing is drawn.
- **Check:** —

### L0506-0433 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FreestyleLineSet\property-select_silhouette.md`
- **Gist:** Freestyle line-set option that selects silhouette edges between visible and hidden faces.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0432, which carries the content; 2D drawing or line-art tooling; comic treatment is forbidden (rule 1.2.8) and nothing is drawn.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\FreestyleLineStyle

### L0506-0434 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FreestyleLineStyle\property-animation_data.md`
- **Gist:** Pointer from a Freestyle line style to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0385, which carries the content; 2D drawing or line-art tooling; comic treatment is forbidden (rule 1.2.8) and nothing is drawn.
- **Check:** —

### L0506-0435 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\FreestyleLineStyle\property-texture_spacing.md`
- **Gist:** Spacing of textures along a Freestyle stroke.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — 2D drawing or line-art tooling; comic treatment is forbidden (rule 1.2.8) and nothing is drawn.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\GPencilSculptGuide

### L0506-0436 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GPencilSculptGuide\property-spacing.md`
- **Gist:** Distance between guide lines for Grease Pencil sculpting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — 2D drawing or line-art tooling; comic treatment is forbidden (rule 1.2.8) and nothing is drawn.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilFrame

### L0506-0437 · global
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilFrame\property-keyframe_type.md`
- **Gist:** Tags a Grease Pencil frame as key, breakdown, extreme, jitter (filler or baked) or generated, to classify keys visually.
- **Verdict:** REFERENCE
- **Applies to:** C2, C3 tables
- **How:** Use this vocabulary in C2/C3 tables (not in the spec): extremes at every strike peak and contact (K-05, K-06, the landings), breakdowns that set each arc between them, "generated" for constraint-solved results. Keys on every frame have no place in 324.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilLineartModifier

### L0506-0438 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilLineartModifier\property-shadow_camera_far.md`
- **Gist:** Far clipping distance of the line-art modifier's shadow camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — 2D drawing or line-art tooling; comic treatment is forbidden (rule 1.2.8) and nothing is drawn.
- **Check:** —

### L0506-0439 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilLineartModifier\property-shadow_camera_near.md`
- **Gist:** Near clipping distance of the line-art modifier's shadow camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0438, which carries the content; 2D drawing or line-art tooling; comic treatment is forbidden (rule 1.2.8) and nothing is drawn.
- **Check:** —

### L0506-0440 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilLineartModifier\property-shadow_camera_size.md`
- **Gist:** Orthographic coverage of the line-art modifier's shadow camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0438, which carries the content; 2D drawing or line-art tooling; comic treatment is forbidden (rule 1.2.8) and nothing is drawn.
- **Check:** —

### L0506-0441 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilLineartModifier\property-silhouette_filtering.md`
- **Gist:** Line-art choice between contours, group silhouettes and individual silhouettes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0438, which carries the content; 2D drawing or line-art tooling; comic treatment is forbidden (rule 1.2.8) and nothing is drawn.
- **Check:** —

### L0506-0442 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilLineartModifier\property-source_camera.md`
- **Gist:** Camera object the line-art modifier uses instead of the active camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0438, which carries the content; 2D drawing or line-art tooling; comic treatment is forbidden (rule 1.2.8) and nothing is drawn.
- **Check:** —

### L0506-0443 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilLineartModifier\property-use_custom_camera.md`
- **Gist:** Switch that makes line art use a custom camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0438, which carries the content; 2D drawing or line-art tooling; comic treatment is forbidden (rule 1.2.8) and nothing is drawn.
- **Check:** —

### L0506-0444 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilLineartModifier\property-use_invert_silhouette.md`
- **Gist:** Line-art option that selects anti-silhouette lines.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0438, which carries the content; 2D drawing or line-art tooling; comic treatment is forbidden (rule 1.2.8) and nothing is drawn.
- **Check:** —

### L0506-0445 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilLineartModifier\property-use_offset_towards_custom_camera.md`
- **Gist:** Line-art option to offset strokes toward the custom camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0438, which carries the content; 2D drawing or line-art tooling; comic treatment is forbidden (rule 1.2.8) and nothing is drawn.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilShrinkwrapModifier

### L0506-0446 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilShrinkwrapModifier\property-use_negative_direction.md`
- **Gist:** Grease Pencil shrinkwrap option letting points move in the axis's negative direction.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — 2D drawing or line-art tooling; comic treatment is forbidden (rule 1.2.8) and nothing is drawn.
- **Check:** —

### L0506-0447 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilShrinkwrapModifier\property-use_positive_direction.md`
- **Gist:** Grease Pencil shrinkwrap option letting points move in the axis's positive direction.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0446, which carries the content; 2D drawing or line-art tooling; comic treatment is forbidden (rule 1.2.8) and nothing is drawn.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\GreasePencil

### L0506-0448 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GreasePencil\property-animation_data.md`
- **Gist:** Pointer from a legacy Grease Pencil object to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0385, which carries the content; 2D drawing or line-art tooling; comic treatment is forbidden (rule 1.2.8) and nothing is drawn.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilv3

### L0506-0449 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilv3\property-animation_data.md`
- **Gist:** Pointer from a Grease Pencil v3 object to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0385, which carries the content; 2D drawing or line-art tooling; comic treatment is forbidden (rule 1.2.8) and nothing is drawn.
- **Check:** —

### L0506-0450 · B1, B3, B5–B7
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\GreasePencilv3\property-onion_keyframe_type.md`
- **Gist:** Filters which key types appear as onion-skin ghosts around the current Grease Pencil frame.
- **Verdict:** REFERENCE
- **Applies to:** BeastUltPreview324 (QA324); C8
- **How:** Proposal for C8: one onion-skin still per key action (the vault, the launch, the dive, the haymaker, the knock-down, the feral landing) made by cloning the double at 0.05 s steps (per τ-step in the slow window), transparency ≈ 0.7, in an Edit preview cleaned up in the same call.
- **Check:** QA-ANI-14, QA-VIS

## 05 Models and Materials\Capability Library\Blender Members\Types\IDOverrideLibrary

### L0506-0451 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\IDOverrideLibrary\property-hierarchy_root.md`
- **Gist:** The library-override ID at the root of the override hierarchy this ID belongs to.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

### L0506-0452 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\IDOverrideLibrary\property-is_in_hierarchy.md`
- **Gist:** Whether a library override belongs to a hierarchy or stands alone.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0451, which carries the content; Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ID

### L0506-0453 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ID\function-animation_data_clear.md`
- **Gist:** Removes all animation data from an ID.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

### L0506-0454 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ID\function-animation_data_create.md`
- **Gist:** Creates animation data on an ID type that supports it.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0453, which carries the content; Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

### L0506-0455 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ID\function-override_hierarchy_create.md`
- **Gist:** Makes an editable local override copy of a linked data-block and most of its dependencies.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0451, which carries the content; Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ImageStrip

### L0506-0456 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ImageStrip\property-animation_offset_end.md`
- **Gist:** Image-strip property that trims frames from the end of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0377, which carries the content; video-sequencer editing; the cut is assembled live by `C.Shot(t)`, not edited from clips.
- **Check:** —

### L0506-0457 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ImageStrip\property-animation_offset_start.md`
- **Gist:** Image-strip property that trims frames from the start of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0377, which carries the content; video-sequencer editing; the cut is assembled live by `C.Shot(t)`, not edited from clips.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\KeyMapItem

### L0506-0458 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\KeyMapItem\property-direction.md`
- **Gist:** Direction of a key-map drag event: any, north, east, south or west.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0419, which carries the content; Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Key

### L0506-0459 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Key\property-animation_data.md`
- **Gist:** Pointer from a shape-key block to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0385, which carries the content; Blender modeling, node or shading tooling; effects are non-mesh emitters and nothing is uploaded.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Lattice

### L0506-0460 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Lattice\property-animation_data.md`
- **Gist:** Pointer from a lattice to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0385, which carries the content; Blender modeling, node or shading tooling; effects are non-mesh emitters and nothing is uploaded.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\LightProbe

### L0506-0461 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\LightProbe\property-animation_data.md`
- **Gist:** Pointer from a light probe to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0385, which carries the content; offline rendering or compositing; Roblox renders the cut live under the BeastStage324 light.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Light

### L0506-0462 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Light\property-animation_data.md`
- **Gist:** Pointer from a light data-block to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0385, which carries the content; offline rendering or compositing; Roblox renders the cut live under the BeastStage324 light.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\MaskStrip

### L0506-0463 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MaskStrip\property-animation_offset_end.md`
- **Gist:** Mask-strip property that trims frames from the end of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0377, which carries the content; video-sequencer editing; the cut is assembled live by `C.Shot(t)`, not edited from clips.
- **Check:** —

### L0506-0464 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MaskStrip\property-animation_offset_start.md`
- **Gist:** Mask-strip property that trims frames from the start of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0377, which carries the content; video-sequencer editing; the cut is assembled live by `C.Shot(t)`, not edited from clips.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Mask

### L0506-0465 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Mask\property-animation_data.md`
- **Gist:** Pointer from a mask data-block to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0385, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Material

### L0506-0466 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Material\property-animation_data.md`
- **Gist:** Pointer from a material to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0385, which carries the content; Blender modeling, node or shading tooling; effects are non-mesh emitters and nothing is uploaded.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Mesh

### L0506-0467 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Mesh\property-animation_data.md`
- **Gist:** Pointer from a mesh data-block to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0385, which carries the content; Blender modeling, node or shading tooling; effects are non-mesh emitters and nothing is uploaded.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\MetaBall

### L0506-0468 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MetaBall\property-animation_data.md`
- **Gist:** Pointer from a metaball data-block to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0385, which carries the content; Blender modeling, node or shading tooling; effects are non-mesh emitters and nothing is uploaded.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\MetaStrip

### L0506-0469 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MetaStrip\property-animation_offset_end.md`
- **Gist:** Meta-strip property that trims frames from the end of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0377, which carries the content; video-sequencer editing; the cut is assembled live by `C.Shot(t)`, not edited from clips.
- **Check:** —

### L0506-0470 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MetaStrip\property-animation_offset_start.md`
- **Gist:** Meta-strip property that trims frames from the start of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0377, which carries the content; video-sequencer editing; the cut is assembled live by `C.Shot(t)`, not edited from clips.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\MovieClipProxy

### L0506-0471 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieClipProxy\property-directory.md`
- **Gist:** Folder where a movie clip's proxy files are stored.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — motion tracking of real footage; 324 matches no footage and every lens is authored in C1.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\MovieClipStrip

### L0506-0472 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieClipStrip\property-animation_offset_end.md`
- **Gist:** Movie-clip-strip property that trims frames from the end of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0377, which carries the content; motion tracking of real footage; 324 matches no footage and every lens is authored in C1.
- **Check:** —

### L0506-0473 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieClipStrip\property-animation_offset_start.md`
- **Gist:** Movie-clip-strip property that trims frames from the start of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0377, which carries the content; motion tracking of real footage; 324 matches no footage and every lens is authored in C1.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\MovieClip

### L0506-0474 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieClip\property-animation_data.md`
- **Gist:** Pointer from a movie clip to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0385, which carries the content; motion tracking of real footage; 324 matches no footage and every lens is authored in C1.
- **Check:** —

### L0506-0475 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieClip\property-use_proxy_custom_directory.md`
- **Gist:** Stores a clip's proxy images in a custom folder instead of beside the movie.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0471, which carries the content; motion tracking of real footage; 324 matches no footage and every lens is authored in C1.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\MovieStrip

### L0506-0476 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieStrip\property-animation_offset_end.md`
- **Gist:** Movie-strip property that trims frames from the end of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0377, which carries the content; video-sequencer editing; the cut is assembled live by `C.Shot(t)`, not edited from clips.
- **Check:** —

### L0506-0477 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieStrip\property-animation_offset_start.md`
- **Gist:** Movie-strip property that trims frames from the start of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0377, which carries the content; video-sequencer editing; the cut is assembled live by `C.Shot(t)`, not edited from clips.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingMarker

### L0506-0478 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingMarker\property-search_max.md`
- **Gist:** Corner of a tracking marker's search area, normalised and relative to the marker.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — motion tracking of real footage; 324 matches no footage and every lens is authored in C1.
- **Check:** —

### L0506-0479 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingMarker\property-search_min.md`
- **Gist:** Opposite corner of a tracking marker's search area, normalised and relative to the marker.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0478, which carries the content; motion tracking of real footage; 324 matches no footage and every lens is authored in C1.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingObject

### L0506-0480 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingObject\property-is_camera.md`
- **Gist:** Marks a tracking object as the camera being solved.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — motion tracking of real footage; 324 matches no footage and every lens is authored in C1.
- **Check:** —

### L0506-0481 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingObject\property-keyframe_a.md`
- **Gist:** First frame used to initialise a tracking reconstruction.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — motion tracking of real footage; 324 matches no footage and every lens is authored in C1.
- **Check:** —

### L0506-0482 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingObject\property-keyframe_b.md`
- **Gist:** Second frame used to initialise a tracking reconstruction.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0481, which carries the content; motion tracking of real footage; 324 matches no footage and every lens is authored in C1.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingReconstruction

### L0506-0483 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingReconstruction\property-cameras.md`
- **Gist:** Collection of cameras solved by tracking.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0360, which carries the content; motion tracking of real footage; 324 matches no footage and every lens is authored in C1.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingSettings

### L0506-0484 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingSettings\property-default_motion_model.md`
- **Gist:** Default motion model for new tracks, from location only up to perspective variants.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — motion tracking of real footage; 324 matches no footage and every lens is authored in C1.
- **Check:** —

### L0506-0485 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingSettings\property-default_search_size.md`
- **Gist:** Size of the search area for newly created tracks.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0484, which carries the content; motion tracking of real footage; 324 matches no footage and every lens is authored in C1.
- **Check:** —

### L0506-0486 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingSettings\property-use_keyframe_selection.md`
- **Gist:** Lets the tracking solver pick its own initial keyframes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0484, which carries the content; motion tracking of real footage; 324 matches no footage and every lens is authored in C1.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingTrack

### L0506-0487 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingTrack\property-motion_model.md`
- **Gist:** Motion model one track uses while tracking.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0484, which carries the content; motion tracking of real footage; 324 matches no footage and every lens is authored in C1.
- **Check:** —

### L0506-0488 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MovieTrackingTrack\property-select_search.md`
- **Gist:** Whether a track's search area is selected.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — motion tracking of real footage; 324 matches no footage and every lens is authored in C1.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\MulticamStrip

### L0506-0489 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MulticamStrip\property-animation_offset_end.md`
- **Gist:** Multicam-strip property that trims frames from the end of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0377, which carries the content; video-sequencer editing; the cut is assembled live by `C.Shot(t)`, not edited from clips.
- **Check:** —

### L0506-0490 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\MulticamStrip\property-animation_offset_start.md`
- **Gist:** Multicam-strip property that trims frames from the start of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0377, which carries the content; video-sequencer editing; the cut is assembled live by `C.Shot(t)`, not edited from clips.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\NlaStrip

### L0506-0491 · S02, S09
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\NlaStrip\property-use_animated_influence.md`
- **Gist:** Lets a keyed F-curve drive an NLA strip's influence instead of its automatic blend-in and blend-out ramps.
- **Verdict:** REFERENCE
- **Applies to:** BeastChoreography324 layer weights
- **How:** Default to automatic blendIn/blendOut ramps and key a weight only for partial layers: the foe's head turn toward Battle Beast at the apex (2.60–3.00), the breathing and mane-wind layers in S09. Keyed weights start and end at their ramp values so nothing pops on.
- **Check:** QA-ANI-16

### L0506-0492 · S04
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\NlaStrip\property-use_animated_time.md`
- **Gist:** Lets a keyed F-curve drive an NLA strip's local time instead of plain linear playback.
- **Verdict:** REFERENCE
- **Applies to:** BeastChoreography324 clip time (C7 §2.3)
- **How:** Local clip time = from + ∫speed dτ, and τ already carries the slow motion, so no layer needs its own 0.1 speed key in S04. Integrate any authored speed segment analytically so local time stays continuous at 6.40, 6.60, 8.50 and 8.75.
- **Check:** QA-FPS-02, QA-ANI-19

### L0506-0493 · S03, S08, S09
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\NlaStrip\property-use_animated_time_cyclic.md`
- **Gist:** Wraps an animated strip time so it cycles between the action's start and end frames.
- **Verdict:** REFERENCE
- **Applies to:** BeastChoreography324 looped clips
- **How:** Looped clips (Run2 in the sprint, Walk under the rim steps, idle breathing) sample local time modulo length. Proposal for C7: test each seam once at `new()` (≤ 30° last-to-first) and crossfade 0.1 s across the wrap if it fails (with L0506-0021).
- **Check:** QA-ANI-01

## 05 Models and Materials\Capability Library\Blender Members\Types\NodeTree

### L0506-0494 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\NodeTree\property-animation_data.md`
- **Gist:** Pointer from a node tree to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0385, which carries the content; Blender modeling, node or shading tooling; effects are non-mesh emitters and nothing is uploaded.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\NodesModifierBake

### L0506-0495 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\NodesModifierBake\property-directory.md`
- **Gist:** Disk folder where a geometry-nodes bake is stored.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender modeling, node or shading tooling; effects are non-mesh emitters and nothing is uploaded.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\NodesModifier

### L0506-0496 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\NodesModifier\property-bake_directory.md`
- **Gist:** Disk folder where a nodes modifier stores its bake data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0495, which carries the content; Blender modeling, node or shading tooling; effects are non-mesh emitters and nothing is uploaded.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\NormalEditModifier

### L0506-0497 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\NormalEditModifier\property-use_direction_parallel.md`
- **Gist:** Gives all custom normals one direction, from origin to target, in directional mode.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender modeling, node or shading tooling; effects are non-mesh emitters and nothing is uploaded.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ObjectSolverConstraint

### L0506-0498 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ObjectSolverConstraint\property-camera.md`
- **Gist:** Camera to which an object-solver constraint parents motion, defaulting to the scene camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0431, which carries the content; motion tracking of real footage; 324 matches no footage and every lens is authored in C1.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Object

### L0506-0499 · S04
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Object\function-calc_matrix_camera.md`
- **Gist:** Builds a camera object's projection matrix for a given render width, height and scale factors.
- **Verdict:** REFERENCE
- **Applies to:** BeastUltPreview324 (QA324) projection; C8
- **How:** Proposal for C8: screen positions come from each shot's own vertical FOV and declared aspects, not Studio's viewport: tan(vfov/2) sets the half-height, aspect × that the half-width. This is how QA-CAM-10 tests the splash thirds and the sun's 14° under the lens axis.
- **Check:** QA-CAM-05, QA-CAM-10

### L0506-0500 · S01–S09
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Object\function-camera_fit_coords.md`
- **Gist:** Computes where a camera must stand, or its orthographic scale, to see every one of a set of points.
- **Verdict:** REFERENCE
- **Applies to:** C1 clearance moves; build log
- **How:** When Phase C must move a lens for clearance (QA-CAM-04), use a fit: keep aim and FOV, slide along the view axis to the nearest spot where both fighters' bounding points stay inside the action-safe frame, and log before and after.
- **Check:** QA-CAM-04, QA-CAM-05

### L0506-0501 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Object\property-animation_data.md`
- **Gist:** Pointer from an object to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0385, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

### L0506-0502 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Object\property-animation_visualization.md`
- **Gist:** An object's motion-visualisation settings (the field reuses the generic animation-data label).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0296, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

### L0506-0503 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Object\property-motion_path.md`
- **Gist:** An object's cached motion path.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0296, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

### L0506-0504 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Object\property-pose.md`
- **Gist:** The current pose of an armature object.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0363, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

### L0506-0505 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Object\property-use_camera_lock_parent.md`
- **Gist:** When the viewport is locked to the camera, moves the camera's parent instead of the camera itself.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

### L0506-0506 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Object\property-visible_camera.md`
- **Gist:** Whether an object is visible to camera rays when rendering.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\OceanModifier

### L0506-0507 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\OceanModifier\property-wave_direction.md`
- **Gist:** Main direction of aligned waves in the ocean modifier.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — a Blender simulation; 324 dust, sand and rocks are Roblox emitters and analytic prop tracks on τ.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ParticleSettings

### L0506-0508 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ParticleSettings\property-animation_data.md`
- **Gist:** Pointer from particle settings to their animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0385, which carries the content; a Blender simulation; 324 dust, sand and rocks are Roblox emitters and analytic prop tracks on τ.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ParticleSystem

### L0506-0509 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ParticleSystem\property-use_keyed_timing.md`
- **Gist:** Uses key times for a keyed particle system.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — a Blender simulation; 324 dust, sand and rocks are Roblox emitters and analytic prop tracks on τ.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\PointCloud

### L0506-0510 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PointCloud\property-animation_data.md`
- **Gist:** Pointer from a point cloud to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0385, which carries the content; Blender modeling, node or shading tooling; effects are non-mesh emitters and nothing is uploaded.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\PoseBone

### L0506-0511 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PoseBone\property-motion_path.md`
- **Gist:** A pose bone's cached motion path.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0296, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Pose

### L0506-0512 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Pose\function-apply_pose_from_action.md`
- **Gist:** Evaluates an action at a given time and applies the result to the selected bones, or all bones.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0363, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

### L0506-0513 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Pose\function-blend_pose_from_action.md`
- **Gist:** Evaluates an action at a given time and blends it into the current pose by a factor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0363, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

### L0506-0514 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Pose\property-animation_visualization.md`
- **Gist:** An armature pose's motion-visualisation settings.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0296, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\PreferencesEdit

### L0506-0515 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesEdit\property-keyframe_new_handle_type.md`
- **Gist:** Handle type given to new keyframes, auto-clamped by default.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0352, which carries the content; a Blender user preference; 324 authors in Eclipse Animator and types values into BeastData324.
- **Check:** —

### L0506-0516 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesEdit\property-keyframe_new_interpolation_type.md`
- **Gist:** Interpolation for the first key of a new F-curve, Bézier by default, with eased and overshooting alternatives.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0352, which carries the content; a Blender user preference; 324 authors in Eclipse Animator and types values into BeastData324.
- **Check:** —

### L0506-0517 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesEdit\property-show_only_selected_curve_keyframes.md`
- **Gist:** Shows and edits keyframes only on selected F-curves.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — a Blender user preference; 324 authors in Eclipse Animator and types values into BeastData324.
- **Check:** —

### L0506-0518 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesEdit\property-use_anim_channel_group_colors.md`
- **Gist:** Colours animation channels by their group, such as bone groups.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — a Blender user preference; 324 authors in Eclipse Animator and types values into BeastData324.
- **Check:** —

### L0506-0519 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesEdit\property-use_auto_keyframe_insert_needed.md`
- **Gist:** Makes auto-keying skip keys that would not change the animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — a Blender user preference; 324 authors in Eclipse Animator and types values into BeastData324.
- **Check:** —

### L0506-0520 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesEdit\property-use_duplicate_camera.md`
- **Gist:** Duplicates camera data together with a duplicated camera object.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — a Blender user preference; 324 authors in Eclipse Animator and types values into BeastData324.
- **Check:** —

### L0506-0521 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesEdit\property-use_keyframe_insert_available.md`
- **Gist:** Inserts keys only on properties that are already animated.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0519, which carries the content; a Blender user preference; 324 authors in Eclipse Animator and types values into BeastData324.
- **Check:** —

### L0506-0522 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesEdit\property-use_keyframe_insert_needed.md`
- **Gist:** Makes manual keying skip keys that would not change the animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0519, which carries the content; a Blender user preference; 324 authors in Eclipse Animator and types values into BeastData324.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\PreferencesFilePaths

### L0506-0523 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesFilePaths\property-animation_player.md`
- **Gist:** Path to a custom external player for animations and frame sequences.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — a Blender user preference; 324 authors in Eclipse Animator and types values into BeastData324.
- **Check:** —

### L0506-0524 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesFilePaths\property-animation_player_preset.md`
- **Gist:** Preset choice of external frame player, the built-in one by default.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0523, which carries the content; a Blender user preference; 324 authors in Eclipse Animator and types values into BeastData324.
- **Check:** —

### L0506-0525 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesFilePaths\property-font_directory.md`
- **Gist:** Default folder Blender searches for fonts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0523, which carries the content; a Blender user preference; 324 authors in Eclipse Animator and types values into BeastData324.
- **Check:** —

### L0506-0526 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesFilePaths\property-i18n_branches_directory.md`
- **Gist:** Folder of a local translation checkout used to translate the interface.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0523, which carries the content; a Blender user preference; 324 authors in Eclipse Animator and types values into BeastData324.
- **Check:** —

### L0506-0527 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesFilePaths\property-render_cache_directory.md`
- **Gist:** Folder where raw render results are cached.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0523, which carries the content; a Blender user preference; 324 authors in Eclipse Animator and types values into BeastData324.
- **Check:** —

### L0506-0528 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesFilePaths\property-render_output_directory.md`
- **Gist:** Default render output folder for new scenes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0523, which carries the content; a Blender user preference; 324 authors in Eclipse Animator and types values into BeastData324.
- **Check:** —

### L0506-0529 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesFilePaths\property-sound_directory.md`
- **Gist:** Default folder Blender searches for sounds.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0523, which carries the content; a Blender user preference; 324 authors in Eclipse Animator and types values into BeastData324.
- **Check:** —

### L0506-0530 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesFilePaths\property-temporary_directory.md`
- **Gist:** Folder for temporary save files, ignored if it does not exist.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0523, which carries the content; a Blender user preference; 324 authors in Eclipse Animator and types values into BeastData324.
- **Check:** —

### L0506-0531 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesFilePaths\property-texture_directory.md`
- **Gist:** Default folder Blender searches for textures.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0523, which carries the content; a Blender user preference; 324 authors in Eclipse Animator and types values into BeastData324.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\PreferencesInput

### L0506-0532 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesInput\property-ndof_lock_camera_pan_zoom.md`
- **Gist:** With a 3D mouse, pans and zooms the camera view instead of leaving it when orbiting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — a Blender user preference; 324 authors in Eclipse Animator and types values into BeastData324.
- **Check:** —

### L0506-0533 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesInput\property-touchpad_scroll_direction.md`
- **Gist:** Traditional or natural touchpad scroll direction on Wayland.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — a Blender user preference; 324 authors in Eclipse Animator and types values into BeastData324.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\PreferencesView

### L0506-0534 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesView\property-pie_animation_timeout.md`
- **Gist:** Time for a pie menu's unfold animation, in hundredths of a second.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — a Blender user preference; 324 authors in Eclipse Animator and types values into BeastData324.
- **Check:** —

### L0506-0535 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesView\property-view2d_grid_spacing_min.md`
- **Gist:** Minimum number of pixels between grid lines in 2D editors.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — a Blender user preference; 324 authors in Eclipse Animator and types values into BeastData324.
- **Check:** —

### L0506-0536 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\PreferencesView\property-view_frame_keyframes.md`
- **Gist:** Number of keyframes around the cursor kept in view when framing the timeline.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — a Blender user preference; 324 authors in Eclipse Animator and types values into BeastData324.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Preferences

### L0506-0537 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Preferences\property-use_recent_searches.md`
- **Gist:** Sorts recently searched items to the top of search menus.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — a Blender user preference; 324 authors in Eclipse Animator and types values into BeastData324.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Property

### L0506-0538 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Property\property-is_animatable.md`
- **Gist:** Whether an RNA property can be animated.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\RegionView3D

### L0506-0539 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\RegionView3D\property-view_camera_offset.md`
- **Gist:** View shift applied while looking through the camera in the viewport.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

### L0506-0540 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\RegionView3D\property-view_camera_zoom.md`
- **Gist:** Zoom factor of the viewport's camera view.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0539, which carries the content; Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\RenderEngine

### L0506-0541 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\RenderEngine\function-camera_model_matrix.md`
- **Gist:** Render-engine call returning a camera's normalised model matrix, optionally for spherical stereo.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — offline rendering or compositing; Roblox renders the cut live under the BeastStage324 light.
- **Check:** —

### L0506-0542 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\RenderEngine\function-camera_shift_x.md`
- **Gist:** Render-engine call returning a camera's horizontal lens shift.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0541, which carries the content; offline rendering or compositing; Roblox renders the cut live under the BeastStage324 light.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\RenderLayer

### L0506-0543 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\RenderLayer\property-use_motion_blur.md`
- **Gist:** Renders motion blur in this render layer when the scene enables it.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0317, which carries the content; offline rendering or compositing; Roblox renders the cut live under the BeastStage324 light.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\RenderSettings

### L0506-0544 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\RenderSettings\property-motion_blur_position.md`
- **Gist:** Places the shutter interval at, before or after the current frame.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0317, which carries the content; offline rendering or compositing; Roblox renders the cut live under the BeastStage324 light.
- **Check:** —

### L0506-0545 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\RenderSettings\property-motion_blur_shutter.md`
- **Gist:** Shutter time in frames between opening and closing, half a frame by default.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0317, which carries the content; offline rendering or compositing; Roblox renders the cut live under the BeastStage324 light.
- **Check:** —

### L0506-0546 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\RenderSettings\property-motion_blur_shutter_curve.md`
- **Gist:** Curve describing how far the shutter is open over time.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0317, which carries the content; offline rendering or compositing; Roblox renders the cut live under the BeastStage324 light.
- **Check:** —

### L0506-0547 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\RenderSettings\property-use_motion_blur.md`
- **Gist:** Enables multi-sampled 3D scene motion blur.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0317, which carries the content; offline rendering or compositing; Roblox renders the cut live under the BeastStage324 light.
- **Check:** —

### L0506-0548 · global
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\RenderSettings\property-use_stamp_camera.md`
- **Gist:** Writes the active camera's name into the metadata of rendered images.
- **Verdict:** REFERENCE
- **Applies to:** C8 evidence naming
- **How:** Proposal for C8: stamp every evidence still and filmstrip frame with shot, t, τ and FOV in its file name (e.g. `S04_t8.250_tau6.675_fov50`), so QA-VIS receipts and the build log match the spec without guessing.
- **Check:** QA-VIS

### L0506-0549 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\RenderSettings\property-use_stamp_lens.md`
- **Gist:** Writes the active camera's lens into the metadata of rendered images.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — of L0506-0548: the lens field of the same stamp.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SceneDisplay

### L0506-0550 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SceneDisplay\property-light_direction.md`
- **Gist:** Direction of the workbench light used for viewport shadows and highlights.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — offline rendering or compositing; Roblox renders the cut live under the BeastStage324 light.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SceneEEVEE

### L0506-0551 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SceneEEVEE\property-motion_blur_depth_scale.md`
- **Gist:** EEVEE setting that limits background bleeding onto the blurred foreground.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0317, which carries the content; offline rendering or compositing; Roblox renders the cut live under the BeastStage324 light.
- **Check:** —

### L0506-0552 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SceneEEVEE\property-motion_blur_max.md`
- **Gist:** Maximum distance in pixels that EEVEE motion blur may spread.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0317, which carries the content; offline rendering or compositing; Roblox renders the cut live under the BeastStage324 light.
- **Check:** —

### L0506-0553 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SceneEEVEE\property-motion_blur_steps.md`
- **Gist:** Number of EEVEE accumulation steps used for accurate motion blur.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0317, which carries the content; offline rendering or compositing; Roblox renders the cut live under the BeastStage324 light.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SceneRenderView

### L0506-0554 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SceneRenderView\property-camera_suffix.md`
- **Gist:** Suffix that selects the cameras of one view in a stereo or multi-view render.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — offline rendering or compositing; Roblox renders the cut live under the BeastStage324 light.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SceneStrip

### L0506-0555 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SceneStrip\property-animation_offset_end.md`
- **Gist:** Scene-strip property that trims frames from the end of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0377, which carries the content; video-sequencer editing; the cut is assembled live by `C.Shot(t)`, not edited from clips.
- **Check:** —

### L0506-0556 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SceneStrip\property-animation_offset_start.md`
- **Gist:** Scene-strip property that trims frames from the start of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0377, which carries the content; video-sequencer editing; the cut is assembled live by `C.Shot(t)`, not edited from clips.
- **Check:** —

### L0506-0557 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SceneStrip\property-scene_camera.md`
- **Gist:** Overrides which camera a sequencer scene strip renders through.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — video-sequencer editing; the cut is assembled live by `C.Shot(t)`, not edited from clips.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Scene

### L0506-0558 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Scene\property-animation_data.md`
- **Gist:** Pointer from a scene to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0385, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

### L0506-0559 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Scene\property-camera.md`
- **Gist:** The scene's active camera used for rendering.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Screen

### L0506-0560 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Screen\property-is_animation_playing.md`
- **Gist:** Read-only flag showing that animation playback is running.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ScriptDirectory

### L0506-0561 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ScriptDirectory\property-directory.md`
- **Gist:** Alternate script path with startup, add-on, module and preset subfolders.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0368, which carries the content; Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Sculpt

### L0506-0562 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Sculpt\property-symmetrize_direction.md`
- **Gist:** Source and destination sides for the sculpt symmetrise operator.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — a sculpting tool; no new mesh is authored (the set is the 281 kit, rule 1.2.3).
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SequencerTimelineOverlay

### L0506-0563 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SequencerTimelineOverlay\property-show_strip_retiming.md`
- **Gist:** Draws retiming keys on top of sequencer strips.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — video-sequencer editing; the cut is assembled live by `C.Shot(t)`, not edited from clips.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ShaderNodeTangent

### L0506-0564 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ShaderNodeTangent\property-direction_type.md`
- **Gist:** Method the tangent shader node uses, such as radial around an axis.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender modeling, node or shading tooling; effects are non-mesh emitters and nothing is uploaded.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ShaderNodeTexBrick

### L0506-0565 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ShaderNodeTexBrick\property-squash.md`
- **Gist:** Width factor for brick rows picked by the offset frequency in the brick texture.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender modeling, node or shading tooling; effects are non-mesh emitters and nothing is uploaded.
- **Check:** —

### L0506-0566 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ShaderNodeTexBrick\property-squash_frequency.md`
- **Gist:** How often rows of the brick texture are squashed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0565, which carries the content; Blender modeling, node or shading tooling; effects are non-mesh emitters and nothing is uploaded.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ShaderNodeTexSky

### L0506-0567 · S02, S04, S09
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ShaderNodeTexSky\property-sun_direction.md`
- **Gist:** Direction from which the sky texture's sun shines.
- **Verdict:** REFERENCE
- **Applies to:** BeastFX324 FX-SUN; C4 §2.2
- **How:** Blender places a sky sun by a direction vector; Roblox derives it from ClockTime and GeographicLatitude. If any reference frame is rendered in Blender, its sun direction must equal Ŝ_A (−0.891, 0.454, −0.023) taken to world through the −33.69° arena yaw, so receipts match FX-SUN.
- **Check:** QA-CAM-10

## 05 Models and Materials\Capability Library\Blender Members\Types\ShrinkwrapModifier

### L0506-0568 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ShrinkwrapModifier\property-use_negative_direction.md`
- **Gist:** Shrinkwrap option letting vertices move in the axis's negative direction.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0446, which carries the content; Blender modeling, node or shading tooling; effects are non-mesh emitters and nothing is uploaded.
- **Check:** —

### L0506-0569 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ShrinkwrapModifier\property-use_positive_direction.md`
- **Gist:** Shrinkwrap option letting vertices move in the axis's positive direction.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0447, which carries the content; Blender modeling, node or shading tooling; effects are non-mesh emitters and nothing is uploaded.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SoundStrip

### L0506-0570 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SoundStrip\property-animation_offset_end.md`
- **Gist:** Sound-strip property that trims frames from the end of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0377, which carries the content; video-sequencer editing; the cut is assembled live by `C.Shot(t)`, not edited from clips.
- **Check:** —

### L0506-0571 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SoundStrip\property-animation_offset_start.md`
- **Gist:** Sound-strip property that trims frames from the start of its animation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0377, which carries the content; video-sequencer editing; the cut is assembled live by `C.Shot(t)`, not edited from clips.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SpaceClipEditor

### L0506-0572 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceClipEditor\property-show_graph_tracks_motion.md`
- **Gist:** Shows the speed curves of selected tracks in the clip editor's graph.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — motion tracking of real footage; 324 matches no footage and every lens is authored in C1.
- **Check:** —

### L0506-0573 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceClipEditor\property-show_marker_search.md`
- **Gist:** Shows the search box of tracking markers in the clip editor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0478, which carries the content; motion tracking of real footage; 324 matches no footage and every lens is authored in C1.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SpaceDopeSheetEditor

### L0506-0574 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceDopeSheetEditor\property-show_pose_markers.md`
- **Gist:** Shows the active action's own markers instead of scene markers in the action editor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

### L0506-0575 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceDopeSheetEditor\property-use_auto_merge_keyframes.md`
- **Gist:** Merges keys that land close together after a transform in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SpaceGraphEditor

### L0506-0576 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceGraphEditor\property-use_auto_merge_keyframes.md`
- **Gist:** Merges keys that land close together after a transform in the graph editor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0575, which carries the content; Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

### L0506-0577 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceGraphEditor\property-use_only_selected_keyframe_handles.md`
- **Gist:** Shows and edits handles only on selected keys in the graph editor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SpaceNodeEditor

### L0506-0578 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceNodeEditor\property-insert_offset_direction.md`
- **Gist:** Side to which nodes shift when a node is inserted between them.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender modeling, node or shading tooling; effects are non-mesh emitters and nothing is uploaded.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SpaceNodeOverlay

### L0506-0579 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceNodeOverlay\property-show_timing.md`
- **Gist:** Overlay showing each node's last execution time.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender modeling, node or shading tooling; effects are non-mesh emitters and nothing is uploaded.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SpaceOutliner

### L0506-0580 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceOutliner\property-use_filter_object_camera.md`
- **Gist:** Outliner filter that shows camera objects.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SpaceProperties

### L0506-0581 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceProperties\property-search_filter.md`
- **Gist:** Live search string in the properties editor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

### L0506-0582 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceProperties\property-tab_search_results.md`
- **Gist:** Whether each visible properties tab holds a search match.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0581, which carries the content; Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\SpaceSequenceEditor

### L0506-0583 · S04, S05, S09
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceSequenceEditor\property-show_overexposed.md`
- **Gist:** Marks overexposed areas of the sequencer preview with zebra stripes.
- **Verdict:** REFERENCE
- **Applies to:** C8 zebra probe; QA-VFX-06
- **How:** The zebra check is QA-VFX-06: pixels with every channel ≥ 250 cover ≤ 0.5 % at 9.00 and 9.30 (±2 frames), at the splash (8.25) and in the final image (16.0), putting a number beside "no blinding white" and bloom Threshold 1.4.
- **Check:** QA-VFX-06, QA-VFX-04

## 05 Models and Materials\Capability Library\Blender Members\Types\SpaceView3D

### L0506-0584 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceView3D\property-camera.md`
- **Gist:** Camera used by one viewport when it is unlocked from the scene camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

### L0506-0585 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceView3D\property-lens.md`
- **Gist:** Field of view of the free viewport, given as a lens value.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

### L0506-0586 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceView3D\property-lock_camera.md`
- **Gist:** Lets viewport navigation move the camera while in camera view.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

### L0506-0587 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceView3D\property-show_camera_path.md`
- **Gist:** Shows the camera path reconstructed by motion tracking.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

### L0506-0588 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceView3D\property-show_gizmo_camera_dof_distance.md`
- **Gist:** Viewport gizmo for adjusting the camera's focus distance.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

### L0506-0589 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceView3D\property-show_gizmo_camera_lens.md`
- **Gist:** Viewport gizmo for adjusting focal length or orthographic scale.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

### L0506-0590 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceView3D\property-show_object_select_camera.md`
- **Gist:** Allows cameras to be selected in the viewport.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

### L0506-0591 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceView3D\property-show_object_viewport_camera.md`
- **Gist:** Shows camera objects in the viewport.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

### L0506-0592 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceView3D\property-show_stereo_3d_cameras.md`
- **Gist:** Shows the left and right stereo cameras in the viewport.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — offline rendering or compositing; Roblox renders the cut live under the BeastStage324 light.
- **Check:** —

### L0506-0593 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\SpaceView3D\property-use_local_camera.md`
- **Gist:** Uses a viewport-local camera instead of the scene camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Speaker

### L0506-0594 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Speaker\property-animation_data.md`
- **Gist:** Pointer from a speaker object to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0385, which carries the content; Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\StripProxy

### L0506-0595 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\StripProxy\property-directory.md`
- **Gist:** Folder where a sequencer strip's proxy files are stored.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0471, which carries the content; video-sequencer editing; the cut is assembled live by `C.Shot(t)`, not edited from clips.
- **Check:** —

### L0506-0596 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\StripProxy\property-use_proxy_custom_directory.md`
- **Gist:** Stores a sequencer strip's proxy files in a custom folder.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0475, which carries the content; video-sequencer editing; the cut is assembled live by `C.Shot(t)`, not edited from clips.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Strip

### L0506-0597 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Strip\property-show_retiming_keys.md`
- **Gist:** Shows a strip's retiming keys so they can be moved.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0563, which carries the content; video-sequencer editing; the cut is assembled live by `C.Shot(t)`, not edited from clips.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\TextureNodeBricks

### L0506-0598 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\TextureNodeBricks\property-squash.md`
- **Gist:** Width factor for brick rows in the legacy bricks texture node.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0565, which carries the content; Blender modeling, node or shading tooling; effects are non-mesh emitters and nothing is uploaded.
- **Check:** —

### L0506-0599 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\TextureNodeBricks\property-squash_frequency.md`
- **Gist:** Squashes every Nth row of the legacy bricks texture.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0565, which carries the content; Blender modeling, node or shading tooling; effects are non-mesh emitters and nothing is uploaded.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Texture

### L0506-0600 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Texture\property-animation_data.md`
- **Gist:** Pointer from a texture to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0385, which carries the content; Blender modeling, node or shading tooling; effects are non-mesh emitters and nothing is uploaded.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ThemeClipEditor

### L0506-0601 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeClipEditor\property-path_keyframe_after.md`
- **Gist:** Theme colour of path keyframes after the current frame in the clip editor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender editor theme colours; nothing in the runtime cut reads them.
- **Check:** —

### L0506-0602 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeClipEditor\property-path_keyframe_before.md`
- **Gist:** Theme colour of path keyframes before the current frame in the clip editor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0601, which carries the content; Blender editor theme colours; nothing in the runtime cut reads them.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet

### L0506-0603 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe.md`
- **Gist:** Theme colour of keyframes in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender editor theme colours; nothing in the runtime cut reads them.
- **Check:** —

### L0506-0604 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe_border.md`
- **Gist:** Theme colour of a keyframe's border in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0603, which carries the content; Blender editor theme colours; nothing in the runtime cut reads them.
- **Check:** —

### L0506-0605 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe_border_selected.md`
- **Gist:** Theme colour of a selected keyframe's border in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0603, which carries the content; Blender editor theme colours; nothing in the runtime cut reads them.
- **Check:** —

### L0506-0606 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe_breakdown.md`
- **Gist:** Theme colour of breakdown keys in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0603, which carries the content; Blender editor theme colours; nothing in the runtime cut reads them.
- **Check:** —

### L0506-0607 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe_breakdown_selected.md`
- **Gist:** Theme colour of selected breakdown keys in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0603, which carries the content; Blender editor theme colours; nothing in the runtime cut reads them.
- **Check:** —

### L0506-0608 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe_extreme.md`
- **Gist:** Theme colour of extreme keys in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0603, which carries the content; Blender editor theme colours; nothing in the runtime cut reads them.
- **Check:** —

### L0506-0609 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe_extreme_selected.md`
- **Gist:** Theme colour of selected extreme keys in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0603, which carries the content; Blender editor theme colours; nothing in the runtime cut reads them.
- **Check:** —

### L0506-0610 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe_generated.md`
- **Gist:** Theme colour of tool-generated keys in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0603, which carries the content; Blender editor theme colours; nothing in the runtime cut reads them.
- **Check:** —

### L0506-0611 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe_generated_selected.md`
- **Gist:** Theme colour of selected tool-generated keys in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0603, which carries the content; Blender editor theme colours; nothing in the runtime cut reads them.
- **Check:** —

### L0506-0612 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe_jitter.md`
- **Gist:** Theme colour of jitter (filler) keys in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0603, which carries the content; Blender editor theme colours; nothing in the runtime cut reads them.
- **Check:** —

### L0506-0613 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe_jitter_selected.md`
- **Gist:** Theme colour of selected jitter keys in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0603, which carries the content; Blender editor theme colours; nothing in the runtime cut reads them.
- **Check:** —

### L0506-0614 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe_movehold.md`
- **Gist:** Theme colour of moving-hold keys in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0603, which carries the content; Blender editor theme colours; nothing in the runtime cut reads them.
- **Check:** —

### L0506-0615 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe_movehold_selected.md`
- **Gist:** Theme colour of selected moving-hold keys in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0603, which carries the content; Blender editor theme colours; nothing in the runtime cut reads them.
- **Check:** —

### L0506-0616 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe_scale_factor.md`
- **Gist:** Scale factor for the drawn height of keyframes in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0603, which carries the content; Blender editor theme colours; nothing in the runtime cut reads them.
- **Check:** —

### L0506-0617 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeDopeSheet\property-keyframe_selected.md`
- **Gist:** Theme colour of selected keyframes in the dope sheet.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0603, which carries the content; Blender editor theme colours; nothing in the runtime cut reads them.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ThemeNLAEditor

### L0506-0618 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeNLAEditor\property-keyframe_border.md`
- **Gist:** Theme colour of a keyframe's border in the NLA editor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0603, which carries the content; Blender editor theme colours; nothing in the runtime cut reads them.
- **Check:** —

### L0506-0619 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeNLAEditor\property-keyframe_border_selected.md`
- **Gist:** Theme colour of a selected keyframe's border in the NLA editor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0603, which carries the content; Blender editor theme colours; nothing in the runtime cut reads them.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ThemeSequenceEditor

### L0506-0620 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeSequenceEditor\property-keyframe.md`
- **Gist:** Theme colour of keyframes in the video sequencer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0603, which carries the content; Blender editor theme colours; nothing in the runtime cut reads them.
- **Check:** —

### L0506-0621 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeSequenceEditor\property-keyframe_border.md`
- **Gist:** Theme colour of a keyframe's border in the video sequencer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0603, which carries the content; Blender editor theme colours; nothing in the runtime cut reads them.
- **Check:** —

### L0506-0622 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeSequenceEditor\property-keyframe_border_selected.md`
- **Gist:** Theme colour of a selected keyframe's border in the video sequencer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0603, which carries the content; Blender editor theme colours; nothing in the runtime cut reads them.
- **Check:** —

### L0506-0623 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeSequenceEditor\property-keyframe_breakdown.md`
- **Gist:** Theme colour of breakdown keys in the video sequencer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0603, which carries the content; Blender editor theme colours; nothing in the runtime cut reads them.
- **Check:** —

### L0506-0624 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeSequenceEditor\property-keyframe_breakdown_selected.md`
- **Gist:** Theme colour of selected breakdown keys in the video sequencer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0603, which carries the content; Blender editor theme colours; nothing in the runtime cut reads them.
- **Check:** —

### L0506-0625 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeSequenceEditor\property-keyframe_generated.md`
- **Gist:** Theme colour of tool-generated keys in the video sequencer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0603, which carries the content; Blender editor theme colours; nothing in the runtime cut reads them.
- **Check:** —

### L0506-0626 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeSequenceEditor\property-keyframe_generated_selected.md`
- **Gist:** Theme colour of selected tool-generated keys in the video sequencer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0603, which carries the content; Blender editor theme colours; nothing in the runtime cut reads them.
- **Check:** —

### L0506-0627 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeSequenceEditor\property-keyframe_movehold.md`
- **Gist:** Theme colour of moving-hold keys in the video sequencer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0603, which carries the content; Blender editor theme colours; nothing in the runtime cut reads them.
- **Check:** —

### L0506-0628 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeSequenceEditor\property-keyframe_movehold_selected.md`
- **Gist:** Theme colour of selected moving-hold keys in the video sequencer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0603, which carries the content; Blender editor theme colours; nothing in the runtime cut reads them.
- **Check:** —

### L0506-0629 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeSequenceEditor\property-keyframe_selected.md`
- **Gist:** Theme colour of selected keyframes in the video sequencer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0603, which carries the content; Blender editor theme colours; nothing in the runtime cut reads them.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ThemeView3D

### L0506-0630 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeView3D\property-bone_pose.md`
- **Gist:** Outline colour of selected pose bones in the 3D viewport.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0603, which carries the content; Blender editor theme colours; nothing in the runtime cut reads them.
- **Check:** —

### L0506-0631 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeView3D\property-bone_pose_active.md`
- **Gist:** Outline colour of the active pose bone in the 3D viewport.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0603, which carries the content; Blender editor theme colours; nothing in the runtime cut reads them.
- **Check:** —

### L0506-0632 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ThemeView3D\property-text_keyframe.md`
- **Gist:** Colour of the viewport text that marks keyed objects.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0603, which carries the content; Blender editor theme colours; nothing in the runtime cut reads them.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\TimelineMarker

### L0506-0633 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\TimelineMarker\property-camera.md`
- **Gist:** Camera that becomes active at a timeline marker's frame.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0304, which carries the content; Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ToolSettings

### L0506-0634 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ToolSettings\property-keyframe_type.md`
- **Gist:** Key type given to newly inserted keys: key, breakdown, extreme, jitter or generated.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0437, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

### L0506-0635 · S00–S09
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ToolSettings\property-snap_anim_element.md`
- **Gist:** Chooses what transformed keys snap to: whole frames, whole seconds or the nearest marker.
- **Verdict:** REFERENCE
- **Applies to:** BeastChoreography324 `C.Validate`
- **How:** Proposal for the validator: every cut is an exact 60 fps frame (S04 6.60 → 396, S05 8.75 → 525, S06 9.55 → 573), and both holds start on frames (9.00 → 540, 9.30 → 558) and last whole frames. Other event times may fall between frames; they are sampled, never snapped.
- **Check:** QA-CAM-01, QA-FPS-02

### L0506-0636 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ToolSettings\property-use_keyframe_cycle_aware.md`
- **Gist:** Keeps keys inserted into cyclic curves inside the cycle and keeps the loop ends in sync.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0493, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

### L0506-0637 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ToolSettings\property-use_keyframe_insert_auto.md`
- **Gist:** Automatic keying of objects, bones and masks whenever they are transformed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

### L0506-0638 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ToolSettings\property-use_keyframe_insert_keyingset.md`
- **Gist:** Restricts automatic keying to the active keying set.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0637, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

### L0506-0639 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ToolSettings\property-use_snap_anim.md`
- **Gist:** Enables snapping while transforming keyframes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0635, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\TransformConstraint

### L0506-0640 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\TransformConstraint\property-use_motion_extrapolate.md`
- **Gist:** Lets a transformation constraint extrapolate beyond its mapped ranges.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\UILayout

### L0506-0641 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\UILayout\function-prop_search.md`
- **Gist:** Interface layout call that draws a property field searchable against a collection.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

### L0506-0642 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\UILayout\function-template_menu_search.md`
- **Gist:** Interface template that adds a menu search field.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0641, which carries the content; Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

### L0506-0643 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\UILayout\function-template_operator_search.md`
- **Gist:** Interface template that adds an operator search field.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0641, which carries the content; Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

### L0506-0644 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\UILayout\function-template_search.md`
- **Gist:** Interface template drawing a searchable data-block selector with new and unlink buttons.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0641, which carries the content; Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

### L0506-0645 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\UILayout\function-template_search_preview.md`
- **Gist:** Searchable data-block selector that shows preview thumbnails in rows and columns.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0641, which carries the content; Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\UserExtensionRepo

### L0506-0646 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\UserExtensionRepo\property-custom_directory.md`
- **Gist:** Local folder that holds an extension repository's extensions.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

### L0506-0647 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\UserExtensionRepo\property-directory.md`
- **Gist:** Local folder containing an extension repository.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0646, which carries the content; Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

### L0506-0648 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\UserExtensionRepo\property-use_custom_directory.md`
- **Gist:** Lets the user set where a repository's extensions are stored.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0646, which carries the content; Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\UserSolidLight

### L0506-0649 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\UserSolidLight\property-direction.md`
- **Gist:** Direction of one studio light used in solid viewport shading.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — offline rendering or compositing; Roblox renders the cut live under the BeastStage324 light.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\View3DOverlay

### L0506-0650 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\View3DOverlay\property-show_camera_guides.md`
- **Gist:** Shows camera composition guides in the viewport.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0314, which carries the content; Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

### L0506-0651 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\View3DOverlay\property-show_motion_paths.md`
- **Gist:** Shows the motion-path overlay in the viewport.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0296, which carries the content; Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

### L0506-0652 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\View3DOverlay\property-use_gpencil_show_directions.md`
- **Gist:** Marks the start and end of Grease Pencil strokes with coloured dots.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — 2D drawing or line-art tooling; comic treatment is forbidden (rule 1.2.8) and nothing is drawn.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\ViewLayer

### L0506-0653 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\ViewLayer\property-use_motion_blur.md`
- **Gist:** Renders motion blur in this view layer when the scene enables it.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0317, which carries the content; offline rendering or compositing; Roblox renders the cut live under the BeastStage324 light.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\Volume

### L0506-0654 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\Volume\property-animation_data.md`
- **Gist:** Pointer from a volume data-block to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0385, which carries the content; Blender modeling, node or shading tooling; effects are non-mesh emitters and nothing is uploaded.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\WindowManager

### L0506-0655 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\WindowManager\function-invoke_search_popup.md`
- **Gist:** Opens a search pop-up over an operator's enum property and runs the operator on confirmation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0641, which carries the content; Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

### L0506-0656 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\WindowManager\property-addon_search.md`
- **Gist:** Filters add-ons by name, author and category in the preferences.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

### L0506-0657 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\WindowManager\property-extension_search.md`
- **Gist:** Filters extensions by name, author and category in the preferences.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0656, which carries the content; Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\WipeStrip

### L0506-0658 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\WipeStrip\property-direction.md`
- **Gist:** Whether a sequencer wipe transition fades in or out.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — video-sequencer editing; the cut is assembled live by `C.Shot(t)`, not edited from clips.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\World

### L0506-0659 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\World\property-animation_data.md`
- **Gist:** Pointer from a world data-block to its animation data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0385, which carries the content; offline rendering or compositing; Roblox renders the cut live under the BeastStage324 light.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\XrActionMapItem

### L0506-0660 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\XrActionMapItem\property-pose_is_controller_aim.md`
- **Gist:** Uses an action's poses as VR controller aim poses.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender VR session settings; there is no VR in the cut.
- **Check:** —

### L0506-0661 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\XrActionMapItem\property-pose_is_controller_grip.md`
- **Gist:** Uses an action's poses as VR controller grip poses.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0660, which carries the content; Blender VR session settings; there is no VR in the cut.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\XrSessionSettings

### L0506-0662 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\XrSessionSettings\property-base_pose_angle.md`
- **Gist:** Rotation about Z to which VR headset rotation changes are applied.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0660, which carries the content; Blender VR session settings; there is no VR in the cut.
- **Check:** —

### L0506-0663 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\XrSessionSettings\property-base_pose_location.md`
- **Gist:** Location to which VR headset movement is applied.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0660, which carries the content; Blender VR session settings; there is no VR in the cut.
- **Check:** —

### L0506-0664 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\XrSessionSettings\property-base_pose_object.md`
- **Gist:** Object whose transform serves as the base for VR headset movement.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0660, which carries the content; Blender VR session settings; there is no VR in the cut.
- **Check:** —

### L0506-0665 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\XrSessionSettings\property-base_pose_type.md`
- **Gist:** Whether the VR view's base pose follows the scene camera, an object or a custom transform.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0660, which carries the content; Blender VR session settings; there is no VR in the cut.
- **Check:** —

### L0506-0666 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\XrSessionSettings\property-show_object_select_camera.md`
- **Gist:** Allows camera selection inside the VR session.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0660, which carries the content; Blender VR session settings; there is no VR in the cut.
- **Check:** —

### L0506-0667 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\XrSessionSettings\property-show_object_viewport_camera.md`
- **Gist:** Shows cameras inside the VR session.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0660, which carries the content; Blender VR session settings; there is no VR in the cut.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Members\Types\XrSessionState

### L0506-0668 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\XrSessionState\function-controller_pose_actions_set.md`
- **Gist:** Sets which actions define VR controller grip and aim poses.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0660, which carries the content; Blender VR session settings; there is no VR in the cut.
- **Check:** —

### L0506-0669 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\XrSessionState\function-reset_to_base_pose.md`
- **Gist:** Resets the VR viewer's accumulated position and rotation changes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0660, which carries the content; Blender VR session settings; there is no VR in the cut.
- **Check:** —

### L0506-0670 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\XrSessionState\property-viewer_pose_location.md`
- **Gist:** Last known world location of the VR viewer, between the eyes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0660, which carries the content; Blender VR session settings; there is no VR in the cut.
- **Check:** —

### L0506-0671 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Members\Types\XrSessionState\property-viewer_pose_rotation.md`
- **Gist:** Last known world rotation of the VR viewer, as a quaternion.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0660, which carries the content; Blender VR session settings; there is no VR in the cut.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Namespaces

### L0506-0672 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Namespaces\anim.md`
- **Gist:** Index of Blender's anim operators: frame changes, channels, channel baking, drivers, keyframes, keying sets, action slots and the preview range.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — an index page; its relevant targets have their own entries in this ledger.
- **Check:** —

### L0506-0673 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Namespaces\camera.md`
- **Gist:** Index of the two camera operators: camera presets and safe-area presets.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — an index page; its relevant targets have their own entries in this ledger.
- **Check:** —

### L0506-0674 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Namespaces\export_anim.md`
- **Gist:** Index listing the operator that saves a BVH motion-capture file from an armature.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — an index page; its relevant targets have their own entries in this ledger.
- **Check:** —

### L0506-0675 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Namespaces\import_anim.md`
- **Gist:** Index listing the operator that loads a BVH motion-capture file.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — an index page; its relevant targets have their own entries in this ledger.
- **Check:** —

### L0506-0676 · global
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Namespaces\pose.md`
- **Gist:** Index of Blender pose operators, including breakdown, push and relax pose sliders, quaternion flipping, rotation-mode setting, IK and motion-path tools.
- **Verdict:** REFERENCE
- **Applies to:** BeastChoreography324 slerp
- **How:** Two lessons: q and −q are the same orientation, so before every slerp the composer negates the next key when the dot product is negative, or a joint spins the long way; and breakdown keys between extremes shape each arc in C2's tables.
- **Check:** QA-ANI-01, QA-ANI-14

### L0506-0677 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Namespaces\poselib.md`
- **Gist:** Index of pose-library operators: apply, blend, create, modify, copy, paste and convert legacy libraries.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — an index page; its relevant targets have their own entries in this ledger.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\action

### L0506-0678 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\action\keyframe_insert.md`
- **Gist:** Inserts keys in the action editor for all, selected or grouped channels.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

### L0506-0679 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\action\keyframe_type.md`
- **Gist:** Sets the type of selected keys: key, breakdown, moving hold, extreme, jitter or generated.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0437, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\anim

### L0506-0680 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\anim\keyframe_clear_button.md`
- **Gist:** Clears all keys on the property under the cursor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0678, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

### L0506-0681 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\anim\keyframe_clear_v3d.md`
- **Gist:** Removes all keyframe animation from the selected objects.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0678, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

### L0506-0682 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\anim\keyframe_delete.md`
- **Gist:** Deletes keys on the current frame for the properties of a keying set.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0678, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

### L0506-0683 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\anim\keyframe_delete_button.md`
- **Gist:** Deletes the current key of the property under the cursor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0678, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

### L0506-0684 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\anim\keyframe_delete_by_name.md`
- **Gist:** Keymap alias for deleting keyframes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0678, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

### L0506-0685 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\anim\keyframe_delete_v3d.md`
- **Gist:** Removes keys on the current frame from the selected objects and bones.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0678, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

### L0506-0686 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\anim\keyframe_insert.md`
- **Gist:** Inserts keys on the current frame using the active keying set or the preferences.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0678, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

### L0506-0687 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\anim\keyframe_insert_button.md`
- **Gist:** Inserts a key on the property under the cursor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0678, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

### L0506-0688 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\anim\keyframe_insert_by_name.md`
- **Gist:** Keymap alias for inserting keyframes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0678, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

### L0506-0689 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\anim\keyframe_insert_menu.md`
- **Gist:** Inserts keys for a chosen keying set, prompting with a menu when none is set.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0678, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

### L0506-0690 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\anim\merge_animation.md`
- **Gist:** Merges the selected objects' animation into the active object's action.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

### L0506-0691 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\anim\update_animated_transform_constraints.md`
- **Gist:** Updates curves and drivers on transform constraints in files from Blender 2.70 or earlier.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\armature

### L0506-0692 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\armature\select_hierarchy.md`
- **Gist:** Selects the parent or children of the selected bones in edit mode.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

### L0506-0693 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\armature\switch_direction.md`
- **Gist:** Swaps head and tail along a chain of selected bones.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0293, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\buttons

### L0506-0694 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\buttons\directory_browse.md`
- **Gist:** Opens a directory browser for a path field, with file-type filters and display modes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\clip

### L0506-0695 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\clip\camera_preset_add.md`
- **Gist:** Adds or removes a preset of tracking-camera intrinsics.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0313, which carries the content; motion tracking of real footage; 324 matches no footage and every lens is authored in C1.
- **Check:** —

### L0506-0696 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\clip\keyframe_delete.md`
- **Gist:** Deletes a tracking keyframe from the selected tracks at the current frame.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — motion tracking of real footage; 324 matches no footage and every lens is authored in C1.
- **Check:** —

### L0506-0697 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\clip\keyframe_insert.md`
- **Gist:** Inserts a tracking keyframe on the selected tracks at the current frame.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0696, which carries the content; motion tracking of real footage; 324 matches no footage and every lens is authored in C1.
- **Check:** —

### L0506-0698 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\clip\set_solver_keyframe.md`
- **Gist:** Sets the first or second keyframe the camera solver starts from.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0481, which carries the content; motion tracking of real footage; 324 matches no footage and every lens is authored in C1.
- **Check:** —

### L0506-0699 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\clip\solve_camera.md`
- **Gist:** Solves camera motion from tracked points.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0295, which carries the content; motion tracking of real footage; 324 matches no footage and every lens is authored in C1.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\constraint

### L0506-0700 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\constraint\followpath_path_animate.md`
- **Gist:** Adds default evaluation-time animation to the path a follow-path constraint uses.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0307, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\curve

### L0506-0701 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\curve\switch_direction.md`
- **Gist:** Reverses the direction of the selected curve splines.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender modeling, node or shading tooling; effects are non-mesh emitters and nothing is uploaded.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\curves

### L0506-0702 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\curves\switch_direction.md`
- **Gist:** Reverses the direction of the selected hair curves.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0701, which carries the content; Blender modeling, node or shading tooling; effects are non-mesh emitters and nothing is uploaded.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\cycles

### L0506-0703 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\cycles\denoise_animation.md`
- **Gist:** Denoises a rendered animation sequence from multilayer EXR passes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — offline rendering or compositing; Roblox renders the cut live under the BeastStage324 light.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\file

### L0506-0704 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\file\directory_new.md`
- **Gist:** Creates a new directory from the file browser.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

### L0506-0705 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\file\edit_directory_path.md`
- **Gist:** Starts editing the directory field of the file browser.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0704, which carries the content; Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\font

### L0506-0706 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\font\change_spacing.md`
- **Gist:** Changes the character spacing of 3D text.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender modeling, node or shading tooling; effects are non-mesh emitters and nothing is uploaded.
- **Check:** —

### L0506-0707 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\font\text_cut.md`
- **Gist:** Cuts the selected 3D text to the clipboard.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender modeling, node or shading tooling; effects are non-mesh emitters and nothing is uploaded.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\graph

### L0506-0708 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\graph\keyframe_insert.md`
- **Gist:** Inserts keys in the graph editor on all, selected, active or cursor channels.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0678, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

### L0506-0709 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\graph\keyframe_jump.md`
- **Gist:** Jumps to the previous or next keyframe in the graph editor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\grease_pencil

### L0506-0710 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\grease_pencil\bake_grease_pencil_animation.md`
- **Gist:** Bakes a Grease Pencil object's transform into drawing keyframes over a frame range, optionally reprojected.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — 2D drawing or line-art tooling; comic treatment is forbidden (rule 1.2.8) and nothing is drawn.
- **Check:** —

### L0506-0711 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\grease_pencil\primitive_arc.md`
- **Gist:** Draws predefined Grease Pencil strokes such as arcs, boxes, lines and circles.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0306, which carries the content; 2D drawing or line-art tooling; comic treatment is forbidden (rule 1.2.8) and nothing is drawn.
- **Check:** —

### L0506-0712 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\grease_pencil\stroke_switch_direction.md`
- **Gist:** Reverses the point order of the selected Grease Pencil strokes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0701, which carries the content; 2D drawing or line-art tooling; comic treatment is forbidden (rule 1.2.8) and nothing is drawn.
- **Check:** —

### L0506-0713 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\grease_pencil\weight_toggle_direction.md`
- **Gist:** Toggles add or subtract for the Grease Pencil weight-paint tool.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — 2D drawing or line-art tooling; comic treatment is forbidden (rule 1.2.8) and nothing is drawn.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\marker

### L0506-0714 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\marker\camera_bind.md`
- **Gist:** Binds the selected camera to a marker on the current frame.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0304, which carries the content; Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\mask

### L0506-0715 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\mask\switch_direction.md`
- **Gist:** Reverses the direction of the selected mask splines.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0701, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\mesh

### L0506-0716 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\mesh\loopcut.md`
- **Gist:** Adds new edge loops between existing loops, with smoothness and falloff options.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender modeling, node or shading tooling; effects are non-mesh emitters and nothing is uploaded.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\node

### L0506-0717 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\node\links_cut.md`
- **Gist:** Cuts node links by dragging across them.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender modeling, node or shading tooling; effects are non-mesh emitters and nothing is uploaded.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\object

### L0506-0718 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\object\anim_transforms_to_deltas.md`
- **Gist:** Moves an object's transform animation onto its delta transforms.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

### L0506-0719 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\object\camera_add.md`
- **Gist:** Adds a camera object aligned to the world, the view or the 3D cursor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

### L0506-0720 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\object\posemode_toggle.md`
- **Gist:** Turns pose mode on or off for an armature.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

### L0506-0721 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\object\select_camera.md`
- **Gist:** Selects the active camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

### L0506-0722 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\object\select_hierarchy.md`
- **Gist:** Selects the parent or children of the active object.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0692, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\outliner

### L0506-0723 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\outliner\collection_hierarchy_delete.md`
- **Gist:** Deletes the selected collection hierarchies in the outliner.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

### L0506-0724 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\outliner\show_hierarchy.md`
- **Gist:** Expands object entries and collapses everything else in the outliner.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0723, which carries the content; Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\particle

### L0506-0725 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\particle\shape_cut.md`
- **Gist:** Cuts hair particles to match a shape object.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — a Blender simulation; 324 dust, sand and rocks are Roblox emitters and analytic prop tracks on τ.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\pose

### L0506-0726 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\pose\select_hierarchy.md`
- **Gist:** Selects the parent or children of the selected pose bones.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0692, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\poselib

### L0506-0727 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\poselib\apply_pose_asset.md`
- **Gist:** Applies a pose asset to the rig, with a blend factor and an optional flip.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0294, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

### L0506-0728 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\poselib\blend_pose_asset.md`
- **Gist:** Interactively blends a pose asset into the rig, with a factor and an optional flip.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0294, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

### L0506-0729 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\poselib\convert_old_object_poselib.md`
- **Gist:** Turns each pose marker of a legacy object pose library into a pose asset.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

### L0506-0730 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\poselib\convert_old_poselib.md`
- **Gist:** Turns each pose marker of the current action into a pose asset.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0729, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

### L0506-0731 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\poselib\create_pose_asset.md`
- **Gist:** Creates a pose asset from the selected bones, with a name, library and catalogue.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0294, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

### L0506-0732 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\poselib\pose_asset_select_bones.md`
- **Gist:** Selects or deselects the bones a pose asset uses, optionally flipped.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0294, which carries the content; Blender keying or action tooling; motion is authored as BeastData324 keys and clips, never as Blender actions.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\render

### L0506-0733 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\render\play_rendered_anim.md`
- **Gist:** Plays rendered frames or movies in the built-in or an external player.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0323, which carries the content; offline rendering or compositing; Roblox renders the cut live under the BeastStage324 light.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\rigidbody

### L0506-0734 · S03, S04, S06
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\rigidbody\bake_to_keyframes.md`
- **Gist:** Bakes simulated rigid-body motion of the selected objects into keyframes over a frame range and step.
- **Verdict:** REFERENCE
- **Applies to:** BeastFX324 prop tracks (C7 §4.2)
- **How:** 324 bakes nothing: the torn rocks, slabs and shards are analytic ballistic tracks (p0 + v0·u + ½·g·u², spin by angle-axis) evaluated from τ every frame, so they hang through the slow motion, freeze in holds and rewind exactly; no rigid-body simulation runs.
- **Check:** QA-ANI-19, QA-FPS-03

## 05 Models and Materials\Capability Library\Blender Operators\Operators\screen

### L0506-0735 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\screen\animation_cancel.md`
- **Gist:** Stops playback and optionally returns to the starting frame.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

### L0506-0736 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\screen\animation_play.md`
- **Gist:** Plays the animation forwards or in reverse, optionally synced.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0735, which carries the content; Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

### L0506-0737 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\screen\animation_step.md`
- **Gist:** Steps through the animation by position.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0735, which carries the content; Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

### L0506-0738 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\screen\keyframe_jump.md`
- **Gist:** Jumps to the previous or next keyframe.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0709, which carries the content; Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

### L0506-0739 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\screen\screenshot.md`
- **Gist:** Saves a picture of the whole Blender window.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

### L0506-0740 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\screen\screenshot_area.md`
- **Gist:** Saves a picture of one editor area.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0739, which carries the content; Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\sequencer

### L0506-0741 · K-05, K-06
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\sequencer\retiming_add_freeze_frame_slide.md`
- **Gist:** Adds a freeze frame to a sequencer strip and lets the editor slide it into position.
- **Verdict:** REFERENCE
- **Applies to:** BeastChoreography324 holds; BeastFX324 TimeScale
- **How:** The hit-stops are freeze frames on τ only: bodies, props and bursts freeze (particle TimeScale 0.05) for 3 frames at 9.00 and 4 at 9.30, while flash, shake, audio and cuts keep real time, so impact sound and FOV punch land during the freeze. The holds are locked (§8.2).
- **Check:** QA-FPS-02, QA-ANI-19

### L0506-0742 · S03, S04
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\sequencer\retiming_add_transition_slide.md`
- **Gist:** Adds a smooth speed transition between two retimed segments and lets its duration be dragged.
- **Verdict:** REFERENCE
- **Applies to:** BeastChoreography324 `C.Tau`
- **How:** The slow-motion ramps are these transitions: smootherstep 1 → 0.1 over 6.40–6.60 (τ 6.5100 at the end) and 0.1 → 1 over 8.50–8.75 (τ 6.8375), integrated in closed form so τ is continuous. No catch-up follows the holds.
- **Check:** QA-FPS-02

### L0506-0743 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\sequencer\retiming_freeze_frame_add.md`
- **Gist:** Adds a freeze frame of a set duration to a sequencer strip.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0741, which carries the content; video-sequencer editing; the cut is assembled live by `C.Shot(t)`, not edited from clips.
- **Check:** —

### L0506-0744 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\sequencer\retiming_key_add.md`
- **Gist:** Adds a retiming key at a timeline frame.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0366, which carries the content; video-sequencer editing; the cut is assembled live by `C.Shot(t)`, not edited from clips.
- **Check:** —

### L0506-0745 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\sequencer\retiming_key_delete.md`
- **Gist:** Retiming-key delete operator whose installed description reads as deleting the selected sequencer strips.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0366, which carries the content; video-sequencer editing; the cut is assembled live by `C.Shot(t)`, not edited from clips.
- **Check:** —

### L0506-0746 · S04
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\sequencer\retiming_segment_speed_set.md`
- **Gist:** Sets the playback speed, in percent, of one retimed segment, optionally keeping the existing retiming.
- **Verdict:** REFERENCE
- **Applies to:** BeastChoreography324 rate map
- **How:** This is the one speed segment in 324: rate 0.1 from 6.60 to 8.50 for bodies, props and particles, while S04's camera keys run on real t (`clock = "real"`), so the lens arcs ≈ 40° at full speed around a near-still pair.
- **Check:** QA-FPS-02, QA-CAM-10

### L0506-0747 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\sequencer\retiming_show.md`
- **Gist:** Shows retiming keys on the selected strips.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0563, which carries the content; video-sequencer editing; the cut is assembled live by `C.Shot(t)`, not edited from clips.
- **Check:** —

### L0506-0748 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\sequencer\retiming_transition_add.md`
- **Gist:** Adds a smooth transition of a set duration between two retimed segments.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0742, which carries the content; video-sequencer editing; the cut is assembled live by `C.Shot(t)`, not edited from clips.
- **Check:** —

### L0506-0749 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\sequencer\text_edit_cut.md`
- **Gist:** Cuts text from a sequencer text strip to the clipboard.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0707, which carries the content; video-sequencer editing; the cut is assembled live by `C.Shot(t)`, not edited from clips.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\sound

### L0506-0750 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\sound\bake_animation.md`
- **Gist:** Refreshes the cache of animated audio settings.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\text

### L0506-0751 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\text\cut.md`
- **Gist:** Cuts the selected text in the text editor to the clipboard.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0707, which carries the content; Blender modeling, node or shading tooling; effects are non-mesh emitters and nothing is uploaded.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\view3d

### L0506-0752 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\view3d\camera_background_image_add.md`
- **Gist:** Adds a background image to the active camera from a file.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0341, which carries the content; Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

### L0506-0753 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\view3d\camera_background_image_remove.md`
- **Gist:** Removes a background image from the camera by index.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0341, which carries the content; Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

### L0506-0754 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\view3d\camera_to_view.md`
- **Gist:** Moves the camera to match the current viewport view.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

### L0506-0755 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\view3d\camera_to_view_selected.md`
- **Gist:** Moves the camera so the selected objects are framed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0500, which carries the content; Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

### L0506-0756 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\view3d\object_as_camera.md`
- **Gist:** Makes the active object the camera for the view or the scene.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

### L0506-0757 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\view3d\view_camera.md`
- **Gist:** Toggles looking through the camera in the viewport.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

### L0506-0758 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\view3d\view_center_camera.md`
- **Gist:** Centres and fits the camera frame in the viewport.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0757, which carries the content; Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

### L0506-0759 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\view3d\zoom_camera_1_to_1.md`
- **Gist:** Zooms the camera view so it matches the render size pixel for pixel.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0757, which carries the content; Blender camera handling; lenses are C1 data written to the Roblox camera every frame.
- **Check:** —

## 05 Models and Materials\Capability Library\Blender Operators\Operators\wm

### L0506-0760 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\wm\search_menu.md`
- **Gist:** Pop-up search over all menus in the current context.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0641, which carries the content; Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

### L0506-0761 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\wm\search_operator.md`
- **Gist:** Pop-up search over all operators available in the current context.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0641, which carries the content; Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

### L0506-0762 · —
- **Path:** `05 Models and Materials\Capability Library\Blender Operators\Operators\wm\search_single_menu.md`
- **Gist:** Pop-up search inside one chosen menu.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — near-duplicate of L0506-0641, which carries the content; Blender file, editor or UI plumbing; offline only, and nothing in the cut calls it.
- **Check:** —

# Verdict counts per batch

**B05 (`batch_05.txt`, 290 entries, L0506-0001…0290):** APPLIED 14 · CONSTRAINT 31 · REFERENCE 18 · SUPERSEDED 5 · NOT-APPLICABLE 222 (NA-API 107, NA-DUPLICATE 100, NA-UI 9, NA-GAMEPLAY 5, NA-RECORD 1).

**B06 (`batch_06.txt`, 472 entries, L0506-0291…0762):** APPLIED 0 · CONSTRAINT 0 · REFERENCE 44 · SUPERSEDED 0 · NOT-APPLICABLE 428 (NA-DUPLICATE 270, NA-BLENDER 146, NA-RECORD 11, NA-MESH-VFX 1).

**Total:** 762 entries — APPLIED 14 · CONSTRAINT 31 · REFERENCE 62 · SUPERSEDED 5 · NOT-APPLICABLE 650.

APPLIED (B05): L0506-0003 (`BulkMoveTo` prop tracks), -0041 (Camera writes), -0069 and -0131 (CameraType), -0099 (render-step bind), -0129 (Beam `FaceCamera`, FX-SUN fallback), -0130 (CameraSubject), -0165 (`ReducedMotionEnabled`), -0205 (`Archivable`, the mace on the double), -0219 (`GetSunDirection`, G1), -0222 (`EmissionDirection`), -0223 (`Squash`), -0257 (`Sky.StarCount`), -0288 (`CurrentCamera`).

SUPERSEDED (B05): L0506-0012, -0016, -0020, -0095, -0098 — all by brief §1.2.3 (no uploads) and §9.4 (clips decoded from in-place packs).

# Open questions for the lead

None of these entries argues against a locked brief item. The open points are engine behaviours that only G1 or Phase C can measure, each with my default.

1. **Does particle `TimeScale` slow emission as well as motion?** (L0506-0366, -0335; C4 §1.5 rule 2.) The reference only says it controls the speed of the effect. If emission does not slow, the 2.35 s slow window holds about ten times the stream particles and breaks the ≤ 600 budget. *Default:* G1 counts one stream's live particles over 1 s at TimeScale 0.1 vs 1; if they are equal, `BeastFX324` multiplies each stream's `Rate` by TimeScale every frame, as C4 proposes.
2. **`Squash` sign** (L0506-0223). C4 uses −2, −1.5 and −3 on VelocityParallel streaks; by the documented sign, negative values widen. *Default:* one G1 still per emitter; keep whichever sign stretches the streak along its travel and log it in the build log.
3. **Sun gate misses 5°** (L0506-0219; C4 §2.3). If no ClockTime/latitude pair puts `GetSunDirection()` within 5° of Ŝ_A: FX-SUN is placed from the constant Ŝ_A anyway, so the splash composition (QA-CAM-10) still holds; only the engine shading and shadows disagree. *Default:* accept the best pair up to 10°, log the error, and come back to the lead only beyond 10° (shadows would then visibly contradict the flare).
4. **A foe rig without the six Motor6D edges** (L0506-0032). An upgraded R15 roster rig would carry AnimationConstraints that `CinematicActors104` does not pose. *Default:* the composer asserts the edges at `new()`, warns once and continues (323 behaviour); if the K-05/K-06 witnesses cannot be built, it takes the brief §9.7 minimal fallback.
5. **FX-SUN Beam fallback** (L0506-0129). *Default:* only if the particle sun is invisible at both D 300 and D 160 in G1; the Beam core stays LightEmission 0 in (255, 232, 190).
6. **Chat input bar during the cut** (L0506-0042). *Default:* Phase C checks on a client whether `SetCoreGuiEnabled(Chat, false)` also hides the TextChatService input bar; the director saves, clears and restores `ChatInputBarConfiguration.Enabled` only if it stays visible.
7. **Eclipse Animator output entering the spec** (L0506-0047, -0083, -0421). *Default:* converted in Edit mode only, to sparse keys in torso space (`pose = C0rot · Transform · C0rot⁻¹`), with In/Out swapped for Roblox pose eases; nothing it produces ships as an instance.
8. **The splash has no reference file** (L0506-0341, -0023). *Default:* the S04 review uses a drawn composition guide (thirds, sun 14° under the lens axis, the fist gap) over the stills, and the receipt is labelled memory-level.
