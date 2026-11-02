---
title: "Darth Vader Ultimate 324 — Ledger 04 (studies and curricula)"
tags: [darth-vader, ultimate, cutscene, phase-b, ledger, update-324]
date: 2026-10-24
status: phase-b-ledger
implementation: false
---

# Ledger 04 — studies and curricula (batch B04)

Related: [00 Master brief](../00%20Master%20brief.md) · [01 Chapter plan](../01%20Chapter%20plan.md) · [02 Note ledger plan](../02%20Note%20ledger%20plan.md) · [batch list](../ledger_batches/batch_04.txt) · precedents [Battle Beast 324 ledger 04](../../Battle%20Beast%20Ultimate%20324/ledgers/ledger_04.md), [Spider-Man 323 ledger 04](../../Spider-Man%20Ultimate%20323/ledgers/ledger_04.md)

One entry per path in `ledger_batches/batch_04.txt` (137 paths), in batch order, grouped by folder. **Counts:** APPLIED 76 · CONSTRAINT 11 · REFERENCE 29 · SUPERSEDED 1 · NOT-APPLICABLE 20 (total 137 = batch line count). NOT-APPLICABLE codes: NA-UI 7, NA-RECORD 5, NA-BLENDER 3, NA-OTHER-HERO 3, NA-API 1, NA-GAMEPLAY 1. Seven "Proposal for Cn" lines (L04-0002, -0031, -0047, -0079, -0080, -0092, -0135).

How this ledger was made (2026-10-24, offline, no Studio, no web): every note in the batch was opened and read for this ledger; gists from the Battle Beast 324 ledger 04 were reused where accurate, and every verdict, "Applies to", "How" and "Check" is written fresh for THE HALLWAY (brief ids S00–S12, B0–B7, K-01…K-12, D1–D5, T1–T5, C1–C2, FX-*/AU-*/the aura layers of brief §3.5, QA ids of brief §10). **Media actually viewed for this ledger:** the two Stormtrooper corridor Evidence sheets (`90 Research Archive/Campaigns/Intensive Research 2026-10-15/Evidence/zg7mHDRg5WY-s7-overview-sheet.jpg`, `…-s7-corridor-entry-sheet.jpg`, 32 stills) and the two Maul Evidence sheets (`…/Evidence/-k5lHp6g77s-s4-stage-sheet.jpg`, `…-s4-final-sheet.jpg`, 32 stills); entries L04-0040 and L04-0047 say "viewed frames" only for those. Every other entry relies on the note's own written observations; no other media was opened. *Rogue One* (M1) is memory/description only (the vault has no file of it). "Proposal for Cn" marks a change the brief and chapters have not made; reconciliation decides. Open questions for the lead are at the end.

## 90 Research Archive\Campaigns\Deep Archive

### L04-0001 · global
- **Path:** `90 Research Archive\Campaigns\Deep Archive\How to use this archive.md`
- **Gist:** Retrieval guide: state the scope, read rules first, pull a few focused notes, and keep source claims, observations, proposals and test evidence apart.
- **Verdict:** CONSTRAINT
- **Applies to:** global; C6 (receipts); C8 (report template); QA-VIS
- **How:** The four evidence kinds become the review-mode column of every 324 receipt: M1 *Rogue One* is `memory`/`description` only, M2 and M5 are `sampled frames` (the Evidence sheets exist and were opened here), M3's stunt interview is a `description`. The owner report (FIXED • IMPROVED • TESTED • FOUND • NEXT) keeps static, Edit-harness and owner-Play evidence on separate lines; no chapter may say "viewed" for media it did not open.
- **Check:** QA-VIS

## 90 Research Archive\Campaigns\Deep Archive\Studies

### L04-0002 · S00–S12
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\AN01 From reference collection to a useful animatic.md`
- **Gist:** Write a one-sentence production question before viewing references; block a rough set and an animatic; keep a short decision record per shot.
- **Verdict:** APPLIED
- **Applies to:** S00–S12; C1 §3; brief §9.9 step 1; VaderUltPreview324; QA-CAM-01, QA-VIS
- **How:** Build step 1 (the hall at O, camera-only pass with mannequins) is this note's animatic: geography, the −x lateral law and the S08 orbit are reviewed before any body data. Proposal for C1: each shot row gets "ends because" and "must match next" lines, e.g. S07 ends because the opponent breaks from the door at 12.25, and S08 must keep the opponent screen-right (+z) from the −x half.
- **Check:** QA-CAM-01, QA-CAM-06, QA-VIS

### L04-0003 · B3, B6, K-07, K-05
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\AN02 Whole-body contact and momentum laboratory.md`
- **Gist:** Mark support intervals and the root route before editing curves; design contact and root together; give the hand its prop only after the legs work.
- **Verdict:** APPLIED
- **Applies to:** K-07, K-10, K-05; C2 §5 (walks, wind-up); VaderChoreography324 `plant`/`hand`; QA-ANI-05
- **How:** C2 authors Vader's plants first (steps 6.70…9.70 and 15.30…18.30, each ≥ 3 frames, K-07) and the root route V0 → VA → VB → VS, then the hilt. At the two-handed wind-up (18.45) the note's question is answered explicitly: the right hand owns the hilt, the left hand is a guide constraint on the pommel, so the blade follows one hand and never cuts through the other.
- **Check:** QA-ANI-05, QA-ANI-12

### L04-0004 · —
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\AN03 Facial rigs that survive close-up cinematography.md`
- **Gist:** Facial rigs: define what the face must communicate at shot distance, build a small expression matrix, test transitions and export a proof first.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER. Vader is a rigid helmet and the opponent keeps their own avatar face; no facial rig, expression clip or Blender export exists in this cut.
- **Check:** —

### L04-0005 · global
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\AN04 Publishing rigs and shots without breaking continuity.md`
- **Gist:** Treat a rig as a contract; keep working and approved states separate; publish revisions with compatibility tests; never let one file silently become another's master.
- **Verdict:** CONSTRAINT
- **Applies to:** global; C7 §1, §8, §11; VaderChoreography324, VaderStage324, VaderFX324, VaderDirector324; QA-CON-04, QA-CON-05
- **How:** The 324 modules are copies of the 323 files (smallest diff, never edits of 323 or Battle Beast 324), `VaderStage120`/v264 stay the approved fallbacks, and every shared script is backed up as `_pre324y` and changed by exact-string insertion. Vader's kit (being upgraded by another agent) is read as data only. The staging manifest records bytes and FNV per file so a silent replacement is detectable.
- **Check:** QA-CON-04, QA-CON-05

### L04-0006 · S08, S06, S12
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\AN05 Camera movement that reveals action rather than obscures it.md`
- **Gist:** A camera move must change understanding; prefer a partial arc keeping the side relationship; separate translation from aim; always define the return.
- **Verdict:** APPLIED
- **Applies to:** S08 (orbit), S06 (tilt), S10b (push-in), S12; C1 §1, §4; QA-CAM-06, QA-CAM-10, QA-LIF-03
- **How:** S08 is exactly the note's "partial arc": about 50° of azimuth on the −x half, so the pair never crosses the corridor axis and the clash frame at 14.05 keeps the opponent upper-right. The S06 tilt is motivated (it follows T3 to the ceiling). Return contract: restore under black at 24.60, and the interrupt set (2.0, 4.31, 13.2, 14.07, 19.31, 23.0). C1 reviews every shot once with shake, blur and effects off.
- **Check:** QA-CAM-06, QA-CAM-10, QA-LIF-03

### L04-0007 · —
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\AN06 Combat UI state before decorative motion.md`
- **Gist:** Model ability UI states (ready, committed, cooldown, interrupted) before animating; separate press feedback from confirmed hits.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI. The HUD is hidden for the whole cut; no ability tile or hit marker is shown or changed.
- **Check:** —

### L04-0008 · S02, S12
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\AN07 Responsive combat HUD across input and screen changes.md`
- **Gist:** HUD must respond to input mode and safe areas; reserve subtitle space so dramatic framings do not put text over key action.
- **Verdict:** REFERENCE
- **Applies to:** C5 §5 (VO), C1 framing; QA-AUD-02, QA-CAM-05
- **How:** Only the subtitle rule transfers. If C5 plays a voice line (candidate B2), the plain-white subtitle must sit above the lower 10 % letterbox without covering the S02 ignition (centre third) or, in S12, the fallen opponent low in frame; C1 checks the 4:3 and 19.5:9 crops with the subtitle band drawn.
- **Check:** QA-AUD-02, QA-CAM-05

### L04-0009 · global
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\AN08 Profiling cinematic spectacle as a repeatable experiment.md`
- **Gist:** Make the expensive moment reproducible, profile with a fixed camera and layers toggled, judge cost from the player's view, and check repeat runs for accumulation.
- **Verdict:** APPLIED
- **Applies to:** brief §9.8; C7 §10; C8; VaderStage324 (hall ~600 parts); VaderFX324; QA-LIF-04, performance probes
- **How:** Profile from the shot cameras at fixed times (S01 1.10 panels dying, S04 7.90 D3, S07 11.80 push, S08 14.05, S11 19.30) with layers toggled one at a time (hall parts, haze emitters, strobes and lights, post). The likely stall is the first `new()` building ~600 parts (budget ≤ 80 ms): measure it cold and warm, and adopt park-and-reuse only if it fails. Two consecutive runs must end with identical instance counts.
- **Check:** QA-LIF-04, QA-LIF-02, performance (§9.8)

### L04-0010 · global
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\AN10 Current animation graphs and replication boundaries.md`
- **Gist:** Animation graphs exist in Roblox but are not a free migration; inventory state owners; separate presentation cues from authoritative outcomes; test observers and interruptions.
- **Verdict:** CONSTRAINT
- **Applies to:** global; C7 §2, §5; VaderChoreography324; QA-CON-05, QA-LIF-03
- **How:** The composer writes Motor6D transforms from data on the participant client; no Animation, Animator, AnimationTrack or graph is created (QA-CON-05). Presentation cues (bolts, the catch ring, sparks) never authorise anything: the server's single `DamageAt = 19.30` is the only outcome, and K-01 deals nothing.
- **Check:** QA-CON-05, QA-CON-01

### L04-0011 · —
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\Animation and production curriculum INDEX.md`
- **Gist:** Index of ten animation and production studies plus 21 long-form video leads; metadata only for most; start with animatic and contact studies before effects.
- **Verdict:** REFERENCE
- **Applies to:** C2, C5; build order (brief §9.9)
- **How:** Routing only. Its order (animatic and contact first, camera after the action is legible, effects last) matches brief §9.9; C5 should read AN09 (sound and visual accents, not in this batch) for the deflection pings and the stroke stack.
- **Check:** —

### L04-0012 · S11, B7
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\BG01 Responsive combat as a conversation between two players.md`
- **Gist:** Combat as an exchange: write the interaction first; startup, active and recovery are distinct promises; anticipation coexists with responsiveness; only G knocks down.
- **Verdict:** REFERENCE
- **Applies to:** S11; B7; C2 §5 (stroke phases); C3 (opponent guard)
- **How:** The three promises map onto the stroke: startup is the held wind-up 18.45–19.18 (readable threat while the opponent raises a guard at 18.60), active is the 7-frame fall 19.18–19.30, recovery runs to 19.80 with the blade low. The cut is presentation and changes no gameplay control rule.
- **Check:** QA-ANI-18

### L04-0013 · S04, S05, FX-BOLT, FX-DEFLECT
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\BG02 Ability readability and camera feedback in a crowded arena.md`
- **Gist:** Give every ability an information hierarchy (source, direction, contact, aftermath); silhouette first; separate danger from decoration; camera intensity follows participation.
- **Verdict:** APPLIED
- **Applies to:** S04, S05; D1–D5; FX-MUZZLE, FX-BOLT, FX-DEFLECT, FX-IMPACT-WALL; FX-AURA-HAZE; C4 §5; QA-VFX-04
- **How:** Each bolt follows the hierarchy: muzzle flash names the source (T1/T2/T4/T5), a narrow orange-red bolt gives direction, the deflection flare sits on the blade segment at the contact point, and the wall scorch or sparks are dimmer residue. His silhouette reads before the blade glow. The rising aura haze is decoration and must never look like a travelling Force wave (only FX-PUSH travels).
- **Check:** QA-VFX-04, QA-VIS

### L04-0014 · —
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\Battlegrounds combat curriculum INDEX.md`
- **Gist:** Index of four battlegrounds combat studies and ten video leads, with an evidence ladder from descriptions to controlled play.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY. An index for repeated arena combat and multiplayer fairness; nothing in it changes a shot, contact or effect of a fixed cutscene.
- **Check:** —

### L04-0015 · —
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\Combat UI production and Figma handoff.md`
- **Gist:** Ability-card component exercise in Figma: state table first, meaningful properties, stable Inked Steel chrome, 9-slice export, stress states.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI. Ability-card component work; the cutscene hides the HUD and adds no UI art.
- **Check:** —

## 90 Research Archive\Campaigns\Deep Archive\Studies\Combat

