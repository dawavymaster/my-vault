---
title: "Spider-Man Ultimate 323 — Ledger 01 (core knowledge and project records)"
tags: [spider-man, ultimate, cutscene, phase-b, ledger, update-323]
date: 2026-10-22
status: phase-b-ledger
implementation: false
---

# Ledger 01 — Core knowledge and project records (batch B01)

Related: [00 Master brief](../00%20Master%20brief.md) · [01 Chapter plan](../01%20Chapter%20plan.md) · [02 Note ledger plan](../02%20Note%20ledger%20plan.md) · [03 Current cutscene teardown](../03%20Current%20cutscene%20teardown.md) · [batch list](../ledger_batches/batch_01.txt)

One entry per path in `ledger_batches/batch_01.txt` (168 paths, all present on disk under their listed names, none resolved), in batch order, grouped by folder. Ids, verdicts and fields follow the ledger plan §3; shot, beat, contact, web, module, chapter and QA ids are the master brief's and the chapter plan's. Read before writing: the ledger plan, the whole master brief, the chapter plan, the teardown §2.5–§7, `99 Vault Administration/Rules/INDEX.md` and `99 Vault Administration/Rules/Owner preferences.md`. "Proposal for Cn" marks a change the brief has not made; chapters decide in reconciliation (brief §11.5). No Studio calls were made and no media was opened for this ledger: every entry relies on the note's own written content. Short notes were read in full (their reference-link lists skimmed); the long workflow prompts, the animation deep dive and the two compliance files were read by headings, summaries, every rule line and the sections that bear on this cut. At the end: Appendix A (all 190 ids of the compliance checklist mapped to QA tests, as plan §5 asks), open questions for the lead, and verdict totals.

## Game

### L01-0001 · S01, S05–S10b, S11a, S15
- **Path:** `02 R6 Animation\SMASH Production\Animations 323.md`
- **Gist:** Three purchased R6 packs (hit reactions, tactical combat, movement) are baked into data modules and played through the game's own pose pipeline, never uploaded.
- **Verdict:** APPLIED
- **Applies to:** S01, S05–S07 (StanceA, Slash1, BlockStart/BlockIdle/BlockBreak), S08a–S10b (Heavy2, Land, Climb, Light1, Middle, DownedHit), S11a (Stunned layer), S15 (HurtIdle for SLUMP); SpiderChoreography323 clip loader; C2, C3
- **How:** These packs are the `HitPack323`/`TacPack323`/`MovePack323` sources of brief §9.4, sampled through `Anim323.Clip/Sample` from bakes measured within 0.022° of Roblox playback, mirrored by blow side, decoded once at `new()`, nothing uploaded. Proposal for C3: the note says the pack's BlockStart/BlockIdle hold a blade and an unarmed arm hangs low across the body, so S07 needs an arms key override that lifts both forearms in front of the face or C-10/C-11 have no guard to hit; also confirm which Light clip lurches forward (the note names Hit Reaction 1) before using Light2 at 10.85. Very different poses cross-fade once from the last shown pose (its WallJump arm flip), e.g. Climb → back-tuck at 14.95.
- **Check:** QA-ANI-01, QA-ANI-10, QA-VIS-02