### L04-0016 · S08, S11, FX-CATCH, FX-STROKE
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\Combat\Combat readability and camera feedback.md`
- **Gist:** Readable combat: shape before brightness, negative space, phase-distinct danger and residue, contact aligned with force direction, bounded camera impulses, no full-screen white.
- **Verdict:** APPLIED
- **Applies to:** S08 (clash frame), S11; FX-CATCH, FX-STROKE; C4 §6; QA-VFX-02, QA-VFX-06, QA-CAM-08
- **How:** The blade is a narrow red line (shape), not a glow mass; the clash frame keeps visible negative space between palm and fist (≥ 2.0 studs, K-01). The K-05 sparks leave along the stroke direction (down and toward +x of the cut plane), not radially. Both flashes stay at transparency ≥ 0.75 and never white; the S09/S11 punches are bounded impulses that drop to 0 with CameraShake off.
- **Check:** QA-VFX-02, QA-VFX-06, QA-CAM-08, QA-CAM-10

### L04-0017 · global, K-05
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\Combat\Responsive combat states and fair network feedback.md`
- **Gist:** Separate input, acceptance, presentation and outcome; one owner per transform; events carry identity and expiry; G restrictions need an owned lifecycle.
- **Verdict:** CONSTRAINT
- **Applies to:** global; VaderDirector324; UltimateConfig101 (`DamageAt = ImpactAt = 19.30`); QA-CON-01, QA-CON-05
- **How:** The server owns timing, protection and the one damage event at 19.30; the client's K-05 sparks are presentation that must coincide with it, never cause it. One owner per transform: the composer owns every actor joint and the director owns the camera under `CameraLease324`; no remotes are added. The director's run token expires on restore so a late frame never writes after teardown.
- **Check:** QA-CON-01, QA-CON-05, QA-LIF-03

## 90 Research Archive\Campaigns\Deep Archive\Studies (continued)

### L04-0018 · FX-AURA-HAZE, FX-CATCH
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\TikTok VFX and combat animation field notes.md`
- **Gist:** Six sampled TikTok clips: wall staging for elevation, boxing poses with negative space, aura hierarchy, Bezier paths, a haymaker's ring before debris.
- **Verdict:** REFERENCE
- **Applies to:** FX-AURA-*; FX-CATCH; S06; C4 §3
- **How:** Two ideas transfer. The layered-aura clip keeps the figure's silhouette edges the brightest read; for Vader the aura inverts that (dark low-alpha haze, the only bright edge is the blade's red rim). The "ring before debris" order fits FX-CATCH at 14.05: the dark ring bursts first, floor dust lifts one or two frames later.
- **Check:** QA-VFX-08

### L04-0019 · FX-STROKE, FX-PIN, FX-DEACTIVATE
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\VE04 Fire ice smoke and impacts as distinct materials.md`
- **Gist:** Material identity is shape, motion and persistence; impacts read as contact, displacement, aftermath; dust expands, loses contrast and settles; emitted material outlives a stopped source.
- **Verdict:** APPLIED
- **Applies to:** FX-STROKE (K-05), FX-PIN (K-03 ceiling dust), FX-DEACTIVATE, FX-FINAL; C4 §5; QA-VFX-08
- **How:** K-05 runs contact (blade flare, 1–2 frames) → displacement (orange-yellow sparks along the stroke) → aftermath (embers and low smoke settling); smoke never starts before 19.30. The ceiling dust at 10.55 falls and fades rather than hanging. When the blade retracts (22.80–22.95) the source goes dark while already-emitted haze drifts on, which is exactly QA-VFX-08's "absent after 22.95 except residual haze".
- **Check:** QA-VFX-08, QA-VFX-07

### L04-0020 · —
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\VE05 Smooth model silhouettes topology and sculpting.md`
- **Gist:** Smooth shading does not add silhouette geometry; spend detail where the outline changes; sculpt large forms first; separate source and game representations.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER. No new mesh is modelled; the hall is v120's Part builder and the hilt and dressing are existing assets.
- **Check:** —

### L04-0021 · S01–S12, set
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\VE09 Cinematic sets lighting and camera clearance.md`
- **Gist:** Plan camera and set together; write a shot contract; design foreground depth, avoid tangencies; light roles separately; temporary lights must restore.
- **Verdict:** APPLIED
- **Applies to:** C1 §3 (clearance), §6 (backdrop audit); C4 §4; VaderStage324; QA-CAM-04, QA-LIF-02
- **How:** Every lens key is checked against ribs (every 4 studs), crossbeams (y 13.25), pipes and the z 17.2 bulkhead with ≥ 0.6 clearance. Foreground depth is deliberate: T4/T5 silhouettes in S04, the opponent's shoulder in S10a. Light roles are separate (door spill = backlight with the only shadows, strobes = rhythm, blade = his rim) and C1 avoids the tangency of the blade line with a rib edge or a strobe lamp behind his helmet. Lighting, Atmosphere and post are restored exactly.
- **Check:** QA-CAM-04, QA-LIF-02, QA-VIS

## 90 Research Archive\Campaigns\Development Showcase Studies 2026-10-15

### L04-0022 · S02
- **Path:** `90 Research Archive\Campaigns\Development Showcase Studies 2026-10-15\Arcane VALORANT - silhouette, energy body and cosmetic spectacle.md`
- **Gist:** Sampled VALORANT reveal: a large energy body reads through silhouette before surface activity; a clean reveal view then a close detail view; spectacle must not redefine gameplay authority.
- **Verdict:** REFERENCE
- **Applies to:** S02 → S03
- **How:** The reveal-then-detail pairing matches S02 (the far silhouette lit by the ignition) cutting to S03 (the mask close-up). Look at whether the S02 still reads as Vader by outline alone (helmet dome, shoulders, cape flare) before any surface detail is visible.
- **Check:** QA-CAM-11

### L04-0023 · S01, S02, S04
- **Path:** `90 Research Archive\Campaigns\Development Showcase Studies 2026-10-15\Beyond the Dark - architectural depth and focal hierarchy.md`
- **Gist:** Large detailed spaces stay organised through a destination, repeated ribs and lights that pull depth, three visual scales, and contained accents that do not all peak together.
- **Verdict:** APPLIED
- **Applies to:** S01, S02, S04; FX-AURA-FLICKER; C4 §4 (panels, strobes); C1 §6
- **How:** The v120 ribs (every 4 studs) and ceiling panels are the hall's depth rhythm: in S01 the panels die bank by bank from the far end toward the lens (1.10…2.70), so the rhythm itself carries the dread. The eight red strobes are contained accents inside darkness; C4's phases must keep at most two lamps at peak in any frame so the corridor never flashes uniformly.
- **Check:** QA-VIS, QA-VFX-04

## 90 Research Archive\Campaigns\Intensive Research 2026-10-15\Prompts

### L04-0024 · B3, B6, K-07
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Prompts\Animation diagnosis and contact polish.md`
- **Gist:** Diagnose motion by layer (travel, pose, procedural, presentation), name defects precisely, keep a contact ledger, match stride to travel, and report FIXED…NEXT with real evidence.
- **Verdict:** APPLIED
- **Applies to:** K-07; C2 §5 (walks); C8; QA-ANI-05
- **How:** Stride must match root travel. The first walk covers V0 (z 2.0) → VA (z 11.5) in five steps (≈ 1.9 studs per step); the brief's second walk covers VB (13.4) → VS (26.9) in five steps at the same 0.75 s cadence (≈ 2.7 studs per step, 42 % longer), which R6 cannot carry without sliding. C2 (its conflict 2) already solves this with a gather and a stamp step inside the stroke and VS at z 25.26; this note supports that default (Open question 1). Defects are named per interval in the build log.
- **Check:** QA-ANI-05, QA-ANI-07

### L04-0025 · S08, all shots
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Prompts\Camera paths with readable action.md`
- **Gist:** Directing brief: per shot state subject, compositions and reason to cut; orbits need explicit angle, centre, radius and target; design restoration first; review without shake.
- **Verdict:** APPLIED
- **Applies to:** S08; C1 §4, §7; VaderChoreography324 camera `orbit` rig; QA-CAM-02, QA-CAM-03, QA-CAM-10
- **How:** The S08 orbit is written as a continuous azimuth parameter on real t (about 50° over 12.60–14.05) with a fixed centre at the pair's midpoint (between his palm and KC), radius 3–6, a declared elevation and a look target that never switches mid-shot; the last sample lands exactly on the clash frame. Every shot is reviewed once with shake off.
- **Check:** QA-CAM-02, QA-CAM-03, QA-CAM-10

### L04-0026 · —
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Prompts\Combat UI quality within approved art direction.md`
- **Gist:** Future UI prompt: preserve Inked Steel, define component states and their source of truth, protect safe areas, motion explains change, test in combat context.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI. Interface prompt; no UI is shown or changed by the cutscene.
- **Check:** —

### L04-0027 · B2, B7, S02, S11
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Prompts\Production prompt for models maps UI and cinematic contact.md`
- **Gist:** Production brief: Inspect, Fix, Test, Improve, Report; one focal point per beat; a quiet frame before a big event; contact ledgers; honest reporting.
- **Verdict:** APPLIED
- **Applies to:** B2 (3.30–4.30 blackness), B7 (hush 19.18–19.30); S02, S11; C5 hush; C8 report; QA-AUD-03, QA-CAM-11
- **How:** The cut has two designed quiet frames: one second of near-black and breath before the 4.30 ignition, and the audio hush [19.18, 19.30) before K-05. One focal point per beat: the blade alone in S02 (QA-CAM-11: brightest thing in frame, centre third), the palm in S08, the blade line in S11. The owner report uses FIXED • IMPROVED • TESTED • FOUND • NEXT and never claims "zero bugs".
- **Check:** QA-AUD-03, QA-CAM-11

### L04-0028 · FX-PUSH, FX-CATCH, FX-PIN
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Prompts\Production prompt for readable arena spectacle and animation contracts.md`
- **Gist:** Spectacle prompt: every effect has an origin, a direction or region, a decisive change and a decay; contact before effects; reasoned camera moves; cues have owner, trigger and cleanup.
- **Verdict:** APPLIED
- **Applies to:** FX-PIN, FX-PUSH, FX-CATCH, FX-THROW; C4 §5; VaderFX324; QA-VFX-05
- **How:** Each Force row is written as origin → direction → decisive change → decay: FX-PUSH starts at the left palm at 11.80, travels +z as low-alpha ripple rings, its decisive change is T4/T5 striking the walls (12.05/12.10, K-04), and it decays before 12.40. FX-PIN's origin is the raised palm (10.30), its change the slam at 10.55. Every row names its owner (VaderFX324), trigger (event name of §8.3) and cleanup (Destroy on restore).
- **Check:** QA-VFX-05, QA-ANI-18

### L04-0029 · blade, K-05, B7
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Prompts\Weapon rigs and constrained animation review.md`
- **Gist:** Weapon interactions: map each hand and prop through free, reaching, attached, sliding and releasing states with a reference space; one owner per relationship; main grip first, support hand second.
- **Verdict:** APPLIED
- **Applies to:** C2 §4 (blade track, hand states); `blade` track; V_WINDUP, V_STROKE_END; QA-ANI-12
- **How:** The right hand owns the hilt for the whole cut (welded, hilt CFrame evaluated from the right arm each frame, brief §9.3 item 8). The left hand is free for the pin, push, catch and flick, reaches the pommel during the wind-up (≈ 18.45–18.55), is attached through the stroke and recovery, and releases visibly afterwards. The support hand follows the evaluated hilt; if it cannot reach, the pose changes, never the weld.
- **Check:** QA-ANI-12, QA-ANI-05

### L04-0030 · S11, S12
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Arena footage and combat information.md`
- **Gist:** Sampled JJS footage: a frame must show opponent, actions and fantasy together; distinguish attack from aftermath; residue must not look like an active hazard.
- **Verdict:** REFERENCE
- **Applies to:** S11–S12; FX-STROKE aftermath; FX-FINAL
- **How:** Look at the S12 frames after 20.20: the K-05 embers, floor scorch and haze must read as aftermath (dim, settling, no travelling motion) and never as a second strike or a live blade; the blade itself is the only active danger and it retracts at 22.80.
- **Check:** QA-VIS

### L04-0031 · S04, S05, D1–D5
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Battleground combat footprints and persistent HUD.md`
- **Gist:** Sampled TSB footage: a quiet floor lets bursts mark contact; a directional trace plus a localized endpoint states cause and effect; debris outlasts the light.
- **Verdict:** APPLIED
- **Applies to:** S04, S05; FX-BOLT, FX-DEFLECT, FX-AURA-FLICKER; C4 §4 (strobe phases); QA-VFX-04
- **How:** The dark hall is our quiet floor: the bolt is the trace, the deflection flare on the blade the endpoint, sparks outlive the flare by a few frames. Proposal for C4: phase the strobes so no lamp within 6 studs of Vader peaks within ±2 frames of a deflection (D1 6.95, D2 7.30, D3 7.90, D4 9.15, D5 9.55), so each flare is the brightest local event at its frame.
- **Check:** QA-VFX-04, QA-VIS

### L04-0032 · S03, S12, AU-BREATH
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Character identity and signature staging.md`
- **Gist:** Sampled hero trailers: decide what the hero watches; intimidating presence is stillness with controlled secondary motion; random breathing amplitude makes an armoured figure look unstable.
- **Verdict:** APPLIED
- **Applies to:** S03, S10b, S12; C2 §6 (breath layer); AU-BREATH; V_DARK_STAND, V_FINAL
- **How:** Vader's presence is stillness plus three controlled secondaries: the breath layer (chest and shoulders ≤ 2° on the fixed 1.2 s in / 1.6 s out rhythm, never randomised), a slow cape edge, and single motivated head moves (the turn at 5.60, the rise at 21.40). What he watches is always defined: the defenders in S03, the opponent in S10b, the lens in S12.
- **Check:** QA-ANI-16, QA-AUD-05

### L04-0033 · K-02, K-05, S11
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Charge mechanical contact and environment storytelling.md`
- **Gist:** Sampled CHARGE short: the environment supports the action (a darker interior improved readability); reaction inserts clarify intent; sparks stay localized at the contact; approach, contact and release in one space.
- **Verdict:** APPLIED
- **Applies to:** K-02, K-05; FX-STROKE, FX-IMPACT-WALL; S04, S11; QA-VFX-07
- **How:** Sparks are localized: at K-02 they originate on C2's top edge (≤ 0.1) and at K-05 on the blade-guard crossing (≤ 0.2), never spread across the frame. S11 is medium-wide so approach (wind-up), contact and release (collapse) read in one space. The film's own darker-interior revision supports the brief's near-black hall as a readability choice, not just a mood.
- **Check:** QA-VFX-07, QA-ANI-10

### L04-0034 · FX-STROKE, FX-PUSH
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Directional slashes and shape hierarchy.md`
- **Gist:** Sampled sword-VFX showcase: one dominant gesture per effect; a near-source cue links cause to distant result; residue must not look like active danger.
- **Verdict:** APPLIED
- **Applies to:** FX-STROKE, FX-PUSH, FX-DEFLECT; C4 §5; QA-VFX-01
- **How:** Without saber trails (SaberTrailPolicy133) the stroke's dominant gesture is carried by the blade line itself across its 7 frames plus sparks that leave along the cut direction; no crescent sheet. The push has one dominant direction (+z) with a near-source cue at the palm, so T4/T5's flight reads as caused by it. Any element pointing against those directions is removed.
- **Check:** QA-VFX-01, QA-VIS

### L04-0035 · C4 palette, FX-*
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Doctor Strange color roles and temporal staging.md`
- **Gist:** Sampled Strange clip: give each effect a stable colour-and-shape job; separate effects by silhouette, thickness, travel and lifetime, not hue alone; body gesture before the glowing element.
- **Verdict:** APPLIED
- **Applies to:** C4 §1 (palette); FX-BLADE, FX-BOLT, FX-AURA-FLICKER, FX-STROKE; QA-VFX-07
- **How:** Three reds share the hall, so shape and motion carry the job: the blade is a fixed thin line with a 7–11 Hz flicker, a bolt is a short dash that travels, a strobe is an area pulse on the walls. Sparks are orange-yellow (hue 20°–50°) to avoid any red-on-body reading. C4's effect-family sheet shows each against the dark hall and under low graphics.
- **Check:** QA-VFX-07, QA-VFX-04

### L04-0036 · S07, S10a, all cuts
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Fight coverage reactions and reflected staging.md`
- **Gist:** Sampled shot-list breakdown: label shots by the information they deliver (setup, contact, reaction, threat, recovery); map positions first; a background figure can set up the next threat.
- **Verdict:** APPLIED
- **Applies to:** S07 (the opponent breaks from the door in the background at 12.25), S10a; C1 §2 (overhead map); QA-ANI-18
- **How:** S07 does exactly what the note describes: the push is the foreground contact while the opponent's charge in the far background sets up S08. C1's overhead diagram fixes every participant's position before lenses are chosen. Contact and reaction are separate jobs: every trooper reaction starts ≥ 2 frames after the gesture's peak, the opponent's after K-05.
- **Check:** QA-ANI-18, QA-CAM-06

### L04-0037 · S08
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Flash orbital scale and Lantern construct staging.md`
- **Gist:** Owner Injustice clips sampled: mawarikomi circles a framed subject; each sector should reveal something; aim stays separate from position; a slow orbit around near-frozen action sells power.
- **Verdict:** APPLIED
- **Applies to:** S08; C1 §4; `clock = "real"`; QA-CAM-10, QA-ANI-19
- **How:** S08 is a mawarikomi around near-frozen action: the lens travels about 50° on real t while the bodies run at rate 0.2. Each sector reveals something: the first shows the leap's height, the middle puts the red blade light across the opponent's face, the last arrives on the clash frame. The look target stays on the pair's midpoint while the position orbits.
- **Check:** QA-CAM-10, QA-ANI-19

### L04-0038 · —
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Inventory motion and temporary affordances.md`
- **Gist:** Sampled inventory concept: a lifted active card with a contextual destination; define drag states and keep the visual proxy separate from authoritative inventory.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI. Inventory interaction design; no inventory or card UI appears in the cutscene.
- **Check:** —

### L04-0039 · S01, S12, set
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Map detail that supports arena combat.md`
- **Gist:** Map detail is a hierarchy (fight area, navigation, identity); open space works; darkness is not a defect if relevant shapes stay understandable through light, value and edges.
- **Verdict:** REFERENCE
- **Applies to:** S01, S12; C4 §4; VaderStage324 dressing
- **How:** The hall's centre lane stays open (the fight area); ribs and panels are navigation rhythm; the bulkhead, console and door are identity. Look at S01 and S12 for whether the defenders and the fallen opponent still separate from the walls in the near-black, using the door spill and strobe edges rather than raised ambient.
- **Check:** QA-VIS

### L04-0040 · S03, S04, S05, S11, D1–D5, K-05, blade
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Maul performance and weapon contact.md`
- **Gist:** Official Maul feature, sampled: hilt, tips, palms, pelvis and feet form one system; hand states are intervals; parries transfer direction through the body; body, contact, spacing, camera, then accents.
- **Verdict:** APPLIED
- **Applies to:** M5; C2 §4–5 (blade, deflections, stroke); C3 (bolt table); C4 §2 (blade look); C1 (S03, S04, S11 lenses); QA-ANI-12, QA-VFX-01, QA-CAM-10
- **How:** Viewed frames (both sheets): at 216.8–220.0 s the red blades are a narrow pale core inside a soft red halo, lighting the face and chest red against a dark hazy set; 220.8–223.2 s pair stage performance with animation. Transfer: the S03 mask lit only from the blade side, haze behind; C4's core ≤ (255, 200, 195), halo narrow so the blade never becomes v264's tube. Each deflection names its contact point on the blade (hilt + 0.6 … tip), the incoming bolt and the outgoing direction, carried by wrist and forearm with ≤ 5° torso. Review with a plain axis line and a tip marker, no trails. A deflection seen edge-on in S04 hides its plane: C1 checks the D1–D3 blade planes against the S04 lens.
- **Check:** QA-ANI-12, QA-VFX-01, QA-VIS

### L04-0041 · S08, S09, S10a, K-01
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Naruto contact chains and clone staging.md`
- **Gist:** Sampled Naruto vs Sasuke: a held clash establishes opposition; close views carry intent, wide views restore space; contacts are specific limb relationships, including visible near misses.
- **Verdict:** APPLIED
- **Applies to:** S08 → S09 → S10a; K-01; C1; C3 §2
- **How:** K-01 is a held opposition with a specific, visible near miss: the opponent's striking fist ≥ 1.0 from the blade and ≥ 2.0 from his palm, held 14.05–14.65. S08 (orbit, intent) and S09 (closer, the strain) carry intent; S10a widens back to the hall so the throw's landing at TL and his approach are re-mapped.
- **Check:** QA-ANI-10, QA-CAM-10

### L04-0042 · B2, B4, S03, S12
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Promotional animation and controlled spectacle.md`
- **Gist:** Promo study: give a release an emotional cause; one clear acting beat before the power; write camera beats as start, revealed fact, end; leave a readable interval after the peak.
- **Verdict:** APPLIED
- **Applies to:** S03 (head turn 5.60), S06 (pinRaise 10.30), S07 (pushWind 11.55), S12; C2 §5; C1
- **How:** Every Force release has one visible cause before it: the head turns to the defenders (5.60) before they fire, the left hand rises (10.30) before T3 lifts (10.55), the push winds (11.55) before the thrust (11.80). After the peak at 19.30 the cut leaves a long readable interval (S12, 4.8 s) instead of another event.
- **Check:** QA-ANI-18, QA-VIS

### L04-0043 · S02, S11, S12, K-05
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Release staging and cinematic contact.md`
- **Gist:** Sampled releases: gesture, peak, consequence; one stable anchor in anticipation; one cue survives the peak; a wider view re-establishes the map; fine detail decays first.
- **Verdict:** APPLIED
- **Applies to:** S02 (ignition), S11 (K-05), S12; FX-IGNITE, FX-STROKE; QA-VFX-02, QA-VFX-06
- **How:** Ignition: gesture (thumb press 4.05–4.22 per C2) → peak (0.18 s growth) → consequence (the silhouette lit). K-05: wind-up → contact with the opponent's silhouette surviving the warm-red flash (transparency ≥ 0.75) → the collapse; S12's wide lens re-establishes the hall. Decay order: sparks first, then embers, smoke last.
- **Check:** QA-VFX-02, QA-VFX-06, QA-CAM-11

### L04-0044 · —
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Research questions that drive quality.md`
- **Gist:** Research as concrete questions: what survives at play distance, what identifies a power without colour, when the camera should move, what "optimized" means.
- **Verdict:** REFERENCE
- **Applies to:** C4 (Force effects), C1 (camera moves)
- **How:** "Identifiable without colour" fits the Force: dark, low-alpha effects are recognised by cause and shape (a gesture, then a ring or ripple at the right place), not hue. Look at an S06/S07 grey-scale still to confirm the pin and push still read.
- **Check:** QA-VIS

### L04-0045 · FX-BLADE, FX-CATCH, FX-STROKE
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Showcase contrast and combat readability.md`
- **Gist:** Sampled previews: dark centres keep contrast, large white centres erase characters; split direction, contact and energy layers with their own ends; budget brightness.
- **Verdict:** APPLIED
- **Applies to:** FX-BLADE (core), FX-CATCH (dark ring), FX-STROKE (flash); C4 §2, §6; QA-VFX-02, QA-VFX-06
- **How:** No white centre anywhere: the blade core is pale red, FX-CATCH is a dark ring with a darker centre at the palm, and the K-05 flash is warm red at transparency ≥ 0.75. Zebra stays ≤ 0.5 % at both hits. Direction (blade line), contact (sparks at the guard) and energy (embers) each have their own end time.
- **Check:** QA-VFX-02, QA-VFX-06

### L04-0046 · S06, S07
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Storm weather hierarchy and cinematic release.md`
- **Gist:** Sampled Storm showcase: several scales at once; a contained preparation then a large release; camera from scene to hands to wide; near-white peaks erase space.
- **Verdict:** REFERENCE
- **Applies to:** S06, S07; FX-PIN, FX-PUSH
- **How:** The pin and push are the same scale ladder: a small hand gesture, the body's weight, a hall-sized consequence (T3 on the ceiling, T4/T5 into the walls). Look at whether S06 shows hand and T3 together and S07 is wide enough to show the whole consequence.
- **Check:** QA-VIS

### L04-0047 · S01, S04, S05, S10, S12, T1–T5, D1–D5
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Stormtrooper corridor staging and blaster readability.md`
- **Gist:** Sampled Tantive IV boarding: defenders alternate sides, low and standing, with an open centre lane; shared gaze sets the threat; silhouettes emerge from haze; narrow bolts read; consequence without gore.
- **Verdict:** APPLIED
- **Applies to:** M2; S01, S04, S05, S10b, S12; T1–T5; FX-MUZZLE, FX-BOLT, FX-IMPACT-WALL, FX-AURA-HAZE; C3 §3–4; C4 §5; C6; QA-VFX-04
- **How:** Viewed frames: 20.156 s defenders kneel in front, stand behind, alternate walls, all aiming at the far door down an open lane (= T1/T2 kneel at alternate crates, T4/T5 standing, centre clear); 33–41 s narrow red bolts as short dashes; 77.7/83.5 s Vader's dark silhouette emerges centred in haze with bodies at the sides (= S12). Our hall inverts the palette (dark walls, dark haze), so his silhouette needs a lit backdrop. Proposal for C4: during S10 raise haze density at z 0–14 so strobes E3–E5 light a red haze wall behind him. Bolts stay narrow; one shared bolt light; muzzle, bolt, impact, smoke as separate rows.
- **Check:** QA-VFX-04, QA-VIS, QA-ANI-11

### L04-0048 · S11, K-05, D1–D5
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Sword arcs and compact attack readability.md`
- **Gist:** Sampled sword showcase: preparation, arc and recovery are separate; recovery is an action, not a gap; inspect the blade-tip path from above and from the play camera; trails stay short and secondary.
- **Verdict:** APPLIED
- **Applies to:** S11; V_WINDUP, V_STROKE_END, V_FINAL; C2 §5; C8 (tip-path probe); QA-ANI-14
- **How:** The stroke has three distinct phases (wind-up 18.45–19.18, the 7-frame fall, recovery to 19.80 landing in V_STROKE_END then V_FINAL), and recovery is acted. The trail advice is overridden by SaberTrailPolicy133 (no trails): the arc must read from the per-frame blade positions, so C8 plots the tip path from above and from the S11 lens.
- **Check:** QA-ANI-14, QA-VFX-01

### L04-0049 · —
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Thor identity and weapon led motion.md`
- **Gist:** Thor spotlight sampled for identity only; brief: define grip and release moment, one owner each side, compare weapon location across ownership changes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO. Thor's hammer throw and catch have no counterpart here (no throw in this cut); the hilt-grip contract is carried by L04-0029.
- **Check:** —

## 04 Characters and Pop Culture\Motion Atlas\Character Combat Profiles

### L04-0050 · S11
- **Path:** `04 Characters and Pop Culture\Motion Atlas\Character Combat Profiles\Batman - economical gadget combat.md`
- **Gist:** Batman profile: compact guard, distinct strike jobs, recovery solving the next decision; whole-body kicks; never snap both shoulders to idle on the contact frame.
- **Verdict:** REFERENCE
- **Applies to:** S11; V_STROKE_END
- **How:** Look at the frames after 19.30: Vader must not snap to a symmetrical stance on contact; the recovery carries the stroke's momentum into V_STROKE_END and only then settles into V_FINAL.
- **Check:** QA-ANI-16

### L04-0051 · —
- **Path:** `04 Characters and Pop Culture\Motion Atlas\Character Combat Profiles\Wonder Woman - defensive purpose and weapon transitions.md`
- **Gist:** Diana profile: defensive purpose, shield and bracelet silhouettes on rigid R6, an equipment ownership ledger, whole-body kicks, no non-G target control.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO. Diana's kit and staging; the opponent keeps any costume weapon as is, which C3 already covers.
- **Check:** —