### L01-0002 · global
- **Path:** `07 Game Design and Combat\SMASH Systems\Camera and controls.md`
- **Gist:** The gameplay over-the-shoulder camera (pitch −8°, zoom 6.5–11.5) adds shake on FX HeavyImpact, and a crosshair marker reacts to server damage confirmations.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderDirector323 (lease, brief §9.7); S10b (damage at 17.00); C7
- **How:** The lease saves and restores exactly the state CityShoulderCamera expects (CameraType, Subject, CFrame, FOV, MouseBehavior) so play resumes without a snap. C7 must confirm offline that CityShoulderCamera and HitFeedback198 stand down while `Cinematic101Active` is set (or that the director's camera write runs after theirs), so the server damage at 17.00 cannot inject a HeavyImpact shake or a crosshair marker into the cinematic frame.
- **Check:** QA-LIF-02, QA-CAM-08, QA-VIS-04

### L01-0003 · S04, S06, S07, S09, S10b
- **Path:** `01 Cutscenes\SMASH Production\MVP cutscene.md`
- **Gist:** The 314 MVP scene replaced mesh effects with particles, beams and flipbooks, pinned landing soles, and logged engine quirks and still-frame receipts.
- **Verdict:** APPLIED
- **Applies to:** S04 landing (C-04), C-26 landing at 17.30, limb smears in S07/S09/S10a–b, S06 fist blur; SpiderFX323U; C2, C4, C8
- **How:** Engine findings carried into SpiderFX323U: Beam/Trail textures run down the image's vertical axis (top at Attachment0), and a Beam at Brightness 0 still draws, so smears and blurs are hidden with `Enabled`/`Transparency`. Its landing method (soles pinned, head and arms trailing the root by 1–2 frames) models THREE_POINT_LAND at 5.10 and 17.30, while its hit-stop that keeps camera and VFX running is superseded by brief §8.2. Trails do not render in the Edit harness, so C8 must review limb smears in Play, not certify them from Edit stills.
- **Check:** QA-ANI-05, QA-ANI-07, QA-VIS-02, QA-VIS-04

### L01-0004 · global
- **Path:** `01 Cutscenes\SMASH Production\Ultimates and cutscenes system.md`
- **Gist:** The server owns ultimate charge, targeting and a single damage application at DamageAt; each hero has a client director; scenes abort when the arena changes.
- **Verdict:** CONSTRAINT
- **Applies to:** S10b (C-25, 17.00); UltimateConfig101, UltimateClient101, SpiderDirector323, SpiderUltPreview323; C7, C8
- **How:** The cut keeps this contract: one server damage at DamageAt = 17.00 (frame 1020) to enemies not already in a cinematic, and a clean restore whenever the server stops the scene ("Arena changed"), which QA-LIF-03's interrupts exercise. The note's 18-s authored clock and `Timing` map describe the old contract (323 sets `Timing = nil` and a clamp map, brief §9.1); QAUlt188's headless run is the model for SpiderUltPreview323.
- **Check:** QA-CON-01, QA-CON-04, QA-LIF-01, QA-LIF-03

## Heroes

### L01-0005 · —
- **Path:** `04 Characters and Pop Culture\SMASH Roster\Anime.md`
- **Gist:** Index of the 28 anime heroes with franchise, role and whether each has a cinematic ultimate.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — a roster list; that any of these heroes may be the target is already covered by brief §9.6 scale adaptation.
- **Check:** —

### L01-0006 · —
- **Path:** `04 Characters and Pop Culture\SMASH Roster\Poseidon.md`
- **Gist:** Poseidon's hero record: stats, trident moves and no cinematic ultimate.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — another hero's kit; as a possible target his size and costume are handled by brief §9.6 and owner rule 10.
- **Check:** —

## History

### L01-0007 · —
- **Path:** `99 Vault Administration\History\2026-10-16 - Cinematic and AI VFX Atlas first session.md`
- **Gist:** Session tally for the Atlas campaign's first block: studies added, videos saved, sampled-only review, no live changes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — counts and links only; the Atlas studies themselves are ledgered in B02/B03.
- **Check:** —

### L01-0008 · —
- **Path:** `99 Vault Administration\History\2026-10-16 - Cinematic atlas motion and AI authoring experiments.md`
- **Gist:** Session tally of 39 motion and AI-authoring studies; a review caught a hand-release comparison that silently changed its origin transform.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — the hand-release lesson is carried by L01-0061 (prop release and handoff); the studies are in B02/B03.
- **Check:** —

### L01-0009 · —
- **Path:** `99 Vault Administration\History\2026-10-16 - Cinematic intent and VFX appearance research.md`
- **Gist:** Session tally: 23 studies on acting intent and effect appearance, new source covers, no live changes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — counts and links only; content is in the Atlas session 07 studies (B02/B03).
- **Check:** —

### L01-0010 · —
- **Path:** `99 Vault Administration\History\2026-10-16 - Contact continuity and directional VFX experiments.md`
- **Gist:** Session tally: 24 notes on contact continuity and directional effects, a three-shot camera diagnostic and other heroes' studies.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — counts and links only; the contact and continuity studies are ledgered in B02.
- **Check:** —

### L01-0011 · —
- **Path:** `99 Vault Administration\History\2026-10-16 - Doubled non-mesh VFX research.md`
- **Gist:** Session tally of the doubled non-mesh VFX pass (recipes, engine studies, an offline experiment) with explicit evidence limits.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — counts and scope only; the Expansion 02 notes are ledgered in B03.
- **Check:** —

### L01-0012 · —
- **Path:** `99 Vault Administration\History\2026-10-16 - Non-mesh VFX production research.md`
- **Gist:** Session tally of the first non-mesh VFX production pass: recipes, lifecycle studies, a timing experiment and a Claude brief.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — counts and scope only; the production notes are ledgered in B03.
- **Check:** —

### L01-0013 · global
- **Path:** `99 Vault Administration\History\2026-10-16 - Performance and motion sampling research.md`
- **Gist:** Session record that preserved a failed dense Euler bake, its continuity-aware correction, and a blind spot of random frame sampling.
- **Verdict:** REFERENCE
- **Applies to:** SpiderChoreography323 (quaternion poses); C7, C8
- **How:** The same Euler failure is the teardown's root cause (179° hip at 12.03 s), which 323 avoids by slerping quaternions; the random-sampling blind spot is why the motion probes step every 60 Hz frame (contacts at 240 Hz) instead of spot-checking.
- **Check:** QA-ANI-01, QA-ANI-02

### L01-0014 · global
- **Path:** `99 Vault Administration\History\2026-10-16 - Support contact and phase timing research.md`
- **Gist:** Session record whose experiments exposed limits of fixed-length reach, surface contact, foot placement, sub-frame baking and flipbook clocks.
- **Verdict:** REFERENCE
- **Applies to:** C-10…C-14, C-25; SpiderChoreography323 (`strike`/`plant`), SpiderFX323U (flipbook clock); C3
- **How:** Rigid R6 limbs cannot lengthen, so contacts are met by root placement in the blocking map (§7.5) plus `strike` re-aiming, never by stretching; contacts are measured between frames at 240 Hz; flipbook dust and spark sheets advance on τ so they freeze during the holds.
- **Check:** QA-ANI-05, QA-ANI-10, QA-VFX-03

### L01-0015 · S02, S04, S07, S09, S10b
- **Path:** `99 Vault Administration\History\2026-10-17 - Encyclopedia and motion research expansion.md`
- **Gist:** Expansion record ruling that the non-mesh-only VFX rule and the owner's tucked-crouch and whole-body-kick standard override older generic advice; intentional torso-leg overlap is allowed.
- **Verdict:** CONSTRAINT
- **Applies to:** PERCH_CROUCH (S02), THREE_POINT_LAND (S04, 17.30), READY_LOW (S07, S09); C2, C8
- **How:** Any self-penetration probe in SpiderUltPreview323 must exempt the declared thigh-into-torso translation of the tucked crouches (Root more than 0.6 below standing); older vault advice that conflicts with the non-mesh rule or the kick standard is marked SUPERSEDED in this ledger.
- **Check:** QA-ANI-08, QA-ANI-09

## 14 Studio Production\Agents

### L01-0016 · global
- **Path:** `14 Studio Production\Agents\Animation and Rigging Specialist.md`
- **Gist:** Animation specialist profile: diagnose support, contact, arcs and follow-through before polish, keep a contact ledger, and compare source, bake and runtime on one witness action.
- **Verdict:** CONSTRAINT
- **Applies to:** C2, C3, C8; contact ledger §7.3 (C-01…C-31); SpiderUltPreview323
- **How:** C2/C3 deliver its hand-off (contact ledger with begin/end of every support, rig contract = brief §9.5, witness-scene plan) and keep deliberate sharp spacing at the strikes. 323 has no export stage, so its three-way comparison becomes spec keys vs composer output vs the posed doubles' actual part CFrames. Proposal for C8: sample the doubles' parts (not only the composer's pose tables) at C-10…C-14 and C-25 to catch differences in `CinematicActors104` application.
- **Check:** QA-ANI-05, QA-ANI-10, QA-VIS-01

### L01-0017 · S01–S16
- **Path:** `14 Studio Production\Agents\Cinematography Specialist.md`
- **Gist:** Cinematography profile: write a shot-purpose ledger before keys, convert lenses per aspect, check near-plane and swept clearance, and make camera ownership and safe return explicit.
- **Verdict:** CONSTRAINT
- **Applies to:** every shot's "Information" line; SpiderDirector323 lease (§9.7); C1, C7
- **How:** The brief's per-shot Information lines are the shot-purpose ledger; C1 adds screen direction, contact visibility and checks at 16:9, 16:10, 4:3 and 21:9 for each shot. Its rule that old cleanup must never overwrite a newer owner is the `CameraLease323` guid check, and its "fallback must not invent a hit" means the interrupted scene simply restores (no stand-in contact shot).
- **Check:** QA-CAM-04, QA-CAM-05, QA-LIF-03, QA-LIF-05

### L01-0018 · S07, S08a, S10b
- **Path:** `14 Studio Production\Agents\Combat Design Specialist.md`
- **Gist:** Combat profile: define startup, active threat, accepted contact and recovery from both fighters' views, keep only-G control rules, and separate predicted cues from confirmed outcomes.
- **Verdict:** REFERENCE
- **Applies to:** C-10…C-14, C-25 phase tables; C2, C3
- **How:** Informs C2/C3's strike phase tables, which must read from both bodies: the jab, cross, heel, uppercut, hammer and flying kick each list attacker startup and recovery beside the defender's guard, reaction and recovery. Its control-denial and only-G rules concern gameplay and are untouched (server values unchanged, brief §9.1).
- **Check:** QA-ANI-09, QA-ANI-10

### L01-0019 · global
- **Path:** `14 Studio Production\Agents\Luau Architecture Specialist.md`
- **Gist:** Luau profile: explicit ownership and typed contracts, actor generations, and idempotent release so stale cleanup cannot undo a newer owner's settings.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderDirector323 (`_restore`), SpiderChoreography323, SpiderData323; C7
- **How:** `_restore()` re-checks the lease guid immediately before each camera write and is a no-op on a second call. The spec stays immutable: target-scale adaptation (§9.6) writes into a per-run copy, never into the cached `SpiderData323` tables, otherwise a second run inherits the first target's scale.
- **Check:** QA-LIF-03, QA-LIF-04, QA-LIF-05

## 14 Studio Production\Knowledge\Comparisons

### L01-0020 · S02, S05, S10a, S13
- **Path:** `14 Studio Production\Knowledge\Comparisons\Foot contact versus whole body coordination.md`
- **Gist:** A planted sole is necessary but not sufficient: diagnose which part of the foot holds and when, then judge pelvis, chest and free limbs separately.
- **Verdict:** APPLIED
- **Applies to:** C-02, C-03, C-05…C-08, C-21…C-24, C-30; C2, C3
- **How:** Rigid R6 legs have no heel or toe joint, so every plant in C3 names its witness: C-03 holds the toe corner on the capstone edge while the leg lifts, pivot steps (target 5.40–6.00) turn about the sole centre, the rest hold the sole centre. Coordination (pelvis leading, arm rhythm) is judged separately in the effects-off normal-speed review, not inferred from a passing drift number.
- **Check:** QA-ANI-05, QA-VIS-01

### L01-0021 · S06, S07, S09, S10b
- **Path:** `14 Studio Production\Knowledge\Comparisons\Slash silhouette versus confirmed impact.md`
- **Gist:** Route and contact are different messages: reserve the compact impact burst for real contact and check the swing's arc from several views.
- **Verdict:** APPLIED
- **Applies to:** C-09 near miss (9.10), C-19 stomp miss (14.75), hit stacks at C-12, C-13, C-14, C-25; limb smears; C4
- **How:** The missed fist at 9.10 gets only its 0.06-s blur Trail and the missed stomp only metal sparks on the roof, never a body hit stack; flare, ring and flash appear only at declared contacts. Smear planes (heel 10.24–10.52, flying kick 16.60–17.00) are checked from the S07 and S10b lenses so they do not collapse edge-on into a line.
- **Check:** QA-VFX-02, QA-VIS-01

### L01-0022 · S11b, S12a, S13, S14b
- **Path:** `14 Studio Production\Knowledge\Comparisons\Small prop contact and large mechanical action.md`
- **Gist:** From a cup to a vehicle, show possession, route and consequence: the target, the route and the hero's safe relation before the spectacle.
- **Verdict:** APPLIED
- **Applies to:** B11–B14; the train as the mechanical action; W-S1…W-S10 ownership; C1, C4
- **How:** S11b shows the track ending before the stop so the brake has a known destination; S12a's wide explains train, runner and route in one frame; in S13–S14b each strand visibly leaves a wrist and ends on a facade. In the effects-off review a viewer must be able to say who holds the strands and where the train is heading before sparks are added.
- **Check:** QA-VIS-01, QA-CAM-05, QA-WEB-01

## 14 Studio Production\Knowledge\Concepts

### L01-0023 · S05–S07, S10a, B5–B10
- **Path:** `14 Studio Production\Knowledge\Concepts\Anticipation within responsive combat.md`
- **Gist:** Make preparation informative (shoulder turn, stance compression, body leading the limbs) instead of lengthening windups; anticipation must point the right way.
- **Verdict:** APPLIED
- **Applies to:** C-10, C-11 (jab, cross), C-12, C-25 (kicks), the target's lunge 7.30–7.75 and hammer 12.40–12.80; C2, C3
- **How:** Inside the locked contact times the jab (9.30→9.40) and cross (9.59→9.70) get no longer windup: their anticipation is hips-then-shoulder leading the fist by 1–2 frames (§7.2), while the kicks keep the owner's 0.15–0.3 s whole-body anticipation. Its review experiment becomes a check: in the effects-off pass a viewer names the coming action (the lunge at 7.30, the heel at 9.95) before contact, and the S06 sense ripple must not hide the lunge wind-up.
- **Check:** QA-VIS-01, QA-ANI-09

### L01-0024 · S01, S05, S07, S12a
- **Path:** `14 Studio Production\Knowledge\Concepts\Arena landmarks routes and visual noise.md`
- **Gist:** Environment detail must serve orientation, routes and opponent visibility; check broad value and silhouette separation before adding clutter.
- **Verdict:** APPLIED
- **Applies to:** the canyon set and lighting (brief §4.2, §4.5); landmarks (perch tower, north and south crossings, the end of the line); C1, C4
- **How:** The brief's warm key on Spider-Man and cool rim on the target, and the uppercut launched against the open sky of the north crossing (11.25), are this rule: fighters separate from the streaming facades by value, not by more detail. Its two-version experiment becomes a C4 check: compare the S05/S07 frames with the full city and with the `Fallback316` slabs; if the fighters only read on the plain slabs, adjust the actor lights within §4.5 bounds.
- **Check:** QA-VIS-01, QA-VIS-02, QA-LIF-06

### L01-0025 · S04, S07, S09, S10a, S12b, S13–S16
- **Path:** `14 Studio Production\Knowledge\Concepts\Beam endpoints and power paths.md`
- **Gist:** A connected effect needs a source that stays attached through wrist rotation, a destination with a named owner, and a removal event for every exit.
- **Verdict:** APPLIED
- **Applies to:** W-A, W-P, W-V, W-Y1/2, W-Z, W-N1, W-S1…W-S10, cocoon; SpiderFX323U via `SpiderWebs316`; C4
- **How:** C4's web schedule names, per W-id, the origin (`W.wrist` left/right, re-sampled every frame), the destination owner (city anchor for A, V, S1–S10; train point for Z; target body part for P, Y1/2, N1) and the event that removes it (release, snap, cocoon, teardown). Its three cases map to this cut: both ends moving (P, Y1/2), hand moving against a fixed world anchor (S1–S10 as the train passes), and interruption mid-line (QA-LIF-03 at 17.02 and 24.0 must leave no orphaned strand).
- **Check:** QA-WEB-01, QA-WEB-05, QA-LIF-03

### L01-0026 · S00, global
- **Path:** `14 Studio Production\Knowledge\Concepts\Camera ownership and safe return.md`
- **Gist:** A cinematic temporarily owns the camera: plan every exit (completion, cancel, target loss, replacement, newer owner) and never restore stale state.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderDirector323 lease and restore (§9.7), readiness and fallbacks (§9.8); C7, C8
- **How:** Exits are completion (restore at ≥ 28.15 under black), server Stop, actor removal, respawn and an `Update` error, each restoring through the idempotent `_restore()` with the `CameraLease323` guid check; content gaps get the §9.8 stand-ins rather than a black frame. Proposal for C8: extend its interrupt cases (QA-LIF-03 at 3.0 preparation, 12.0, 17.02 release, 24.0 aftermath) with a second Activate during the run and the Roblox menu opened mid-shot.
- **Check:** QA-LIF-02, QA-LIF-03, QA-LIF-05, QA-LIF-06

### L01-0027 · S02–S16
- **Path:** `14 Studio Production\Knowledge\Concepts\Character identity and version boundaries.md`
- **Gist:** Choose the intended character version and its invariants (silhouette, stance, signature object, effort) before mixing references; never upgrade discovery-only footage to watched.
- **Verdict:** APPLIED
- **Applies to:** brief §3.3 references M1–M7; C6 reference receipts; owner rule 10 (costume)
- **How:** M1–M7 mix five film and game incarnations, so C6 states the one version this cut performs: the player's selected costume on an R6 double, Spider316 idle and clips, opaque off-white wrist webs, quippy owner lines; each borrowed idea is checked against those invariants instead of importing an incarnation's look. Film references stay labelled "memory" and only the SM2 and Rivals files count as sampled frames.
- **Check:** QA-VIS-02

### L01-0028 · global
- **Path:** `14 Studio Production\Knowledge\Concepts\Choosing sprites beams trails or meshes.md`
- **Gist:** Choose the non-mesh carrier by the perceived shape: sprites for accents, beams for paths, trails for motion history; meshes only for props and sets.
- **Verdict:** APPLIED
- **Applies to:** SpiderFX323U (all effects), SpiderStage323 (train and track stay meshes); C4
- **How:** Webs are Beams through `SpiderWebs316`; flares, sparks, dust, motes, wind streaks and the S06 ripple are ParticleEmitters from existing textures; smears and the 9.05 fist blur are Trails; only the train, track and city are meshes. Each layer is inspected at the oblique angles it is actually seen from (the S06 orbit, the S14b high east view). Proposal for C8: no QA id checks "no effect mesh", so add a probe failing on any visible BasePart/MeshPart created by SpiderFX323U (invisible carriers excepted).
- **Check:** QA-VFX-01, QA-VFX-04

### L01-0029 · S10b
- **Path:** `14 Studio Production\Knowledge\Concepts\Confirmed outcomes and visual feedback.md`
- **Gist:** Presentation may show intent but never invent an outcome; damage and reactions come from the authority, and cinematic stand-ins never become a damage system.
- **Verdict:** CONSTRAINT
- **Applies to:** C-25 at 17.00 (DamageAt = ImpactAt); SpiderDirector323, SpiderChoreography323, UltimateConfig101
- **How:** The doubles, webs and hit stacks are presentation only; the 17.00 hit stack coincides with the server's single damage at DamageAt and the director never calls a damage or reaction remote. Its review experiment is QA-LIF-07 (damage number within one frame of the kick on a bot and on a player); a target that disappears ends the scene through the existing interruption path rather than showing a hit.
- **Check:** QA-CON-02, QA-CON-04, QA-LIF-07

### L01-0030 · global
- **Path:** `14 Studio Production\Knowledge\Concepts\Controlled comparisons and useful conclusions.md`
- **Gist:** Change one feature at a time against a preserved baseline under fixed camera, action and settings; record observation, interpretation and uncertainty separately.
- **Verdict:** CONSTRAINT
- **Applies to:** C8 probe self-tests; build order §9.10; build log; SpiderUltPreview323
- **How:** C8's motion probe first reproduces the teardown baseline on `SpiderData319` (81/29/16 steps over 30/45/60°) and then measures 323 with the same probe, stepping and cameras; slices are reviewed effects-off before effects are added, so a gain can be attributed. Build-log entries keep result, interpretation and remaining uncertainty apart and include failure cases (target scale 0.8 and 1.6, missing assets, 4:3).
- **Check:** QA-ANI-01, QA-LIF-01, QA-VFX-03

### L01-0031 · S06, S07, S08a, S10b
- **Path:** `14 Studio Production\Knowledge\Concepts\Effect phases and primary shapes.md`
- **Gist:** Treat an effect as phases (preparation shows the source, release the direction, contact the event, dissipation returns visibility) built on one primary shape.
- **Verdict:** APPLIED
- **Applies to:** hit stacks at C-12, C-13, C-14, C-25; the 8.02 sense ripple; web fire/stick/taut/snap; C4
- **How:** Each C4 hit stack names one primary shape: at 17.00 the shock ring carries the event, the 2-frame warm flash is the contact accent and sparks are secondary; the S06 ripple is one low-alpha ring; stacks clear within 1.5 s so the 17.60 lurch reads. Its experiment becomes C4's readability table: preparation, peak and clearing stills from the shot camera for every contact.
- **Check:** QA-VIS-02, QA-VFX-02

### L01-0032 · global
- **Path:** `14 Studio Production\Knowledge\Concepts\Evidence levels for reference studies.md`
- **Gist:** Keep discovery, download, sampled frames, continuous viewing, audio review and runtime tests as separate evidence levels and qualify each claim at its own level.
- **Verdict:** CONSTRAINT
- **Applies to:** C6 receipts (brief §3.3), C8 evidence pack and final report; this ledger
- **How:** Every receipt row carries its review mode: M1–M5 and M7 are "memory", the SM2 reveal and Rivals files are "sampled frames" unless played continuously, and runtime claims need a harness or Play record. C8's report separates Edit-verified, Play-verified and unverified; C6 marks each breakdown sentence as fact, observation, inference or proposal; this ledger claims no viewing.
- **Check:** QA-VIS-02, QA-VIS-04

### L01-0033 · global
- **Path:** `14 Studio Production\Knowledge\Concepts\Export contracts and round trip checks.md`
- **Gist:** Write the import contract (units, axes, pivots, rig, timing) first and prove it with a small asymmetric test, because symmetry hides mirrored axes.
- **Verdict:** APPLIED
- **Applies to:** pose convention §9.5; mirrored clips; `Spider323Assets` copy (×1.6, `Offset`, `Role`); gate G1; C7
- **How:** C7's composer self-test uses an asymmetric witness (a right-arm-only jab and a right-hip splay) to prove the §9.5 signs and that `mirror = true` clips swap sides; the train copy records scale, pivot and `Offset` per part and is proven by G1 stills and ROOF_H/ROOF_HW raycasts before any choreography. Opening a file is only the first gate: contact, timing and cost are still measured.
- **Check:** QA-ANI-10, QA-VIS-02

### L01-0034 · S08b, S09, S10a, S13–S14b
- **Path:** `14 Studio Production\Knowledge\Concepts\Hand and weapon ownership.md`
- **Gist:** A held object needs one motion owner at a time; write its ownership sequence and track the far tip, not just the wrist.
- **Verdict:** APPLIED
- **Applies to:** W-* ownership; C-16 hand on the edge; carried props of the target; C3, C4
- **How:** C4's web table is the ownership sequence per line (the wrist owns the origin until release; after a snap the free end keeps its last direction, as the 22.90 and 23.65 whips back toward their walls). The hang (13.30–14.72) is posed around the palm contact first (`hang` root segment) so the hand never slides. Proposal for C3: a target that carries a prop keeps it in hand (costume integrity) and its tip is checked against Spider-Man at C-10…C-14.
- **Check:** QA-WEB-01, QA-ANI-05, QA-ANI-12

### L01-0035 · —
- **Path:** `14 Studio Production\Knowledge\Concepts\Interface state before motion polish.md`
- **Gist:** Define HUD states (available, cooling, unavailable, awaiting outcome) before animating them, inside the approved Theme089 and Inked Steel style.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — HUD state design; the HUD is hidden for the whole cut (owner rule 9) and the subtitle layer follows QA-AUD-02.
- **Check:** —

### L01-0036 · S08b, S12a, S14c, S16
- **Path:** `14 Studio Production\Knowledge\Concepts\Modular kits and playable clearances.md`
- **Gist:** A modular kit repeats a connection contract; small gaps accumulate along a street, and the camera, not only the avatar, must fit tight spaces.
- **Verdict:** APPLIED
- **Applies to:** `Spider323Assets/Track` and `/Train` copy; SpiderStage323; C1, C7
- **How:** The elevated line is a kit: C7 places the 92-stud beam segments by their measured connection planes from z +905 to −400 so no gap or overlap accumulates over about 14 segments, pylons every ~40 studs outside both crossings and 6–10 studs short of `Z_END`, and the rear car as the Nose rotated 180° with its pivot verified. Build step 1 tests the shot cameras in the tight spots (S08b beside the car, S14c at the beam end) before any animation.
- **Check:** QA-CAM-04, QA-ANI-13, QA-VIS-02

### L01-0037 · global
- **Path:** `14 Studio Production\Knowledge\Concepts\Performance budgets from repeatable scenes.md`
- **Gist:** Budgets come from a measured, repeatable scenario on a baseline device; watch frame-time spikes at contact, memory and loading, and trim decoration before information.
- **Verdict:** CONSTRAINT
- **Applies to:** brief §9.9; SpiderUltPreview323; Low graphics and ReducedFlashes tiers; C7, C8
- **How:** The ≤ 0.6 ms average / ≤ 1.5 ms worst composer budget is measured over the full 0–28.5 s harness run with both actors and recorded settings; C8 reports the worst frame near 17.00 (heaviest burst) and the `new()` hitch from the `CinematicActors104` scans separately. Low and ReducedFlashes halve motes and sparks but keep every contact flare, its position and its timing.
- **Check:** QA-VFX-04, QA-LIF-01

### L01-0038 · global
- **Path:** `14 Studio Production\Knowledge\Concepts\Project constraints and evidence freshness.md`
- **Gist:** Current owner rules and live code govern; historical notes explain intent but can carry superseded values; label claims as current, historical, observed or proposed.
- **Verdict:** CONSTRAINT
- **Applies to:** brief §11 rules 1–2; this ledger's SUPERSEDED verdicts; Phase C re-check; C7
- **How:** Older vault values that conflict with dated owner lines are marked SUPERSEDED here, and Phase C re-reads every module it touches from the reopened place because the offline recovery save (2026-10-22 21:45) may be stale; a value found only in research never becomes a spec number without a chapter adopting it.
- **Check:** QA-CON-04

### L01-0039 · —
- **Path:** `14 Studio Production\Knowledge\Concepts\Responsive HUD and input continuity.md`
- **Gist:** HUD layouts must survive device and input changes (touch, controller, keyboard) and respect each device's usable screen region.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — gameplay HUD and input prompts; none are shown during the cut, and the letterboxed frame's aspect checks belong to C1.
- **Check:** —

### L01-0040 · S06, S10b, S13, S14a, S14c
- **Path:** `14 Studio Production\Knowledge\Concepts\Screen occupancy and combat readability.md`
- **Gist:** Judge effect coverage at the real camera distance and peak; keep the opponent, direction and contact visible, since stacked layers can wall off the view.
- **Verdict:** APPLIED
- **Applies to:** hit stack at 17.00, S06 ripple at a 3.2-stud orbit, brake sparks in S14a/S14c; brief §11.4 (effects never cover a contact, a quip face or the stop silhouette); C4
- **How:** C4's readability audit measures occupancy from each shot camera at its peak: at 17.00 the lens sits about 4 studs from K, so flare and ring scale are chosen for that distance and both soles stay visible through the 3-frame hold; brake sparks (≤ 60/s) stay below his silhouette in S14a/S14c. Coverage is a measured fraction of the 80 % letterboxed frame from stills, never an eyeballed percentage.
- **Check:** QA-VIS-02, QA-VFX-04, QA-CAM-05

### L01-0041 · S01–S16
- **Path:** `14 Studio Production\Knowledge\Concepts\Shot purpose and spatial continuity.md`
- **Gist:** Give each shot one job (establish, threaten, reveal scale, isolate a decision, confirm a consequence), establish positions first, and keep direction through cuts.
- **Verdict:** APPLIED
- **Applies to:** every shot's Information line; screen-direction law; S05 arc, S06 orbit; C1
- **How:** S05 establishes both fighters and their distance (9.8 → 7.3 studs) before the slow motion and the exchange; S06 is a 75° partial orbit kept on the east side, not a full revolution; C1 keys camera route and aim as separate tracks and watches foreground parallax. The review experiment is QA-VIS-01 run effects-off and shake-off at 16:9 and 4:3 with subtitles: viewers name the event, positions and next threat per shot.
- **Check:** QA-VIS-01, QA-CAM-05, QA-CAM-06

### L01-0042 · S02–S16
- **Path:** `14 Studio Production\Knowledge\Concepts\Signature motion and power shape.md`
- **Gist:** Identity comes from effort, rhythm and the body's relation to its power; summarise it in an identity sheet (silhouette, verb, force source, anticipation, aftermath).
- **Verdict:** APPLIED
- **Applies to:** Spider-Man's pose library (§7.4); C2, C6
- **How:** Proposal for C2: open the pose library with this cut's identity sheet: silhouette low and asymmetric (PERCH_CROUCH, THREE_POINT_LAND, TS_BRACE); verb "pull" (webs A, P, Y1/2, V turn momentum into force); source of force the wrists plus the train's own speed; anticipation the low coil (READY_LOW 11.55, 15.60); aftermath the three-point landing (5.10, 17.30). The names-hidden grayscale review of S07–S10 must read as an agile web-slinger against a brawler.
- **Check:** QA-VIS-01

### L01-0043 · S08b, S12a, S14c
- **Path:** `14 Studio Production\Knowledge\Concepts\Silhouette detail and viewing distance.md`
- **Gist:** Allocate model detail by intended viewing distance and review thumbnail, gameplay and close cinematic views separately.
- **Verdict:** APPLIED
- **Applies to:** gate G1; hero blocks vs fill zone (|z| ≤ 400); SpiderStage323; C1
- **How:** G1 captures the scaled car at 4, 12 and 40 studs, and close shots stay inside the detailed hero blocks with the fill meshes only as distant skyline. Proposal for C1/C7: add the closest lens-to-car distance per shot to the lens table and a G1 still at that distance; S08b's lens at train x 5.6 sits only about 1.6 studs from the car side (half-width ≈ 4.0), closer than any G1 still.
- **Check:** QA-VIS-02, QA-CAM-04

### L01-0044 · S05–S09
- **Path:** `14 Studio Production\Knowledge\Concepts\Startup threat and recovery as promises.md`
- **Gist:** Write each exchange from both sides: startup announces the action, active threat sets when and where it can connect, recovery shows the remaining commitment.
- **Verdict:** REFERENCE
- **Applies to:** C-09 (lunge whiff), C-10, C-11 (blocked), C-19 (stomp whiff); C3 acting notes
- **How:** Informs C3's per-beat acting: the target's lunge (wind-up 7.30–7.75, whiff 9.10, recovery to guard 9.25–9.35) and stomp (wind-up 14.20–14.50, whiff 14.75, stumble to 15.0) carry full startup and recovery so the misses read as earned by Spider-Man; the effects-off review must answer "why did this exchange go his way" for B6–B9. Gameplay control rules are untouched.
- **Check:** QA-VIS-01

### L01-0045 · S04, S05, S08b–S10a, S12b, S13
- **Path:** `14 Studio Production\Knowledge\Concepts\Support contacts and root motion.md`
- **Gist:** Support is a relationship over time: mark which foot, hand or prop carries the body when, and check the root route against those supports.
- **Verdict:** APPLIED
- **Applies to:** §7.1 support/root-owner table; `plant`/`hand` constraints; C-04…C-08, C-16, C-20, C-21…C-24, C-30; C2, C3
- **How:** Plants are measured in the space that carries them (train space after 5.10, so the 36-studs/s train never reads as drift), and every clip whose legs imply travel (Run2 19.00–19.95, the target's steps at 6.60/6.95 and 16.20–16.55, Climb 14.72–14.95) gets its playback speed solved from the root's train-space travel so soles do not skate. Drift found by QA-ANI-05 is attributed to clip, blend or root before anything is retimed.
- **Check:** QA-ANI-05, QA-ANI-06

### L01-0046 · global
- **Path:** `14 Studio Production\Knowledge\Concepts\Temporary objects and interruption cleanup.md`
- **Gist:** Every temporary effect needs an owner and an exit on every path, and cleanup must never remove a newer instance that shares its name.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderDirector323 restore list, SpiderFX323U, SpiderStage323; C7, C8
- **How:** Every instance the cut creates is registered in its run's owner table and destroyed by that table on completion, Stop, `Update` error, watchdog and `Destroy`; webs are cut through their own handles, never `W.clear()`, which would also take the kit's gameplay webs. The review experiment is QA-LIF-04 (back-to-back runs, identical object counts) plus QA-LIF-03's interrupts.
- **Check:** QA-LIF-02, QA-LIF-03, QA-LIF-04, QA-WEB-05

### L01-0047 · S08b, S12b, S14c
- **Path:** `14 Studio Production\Knowledge\Concepts\Texel density and material responsibilities.md`
- **Gist:** Texture consistency depends on UV allocation and viewing distance; compare adjacent surfaces in one view and keep colour, roughness and relief responsibilities separate.
- **Verdict:** REFERENCE
- **Applies to:** gate G1; `Spider323Assets/Train` (×1.6); C7
- **How:** Scaling the monorail meshes by 1.6 lowers the stripe and body textures' density by the same factor, so G1 judges the car beside the hero-block facades in one frame at 4 and 12 studs; the only allowed G1 fixes are scale (1.4–1.8) and colour, never new textures (brief §4.3).
- **Check:** QA-VIS-02

### L01-0048 · S07, S08a, S10a, S10b
- **Path:** `14 Studio Production\Knowledge\Concepts\Weapon arcs and motion spacing.md`
- **Gist:** Path and spacing are different problems: track the far tip, the grips and the pelvis separately and inspect acceleration, closest approach, contact and settle.
- **Verdict:** APPLIED
- **Applies to:** §7.2 arcs; C-10…C-14, C-25 witnesses; C2
- **How:** C2 tracks the fist end, the striking sole and the pelvis as separate paths for every strike (fist on a slight upward arc, hips leading the shoulder, the heel kick's foot on a horizontal circle), with slow spacing in the anticipation and a 4–8-frame fast approach into contact. A poses-only version of each strike is kept beside the interpolated one for the effects-off review.
- **Check:** QA-ANI-02, QA-ANI-14, QA-VIS-01

## 07 Game Design and Combat\Development Studies\Analytics and live operations

### L01-0049 · global
- **Path:** `07 Game Design and Combat\Development Studies\Analytics and live operations\Incident learning and follow through.md`
- **Gist:** Incident reviews separate facts from hypotheses and end in a few owned follow-ups that would have prevented, detected or contained the actual failure.
- **Verdict:** CONSTRAINT
- **Applies to:** teardown §5 defects 1–10; C8 regression list
- **How:** Proposal for C8: open the probe catalogue with a table mapping each v319 defect to the test that would have caught it (pops → QA-ANI-01/02, camera whips → QA-CAM-01, missed contacts → QA-ANI-10/12, empty seconds → QA-VIS-01, dialogue → QA-AUD-02, frame-rate effects → QA-VFX-03). Two defects have no test yet: the rushed follow-through (assert the τ catch-up ≤ 1.09× and no other warp) and the black opening (cold-client black hold ≤ 1.00 s).
- **Check:** QA-ANI-01, QA-CAM-01, QA-ANI-10, QA-VFX-03

## 02 R6 Animation\Development Studies\Animation and rigging

### L01-0050 · S02, S07, S08b, S09, S10a
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\A contact ledger for changing support.md`
- **Gist:** Before polishing, list which foot or hand carries the body and when it releases, one witness per contact; pivots and steps are deliberate support changes.
- **Verdict:** APPLIED
- **Applies to:** contact ledger §7.3 (C-01…C-31), §7.1 support column; C3
- **How:** The brief's ledger is this note's deliverable (one witness per contact: palm centre, sole centre, toe corner), with pivots and steps as declared support changes. Proposal for C3: add plant rows for Spider-Man's step-ins during the exchange (root z 35.6 → 34.4 at 9.40–9.70 and 34.2 → 32.6 at 10.85–11.25, §7.5), because a pelvis travelling 1.2–1.6 studs over locked feet is the note's "pulled by an invisible cable" failure.
- **Check:** QA-ANI-05, QA-ANI-10

### L01-0051 · global
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\A minimal animation round-trip witness scene.md`
- **Gist:** Keep a tiny witness scene (neutral pose, supported step, shoulder turn, prop attachment, fast extremity) that exposes pipeline changes before large sequences are reviewed.
- **Verdict:** APPLIED
- **Applies to:** SpiderUltPreview323, SpiderChoreography323; build order §9.10 step 2; C7, C8
- **How:** Proposal for C7/C8: a five-item witness spec run in the harness after every composer change (neutral pose, one planted step, a shoulder swing through 120°, a web held at `W.wrist`, a 4-frame jab) with its expected witness numbers stored beside it, so a regression in quaternion conversion, plant, hand or strike solving shows before the 28.5-s cut is reviewed; it replaces the FBX round trip, which 323 does not have.
- **Check:** QA-ANI-01, QA-ANI-05, QA-WEB-01

### L01-0052 · global
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Animation markers as semantic production cues.md`
- **Gist:** Name cues after the intended event, keep effect, sound and confirmed-combat cues separate, and prove cancellation or replay cannot fire a stale cue.
- **Verdict:** APPLIED
- **Applies to:** §8.1 event names in the spec's `events`/`fx` rows and `Q.Spider323`; CinemaAudio264 crossing semantics; C4, C5, C7
- **How:** FX and cue rows reference §8.1 event names (`heel`, `contact`, `snapL1`…) rather than raw seconds, so a logged F±x move carries its dependants; triggers fire once on crossing τ or t, and CinemaAudio264 never replays a cue more than 0.25 s late. Proposal for C8: add an interrupt at 16.98 beside 17.02 to prove no contact burst or sound fires after `Destroy`.
- **Check:** QA-LIF-03, QA-VFX-02

### L01-0053 · S05–S11a
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Blend windows that preserve contact poses.md`
- **Gist:** A blend is its own motion: decide what each hand-off preserves (support, aim, grip, silhouette); blending before full extension makes strikes fall short.
- **Verdict:** CONSTRAINT
- **Applies to:** body-layer `blendIn`/`blendOut` (§9.3); clip chains M1→M2→M3, WebPull→M4, BlockStart→BlockIdle→BlockBreak; C2, C3
- **How:** A strike layer's blend-out may not start before its contact frame plus declared hold (M1 into M2 only after 9.40; M3 after 10.40 + 2 frames), so every fist and sole reaches its witness. C2's layer table classifies each blend by what it protects (support → plant constraint on; aim → strike weight; silhouette → plain slerp), and joints a layer does not need are masked out so arm clips never move the hips.
- **Check:** QA-ANI-10, QA-ANI-05, QA-ANI-01

### L01-0054 · S07, S10b, S12b
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Comparing world arcs with camera-space arcs.md`
- **Gist:** Check an extremity's world path and its projected screen path in the real shot: travel toward the lens looks static, and tracking can cancel acceleration.
- **Verdict:** APPLIED
- **Applies to:** S10b flying kick and launch, S12b zip, S07 exchange; C1
- **How:** C1 overlays the projected paths of the soles and the target's chest in S10b (16.80–17.50) and of the zip in S12b (19.97–20.30): the target's −z flight comes partly toward the east-front lens, and S12b's follow rig (lag 0.10) can cancel the zip's speed, so both must still read as left-to-right travel on screen. Side-on S07 keeps the punches across the frame, the most readable case.
- **Check:** QA-CAM-06, QA-VIS-01

### L01-0055 · global
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Constraint baking without changing the pose.md`
- **Gist:** When constraints are baked for export, keep the editable rig and export copy separate and compare both at identical times at anticipation, contact and recovery.
- **Verdict:** REFERENCE
- **Applies to:** SpiderChoreography323 constraints (§9.3); C7, C8
- **How:** Explains why 323 evaluates plant, hand, strike and look constraints at runtime after the layers instead of baking them, so nothing is lost between authoring and game; its comparison method (overlay at anticipation, contact and recovery with identical τ and root) becomes C8's witness probe at C-10…C-14 and C-25.
- **Check:** QA-ANI-10

### L01-0056 · —
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\INDEX.md`
- **Gist:** Index of the animation and rigging notes: evidence at contacts and transitions, the owner's crouch and kick standard, the movement pack, protected locomotion.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists L01-0050…L01-0070; its scope lines repeat rules carried by those entries.
- **Check:** —

### L01-0057 · S01, S05, S07, S11a, S12b, S15
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Loop boundaries beyond matching the first pose.md`
- **Gist:** A loop needs matching direction and speed at its seam, not only matching poses; review many cycles and test entering and leaving the loop separately.
- **Verdict:** APPLIED
- **Applies to:** looping clips: StanceA, Spider316_Idle, BlockIdle, Stunned layer, Climb, Run2, HurtIdle; C2, C3
- **How:** C2/C3 list, for each looping clip in the cut (StanceA 0–6.60, Spider316_Idle 5.35–8.00, BlockIdle 9.35–10.40, Climb 14.72–14.95, the Stunned layer from 17.65, Run2 19.00–19.95, HurtIdle 25.50–26.20), the τ at which its local time wraps, place no wrap on a contact, a quip or the S01 head scan, and C8 checks joint velocity continuity across each wrap.
- **Check:** QA-ANI-01, QA-VIS-01

### L01-0058 · S12a, S12b
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Movement pack 322.md`
- **Gist:** The purchased BZ1 walk and runs became the default locomotion, stored as the pack's exact keys; stylised heroes are rebased on them and fliers untouched.
- **Verdict:** APPLIED
- **Applies to:** Spider-Man's run 19.00–19.95 (Run2 legs from `LocoPack322`); C2
- **How:** Run2 is sampled from `LocoPack322`'s exact authored keys (licence: in-game use only, nothing uploaded) from its right-foot contact (`from` = 0), so the first stride is foot-for-foot; its speed is solved from the root's train-space speed (the note's duty/sweep sole measurement, if `LocoPack322.Metrics` still exists offline) so soles plant, and C2 keeps each joint step ≤ 30°, since the note measured 36°/frame when a run played at 1.35×. As in the note, one writer owns the joints: no CityDirectionalAnimation smoothing on the doubles.
- **Check:** QA-ANI-01, QA-ANI-05

### L01-0059 · S07, S08a, S10a, S10b
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Preserving snap when smoothing noisy motion.md`
- **Gist:** Mark extrema and contacts before any filtering and repair the responsible control locally; blanket smoothing dulls strikes, as the owner already complained.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderChoreography323 (no smoothing pass, no rate limiter); declared snaps; C2
- **How:** The composer has no runtime smoothing pass or per-frame rotation limiter (the Spider197 lesson in owner preferences); pops are prevented at the source (quaternion slerp, compatible poses) while strike frames are declared snaps allowed up to 45° for ≤ 3 frames. C2 marks for every strike its first intent, peak extension, reversal and settle frame before any ease is tuned.
- **Check:** QA-ANI-01, QA-ANI-02

### L01-0060 · S08b, S07, S13
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Preventing elbow and knee pole flips.md`
- **Gist:** Near-straight limbs make the IK bend direction ambiguous, so the elbow can flip; treat the pole path as part of the action and sweep reaches.
- **Verdict:** CONSTRAINT
- **Applies to:** `hand`, `strike` and `plant` aims in SpiderChoreography323; HANG_ONE_HAND (13.30–14.72), jab extension, TS_BRACE; C7
- **How:** Rigid R6 limbs have no elbow or knee, but the same flip appears when a limb aim is built as a look-at with a world up vector and the target passes near that axis, as with the arm straight up in HANG_ONE_HAND (Shoulder X ≈ +180°). Proposal for C7: solve every aim as the shortest-arc rotation from the limb's current axis in Root/torso space, keeping the clip's twist, and sweep each aim through its full range in the harness.
- **Check:** QA-ANI-01, QA-ANI-02

### L01-0061 · S04, S09, S10a, S12b
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Prop release and handoff without a jump.md`
- **Gist:** A released or caught object must hold the same world position and orientation at the hand-off frame; the hand follows through without dragging it.
- **Verdict:** APPLIED
- **Applies to:** web releases (W-A 4.90, W-V 15.20, W-Y1/2 16.80, W-N1 20.12); root segment boundaries and `transfer` (city → train at 5.10, 14.72–15.20); C4, C7
- **How:** Web lines leave the wrist with their end state continuous at release (snap whip from the last line pose, plain release fading from it). Proposal for C7: extend brief §9.3's boundary rule (position within 0.05 studs, velocity within 5 %) to orientation and angular velocity (≤ 2° and ≤ 5 %), because the pendulum → ballistic hand-offs at 4.90 and 15.20 can otherwise snap the body's rotation even when the root position matches.
- **Check:** QA-ANI-03, QA-ANI-04, QA-WEB-01

### L01-0062 · S02, S04, S07, S09, S10a, S10b
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\R6 crouches and kicks owner standard.md`
- **Gist:** Owner rule: crouches lower the root and tuck the legs into the torso; kicks need whole-body anticipation, 3–6 strike frames, a 2-frame hold, planned recovery.
- **Verdict:** CONSTRAINT
- **Applies to:** PERCH_CROUCH, THREE_POINT_LAND, READY_LOW, the 10.95–11.13 crouch; C-12 heel kick, C-25 flying kick; C2
- **How:** Brief rule 8 and QA-ANI-08/09 encode it; the heel kick pivots on the left sole (yaw ≥ 300° with the sole centre held). Proposal for C2: M3 starts at 10.24 and contacts at 10.40 (9–10 frames), so C2 must show that the clip's opening frames are the spin coil and the leg's fast extension spans 3–6 frames; likewise the flying kick holds its tuck 16.60–16.90 and extends to FLYING_KICK_EXT in the last 3–6 frames before 17.00.
- **Check:** QA-ANI-08, QA-ANI-09, QA-ANI-05

### L01-0063 · S07, S08a, S10b
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Reducing animation keys by contact error.md`
- **Gist:** Judge key reduction by spatial error at witnesses (soles, fist ends, prop tips, face direction) between keys, not by key count or joint-angle error.
- **Verdict:** APPLIED
- **Applies to:** sparse key layers (squad/slerp) in SpiderData323; C-10…C-14, C-25; C8
- **How:** 323 interpolates sparse key poses rather than dense bakes, so C8 measures witness error between keys, not at them: fist ends, soles and palms at 240 Hz around each contact, plus the peak-extension time against §8.1, because a late peak separates the hit from its sound and flash.
- **Check:** QA-ANI-10, QA-ANI-05

### L01-0064 · global
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Rest-pose axes as a rig compatibility contract.md`
- **Gist:** Matching joint names do not guarantee matching axes; record a rig contract and test one joint at a time, mirrored side included.
- **Verdict:** CONSTRAINT
- **Applies to:** pose convention §9.5; composer joint map; `Anim323` mirroring; CinematicActors104 doubles; C2, C7
- **How:** §9.5 is the contract, measured on StarterCharacter's Motor6D C0/C1; C2 restates it with a one-joint-at-a-time diagnostic (each joint ±30° on X/Y/Z) including the left side, where Left Shoulder −Z raises the arm. Proposal for C7: at `new()`, compare each double's six Motor6D C0/C1 rotations with StarterCharacter's and log once if a costume's rig differs, since the signs were measured on one rig.
- **Check:** QA-ANI-10, QA-LIF-01

### L01-0065 · S06, S07, S10b
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Retiming an action without moving its meaning.md`
- **Gist:** Uniform speed changes compress every phase; retime phase by phase, keep contact cues on their poses, and check effects and sounds on other clocks.
- **Verdict:** CONSTRAINT
- **Applies to:** τ map and holds (§8.2); clip `speed` keys; clock ownership (cuts, audio, shake on t); C2, C5, C7
- **How:** The brief removes v319's blanket recovery compression (1.36×, 1.2×); holds stop τ and catch up at ≤ 1.09×; clips are retimed per phase with speed keys (Slash1 1× → 0.1× → 1× around 7.95–9.05) so contacts land on §8.1. Because audio and cuts run on real t, C5 checks every one-shot against its τ event within one frame outside the holds.
- **Check:** QA-ANI-10, QA-LIF-07

### L01-0066 · S03, S04, S05, S07, S09, S10b
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Rotation continuity through turns and spins.md`
- **Gist:** A spin must keep its intended number and direction of turns: checkpoint the accumulated rotation, never switch representation mid-action, and check the spin's centre separately.
- **Verdict:** CONSTRAINT
- **Applies to:** heel kick (≥ 300° yaw, 9.95–10.52), dive (≈ 110° pitch), tuck flip 4.90–5.05, back-tuck 15.20–15.55, target 180° turn 5.40–6.00 and half tumble 17.05–17.50; C2, C7
- **How:** This is the teardown's 179° hip and 116° root flip. Rotations beyond 180° are never keyed as end orientations: ballistic `spin = {axis, turns}` and accumulated yaw keys at most 90° apart are converted to quaternions per sample, so slerp cannot take the short way; the heel kick's centre is the support sole, checked separately from its orientation.
- **Check:** QA-ANI-01, QA-ANI-03, QA-ANI-14

### L01-0067 · S07, S08a, S10b
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Scale variants without stretching contact logic.md`
- **Gist:** Shared actions across body sizes are judged by contact logic (reach, foot height, head clearance), and scaling one participant differs from scaling the pair.
- **Verdict:** CONSTRAINT
- **Applies to:** target-size adaptation (§9.6); C3 worked scales 0.8, 1.0, 1.3, 1.6
- **How:** §9.6 implements it: target offsets scale, Spider-Man's motion stays and `strike` re-aims. C3's worked examples check the target's root height (3 × scale above the roof, so short heroes do not hover), guard height at C-10/C-11 and chest height at C-13/C-25, and QA-ANI-12 also runs with a bulky-costume target because accessories intersect where skeletons do not.
- **Check:** QA-ANI-07, QA-ANI-10, QA-ANI-12

### L01-0068 · S02, S08b, S13, S14a, S15
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Secondary motion with an explicit settling deadline.md`
- **Gist:** Secondary motion should explain acceleration and weight and settle by a deadline before the next readable pose; add one system at a time.
- **Verdict:** APPLIED
- **Applies to:** noise layers (breathing, tremble), the S08b hang sway, stitch arm recoils, strand sag; C2, C4
- **How:** Every secondary layer gets a settle deadline in the spec: the hang sway decays within 0.5 s (13.30–13.80) before the 13.90 reach; each 2–4° recoil per stitch strand settles inside the 0.2 s before the next shot; the strands' sag (25.30) settles before the S16 salute at 27.40; noise layers stay ≤ 2° and the 9-Hz tremble runs only in S14a.
- **Check:** QA-ANI-01, QA-VIS-01

### L01-0069 · S05, S10a, S10b, S12b
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Separating body motion from travel distance.md`
- **Gist:** Decide which system owns travel and which owns the pose; mixing them causes double travel or skating, so keep a travel sheet.
- **Verdict:** CONSTRAINT
- **Applies to:** §7.1 root owner column; clip layers with Root translation (Slash1 lunge, HitPack lurches, Land); C2, C3, C7
- **How:** Proposal for C7: each clip layer declares whether its Root translation is used as travel or zeroed, so a HitPack lurch or the Slash1 lunge never adds to the root segment's own motion. C2/C3 add a travel sheet per actor (τ, root, support foot) in which travel starts at the push-off (lunge 7.75, stagger 16.20, spring 16.60) and never during the anticipation.
- **Check:** QA-ANI-04, QA-ANI-05

### L01-0070 · S06–S10b
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Two-actor contact as a shared spatial solve.md`
- **Gist:** Author paired contacts around one shared staging origin with explicit offsets and witness owners; dragging the receiver to meet a hand makes feet slide.
- **Verdict:** CONSTRAINT
- **Applies to:** train space as the shared origin (§4.1), blocking map §7.5, C-09…C-14, C-19, C-25; `strike` constraints; C3
- **How:** Both fighters live in train space from 5.10, the blocking map is the shared plan, and `strike.at = {actor, part, off}` follows the receiver's part so a turning target carries the contact. Proposal for C3: the target's two 0.3-stud pushbacks at 9.40 and 9.70 are not in the contact ledger, so declare them as slides (with scuff dust) or make each a small step, or QA-ANI-05 fails on planted soles.
- **Check:** QA-ANI-05, QA-ANI-06, QA-ANI-10

## 12 Audio and Voice\Development Studies\Audio

### L01-0071 · S06, S07, S08a, S09, S10b
- **Path:** `12 Audio and Voice\Development Studies\Audio\Audio event timing and visual contact.md`
- **Gist:** Keep the whoosh (acceleration), the contact transient (accepted collision) and the aftermath (decay) apart so no sound promises a hit that never happened.
- **Verdict:** APPLIED
- **Applies to:** `Q.Spider323` one-shots at the strikes and misses; CinemaCues264, CinemaAudio264; C5
- **How:** C5's cue sheet keeps three rows per strike: the whoosh on the accelerating frames (`whoosh` 10.24, 16.60), the contact transient exactly on the §8.1 contact (`punch` 9.40, `punch2` 9.70, `punch3`+`body` 10.40, the 17.00 stack) and the tail after it. The two misses get no contact transient (9.05 `whoosh` only; 14.75 `clang` on metal). Proposal for C8: log each one-shot's start against its event and fail any that lands more than one frame from it outside the holds.
- **Check:** QA-AUD-01, QA-AUD-03, QA-VIS-04

### L01-0072 · S05–S10b, S13–S16
- **Path:** `12 Audio and Voice\Development Studies\Audio\Combat cue priority and masking.md`
- **Gist:** Give every cue a job and a priority (warning, confirmation, place, sting); reserve a short dry transient for real contact and let low tails recede.
- **Verdict:** APPLIED
- **Applies to:** C5 mix and priority ledger; the two hushes; the VO dip
- **How:** C5's priority ledger puts the owner's lines first (effects dip to 0.7 while a line plays), contact transients second (short and dry, with the beds hushed 0.12 s before 17.00 and 24.95), and the train beds as place and stakes. The picture-hidden listening test must still name every contact and hear "Heads up!" (14.60–15.51) through the dense `zip` 14.55, `rope` 14.70 and `clang` 14.75 cluster.
- **Check:** QA-AUD-02, QA-AUD-03

### L01-0073 · S07, S10b, S11a
- **Path:** `12 Audio and Voice\Development Studies\Audio\Impact tails and overlapping frequency space.md`
- **Gist:** Separate an impact's onset from its rumble, debris and decay; stacked long tails bury the next event, so limit overlap before the next important cue.
- **Verdict:** APPLIED
- **Applies to:** S07 hit cluster (9.40–11.25); the 17.00 stack followed by 17.50 and 17.60; C5
- **How:** C5 shortens tails so each onset is heard: the S07 hits 0.3 s apart use short dry variants, and the 17.00 `deepBoom` + `sub` tail must fall below the 17.50 `clang`/`debris` and the 17.60 `arcing`/`discharge` onsets, returning to a quieter baseline before the runaway whine climbs.
- **Check:** QA-AUD-03, QA-VIS-04

### L01-0074 · S05, S07, S09, S11b, S15
- **Path:** `12 Audio and Voice\Development Studies\Audio\Voice concurrency in crowded fights.md`
- **Gist:** Give voice lines a function, audience and concurrency policy; a postponed action line becomes obsolete, and captions must match the line actually played.
- **Verdict:** APPLIED
- **Applies to:** DLG_01–DLG_05 placements (Appendix A); CinemaAudio264 subtitles and LATE window; C5
- **How:** The five owner lines never overlap (5.30, 9.15, 14.60, 18.45, 26.05; the last ends 28.40), each sits where its action is current, and CinemaAudio264 drops rather than postpones one-shots more than 0.25 s late; C5 confirms voice lines follow the same rule, so "Heads up!" can never play after the 14.75 stomp, and subtitles come only from the line actually started. Proposal for C5: state whether nearby players' gameplay voice lines can reach a participant during the cut, and duck them if so.
- **Check:** QA-AUD-02

## 01 Cutscenes\Development Studies\Cinematography

### L01-0075 · S01–S16
- **Path:** `01 Cutscenes\Development Studies\Cinematography\A cinematic validation pass organized by shot intent.md`
- **Gist:** Review each shot against its job with a shot ledger (purpose, subject, critical moment, dependencies, fallback): animatic first, then effects, then interruptions.
- **Verdict:** CONSTRAINT
- **Applies to:** C8 visual review protocol; build order §9.10; C1 shot ledger
- **How:** C8 runs the review in this order: mannequin camera pass (build step 1), effects-off bodies, effects on, then interruption cases; each defect is logged with its first visible frame and the responsible layer (body, camera, FX, post). Stills alone never pass a shot: 10-fps filmstrips plus normal-speed playback catch brief intersections in fast moves (the 13.15 edge scrape, the S12b zip).
- **Check:** QA-VIS-01, QA-VIS-02, QA-VIS-03, QA-CAM-04

### L01-0076 · S01–S16
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Action-safe framing across viewport shapes.md`
- **Gist:** Define an action-safe region from the viewports and letterbox; keep face, contact and travel direction inside it, and never put subtitles over contact.
- **Verdict:** CONSTRAINT
- **Applies to:** C1 aspect checks (16:9, 16:10, 4:3, 21:9); subtitles during DLG_02 (9.15–11.19) over C-10…C-13
- **How:** C1's contact sheet shows each key moment at the four aspects with the 10 % letterbox bars and the subtitle band drawn; contacts must sit above the subtitle band and inside the 5 % margin, which matters most while DLG_02's subtitle runs over the whole exchange. Because Roblox fixes the vertical FOV, 4:3 loses width: a two-shot that crops a fist there is re-staged deeper, not widened.
- **Check:** QA-CAM-05, QA-AUD-02

### L01-0077 · S03, S04, S16
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Avoiding unintended roll in overhead camera paths.md`
- **Gist:** Look-at cameras roll or flip near straight up or down; treat position, aim and roll as separate decisions with an explicit up reference.
- **Verdict:** CONSTRAINT
- **Applies to:** camera rigs (§6); S03 inverted roll; C1, C7
- **How:** The rig builds orientation from position, aim and an authored roll, never a bare look-at: S03 keeps its pitch no steeper than 70° down and rotates 180° → 0° about the view axis with an explicit up vector (3.85–4.20). C1 lists each shot's extreme pitch so none nears ±90° (S03 and S04's behind-below follow are the steepest), and any roll outside S03 and S08b's constant 4° fails.
- **Check:** QA-CAM-07, QA-CAM-02

### L01-0078 · S02, S08b, S12a, S14b, S14c, S15
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Camera clearance as a swept volume problem.md`
- **Gist:** A camera route is a volume: sample the path densely, check near view and frame edges, and prefer a fallback angle to clipping or pumping.
- **Verdict:** CONSTRAINT
- **Applies to:** brief §6 clearance; per-shot alternates; C1, C8
- **How:** QA-CAM-04 sweeps the lens sphere at 240 Hz (0.6 studs vs set, train and beam; 0.5 vs actors), and C8 sizes that sphere to at least the near plane's half-diagonal at the widest lens (S08b, 80°). No solver nudges the camera per frame; a blocked shot switches to its declared alternate (S01's east pass-by) or a logged smallest offset, with the cornices to |x| = 16 at 76–106 studs raycast for S14b.
- **Check:** QA-CAM-04, QA-CAM-03

### L01-0079 · global
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Camera ownership as a temporary lease.md`
- **Gist:** A cinematic acquires, updates and releases the camera through a lease with a generation token, and keeps the lifecycle separate from the shot data.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderDirector323 lease (§9.7); `camera.shots` data; C7
- **How:** §9.7 is this contract (saved CFrame, Focus, FOV, type, subject and mouse state; `CameraLease323` guid; idempotent release; subject fallback to the current Humanoid), and `camera.shots` carries no lifecycle logic. To avoid two writers alternating, C7 states the director's write order relative to the gameplay camera script (for example a render-step binding after the camera priority).
- **Check:** QA-LIF-02, QA-LIF-03, QA-LIF-05

### L01-0080 · S01, S04, S06, S10b, S16
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Choosing a dolly move or a field-of-view change.md`
- **Gist:** A dolly changes parallax and proportions; a FOV change reframes without parallax; choose by the beat and keep the two curves separate.
- **Verdict:** APPLIED
- **Applies to:** S10b push-in and FOV punch; S04 speed-breathing lens; C1
- **How:** C1 stores position and FOV curves separately and justifies each: S10b's snap is a physical dolly toward K (parallax sells the rush) while the −12 % FOV punch at 17.00 is a separate impact accent; S04's lens breathes with speed while its follow offset stays fixed. C1 reviews S10b once with only the dolly and once with only the punch, at matched final screen size, before combining them.
- **Check:** QA-CAM-02, QA-VIS-01

### L01-0081 · S00, global
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Cinematic interruption with a useful fallback shot.md`
- **Gist:** A failed cinematic must leave the player oriented: define fallbacks for missing actors, unloaded content and interruption, never invent a hit, never wait on black.
- **Verdict:** CONSTRAINT
- **Applies to:** readiness and fallbacks (§9.8); SpiderDirector323, SpiderStage323; C7, C8
- **How:** The black hold is capped at 1.00 s and S01 then fades up regardless; missing train assets get grey stand-in cars and beam, a missing city gets the `Fallback316` slabs; an `Update` error or a removed actor ends the scene for that client with a full restore and no stand-in "hit" (the server alone applies damage). C8 removes each dependency at a different phase (before 0.30, in S04, at 17.00, in S13) and checks camera, letterbox, subtitles, post and input.
- **Check:** QA-LIF-02, QA-LIF-03, QA-LIF-06

### L01-0082 · S06
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Depth of field that supports the action hierarchy.md`
- **Gist:** Depth of field should point at each beat's subject with motivated focus pulls; shots must read sharp first, and the blur is removed on exit.
- **Verdict:** APPLIED
- **Applies to:** S06 DOF (head focus, `InFocusRadius` 1.5, far .25, pull to the fist at 8.9); SpiderDirector323 restore; C1, C4
- **How:** S06's pull is motivated: his head while he reads the punch, then the fist at 8.9 as attention moves to the threat; the shot is approved sharp first (QA-VIS-01 runs with DOF off). Contacts C-10…C-14 and C-25 are never outside the focus range, and the DOF object belongs to the director and is removed on every exit path.
- **Check:** QA-VIS-01, QA-LIF-02

### L01-0083 · S00, S01
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Distant cinematic staging and streamed content.md`
- **Gist:** A distant stage needs a readiness manifest verified on the viewing client before it is shown; the owner wants complete worlds without voids.
- **Verdict:** CONSTRAINT
- **Applies to:** the set at O (§4.1), `AssetStreaming310`, `Stage:Ready()`, `ContentProvider:PreloadAsync` (§9.8); C7
- **How:** The stage at O is local and self-contained; `Stage:Ready()` is the manifest (city complete, track and train placed, every mesh fetch past Loading/None), evaluated on the viewing client, with preloading started when the director module loads. C8's Play list includes a cold client (first activation after join), the teardown's open question about cached `Spider255Assets`.
- **Check:** QA-LIF-01, QA-LIF-06, QA-VIS-04

### L01-0084 · S01, S02, S06, S13, S14a
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Eyeline targets and headroom during moving close-ups.md`
- **Gist:** Aim close-ups at a shot-specific target (eyes, chest, fist, the gap between actors), leave lead room, and never lock aim to a bobbing root.
- **Verdict:** APPLIED
- **Applies to:** camera aims in §6; C1
- **How:** Aims are named parts or points, never the HumanoidRootPart: S06 frames his head plus 0.4 studs toward the fist (lead room toward the threat), S02 aims 6 studs into the canyon he looks at, S13/S14a aim at his chest so the spread arms stay in frame. Aim lags (0.08–0.15 s, time-sampled) keep the crouch bob from cropping the head, and offsets scale with the actor (§9.6).
- **Check:** QA-CAM-05, QA-CAM-02

### L01-0085 · —
- **Path:** `01 Cutscenes\Development Studies\Cinematography\INDEX.md`
- **Gist:** Index of the cinematography production notes: shot purpose, lenses, continuity, clearance, ownership, timing and fallbacks.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists L01-0075…L01-0093; its scope lines repeat rules carried by those entries.
- **Check:** —

### L01-0086 · S06, S10b, global
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Local post-processing without leaking into gameplay.md`
- **Gist:** A cinematic grade needs an owner and lifetime, restores the current context rather than the starting one, and avoids blinding white and heavy bloom.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderDirector323 post (Bloom .3/22/1.25, ColorCorrection, S06 desaturation and vignette, DOF), SpiderStage323 Atmosphere and parked map effects; C4, C7
- **How:** Every effect the cut adds is created and destroyed by the director, and parked map effects are re-parented rather than re-created. Proposal for C7: when the scene ends because the arena changed (server Stop, "Arena changed"), restore only what the director created or parked instead of writing the start snapshot of Lighting over the new map's values.
- **Check:** QA-LIF-02, QA-LIF-03, QA-VFX-04

### L01-0087 · S01–S16
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Matching Blender lenses to Roblox field of view.md`
- **Gist:** A lens number is not a shot spec: record sensor, fit, aspect and FOV axis, convert geometrically, and check edge landmarks per aspect.
- **Verdict:** APPLIED
- **Applies to:** C1 lens table (vertical FOV and 16:9 horizontal equivalent)
- **How:** 323 authors Roblox's vertical `FieldOfView` directly, so no Blender lens is converted; C1's lens table derives the horizontal angle with hFOV = 2·atan(tan(vFOV/2)·aspect) for 16:9, 16:10, 4:3 and 21:9, and checks edge landmarks (the S07 fists, S13's outer strands) at each aspect, including animated lens curves (S04 62° → 74°, S10b punch).
- **Check:** QA-CAM-05

### L01-0088 · S06→S07, S07→S08a, S08a→S08b, S10a→S10b, S10b→S11a
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Matching action across cuts without hiding the hit.md`
- **Gist:** A cut must continue the action phase: skipping approach and contact disconnects a strike, repeated motion lands it twice, and flashes cannot fix geography.
- **Verdict:** APPLIED
- **Applies to:** cut times in §8.1; C-14, C-16, C-25, C-27; C1
- **How:** Every cut falls between phases, never on a contact: 9.25 after the slip completes, 12.75 mid hammer-raise so S08a shows the drop and C-14, 13.40 just after the 13.30 edge catch, 16.80 mid-tuck so S10b holds the whole extension and frame 1020, 17.55 after the 17.50 slam. No incoming shot re-shows motion already seen, and each cut is reviewed effects-off without the flash.
- **Check:** QA-CAM-01, QA-VIS-01

### L01-0089 · S02, S06, S10b, S14a
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Near-plane clipping in costume and weapon close-ups.md`
- **Gist:** Close-ups can slice masks, accessories or props at the near plane; review the costume's animated bounds, including head turns and secondary motion.
- **Verdict:** CONSTRAINT
- **Applies to:** S06 orbit at radius 3.2–3.6 with the fist crossing the lens side (9.05–9.12), S14a at 4.5 studs, S10b at about 4 studs; owner rule 10 (costume kept); C1, C8
- **How:** Because the doubles keep the player's costume, QA-CAM-04's actor set must include both doubles' accessory handles, not only the six body parts. C1 checks S06 at the fist pass, where the target's arm crosses between Spider-Man's face and the lens and must stay ≥ 0.5 studs from it.
- **Check:** QA-CAM-04

### L01-0090 · global
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Sampling camera motion from time instead of frame count.md`
- **Gist:** Evaluate the camera pose from sequence time, not per-frame deltas; avoid smoothing that lags contacts, and handle cuts separately from interpolation.
- **Verdict:** CONSTRAINT
- **Applies to:** `C.Camera(τ, t)`; follow-rig lag (§6); clock ownership (§8.2); C1, C7
- **How:** The camera is a pure function of time (paths on τ, shake on t) with no stateful springs or per-frame deltas, and follow lag means sampling the actor `lag` seconds in the past. The shot is chosen from real t, so a hitch near a cut jumps to the current shot without interpolating across it (the v319 cut-bleed bug). C8 steps the harness at 30, 60, 144 Hz and an irregular schedule and compares camera CFrames at named events.
- **Check:** QA-CAM-01, QA-CAM-03, QA-VFX-03

### L01-0091 · S05–S16
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Screen direction continuity through an attack exchange.md`
- **Gist:** Draw an overhead diagram of attacker, receiver and line of action per shot; cross it only when shown or re-established, as the axis moves.
- **Verdict:** CONSTRAINT
- **Applies to:** the screen-direction law (§6); C1 overhead diagrams
- **How:** The brief's law is this diagram as a rule: from S05 every side-on camera sits east looking west so the train's travel and the finisher read left to right, along-track shots (S08b, S11a, S11b, S13, S14a, S14c, S16) are the neutral bridges, and no west-side angle follows S04. C1 adds an overhead diagram per act with each actor's screen side per shot.
- **Check:** QA-CAM-06, QA-VIS-01

### L01-0092 · S02, S11b, S12a, S14b, S16
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Selling large scale with stable spatial anchors.md`
- **Gist:** Scale reads through known anchors (a hero silhouette, a horizon, architecture); show hero, source and destination before abstraction, and keep one directional cue through transitions.
- **Verdict:** APPLIED
- **Applies to:** the train as the known-size object (§3.2); wides S02, S11b, S12a, S14b, S16; C1
- **How:** Each scale shot keeps an anchor the viewer already knows: the perch capstone with the train far below (S02), the last pylon and the 48-stud drop (S11b), the 22.4-stud car with the hero's silhouette (S12a, S14b); the direction cue "south, toward the end of the line" holds from S11b to S16. C1 confirms at 4:3 that S12a's runner and S14b's eight strands stay visible.
- **Check:** QA-CAM-05, QA-VIS-01

### L01-0093 · S01–S16
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Shot timing driven by information rather than duration.md`
- **Gist:** Time each shot by what the viewer learns, drop shots that add nothing, and never fill a fixed runtime with slow motion.
- **Verdict:** APPLIED
- **Applies to:** every shot's Information line; length argument (§3.4); designed cut points S08–S09, S12a
- **How:** All 22 shots carry an Information line and fail acceptance without it; the 28.5 s length is argued from the owner's 25-s floor with no travel-only shot, and the only slowed time is S06's 1.1 s. Its stripped-animatic test is QA-VIS-01: after one viewing a reviewer describes every beat, and a shot that adds nothing is flagged against the designed cut points.
- **Check:** QA-VIS-01

## 07 Game Design and Combat\Development Studies\Combat design

### L01-0094 · S10b
- **Path:** `07 Game Design and Combat\Development Studies\Combat design\Confirmed hits versus predicted contact.md`
- **Gist:** Fast and trustworthy feedback differ: players must tell an attempt from real damage, proven with a result matrix of accepted, blocked and rejected outcomes.
- **Verdict:** REFERENCE
- **Applies to:** C-25 at 17.00; QA-LIF-07 Play check; C8
- **How:** Informs the lead's Play check: record the server's damage confirmation (damage number, crosshair) against the 17.00 hit stack on a bot and on a player, including Studio's simulated delay, so a late confirmation is never read as a second hit; the cut's own presentation stays deterministic.
- **Check:** QA-LIF-07, QA-VIS-04

### L01-0095 · —
- **Path:** `07 Game Design and Combat\Development Studies\Combat design\Non-damaging mobility and combat value.md`
- **Gist:** Movement actions such as the Q dash have tactical value without damage; review position, commitment and endpoint behaviour.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — Q-dash and grapple tuning; the cut changes no gameplay movement.
- **Check:** —

### L01-0096 · —
- **Path:** `07 Game Design and Combat\Development Studies\Combat design\Outnumbered fights and stacked pressure.md`
- **Gist:** In free-for-all fights stacked restrictions from several attackers can remove every escape; review how a G scene affects surrounding fighters.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — multi-attacker balance; the participants' server hold and return (HOLD310, RETURN310 at 27.50) are kept unchanged by brief §9.1.
- **Check:** —

### L01-0097 · —
- **Path:** `07 Game Design and Combat\Development Studies\Combat design\Target selection during crowded fights.md`
- **Gist:** Target assistance should express the player's intent; define which evidence selects a target for each move class.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — target choice for the ultimate stays in the server contract (`Activate {origin, direction}`), unchanged.
- **Check:** —

## 07 Game Design and Combat\Development Studies\Economy and progression

### L01-0098 · —
- **Path:** `07 Game Design and Combat\Development Studies\Economy and progression\Mastery progression without combat inflation.md`
- **Gist:** Progression can recognise skill without increasing combat statistics.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — progression and economy design.
- **Check:** —

### L01-0099 · —
- **Path:** `07 Game Design and Combat\Development Studies\Economy and progression\Reward grants independent of reveal animation.md`
- **Gist:** A reward reveal presents an outcome but must not decide it; grants must survive skips and disconnects.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — pack and reward economy; the same presentation-is-not-authority idea for damage is carried by L01-0029.
- **Check:** —

## 07 Game Design and Combat\Development Studies\Game design

### L01-0100 · S07, S08a, S10b
- **Path:** `07 Game Design and Combat\Development Studies\Game design\Novelty versus learned combat language.md`
- **Gist:** A hero should feel distinctive while shared signals (confirmed hit, unavailable action, big threat) keep one meaning across the roster.
- **Verdict:** REFERENCE
- **Applies to:** SpiderFX323U hit stacks; owner rules 4 and 6; C4
- **How:** Informs C4: the cut reuses the game's shared hit language (warm two-frame flash, flare, ring and sparks from existing textures, the 317 "regular hit effects") so the 17.00 contact reads as the same kind of event as any finisher, while Spider-Man's identity lives in the webs and acrobatics, not in a private impact style.
- **Check:** QA-VFX-01, QA-VFX-02

### L01-0101 · —
- **Path:** `07 Game Design and Combat\Development Studies\Game design\Spectator information and combat boundaries.md`
- **Gist:** Decide what spectators may see and keep watching separate from controlling, including camera behaviour when a subject despawns.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — spectator mode; the director is participant-only and bystanders see nothing (as today); subject loss is covered by L01-0079 and L01-0081.
- **Check:** —

### L01-0102 · —
- **Path:** `07 Game Design and Combat\Development Studies\Game design\The repeatable fight decision loop.md`
- **Gist:** An arena needs a repeatable decision loop worth returning to: read a threat, approach, commit, interpret, reposition.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — core-loop design outside the cinematic.
- **Check:** —

## 08 Scripting and APIs\Development Studies\Luau architecture

### L01-0103 · global
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\Allocation discipline in repeated combat loops.md`
- **Gist:** Find allocation-heavy loops before optimising; separate immutable definitions, per-actor buffers and per-action records; pooling needs a complete reset contract.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderChoreography323 hot path, SpiderData323, SpiderFX323U; brief §9.9; C7
- **How:** The composer reuses per-actor pose and CFrame buffers every frame (no table creation inside `C.Spider`, `C.Target`, `C.Camera`), while the spec and decoded clips are immutable and shared. Hit-stack emitters are either fully reset (rate, `TimeScale`, parent) before reuse or simply recreated, since there are only six hits; C7 measures allocations over the full run before optimising anything else.
- **Check:** QA-LIF-01, QA-LIF-04, QA-VFX-04

### L01-0104 · global
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\Module contracts that isolate combat policy.md`
- **Gist:** Keep command acceptance, resolution, rewards and presentation in separate modules with small public surfaces, and break require cycles with narrow callbacks.
- **Verdict:** CONSTRAINT
- **Applies to:** the 323 module split (§9.1); public composer API; C7
- **How:** Each module has one owner and a small surface: the composer is a pure function of time that writes no instances, the stage owns the set, FX owns effects and the director owns lifecycle and camera; nothing requires the director (no cycle), and no client module touches damage, which stays in `UltimateService101`.
- **Check:** QA-CON-04, QA-LIF-01

### L01-0105 · global
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\Movement ownership leases across combat systems.md`
- **Gist:** Temporary movement authority should be an owned lease released only by its owner; overlapping sequences expose stale restores.
- **Verdict:** CONSTRAINT
- **Applies to:** real characters under HOLD310 and `CinematicUntil`; anchored doubles; SpiderDirector323 restore; C7, C8
- **How:** The real characters stay under the server's hold and `CinematicUntil` (unchanged), the doubles are anchored clones written only by the composer, and the director restores only the camera, mouse and UI state it saved, never AutoRotate or movement it did not acquire. C8 adds the overlap cases: dash into the ultimate, death mid-cut, respawn during restore.
- **Check:** QA-LIF-03, QA-LIF-05

### L01-0106 · global
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\State machines for legal combat transitions.md`
- **Gist:** Replace combinable flags with explicit states and guarded transitions; an exit restores only what its own action acquired and rejects stale releases.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderDirector323 lifecycle; C7
- **How:** Proposal for C7: model the director as explicit states (acquiring, black hold, playing, restoring, done) with every exit path (completion, server Stop, `Update` error, watchdog, `Destroy`) a guarded transition, so a second `Destroy`, a Stop arriving after restore, or a watchdog firing after completion are no-ops.
- **Check:** QA-LIF-03, QA-LIF-04

## 05 Models and Materials\Development Studies\Modeling and materials

### L01-0107 · S01, S16
- **Path:** `05 Models and Materials\Development Studies\Modeling and materials\Distance simplification that protects the silhouette.md`
- **Gist:** When simplifying for distance, protect the contour features that identify an object and judge the engine result at real viewing distances.
- **Verdict:** REFERENCE
- **Applies to:** fill zone beyond |z| 400; gate G1 at 40 studs; C1
- **How:** Informs the backdrop judgement: the low-detail `Fill*_01_Far` meshes must read as skyline silhouettes through S01's long lens (otherwise its allowed east pass-by alternate is used) and stay out of S16's frame; G1 checks the scaled car's outline at 40 studs. No RenderFidelity writes at runtime (owner Studio rule).
- **Check:** QA-VIS-02

### L01-0108 · S08b, S13, S14c
- **Path:** `05 Models and Materials\Development Studies\Modeling and materials\Smooth shading cannot repair a faceted silhouette.md`
- **Gist:** The owner rejects faceted curved models; contour smoothness and shading are separate checks at the nearest approved camera.
- **Verdict:** CONSTRAINT
- **Applies to:** `Spider323Assets/Train` (monorail meshes ×1.6); gate G1; owner model-style rule (2026-10-11)
- **How:** G1 adds a grazing silhouette still of the nose car against the sky at S14c's distance (5.5 studs) and from S13's front view, because ×1.6 scaling enlarges any facets on the monorail's curved nose; if the outline shows facets, G1's stop-and-report applies, since no new mesh may be uploaded.
- **Check:** QA-VIS-02

## 07 Game Design and Combat\Development Studies\NPC AI

### L01-0109 · —
- **Path:** `07 Game Design and Combat\Development Studies\NPC AI\Bots use the same combat policy through an adapter.md`
- **Gist:** Bots should act through an adapter to the same combat policy as players, with unsupported actions kept explicit.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — bot combat policy; the cut only needs a bot as a valid target, which QA-LIF-07 covers.
- **Check:** —

### L01-0110 · —
- **Path:** `07 Game Design and Combat\Development Studies\NPC AI\Direct steering without fighting authored movement.md`
- **Gist:** Bot steering and authored movement need one movement owner; steering yields during cinematics and resumes only if still valid.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — bot steering; a bot target's real body is held server-side and the cut poses only its anchored double.
- **Check:** —

### L01-0111 · —
- **Path:** `07 Game Design and Combat\Development Studies\NPC AI\Tactical spacing around approved move ranges.md`
- **Gist:** Bots should hold spacing for a reason tied to their available attacks and the room to retreat.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — bot positioning in normal play.
- **Check:** —

## 09 Physics and Networking\Development Studies\Networking

### L01-0112 · global
- **Path:** `09 Physics and Networking\Development Studies\Networking\A latency laboratory for combat disagreements.md`
- **Gist:** Judge networking with a matrix of delay, loss and stalls from paired perspectives, with acceptance defined before code changes.
- **Verdict:** REFERENCE
- **Applies to:** the lead's Play checklist (C8); QA-LIF-07
- **How:** Informs C8's Play checklist: run the cut with a human target on a second client at steady and variable simulated delay, comparing each participant's frame 1020 with the server's damage and recording late-start behaviour; Studio simulation is labelled as such, not as live evidence.
- **Check:** QA-LIF-07, QA-VIS-04

### L01-0113 · S00, global
- **Path:** `09 Physics and Networking\Development Studies\Networking\Cinematic synchronization with phase and cancellation.md`
- **Gist:** Synchronise a cinematic by phase from one start time with generation tokens; each client derives the current phase and follows a stated late-entry policy.
- **Verdict:** CONSTRAINT
- **Applies to:** `startedAt` clock (§0, §9.2); readiness hold; CinemaAudio264 LATE window; server Stop; C7
- **How:** Every participant computes t from the server's `startedAt`, so a late client lands in the current shot rather than replaying from 0; one-shots more than 0.25 s late are skipped. Proposal for C7: write the late-entry policy down (fade up over 0.20 s into whichever shot is current; the readiness hold still caps black at 1.00 s), and make Stop and completion idempotent per run token.
- **Check:** QA-LIF-03, QA-LIF-07

### L01-0114 · global
- **Path:** `09 Physics and Networking\Development Studies\Networking\Combat intent as the network contract.md`
- **Gist:** Clients send intent; the server resolves legality, targets and damage from its own state and rejects stale contexts.
- **Verdict:** CONSTRAINT
- **Applies to:** server contract `Ultimate101:FireServer("Activate", {origin, direction})` (§1.3); UltimateService101
- **How:** The cut keeps the intent-only request and the server's single damage at DamageAt untouched; the client director only presents, and QA-CON-04 diffs the server service against its source.
- **Check:** QA-CON-04

### L01-0115 · —
- **Path:** `09 Physics and Networking\Development Studies\Networking\Late join snapshots and incremental updates.md`
- **Gist:** Late joiners need a current snapshot with generation, phase and deadlines, not a replay of past events.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — match-state replication; a late joiner is a bystander and sees nothing of the participant-only cut.
- **Check:** —

### L01-0116 · —
- **Path:** `09 Physics and Networking\Development Studies\Networking\Remote fighter interpolation without changing move timing.md`
- **Gist:** Smooth remote fighters without hiding threat timing, and never blend a teleport or cinematic placement as if it were walking.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — network interpolation of live fighters; the doubles are local and deterministic, and the bodies' return at 27.50 is server behaviour kept as is.
- **Check:** —

## 07 Game Design and Combat\Development Studies\Player onboarding

### L01-0117 · —
- **Path:** `07 Game Design and Combat\Development Studies\Player onboarding\Teaching movement while preserving locomotion.md`
- **Gist:** Teach the approved movement and camera controls without changing locomotion for the tutorial.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — onboarding design.
- **Check:** —

## 14 Studio Production\Development Studies\Production and release

### L01-0118 · —
- **Path:** `14 Studio Production\Development Studies\Production and release\Configuration snapshots between rounds.md`
- **Gist:** Live configuration needs an adoption boundary so one match never mixes old and new rule values.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — live config rollout; `UltimateConfig101` is a static module edited once (brief §9.1).
- **Check:** —

### L01-0119 · global
- **Path:** `14 Studio Production\Development Studies\Production and release\Staging parity and deliberate differences.md`
- **Gist:** A test environment helps only when its differences from production are recorded; for a cinematic, real client rendering and network conditions matter.
- **Verdict:** CONSTRAINT
- **Applies to:** C8 final report and evidence pack; SpiderUltPreview323 vs Play
- **How:** C8's report carries a parity sheet: what the Edit harness proves (data, contacts, cleanup, frame-rate stepping), what only Studio Play shows (Trails, real client rendering, damage numbers, network timing), and what remains for the owner's published build; nothing is saved or published by the build (owner rule 1).
- **Check:** QA-VIS-04, QA-LIF-07

## 10 Optimization and QA\Development Studies\Quality assurance

### L01-0120 · global
- **Path:** `10 Optimization and QA\Development Studies\Quality assurance\Error triage by player impact.md`
- **Gist:** Rank errors by player-visible consequence, group by symptom and version, give each an owner, and never silence warnings to look clean.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderDirector323 error policy (§9.8); declared warnings; C8
- **How:** C8 lists the declared warnings (stand-in assets, scale clamp, `Update` error) and QA-LIF-01 fails on any other; an `Update` error is contained by pcall → one warning → full restore (play continues and the server still applies damage), and nothing is suppressed to tidy the log.
- **Check:** QA-LIF-01, QA-LIF-06

### L01-0121 · global
- **Path:** `10 Optimization and QA\Development Studies\Quality assurance\Timing defects and diagnostic interference.md`
- **Gist:** Pausing, logging or profiling can hide timing bugs; trace lightly with owner generations and re-test with instrumentation removed.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderUltPreview323 probes; §9.9 cost measurement; C8
- **How:** C8 measures per-frame cost in a run without probes or printing and runs the QA probes in a separate stepped pass; timing-sensitive defects (cut alignment, lease release) are traced with a compact log (t, τ, shot id, lease guid), and every fix is re-checked with instrumentation removed.
- **Check:** QA-LIF-01, QA-CAM-01

## 10 Optimization and QA\Development Studies\Security and abuse

### L01-0122 · —
- **Path:** `10 Optimization and QA\Development Studies\Security and abuse\Movement anomaly checks with authored-motion context.md`
- **Gist:** Server speed checks must understand legitimate hero motion and bound exemptions to accepted actions.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — anti-cheat; the cut moves only local anchored doubles, and the real bodies' hold and return are unchanged server behaviour.
- **Check:** —

## 11 UI and UX\Development Studies\UI and accessibility

### L01-0123 · —
- **Path:** `11 UI and UX\Development Studies\UI and accessibility\Notification priority during combat.md`
- **Gist:** Combat notifications need a priority order, concurrency limit and replacement rule so stale messages never cover the fight.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — HUD notifications are hidden for the whole cut (owner rule 9) and return on restore.
- **Check:** —

### L01-0124 · S06, S10b
- **Path:** `11 UI and UX\Development Studies\UI and accessibility\Reduced motion with equivalent information.md`
- **Gist:** Reduced-motion alternatives must keep the information the motion carried, and switching the preference mid-animation must still resolve correctly.
- **Verdict:** REFERENCE
- **Applies to:** ReducedFlashes, HitFlash and CameraShake variants; SpiderDirector323; C4, C7
- **How:** Informs the accessibility variants: with flashes reduced the 17.00 contact still reads (warm vignette pulse, shake ×0.4) and with shake off the FOV punch and hit stack still mark it. Proposal for C7: state whether these settings are read once at `new()` or live, and C8 toggles them mid-run accordingly.
- **Check:** QA-CAM-08, QA-VFX-02

### L01-0125 · S01–S16
- **Path:** `11 UI and UX\Development Studies\UI and accessibility\Safe areas and combat control reservations.md`
- **Gist:** Platform UI, device cutouts and touch controls reserve screen edges; layouts must stay legible inside the real usable area.
- **Verdict:** REFERENCE
- **Applies to:** letterbox and subtitle layer; UI hide and restore; C1, C8
- **How:** Informs the mobile check: the subtitle band and the letterboxed frame must sit inside the device's safe area (the ScreenGui safe-inset setting), and the touch controls hidden with the other UI must return on every restore path.
- **Check:** QA-AUD-02, QA-LIF-02

## 03 VFX\Development Studies\VFX production

### L01-0126 · S04, S09, S13, S14b, S16
- **Path:** `03 VFX\Development Studies\VFX production\Beam texture motion across changing lengths.md`
- **Gist:** A beam's texture flow must keep direction and scale as its length changes; test with an asymmetric texture at short and long spans.
- **Verdict:** REFERENCE
- **Applies to:** web strands via `SpiderWebs316` (W-A shortening, stitch strands lengthening S13–S14c); C4
- **How:** Informs C4's web review: read `SpiderWebs316`'s texture mode offline and compare a stitch strand at its shortest (at stick) and longest (by 24.95); since the module is not edited (§9.1), a stretching pattern is either accepted as its known look or hidden with the `W.fire` width and travel parameters.
- **Check:** QA-VIS-02

### L01-0127 · S07, S08a, S09, S10b, S13–S14c
- **Path:** `03 VFX\Development Studies\VFX production\Burst timing that survives variable playback speed.md`
- **Gist:** Author impacts as explicit bursts tied to the cue (burst, sustain, tail), not emitters left on for approximate delays; test varied playback speed and interruption.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderFX323U bursts and continuous emitters; teardown defect 10; C4
- **How:** Hit stacks use `Emit(n)` at the τ contact (§9.9 counts: flare 1, dots ≤ 9, ring 1, sparks ≤ 26) and never a briefly enabled Rate; continuous layers (wind ≤ 45/s, brake sparks ≤ 60/s, motes) set Rate from speed so density is frame-rate independent; a burst moves with its event name if an F±x event shifts, and repeated runs never accumulate density.
- **Check:** QA-VFX-03, QA-VFX-04, QA-LIF-04

### L01-0128 · S04, S05–S11a, S12b–S14a
- **Path:** `03 VFX\Development Studies\VFX production\Emission space and inherited motion on moving heroes.md`
- **Gist:** Decide whether an effect belongs to the body now or to where it was; choose part-locked or world emission deliberately and clear discontinuities.
- **Verdict:** APPLIED
- **Applies to:** every train-borne effect (contact flares, rings, dust, sparks, wind, brake sparks); SpiderFX323U; C4
- **How:** On a train moving 36–54 studs/s the choice is visible in every riding camera. Proposal for C4: contact flares, rings and the sense ripple are `LockedToPart` on a train-space carrier so they do not slide off the fighters (a world-space flare would trail about 11 studs within 0.3 s of 17.00), while dust, sparks and wind streaks emit in world space and stream backward to sell speed; anchored carriers moved by CFrame report no velocity, so `VelocityInheritance` cannot fake either.
- **Check:** QA-VIS-02, QA-VFX-03

### L01-0129 · S04, S08a, S10b, S11a, S14c
- **Path:** `03 VFX\Development Studies\VFX production\Smoke occlusion envelopes around the contact point.md`
- **Gist:** Give smoke an occlusion envelope (where and when it may hide detail), thin it near the key silhouette, and let it dissipate quickly.
- **Verdict:** APPLIED
- **Applies to:** landing dust (5.10, 17.30), edge scrape puff (13.15), nose-roof slam dust (17.50), beam-end puff (24.95–25.1); C4
- **How:** The 17.50 slam dust must clear the target's torso before the 17.55 cut, because S11a frames him lying in the foreground; landing dust sits behind or below the body from the shot camera; the beam-end puff drifts down below the nose and never crosses his stop silhouette (brief §11.4); every dust layer dissipates within C4's 1.5 s law.
- **Check:** QA-VIS-02, QA-VFX-04

## 14 Studio Production\Knowledge\Development\World design

### L01-0130 · S05, S07, S08a
- **Path:** `14 Studio Production\Knowledge\Development\World design\Clutter clusters that leave movement and target silhouettes clear.md`
- **Gist:** Cluster environmental clutter with open space between, and keep quiet surfaces behind frequent engagement zones so hands and preparation stay readable.
- **Verdict:** REFERENCE
- **Applies to:** the train roof as the fight floor; the streaming facades behind the side-on shots; C1, C4
- **How:** Informs C1/C4: the roof stays free of dressing so feet and hands read against the plain silver roof, and the S07 stills at C-10…C-13 are checked for the guard and fists reading against the busy streaming facades, using the §4.5 actor lights rather than more set changes.
- **Check:** QA-VIS-02

### L01-0131 · S02, S07, S11b, S12a, S16
- **Path:** `14 Studio Production\Knowledge\Development\World design\Landmark hierarchy from skyline to local doorway.md`
- **Gist:** Landmarks at several scales orient the viewer; protect a few dominant silhouettes, and beware haze hiding a landmark at the distance where it should orient.
- **Verdict:** APPLIED
- **Applies to:** the perch tower, both crossings, the end-of-line stub and last pylon, `FarEndS`; the stage Atmosphere (§4.5); C4
- **How:** The cut's landmark ladder is the tower (S02), the north crossing behind the launch (S07), the south crossing (S12a) and the end of the line (S11b). C4 checks the S11b still under the 323 Atmosphere (density .30, haze 1.4): the beam's end, 160 studs away at 18.25 and 48 studs by 19.10, must read clearly as "the track ends", adjusting haze within C4's per-shot bounds if it softens.
- **Check:** QA-VIS-01, QA-VIS-02

### L01-0132 · S05, S07, S08a, S09, S12b, S14b
- **Path:** `14 Studio Production\Knowledge\Development\World design\Reserving camera space inside detailed architecture.md`
- **Gist:** Detailed architecture needs a camera-space plan as well as a walking-space plan; mark the volume where the camera moves and test it with actors present.
- **Verdict:** APPLIED
- **Applies to:** the riding east cameras in the 14-stud corridor between cars and facades; C1
- **How:** The riding cameras (S07 at x 11.5, S08a 12.5, S09 9.5, S12b 10.5) travel with the train through the corridor between the cars (x ≈ ±4) and the facades (|x| 18, cornices to |x| 16 at 76–106), sweeping 100+ studs of facade per shot. Proposal for C1: before fixing x offsets, extract from the mesh bounds and heightmap the minimum facade |x| along each camera's swept z range at its height, so one sign or balcony cannot clip a single frame.
- **Check:** QA-CAM-04

### L01-0133 · S01, S16, global
- **Path:** `14 Studio Production\Knowledge\Development\World design\Streaming research under the complete-world preference.md`
- **Gist:** The owner wants visually complete worlds: treat "no void" as an acceptance requirement and verify presence on the viewing client from every cinematic viewpoint.
- **Verdict:** CONSTRAINT
- **Applies to:** `Spider255Assets.City`, `Spider323Assets`, `AssetStreaming310`; fill zone and `FarEndN/S`; C1, C7
- **How:** No camera may show a void: C1's backdrop audit lists, per shot, the blocks in frame (hero, fill or the FarEnd caps) and confirms set or sky behind every edge, especially S01's long lens north and S16's crane south of z −400; presence is checked on the viewing client after `Stage:Ready()`, not from the server hierarchy.
- **Check:** QA-VIS-02, QA-LIF-06

## 13 Tools and Plugins\Plugin Training

### L01-0134 · S07, S10b, B7–B10
- **Path:** `13 Tools and Plugins\Plugin Training\Eclipse R6 animation workflow.md`
- **Gist:** Eclipse method for R6: record the rig, write a beat sheet, block extremes first, apply the owner's crouch and kick standard with FPS stated.
- **Verdict:** REFERENCE
- **Applies to:** C2 strike phase tables; owner kick standard; QA-ANI-09
- **How:** Eclipse is not operated for 323 (runtime composer, brief §1.3; MVP 314 found no scripting route), but its method transfers to C2: a per-strike beat sheet (intent, load, travel, contact, follow-through, recovery), extremes blocked before interpolation, the strike point recorded in the target's space, and every frame count stated with its FPS. The brief reads the owner's frame counts at 60 fps (a 2-frame hold is 0.033 s); see open question 1.
- **Check:** QA-ANI-09, QA-VIS-01

### L01-0135 · global
- **Path:** `13 Tools and Plugins\Plugin Training\Eclipse cameras layers and export.md`
- **Gist:** Decide why a camera moves before keying it, give each layer one purpose, separate the three export contracts, and keep one runtime camera owner.
- **Verdict:** REFERENCE
- **Applies to:** SpiderDirector323 camera ownership; spec body layers (§9.3); C2, C7
- **How:** No Eclipse export is used and no plugin API is invented; its transferable rules are already in 323: one runtime camera owner composing base shot, shake and accessibility scaling (§9.7), and body layers inspected in isolation. Proposal for C2: give every layer row a one-line purpose comment (comments only, since the §9.3 schema is locked).
- **Check:** QA-CAM-08, QA-LIF-05

### L01-0136 · global
- **Path:** `13 Tools and Plugins\Plugin Training\Eclipse curves contacts and twitch diagnosis.md`
- **Gist:** Diagnose twitching where it first appears, ledger contacts in world and platform space, compare real orientations, not Euler numbers, and smooth only culprits.
- **Verdict:** CONSTRAINT
- **Applies to:** QA-ANI probes; the city → train `transfer` at 5.10; C8 defect triage
- **How:** C8 adopts its failure-to-action table to triage QA-ANI failures by first divergence (spec keys, composer output, posed double); joint steps are the quaternion angle of prev⁻¹·cur, never Euler differences (179° → −179° is a 2° step); plant drift on the moving train is measured in train space with world motion reported beside it; the sample right after a space switch (5.10, 14.72–15.20) is checked for a jump.
- **Check:** QA-ANI-01, QA-ANI-03, QA-ANI-05

## 09 Physics and Networking\Studio Playbook\Engineering and Physics

### L01-0137 · global
- **Path:** `09 Physics and Networking\Studio Playbook\Engineering and Physics\01 Combat contracts and legal state transitions.md`
- **Gist:** State each move's observable promise, separate input, eligibility, consequence, presentation and cleanup, and use one timeline with half-open intervals and de-duplicated cue crossing.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderChoreography323 segments, layers and shots; SpiderFX323U and CinemaAudio264 cue triggering; C7
- **How:** Every root segment, layer and shot uses a half-open interval [t0, t1), so a boundary sample (the 5.10 city → train transfer, every cut) has exactly one owner; cues fire for the crossed interval (τprev, τ] with de-duplication, so the zips at 16.05 and 16.09, which share one frame at 30 Hz, each fire once. The cinematic never adds a damage window: one DamageAt at 17.00.
- **Check:** QA-CAM-01, QA-VFX-03, QA-CON-02

### L01-0138 · S03, S07, S08a, S10b
- **Path:** `09 Physics and Networking\Studio Playbook\Engineering and Physics\03 Gravity impulses constraints and responsive motion.md`
- **Gist:** Choose the motion contract (impulse, force, velocity constraint or visual arc), keep units explicit, use the ballistic formulas, and give root and pose separate owners.
- **Verdict:** APPLIED
- **Applies to:** `ballistic` segments (§9.3): the dive (g_c 60), the target's launch 11.25 and hammer 12.95, the target's flight 17.05–17.50; C2, C3
- **How:** The cut's arcs are kinematic (anchored doubles, no impulses or `Workspace.Gravity`), so each segment states its g in studs/s². Applying v0y = √(2gh): the uppercut launch (18 studs/s up, apex 4.5 at +0.5 s) implies g = 36, not 60, and from that apex the target would be back on the roof by about 12.25, so no single parabola keeps him airborne to hammer at 12.95; C3 must declare an apex hang (open question 3).
- **Check:** QA-ANI-14, QA-ANI-04

## 07 Game Design and Combat\Studio Playbook\Player Experience

### L01-0139 · S06–S09
- **Path:** `07 Game Design and Combat\Studio Playbook\Player Experience\01 Prove the ordinary fight is worth repeating.md`
- **Gist:** An ordinary exchange must offer a readable threat, a response and an understood result; test clean hits, misses and successful defences from both sides.
- **Verdict:** REFERENCE
- **Applies to:** B6–B9 exchange design; C3
- **How:** Informs B6–B9: the exchange already contains the note's three outcomes (the blocked jab and cross, the missed lunge and stomp, the clean heel, uppercut and kick), and the effects-off review checks that each one explains itself; its playtest and instrumentation method concerns ordinary gameplay.
- **Check:** QA-VIS-01

## 14 Studio Production\Knowledge\Topics

### L01-0140 · —
- **Path:** `14 Studio Production\Knowledge\Topics\Animation and body mechanics.md`
- **Gist:** Topic hub: pose intention, support and timing must agree, with links to the animation concepts, studies and reference cards.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — link hub; its concepts are carried by L01-0023, L01-0034, L01-0045 and L01-0048.
- **Check:** —

### L01-0141 · —
- **Path:** `14 Studio Production\Knowledge\Topics\Arena combat and counterplay.md`
- **Gist:** Topic hub: study each exchange from both players, with links to combat concepts and reference cards.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — link hub; its concepts are carried by L01-0029 and L01-0044.
- **Check:** —

### L01-0142 · —
- **Path:** `14 Studio Production\Knowledge\Topics\Character identity and roster research.md`
- **Gist:** Topic hub: connect each hero to its dossier without conflating versions.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — link hub; its concepts are carried by L01-0027 and L01-0042.
- **Check:** —

### L01-0143 · —
- **Path:** `14 Studio Production\Knowledge\Topics\Cutscenes and cinematography.md`
- **Gist:** Topic hub: every shot should reveal useful action and return control coherently.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — link hub; its rules are carried by L01-0041, L01-0026 and L01-0076.
- **Check:** —

### L01-0144 · —
- **Path:** `14 Studio Production\Knowledge\Topics\Maps and environmental composition.md`
- **Gist:** Topic hub: routes, landmarks and detail composed around readable play.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — link hub; its concepts are carried by L01-0024 and L01-0036.
- **Check:** —

### L01-0145 · —
- **Path:** `14 Studio Production\Knowledge\Topics\Modeling and materials.md`
- **Gist:** Topic hub: recognisable forms and consistent surfaces for their viewing distance.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — link hub; its concepts are carried by L01-0043 and L01-0047.
- **Check:** —

### L01-0146 · —
- **Path:** `14 Studio Production\Knowledge\Topics\Performance and reliability.md`
- **Gist:** Topic hub: measure representative load and keep essential information while reducing cost.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — link hub; its concepts are carried by L01-0037 and L01-0046.
- **Check:** —

### L01-0147 · —
- **Path:** `14 Studio Production\Knowledge\Topics\Production pipeline and constraints.md`
- **Gist:** Topic hub: carry source intent into the target and track current rules and actual verification.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — link hub; its concepts are carried by L01-0033 and L01-0038.
- **Check:** —

### L01-0148 · —
- **Path:** `14 Studio Production\Knowledge\Topics\Reference study navigator.md`
- **Gist:** Navigation page listing about a hundred reference cards by the production question each helps answer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — link list; the R0xx cards themselves are ledgered in B04.
- **Check:** —

### L01-0149 · —
- **Path:** `14 Studio Production\Knowledge\Topics\Research evidence and experiments.md`
- **Gist:** Topic hub: ask a concrete question and keep what the evidence can and cannot establish.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — link hub; its concepts are carried by L01-0030 and L01-0032.
- **Check:** —

### L01-0150 · —
- **Path:** `14 Studio Production\Knowledge\Topics\UI and interaction design.md`
- **Gist:** Topic hub: improve UI state clarity within the approved art.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — link hub (NA-UI subject); its concepts are L01-0035 and L01-0039.
- **Check:** —

### L01-0151 · —
- **Path:** `14 Studio Production\Knowledge\Topics\VFX and readable spectacle.md`
- **Gist:** Topic hub: start from the effect's message, then choose shapes, carriers and layers.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — link hub; its concepts are carried by L01-0025, L01-0028, L01-0031 and L01-0040.
- **Check:** —

## References

### L01-0152 · S01–S16, S10b
- **Path:** `91 Shared References\Reference Collections\Cutscene and VFX references.md`
- **Gist:** The owner's quality bar (2026-10-11): eight studied videos distilled into contrast, layering, timing contrast, camera authorship and a clean frame, plus a playbook.
- **Verdict:** APPLIED
- **Applies to:** S10b finisher, every hit stack, the grade and flash; SpiderFX323U, SpiderDirector323; C1, C4
- **How:** Applied: timing contrast at 17.00 (beds hushed 0.12 s before, a 2-frame warm flash, the 3-frame hold, the slower S11a aftermath), layered stacks cleared within 1.5 s, no HUD, and its reading of "2 or 3 frames" as 0.03–0.05 s supports the brief's 60-fps frame counts. Superseded: mesh-built effects (2026-10-17 non-mesh rule), white impact-frame strobes (rules 4 and 6), slow motion via AdjustSpeed (owner 2026-10-13, §8.2), PointLight 3 (cap 2), Dutch tilts and the playbook's 1–3° shake roll (QA-CAM-07, so the impulse shake carries no roll). Proposal for C1: use its "hero ≥ 40 % of frame height except scale shots" as the lens-table target, listing S01, S11b, S12a, S14b and S16 as the scale exceptions.
- **Check:** QA-VFX-02, QA-VFX-04, QA-CAM-07, QA-CAM-05

### L01-0153 · S05, S06
- **Path:** `91 Shared References\Reference Collections\DC cinematic prompt package.md`
- **Gist:** Delivery record of four DC cinematic briefs (Flash, Superman, Green Lantern, Batman) with owner images, sampled video studies and the term mawarikomi.
- **Verdict:** REFERENCE
- **Applies to:** S05 arc, S06 orbit; C1
- **How:** Only the camera idea transfers: S05's arc from over the shoulder to the east side and S06's orbit are mawarikomi moves (the camera travels around the framed subject and reveals real parallax), which C1 can name as such; the hero-specific briefs and images (Earth laps, space, Batmobile) do not apply.
- **Check:** QA-CAM-02

### L01-0154 · —
- **Path:** `91 Shared References\Reference Collections\Owner screenshots.md`
- **Gist:** Uncaptioned gallery of every image the owner sent from 2026-10-03 to 2026-10-10.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — an uncaptioned image index, not opened for this ledger; the crouch reference C2 uses (`r6-crouch-tucked-leg-20261017.png`) is not in it.
- **Check:** —

### L01-0155 · —
- **Path:** `91 Shared References\Reference Collections\VFX and animation deep dive index.md`
- **Gist:** Index of the VFX and animation deep dives, the tutorial catalog and earlier libraries, with retrieval advice and verification scope.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — an index; the animation guide is L01-0160 and the libraries are L01-0156 and L01-0157.
- **Check:** —

### L01-0156 · S07, S13–S14c
- **Path:** `91 Shared References\Reference Collections\VFX and animation tutorial catalog.md`
- **Gist:** Catalog of twenty downloaded VFX and animation tutorials, each with a sampled 16-frame study and a one-line application note.
- **Verdict:** REFERENCE
- **Applies to:** C2 (effort and weight), C4 (effect timing); reference receipts
- **How:** Informs where to look, using the catalog's own notes (no sheet was opened for this ledger): the heavy-weight study's "show effort and bracing rather than slowing the move" guides TS_BRACE/TS_STRAIN in S13–S14c, the VFX timing lesson (less on-screen effect time) guides C4's hit stacks, and the foot-contact lesson supports the pivot witnesses (L01-0020); any receipt citing them must record the sampled review mode.
- **Check:** QA-VIS-01, QA-VIS-02

### L01-0157 · S03, S04, S06, S07, S10b
- **Path:** `91 Shared References\Reference Collections\VFX and cinematic research library.md`
- **Gist:** The owner's three liked effect clips (compact charge, brief bright release, expanding rings, fast cleanup) plus eight tutorials, with proposed phase recipes and staging advice.
- **Verdict:** APPLIED
- **Applies to:** hit stacks at C-12, C-13, C-14, C-25; camera impulses; speed staging; C1, C4
- **How:** C4 builds each hit stack in the owner-liked order (compact core, a brief warm release, an expanding ring, sparks, quick cleanup) starting from the library's ranges (anticipation 0.10–0.25 s, accent 0.03–0.08 s, primary 0.15–0.40 s, fading support 0.25–0.70 s); C1 keeps shake as a short impulse along the hit direction (−z at 17.00), separate from the base path and without roll. Its speed contrasts are already staged (S03's camera falling at 85 % so he pulls away; S06's slowed world); its Blender-mesh recipes are superseded by the 2026-10-17 non-mesh rule.
- **Check:** QA-VFX-02, QA-CAM-08, QA-VIS-02

### L01-0158 · S01, S04–S10b, S11b, S15, S16
- **Path:** `91 Shared References\Reference Collections\Wydkendrixk cinematic reference.md`
- **Gist:** Sampled study of the owner's Roblox cinematic reference: motivated camera moves, changing shot sizes, canyon parallax for speed, visible preparation, and time for consequences.
- **Verdict:** APPLIED
- **Applies to:** riding cameras (parallax), S01 and S11b (route before collision), S15 (quiet reset), S16 (largest image); C1, C6
- **How:** Speed comes from near-far parallax (facades 14 studs from the train streaming past the riding cameras) rather than shake; the route is shown before each collision (S01's canyon and train, S11b's track end before the stop); the quiet S15 precedes the largest image, S16's web fan, which ends on a clear hero pose as the owner prefers. Its weaknesses are excluded: no smoke over faces or contacts and no peak blast that erases detail.
- **Check:** QA-VIS-01, QA-VIS-02

## UI

### L01-0159 · —
- **Path:** `11 UI and UX\SMASH UI\UI direction - Inked Steel.md`
- **Gist:** The menu and HUD skin: machined metal and gold under comic ink, Oswald and Bangers type, starbursts and caption boxes for big moments.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — menu and HUD styling, hidden during the cut; its comic accents (starbursts, caption boxes) must never enter the cinematic layer (owner rule 4, QA-VFX-01).
- **Check:** —

## Workflows

### L01-0160 · S07–S10b, global
- **Path:** `02 R6 Animation\Production Guides\Animation deep dive.md`
- **Gist:** An 11,000-word animation guide: name visible causes, rig contracts, blocking, locomotion, transitions, trajectories, contact-centred combat, reactions, camera as action, time ownership and gameplay validation.
- **Verdict:** APPLIED
- **Applies to:** B7 exchange (C-10…C-14), C-25; SpiderChoreography323, SpiderUltPreview323; C2, C3, C8
- **How:** Its combat chapter shapes B7: each strike changes intention (jab pressures the guard, cross drives, heel breaks it, web-pull draws in, uppercut launches), the off hand keeps a purposeful guard, and reaction, flash, sound and camera accent share one contact landmark per C-row, with §8.2 answering its hit-stop questions (what freezes, what continues, how τ resumes). Its cinematic test list (entry from anywhere, completion, cancel, death, respawn, missing assets, every layer restored, repeated activation for leaks) is QA-LIF-01…06, and its report labels are brief §12's. Proposal for C8: a costume worst-case sheet (PERCH_CROUCH, THREE_POINT_LAND, HANG_ONE_HAND, the heel kick's twist, TS_STRAIN; the target's HAMMER_RAISE) rendered with a caped or bulky costume to record accessory clipping, which its clipping chapter asks for and owner rule 10 makes unavoidable.
- **Check:** QA-ANI-10, QA-LIF-03, QA-LIF-04, QA-VIS-02

### L01-0161 · global
- **Path:** `02 R6 Animation\Production Guides\Animation quality workflow.md`
- **Gist:** The owner's animation brief: Inspect, Fix, Test, Improve, Report against sliding, snapping, transitions, contacts, reactions and clipping, tested in play; notes, not orders.
- **Verdict:** CONSTRAINT
- **Applies to:** QA-ANI suite; final report (brief §12); C8
- **How:** Its problem list becomes the cut's checks: foot sliding QA-ANI-05, snapping QA-ANI-01/02, landings QA-ANI-07 at 5.10 and 17.30, melee and hit reactions QA-ANI-09/10 with the HitPack clips, clipping QA-ANI-12/13 and QA-CAM-04, hand and web placement QA-WEB-01; "broken IK" does not apply to rigid R6. Testing in real play is the lead's QA-VIS-04 and QA-LIF-07, and the final report uses its FIXED • IMPROVED • TESTED • FOUND • NEXT labels.
- **Check:** QA-ANI-01, QA-ANI-05, QA-ANI-09, QA-ANI-12, QA-VIS-04

### L01-0162 · S01–S16
- **Path:** `01 Cutscenes\Production Guides\Cinematic master prompt.md`
- **Gist:** The owner-requested flexible direction prompt: task card, shot contracts, continuity, bodies before effects, contact, causal effects, restrained light, safe integration and a rejection table.
- **Verdict:** APPLIED
- **Applies to:** the brief's structure (§3–§10); C1–C8
- **How:** It is the cut's direction contract: a task card (hero and costume, canyon at golden hour, 28.5 s inside its 25–32 s range, signature image the web fan), shot contracts with units and settle points (§6), bodies reviewed before effects (§9.10), one root owner, contact timed to the real event, and its 0.5–1.25° impulse shake as C1's starting values. Its §15 rejection table maps to QA: skating or hovering QA-ANI-05/07; floating props QA-WEB-01, QA-ANI-12; snaps QA-ANI-01–03, QA-CAM-01; frantic camera QA-CAM-02/03; camera in geometry QA-CAM-04; missed contact QA-ANI-10/11; broken rigid body QA-ANI-08; flat art and weak final pose QA-VIS-02; smoke or bloom QA-VFX-04; slow-motion desync QA-ANI-10 with §8.2; second playback or abort QA-LIF-03/04. Superseded: its mesh-built primary effects (2026-10-17 non-mesh rule) and its Blender rig/export route (Eclipse rule, then the runtime composer of brief §1.3).
- **Check:** QA-ANI-05, QA-ANI-10, QA-CAM-04, QA-LIF-04, QA-VIS-02

### L01-0163 · global
- **Path:** `14 Studio Production\Workflows\Compliance\rules_E_research.md`
- **Gist:** Audit rule set E-001…E-160 distilled from the research slice for cutscene animation, VFX, camera, timing, light and cleanup, with a top-ten list and hero flags.
- **Verdict:** CONSTRAINT
- **Applies to:** QA-ANI, QA-VFX, QA-CAM, QA-AUD, QA-LIF families; C1–C4, C8
- **How:** The categories map onto 323's gates: ANIM E-001–047 → QA-ANI-01–15 and the contact ledger (E-004 → QA-ANI-05, E-006/007 → QA-ANI-14/07, E-018 → QA-ANI-10), VFX E-048–098 → QA-VFX-01–04 and C4's readability table, CAMERA E-099–123 → QA-CAM-01–08 (E-120's two-line-subtitle capture extends QA-CAM-05), TIMING E-124–136 → §8 and QA-AUD, LIGHT E-137–146 → §4.5, CLEANUP E-147–160 → QA-LIF-02–06; its top ten are all already QA gates. E-065's mesh-for-volume is superseded by the 2026-10-17 non-mesh rule, E-025/E-037 do not apply (no AnimationTracks or exports) and the hero-flagged rules (E-030, E-131 and others) are NA-OTHER-HERO. Proposal for C2/C3 from E-040 (riders on moving platforms): both actors get small additive hip and shoulder balance keys at the 17.60 lurch, the 22.90 and 23.65 surges and the 24.95 settle, so the train visibly carries them.
- **Check:** QA-ANI-05, QA-VFX-02, QA-CAM-05, QA-LIF-04

### L01-0164 · S06, S10b, S14c
- **Path:** `01 Cutscenes\Production Guides\Gojo makeover - director prompt.md`
- **Gist:** Gojo's kit and ultimate brief (2026-10-20): anime-faithful direction, mangaka and animator techniques on R6, a mixed VFX sheet, engineering contract and acceptance.
- **Verdict:** REFERENCE
- **Applies to:** the hushes before 17.00 and 24.95; S10b FOV punch and limb smears; victim reactions; C1, C3, C5
- **How:** Transfers to 323: the "ma" pause made of held bodies and dropped sound (the hushes 0.12 s before 17.00 and at 24.83), smears done by the camera and thin Trails because R6 limbs cannot stretch (S10b's FOV punch, the limb smears), real victim reactions, and the server-owned single damage with HOLD310. Its manga panels, focus lines, title cards and impact-frame overlays are Gojo-only and excluded for Spider-Man by the 317 no-comic rule; its safety list asks for "skippable after the usual delay", which conflicts with brief §1.3 (open question 4).
- **Check:** QA-VFX-01, QA-AUD-03

### L01-0165 · S02, S04, S06, S09, S10a, S13–S16
- **Path:** `01 Cutscenes\Production Guides\Spider-Man cutscene prompt.md`
- **Gist:** The first 32-second Spider-Man brief (2026-10-11): a rooftop-and-court route, elastic performance, Figma and Blender production, web-state rules and a web-net finale.
- **Verdict:** APPLIED
- **Applies to:** Spider-Man's performance direction; W-* state machine; event table; C2, C4, C6
- **How:** Kept: its performance direction (the head locates the threat, the shoulders organise the response, head, torso and limbs offset in time, compress-extend-tuck-reopen elasticity) in S02, S06 and the dive, swing and vault; its three web states (a travelling tip, taut along the force and never wobbling while loaded, controlled slack on release) with splats at real anchors, as C4's web state machine; one shared event table read by every module (§8.1); one root owner; one gameplay payoff. Superseded: the rooftop-and-court route and 14-shot timeline with contact at 22.70 (replaced by the train cut and DamageAt 17.00), new Figma textures, Blender meshes, Toolbox assets and a mesh net (no-upload and non-mesh rules), and its allowance for a comic impact mark (owner 317).
- **Check:** QA-WEB-01, QA-WEB-03, QA-ANI-10, QA-CON-02

### L01-0166 · global, S02–S10b
- **Path:** `01 Cutscenes\Production Guides\Spider-Man makeover - director prompt.md`
- **Gist:** The 316 makeover brief with its 316 and 319 cut records: elastic webs, film and game bars, paid-for lessons, the 319 plan, checks and fixes.
- **Verdict:** APPLIED
- **Applies to:** `SpiderWebs316`; owner rules 6, 10, 12; QA-WEB-02/03; teardown defects; C2, C4, C7, C8
- **How:** Kept: its paid-for lessons (no runtime plugin-only property writes, no mid-line `--`, key lights ≈ 2 and bloom ≥ 1.25, no finger models, doubles keep the costume with no second head), `SpiderWebs316`'s fire/stick/tension/snap feel, anchors raycast-valid and ≥ 20 studs above the hand with a clear line, the hand on the anchor's side firing (its 130° arm-flip fix), the head leading the shoulders by 4 frames, and warm/cool lighting for screen direction. What failed and is replaced: the comic panels, squiggles, cards and stepped 2s (removed by the owner in 317); the 319 offline checks (0 geography failures, 61 joint steps over 30° accepted as snaps, max 62°) while the runtime conversion produced 81 steps over 30° and a 179° hip flip, and contacts measured to part centres (1.44 studs) instead of surfaces, so 323 measures the runtime output and surface distances; the 0.3 s slow motion after the damage contact (removed by §8.2); and its warning that an older appended `UltimateConfig101` override can win, which QA-CON-01 checks through `ForHero`.
- **Check:** QA-ANI-01, QA-ANI-10, QA-WEB-02, QA-CON-01

### L01-0167 · S10b, S13–S14c
- **Path:** `01 Cutscenes\Production Guides\Sukuna ultimate - director prompt.md`
- **Gist:** Sukuna's 18-second Malevolent Shrine brief: ma pauses, panel rhythm, Kanada-style effects, camera smears, ten shots, a mesh-allowed VFX sheet and acceptance.
- **Verdict:** REFERENCE
- **Applies to:** hushes and the stop's long build; shared safety contract; C3, C5, C7
- **How:** Transfers: true silences before the climaxes (the hush 0.12 s before 17.00 and the 24.83 hush before the stop), the biggest action getting the longest build (the stitch and strain 20.65–24.95 before the stop), victim reactions on every beat, and the shared safety list (HOLD310, server-owned single damage, restore on error, death or leaving, watchdog, ReducedFlashes/HitFlash, bot and player targets). Its panels, focus lines, title cards, impact frames and mesh shrine rest on Sukuna's own owner override and are excluded for Spider-Man (317 no-comic and non-mesh rules); its "skippable after the usual delay" joins open question 4.
- **Check:** QA-AUD-03, QA-LIF-03, QA-LIF-07

### L01-0168 · global
- **Path:** `14 Studio Production\Workflows\VFX and animation compliance checklist.md`
- **Gist:** The authoritative 190-rule cutscene pass/fail list (2026-10-17), merged from 612 vault rules across animation, timing, camera, VFX, light, cleanup and process.
- **Verdict:** CONSTRAINT
- **Applies to:** every QA family; C1–C8; Appendix A of this ledger
- **How:** Every rule id is mapped in Appendix A to the 323 QA test that enforces it, or marked SUPERSEDED or not applicable with the reason; most map directly (ANIM-05 = QA-ANI-05, ANIM-10 = QA-ANI-08, ANIM-12/13 = QA-ANI-09, TIMING-02 = QA-CON-02, CLEANUP-07/08 = §9.7), and several give the brief missing numbers (VFX-21: burst diameter under 60 % of frame height; CAMERA-10: hero about 40 % of frame height; CLEANUP-03: `Enabled = false` plus `Clear()` on hard stops). Its [AUTO] limits count 30-fps frames, so they are stricter per second than QA-ANI-01, QA-CAM-02 and QA-ANI-10, and TIMING-04, CAMERA-02 (roll), CAMERA-09 and CAMERA-23 collide with locked brief items (open questions 5–10); TIMING-01's 40 s is superseded for this cut by the owner's 2026-10-20 "at least 25 seconds" (brief §3.4).
- **Check:** QA-ANI-01, QA-ANI-10, QA-CAM-02, QA-VFX-02, QA-LIF-04

## Appendix A — `VFX and animation compliance checklist` mapped to 323 (supports L01-0168)

The ledger plan (§5, B01) asks for every checklist line to be mapped to a QA id or marked SUPERSEDED. All 190 ids are listed; consecutive ids share a row only when their mapping is identical. "n/a" means the rule's subject does not occur in this cut. The checklist counts frames at 30 fps; the brief counts at 60 fps (see open questions 1 and 6).

**Owner hard rules (14)**

| Id | 323 mapping | Note |
|---|---|---|
| O-01, O-02 | QA-VFX-01 and the proposed no-mesh probe (L01-0028) | Owner rule 3; train, track and city are sets |
| O-03 | QA-ANI-08 | |
| O-04 | QA-ANI-09 | Frame counts: open question 1 |
| O-05 | The six ledgers and each chapter's "Ledger adoptions" | |
| O-06 | n/a | Green Lantern only (NA-OTHER-HERO) |
| O-07 | QA-ANI-01, QA-ANI-05, QA-VIS-01 | |
| O-08 | QA-VIS-02 (receipts) | |
| O-09 | SUPERSEDED for this cut | Owner 2026-10-20 "at least 25 seconds"; 28.5 s argued in brief §3.4; QA-CON-01 |
| O-10 | §8.2 holds; QA-ANI-02 | S06 is the brief's one declared slow motion (open question 5) |
| O-11 | QA-CON-04 | Doubles are presentation only |
| O-12 | QA-AUD-02 | Owner rule 9 |
| O-13 | QA-VFX-02, QA-VFX-04 | |
| O-14 | QA-CON-04 | No locomotion or UI edits; the cut is original to Spider-Man |

**ANIM (43)**

| Id | 323 mapping | Note |
|---|---|---|
| ANIM-01 | QA-ANI-01, QA-ANI-02 | Its 30° per 30-fps frame is twice as strict per second as QA-ANI-01 (open question 6) |
| ANIM-02 | QA-ANI-01 | Proposal for C8: add its out-and-back jitter test (> 8° that returns next frame) |
| ANIM-03 | QA-ANI-01, QA-ANI-03 | No Euler rows in 323; spins as accumulated turns (L01-0066) |
| ANIM-04 | QA-ANI-04 | |
| ANIM-05 | QA-ANI-05 | Same thresholds; the platform frame is train space |
| ANIM-06 | QA-ANI-07 | Its 0.05 is stricter than the brief's 0.1 |
| ANIM-07 | QA-ANI-07 | Proposal for C8: add the hover test (a grounded leg corner within 0.06 studs) |
| ANIM-08 | QA-ANI-01, QA-CAM-01 | Bodies run on one τ timeline, so cuts cannot move them |
| ANIM-09 | QA-ANI-05, QA-VIS-01 | Declared pivots (L01-0020) |
| ANIM-10, ANIM-11 | QA-ANI-08, QA-ANI-05 | |
| ANIM-12, ANIM-13 | QA-ANI-09 | |
| ANIM-14 | QA-ANI-14, QA-VIS-01 | Hips lead shoulder, shoulder leads fist (§7.2) |
| ANIM-15 | QA-ANI-10 | Its −0.02…+0.10 is stricter than C-10…C-25 (open question 7) |
| ANIM-16 | QA-ANI-10 | Reactions start on the HitPack impact frame |
| ANIM-17 | QA-ANI-12, QA-ANI-13 | The tucked crouch's self-overlap is exempt (L01-0015) |
| ANIM-18 | QA-ANI-05 (C-16), QA-WEB-01 | |
| ANIM-19 | QA-ANI-03, QA-ANI-04 | Boundary rule incl. orientation (L01-0061) |
| ANIM-20 | QA-VIS-01 | Dive, swing, zip and flights chest-led |
| ANIM-21 | QA-ANI-01, §9.3 noise ≤ 2° | Proposal for C2: S14a's 9-Hz shoulder tremble is the tremor band this rule bans; use ≤ 3-Hz effort pulses tied to the snaps, or drop it |
| ANIM-22 | QA-VIS-02 | Final hold ≥ 1 s before cover is impossible with the 27.40 salute and the 28.00 cover (open question 11) |
| ANIM-23 | QA-ANI-01, QA-ANI-02 | No smoothing pass (L01-0059) |
| ANIM-24 | QA-ANI-08; C2 sign table | |
| ANIM-25 | §7.1, §7.3; C3 | |
| ANIM-26 | QA-VIS-01; C2 pose library | |
| ANIM-27 | QA-VIS-01 | Dressed-costume sheet (L01-0160) |
| ANIM-28 | QA-ANI-10 | Train space as the shared origin |
| ANIM-29 | QA-ANI-14 | Only for a prop-carrying target |
| ANIM-30 | QA-ANI-01 | The composer is the only writer |
| ANIM-31 | QA-VIS-01 | B7 changes intention per blow (L01-0160) |
| ANIM-32 | QA-ANI-14, QA-ANI-07 | |
| ANIM-33 | QA-VIS-01 | Three-point landings settle |
| ANIM-34 | QA-ANI-01 | Settle deadlines (L01-0068); accessories are welded, not simulated |
| ANIM-35 | QA-WEB-01 | Each web leaves the gesturing wrist |
| ANIM-36 | n/a | No mechanical parts or transformations |
| ANIM-37 | n/a | Two actors only |
| ANIM-38 | QA-ANI-10, QA-ANI-01 | L01-0053, L01-0057 |
| ANIM-39 | QA-CON-04 | Run2 is sampled, never edited |
| ANIM-40 | n/a | No AnimationTracks in 323 (L01-0001) |
| ANIM-41, ANIM-42 | n/a as written | No Blender bake or export; the witness spec of L01-0051 replaces ANIM-42's round trip |
| ANIM-43 | QA-VIS-02 | Costume kept (owner rule 10) |

**TIMING (20)**

| Id | 323 mapping | Note |
|---|---|---|
| TIMING-01 | SUPERSEDED for this cut | Owner 2026-10-20 "at least 25 seconds"; QA-CON-01 Duration 28.5 |
| TIMING-02 | QA-CON-02, QA-LIF-07 | |
| TIMING-03 | §8.2; QA-ANI-02 | The 3-frame hold at 60 fps is 1.5 frames at 30 fps; the τ catch-up after 17.00 is a ≤ 1.09× speed-up, never a slowing |
| TIMING-04 | QA-VIS-01 | S06 runs below normal speed 7.95–9.05 (1.10 s) with the camera at full speed (open question 5) |
| TIMING-05 | QA-VIS-01 | Jab and cross count as one group |
| TIMING-06 | QA-ANI-09; C2 phase tables | Jab and cross meet the window only at 60 fps (open question 1) |
| TIMING-07 | QA-VIS-01 | Declared holds: swan 3.30–3.60, stop settle, S16 |
| TIMING-08 | QA-AUD-02 | Lines never overlap (L01-0074) |
| TIMING-09 | QA-VIS-01 | |
| TIMING-10 | QA-AUD-03 | Hush 0.12 s before 17.00; hush 24.83 |
| TIMING-11 | QA-CON-02 | One event table (§8.1) |
| TIMING-12 | QA-VFX-03 | Crossing cues (L01-0137) |
| TIMING-13 | QA-CON-01 | `Timing = nil`; one τ map |
| TIMING-14 | §8.2 | Presentation clocks only |
| TIMING-15 | QA-VFX-02 | The 2-frame flash at 60 fps (0.033 s) is shorter than its 2–3 frames at 30 fps (open question 1) |
| TIMING-16 | QA-ANI-10 | Proposal for C8: one-shot timing log (L01-0071) |
| TIMING-17 | QA-VIS-01 | Premise "can he stop the train?" (§3.2) |
| TIMING-18 | QA-VIS-01 | Pin 20.12 pays off at 25.60; the track end of S11b pays off in S14c |
| TIMING-19 | n/a | No charge beat |
| TIMING-20 | QA-LIF-03 | |

**CAMERA (28)**

| Id | 323 mapping | Note |
|---|---|---|
| CAMERA-01 | QA-CAM-04 | |
| CAMERA-02 | QA-CAM-02, QA-CAM-07 | Per 30-fps frame; S03's roll-back exceeds its roll rate (open questions 6, 8) |
| CAMERA-03 | QA-CAM-01, QA-CAM-03 | |
| CAMERA-04 | QA-CAM-06 | |
| CAMERA-05 | QA-CAM-01, QA-VIS-01 | |
| CAMERA-06 | QA-CAM-02; C1 lens table | S01's 12° long lens is deliberate |
| CAMERA-07 | QA-CAM-08 | S14a's handheld drift is the brief's declared exception; no shake in S01 or S16 |
| CAMERA-08 | QA-CAM-02 | S06 orbit keyed by angle (`orbit` rig) |
| CAMERA-09 | QA-CAM-01, QA-CAM-05 | noseSlam 17.50 is 3 frames before the 17.55 cut (open question 9) |
| CAMERA-10 | QA-CAM-05 | Proposal for C1 (L01-0152) |
| CAMERA-11 | QA-CAM-02 | |
| CAMERA-12 | Brief §6 shot contracts | |
| CAMERA-13 | §4.1 spaces | |
| CAMERA-14 | QA-LIF-05 | One writer after the camera priority (L01-0079) |
| CAMERA-15 | QA-CAM-08 | |
| CAMERA-16 | QA-VIS-01 | S11b and S12a bridge scales; S16 is the widest |
| CAMERA-17 | QA-VIS-01 | Canyon parallax (L01-0158) |
| CAMERA-18 | QA-VIS-01 | S05 establishes before S06–S07 |
| CAMERA-19 | QA-VIS-02 | |
| CAMERA-20 | QA-CAM-05 | Aims (L01-0084); S06 DOF |
| CAMERA-21 | QA-CAM-05 | Add two-line subtitles and narrow mobile (L01-0076) |
| CAMERA-22 | QA-VIS-02 | The web fan is the ending image |
| CAMERA-23 | QA-LIF-02 | The brief returns through a fade to black (open question 10) |
| CAMERA-24 | QA-VIS-01 | Proposal for C8: a fixed diagnostic camera in the harness |
| CAMERA-25 | QA-VIS-01 | Smear planes (L01-0021) |
| CAMERA-26 | QA-LIF-01 | Participant-only director |
| CAMERA-27 | QA-VIS-02 | Golden-hour default sky is intended; no voids (L01-0133) |
| CAMERA-28 | QA-CAM-01 | Cuts between phases (L01-0088) |

**VFX (44)**

| Id | 323 mapping | Note |
|---|---|---|
| VFX-01 | QA-VFX-01 and the no-mesh probe | |
| VFX-02, VFX-03 | C4 layer tables | |
| VFX-04, VFX-05 | QA-VIS-02 | L01-0031 |
| VFX-06 | QA-WEB-01 | Origins at wrists, soles and contacts |
| VFX-07 | QA-VFX-02 | Near misses have their own presentation (L01-0021) |
| VFX-08 | QA-VFX-04 | Stacks at C-12, C-13, C-14, C-25 |
| VFX-09 | QA-VFX-03, QA-LIF-04 | `Emit(n)` (L01-0127) |
| VFX-10 | QA-VIS-02 | Train-space vs world emission (L01-0128) |
| VFX-11 | QA-LIF-01 | |
| VFX-12 | QA-WEB-01, QA-WEB-02, QA-WEB-03 | Through `SpiderWebs316` |
| VFX-13 | n/a | No lightning |
| VFX-14 | QA-VIS-04 | Trails need Play review (L01-0003) |
| VFX-15 | QA-VIS-02 | Existing flipbooks only |
| VFX-16 | QA-VFX-01 | Existing texture ids only, no uploads (brief §1.3) |
| VFX-17 | QA-VIS-02 | Sense ripple and shock rings |
| VFX-18 | QA-VIS-02 | The web tip leads |
| VFX-19 | QA-LIF-04 | Seeded noise (`seed`, §9.3) |
| VFX-20 | QA-VIS-02 | |
| VFX-21 | QA-VFX-04 | The number for L01-0040: burst diameter < 60 % of frame height |
| VFX-22 | QA-VIS-02 | L01-0129 |
| VFX-23 | QA-VIS-02 | |
| VFX-24 | QA-VFX-02 | Off-white webs; dust takes the roof's grey |
| VFX-25 | QA-VIS-02 | |
| VFX-26 | QA-VIS-02 | Landing dust raycast to the roof |
| VFX-27 | n/a | No gameplay footprint |
| VFX-28 | QA-VIS-02 | |
| VFX-29 | QA-VFX-04 | |
| VFX-30, VFX-31 | n/a | No afterimages, no aura |
| VFX-32, VFX-33, VFX-34 | n/a | No constructs, shields, portals or energy cores |
| VFX-35 | QA-VIS-02 | Sparks and dust only |
| VFX-36 | n/a | No vortex, void, muzzle, magnetic or strike-through effect |
| VFX-37 | QA-LIF-02 | |
| VFX-38 | QA-VIS-01 | |
| VFX-39 | QA-VIS-02 | |
| VFX-40 | QA-VIS-01 | Build order §9.10 |
| VFX-41 | QA-VFX-02 | |
| VFX-42 | QA-VIS-02 | Costume accents |
| VFX-43 | QA-LIF-01 | |
| VFX-44 | QA-VIS-02 | Owner-liked shape order in a warm palette (L01-0157) |

**LIGHT (10)**

| Id | 323 mapping | Note |
|---|---|---|
| LIGHT-01 | QA-VFX-02, QA-VFX-04 | Bloom threshold 1.25 is stricter |
| LIGHT-02 | QA-VIS-02 | |
| LIGHT-03 | QA-VIS-02 | The cool rim is a narrow PointLight, no Highlight |
| LIGHT-04 | §4.5; QA-VIS-02 | |
| LIGHT-05 | QA-VFX-04 | The brief caps brightness at 2 |
| LIGHT-06 | QA-LIF-02 | L01-0086 |
| LIGHT-07 | QA-VIS-02 | Golden hour going to sunset |
| LIGHT-08 | QA-VFX-02 | ReducedFlashes vignette |
| LIGHT-09 | QA-LIF-02 | Client-side, participants only |
| LIGHT-10 | QA-VIS-02 | |

**CLEANUP (19)**

| Id | 323 mapping | Note |
|---|---|---|
| CLEANUP-01 | QA-LIF-02, QA-VFX-04 | |
| CLEANUP-02 | QA-LIF-03 | |
| CLEANUP-03 | QA-LIF-02 | Proposal for C7: `Enabled = false` plus `Clear()` in the hard-stop path |
| CLEANUP-04 | QA-VIS-04 | Clear limb Trails when the doubles are first placed at O |
| CLEANUP-05 | QA-LIF-03 | |
| CLEANUP-06 | QA-LIF-04 | |
| CLEANUP-07, CLEANUP-08 | QA-LIF-02, QA-LIF-05 | §9.7 |
| CLEANUP-09 | QA-LIF-03 | Interrupt matrix (L01-0026, L01-0081) |
| CLEANUP-10 | QA-LIF-04 | Proposal for C8: ten runs, not two |
| CLEANUP-11 | QA-LIF-02 | |
| CLEANUP-12 | QA-WEB-05 | |
| CLEANUP-13 | QA-LIF-06 | The brief holds black ≤ 1.00 s under the lease instead of confirming residency first |
| CLEANUP-14 | QA-VFX-04 | Low tier |
| CLEANUP-15 | §9.9 | |
| CLEANUP-16 | n/a | No markers or tracks |
| CLEANUP-17 | QA-LIF-02 | Carriers with CanCollide, CanQuery, CanTouch false |
| CLEANUP-18 | QA-LIF-07 | Late start (L01-0113) |
| CLEANUP-19 | QA-CON-04 | The set at O; real bodies held server-side |

**PROCESS (12)**

| Id | 323 mapping | Note |
|---|---|---|
| PROCESS-01, PROCESS-02 | QA-VIS-02 | Receipts and evidence levels (L01-0032) |
| PROCESS-03 | Build order §9.10 | |
| PROCESS-04 | C8 triage (L01-0136) | |
| PROCESS-05 | QA-VIS-01…QA-VIS-04 | |
| PROCESS-06, PROCESS-07 | Brief §12 | |
| PROCESS-08 | Brief §3 | |
| PROCESS-09 | Brief §1.2 rules 1 and 12 | Blender core pinning n/a |
| PROCESS-10 | QA-VIS-02 | |
| PROCESS-11 | C4 manifests | Blender parts n/a |
| PROCESS-12 | C6 | |

**Hero-specific and superseded sections.** The Flash v254, Superman v256, Bane v260, Green Lantern and queue rows are n/a (NA-OTHER-HERO); the first data probe is a record. The checklist's own superseded table stays superseded; its line "Spider-Man 32 s → TIMING-01 about 40 s" is itself overtaken for 323 by the 2026-10-20 owner line, and its "held impact pose 1–2 frames" agrees with §8.2 once frames are read at 30 fps.

## Open questions for the lead

Each item is a note that argues against a locked brief item or a §10 threshold, with this ledger's default answer.

1. **Which frame rate do the owner's frame counts use?** The R6 standard's 3–6 strike frames and 2-frame hold, the "snappy 4–8 frames" line and the 2-frame flash state no fps. The brief reads them at 60 fps (2-frame hold = 0.033 s), and the quality-bar note (L01-0152) reads "2 or 3 frames" as 0.03–0.05 s; but the 316 prompt and the compliance checklist count at 30 fps, and the teardown measured per 1/30 s. *Default:* keep the locked 60-fps holds (they fit "≤ 2 frames at 30 fps"); C2 and C8 state every duration in seconds and check strikes against both readings (the jab's 0.10 s from clip start to contact is 6 frames at 60 fps but only 3 at 30).
2. **Eclipse rule.** `99 Vault Administration/Rules/INDEX.md` names Eclipse Animator the owner-selected primary animation tool (2026-10-17); 323 composes in Luau. *Default:* keep the runtime composer (Eclipse has no verified scripting route, MVP 314; the lead's no-upload constraint) and record the justification in the build log.
3. **The target's air time 11.25–13.25** (L01-0138). Launch 18 studs/s up with the apex 4.5 studs up at 11.75 implies g = 36, and that arc lands by about 12.25, so no single parabola reaches the hammer at 12.95 (§7.2 calls these arcs ballistic). *Default:* C3 declares a ballistic rise to 11.75, a keyed apex hang 11.75–12.80 (descending ≤ 1 stud during the turn-over and hammer raise), and a fast drop 12.80–12.95 into C-14; QA-ANI-14 applies to the ballistic parts.
4. **Skip.** The Sukuna 314 and Gojo 315 prompts list "skippable after the usual delay" as standard ultimate safety; brief §1.3 says the system has no skip. *Default:* no skip, unless C7 finds a shared skip path in `UltimateClient101` or the 314/315 directors, in which case 323 matches it.
5. **S06 slow motion vs TIMING-04.** The world runs below normal speed from 7.95 to 9.05 (1.10 s, ramps included) and the camera runs at full speed by design (M4); the checklist allows 1 s and one time transform. *Default:* declare S06 the cut's single slow-motion exception in the build log (authored per track, full-slow interval 0.90 s).
6. **Per-frame thresholds at 60 Hz.** QA-ANI-01 (30°/frame at 60 Hz) and QA-CAM-02 (6°/frame) are 2× and 3× looser per second than ANIM-01 and CAMERA-02 at 30 fps, and C8's self-test cannot reproduce the teardown's 81/29/16 unless it uses the teardown's 1/30-s method. *Default:* C8 also reports per-second values against the checklist limits (joints 900°/s outside declared snaps, aim 120°/s outside declared moves) and runs its 319 self-test at 30 Hz; the lead decides whether the stricter values gate.
7. **Contact tolerance.** ANIM-15 wants the striking end between 0.02 inside and 0.10 outside the surface; C-10…C-13 allow 0.25, C-14 0.3 and C-25 0.2. *Default:* C8 tightens strike contacts to ANIM-15 where the `strike` constraint can reach it and reports the rest.
8. **S03 roll-back rate.** 180° in 0.35 s with smootherstep peaks near 16° per 60-Hz frame, far above CAMERA-02's 5° per 30-fps frame; `rollBack` is F±0.05. *Default:* declare it a named exception (the M3 signature move).
9. **noseSlam vs the S11a cut.** The 17.50 slam (L) is 3 frames before the 17.55 cut (L) while S10b is still panning; CAMERA-09 wants no cut within 3 frames (0.1 s) of a contact. *Default:* keep both; S10b's pan settles on the slam by 17.45 and S11a opens on the 17.50–17.65 skid as a match on action.
10. **Return through black.** CAMERA-23 asks the return to show the final image with no black screen; the brief fades to black (returnCover 28.00, L). *Default:* keep the locked fade (the remote set cannot hand back continuously) and log a declared exception.
11. **Final hold.** ANIM-22 wants the final pose held ≥ 1 s before cover; with the salute at 27.40 (F±0.1) and the cover at 28.00 (L) the salute and settle together get at most about 0.6 s. *Default:* make the salute the final held pose, starting at 27.30, held through the fade.

## Verdict totals

| Verdict | Entries |
|---|---|
| APPLIED | 52 |
| CONSTRAINT | 52 |
| REFERENCE | 21 |
| SUPERSEDED | 0 (superseded parts are recorded inside entries and in Appendix A) |
| NOT-APPLICABLE | 43 (NA-RECORD 22, NA-GAMEPLAY 15, NA-UI 4, NA-OTHER-HERO 2) |
| **Total** | **168 = the 168 paths of `batch_01.txt`, in order** |