## 02 R6 Animation\Motion Atlas\Manga Anime and Cartoon

### L04-0052 · all cuts
- **Path:** `02 R6 Animation\Motion Atlas\Manga Anime and Cartoon\01 Translate manga panels into causal R6 shots.md`
- **Gist:** A panel is not a shot: per cut note what is known, what is new and what motion is omitted; record world and screen positions separately; keep one persistent cue across each edit.
- **Verdict:** APPLIED
- **Applies to:** cuts 3.30, 4.90, 6.40, 8.50, 10.20, 11.40, 12.60, 14.10, 15.60, 18.40, 20.20; C1 §2–3; QA-CAM-01, QA-CAM-06
- **How:** C1 writes a cue per cut: 14.10 keeps the palm-to-opponent relation (S08 → S09), 15.60 keeps the opponent at TL (S09 → S10a), 18.40 keeps Vader's approach line (S10b → S11). No decisive event falls inside a cut: the holds end exactly on 14.10 and none of the D1–D5 contacts sits within two frames of 8.50.
- **Check:** QA-CAM-01, QA-CAM-06

### L04-0053 · K-01, K-05
- **Path:** `02 R6 Animation\Motion Atlas\Manga Anime and Cartoon\03 Build impact accents without inventing source timing.md`
- **Gist:** Impact packet: event sentence, effect-free pose pair, one accent, four intervals (approach, contact, restoration, aftermath); a hold states exactly what it holds.
- **Verdict:** APPLIED
- **Applies to:** K-01 (hold 3), K-05 (hold 4); C2/C3 contact rows; C4 FX-CATCH, FX-STROKE; QA-ANI-19
- **How:** K-05's sentence: the blade's mid segment crosses the opponent's raised guard and chest from above at 19.30. Its effect-free pose pair is the τ-frames before and at contact. The hold freezes τ only (bodies, body-space FX, particle TimeScale); camera, flash, shake and audio continue on real t. The same packet is written for K-01 at 14.05.
- **Check:** QA-ANI-19, QA-FPS-02

### L04-0054 · FX-AURA-HAZE, FX-CATCH, FX-PUSH, FX-PIN
- **Path:** `02 R6 Animation\Motion Atlas\Manga Anime and Cartoon\06 Choreograph effects as part of the body performance.md`
- **Gist:** Effects/body contract: write the body event first; decide whether each effect belongs to the character, the world or the motion history; every layer needs a carrier, a space and a release.
- **Verdict:** APPLIED
- **Applies to:** C4 §3, §5 (carrier and space per row); VaderFX324; QA-VFX-08, QA-VFX-05
- **How:** Character-owned: the aura emitters on torso, cape and feet move with him while emitted haze stays in world space, so he walks out of his own mist. World-owned: FX-CATCH's ring is placed at the palm's world position at 14.05 and does not follow; FX-PUSH ripples travel in world space along +z; ceiling dust is world. No motion-history layer exists (no trails). Each C4 row states carrier, space, phase and release.
- **Check:** QA-VFX-08, QA-VFX-05

## 14 Studio Production\Motion Atlas\Production Bridges

### L04-0055 · global
- **Path:** `14 Studio Production\Motion Atlas\Production Bridges\06 Claude must earn animation approval with evidence.md`
- **Gist:** Animation approval contract: report media actually opened; separate source-observed, owner-required and proposed; author in passes (plan, effects-off blockout, transitions, effects); grade dimensions separately.
- **Verdict:** CONSTRAINT
- **Applies to:** global; C2, C3, C6 receipts; brief §9.9; QA-VIS
- **How:** Every chapter receipt states the review mode actually used; C2/C3 tables keep source-observed (M2/M5 frames), owner-required (4–8 frame strikes, crouch standard, no gore) and proposed values apart. Build order follows the passes: event plan, effects-off harness run from the shot cameras, the interrupt set, then effects. Grades stay separate (silhouette, contact, continuity, ownership, runtime); no single "perfect" verdict.
- **Check:** QA-VIS, QA-LIF-03

## 02 R6 Animation\Motion Atlas\Real Motion

### L04-0056 · K-01, K-03, B5, B6
- **Path:** `02 R6 Animation\Motion Atlas\Real Motion\03 Judo balance and redirection as a two-body animation problem.md`
- **Gist:** Two bodies, two support systems; contacts have a start, interval and release in the right frame; never parent one actor to the other.
- **Verdict:** APPLIED
- **Applies to:** K-01, K-03, K-04; C3 §2, §5; VaderChoreography324 (actors evaluated independently); QA-ANI-10
- **How:** The Force catch is never a parent link: the opponent's root is its own segment (ballistic to KC, held 14.05–14.65 with the declared tremor, ballistic again from the 14.65 throw), so Vader's palm tremor cannot drag the body. T3's ceiling contact likewise has an explicit start (10.55), interval and release (12.20). Each actor keeps its own plants.
- **Check:** QA-ANI-10, QA-ANI-05

### L04-0057 · K-06, T3, T4, T5, V_STROKE_END
- **Path:** `02 R6 Animation\Motion Atlas\Real Motion\04 Landing and deceleration as contact then settling.md`
- **Gist:** Landings are arrival, absorption, readiness; R6 compresses by root lowering, leg pitch and thigh-torso overlap, never splits; no rebound; dust cannot hide contact.
- **Verdict:** APPLIED
- **Applies to:** K-06 (15.00–15.35), K-04, T3drop 12.20; V_STROKE_END; C3 §2–3; QA-ANI-06, QA-ANI-08, QA-ANI-09
- **How:** The thrown opponent's landing has three events: arrival at TL (15.00), absorption as the declared 1.0-stud skid to 15.35 with no bounce, readiness only at the kneel-rise (16.20). T3's drop and T4/T5's falls from the walls follow the same rule. Vader's bent-knee V_STROKE_END lowers the root with the thigh tucked into the torso, hip roll ≤ 20°; floor dust never covers the contact frame.
- **Check:** QA-ANI-06, QA-ANI-08, QA-ANI-09

### L04-0058 · C2 poses, D1–D5, B7
- **Path:** `02 R6 Animation\Motion Atlas\Real Motion\06 Translate human and mocap reference into deliberate R6 staging.md`
- **Gist:** Mocap to R6: timestamped observations, a rig contract without knees or elbows, a retain/reinterpret/omit table; named thigh overlap allowed; smoothing must keep the snap.
- **Verdict:** APPLIED
- **Applies to:** C2 §3–4 (pose library, the wrist channel); C6 (M1/M3 translation); QA-ANI-09
- **How:** For the *Rogue One* memory reference: retain the event order and contact intentions; reinterpret the two-handed overhead grip through shoulders and the hilt angle, and the film's wrist-turned deflections through C2's new hilt "wrist" channel (the weld C0 turned by two angles, |p|, |y| ≤ 50°); omit fingers and forearm twist. C2's channel is the right answer to a rig without wrists and is kept.
- **Check:** QA-ANI-09, QA-ANI-12

## 90 Research Archive\Campaigns\Plugin Ecosystem and Game Studies 2026-10-17

### L04-0059 · global
- **Path:** `90 Research Archive\Campaigns\Plugin Ecosystem and Game Studies 2026-10-17\Cross-game animation and VFX transfer.md`
- **Gist:** Sampled cross-game matrix: body first with a fixed camera and effects off, then a contact core, then camera and secondary layers; grade dimensions separately.
- **Verdict:** APPLIED
- **Applies to:** brief §9.9 steps 3–4; VaderUltPreview324 (effects-off flag); QA-VIS
- **How:** The harness review order is fixed: bodies B5–B7 with effects off from a fixed diagnostic camera, then with the contact cores (deflection flares, FX-CATCH, FX-STROKE), then the shot cameras, then aura, strobes and post. A failure is assigned to its layer (pose, anchor, staging) before anything is re-authored.
- **Check:** QA-VIS

### L04-0060 · FX-BLADE, FX-AURA-RIM, FX-STROKE
- **Path:** `90 Research Archive\Campaigns\Plugin Ecosystem and Game Studies 2026-10-17\Forge property animation visual laboratory.md`
- **Gist:** Sampled Forge demos: the effect's timeline and each particle's lifetime are separate dimensions; animate few properties; two pulses read as two hits.
- **Verdict:** APPLIED
- **Applies to:** FX-BLADE, FX-AURA-RIM (blade light flicker), FX-IGNITE, FX-STROKE; C4 §2, §9 (PRESETS); QA-VFX-03
- **How:** The blade light's ±12 % flicker at irregular 7–11 Hz is a source-timeline curve on the PointLight; the haze's colour and size over life are per-particle sequences; C4 keeps them in separate tables. The ignition animates only beam length and the emitter flare. K-05 is one hit, so its flash and spark burst are one pulse; a double peak would read as two strikes. Forge is the authoring tool; values are typed into VaderFX324.
- **Check:** QA-VFX-03, QA-VFX-02

### L04-0061 · S09, S10a, S07
- **Path:** `90 Research Archive\Campaigns\Plugin Ecosystem and Game Studies 2026-10-17\Jujutsu Shenanigans punch and camera study.md`
- **Gist:** Sampled JJS capture: road edges anchor travel and spacing; restore a spatial reference quickly after disruption; finishers differ by consequence, not brightness.
- **Verdict:** APPLIED
- **Applies to:** S07, S09, S10a, S11; FX-PUSH (screen pulse); C1; QA-CAM-06
- **How:** The ribs every 4 studs and the floor seams are our road edges: the throw in S09 reads as distance because ribs pass behind the opponent left → right. After the push's ColorCorrection/Blur pulse (11.80) the image returns to clean within a few frames so the S07 geography is readable before the charge. K-05 is distinguished by consequence (the collapse, then the dark), not by a bigger flash.
- **Check:** QA-CAM-06, QA-VFX-02

### L04-0062 · S07, S11, V_PUSH, V_WINDUP
- **Path:** `90 Research Archive\Campaigns\Plugin Ecosystem and Game Studies 2026-10-17\Strongest Battlegrounds and anime translation.md`
- **Gist:** Sampled TSB vs anime: transfer where force starts, the commitment and the defender's direction, not joint angles; block arms sweep via shoulder and torso counter-rotation; three-view pose test.
- **Verdict:** APPLIED
- **Applies to:** V_PUSH, V_WINDUP, V_STROKE_END; S07, S11; C2 §3; QA-VIS
- **How:** The push transfers force start (left palm), commitment (weight onto the front foot, torso twist ≤ 25°) and the receivers' direction (+z into the walls). The wind-up and stroke get the note's three-view test: the S11 lateral lens, a frontal diagnostic and the S12 lens, so the overhead pose does not collapse into overlapping blocks from any of them.
- **Check:** QA-VIS, QA-ANI-12

## 04 Characters and Pop Culture\Quality Expansion\Characters

### L04-0063 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Poseidon.md`
- **Gist:** Poseidon dossier from museum sources: monumental stance with living water, trident grip and release, wave and maelstrom shapes, surf balance.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO. Another hero's dossier; nothing about Vader, the corridor or the Force transfers that other notes do not already carry.
- **Check:** —

## 90 Research Archive\Campaigns\Quality Expansion\References

### L04-0064 · S01, S03
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R001 Frontlines  grounded camera and material hierarchy.md`
- **Gist:** Sampled Frontlines trailer: a bounded opening reads as a destination; a dark interior stays legible through a localized overhead light; dark figures separate by edges, not emissive shaders.
- **Verdict:** REFERENCE
- **Applies to:** S01, S03; C4 §4
- **How:** Look at S01's ceiling panels as localized pools (each bank dies, leaving the floor below it dark) and at the S03 mask: Vader separates by a narrow blade/strobe edge, never by a glow on the character (characters must not glow; no Highlight).
- **Check:** QA-VIS

### L04-0065 · B1, B2, S01, S02
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R003 Doors Floor 2  visibility tension and environmental staging.md`
- **Gist:** Sampled DOORS trailer: restraint is not emptiness; small accents gain power in subdued palettes; a near-unreadable silhouette under a luminous form works when the withholding is purposeful; receding lamps give rhythm.
- **Verdict:** APPLIED
- **Applies to:** B1, B2; S01, S02; C4 §4 (panels, strobes); brief §9.9 step 1 (G1); QA-CAM-11
- **How:** B1–B2 is purposeful withholding: from 3.30 to 4.30 the frame holds only strobe edges and breath, and at the ignition the silhouette is readable only through the blade's light. The receding strobe lamps E1–E8 give the corridor its rhythm without lighting it. At G1 the mannequins stand in the dark hall before any dressing, so silhouettes are judged beside the rig at shot distance.
- **Check:** QA-CAM-11, QA-VIS

### L04-0066 · S01, C2
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R004 Arsenal  expressive block rigs and readable weapon staging.md`
- **Gist:** Sampled Arsenal trailer: block rigs carry role through pose; a doorway frames a group entrance; solve grips before flourish; with a small or masked face, head angle and shoulders carry the acting.
- **Verdict:** REFERENCE
- **Applies to:** S01 (the door frame behind the opponent); C2 §3 (mask acting)
- **How:** The mask gives Vader no facial acting, so look at whether each beat's intent reads from head angle and shoulders alone (the 5.60 turn, the 21.40 rise). The blast door frames the opponent and the defenders in S01 as the doorway frames the group here.
- **Check:** QA-VIS

### L04-0067 · K-12, S12, TG_COLLAPSED
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R007 Arcane Odyssey world scale, palette chapters, and heroic staging.md`
- **Gist:** Sampled Arcane Odyssey trailer: three environment scales; offset chest, pelvis and feet for engagement; finishes need readable consequences; beaten bodies show recovery potential.
- **Verdict:** APPLIED
- **Applies to:** K-12; TG_COLLAPSED, TR_DOWN; S12; C3 §2–3; QA-VFX-07
- **How:** The finish reads as a consequence without gore: the opponent is down, still except one weak breath at or after 21.0 (alive, beaten), and the troopers lie still in the dark, never dead on screen. Vader's chest, pelvis and feet are offset in V_STROKE_END (weight forward, knees bent) rather than stacked, so the end pose still reads as engaged.
- **Check:** QA-VFX-07, QA-ANI-07

### L04-0068 · T1–T5, S04
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R008 Tower Defense X ensemble silhouettes and battlefield hierarchy.md`
- **Gist:** Sampled TDX trailer: ensembles need a shared objective; silhouettes before labels; colour roles for identity, contact and residue; foreground acts, midground acts out, background gives scale.
- **Verdict:** REFERENCE
- **Applies to:** T1–T5; S01, S04; C3 §3
- **How:** Look at whether the five troopers read as one group with one objective (holding the door, aiming down the lane) in dark uniform silhouettes, so the opponent's own costume stands apart as the one real fighter.
- **Check:** QA-VIS

### L04-0069 · S01, S03
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R012 Loomian Legacy Worlds Apart  historical portal continuity and encounter staging.md`
- **Gist:** Historical Loomian teaser: thresholds need a framed boundary; close views should keep a contextual landmark; establish destinations; participants must look aware of each other.
- **Verdict:** REFERENCE
- **Applies to:** S01 (blast door), S03 (close-up context)
- **How:** The blast door with its 0.6-stud crack of cold light is the framed threshold. Look at whether S03's mask close-up keeps one context cue (a strobe edge, a rib, the corridor depth) so the reaction stays tied to the hall.
- **Check:** QA-VIS

### L04-0070 · S02, S08
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R013 Creatures of Sonaria  biome identity and nonhuman silhouette design.md`
- **Gist:** Sampled Sonaria trailer: silhouettes must survive greyscale; airborne action needs landmarks for height; reserve a value difference around the most important body region.
- **Verdict:** REFERENCE
- **Applies to:** S02, S08 (the leap's height)
- **How:** Look at a greyscale S02 still (Vader's helmet and shoulders against haze) and at S08, where the ribs and crossbeams are the landmarks that show the leap's apex (≈ 4.5 above the floor).
- **Check:** QA-VIS

### L04-0071 · FX-BOLT
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R016 Dungeon Quest Yokai Peak  combat scale and equipment readability.md`
- **Gist:** Sampled Dungeon Quest trailer: linear attacks read on subdued arenas; one dominant footprint beats scattered sparks; partial concealment sells scale, then confirm it.
- **Verdict:** REFERENCE
- **Applies to:** FX-BOLT; S04
- **How:** The orange linear attacks on dark stone are the bolts-in-the-dark case: look at whether each S04 bolt has a visible origin and a path to the blade without scattered decorative sparks along it.
- **Check:** QA-VIS

### L04-0072 · S06, S07
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R020 Fisch launch trailer  small actions, water staging, and surprise scale.md`
- **Gist:** Sampled Fisch trailer: small clear actions can trigger large consequences if causality holds; a splash matters after restraint; check tether attachments first.
- **Verdict:** REFERENCE
- **Applies to:** S06, S07; FX-PIN, FX-PUSH
- **How:** Look at the pin and push for the causal link from a small hand action to a large consequence; the Force has no tether, so the link is timing (gesture peak, then ≥ 2 frames, then response) and a visible ripple from the palm.
- **Check:** QA-ANI-18

### L04-0073 · S03, S10b, S12, FX-AURA-RIM
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R021 Dress To Impress Halloween  cinematic faces, motivated light, and material contrast.md`
- **Gist:** Sampled DTI cinematic: separate dark figures with a narrow motivated rim, not outlines; test several lights; sometimes darken or move the background instead of adding light to the character.
- **Verdict:** APPLIED
- **Applies to:** FX-AURA-RIM; S03, S10b, S12; C4 §4; C1 §6 (backdrop audit)
- **How:** Vader's separation comes only from motivated light: the blade's red PointLight and the one rim light behind him in reveal shots, never a Highlight or outline. Where his black silhouette merges with a dark wall, C1/C4 first change the backdrop (a strobe or lit haze behind him, the door spill in S12) before adding light on him.
- **Check:** QA-VIS, QA-VFX-04

### L04-0074 · S05, S09
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R024 Sonic Speed Simulator Sky Sanctuary  speed through architecture and route rhythm.md`
- **Gist:** Sampled Sonic trailer: travel reads through landmark passage and pose, not blur; partial camera tracking keeps the background changing; effects never hide the feet.
- **Verdict:** APPLIED
- **Applies to:** S05 (lateral track), S09 (throw); C1 §3; K-07
- **How:** In S05 the lens tracks at his pace but the ribs (every 4 studs) and wall panels still slide past behind him, so the unbroken advance reads through landmarks, not motion blur. The aura's ground mist stays below ankle height in S05 so the plants remain visible.
- **Check:** QA-CAM-06, QA-ANI-05

### L04-0075 · T1–T5
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R025 BedWars The Cage  ensemble acting, grounded contact, and a dramatic reveal.md`
- **Gist:** Sampled BedWars animation: each participant has a role and an attention target; random motion makes crowds less alive; low cameras expose support; reveals must leave a changed state.
- **Verdict:** APPLIED
- **Applies to:** T1–T5; C3 §3; QA-ANI-11
- **How:** Each trooper gets a role and an attention line: T1/T2 cover from behind the crates, T3 holds the front, T4/T5 stand and fire, all aiming down the lane at Vader. Their idle motion is intention (aim corrections after each deflection, a flinch at D3), not random noise; plants hold while firing (K-11).
- **Check:** QA-ANI-11, QA-ANI-18

### L04-0076 · S03, S12, M6
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R026 Wydkendrixk Roblox cinematic comparison.md`
- **Gist:** Owner's Wydkendrixk reference (M6), sampled: foreground body and distant destination tell distance; grounded recovery differs from flight; a near-black close-up merges a dark head with the crop.
- **Verdict:** APPLIED
- **Applies to:** M6; S03 (mask close-up), S12; C1, C4; QA-VIS
- **How:** The note's 12.5 s failure is exactly S03's risk: a black helmet close to the lens in a dark frame loses its edge. Keep a restrained rim (blade from below, a strobe edge) or a lighter haze patch behind the head, never bloom; check head direction at thumbnail size. S12's grounded, broad opponent silhouette marks the change of state after the clash.
- **Check:** QA-VIS, QA-CAM-11

### L04-0077 · —
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R027 Sukuna showcase and graphic staging.md`
- **Gist:** Sampled Sukuna showcase: reveals bracket everyday, theatrical, everyday; pose masses judged from the shot camera; extreme graphic frames are rare punctuation.
- **Verdict:** REFERENCE
- **Applies to:** C2 (poses from the shot camera)
- **How:** Look at pose masses from the actual shot lenses (the S08 orbit's last sample especially). The graphic inversion frames themselves are excluded here (no comic treatment, brief rule 8).
- **Check:** QA-VIS

### L04-0078 · S02
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R028 Asta ultimate and controlled spectacle.md`
- **Gist:** Sampled Asta cutscene: a clean visual premise before complexity; one directional event beats many sparks; before, change and after must be distinguishable, never all white.
- **Verdict:** REFERENCE
- **Applies to:** S02 (ignition)
- **How:** S02 is the cut's clean premise (black, then one red line). Look at whether the frames before, at and after 4.30 are distinguishable and nothing approaches white.
- **Check:** QA-CAM-11

### L04-0079 · S07, S11, K-05
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R029 Batman super and mechanical choreography.md`
- **Gist:** Owner Injustice Batman super, sampled: a wide frame holding everyone explains payoffs; contact and reaction are paired; a chest hit chains head, chest, pelvis, feet in order.
- **Verdict:** APPLIED
- **Applies to:** S07 (wide), S11; K-05 reaction; C3 §2; QA-ANI-18
- **How:** S07 holds Vader, T4/T5 and the far opponent in one frame, so the push's payoff and the next threat read together. K-05's reaction chains through the body: the guard and chest take the force at 19.30, the head follows a frame later, then the pelvis drops and the feet lose support during the collapse (19.37–20.10); nothing rotates all at once. Proposal for C3: declare the head response as a snap row (≤ 45°, ≤ 3 τ-frames, starting one τ-frame after the chest) so QA-ANI-02 treats it as declared (Open question 6).
- **Check:** QA-ANI-18, QA-ANI-02

### L04-0080 · C2 §1, G1
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R031 Nisky Roblox animation bridge.md`
- **Gist:** Sampled Blender-to-Roblox tutorial: labelled diagnostic rigs expose axis errors; validate a small pose set on the target rig before a long sequence.
- **Verdict:** APPLIED
- **Applies to:** C2 §1 (+z-facing convention); brief §9.5; ActorsShim324V; G1
- **How:** This cut faces +z (brief §9.5 note), the reverse of 323. Before any shot data, a five-pose validation set (left arm raised for V_PIN, palm forward for V_CATCH, both arms overhead for V_WINDUP, a low stance, the hilt hold) is applied to a +z-facing mannequin and compared with C2's worked examples. Proposal for C7: give the ActorsShim324V mannequins distinct part colours per face (front, back, sides; `Color` only, no textures), removed with the harness.
- **Check:** QA-ANI-09, QA-ANI-12

### L04-0081 · K-07, K-08, K-11
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R032 Joey Carlino foot contact study.md`
- **Gist:** Sampled foot-slip tutorial: name the support region per phase; compare world position over each plant; stride must match root travel; rigid feet lift whole.
- **Verdict:** APPLIED
- **Applies to:** K-07 (Vader), K-08 (opponent at TG0), K-10, K-11 (troopers); C2/C3 plant tables; QA-ANI-05, QA-ANI-07
- **How:** Every plant names its foot and interval; the probe compares the sole's world position at the start and end of each interval (≤ 0.05 per frame, ≤ 0.10 total). The R6 foot lifts as one block; there is no toe roll to hide drift. The second walk's stride is the case to watch (L04-0024).
- **Check:** QA-ANI-05, QA-ANI-07

### L04-0082 · D1–D5, K-05, blade
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R034 Pierrick motion paths and weapon arcs.md`
- **Gist:** Sampled motion-path tutorial: inspect the far tip, not only the hand; separate path shape from spacing; name each path feature intent or accident; judge in the final camera.
- **Verdict:** APPLIED
- **Applies to:** blade track; D1–D5; K-05; C8 (tip-path plot); QA-ANI-14
- **How:** The blade tip is about four studs from the hand, so a wrist step of 23°/frame (C2's worst, D5 recovery) moves the tip ≈ 1.6 studs per frame. C8 plots hilt and tip paths for each deflection and the stroke; every kink is labelled (deflection contact, guard return) or fixed, and the 7-frame stroke's spacing is judged from the S11 lens.
- **Check:** QA-ANI-14, QA-ANI-01

### L04-0083 · C2 poses
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R036 Riot character animation and readable intention.md`
- **Gist:** Riot lesson, sampled: attitude must read before effects; appeal comes from unequal but balanced shapes; easing should express a cause, not a preset.
- **Verdict:** REFERENCE
- **Applies to:** V_DARK_STAND, V_WALK_LOW, V_FINAL
- **How:** Look at the effects-off stills: V_WALK_LOW (blade low on the right, the left hand free) is asymmetric but balanced over the feet, and his attitude should read with no aura, blade glow or strobes.
- **Check:** QA-VIS

### L04-0084 · global, C3 §6
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R039 Roblox cutscene tutorial and camera handoff.md`
- **Gist:** Sampled cutscene tutorial: prototype with proxies; staging must survive different positions and target sizes; review camera and body separately; ownership and cancellation matter.
- **Verdict:** APPLIED
- **Applies to:** C3 §6 (target scales); C1; VaderStage324 (remote stage at O); QA-ANI-10, QA-CAM-05
- **How:** The remote stage at O removes the world-position variable; target size remains: KC, TL, the kneel height and the K-05 receiver are solved at bind time for scales 0.8, 1.0, 1.3, 1.6 and 2.0, and the S08–S11 lenses are checked at each scale so a 2.0 opponent is not cropped. Camera paths are first reviewed with static proxies.
- **Check:** QA-ANI-10, QA-CAM-05

### L04-0085 · K-01, K-03, S06, S08
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R040 Gravity cinematics and spatial legibility.md`
- **Gist:** Sampled gravity comparison: objects held by power need a causing gesture, body-relative scale and a foreground depth cue; establish still support first; keep one stable relationship while the rest moves.
- **Verdict:** APPLIED
- **Applies to:** K-01, K-03; S06, S08; C1 §4; C3
- **How:** Vader is planted at VB before the catch (still support first), his palm is the causing gesture, and during the S08 orbit the pair relationship is the one stable thing while the lens moves. In S06 T3's body against the ceiling gives the depth cue for the lift.
- **Check:** QA-CAM-10, QA-ANI-05

### L04-0086 · S12
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R043 Charge mechanical contact and restrained acting.md`
- **Gist:** Sampled CHARGE film card: one dominant relationship per shot; organic versus mechanical silhouettes; displacement before sparks; a small aftermath gesture defines character.
- **Verdict:** REFERENCE
- **Applies to:** S12 (head lowers, then rises at 21.40)
- **How:** Look at S12's aftermath gesture: the head lowering to the opponent and rising toward the lens at 21.40 is the one small movement that defines him after the stroke; nothing else competes.
- **Check:** QA-VIS

### L04-0087 · S01, S12
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R045 Coffee Run lateral staging and environmental rhythm.md`
- **Gist:** Sampled Coffee Run: readable lateral travel; returning to a landmark lets a changed pose show the result; never match the nearest background's value.
- **Verdict:** APPLIED
- **Applies to:** S01 ↔ S12 (the door end); C1
- **How:** S12's lens near the door (2.4, 1.6, 40.4) deliberately returns to S01's viewpoint (1.6, 3.6, 41.6): the same lane where the defenders aimed into the dark now holds him standing over the fallen opponent. QA-VIS places the S01 and S12 stills side by side; his black silhouette is checked against the nearest wall value.
- **Check:** QA-VIS

### L04-0088 · V_PUSH, V_CATCH, V_WINDUP
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R046 Hero drawn poses and dimensional staging.md`
- **Gist:** Sampled HERO film: in grounded poses every limb has a job (support, gather, brace, counter); compression is not uniform; check weight from the final camera.
- **Verdict:** APPLIED
- **Applies to:** V_PUSH, V_CATCH, V_WINDUP, V_STROKE_END; C2 §3
- **How:** Every Vader pose names each limb's job: in V_PUSH the left arm thrusts, the right holds the blade low as counterweight, the front foot takes the weight and the rear foot braces; in V_CATCH the palm stops, the blade arm holds back across. Weight is judged from the S07 and S08 lenses.
- **Check:** QA-VIS, QA-ANI-07

### L04-0089 · —
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R048 Charge making of and surface hierarchy.md`
- **Gist:** Sampled CHARGE making-of: facial sculpt form before wrinkles; a sculpt view is not a topology audit; review form, texture, deformation and lighting as separate representations.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER. Sculpting and facial topology; no model is built for this cut.
- **Check:** —

### L04-0090 · B7, V_WINDUP
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R050 Snow acting workflow and hand contact.md`
- **Gist:** Sampled Snow workflow: small acting tasks expose contact problems; keep presentation and diagnostic views side by side; stage grip changes as actions.
- **Verdict:** REFERENCE
- **Applies to:** V_WINDUP (left hand joins the hilt); C2 §4
- **How:** The left hand joining the hilt for the two-handed wind-up is a grip change: look at it as an action (reach, contact, settle) from the S11 lens and a diagnostic side view together, so it neither floats beside the pommel nor passes through it.
- **Check:** QA-ANI-12

### L04-0091 · FX-BLADE, FX-STROKE
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R053 Red slash hierarchy.md`
- **Gist:** Sampled red-slash GIF: one strong shape must survive small size; the brightest region needs a job; directional strokes differ from radial contacts; residue stays dimmer than the action.
- **Verdict:** APPLIED
- **Applies to:** FX-BLADE (core + two glow Beams); FX-STROKE; C4 §2; QA-VFX-01
- **How:** The blade's brightest region has one job, marking the cutting line: the pale-red core stays narrow and the two red glow layers step down in brightness and up in width, so the blade never becomes a uniformly bright tube (v264's fault). It must still read as a line at the S02 distance (≈ 20 studs on a 30–34° lens). At K-05 the contact accent is compact and radial at the guard, distinct from the blade's direction; embers stay dimmer than either.
- **Check:** QA-VFX-01, QA-CAM-11

### L04-0092 · FX-CATCH, FX-PUSH, FX-STROKE
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R054 Explosion timing and scale.md`
- **Gist:** Sampled explosion GIF: announce, expand, decay; core and perimeter never both dominate; sparks keep a few dominant directions; chart each layer; choose ground or airborne rings deliberately.
- **Verdict:** APPLIED
- **Applies to:** FX-CATCH (CATCH_PALM → CATCH_RING → CATCH_FLOOR), FX-PUSH, FX-STROKE; C4 §5; QA-VIS
- **How:** FX-CATCH already follows the order: CATCH_PALM announces at the palm (frozen through the hold), CATCH_RING expands as an airborne ring and CATCH_FLOOR as a ground ring one frame after the hold, then both decay. K-05 sparks keep two or three dominant directions along the cut. Proposal for C4: publish onset, peak, decay and end per layer for FX-CATCH, FX-PUSH and FX-STROKE, with no two primary layers peaking on the same frame (Open question 3).
- **Check:** QA-VIS, QA-VFX-02

### L04-0093 · FX-CATCH, S09, S11
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R060 Red slash contact shapes.md`
- **Gist:** Sampled red-slash showcase: a 3D arrangement projects differently per view; an action plane seen edge-on collapses to a thin line; design for the cameras actually used.
- **Verdict:** APPLIED
- **Applies to:** CATCH_RING (C4 §6.7); S09 lens; S11 stroke plane; C1/C4; QA-VIS
- **How:** C4's CATCH_RING lies "in the plane between them" (normal palm → torso, roughly +z) and bursts at 14.1167, which is inside S09, a −x lateral lens looking about +x: that plane is seen almost edge-on and the ring collapses to a vertical line (Open question 2). The overhead stroke plane (vertical, along +z) is seen face-on from the S11 lateral lens, which is right.
- **Check:** QA-VIS

### L04-0094 · FX-IMPACT-WALL, FX-STROKE
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R063 Cross impact and ground geometry.md`
- **Gist:** Sampled cross impact: a compact central symbol organises a wide release; dark ground patches can read as holes; coplanar layers flicker.
- **Verdict:** REFERENCE
- **Applies to:** FX-IMPACT-WALL (`DarthVader189Assets.Scorch`/`WallDent` props); C4 §5
- **How:** Look at the bolt scorches and any floor mark at K-05: a dark patch on a dark floor can read as a hole, and a scorch prop flush with the wall can z-fight. The props sit slightly proud of the surface and stay dimmer than the spark.
- **Check:** QA-VIS

### L04-0095 · FX-PIN, K-03, K-04, K-06
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R068 Earth spikes material and contact.md`
- **Gist:** Sampled earth-spike demo: start from the substrate; an object leaving a surface needs a displaced-material collar; related fracture angles; scale matches the world; decide endings.
- **Verdict:** APPLIED
- **Applies to:** FX-PIN (ceiling at 10.55), K-04 wall hits (12.05/12.10), K-06 floor landing (15.00); C4 §5
- **How:** The substrate is ship metal, so contacts answer with sparks and fine grey dust, never rock chunks: T3's back on the ceiling sheds dust and a small panel dent prop; T4/T5's wall hits throw a spark burst and dust off the panel; the opponent's landing raises a low dust skid along +z. Each ends in a few tenths of a second (the owner's quick-clear rule).
- **Check:** QA-VIS, QA-VFX-05

### L04-0096 · FX-AURA-HAZE, FX-AURA-RIM
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R071 Transformation aura and character framing.md`
- **Gist:** Sampled transformation aura: effects should make the character more present; keep head, hands and chest visible; an opaque outline shell flattens the actor; tall columns steal focus.
- **Verdict:** APPLIED
- **Applies to:** FX-AURA-HAZE, FX-AURA-RIM; C4 §3; QA-VFX-08, QA-CAM-10
- **How:** The aura is built around the body, not over it: haze densest at the feet and off the cape and shoulders, sparse in front of the chest and helmet, no column rising above him, never a shell tracing his outline. In S03 and the clash frame the helmet and the catching palm stay clear of haze, so the aura adds presence instead of hiding the pose.
- **Check:** QA-VFX-08, QA-CAM-10

### L04-0097 · FX-BLADE, FX-AURA-HAZE
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R073 Tesla arcs spatial endpoints.md`
- **Gist:** Sampled Tesla-arc breakdown: arcs are anchor graphs with stable endpoints; test effects on stationary, translating and rotating objects to catch mixed coordinate spaces.
- **Verdict:** APPLIED
- **Applies to:** FX-BLADE (Beams on hilt attachments), FX-AURA-HAZE (body emitters); VaderFX324; QA-VFX-03
- **How:** The blade Beams hang between two attachments on the welded hilt, so their endpoints are stable by construction. C8 tests the blade and aura in three motion states: stationary (S03), translating (the walks) and rotating fast (the 23°/frame wrist in D5, the turn to the charge), and at 30/60/144 Hz, to catch any mixed body/world space.
- **Check:** QA-VFX-03, QA-ANI-12

### L04-0098 · —
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R076 Daily rewards hierarchy.md`
- **Gist:** Owner-supplied daily-reward screen: asymmetric calendar climax, ambiguous countdown-as-button, punitive warning weight; Figma component exercise.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI. A reward-screen layout study; no menu UI appears in the cutscene.
- **Check:** —

### L04-0099 · —
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R079 Ability key hierarchy.md`
- **Gist:** Owner crop of two ability cards under a slanted meter: key tab hierarchy, label sizing, distinct cooldown versus unavailable states.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI. HUD ability-card study; the HUD is hidden during the cutscene.
- **Check:** —

### L04-0100 · —
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R087 Anime unit inventory.md`
- **Gist:** Portfolio inventory board: thin cyan frame, currency readouts, risky adjacent equip/unequip actions, empty-state limits.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI. Inventory UI concept; nothing in it touches the cutscene.
- **Check:** —

## 14 Studio Production\Quality Expansion\Workflows

### L04-0101 · C2 global, B2–B7
- **Path:** `14 Studio Production\Quality Expansion\Workflows\Animation principles and Blender quality.md`
- **Gist:** Twelve principles for R6: compress through pose, anticipation prepares attention, timing versus spacing, record seconds and fps, formidable power through small preparation and a decisive result, brief stillness beats long slow motion.
- **Verdict:** APPLIED
- **Applies to:** C2 §3–5; V_* poses; brief rule 6; QA-ANI-01, QA-ANI-19
- **How:** Vader is armoured and rigid, so compression is posed (lowered root, bent support leg, packed silhouette in V_STROKE_END), never scaled. Anticipation prepares attention first (the 5.60 head turn, the 10.30 hand rise). His power is the note's "small controlled preparation, decisive result": a 6-frame wrist deflection, a one-arm push. All timing is recorded in seconds on the 60 fps grid, and the only slow motion is the brief 12.85–13.90 window.
- **Check:** QA-ANI-01, QA-ANI-19

### L04-0102 · S00–S12
- **Path:** `14 Studio Production\Quality Expansion\Workflows\Cutscene directing and camera craft.md`
- **Gist:** Directing method: a dramatic question, a job per shot, a stable origin with named markers, explicit cuts versus continuous moves, mawarikomi proved by parallax, one timeline; duration is not quality.
- **Verdict:** APPLIED
- **Applies to:** S00–S12; brief §3.2, §3.4, §4.3; C1 §2–3; QA-CAM-01
- **How:** The cut's dramatic question is the brief's: does any resistance change his pace? Every shot answers part of it. The stable origin and named markers already exist (O, hall space H, TG0, V0, VA, VB, KC, TL, VS); every lens is written in H. Cuts are explicit (§8.3) and the only continuous orbit (S08) proves its rotation through rib parallax. The 25 s length follows the note: shorter and clear beats long and repetitive.
- **Check:** QA-CAM-01, QA-CAM-10

## 02 R6 Animation\Development Encyclopedia\Animation Research

### L04-0103 · global
- **Path:** `02 R6 Animation\Development Encyclopedia\Animation Research\02 Compose procedural motion without accumulating stale poses.md`
- **Gist:** Procedural layers compose from a fresh authored base each frame, with one owner per joint and a stated order; never multiply into the last output.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderChoreography324 (layers: breath, tremor, noise, deflection additives); QA-FPS-03, QA-ANI-16
- **How:** The composer evaluates every actor as a pure function of τ from the authored keys each frame; the breath layer (≤ 2°), the K-01 tremor (≤ 2°) and the defenders' noise are signals added to that fresh base, never to the previous frame's output. Random-order sampling must equal the forward pass (QA-FPS-03), which proves no state accumulates.
- **Check:** QA-FPS-03, QA-ANI-16

### L04-0104 · global
- **Path:** `02 R6 Animation\Development Encyclopedia\Animation Research\03 Prove animation replication with three observers.md`
- **Gist:** Compare performer, server and a remote observer for one action; name each replicated channel's sender and late behaviour; Motor6D Transform does not replicate; animation markers never authorise damage.
- **Verdict:** REFERENCE
- **Applies to:** VaderDirector324 (participant-only); QA-CON-05
- **How:** The cut is local presentation on each participant's client (caster and target) from the server payload; Transform does not replicate and nothing needs to, because each client composes its own copy on the same clock and the server alone applies damage at 19.30. Look at the owner's Play session with two participants for whether both see the same cut.
- **Check:** QA-CON-05

### L04-0105 · B3, B4, C2 layers
- **Path:** `02 R6 Animation\Development Encyclopedia\Animation Research\04 Design a per-joint blend matrix for combat.md`
- **Gist:** Write a per-joint, per-phase ownership matrix before choosing priorities; blending two planted poses is not a planted transition; test entries from asymmetric locomotion phases.
- **Verdict:** APPLIED
- **Applies to:** C2 §5 (layer stacks); VaderChoreography324 masks; QA-ANI-05
- **How:** C2's layer stacks are this matrix: legs and root belong to the walk layer; the right arm and wrist to the deflection layer (mask {Right}, ≤ 5° root-yaw additive) so the stride is never touched; the left arm to the Force layer (the pin is held while he steps at 10.95). Each deflection enters from a different walk phase (left or right foot forward), so all five are checked, not just one.
- **Check:** QA-ANI-05, QA-ANI-01

### L04-0106 · blade, hilt
- **Path:** `02 R6 Animation\Development Encyclopedia\Animation Research\06 Export equipment animation with a stable joint topology.md`
- **Gist:** Equipment is part of the rig contract: record anchor, joint and rest offsets; parent switches preserve world pose; freeze topology per revision; test interrupts.
- **Verdict:** APPLIED
- **Applies to:** C2 §4 (hilt grip); VaderDirector324 (dress); QA-LIF-03
- **How:** The hilt's contract is recorded once: anchor RightArm, grip `CFrame.new(0, −1, 0)·sV · Angles(−45°, 0, 0) · Wrist(τ)` (C2 §4), welded for the whole cut, with no parent switch; the costume saber stays hidden by the 310 filter. Interrupts at 4.31 (just after ignition) and 19.31 must remove the hilt, Beams and blade light with everything else.
- **Check:** QA-LIF-03, QA-VFX-05

### L04-0107 · τ map, events
- **Path:** `02 R6 Animation\Development Encyclopedia\Animation Research\07 Preserve anime timing through curve representation changes.md`
- **Gist:** Curve conversion changes between-key motion; plan beats; annotate intended discontinuities; holds are not frame-rate artefacts; retiming must move its events too.
- **Verdict:** APPLIED
- **Applies to:** brief §8.2 (rate map, holds); C7 conversion table; declared snaps; QA-FPS-02
- **How:** Body keys live in τ and are interpolated with quaternion slerp, so the slow window changes only playback rate, not pose paths. Intended discontinuities are declared (the K-01 settle, K-05 reaction snaps) so cleanup never smooths them. If reconciliation moves any F± event, the body keys tied to it move with it via the C7 table, never the event alone.
- **Check:** QA-FPS-02, QA-ANI-02

### L04-0108 · K-05, V_WINDUP, K-07
- **Path:** `02 R6 Animation\Development Encyclopedia\Animation Research\09 Evaluate R6 contact reachability before adding IK.md`
- **Gist:** Before solvers, define surface contact witnesses, map what the rigid chain can reach without wrecking the pose, rank competing contacts, and lock support identity per interval.
- **Verdict:** APPLIED
- **Applies to:** K-05 witness; the two-handed grip; plants; C2/C3 witness tables; QA-ANI-10
- **How:** Witnesses are surface points: K-05 uses the Torso offset (0, 0.4, −0.5)·s and the blade's mid segment, a plant is the sole, not the leg centre. For the two-handed grip the right hand ranks first and the left hand's reach to the pommel is checked against the rigid arm; if it cannot reach, the pose changes. No IKControl is used: the composer's own plant and hand constraints run in their two passes.
- **Check:** QA-ANI-10, QA-ANI-12

### L04-0109 · —
- **Path:** `02 R6 Animation\Development Encyclopedia\Animation Research\11 Treat animation assets and track caches as stateful resources.md`
- **Gist:** Animation descriptors, loaded tracks and playback occurrences have different lifetimes; cache per Animator and character generation; explicit readiness states and bounded failure.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API. The cut loads no Animation assets or tracks (QA-CON-05); readiness is the stage's own bounded black hold (≤ 1.00 s).
- **Check:** —

### L04-0110 · global
- **Path:** `02 R6 Animation\Development Encyclopedia\Animation Research\12 Test interruptions as animation state transitions.md`
- **Gist:** Interruptions are transitions: name reasons, rank cases, make cleanup idempotent with tokens, separate the visual fade from the logical release.
- **Verdict:** APPLIED
- **Applies to:** VaderDirector324 (restore, reason codes); C8 interrupt matrix; QA-LIF-03, QA-LIF-05, QA-LIF-06, QA-LIF-07
- **How:** Interrupt reasons are named and ranked: mid-dark (2.0), just after ignition (4.31), inside the slow (13.2), inside the K-01 hold (14.07), just after damage (19.31), during the final image (23.0), plus a foreign lease, missing assets and the kill switch. Restore is idempotent under the run token. The visual exit (black cover) and the logical release (lease, Lighting, HUD) are separate steps.
- **Check:** QA-LIF-03, QA-LIF-05, QA-LIF-06, QA-LIF-07

## 02 R6 Animation\Development Encyclopedia\Combat Animation Studies\Animation Direction

### L04-0111 · global, K-01, S12
- **Path:** `02 R6 Animation\Development Encyclopedia\Combat Animation Studies\Animation Direction\01 Direct intentional anime timing without excusing twitch.md`
- **Gist:** Label suspicious intervals (accent, hold, transition, settling, unexplained); separate the symptom from the cause; hit-stops state which channels pause; effects never hide repairs.
- **Verdict:** APPLIED
- **Applies to:** C2/C3 phase tables; holds (14.05, 19.30); QA-ANI-16, QA-ANI-19
- **How:** Every interval of Vader's performance carries a label: the K-01 hold is a hold (τ frozen 14.05–14.10, tremor declared only after 14.10); his stillness at V0 and in S12 is a hold with breath, never a dead lock; the deflections are accents. Anything a probe finds without a label is "unexplained" and is fixed in the body data, not covered with haze or a flash.
- **Check:** QA-ANI-16, QA-ANI-19

### L04-0112 · C6
- **Path:** `02 R6 Animation\Development Encyclopedia\Combat Animation Studies\Animation Direction\04 Compare combat references without false quality scores.md`
- **Gist:** Compare bounded claims: give each source a job, write comparison cards with review mode, a transfer question and an exclusion; mark criteria by evidence state; no averaged scores.
- **Verdict:** APPLIED
- **Applies to:** C6 (M1–M6 receipts); C8 QA-VIS slates
- **How:** Each C6 receipt is a comparison card. Example for M2: job = defender layout and bolt readability; review mode = sampled frames; transfer question = does the alternating low/standing layout keep an open lane toward the threat; exclusion = the stills cannot show bolt speed or muzzle timing. M1 is marked "not observable" for any frame-level claim. No overall quality score.
- **Check:** QA-VIS

## 02 R6 Animation\Development Encyclopedia\Combat Animation Studies\Anime and Fighting Games

### L04-0113 · B5, K-01, VS
- **Path:** `02 R6 Animation\Development Encyclopedia\Combat Animation Studies\Anime and Fighting Games\03 Ryu - clean staging and a legible attack chain.md`
- **Gist:** Sampled Ryu guide: plain stages make range comparable; match end and start poses before blending; author take-off and landing, not only the midair pose; keep range honest.
- **Verdict:** APPLIED
- **Applies to:** B5 (charge, leap); K-01; VS (C2 conflict 2); C3 §2, §6; QA-ANI-10
- **How:** The opponent's leap is authored as take-off (12.75 from (0.4, 0, 33.5), last plant of the charge K-09), ballistic flight and the catch at KC, not just an apex pose. Range stays honest: at every scale the fist stops ≥ 1.0 from the blade and ≥ 2.0 from the palm, and VS is solved from the real blade reach to the opponent at TL rather than placed by eye.
- **Check:** QA-ANI-10, QA-ANI-14

### L04-0114 · K-05, K-01
- **Path:** `02 R6 Animation\Development Encyclopedia\Combat Animation Studies\Anime and Fighting Games\04 Naruto and Sasuke - purposeful hand-to-hand choreography.md`
- **Gist:** Sampled Naruto/Sasuke exchange: each pose answers the other actor; R6 arm ends meet in broad zones, not finger detail; store spatial relations at contacts; holds are authored.
- **Verdict:** APPLIED
- **Applies to:** K-05 (guard vs blade), K-01; C3 §5; QA-ANI-10
- **How:** The opponent's guard raise at 18.60 answers the wind-up, and the blade meets that guard in a broad zone (the forearm block and upper chest), not a precise grip. C3 stores the relation at each contact (distance and facing between Vader's root and the opponent's torso at 19.30, palm-to-torso at 14.05) so a scale change moves both sides together.
- **Check:** QA-ANI-10

### L04-0115 · TG_LEAP_STRIKE, V_WINDUP
- **Path:** `02 R6 Animation\Development Encyclopedia\Combat Animation Studies\Anime and Fighting Games\05 Jin Mori - kick silhouettes and intentional exposure.md`
- **Gist:** Sampled Jin Mori kicks: three masses, one strong diagonal and a counter-diagonal torso; phase boards must be orderable without labels; deliberate holds versus stutter.
- **Verdict:** REFERENCE
- **Applies to:** TG_LEAP_STRIKE, TG_CAUGHT; V_WINDUP, V_STROKE_END
- **How:** Look at TG_LEAP_STRIKE as one strong diagonal (cocked striking arm, trailing legs) against a counter-leaning torso, and at whether V_WINDUP and V_STROKE_END could be ordered from silhouettes alone.
- **Check:** QA-VIS

### L04-0116 · S09, S10a, K-05
- **Path:** `02 R6 Animation\Development Encyclopedia\Combat Animation Studies\Anime and Fighting Games\06 Naoya - speed staging without invisible gameplay.md`
- **Gist:** Sampled Naoya scene: stillness then sudden displacement shows speed; head turns give impacts direction; close shots for expression, wide shots for space.
- **Verdict:** APPLIED
- **Applies to:** S09 (hold then throw), S10a; K-05 head response; C3 §2
- **How:** The throw is stillness then sudden displacement: the opponent hangs, straining, 14.10–14.65, then the flick sends them down the hall left → right. At K-05 the head's response gives the stroke its direction (down and back along +z). S09 is the close shot (the strain), S10a the wide one (where they landed).
- **Check:** QA-ANI-18, QA-CAM-06

## 02 R6 Animation\Development Encyclopedia\Combat Animation Studies

### L04-0117 · global
- **Path:** `02 R6 Animation\Development Encyclopedia\Combat Animation Studies\Claude combat animation brief.md`
- **Gist:** Execution brief: read rules and the real rig, write an action contract, block an isolated study, preview effects-off from several views, then add effects; never claim perfection.
- **Verdict:** CONSTRAINT
- **Applies to:** Phase C (brief §9.9); C2, C3; QA-VIS
- **How:** Phase C follows it literally: rules and the measured rig at G1 (Vader's scale sV, the trooper rig), an action contract per beat (C2/C3 phase tables), bodies B5–B7 effects-off first, previews from front, side, three-quarter and the shot cameras, effects last; the final report states what remains unverified.
- **Check:** QA-VIS

## 02 R6 Animation\Development Encyclopedia\Combat Animation Studies\Production Lab

### L04-0118 · B3–B7
- **Path:** `02 R6 Animation\Development Encyclopedia\Combat Animation Studies\Production Lab\03 Compose anime fight rhythm without jitter.md`
- **Gist:** Align gameplay, body and presentation timelines; name the dominant beat; each strike changes something; contrast buildup, pause and release; accents peak separately.
- **Verdict:** APPLIED
- **Applies to:** brief §8 (three clocks: server, τ, real t); D1–D5; K-01, K-05; C2 §5; QA-FPS-02
- **How:** Three rows: server (one damage at 19.30), body (τ) and presentation (real t). The dominant image beat is K-01 (the clash), the dominant outcome K-05; their accents differ (a dark pulse versus a warm-red flash). Each deflection changes one thing (high, low, across with the D3 rebound, then D4/D5 on the other side), so five bolts never read as one repeated move. Buildup (B1–B2), pause (the hush), release (the stroke).
- **Check:** QA-FPS-02, QA-VIS

### L04-0119 · global, v264 faults
- **Path:** `02 R6 Animation\Development Encyclopedia\Combat Animation Studies\Production Lab\04 Audit R6 combat animation with reproducible evidence.md`
- **Gist:** Audit with a bounded claim and a baseline; find the first failing stage; one repair at a time; defect ledger statuses from observed to verified.
- **Verdict:** APPLIED
- **Applies to:** `06 Build log.md` (brief §12); C8; QA-VIS
- **How:** v264's known faults are the baseline defect rows (glow shells reading as a tube, the one-frame blade graze at 33.03, the translucent helmet-like set object), each carried to "verified fixed in 324" with its probe (QA-VFX-01, QA-ANI-12, QA-VIS). Every Phase C repair is logged one change at a time with its before/after.
- **Check:** QA-ANI-12, QA-VFX-01, QA-VIS

## 02 R6 Animation\Development Encyclopedia\Combat Animation Studies\Roblox Combat

### L04-0120 · K-05, FX-STROKE
- **Path:** `02 R6 Animation\Development Encyclopedia\Combat Animation Studies\Roblox Combat\02 Tze - early Jujutsu Shenanigans impact readability.md`
- **Gist:** Sampled early JJS clips: the body gives direction before the flash; centre impacts on the contact, not the root; check the first clear frame after a burst; ablate layers one at a time.
- **Verdict:** APPLIED
- **Applies to:** FX-STROKE; K-05; C4 §5–6; QA-VFX-02
- **How:** The K-05 flash and sparks are centred on the blade-guard crossing, not on the opponent's root. The held wind-up (18.45–19.18) gives direction before any light. The first clear frame after the flash and hold (about 19.37) must show a coherent reaction pose. C8 ablates spark, flash, smoke and shake one at a time.
- **Check:** QA-VFX-02, QA-VIS

## 08 Scripting and APIs\Development Encyclopedia\Engineering Recipes

### L04-0121 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Engineering Recipes\03 Streaming readiness for distant cinematic stages.md`
- **Gist:** Distant stages are readiness dependencies: required versus optional anchors, bounded preparation, one stable stage frame, no effects at missing targets, release on cancel.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderStage324 (stage at O), AssetStreaming310 (`Vader324Assets`, `VaderData324`), VaderDirector324 (readiness); QA-LIF-06
- **How:** Required anchors: the hall built from Parts at O, both doubles, the five trooper rigs, the hilt; optional: `Vader264Assets` dressing (stand-ins if missing). The black hold waits at most 1.00 s for the required set; every actor, lens and effect derives from the one frame H = O·(0, 3, 0); an effect whose witness is missing is skipped, never placed at the world origin. Cancel releases everything.
- **Check:** QA-LIF-06, QA-LIF-03

### L04-0122 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Engineering Recipes\06 Camera leases and recovery when cinematics overlap.md`
- **Gist:** Camera control is a lease with owner, priority and token; stale writes are ignored; release only what you own; shake composed over the base path; test overlapping cancels.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderDirector324 (`CameraLease324`, `Cinematic101Active`); C1 §1; QA-LIF-05, QA-CAM-08
- **How:** The director acquires `CameraLease324` with a run token; every per-frame write checks the token, and restore releases only its own bindings, letterbox and subtitles (a foreign lease means camera untouched, the rest restored, QA-LIF-05). Shake, punches and the pressure drift are composed over the authored base path, so CameraShake-off returns exactly the base.
- **Check:** QA-LIF-05, QA-CAM-08

### L04-0123 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Engineering Recipes\09 Bounded observability that explains a bad cinematic.md`
- **Gist:** Trace one accepted action's lifecycle with bounded IDs, generations, phases and reason codes; label clocks; count drops; never upload or log personal data.
- **Verdict:** APPLIED
- **Applies to:** VaderDirector324 reason codes; VaderUltPreview324; C7 §5; C8
- **How:** The director keeps a small bounded trace per run: lease acquired, stage ready (with the wait used), ignite reached, holds entered and left, 19.30 crossed, restore started and done, with reason codes (stage_timeout, stale_run, kill_switch, fallback_264). Each entry labels its clock (real t or τ). No player names or payloads are logged; the Output is read only after Play stops.
- **Check:** QA-LIF-01, QA-LIF-03

### L04-0124 · global, §8.3
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Engineering Recipes\11 Timeline intervals keep R6 contact and VFX on one clock.md`
- **Gist:** Fire cues on interval crossing (previous < cue ≤ now), never on equality; define seek and late-arrival policies; drive outputs from one clock and map time scaling once.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderChoreography324 (`C.Tau`), VaderFX324 rows, CinemaCues264.Q.Vader324, VaderDirector324; QA-AUD-04, QA-FPS-01, QA-FPS-03
- **How:** Every §8.3 event and cue fires when the frame interval crosses it on its own clock (real t for cuts, audio, strobes, flashes; τ for body-space FX), so 144 Hz and 30 Hz fire the same cues once. Time scaling is mapped once, in `C.Tau`; nothing else multiplies by the rate. τ stands still in the holds, so a τ cue at 13.35 fires once at 14.05; C4's post-hold rows at 13.3667 fire on the first frame after.
- **Check:** QA-AUD-04, QA-FPS-01, QA-FPS-03

## 90 Research Archive\Campaigns\Roblox Development Encyclopedia 2026-10-17\Reference Video Library

### L04-0125 · —
- **Path:** `90 Research Archive\Campaigns\Roblox Development Encyclopedia 2026-10-17\Reference Video Library\Animation Craft.md`
- **Gist:** Catalogue of about fifty animation-craft video leads (timing, weight, quaternions, overlap, foot-slide fixes), nearly all downloaded but not visually reviewed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. A route of unreviewed leads; nothing in it can be cited as viewed, and its lessons arrive through the reviewed studies in this batch.
- **Check:** —

### L04-0126 · —
- **Path:** `90 Research Archive\Campaigns\Roblox Development Encyclopedia 2026-10-17\Reference Video Library\Cinematic Transitions.md`
- **Gist:** Two GDC talk leads (Uncharted 4 physics animation, The Last of Us melee), downloaded, not reviewed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Two unreviewed talk leads; no observation exists to apply.
- **Check:** —

### L04-0127 · C2, C3, C6
- **Path:** `90 Research Archive\Campaigns\Roblox Development Encyclopedia 2026-10-17\Reference Video Library\Combat Animation.md`
- **Gist:** Route to combat references with sampled-frame studies (Steve Fox, Hwoarang, Jin Mori, Naoya, Naruto vs Sasuke, Ryu) plus unreviewed GDC leads.
- **Verdict:** REFERENCE
- **Applies to:** C2/C3/C6 receipts
- **How:** Use it to pick receipts: only rows marked "sampled frames inspected" (the six fighting studies, entries L04-0113…0116 here) may be cited with that review mode; the God of War and Last of Us talks stay "not reviewed".
- **Check:** —

### L04-0128 · —
- **Path:** `90 Research Archive\Campaigns\Roblox Development Encyclopedia 2026-10-17\Reference Video Library\Fighting-game Animation.md`
- **Gist:** Two GDC leads on fighting-game animation (Animation Bootcamp tricks, Skullgirls live 2D demo), downloaded, not reviewed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Unreviewed talk leads; nothing observed to transfer.
- **Check:** —

### L04-0129 · —
- **Path:** `90 Research Archive\Campaigns\Roblox Development Encyclopedia 2026-10-17\Reference Video Library\Gameplay Animation.md`
- **Gist:** Overwatch animation talk and process leads (Mei, first-person animation), downloaded, not reviewed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Unreviewed leads about stylised hero and first-person animation; nothing to apply.
- **Check:** —

### L04-0130 · C2 (wrist channel)
- **Path:** `90 Research Archive\Campaigns\Roblox Development Encyclopedia 2026-10-17\Reference Video Library\R6 Animation.md`
- **Gist:** Route to about forty R6 animation leads (Moon Animator fights, weapon parenting, Motor6D, C0 overlays, cutscene tests); only the Janxt and distovi items have sampled studies.
- **Verdict:** REFERENCE
- **Applies to:** C2 §4.2 (the hilt "wrist" via weld C0)
- **How:** The unreviewed "block hit effect using motor6d c0" and dynamic weapon-parenting leads are the closest vault material to C2's wrist channel (animating the hilt weld's C0); if C2 cites them, it must mark them "not reviewed". Only Janxt and distovi count as sampled.
- **Check:** —

### L04-0131 · FX flashes
- **Path:** `90 Research Archive\Campaigns\Roblox Development Encyclopedia 2026-10-17\Reference Video Library\Roblox Combat.md`
- **Gist:** Route to five sampled Roblox combat sources; the HBTV trailer was excluded from combat study because presentation graphics and flashes dominated it.
- **Verdict:** REFERENCE
- **Applies to:** FX-CATCH, FX-STROKE flashes; QA-VFX-02
- **How:** The HBTV exclusion is the vault's own precedent that flash-dominated footage hides the body; look at the two 324 flashes against that bar (both ≥ 0.75 transparency, bodies readable through them).
- **Check:** QA-VFX-02, QA-VFX-06

### L04-0132 · —
- **Path:** `90 Research Archive\Campaigns\Roblox Development Encyclopedia 2026-10-17\Reference Video Library\Traversal and Combat.md`
- **Gist:** Two Insomniac Spider-Man GDC leads on cinematic production and character research, one downloaded, neither reviewed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Unreviewed talk leads about another franchise's cinematic pipeline.
- **Check:** —

## 90 Research Archive\Campaigns\Roblox Development Encyclopedia 2026-10-17\Sampled Showcase Studies

### L04-0133 · FX-BLADE, FX-BOLT
- **Path:** `90 Research Archive\Campaigns\Roblox Development Encyclopedia 2026-10-17\Sampled Showcase Studies\Slythe - musical trails and color hierarchy.md`
- **Gist:** Sampled sonic-effect showcase: a layer hierarchy (actor, path, notes, bursts); a Beam connects attachments while a Trail records history; test from side, above and behind.
- **Verdict:** APPLIED
- **Applies to:** FX-BLADE, FX-BOLT carriers; C4 §2, §5; QA-CON-05, QA-VFX-01
- **How:** The carrier choice follows the job: the blade is a Beam stack between two hilt attachments (a connection, not a history), and each bolt is a short Beam between head and tail attachments moved along its straight τ path, so no Trail exists anywhere (SaberTrailPolicy133). C8 views the blade and a bolt from the side, above and behind at least once.
- **Check:** QA-CON-05, QA-VFX-01

### L04-0134 · C2 poses
- **Path:** `90 Research Archive\Campaigns\Roblox Development Encyclopedia 2026-10-17\Sampled Showcase Studies\distovi - R6 attack pose planning.md`
- **Gist:** Sampled R6 attack tutorial: idle, anticipation, strike and follow-through as distinct poses; colour-coded test-rig faces expose rotations; helper controls add no R6 joints.
- **Verdict:** REFERENCE
- **Applies to:** V_WINDUP → stroke → V_STROKE_END; ActorsShim324V
- **How:** Look at the stroke's four states as functionally different poses (not smaller copies of contact); the colour-faced test rig is the same idea as the mannequin proposal in L04-0080.
- **Check:** QA-VIS

## 03 VFX\Development Encyclopedia\Spatial Non-mesh VFX

### L04-0135 · S08, S09, FX-CATCH, FX-PUSH, FX-AURA-HAZE
- **Path:** `03 VFX\Development Encyclopedia\Spatial Non-mesh VFX\01 Camera orbit exposes billboard assumptions.md`
- **Gist:** Camera orbits expose camera-facing cards: define the camera domain; separate direction cues from decoration; classify each ring (portal, field equator, shock front); never rotate effects toward the viewer as a blanket fix.
- **Verdict:** APPLIED
- **Applies to:** C4 §5 (ring rows), §3 (haze orientation); C1 S07, S08, S09; QA-VIS
- **How:** The S08 orbit is the camera domain test: the aura haze is decorative and may face the camera; CATCH_RING and the FX-PUSH ripples are shock fronts whose plane carries meaning and must not turn to the lens. CATCH_RING (normal ≈ +z) fires inside S09's lateral lens and reads nearly edge-on. Proposal for C1: place the S09 lens at least 35° off pure lateral (still on the −x half) so the ring reads as an ellipse (Open question 2).
- **Check:** QA-VIS, QA-CAM-06

### L04-0136 · —
- **Path:** `03 VFX\Development Encyclopedia\Spatial Non-mesh VFX\11 Curved ribbons expose sampling and twist errors.md`
- **Gist:** Trail strips twist, facet on tight curves and connect falsely after teleports; document attachment edges; ribbon width implies reach; break history before repositioning.
- **Verdict:** SUPERSEDED
- **Applies to:** —
- **How:** Overridden by SaberTrailPolicy133 and brief §1.2 rule 4 (no saber trails, no Trail instances, no swept arc sheets): the cut has no ribbons to sample or twist. Its one surviving idea (visual width implies reach) is carried by L04-0091 for the blade glow.
- **Check:** QA-CON-05

## 90 Research Archive\Campaigns\Roblox Development Encyclopedia 2026-10-17

### L04-0137 · global
- **Path:** `90 Research Archive\Campaigns\Roblox Development Encyclopedia 2026-10-17\Using the API and code archive.md`
- **Gist:** Use the pinned API archive for concrete questions; check security, deprecation and context; examples are not recipes; keep evidence levels separate in reports.
- **Verdict:** CONSTRAINT
- **Applies to:** C7 (every API the 324 modules call); C8 report; QA-CON-05
- **How:** For each engine feature the modules call (Beam widths/segments/LightEmission, PointLight, ParticleEmitter `TimeScale`/`Emit`, ColorCorrection, Blur, `RunService` render binding, Motor6D `Transform`), C7 cites the class page and checks deprecation and client/server context, never an example snippet as a recipe. The report keeps "pure Luau test", "Edit harness" and "Play" evidence separate.
- **Check:** QA-CON-05

## Verdict counts

| Verdict | Count |
|---|---:|
| APPLIED | 76 |
| CONSTRAINT | 11 |
| REFERENCE | 29 |
| SUPERSEDED | 1 |
| NOT-APPLICABLE | 20 |
| **Total** | **137** (batch_04.txt: 137 lines) |

## Open questions for the lead

1. **The second walk cannot carry VB → VS at the brief's stride** (L04-0024, L04-0081). Five steps at 0.75 s from VB (z 13.4) to VS (z 26.9) need ≈ 2.7 studs per step against ≈ 1.9 in the first walk; R6 legs slide or over-swing. C2 (its conflict 2) moves VS to (−0.26, 0, 25.26) and adds a gather (18.85) and a stamp step landing with the stroke. *Default:* adopt C2's solution; it lies outside VS's F ± 0.6, so it needs the lead's sign-off in reconciliation.
2. **CATCH_RING reads edge-on in S09** (L04-0093, L04-0135). C4 lays the ring in the plane between palm and torso (normal ≈ +z) and bursts it at 14.1167, inside S09, whose lens is lateral on the −x side looking ≈ +x, so the ring collapses to a vertical line. *Default:* C1 places the S09 lens at least 35° off pure lateral (still on the −x half, screen direction unchanged); only if that fails does C4 tilt the ring normal ≤ 30° toward the lens. The ring is not made camera-facing (it is a shock front, not decoration).
3. **Per-layer timing charts for FX-CATCH, FX-PUSH and FX-STROKE** (L04-0092). *Default:* C4 publishes onset, peak, decay and end per layer in reconciliation; C8 adds a QA-VIS line that no two primary layers peak on the same frame.
4. **Strobe peaks vs deflection flares** (L04-0031). *Default:* C4 phases the strobes so no lamp within 6 studs of Vader peaks within ±2 frames of D1 6.95, D2 7.30, D3 7.90, D4 9.15 or D5 9.55; each flare stays the brightest local event at its frame.
5. **A lit backdrop for his silhouette in S10** (L04-0047, L04-0073, L04-0076). The Tantive IV frames read because the dark figure emerges from pale haze; our haze is dark, so the black helmet can merge with the dark far end. *Default:* during 15.60–18.40 C4 raises haze density at z 0–14 so strobes E3–E5 light a red haze wall behind him, inside the 600-particle budget; no light is added on Vader himself.
6. **K-05 head response as a declared snap** (L04-0079). *Default:* C3 declares a neck snap row at K-05 (≤ 45°, ≤ 3 τ-frames, one τ-frame after the chest response) so QA-ANI-02 treats it as declared, not as a pop.
7. **Diagnostic colours on the harness mannequins** (L04-0080, L04-0134). *Default:* ActorsShim324V mannequins get distinct part colours per face (part `Color` only, no textures, no uploads) for the camera-only pass, removed with the harness.
8. **"Ends because / must match next" per shot** (L04-0002). *Default:* both lines are added to each S01–S12 row of the 05 build sheet as review comments; no data change.


