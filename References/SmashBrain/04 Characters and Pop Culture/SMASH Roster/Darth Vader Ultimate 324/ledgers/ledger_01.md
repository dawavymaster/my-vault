---
title: "Darth Vader Ultimate 324 — Ledger 01 (core knowledge and project records)"
tags: [darth-vader, ultimate, cutscene, phase-b, ledger, update-324]
date: 2026-10-24
status: phase-b-ledger
implementation: false
---

# Ledger 01 — Core knowledge and project records (batch B01)

Related: [00 Master brief](../00%20Master%20brief.md) · [01 Chapter plan](../01%20Chapter%20plan.md) · [02 Note ledger plan](../02%20Note%20ledger%20plan.md) · [batch list](../ledger_batches/batch_01.txt) · precedents [Battle Beast 324 ledger 01](../../Battle%20Beast%20Ultimate%20324/ledgers/ledger_01.md), [Spider-Man 323 ledger 01](../../Spider-Man%20Ultimate%20323/ledgers/ledger_01.md)

One entry per path in `ledger_batches/batch_01.txt` (168 paths, all present on disk), in batch order, grouped by folder. Fields, verdicts and reason codes follow the ledger plan §2. Ids are the master brief's (S00–S12, B0–B7, K-01…K-12, D1–D5, T1–T5, C1–C2, FX-*, the aura layers of §3.5, QA ids of §10). Where a chapter (C1–C8, written in parallel and already on disk) has solved a point, the entry says so and cites the section; a change no chapter has made is written `Proposal for Cn`.

**Method.** Read first: `99 Vault Administration/Rules/INDEX.md`, `99 Vault Administration/Rules/Owner preferences.md`, the master brief, the chapter plan and the ledger plan. Gists were reused from the Battle Beast 324 ledger where accurate (that batch is byte-identical to this one); every verdict, "Applies to", "How" and "Check" was written fresh for this cut. Every note given APPLIED or CONSTRAINT was opened and its body read (the long notes `02 R6 Animation/SMASH Production/Animations 323.md`, `02 R6 Animation/Production Guides/Animation deep dive.md` and `14 Studio Production/Workflows/Compliance/rules_E_research.md` by their relevant sections, found by heading and keyword search; the compliance checklist in full, rule by rule). Hubs and session logs were opened and skimmed. No Studio, no web. **Media viewed:** three images only, `04 Characters and Pop Culture/References/dc-cinematic-20261014/27_Batman_Red_Sky_Silhouette.png`, `.../29_Batman_Cape_Silhouette.png` and `91 Shared References/Reference Collections/owner-screenshots/r6-crouch-tucked-leg-20261017.png` (viewed as stills); no video and no audio were reviewed, and no other entry implies viewing.

**Counts:** 168 entries (batch file: 168 lines) · APPLIED 85 · CONSTRAINT 21 · REFERENCE 12 · SUPERSEDED 0 · NOT-APPLICABLE 50. No note as a whole is superseded; superseded parts of notes are named inside their entries (L01-0003, -0028, -0152, -0168). Appendix A maps all 190 compliance-checklist ids; proposals and the open questions are at the end.

## Game

### L01-0001 · S02, S11, B7, K-05, K-06, K-09
- **Path:** `02 R6 Animation\SMASH Production\Animations 323.md`
- **Gist:** Purchased hit, tactical, movement and fist packs are baked into data modules and played through the game's own pose pipeline; Vader is excluded from most pack layers and keeps his own locomotion.
- **Verdict:** APPLIED
- **Applies to:** C2 §2 clip inventory, C3 (K-05 reaction, K-06 landing, K-09 charge); VaderChoreography324 clip loader; VaderFX324; QA-CON-05
- **How:** Four facts drive this cut. (1) Vader is excluded from the pack's fall/land, jump, hurt-idle and stop layers and "keeps his own locomotion", so his walk is keyed from his identity (C2 §2), never the pack run. (2) `HitPack323` Heavy1/Heavy2/Downed/GetUp and `MovePack323` Jump/Land are the read-only sources for the opponent's K-05 reaction, collapse and the leap/landing (brief §9.4). (3) The pack's contact rule (farthest reach, not fastest frame) is how K-05 is measured: the blade's mid segment at its farthest point toward the chest witness. (4) `SaberTrailPolicy133` is the source of the no-trail rule; Maul's arcs exist only behind an off-by-default switch.
- **Check:** QA-CON-05 (Anim323, LocoPack322, CombatTiming324 bytes unchanged), QA-VFX-01, QA-ANI-10

### L01-0002 · global, K-05
- **Path:** `07 Game Design and Combat\SMASH Systems\Camera and controls.md`
- **Gist:** The over-the-shoulder gameplay camera (pitch −8°, zoom 6.5–11.5) adds shake on FX HeavyImpact; HitFeedback198 draws crosshair strokes on server damage confirmations and is suppressed during cinematics.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderDirector324 lease and restore (brief §9.7), DamageAt 19.30; C7 §5, C8
- **How:** The director must hand back exactly what `CityShoulderCamera` expects (CameraType, CameraSubject, CFrame, FOV, MouseBehavior) under black at 24.60, so the fade-up at 25.00 lands on a usable shoulder view. The one server damage at 19.30 can fire a Damage confirmation and a `HeavyImpact` shake on the real camera; the note confirms the crosshair marker is suppressed in cinematics but says nothing of the shake path, so C7 must confirm the shoulder camera's shake stands down while `Cinematic101Active` is set, or S11's stroke gets a foreign shake on top of C1's.
- **Check:** QA-LIF-02, QA-LIF-05, QA-CAM-08

### L01-0003 · S03, S12; FX-STROKE, FX-IGNITE; QA-VIS
- **Path:** `01 Cutscenes\SMASH Production\MVP cutscene.md`
- **Gist:** The 314 MVP scene rebuilt every mesh effect as particles, beams and flipbooks, pinned landing soles with IK, logged two Beam engine quirks and labelled its stills as stepped-harness evidence.
- **Verdict:** APPLIED
- **Applies to:** FX-BLADE (C4 §2), FX-IGNITE, FX-DEACTIVATE, FX-BOLT; VaderFX324; QA-VIS evidence labels; C4, C8
- **How:** Two measured engine facts bind the blade: a Beam texture runs down the image's vertical axis with the top at Attachment0 (so the hilt end is Attachment0 and C4's strip must be authored for that axis), and a Beam at Brightness 0 still draws, so the 0.15 s retraction at 22.80 must end with `Enabled = false` or Transparency 1, never Brightness 0. Its "dark set, low-angle hold with a warm key and coloured rim" receipt supports S03 and S12. Its hit-stop that keeps camera and VFX running is superseded here by brief §8.2 (bodies and particle TimeScale stop on τ). Its stills froze particles: C8 must label QA-VIS stills the same way.
- **Check:** QA-VFX-01, QA-VFX-05, QA-VIS

### L01-0004 · global, K-05
- **Path:** `01 Cutscenes\SMASH Production\Ultimates and cutscenes system.md`
- **Gist:** The server owns charge, targeting and one damage application at DamageAt; each hero has a client director in the V132 table; scenes abort when the arena changes.
- **Verdict:** CONSTRAINT
- **Applies to:** K-05 (19.30); UltimateConfig101 `-- 324y` block, UltimateClient101 `V132N.DarthVader`, VaderDirector324, VaderUltPreview324; C7 §8, C8
- **How:** The cut keeps the contract: one server damage at `DamageAt = ImpactAt = 19.30` to enemies not already in a cinematic (`CinematicUntil`), `Timing = nil` replacing the old 18 s authored map (the note's "AuthoredDuration 18" is historical; 324 sets `AuthoredDuration = Duration = 25.0`), and a full restore whenever the server aborts with "Arena changed", which QA-LIF-03 exercises at 2.0, 4.31, 13.2, 14.07, 19.31 and 23.0. `QAUlt188`'s headless Edit run is the ancestor of `VaderUltPreview324`.
- **Check:** QA-CON-01, QA-CON-03, QA-CON-04, QA-LIF-03

## Heroes

### L01-0005 · —
- **Path:** `04 Characters and Pop Culture\SMASH Roster\Anime.md`
- **Gist:** Index of the 28 anime heroes with franchise, role text and whether each has a cinematic ultimate.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — a roster list; any of them can be the target, which brief §3.3 and C3's scale rules cover generically.
- **Check:** —

### L01-0006 · S08, S09, K-01
- **Path:** `04 Characters and Pop Culture\SMASH Roster\Poseidon.md`
- **Gist:** Poseidon's record: a mythology hero with trident, tidal and maelstrom moves, standard speed and no cinematic ultimate.
- **Verdict:** REFERENCE
- **Applies to:** C3 §1 (weapon-holding targets), K-01, QA-ANI-12; C8 Play checklist session A
- **How:** A representative non-flier target with a long held prop. At K-01 the opponent's costume weapon is kept (brief §3.3), so a trident held in the cocked striking hand at KC must stay ≥ 1.0 from the blade segment and must not cross the palm in the clash frame (QA-CAM-10). It is the worst case the brief's "fist ≥ 1.0 from the blade" tolerance does not name. Proposal for C8: add a long-prop target (Poseidon) beside the cape and large-scale targets in Play session A, and run QA-ANI-12's blade-vs-body probe with the prop's bounds included.
- **Check:** QA-ANI-12, QA-CAM-10

## History

### L01-0007 · —
- **Path:** `99 Vault Administration\History\2026-10-16 - Cinematic and AI VFX Atlas first session.md`
- **Gist:** Log of the atlas campaign's first session: 40 cutscene studies, 40 VFX/AI studies, 11 saved videos sampled at 185 timestamps, an offline validator experiment.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — a session log; its studies are ledgered in B02/B03 and its evidence-scope wording is brief rule 9.
- **Check:** —

### L01-0008 · —
- **Path:** `99 Vault Administration\History\2026-10-16 - Cinematic atlas motion and AI authoring experiments.md`
- **Gist:** Log of 39 more atlas studies, dense sampled frames, an isolated Blender experiment and a corrected hand-release comparison.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — session record; the hand-release lesson itself is applied at L01-0061 (the troopers' blasters).
- **Check:** —

### L01-0009 · —
- **Path:** `99 Vault Administration\History\2026-10-16 - Cinematic intent and VFX appearance research.md`
- **Gist:** Log of 23 studies on cinematic intent and VFX appearance with new source evidence and acting and width experiments.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — a session pointer with counts only; the studies are in B02.
- **Check:** —

### L01-0010 · —
- **Path:** `99 Vault Administration\History\2026-10-16 - Contact continuity and directional VFX experiments.md`
- **Gist:** Log of 24 notes, a three-shot Blender camera diagnostic and a directional RGBA timing comparison.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — session record; the directional-VFX content is ledgered where the studies appear (B02/B03).
- **Check:** —

### L01-0011 · —
- **Path:** `99 Vault Administration\History\2026-10-16 - Doubled non-mesh VFX research.md`
- **Gist:** Log of the doubled non-mesh pass: six recipes, seven engine studies, five sampled visual studies, one protocol and an offline experiment.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — a log; the recipes it names are in B03 and feed C4 there.
- **Check:** —

### L01-0012 · —
- **Path:** `99 Vault Administration\History\2026-10-16 - Non-mesh VFX production research.md`
- **Gist:** Log of the first non-mesh pass: six recipes, seven engine studies, five visual studies and a timing and ownership experiment.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — session record; the production atlas it indexes is ledgered in B03.
- **Check:** —

### L01-0013 · —
- **Path:** `99 Vault Administration\History\2026-10-16 - Performance and motion sampling research.md`
- **Gist:** Log of 22 notes including a failed dense Euler bake, its continuity-aware fix and a random-sampling blind spot.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — a log; the random-order sampling lesson behind QA-FPS-03 is ledgered with its study in B02.
- **Check:** —

### L01-0014 · —
- **Path:** `99 Vault Administration\History\2026-10-16 - Support contact and phase timing research.md`
- **Gist:** Log of 21 notes exposing reach, surface-contact, foot-placement, subframe-bake and flipbook-clock limits; new Disorder sources.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — a log; the flipbook-clock and Disorder studies it adds are ledgered in B02 (S06–S09).
- **Check:** —

### L01-0015 · global; K-10, K-12; S11
- **Path:** `99 Vault Administration\History\2026-10-17 - Encyclopedia and motion research expansion.md`
- **Gist:** Record of the encyclopedia and motion-atlas expansion; it states that the newer non-mesh-only VFX rule and the R6 tucked-crouch standard outrank older generic advice.
- **Verdict:** CONSTRAINT
- **Applies to:** brief §11.2 precedence; FX-* (all), TG_KNEEL_RISE (K-10), V_STROKE_END, TR_AIM_KNEEL; C2, C3, C4
- **How:** It is the dated precedence statement the brief's §11.2 relies on: any older note in this batch that suggests mesh shockwaves, Highlight rims or generic carrier choice yields to non-mesh 3D effects, and any crouch (T1/T2's kneel, the opponent's kneel-rise 16.20–16.90, Vader's bent-knee `V_STROKE_END`) uses the tucked-leg build. It also states that "preserving rigid R6 does not forbid the owner's intentional torso-leg overlap", so the kneel's leg-into-torso overlap is not a QA-ANI-12 failure.
- **Check:** QA-ANI-08, QA-ANI-09, QA-VFX-01

## 14 Studio Production\Agents

### L01-0016 · B3, B6, B7; K-01…K-12
- **Path:** `14 Studio Production\Agents\Animation and Rigging Specialist.md`
- **Gist:** Animator profile: contact ledger first, compare constrained, baked and runtime motion with a witness, keep deliberate snap, record tool versions and review at normal speed.
- **Verdict:** APPLIED
- **Applies to:** C2, C3 deliverables; VaderChoreography324; QA-ANI
- **How:** C2 and C3 return exactly this handoff: a contact ledger for all seven actors (K-01…K-12, D1–D5 blade witnesses), the rig contract for a +z-facing actor (brief §9.5), reference timestamps with review mode, and a witness validation plan. Its competency case (a fluid walk requested while approved locomotion stands) is this cut's walk: Vader's keyed walk is new cutscene data, his game walk and LocoPack322 stay untouched. "Retain deliberate sharp spacing" protects the 7-frame stroke and the 2–4-frame deflections.
- **Check:** QA-ANI-05, QA-ANI-10, QA-CON-05

### L01-0017 · S01–S12
- **Path:** `14 Studio Production\Agents\Cinematography Specialist.md`
- **Gist:** Camera profile: a shot-purpose ledger before keys, lens and aspect conversion, swept clearance, an explicit camera-ownership and fallback contract, time-based sampling.
- **Verdict:** APPLIED
- **Applies to:** C1 (every shot), VaderDirector324 lease/fallback; QA-CAM
- **How:** Its competency challenge is this cut's risk list almost word for word: a finisher that crosses the axis (the −x lateral law, QA-CAM-06), a camera that clips through a cape (the S08 orbit 3–6 studs from Vader's cape and the S03 mask close-up), and a target that disappears (fallback, brief §9.7). C1 must hand over the shot ledger, the four-aspect check of the clash frame and the ignition frame, and the swept clearance against ribs every 4 studs.
- **Check:** QA-CAM-04, QA-CAM-05, QA-CAM-06, QA-LIF-03

### L01-0018 · K-01, K-05, B4
- **Path:** `14 Studio Production\Agents\Combat Design Specialist.md`
- **Gist:** Combat profile: build an attack timeline (input, contact, server acceptance, damage), separate predicted cues from confirmed outcomes, audit hidden non-G control denial.
- **Verdict:** CONSTRAINT
- **Applies to:** K-01 (deals nothing), B4 pin/push (presentation), DamageAt 19.30; VaderDirector324; brief §1.2 rule 12
- **How:** Vader's ultimate is his G-slot cinematic, so it may own the victim's presentation, but the Force pin, push and catch are performed on doubles and troopers only and must never touch a real character's root, anchoring or input (the "anchoring is control denial" case). The attack timeline for the cut has one accepted outcome: server damage at 19.30. Nothing at 14.05 (K-01) or at the deflections may emit a Damage event, sound like a confirmed hit, or show a damage number.
- **Check:** QA-CON-01, QA-CON-04, QA-CON-05

### L01-0019 · global
- **Path:** `14 Studio Production\Agents\Luau Architecture Specialist.md`
- **Gist:** Luau profile: explicit ownership and lifecycle, actor-generation checks before every mutation after a yield, idempotent release, focused fixes over rewrites.
- **Verdict:** APPLIED
- **Applies to:** VaderDirector324 (`new`, preload, readiness, restore), VaderStage324 build; C7 §5
- **How:** `VaderDirector324.new` yields (asset fetch from `OnDemand310`, `ContentProvider:PreloadAsync`, the ~600-part hall build); after each yield it must re-check its lease token (`CameraLease324`) and the target double's existence before writing the camera, lighting or actors. Restore at 24.60 (and on every interrupt) must be idempotent and must not undo a newer cinematic's state. "Focused fixes over rewrites" is the brief's copy-with-smallest-diff rule for the 323 modules.
- **Check:** QA-LIF-03, QA-LIF-05

## 14 Studio Production\Knowledge\Comparisons

### L01-0020 · B3, B6; K-07
- **Path:** `14 Studio Production\Knowledge\Comparisons\Foot contact versus whole body coordination.md`
- **Gist:** A sliding-looking step can be a support defect or a coordination defect; mark which part of the foot holds and when, then judge pelvis, chest and arms around it.
- **Verdict:** APPLIED
- **Applies to:** Vader's two walks (steps 6.70–9.70, 15.30–18.30), K-07; C2 §5
- **How:** Vader's menace lives in coordination, not only in planted soles: K-07 holds each sole ≥ 3 frames with ≤ 0.05 studs/frame, and around it the torso stays upright with ±1.5° yaw, the helmet a stable focal shape, the right arm carrying the blade low. A walk that plants perfectly but bobs or swings the arms freely reads as a soldier, not Vader. Diagnose any slide by layer: the walk keys, the deflection layer over the walk (mask Right), or the root travel.
- **Check:** QA-ANI-05, QA-ANI-07, QA-VIS

### L01-0021 · D1–D5, K-05; S04, S05, S11
- **Path:** `14 Studio Production\Knowledge\Comparisons\Slash silhouette versus confirmed impact.md`
- **Gist:** The path shape of a swing and the hit accent are different messages; keep the bright contact cue for the confirmed hit and judge swings edge-on as well as face-on.
- **Verdict:** APPLIED
- **Applies to:** FX-DEFLECT, FX-STROKE (K-05); S11 camera; C1, C4
- **How:** With saber trails banned, the swing path reads only from the blade itself and the light it throws, so the contact cue must be reserved: the warm-red flash and orange sparks belong to K-05 alone, while each deflection gets a small red blade flare plus the outgoing bolt, never the stroke's stack. S11's lens on the −x side sees the overhead stroke's vertical plane face-on, which is right; any alternate lens must stay more than 20° off the stroke plane (checklist CAMERA-25).
- **Check:** QA-VFX-02, QA-VFX-07, QA-CAM-10

### L01-0022 · B2, B7; K-05
- **Path:** `14 Studio Production\Knowledge\Comparisons\Small prop contact and large mechanical action.md`
- **Gist:** Small grips and big set pieces need the same clarity: who controls the object, when the hand takes and releases it, and what happens next.
- **Verdict:** APPLIED
- **Applies to:** the hilt (right hand from 4.30; left hand joins 18.45; releases after 19.80), the troopers' blasters; C2 §4, C3 §3
- **How:** The hilt's ownership must be visible in the two moments it changes: the ignition (right thumb at the emitter switch, the blade grows from the hilt's emitter end at 4.30) and the two-handed wind-up (the left hand meets the hilt at 18.45 before the blade rises). In S11's medium-wide both hands must read on the hilt through the stroke. The ignition needs no "who controls it" ambiguity: the hilt exists before 4.30 in his hand, lit by strobe edges.
- **Check:** QA-ANI-12, QA-CAM-11, QA-VIS

## 14 Studio Production\Knowledge\Concepts

### L01-0023 · S03, B4, B5, B7
- **Path:** `14 Studio Production\Knowledge\Concepts\Anticipation within responsive combat.md`
- **Gist:** Anticipation should start promptly and inform direction (shoulder turn, stance compression) rather than lengthen windups; body initiates, extremities follow with overlap.
- **Verdict:** APPLIED
- **Applies to:** headTurn 5.60, pinRaise 10.30, pushWind 11.55, the catch palm 13.70, windUp 18.45; C2 phase tables
- **How:** Vader's anticipations are small and informative: the head turns first (5.60) and the hand then rises (10.30) before T3 lifts at 10.55; the push loads with a 0.25 s wind (11.55) and a weight shift, not a torso coil past 25°. The one long anticipation is the stroke's two-handed wind-up (18.45–19.18), justified because it is the climax and is read in a held, still frame. Body leads, the blade follows with 1–2 frames of overlap. Troopers react ≥ 2 frames after the palm's peak (QA-ANI-18).
- **Check:** QA-ANI-18, QA-VIS

### L01-0024 · S01, S02, S10, S12
- **Path:** `14 Studio Production\Knowledge\Concepts\Arena landmarks routes and visual noise.md`
- **Gist:** Landmarks orient, routes offer choices and detail must not hide the fighter; a dark hero against a busy dark facade can vanish.
- **Verdict:** APPLIED
- **Applies to:** C1 §6 backdrop audit; VaderStage324 dressing; C4 light programme
- **How:** The one sentence that matters here: a dark hero against a dark busy background vanishes. Vader is black on a near-black hall, so every shot needs a named separating source behind or beside his silhouette: the door spill (S01, S12 from the door side), a strobe lamp (S05, S10b), the blade's own red light (S02, S03) or the haze lit red. Optional dressing from `Vader264Assets` (vents, panels, debris) must stay off the wall areas that sit behind his head in S03, S05 and S10b.
- **Check:** QA-VIS, QA-CAM-11

### L01-0025 · FX-BLADE, FX-BOLT, D1–D5
- **Path:** `14 Studio Production\Knowledge\Concepts\Beam endpoints and power paths.md`
- **Gist:** A connected effect needs a source, route and destination that stay attached through motion and cancellation, with one owner per endpoint.
- **Verdict:** APPLIED
- **Applies to:** the blade Beams (C4 §2), bolts (brief §9.3 item 9), VaderFX324 teardown
- **How:** The blade is a connected path: Attachment0 at the hilt's emitter end, Attachment1 at `hilt + dir × length × on(τ)` evaluated from the hilt CFrame every frame (brief §9.3 item 8), one owner (the blade track). Each bolt has three owned endpoints: the muzzle witness at fire τ, the deflection point on the blade segment at the deflect frame (≤ 0.15, D1–D5), then the outgoing direction; it never starts in empty air or ends at world zero when interrupted. Interrupts at 4.31 (blade growing) and 13.2 must remove every Beam.
- **Check:** QA-VFX-05, QA-LIF-03, QA-ANI-10

### L01-0026 · global
- **Path:** `14 Studio Production\Knowledge\Concepts\Camera ownership and safe return.md`
- **Gist:** A cinematic is a temporary camera owner; list every exit (end, cancel, target loss, respawn, newer owner) and never restore stale state over a newer owner.
- **Verdict:** APPLIED
- **Applies to:** VaderDirector324 (`CameraLease324`, restore under black 24.60); C7 §5, C8
- **How:** The exit list for this cut: normal end (restore 24.60 under black, fade-up by 25.00), server abort ("Arena changed"), the target double missing or the target leaving, caster death or respawn, a foreign lease (another ultimate), and the kill switch (`Vader324 = false` → `new` returns nil, v264 plays). Each is a QA-LIF-03/05/07 case. The return must face the current character's live position, not the position captured at 0.00.
- **Check:** QA-LIF-03, QA-LIF-05, QA-LIF-07

### L01-0027 · global; S02, S03, S12
- **Path:** `14 Studio Production\Knowledge\Concepts\Character identity and version boundaries.md`
- **Gist:** Pick the character version first; define invariants (silhouette, stance, signature object, power source, effort) and do not blend every incarnation.
- **Verdict:** APPLIED
- **Applies to:** C2 pose library, C6 §1; brief §3.2 and §3.6 (M1, M3)
- **How:** The version is the *Rogue One* (2016) hallway Vader, adapted to the game's block double. Invariants: tall, upright, square shoulders; the helmet as a steady focal shape; the red blade held low; the cape; unhurried pace; small gestures with large consequences; breathing. Excluded: the duel flourishes of the prequel/ROTJ fights (spins, twirls), and the costume's game saber model (hidden by the 310 filter; ours is supplied). M1 is memory/description only, so no pose may be claimed "from the film" without that label.
- **Check:** QA-VIS (receipts), QA-ANI-12

### L01-0028 · FX-* (all)
- **Path:** `14 Studio Production\Knowledge\Concepts\Choosing sprites beams trails or meshes.md`
- **Gist:** Pick the carrier from the shape the viewer must read; all VFX are spatial non-mesh; props, weapons and sets stay meshes; test sprites on dark, mid and bright backgrounds.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderFX324 carriers; C4 §1; brief §1.2 rule 4
- **How:** The carrier map follows it: the blade and the bolts are Beams (connected paths with stable endpoints), haze, sparks, dust and Force ripples are ParticleEmitters, the hilt, crates, door and corridor are parts/meshes. Its line "a moving weapon's history may suit a trail" is overridden for this cut by `SaberTrailPolicy133` (no Trail instances, no swept sheets). Its dark/mid/bright test becomes: every sprite judged against the near-black hall, the red strobe-lit wall and the cold door spill.
- **Check:** QA-VFX-01, QA-CON-05

### L01-0029 · K-01, K-05; fallback
- **Path:** `14 Studio Production\Knowledge\Concepts\Confirmed outcomes and visual feedback.md`
- **Gist:** Effects may show intent but must not invent an outcome; cinematic stand-in actors must never become a second damage system.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderDirector324, VaderFX324; the doubles and T1–T5; the fallback (brief §9.7)
- **How:** The doubles, the troopers, the bolts and the Force effects are presentation: no Touched handlers, no remotes, CanTouch/CanQuery off on every FX carrier. The fallback is allowed to show the stroke at 19.30 only because the server damage at 19.30 is a real outcome on the same clock; if the director starts late it must not replay a stroke whose damage already landed long before (C5's skip rule for late one-shots is the model).
- **Check:** QA-CON-01, QA-CON-05, QA-LIF-06

### L01-0030 · QA-VIS
- **Path:** `14 Studio Production\Knowledge\Concepts\Controlled comparisons and useful conclusions.md`
- **Gist:** Compare variants under identical camera, action and settings; state the question, keep the baseline and record observation, interpretation and uncertainty separately.
- **Verdict:** APPLIED
- **Applies to:** C8 §4 manual review; the aura and light look-dev at G1
- **How:** Every look decision in the dark hall is a controlled comparison from the shot camera at a fixed frame: aura on/off at S03 5.60 and S10b 17.5, ReducedFlashes on/off at 2.50–3.30 (strobes), effects-off vs on at 14.05 and 19.30. Each starts with a question ("does the opponent's face read under the red light at 13.4?", "does the palm read at 14.05 with the haze on?") and records observation separately from the decision.
- **Check:** QA-VIS, QA-VFX-08

### L01-0031 · FX-IGNITE, FX-DEFLECT, FX-PUSH, FX-CATCH, FX-STROKE
- **Path:** `14 Studio Production\Knowledge\Concepts\Effect phases and primary shapes.md`
- **Gist:** An effect is a changing message (prepare, release, contact, dissipate) with one primary shape per action; extra layers must strengthen direction or identity, not hide the opponent.
- **Verdict:** APPLIED
- **Applies to:** C4 §5 rows; VaderFX324
- **How:** One primary shape per effect: the ignition is a growing line (the blade, 0.18 s); a deflection is a short flare at the meeting point plus the outgoing line; the pin is a contraction toward T3; the push is a wavefront travelling +z down the hall; the catch is a ring from the palm in the plane between the pair; the stroke is a compact asymmetric burst along the blade's path. The aura has no hard shape at all: it is a low-contrast field, so it never competes with these.
- **Check:** QA-VFX-02, QA-VIS

### L01-0032 · global; C6
- **Path:** `14 Studio Production\Knowledge\Concepts\Evidence levels for reference studies.md`
- **Gist:** Keep discovery, download, sampled frames, continuous viewing, audio review and runtime testing as distinct evidence levels; never upgrade a claim beyond its review.
- **Verdict:** CONSTRAINT
- **Applies to:** C6 receipts, every chapter's receipt table, the final owner report (brief §12)
- **How:** M1 (*Rogue One*) is "memory/description" with no file in the vault, and every chapter must say so. M2's corridor samples are "sampled frames" unless a writer watched the local video `zg7mHDRg5WY` continuously. Edit-harness stills are "stepped harness stills", not playback. The owner report separates verified statically, in Edit and in Play.
- **Check:** QA-VIS

### L01-0033 · B2; FX-IGNITE
- **Path:** `14 Studio Production\Knowledge\Concepts\Export contracts and round trip checks.md`
- **Gist:** Write the import contract (units, axes, pivots, hierarchy) before finishing an asset and prove it with a small asymmetric round-trip test.
- **Verdict:** REFERENCE
- **Applies to:** the hilt copy in `Vader324Assets` (from `DV264_Hilt` or `Vader_SaberHilt`); C7 §7
- **How:** No new asset is exported in this cut, but the reused hilt carries an unknown axis: the blade must leave its emitter end, not its pommel. An asymmetric witness (an attachment at the emitter end, checked from two views) is the cheap round-trip proof. C7 already lists finding the emitter end and grip at G1; this note is the method for that step.
- **Check:** QA-CAM-11, QA-VIS

### L01-0034 · B2, B7; K-05
- **Path:** `14 Studio Production\Knowledge\Concepts\Hand and weapon ownership.md`
- **Gist:** A weapon needs one motion owner at a time; write the ownership sequence (held, second hand joins, released) and track the weapon head, not only the wrist.
- **Verdict:** APPLIED
- **Applies to:** the blade track (brief §9.3 item 8), V_WINDUP, V_STROKE_END; C2 §4
- **How:** Ownership sequence: right hand only (4.30–18.45), left hand joins at 18.45 and both drive the wind-up and stroke, the left releases during the recovery (≈ 19.80), the right keeps it to the deactivation at 22.80. The tracked point is the blade tip, not the wrist: at `V_STROKE_END` ("tip near the floor") the tip must stay ≥ 0.05 above the floor top (y 0) and never pass through Vader's legs or cape; in the guard poses (`V_GUARD_HIGH`, `V_CATCH`) the tip must stay clear of his own head.
- **Check:** QA-ANI-12, QA-ANI-13

### L01-0035 · —
- **Path:** `14 Studio Production\Knowledge\Concepts\Interface state before motion polish.md`
- **Gist:** Define UI states (available, cooling, unavailable, awaiting outcome) before animating them, inside the approved Theme089 and Inked Steel style.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — the HUD is hidden for the whole cut (brief §1.2 rule 8); no UI state is designed here.
- **Check:** —

### L01-0036 · S05, S06; QA-CAM-04
- **Path:** `14 Studio Production\Knowledge\Concepts\Modular kits and playable clearances.md`
- **Gist:** A modular kit repeats a construction contract; test playable and camera clearances in a compact pocket before building large.
- **Verdict:** REFERENCE
- **Applies to:** VaderStage324 (v120 hall: ribs every 4 studs, panels, pipes); C1 clearance plan
- **How:** The v120 corridor is a modular kit (a rib bay repeats every 4 studs), so one bay is the compact pocket: C1's lateral S05 track and the S06 up-angle can be proven against one rib, crossbeam and pipe set and then hold for the whole hall, except at the irregular places (the bulkhead at z 17.2, the console at z 19.7, the crates, the door).
- **Check:** QA-CAM-04

### L01-0037 · S08, S11; budgets
- **Path:** `14 Studio Production\Knowledge\Concepts\Performance budgets from repeatable scenes.md`
- **Gist:** Tie budgets to a repeatable measured scenario; measure hitches, not just averages; cut decorative layers before information-bearing ones on lower settings.
- **Verdict:** APPLIED
- **Applies to:** brief §9.8; VaderFX324 low tier; C7 §10, C8
- **How:** The repeatable scenario is the harness run of the full cut; the measured worst frames are 14.05–14.12 (seven actors, the catch ring and floor dust, haze, strobes) and 19.30–19.40 (the stroke stack). The 600-particle and 8-light caps are checked there, not as averages. The low tier drops motes, haze density and panel sparks first; it never drops the blade, its light, the bolts or the K-05 sparks, which carry information.
- **Check:** QA-VFX-04, QA-LIF-04

### L01-0038 · global
- **Path:** `14 Studio Production\Knowledge\Concepts\Project constraints and evidence freshness.md`
- **Gist:** Current owner rules and live implementation govern; historical notes explain intent but may hold superseded values; keep each work packet small and labelled.
- **Verdict:** CONSTRAINT
- **Applies to:** brief §11; every ledger verdict SUPERSEDED/CONSTRAINT here; C7's offline sources
- **How:** v120/v264 records, the 18 s authored clock, Loco190 and geometry-only VFX lines are history; the brief and dated owner rules govern. The offline place file predates 2026-10-22 22:00, so Vader's kit modules, `Cutscenes324` and newer VO attributes must be read live in Phase C, never assumed from it.
- **Check:** QA-CON-05

### L01-0039 · —
- **Path:** `14 Studio Production\Knowledge\Concepts\Responsive HUD and input continuity.md`
- **Gist:** HUDs must survive device and screen changes with deliberate reflow, valid focus and prompts that update without resetting state.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — no HUD during the cut; HUD restore is a lifecycle item covered at L01-0026.
- **Check:** —

### L01-0040 · S03, S08, S11, S12; FX-AURA-HAZE
- **Path:** `14 Studio Production\Knowledge\Concepts\Screen occupancy and combat readability.md`
- **Gist:** Judge effect coverage at the actual camera distance and the release peak; protect body landmarks; dark smoke can hide more than bright arcs.
- **Verdict:** APPLIED
- **Applies to:** FX-AURA-HAZE, FX-PUSH, FX-CATCH, FX-STROKE smoke; C4 §3; QA-CAM-10
- **How:** "Dark smoke can hide more than bright arcs" is this cut's main occlusion risk: the near-black aura haze sits between lens and subject in the S03 mask close-up, the S08 orbit and S10b. Coverage is judged at those lenses: the helmet's eye region, the palm at 14.05 and the blade's mid segment at 19.30 stay unoccluded (C4 already births no body particle in front of the helmet). The catch ring keeps an empty interior over the palm.
- **Check:** QA-CAM-10, QA-VFX-08, QA-VIS

### L01-0041 · S00–S12
- **Path:** `14 Studio Production\Knowledge\Concepts\Shot purpose and spatial continuity.md`
- **Gist:** Give each shot one job (establish, disclose threat, reveal scale, isolate, confirm); establish positions before complex motion; prefer partial arcs; watch parallax.
- **Verdict:** APPLIED
- **Applies to:** C1 §3 shot contracts
- **How:** One job per shot: S01 establish the defenders, the door and the dark; S02 reveal; S03 isolate intent; S04 disclose the threat (fire) and his advance; S05 prove the stride is unbroken; S06 show power; S07 show consequence and set up the charge; S08 the clash; S09 consequence; S10 inevitability; S11 confirm the stroke; S12 aftermath. Positions are established by S01 (door, defenders) and S02 (his mark down the axis) before any complex motion. S08 is a partial 50° arc, not a revolution.
- **Check:** QA-CAM-01, QA-CAM-06, QA-VIS

### L01-0042 · B2–B7
- **Path:** `14 Studio Production\Knowledge\Concepts\Signature motion and power shape.md`
- **Gist:** Identity comes from effort, rhythm and the link between body and power; different fighters should not share preparation and recovery.
- **Verdict:** APPLIED
- **Applies to:** C2 identity sheet; FX-PIN, FX-PUSH, FX-CATCH
- **How:** Vader's identity sheet: silhouette tall, square and caped; verb "advance"; source of force the open left hand and the blade; anticipation a head turn and a raised hand; aftermath breath and stillness. Power is effortless: his gestures stay small (push torso twist ≤ 25°) while the consequences are large, the reverse of the opponent's desperate full-body leap. A grayscale effects-off review must still read "unstoppable".
- **Check:** QA-VIS

### L01-0043 · S02, S03, S10b, S12; T1–T5
- **Path:** `14 Studio Production\Knowledge\Concepts\Silhouette detail and viewing distance.md`
- **Gist:** Spend detail where the actual camera sees it; large forms first, fine treatment last; check the read under more than one light.
- **Verdict:** APPLIED
- **Applies to:** Vader's double (helmet, shoulders, cape), the troopers' Part-built helmets and blasters; C3 §3, C4 §4
- **How:** In this cut almost everything is seen as a silhouette, so large forms carry identity: Vader's helmet dome and flared lower helmet, the shoulder line and the cape edge must read against the door spill and the strobe-lit walls; the troopers' simple helmet shapes and blaster profiles must read as "rebel defenders" in silhouette only (their faces are never framed). Check each under the three light sources (strobe red, door white, blade red).
- **Check:** QA-VIS

### L01-0044 · —
- **Path:** `14 Studio Production\Knowledge\Concepts\Startup threat and recovery as promises.md`
- **Gist:** Startup, active threat and recovery must tell both players the same truth; only G may stun or knock down.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — gameplay move contracts; the cutscene changes no gameplay rule (brief §1.2 rule 12).
- **Check:** —

### L01-0045 · B3, B6; K-07, K-09
- **Path:** `14 Studio Production\Knowledge\Concepts\Support contacts and root motion.md`
- **Gist:** A support contact is a relationship over time; draw the root route separately and check the supports can survive it; diagnose source before controller.
- **Verdict:** APPLIED
- **Applies to:** Vader's root route V0 → VA → VB → VS; C2 §5.3; K-07
- **How:** Drawing the root route separately exposes the cut's hardest support problem: the second walk carries him VB (z 13.4) → VS (z 26.9), 13.5 studs, on five plants (15.30–18.30), about 2.7 studs a step, a lunge for a 2-stud R6 leg (each leg ≈ 42° off vertical at double support). C2 §5 already found it and adds a gather and a stamp inside the stroke; this note endorses solving it in the root route and step count, never by letting the soles slide. The first walk (V0 → VA, 9.5 studs on 5 plants, ≈ 1.9 a step) is within reach.
- **Check:** QA-ANI-05, QA-ANI-07

### L01-0046 · global
- **Path:** `14 Studio Production\Knowledge\Concepts\Temporary objects and interruption cleanup.md`
- **Gist:** Every temporary thing needs an owner and exit; cleanup of an old activation must not remove a newer one; repeated use reveals leaks.
- **Verdict:** APPLIED
- **Applies to:** VaderStage324, VaderFX324, VaderDirector324 teardown; C7 §3–5
- **How:** The temporary inventory of this cut: the hall at O (~600 parts, or parked if C7 reuses it), crates, dressing, T1–T5 rigs, the hilt, the blade Beams and PointLight, bolt Beams, haze/spark/dust emitters, panel and lamp light states, ColorCorrection/Blur/DOF/Bloom, sounds, letterbox and subtitles. Each has one owner and is removed on every exit. Names carry `Vader…324` so cleanup never touches Battle Beast 324's or Spider 323's instances. Two consecutive runs must leave identical counts.
- **Check:** QA-LIF-02, QA-LIF-04, QA-VFX-05

### L01-0047 · —
- **Path:** `14 Studio Production\Knowledge\Concepts\Texel density and material responsibilities.md`
- **Gist:** Texture consistency depends on surface size, UV allocation and viewing distance; keep colour, roughness and relief responsibilities separate.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — texture authoring; no new textures are made or uploaded, and the corridor is built from v120 Parts.
- **Check:** —

### L01-0048 · D1–D5, K-05; B3, B7
- **Path:** `14 Studio Production\Knowledge\Concepts\Weapon arcs and motion spacing.md`
- **Gist:** A smooth path and good spacing are different; track the striking extremity, grips and pelvis separately and inspect acceleration, closest approach, contact and settle.
- **Verdict:** APPLIED
- **Applies to:** the stroke (19.18–19.30), the deflections, the blade tip path; C2 §4–5
- **How:** Three paths are tracked separately: the blade tip, the hilt (both grips in the stroke) and Vader's pelvis. The stroke's 7 frames must be back-loaded: the tip covers most of its arc in the last 3–4 frames before 19.30, with the pelvis dropping into `V_STROKE_END` on the same frames, so the strike reads heavy, not floated. For each deflection, the closest approach of the bolt line to the blade segment is the contact (≤ 0.15) and the blade's wrist-led move peaks 1 frame before it.
- **Check:** QA-ANI-10, QA-ANI-12, QA-ANI-14

## 07 Game Design and Combat\Development Studies\Analytics and live operations

### L01-0049 · —
- **Path:** `07 Game Design and Combat\Development Studies\Analytics and live operations\Incident learning and follow through.md`
- **Gist:** Incident reviews should separate observed timeline from hypotheses and end with a few owned, evidenced follow-ups rather than vague promises.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — live-operations process; the cut's build log (brief §12) already records defects with step, before and after.
- **Check:** —

## 02 R6 Animation\Development Studies\Animation and rigging

### L01-0050 · K-01…K-12, D1–D5
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\A contact ledger for changing support.md`
- **Gist:** Write a contact ledger before polishing curves: which support holds, when it unloads and releases; one witness point per contact; pivots and steps change support deliberately.
- **Verdict:** APPLIED
- **Applies to:** brief §7.3; C2 §5, C3 §5; K-07, K-08, K-10, K-11
- **How:** The brief's contact ledger is this method: one witness per contact (sole corner for K-07, palm centre for the catch geometry, Torso (0, 0.4, −0.5)·s for K-05, the back for K-03). The note's named failure, a pelvis passing beyond the support foot without a step, is the push's risk: `V_PUSH` shifts weight onto the front foot with the rear sole planted and the pelvis staying over the base. The turn square to the charge (12.60–13.00) changes support by a declared pivot on one sole corner, not a shuffle.
- **Check:** QA-ANI-05, QA-ANI-10

### L01-0051 · global; vader, t1
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\A minimal animation round-trip witness scene.md`
- **Gist:** Keep a tiny witness scene (neutral pose, a planted step, a shoulder turn, a prop attachment, one fast extremity) to catch pipeline changes before reviewing hero sequences.
- **Verdict:** APPLIED
- **Applies to:** VaderChoreography324 (+z-facing actors, extras), VaderUltPreview324; C7, C8
- **How:** This cut changes the pipeline in two risky ways: actors face +z (brief §9.5 note) and extras t1…t5 share the evaluator. A witness pass catches both before any authored pose: neutral; right arm raised (Right Shoulder +Z); left arm raised (Left Shoulder −Z); head left; a 2-stud planted step; the hilt attachment; one fast wrist flick, run on `vader` and on `t1`. Proposal for C8: add this five-pose witness as a harness command run before step 3 of the build order (brief §9.9).
- **Check:** QA-ANI-01, QA-ANI-05

### L01-0052 · events (brief §8.3)
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Animation markers as semantic production cues.md`
- **Gist:** Name cues after the intended event (palm contact, release), keep effect, sound and confirmed-hit cues separate, and test cancel-before and cancel-after.
- **Verdict:** APPLIED
- **Applies to:** event names of brief §8.3 (`ignite`, `pin`, `push`, `catch`, `throw`, `stroke`, `deactivate`); C4/C5 cue rows; QA-LIF-03
- **How:** Every FX and audio row fires from a named §8.3 event, so a retime moves the cue with the pose. `stroke` is a presentation cue; the confirmed outcome is the server's DamageAt at the same 19.30. QA-LIF-03's interrupt times are the cancel-before/after tests: 4.31 is just after `ignite`, 14.07 is inside the `catch` hold, 19.31 is just after `stroke`; none may fire a cue twice or late.
- **Check:** QA-LIF-03, QA-AUD-04

### L01-0053 · B3; D1–D5; B6–B7
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Blend windows that preserve contact poses.md`
- **Gist:** A blend is its own motion: classify what must survive each handoff (support, aim, grip, silhouette) and choose compatible exit poses and windows; a blend can rob a strike of its extension.
- **Verdict:** APPLIED
- **Applies to:** the deflection layer over the walk (mask Right), walk → stop at VA (9.70–10.30), the stroke → recovery blend; C2 §5
- **How:** What must survive: during the deflections, the walk's support (the layer mask excludes the legs and Root translation); at each deflection frame, the blade's position on the bolt line (the blend out starts after the deflect frame, never before); at the stroke, full extension at 19.30 through the hold (19.30–19.3667) before the recovery blend begins. The stop at VA and the start of walk 2 (15.30) begin on a planted foot, not in a crossfade between foot states.
- **Check:** QA-ANI-05, QA-ANI-10, QA-ANI-16

### L01-0054 · S02, S04, S08, S10a
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Comparing world arcs with camera-space arcs.md`
- **Gist:** A world arc and its screen projection answer different questions; motion toward the lens looks still, and a tracking camera can cancel a lunge's acceleration.
- **Verdict:** APPLIED
- **Applies to:** C1 S04, S08, S10a; C3 bolt table
- **How:** Three shots in this cut aim along a motion: S04's bolts streak away from the lens (barely moving on screen, so each reads by its bright head and the far deflection flare), S10a has Vader walking straight at the lens (his advance reads only as growth, so the cadence must be visible in the shoulders and the strobes sweeping him), and S08's orbit makes the static palm sweep across frame. Each needs a screen-space check of the key witness, not only its world path.
- **Check:** QA-CAM-05, QA-CAM-06, QA-VIS

### L01-0055 · B7
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Constraint baking without changing the pose.md`
- **Gist:** Bake constrained authoring motion into only the channels the game receives, then compare constrained and baked copies at anticipation, contact and recovery.
- **Verdict:** REFERENCE
- **Applies to:** any Eclipse review export (brief rule 10); the composer's two-pass constraints
- **How:** The composer evaluates its constraints (plant, hand, strike, look) at runtime, so nothing is baked; the note matters only if an Eclipse review pass hands values back. Then the two-handed grip (`hilt_L`) is the channel to compare at 18.45 (anticipation), 19.30 (contact) and 19.80 (recovery).
- **Check:** QA-ANI-12

### L01-0056 · —
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\INDEX.md`
- **Gist:** Index of the animation-and-rigging research, flagging the R6 crouch/kick owner standard and Movement pack 322 as current rules.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — an index; the two flagged rules are applied at L01-0058 and L01-0062.
- **Check:** —

### L01-0057 · B1, B2, B6, B7; AU-BREATH
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Loop boundaries beyond matching the first pose.md`
- **Gist:** A loop needs matched velocity and direction at the seam, not just the same first and last pose; avoid dead holds and nervous micro-motion alike.
- **Verdict:** APPLIED
- **Applies to:** Vader's breath layer (in 1.2 s, out 1.6 s), the opponent's fear layer at the door (0.30–12.25), T1–T5 aim idles; C2 §6, C3 §2
- **How:** Three repeated layers must loop on velocity, not only pose: the breath (chest and shoulders ≤ 2° on a 2.8 s cycle, eased at both turns so the seam never hitches), the opponent's breathing and ≤ 2° weight shifts, and the troopers' aim micro-motion. The note's balance is the brief's: no dead holds (his stand 0.30–4.30 always breathes), but no nervous jitter on Vader, whose stillness is his identity.
- **Check:** QA-ANI-16, QA-AUD-05

### L01-0058 · B3, B6; K-07, K-09
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Movement pack 322.md`
- **Gist:** The BZ1 pack is the default walk and run, baked exactly; stylised heroes are rebased on it, Darth Vader keeps his own arms (aura walk); fliers are untouched.
- **Verdict:** APPLIED
- **Applies to:** Vader's keyed walk (C2 §2, §5), the opponent's charge (K-09), LocoPack322 (read-only); QA-CON-05
- **How:** Vader is a rebased stylised hero whose arms stay his own ("aura walk"); his cutscene walk is new keyed data, not a pack playback: the pack walk covers 1.5 studs a 0.867 s cycle and cannot plant at the cut's 1.9–2.1-stud steps, and the brief's 0.75 s step cadence is his. The opponent's two-stride charge (12.25–12.75) may borrow the pack Run 2 legs as data (0.667 s cycle, starting at the right-foot contact) sped to two strides in 0.5 s. `LocoPack322` and `LocomotionMotion178` are read, never edited.
- **Check:** QA-CON-05, QA-ANI-05

### L01-0059 · D1–D5, K-01, K-05
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Preserving snap when smoothing noisy motion.md`
- **Gist:** Mark extrema and contacts before filtering; repair the responsible control locally; heavy smoothing dulls strikes (owner: 8-pass smoothing killed the snap).
- **Verdict:** CONSTRAINT
- **Applies to:** VaderChoreography324 (no runtime smoothing on joints), the stroke, the deflections, the K-01 stop; C2, C3
- **How:** The owner's Spider197 lesson is binding: the composer applies no multi-pass smoothing or per-frame rate clamp to joint CFrames. The marked extrema here are each deflection frame, the K-01 stop (with its declared 2-frame overshoot-and-settle snap), the top of the wind-up and the 19.30 contact. Any jitter found is repaired on its own layer locally, never by filtering the whole actor.
- **Check:** QA-ANI-01, QA-ANI-02, QA-ANI-16

### L01-0060 · —
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Preventing elbow and knee pole flips.md`
- **Gist:** Near a straight limb the bend direction becomes ambiguous; keep the bend plane readable and sweep the reach to find the first flip.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — IK pole targets in Blender; R6 limbs are rigid with no elbows or knees, and the composer runs no IK chains.
- **Check:** —

### L01-0061 · B4; T3, T4, T5
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Prop release and handoff without a jump.md`
- **Gist:** A released prop must occupy the same world pose (position and orientation) at the handoff frame; the hand may follow through but must not drag it.
- **Verdict:** APPLIED
- **Applies to:** the troopers' blasters during the pin (T3, 10.55–12.20) and push flights (T4/T5, 11.80–12.10); C3 §3
- **How:** The violent moves of B4 are where a blaster would naturally fly from a hand, and a released prop needs a world-pose-continuous handoff and its own ballistic path. The lazy correct choice is no handoff. Proposal for C3: keep every trooper blaster welded to its hand through the pin, the push flights, the wall hits and the lying poses (one owner for the whole cut), so no release can jump; if a drop is wanted for drama, it must be one prop with a declared release frame, matched world CFrame and a floor landing.
- **Check:** QA-ANI-12, QA-ANI-13

### L01-0062 · T1, T2; K-10; S10a, S11
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\R6 crouches and kicks owner standard.md`
- **Gist:** Owner hard rule: crouches drop the root and pitch the leg into the torso (hip roll ≤ 20°, no splits); kicks are whole-body with anticipation, a 3–6-frame strike, a contact hold and a recovery.
- **Verdict:** CONSTRAINT
- **Applies to:** `TR_AIM_KNEEL` (T1, T2), `TG_KNEEL_RISE` (16.20–16.90), `TG_GUARD_LOW`, the landing crouch at TL, `V_STROKE_END` (knees bent); C2 §7, C3 §2
- **How:** Viewed the owner's reference image (`r6-crouch-tucked-leg-20261017.png`): the front leg stands near vertical, the other pitches forward into the torso, both tops vanish into the torso block, no sideways splay. Every low pose in this cut follows it: whenever a root is more than 0.6 below standing, each hip's sideways roll is ≤ 20° and both soles stay planted about hip-width apart. There are no kicks in this cut, so the kick half binds nothing unless C3 gives the opponent a kicking leap.
- **Check:** QA-ANI-08, QA-ANI-09

### L01-0063 · —
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Reducing animation keys by contact error.md`
- **Gist:** Key count is not quality; judge key reduction by spatial error at supports, strike tips and props between keys, against a dense reference.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — curve decimation of baked exports; the cut's data is authored keys evaluated by the composer, with no reduction step.
- **Check:** —

### L01-0064 · B4; V_PIN, V_PUSH, V_CATCH
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Rest-pose axes as a rig compatibility contract.md`
- **Gist:** Record joint names, rest transforms and local axes as a rig contract; test with a one-joint-at-a-time diagnostic action, especially the mirrored side.
- **Verdict:** APPLIED
- **Applies to:** brief §9.5 pose convention; C2 pose library (left-arm Force poses)
- **How:** Every Force gesture in this cut is the left arm (`V_PIN`, `V_PUSH`, `V_CATCH`, `V_FLICK`), the mirrored side where the note says errors hide: Left Shoulder −Z raises it sideways while Right Shoulder +Z raises the right. Combined with the +z-facing root, a sign error would raise the palm the wrong way. The witness at L01-0051 tests the left arm alone before these poses are authored.
- **Check:** QA-ANI-01, QA-CAM-10

### L01-0065 · B5; slow motion
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Retiming an action without moving its meaning.md`
- **Gist:** Uniform speed changes compress every phase; retime phase by phase, keep named cues on their poses, and check independently timed cameras, sounds and effects.
- **Verdict:** APPLIED
- **Applies to:** the τ rate map (brief §8.2), S08 `clock = "real"`, C4/C5 cue clocks
- **How:** The cut retimes one phase only: bodies, bolts and particle `TimeScale` run on τ at 0.2 between 13.00 and 13.70, while the camera orbit, audio, strobes and flashes stay on real t. Cues stay attached to their poses by name (the catch fires at τ 13.35 = real 14.05 through `C.TauToReal`). The check the note asks for is QA-FPS-02 (dτ/dt equals the rate map) plus a review that no effect keyed in real t lands on a τ pose by accident (the leap apex light across the face: τ 13.07 = real 13.65).
- **Check:** QA-FPS-02, QA-CON-02, QA-ANI-19

### L01-0066 · B5, B6; T4, T5
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Rotation continuity through turns and spins.md`
- **Gist:** A spin is a trajectory: keep turn count and direction through checkpoints, avoid shortest-path flips and representation changes, and check the centre of rotation separately.
- **Verdict:** APPLIED
- **Applies to:** Vader's turn square to the charge (12.60–13.00), the flick turn (14.65), the throw's tumble, T4/T5 flights; C2, C3 declared spins
- **How:** The composer interpolates rotations as quaternions; any tumble over 180° (a thrown opponent, T4/T5 hurled into the walls) is declared as a spin with intermediate keys so it never takes the short way round. Vader's turns are small (< 45°) and pivot on a declared sole corner, so his root yaw obeys QA-ANI-03 (≤ 20°/frame) without exemptions.
- **Check:** QA-ANI-03, QA-ANI-14

### L01-0067 · K-01, K-05; KC, VS
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Scale variants without stretching contact logic.md`
- **Gist:** Evaluate shared actions by contact logic across body sizes; scaling one participant differs from scaling the scene; compatibility is a tested list.
- **Verdict:** APPLIED
- **Applies to:** brief §9.6; C3 §6 (KC(s), TL(s), VS), C2 (sV)
- **How:** Only the opponent (0.8–2.65) and Vader (sV 1.0–1.25) scale; the hall and the troopers do not. KC, the throw landing and VS are solved per scale (C3/C1 use KC(s) = (0.3, 3.2·s, 18.6 + 1.5(s − 1)) as the working rule); the tested list is {0.8, 1.0, 1.3, 1.6, 2.0}, with 2.3–2.65 reported, not promised. The failure the note names (a big body's fist through the receiver) is K-01's "fist ≥ 2.0 from the palm" at s = 2.0.
- **Check:** QA-ANI-10, QA-CAM-10

### L01-0068 · S03, S08, S12; cape
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Secondary motion with an explicit settling deadline.md`
- **Gist:** Give capes, hair and loose parts a settling deadline before the next readable pose; different materials lag differently; never let them cover the face.
- **Verdict:** APPLIED
- **Applies to:** Vader's costume cape (kept), the opponent's cape if any; C2 §1, C3 §1
- **How:** Deadlines: Vader's cape settles before the clash frame (14.05) after the turn to the charge, before S12 (20.20) after the stroke, and never crosses the palm, the helmet's face or the blade. The opponent's cape, if the target has one, trails during the leap and freezes with the body in the K-01 hold (it is part of the double, so it holds on τ). A cape that sways while the body is frozen in a hold is a QA-ANI-19 failure.
- **Check:** QA-ANI-19, QA-CAM-10

### L01-0069 · B6; K-06, K-07
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Separating body motion from travel distance.md`
- **Gist:** Decide which system owns travel; pair action time with root and support-foot positions; push-off and root motion must start together.
- **Verdict:** APPLIED
- **Applies to:** Vader's walks, the throw (14.65–15.35), the opponent's charge; C2 travel sheet, C3 §2
- **How:** One owner: the root segments of the spec, with no director `PivotTo` on top. A travel sheet pairs each step time with the root z and the planted sole (first walk 6.70–9.70 ≈ 1.9 studs a step; second walk resolved by C2's gather and stamp). For the throw, travel starts on the flick at 14.65 (not before the palm turns), lands at TL at 15.00 and the declared 1.0 skid ends at 15.35 with the body decelerating, not gliding.
- **Check:** QA-ANI-05, QA-ANI-06

### L01-0070 · K-01, K-05
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Two-actor contact as a shared spatial solve.md`
- **Gist:** Paired action needs one shared contact plan around a common origin with an owner and witness per contact; solving the hand by dragging the receiver causes sliding.
- **Verdict:** APPLIED
- **Applies to:** H space (brief §4.1), KC, VS, the K-05 witness; C2 §5, C3 §5
- **How:** Both principals are authored in hall space H with explicit offsets: KC for the catch and VS for the stroke. K-01 has no touch at all, so its "contact" is a spatial promise (palm and fist ≥ 2.0 apart, blade ≥ 1.0) solved once at bind time. At K-05, C2 solves VS from the blade reach and the opponent's kneel height; the opponent is never dragged onto the blade (their root holds K-10's plants until the reaction at 19.30).
- **Check:** QA-ANI-10, QA-ANI-12

## 12 Audio and Voice\Development Studies\Audio

### L01-0071 · AU-* ; D1–D5, K-05
- **Path:** `12 Audio and Voice\Development Studies\Audio\Audio event timing and visual contact.md`
- **Gist:** Separate whoosh (accelerating motion), contact transient (the accepted collision) and aftermath tail; never slide an impact early as a false promise.
- **Verdict:** APPLIED
- **Applies to:** C5 `Q.Vader324`; the deflections, the catch, the stroke
- **How:** Each blade event gets three rows: the swing whoom on the acceleration, the transient on the frame (each D-frame, 19.30 exactly), and the tail. Nothing in [19.18, 19.30) may sound like the hit: that interval is the hush (QA-AUD-03). The K-01 catch has no impact transient (nothing touches); its sound is the Force thump on the palm's stop and the drop to near-silence.
- **Check:** QA-AUD-03, QA-AUD-04

### L01-0072 · AU-BREATH, AU-HUM; B3
- **Path:** `12 Audio and Voice\Development Studies\Audio\Combat cue priority and masking.md`
- **Gist:** Give each cue a job and a priority; reserve a short dry transient for actual contact and let low tails recede; test the mix with layers removable.
- **Verdict:** APPLIED
- **Applies to:** C5 §7 mix; B3 (bolts over breath and hum)
- **How:** Priority for this cut: the breath (identity) and the saber hum (proximity) are beds that must survive B3's fire; the bolts' fire and pings are short and recede; the stroke owns the one dry, loud transient. The listening pass removes layers one at a time: with bolts muted the breath must not change level, and with beds muted each deflection must still read.
- **Check:** QA-AUD-04, QA-AUD-05

### L01-0073 · D1–D5; K-05; S12
- **Path:** `12 Audio and Voice\Development Studies\Audio\Impact tails and overlapping frequency space.md`
- **Gist:** Split an impact's onset from its low rumble, debris and decay; limit overlapping tails so the next event stays distinct; check at low volume.
- **Verdict:** APPLIED
- **Applies to:** C5 (deflection pings, wall impacts, the stroke tail)
- **How:** D1 and D2 are 0.35 s apart and D4/D5 0.40 s apart, so each ping's tail must be shorter than that gap or the pair blurs into one; K-02's crate impact (8.05) must sit between D3 and the next step. The stroke's tail is the one allowed to run long, into S12's near-silence, where its decay is the aftermath. Check at low master volume.
- **Check:** QA-AUD-04

### L01-0074 · VO; S02/S08
- **Path:** `12 Audio and Voice\Development Studies\Audio\Voice concurrency in crowded fights.md`
- **Gist:** Categorize voice lines by function and audience, give each a concurrency policy, never postpone action-specific lines, and caption only the line actually chosen.
- **Verdict:** APPLIED
- **Applies to:** C5 §5 VO (existing `HeroVO_DarthVader_*` only), subtitles
- **How:** At most one line plays, and its plain-white caption shows only while it plays, with its exact text (QA-AUD-02). Action-specific timing matters: "Feel the power of the dark side." belongs to the catch moment or not at all, never postponed past 14.65. No line may overlap the breath peaks (QA-AUD-05), so its start is placed in a breath's in-phase.
- **Check:** QA-AUD-02, QA-AUD-05

## 01 Cutscenes\Development Studies\Cinematography

### L01-0075 · S00–S12
- **Path:** `01 Cutscenes\Development Studies\Cinematography\A cinematic validation pass organized by shot intent.md`
- **Gist:** Validate each shot against its own job with a shot ledger (purpose, subject, critical moment, dependencies, fallback); review animatic, then effects, then interrupts.
- **Verdict:** APPLIED
- **Applies to:** C8 §4 (QA-VIS), C1 §3
- **How:** QA-VIS runs in this order: effects-off at normal speed from the shot cameras (the animatic), then effects and light, then the interrupt matrix. Each still is judged against its shot's job: S02 the ignition reveals the silhouette; S08 the clash frame's composition; S11 the stroke readable in both full bodies; S12 the final image.
- **Check:** QA-VIS, QA-LIF-03

### L01-0076 · S08, S11; QA-CAM-05
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Action-safe framing across viewport shapes.md`
- **Gist:** Define an action-safe region from the real viewport and letterbox; check key moments at every supported aspect; re-stage deeper rather than shrink the actors.
- **Verdict:** APPLIED
- **Applies to:** C1 §3 aspect behaviour; the clash frame and the ignition frame
- **How:** The action-safe region is the picture inside the 10 % letterbox bars, with the subtitle band (if a line plays) reserved at the bottom. The clash frame's three witnesses (opponent torso upper-right, palm and helmet in the left half, the blade between) must survive 16:9, 4:3, 21:9 and 19.5:9; on 4:3 the opponent's torso is the first to leave the upper-right, so C1 re-stages by depth (FOV/lens distance), not by shrinking.
- **Check:** QA-CAM-05, QA-CAM-10

### L01-0077 · S06, S08
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Avoiding unintended roll in overhead camera paths.md`
- **Gist:** Treat position, aim and roll as separate decisions; near-vertical aims flip roll; an authored Dutch angle is a choice, an accidental flip is a defect.
- **Verdict:** APPLIED
- **Applies to:** C1 S06 (up-angle on the pin), S08 (authored roll)
- **How:** S06 looks up toward T3 pinned at the ceiling: as its aim approaches vertical, a `lookAt` up-vector can flip. C1 must keep S06's pitch well short of vertical (the lens tilts up, it does not look straight up) and use an explicit up vector. S08's roll is the one authored Dutch angle (C1 uses −6.8°), eased in and held through the hold; every other shot holds roll at 0 ± 0.5°.
- **Check:** QA-CAM-07

### L01-0078 · S01–S12
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Camera clearance as a swept volume problem.md`
- **Gist:** A lens route is a volume, not a point; sample densely near turns, check frame edges as well as the centre, prefer a fallback angle to pushing through scenery.
- **Verdict:** APPLIED
- **Applies to:** C1 §3 clearance plans; the corridor (x ±8, ribs every 4, crossbeams y 13.25, bulkhead pillars z 17.2, crates)
- **How:** The corridor is narrow (16 studs) and ribbed, so every lens path is swept against the hall parts with ≥ 0.6 clearance and against actors with ≥ 0.5, sampled densely (C1 uses 240 Hz) through S05's lateral track and S08's orbit, which pass closest to ribs and to Vader's cape. Low lenses (S12 at y 1.6) are checked against the floor dressing.
- **Check:** QA-CAM-04

### L01-0079 · global
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Camera ownership as a temporary lease.md`
- **Gist:** Own the camera through acquire, update and release with a generation token; old cleanup must not restore over a newer owner or to a removed character.
- **Verdict:** APPLIED
- **Applies to:** VaderDirector324 (`CameraLease324`, `Cinematic101Active`); C7 §5
- **How:** Acquire at start (after readiness, inside the ≤ 1.00 s black hold), update once per frame through one writer, release under black at 24.60. A foreign lease taken mid-cut makes our restore skip the camera only (QA-LIF-05). The release targets the current character; if the caster respawned during the cut, the new character, not the stale one.
- **Check:** QA-LIF-05, QA-LIF-02

### L01-0080 · S01, S03, S09, S10b; CAM-PRESSURE
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Choosing a dolly move or a field-of-view change.md`
- **Gist:** A dolly changes parallax, a FOV change only reframes; choose by beat, change one variable at a time and record position and FOV curves separately.
- **Verdict:** APPLIED
- **Applies to:** CAM-PRESSURE (brief §3.5), C1 §1
- **How:** CAM-PRESSURE has two separate curves: slow push-ins are dollies (the ribs and lamps slide past, so the hall seems to close in), and the 2–4 % FOV narrowing is a reframing on top. The S02 long lens (30–34°) is static. The S09 throw and S11 stroke FOV punches are short reframings. Position and FOV are keyed separately so either can be revised alone.
- **Check:** QA-CAM-08, QA-CAM-03

### L01-0081 · fallback
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Cinematic interruption with a useful fallback shot.md`
- **Gist:** A failed cinematic should leave the player oriented; fallbacks must not invent an outcome; avoid long black waits; test each dependency missing at each phase.
- **Verdict:** APPLIED
- **Applies to:** brief §9.7 fallback, readiness black hold (≤ 1.00 s), QA-LIF-06/07
- **How:** The minimal safe version (letterbox, the dark hall, a fixed lens on the two doubles performing the stroke on the same clock) is truthful because the server damage at 19.30 is real. The black readiness hold is capped at 1.00 s. Each dependency is removed in turn: `Vader324Assets` (stand-in hilt, QA-LIF-06), the target double, the trooper rig source, the kill switch (QA-LIF-07).
- **Check:** QA-LIF-06, QA-LIF-07

### L01-0082 · S07, S08, S11
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Depth of field that supports the action hierarchy.md`
- **Gist:** Depth blur should direct attention, not rescue staging; start sharp; keep both contact participants in focus; never let DOF leak into gameplay.
- **Verdict:** APPLIED
- **Applies to:** C1 DOF per shot; VaderDirector324 DOF ownership
- **How:** Both participants stay in focus at the clash (palm and opponent ≈ 3.5 studs apart) and at the stroke. The one deliberate defocus is S07's T3 dropping behind Vader out of focus (12.20) while the charge reads in the background. DOF is created by the director and restored with the lighting snapshot.
- **Check:** QA-CAM-10, QA-LIF-02

### L01-0083 · global
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Distant cinematic staging and streamed content.md`
- **Gist:** A distant stage is a dependency: list required content, verify it is present on the viewer before taking the camera, and exercise the fallback when it is absent.
- **Verdict:** APPLIED
- **Applies to:** VaderStage324 at O (−90000, 1600, −90000), `OnDemand310` via `AssetStreaming310`; C7 §3, §7
- **How:** The hall is built client-side from Parts at O, so most of the stage cannot be missing; the dependencies are `Vader324Assets` (hilt, dressing), `VaderData324` and the bank audio. The readiness check runs before the lease is taken, the black hold waits at most 1.00 s, then stand-ins. G1 confirms nothing else sits within 400 studs of O.
- **Check:** QA-LIF-06, QA-LIF-01

### L01-0084 · S03, S08, S10b
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Eyeline targets and headroom during moving close-ups.md`
- **Gist:** Aim at what matters (eyes, chest, fist, the gap between actors), not the root; give look room; document target offsets so a size change does not reframe.
- **Verdict:** APPLIED
- **Applies to:** C1 aim targets
- **How:** S03 aims at the helmet's eye region (head witness × sV), with look room on the side he turns toward at 5.60; S08 aims at the gap between palm and opponent; S10b at the mask with controlled headroom so the push-in never crops the dome. Offsets are written as functions of sV and s so a 1.25 Vader or a 2.0 opponent keeps the framing.
- **Check:** QA-CAM-05, QA-CAM-10

### L01-0085 · —
- **Path:** `01 Cutscenes\Development Studies\Cinematography\INDEX.md`
- **Gist:** Index of the cinematography production notes with their shared scope statement.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — an index; each note it lists has its own entry here.
- **Check:** —

### L01-0086 · GRADE-PRESSURE; global
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Local post-processing without leaking into gameplay.md`
- **Gist:** A cinematic grade must have an owner and lifetime, restore the current context, avoid leaking to other players, and respect the no-white, no-heavy-bloom rule.
- **Verdict:** APPLIED
- **Applies to:** GRADE-PRESSURE, the Force pulses, Bloom, DOF, the dark Lighting look (brief §4.4); VaderDirector324, VaderFX324
- **How:** Every post object (`ColorCorrection`, `Blur`, `Bloom` with threshold ≥ 1.25, DOF) and the dark Lighting values are created and owned by our director on participants' clients only, and restored exactly as 323 does (13 Lighting properties plus Atmosphere, Sky and post). Interrupts at 13.2 and 14.07 (inside a pulse) must leave no tint behind.
- **Check:** QA-LIF-02, QA-VFX-04

### L01-0087 · —
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Matching Blender lenses to Roblox field of view.md`
- **Gist:** A lens number is not a shot spec; record sensor, fit and aspect and convert with FOV = 2·atan(sensor / 2f); compare landmark projections.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — no Blender camera is used; C1 authors Roblox vertical FOV directly.
- **Check:** —

### L01-0088 · cuts S04/S05, S08/S09, S10a/S10b, S11/S12
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Matching action across cuts without hiding the hit.md`
- **Gist:** A cut must preserve the action phase; do not skip both the approach and the contact, do not repeat an extension, and never rely on a flash to fix geography.
- **Verdict:** APPLIED
- **Applies to:** C1 cut list (brief §8.3)
- **How:** The risky cut is S08 → S09 at 14.10, on the last frame of the K-01 hold: the catch itself is seen whole in S08 and S09 continues from the same side and height (C1 §2), so nothing repeats. S04 → S05 at 8.50 falls between D3 (7.90) and D4 (9.15), never on a deflection. S11 holds the whole wind-up, stroke and collapse in one shot; the cut to S12 comes 54 frames after K-05. No flash covers a cut.
- **Check:** QA-CAM-01, QA-CAM-10

### L01-0089 · S03, S10b
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Near-plane clipping in costume and weapon close-ups.md`
- **Gist:** Close lenses can slice shoulders, masks and props via the near plane; check full animated bounds including head turns and secondary motion.
- **Verdict:** APPLIED
- **Applies to:** C1 S03 (mask close-up, head turn 5.60, breath), S10b (frontal push-in), S08 (orbit near the cape)
- **How:** The close shots move: the head turns at 5.60, the chest rises on the breath, the cape sways, and in S10b Vader walks into the push-in. Clearance to actors (≥ 0.5) is checked against the animated bounds of the helmet, shoulders, cape and the blade, which in S03 sweeps up toward the lens on the tilt from blade to mask.
- **Check:** QA-CAM-04

### L01-0090 · S08; global
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Sampling camera motion from time instead of frame count.md`
- **Gist:** Evaluate the camera at the sequence time, never by adding per-frame deltas; avoid smoothing lag; recover to the current beat after a hitch; never interpolate across a cut.
- **Verdict:** APPLIED
- **Applies to:** `C.Camera(τ, t, flags)` (brief §9.2), S08 `clock = "real"`
- **How:** The camera is a pure function of (τ, t): S08 samples real t so its 50° orbit runs at constant real speed while bodies crawl at 0.2. A hitch at any frame lands on the current beat, and the frame after a cut never blends from the previous shot. The QA-FPS probes compare 30/60/144 Hz and random-order sampling.
- **Check:** QA-FPS-01, QA-FPS-03, QA-CAM-01

### L01-0091 · S04–S11
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Screen direction continuity through an attack exchange.md`
- **Gist:** Draw an overhead diagram of attacker, receiver and the line of action; label screen sides per shot; cross only deliberately with a re-establishing view.
- **Verdict:** APPLIED
- **Applies to:** brief §4.1 screen-direction law; C1 §2 overhead diagram
- **How:** The diagram is fixed by the brief: the axis is x = 0, every lateral lens is on the −x half, so Vader moves left → right, the fire and the charge right → left, the throw left → right. Axis shots (S01, S02, S10a, S12) are the neutral re-establishing views. C1 labels screen sides for every shot and C8's probe fails any lateral lens on the +x half.
- **Check:** QA-CAM-06

### L01-0092 · S04, S10
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Selling large scale with stable spatial anchors.md`
- **Gist:** Scale needs a reference: a familiar silhouette, horizon or architecture; show hero, power and destination together before an abstract close-up.
- **Verdict:** APPLIED
- **Applies to:** C1 S04, S10a (his advance), S07 (push down the hall)
- **How:** The "scale" here is distance and inevitability: the ribs every 4 studs and the strobe lamps E1–E8 are the stable anchors that measure how far Vader has advanced in S04 ("he grows in frame step by step") and S10a. S07's wide shows hero, power (the wave) and destination (the troopers hitting the walls) together before the S08 close orbit.
- **Check:** QA-VIS

### L01-0093 · S00–S12
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Shot timing driven by information rather than duration.md`
- **Gist:** Each shot earns its duration by what the viewer learns; remove shots that add nothing; a fixed runtime is no excuse to fill time with slow motion.
- **Verdict:** APPLIED
- **Applies to:** brief §3.4 (25.00 s), C1 shot durations
- **How:** The brief's argument for 25 s over v264's 40 s is this note: each shot carries one new fact, and the single slow motion (12.85–13.90) carries the clash, not filler. The two long windows must earn their length with information: S10 (2.8 s, the opponent rises while he walks out of the haze) and S12 (4.8 s, breath, head rise, retraction, last strobe, dark).
- **Check:** QA-CAM-01, QA-VIS

## 07 Game Design and Combat\Development Studies\Combat design

### L01-0094 · K-05; D1–D5
- **Path:** `07 Game Design and Combat\Development Studies\Combat design\Confirmed hits versus predicted contact.md`
- **Gist:** Fast and trustworthy feedback differ; distinguish attempt from damage with a result matrix (accepted, blocked, invulnerable, out of range, target gone).
- **Verdict:** CONSTRAINT
- **Applies to:** DamageAt 19.30 (the only accepted outcome); FX-STROKE; HitFeedback198 suppression
- **How:** The cut's result matrix has one accepted row (server damage at 19.30). The deflections, the crate impact (K-02) and the wall hits (K-04) are presentation only and must not reuse the K-05 hit stack. If the target is protected or gone at 19.30, the presentation still plays (the cut is presentation), but no client-side damage number or crosshair marker may be generated by our modules.
- **Check:** QA-CON-01, QA-CON-05

### L01-0095 · —
- **Path:** `07 Game Design and Combat\Development Studies\Combat design\Non-damaging mobility and combat value.md`
- **Gist:** Q movement has tactical value without damage; never let a reused effect helper give it damage or stun.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — Q dash design; not touched by the cutscene.
- **Check:** —

### L01-0096 · —
- **Path:** `07 Game Design and Combat\Development Studies\Combat design\Outnumbered fights and stacked pressure.md`
- **Gist:** In free-for-all, judge combined exposure from several attackers; regular attacks must not stack into effective stun; consider a G scene's effect on bystanders.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — arena balance; the stage hides other players and the server's damage policy is unchanged.
- **Check:** —

### L01-0097 · global; K-05
- **Path:** `07 Game Design and Combat\Development Studies\Combat design\Target selection during crowded fights.md`
- **Gist:** Target assistance should express intent; a cinematic G that captures one opponent needs a clear commitment boundary; record selected identity at request, acceptance and playback.
- **Verdict:** CONSTRAINT
- **Applies to:** brief §3.3 (opponent = `payload.target`); VaderDirector324 binding; C3 §1
- **How:** The opponent's identity is fixed by the server payload at acceptance and the double is cloned from that character at `new()`; the director never re-selects. If the target leaves or dies before 19.30, the server decides the outcome and the director restores (QA-LIF-03); it does not swap in another player or a trooper. Record the target's name and scale in the director's reason log for the evidence pack.
- **Check:** QA-LIF-03, QA-CON-01

## 07 Game Design and Combat\Development Studies\Economy and progression

### L01-0098 · —
- **Path:** `07 Game Design and Combat\Development Studies\Economy and progression\Mastery progression without combat inflation.md`
- **Gist:** Recognize mastery without increasing combat statistics; keep cosmetic tracks free of hidden power.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — progression design, outside a cutscene.
- **Check:** —

### L01-0099 · —
- **Path:** `07 Game Design and Combat\Development Studies\Economy and progression\Reward grants independent of reveal animation.md`
- **Gist:** A reveal presents an outcome; the grant must be durable whether the animation finishes, skips or is interrupted.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — rewards; the analogous rule for damage (server-owned at 19.30) is at L01-0004.
- **Check:** —

## 07 Game Design and Combat\Development Studies\Game design

### L01-0100 · B4, B5
- **Path:** `07 Game Design and Combat\Development Studies\Game design\Novelty versus learned combat language.md`
- **Gist:** Heroes can look distinctive, but shared signals (confirmed hit, G-level threat) need consistent meaning; colour alone cannot separate mechanics.
- **Verdict:** REFERENCE
- **Applies to:** FX-CATCH, FX-STROKE; C4 palette
- **How:** The cut should use the game's learned signal for "hit confirmed" only at 19.30; the catch at 14.05 uses a dark pulse that reads as power, not damage (QA-VFX-02 already limits flashes to those two times). Vader's red blade (255, 40, 34) sits beside his kit colour (255, 69, 62), so the cutscene's red matches what players already associate with him in matches.
- **Check:** QA-VFX-02

### L01-0101 · —
- **Path:** `07 Game Design and Combat\Development Studies\Game design\Spectator information and combat boundaries.md`
- **Gist:** Decide what spectators may see and keep watching separate from controlling; a cinematic camera must not outlive its subject for a spectator.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — spectator policy; the cut runs only on participants (brief §9.2).
- **Check:** —

### L01-0102 · —
- **Path:** `07 Game Design and Combat\Development Studies\Game design\The repeatable fight decision loop.md`
- **Gist:** The arena needs a repeatable fight decision worth returning to; activity is not agency.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — core-loop design.
- **Check:** —

## 08 Scripting and APIs\Development Studies\Luau architecture

### L01-0103 · global
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\Allocation discipline in repeated combat loops.md`
- **Gist:** Measure before pooling; separate immutable definitions, per-actor buffers and result records; pooling needs a full reset contract.
- **Verdict:** APPLIED
- **Applies to:** VaderChoreography324 (seven actors, composer ≤ 0.30 ms), VaderFX324 bolts and bursts; brief §9.8
- **How:** Seven actors per frame make allocation visible: the composer keeps immutable spec tables, one per-actor pose buffer reused each frame, and no per-frame table creation in `C.Actor`. Bolt Beams are created at `new()` for the whole table (about a dozen) and toggled, not pooled across runs. Pooling is only added if the harness measures a hitch; the reset checklist is then mandatory.
- **Check:** QA-LIF-04, QA-VFX-04

### L01-0104 · global; K-05
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\Module contracts that isolate combat policy.md`
- **Gist:** Keep command acceptance, combat resolution, rewards and presentation separate; a cosmetic callback must never be the route that records a hit.
- **Verdict:** CONSTRAINT
- **Applies to:** all `Vader…324` modules; UltimateService101 unchanged
- **How:** Every 324 module is presentation: no remotes, no health writes, no reward calls. The only combat path is `UltimateService101`'s DamageAt at 19.30, which the cut only reads through `UltimateConfig101`. QA-CON-04/05 fingerprint the service and grep our modules for remotes and health writes.
- **Check:** QA-CON-04, QA-CON-05

### L01-0105 · K-01, K-05 holds
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\Movement ownership leases across combat systems.md`
- **Gist:** Temporary movement authority should be an owned lease with explicit release; presentation pauses (hit-stop) must not become gameplay stun.
- **Verdict:** CONSTRAINT
- **Applies to:** the holds at 14.05 (3 frames) and 19.30 (4 frames); the doubles
- **How:** The two hit-stops stop τ, a presentation clock of the doubles only; they never touch a real character's WalkSpeed, Anchored, PlatformStand or input. Any movement restriction on the real players during an ultimate belongs to `UltimateService101` (unchanged), not to our director.
- **Check:** QA-CON-04, QA-CON-05, QA-FPS-02

### L01-0106 · global
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\State machines for legal combat transitions.md`
- **Gist:** Model legal transitions explicitly; cancellations release only tokens their action owns; cinematic exit restores only what the cinematic acquired.
- **Verdict:** APPLIED
- **Applies to:** VaderDirector324 lifecycle; C7 §5
- **How:** The director's states are explicit: `new` (kill switch → nil), readying (black hold ≤ 1.00 s), playing, fallback (minimal version, then `VaderDirector264`), restoring (under black at 24.60), retired. Each transition names its trigger and its cleanup, and restore releases only what was acquired in this run (camera lease, Lighting snapshot, HUD hide).
- **Check:** QA-LIF-03, QA-LIF-06, QA-LIF-07

## 05 Models and Materials\Development Studies\Modeling and materials

### L01-0107 · T1–T5; set
- **Path:** `05 Models and Materials\Development Studies\Modeling and materials\Distance simplification that protects the silhouette.md`
- **Gist:** Protect the contour features that identify a model at distance (crowns, poses, rooflines); review the engine result, not the reduction ratio.
- **Verdict:** REFERENCE
- **Applies to:** the troopers' Part-built helmets and blasters, the far end of the hall in S02/S04
- **How:** The troopers are seen at mid and far distance as silhouettes; the contour that makes them read as defenders (helmet shape, blaster profile) is what the stage dressing must protect. At the far end in S02 and S04, only Vader's helmet dome, shoulders and cape need to survive.
- **Check:** QA-VIS

### L01-0108 · T1–T5; C1, C2 crates
- **Path:** `05 Models and Materials\Development Studies\Modeling and materials\Smooth shading cannot repair a faceted silhouette.md`
- **Gist:** Contour smoothness and surface shading are separate checks; inspect rims and organic forms against contrasting backgrounds at the nearest approved camera.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderStage324 trooper helmets (from Parts), crates C1/C2, any curved dressing
- **How:** The owner's smooth-model rule applies to the curved Part shapes the stage builds: trooper helmet domes are Ball/Cylinder parts (smooth silhouettes), not stacked blocks that read faceted against the door spill. Crates and corridor parts keep crisp hard edges, which is correct for machined objects.
- **Check:** QA-VIS

## 07 Game Design and Combat\Development Studies\NPC AI

### L01-0109 · —
- **Path:** `07 Game Design and Combat\Development Studies\NPC AI\Bots use the same combat policy through an adapter.md`
- **Gist:** Bots should act through the same server combat policy as players; unsupported actions such as some cinematic ultimates stay explicit.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — bot policy; a bot as the target is a C8 Play case, not an AI change.
- **Check:** —

### L01-0110 · —
- **Path:** `07 Game Design and Combat\Development Studies\NPC AI\Direct steering without fighting authored movement.md`
- **Gist:** Keep bot steering under one movement owner; ordinary steering yields during abilities and cinematics.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — live bot steering; the troopers are scripted rigs evaluated by the composer, not AI.
- **Check:** —

### L01-0111 · —
- **Path:** `07 Game Design and Combat\Development Studies\NPC AI\Tactical spacing around approved move ranges.md`
- **Gist:** Bots should hold spacing for a reason tied to their available attacks and usable space.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — bot positioning.
- **Check:** —

## 09 Physics and Networking\Development Studies\Networking

### L01-0112 · —
- **Path:** `09 Physics and Networking\Development Studies\Networking\A latency laboratory for combat disagreements.md`
- **Gist:** Test networking under controlled delay, loss and stalls with paired perspectives and command ids, one variable at a time.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — combat networking tests; the cut adds no network traffic.
- **Check:** —

### L01-0113 · global
- **Path:** `09 Physics and Networking\Development Studies\Networking\Cinematic synchronization with phase and cancellation.md`
- **Gist:** Synchronize a cinematic's phase from a start time rather than chained waits; define a late-arrival policy per shot; use generation tokens for start and end.
- **Verdict:** APPLIED
- **Applies to:** VaderDirector324 clock (`startedAt` from the server payload), C5 late one-shots
- **How:** Each participant derives t from the server start stamp, so caster and target see the stroke near 19.30 on their own clocks and the damage at 19.30 matches. Late-arrival policy: a director that readies late enters at the current t (no replay of the ignition sting), one-shots more than 0.25 s behind are skipped (C5), and if t is already past 19.30 the stroke is not replayed.
- **Check:** QA-LIF-03, QA-FPS-03

### L01-0114 · —
- **Path:** `09 Physics and Networking\Development Studies\Networking\Combat intent as the network contract.md`
- **Gist:** Client requests should carry intent; the server resolves legality, cooldown and damage from authoritative state and rejects stale generations.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — the ultimate request path is unchanged (`UltimateService101`).
- **Check:** —

### L01-0115 · —
- **Path:** `09 Physics and Networking\Development Studies\Networking\Late join snapshots and incremental updates.md`
- **Gist:** A late joiner needs a current snapshot with generation and phase, not a replay of past events; drop historical one-shots.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — match snapshots; non-participants never run the cut, and the late-director rule is at L01-0113.
- **Check:** —

### L01-0116 · —
- **Path:** `09 Physics and Networking\Development Studies\Networking\Remote fighter interpolation without changing move timing.md`
- **Gist:** Smooth remote fighters without delaying threats; do not blend teleports or cinematic placements as walking.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — remote interpolation of real characters; the cut animates local doubles only.
- **Check:** —

## 07 Game Design and Combat\Development Studies\Player onboarding

### L01-0117 · —
- **Path:** `07 Game Design and Combat\Development Studies\Player onboarding\Teaching movement while preserving locomotion.md`
- **Gist:** Tutorials teach existing controls without changing gait, camera ownership or facing.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — onboarding.
- **Check:** —

## 14 Studio Production\Development Studies\Production and release

### L01-0118 · global (kill switch)
- **Path:** `14 Studio Production\Development Studies\Production and release\Configuration snapshots between rounds.md`
- **Gist:** Define when live tuning is adopted so one match uses one coherent rule set; missing keys need a deliberate fallback.
- **Verdict:** APPLIED
- **Applies to:** the `Vader324` kill switch on `UltimateConfig101`; VaderDirector324 `new`; C7 §8
- **How:** The kill switch is a live config value, so its adoption boundary is defined: it is read once, in the config block (`if script:GetAttribute("Vader324") ~= false`) and again at `VaderDirector324.new` (return nil if false); a flip mid-cut does not stop a running cut. A missing attribute (nil) means on, deliberately. Because the config block runs at load while the director reads live, C7 must state what happens if the owner flips the switch after the server loaded the 324 timing (25 s, 19.30) but before a cast: v264 would play on 324 timing.
- **Check:** QA-LIF-07, QA-CON-01

### L01-0119 · global
- **Path:** `14 Studio Production\Development Studies\Production and release\Staging parity and deliberate differences.md`
- **Gist:** Know exactly how staging differs from production; a pass in staging is evidence only for what staging reproduces; never publish as part of a research task.
- **Verdict:** APPLIED
- **Applies to:** the Edit harness (`VaderUltPreview324`) vs the owner's Play checklist; brief §1.3
- **How:** The harness runs in Edit (no Play: agents never start Play), so it cannot show network timing, real client rendering, sound in Play or the live 310 costume-weapon filter. The final report lists those as "not verified in Play" and hands them to the owner's checklist. Never save or publish; the report ends with "Ctrl+S, then Publish".
- **Check:** QA-VIS, QA-LIF-07

## 10 Optimization and QA\Development Studies\Quality assurance

### L01-0120 · global
- **Path:** `10 Optimization and QA\Development Studies\Quality assurance\Error triage by player impact.md`
- **Gist:** Rank errors by player impact, not frequency; record owner, reproduction status and containment; never silence warnings to clean a dashboard.
- **Verdict:** APPLIED
- **Applies to:** VaderDirector324 reason codes; the fallback chain; C8 report
- **How:** Highest impact first: a camera or HUD not restored (player stuck), damage at the wrong time, the cut failing to play at all, then visual defects. The fallback chain (minimal version, then v264, then restore) is the containment, and every fallback logs a reason code rather than failing silently. A warning from our modules is never suppressed to make a harness run look clean.
- **Check:** QA-LIF-06, QA-LIF-02

### L01-0121 · global
- **Path:** `10 Optimization and QA\Development Studies\Quality assurance\Timing defects and diagnostic interference.md`
- **Gist:** Instrumentation and pauses change timing; prefer compact event traces over heavy logging and re-check fixes with instrumentation removed.
- **Verdict:** APPLIED
- **Applies to:** C8 probes (QA-FPS), the harness
- **How:** The timing probes record compact traces (frame t, τ, event fired) rather than printing per-frame tables, and the frame-pattern tests (QA-FPS-01) are re-run with the probes disabled. Studio is never paused or stepped by agents during Play (memory rule: no calls during Play).
- **Check:** QA-FPS-01, QA-FPS-03

## 10 Optimization and QA\Development Studies\Security and abuse

### L01-0122 · —
- **Path:** `10 Optimization and QA\Development Studies\Security and abuse\Movement anomaly checks with authored-motion context.md`
- **Gist:** Speed and displacement checks must know the legitimate action context (dash, ability travel, cinematic placement, respawn) before flagging anything.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — anti-cheat; the cut moves no real character (doubles at O only).
- **Check:** —

## 11 UI and UX\Development Studies\UI and accessibility

### L01-0123 · S12 → gameplay
- **Path:** `11 UI and UX\Development Studies\UI and accessibility\Notification priority during combat.md`
- **Gist:** Define notification priority, concurrency and dismissal; stale messages must not appear after the moment has changed; nothing should cover the return of control after G.
- **Verdict:** REFERENCE
- **Applies to:** the return at 24.60–25.00; HUD restore
- **How:** The fade-up to gameplay is the moment the note protects: queued notices (kill feed, ultimate ready, damage numbers from 19.30) must not burst onto the first restored frames over the player's view. C7 should confirm the HUD restores at 24.60 without replaying notices suppressed during the cut.
- **Check:** QA-LIF-02

### L01-0124 · CAM-PRESSURE; strobes; FX-AURA-RIM
- **Path:** `11 UI and UX\Development Studies\UI and accessibility\Reduced motion with equivalent information.md`
- **Gist:** Reducing motion must keep the information motion carried; inventory motions by purpose and give each an equivalent alternative.
- **Verdict:** APPLIED
- **Applies to:** ReducedMotion / CameraShake off / ReducedFlashes paths; C1 §1, C4 §4
- **How:** Inventory by purpose: the pressure push-ins carry "he is closing in" (they stay, as paths); the 0.15° drift, breath dolly, shake and FOV punches are emphasis (0 when reduced); the strobes carry "emergency, failing ship" (ReducedFlashes keeps them as C4's smooth cosine, no hard flashes); the blade flicker carries "alive weapon" (±4 % reduced). Each reduced path must still show the ignition, the catch and the stroke with the same timing. A related gap: no probe measures flashing risk in close-ups. Proposal for C8: add a frame-mean luminance probe on S03 and S10b (60 fps) that fails if successive extremes differ by ≥ 10 % more than 3 times per second, so the 7–11 Hz ±12 % blade flicker cannot flash a mask-filling close-up.
- **Check:** QA-CAM-08, QA-VFX-02

### L01-0125 · —
- **Path:** `11 UI and UX\Development Studies\UI and accessibility\Safe areas and combat control reservations.md`
- **Gist:** Reserve platform and touch-control safe areas before placing combat UI; occupancy includes visual obstruction.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — combat HUD layout; the cut hides the HUD (letterbox and subtitles only).
- **Check:** —

## 03 VFX\Development Studies\VFX production

### L01-0126 · FX-BLADE, FX-IGNITE, FX-DEACTIVATE, FX-BOLT
- **Path:** `03 VFX\Development Studies\VFX production\Beam texture motion across changing lengths.md`
- **Gist:** A Beam's texture flow must keep direction and scale as its length changes; test with an asymmetric texture; separate pattern speed from endpoint speed.
- **Verdict:** APPLIED
- **Applies to:** C4 §2 (blade: three Beams on `VFX_trail_soft`, Stretch, TextureSpeed 0), bolts
- **How:** The blade is the one Beam whose length changes on screen: 0 → full in 0.18 s at 4.30 and back to 0 in 0.15 s at 22.80, in the cut's two signature frames. With `TextureMode = Stretch` and a strip whose profile runs across the width, stretching lengthwise keeps the core and glow widths constant, which is right; a texture with lengthwise detail would visibly grow. The growth must read as the tip travelling out from the emitter (Attachment1 moves), never as a fade-in of a full-length blade.
- **Check:** QA-CAM-11, QA-VFX-01

### L01-0127 · D1–D5, K-02, K-05; slow motion
- **Path:** `03 VFX\Development Studies\VFX production\Burst timing that survives variable playback speed.md`
- **Gist:** Author impacts as explicit Emit bursts tied to the release cue, separate from sustained layers and tails; test at slow, normal and fast playback and under interruption.
- **Verdict:** APPLIED
- **Applies to:** VaderFX324 bursts; particle `TimeScale` on τ; QA-VFX-03
- **How:** Every burst (deflection sparks, K-02 crate sparks, panel deaths, wall hits, the catch ring, K-05 sparks and embers) is `Emit(n)` once on its event's τ crossing, never an emitter left on for a guessed time. This cut has a real variable-speed case, the 0.2 slow window, where particle `TimeScale` follows r(t): the leap's haze and dust must slow with the bodies and resume. The frame-pattern test (30/60/144 Hz, irregular) and the interrupt at 13.2 cover it.
- **Check:** QA-VFX-03, QA-ANI-19, QA-LIF-03

### L01-0128 · FX-AURA-HAZE; B3, B6
- **Path:** `03 VFX\Development Studies\VFX production\Emission space and inherited motion on moving heroes.md`
- **Gist:** Decide whether an effect belongs to the hero now or to where the hero was; separate inherited velocity from launch direction; clear old particles at discontinuities.
- **Verdict:** APPLIED
- **Applies to:** FX-AURA-HAZE (body vs floor layers), step mist, K-05 sparks; C4 §3
- **How:** The aura is split exactly this way: wisps off his shoulders and cape belong to him now (body space, low inheritance), while the ground mist he "walks out of" belongs to where he was (world space, so it trails behind on the walks instead of being dragged like an accessory). Sparks at K-05 are world-space at the contact. There is no teleport in the cut, so the only discontinuities are the start and teardown.
- **Check:** QA-VFX-08, QA-VFX-05

### L01-0129 · S08, S11, S12; FX-AURA-HAZE, FX-STROKE
- **Path:** `03 VFX\Development Studies\VFX production\Smoke occlusion envelopes around the contact point.md`
- **Gist:** Give smoke an occlusion envelope: where it may hide, when concealment peaks and when the target must be readable again; prefer rings with a clear centre to filled spheres.
- **Verdict:** APPLIED
- **Applies to:** K-05 smoke and dust, the haze at 14.05, the S12 haze; C4 §3, §5
- **How:** Envelopes: the stroke's smoke may peak after 19.40, behind and beside the opponent, and must open over the chest and guard by 19.55 so the collapse reads; at 14.05 nothing denser than the base haze sits between the lens and the palm; in S12 the haze may frame his silhouette but must thin around the helmet and blade so the retraction at 22.80 reads. Dust clears fast (owner rule), the haze is the one allowed long layer.
- **Check:** QA-CAM-10, QA-VFX-08, QA-VIS

## 14 Studio Production\Knowledge\Development\World design

### L01-0130 · S04, S05; C1, C2 crates
- **Path:** `14 Studio Production\Knowledge\Development\World design\Clutter clusters that leave movement and target silhouettes clear.md`
- **Gist:** Place clutter in purposeful clusters with open space between; quiet backgrounds behind engagement zones keep silhouettes readable.
- **Verdict:** APPLIED
- **Applies to:** VaderStage324 dressing (crates C1/C2, optional `Vader264Assets` debris, vents, panels)
- **How:** The corridor's centre lane (x within about ±3) stays empty: it carries Vader's path, the bolts, the leap and the throw. Crates C1/C2 are the cover clusters at x ±5.3 with the kneeling T1/T2; debris from `Vader264Assets` goes at the wall feet in two or three small clusters, never at TL (z 30–31, the landing and skid) or VS. The wall behind the clash (z 16–20) stays quiet so both silhouettes read.
- **Check:** QA-VIS, QA-ANI-13

### L01-0131 · S01, S04, S10, S12
- **Path:** `14 Studio Production\Knowledge\Development\World design\Landmark hierarchy from skyline to local doorway.md`
- **Gist:** Landmarks at several scales orient the viewer; protect a few dominant silhouettes and their viewing cones; atmosphere can hide them.
- **Verdict:** APPLIED
- **Applies to:** the hall's landmarks: the door and its cold spill (far), the bulkhead at z 17.2 (mid), the crates (local); C4 Atmosphere density
- **How:** The door spill is the corridor's skyline: it orients every axis shot (S01, S10a, S12) and backlights the defenders. Atmosphere density for haze depth must not wash it out when seen from Vader's end (S02, S04 look −z away from it, S10a toward it). The bulkhead frames S06/S07 as the mid landmark.
- **Check:** QA-VIS

### L01-0132 · S05, S06, S08
- **Path:** `14 Studio Production\Knowledge\Development\World design\Reserving camera space inside detailed architecture.md`
- **Gist:** Plan a camera-space envelope beside the walking space; detailed architecture can block views even when floors are open.
- **Verdict:** APPLIED
- **Applies to:** brief §4.2 camera-safe volume (x ±7.4, y 0.4–13.4, z −35…42.6); C1 §3; VaderStage324 dressing
- **How:** The camera envelope is declared before dressing: x within ±7.4 and y 0.4–13.4, minus the ribs, crossbeams (y 13.25), pipes, bulkhead pillars and crates. Optional dressing from `Vader264Assets` may not enter the −x lateral lanes used by S05 (lens about 5 off his left, waist height) or the S08 orbit (3–6 studs from the pair, low), and the S06 up-angle needs the ceiling above z 14–17 clear of pipes so T3's silhouette reads.
- **Check:** QA-CAM-04

### L01-0133 · global; S01, S12
- **Path:** `14 Studio Production\Knowledge\Development\World design\Streaming research under the complete-world preference.md`
- **Gist:** Treat the owner's no-void, complete-world preference as an acceptance rule; map content presence per viewpoint; cinematic stages need their own readiness.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderStage324 at O; brief §4.4 ("no sky visible")
- **How:** Every surface any lens sees must be finished: the dark end of the hall (z −36) behind Vader in S01/S10a/S12's deep views, the vestibule beyond the door crack, the ceiling in S06. No sky or void may show through a gap. The stage's own readiness gate precedes the camera lease, with the 1.00 s black hold as the cap.
- **Check:** QA-LIF-06, QA-VIS

## 13 Tools and Plugins\Plugin Training

### L01-0134 · B3–B7
- **Path:** `13 Tools and Plugins\Plugin Training\Eclipse R6 animation workflow.md`
- **Gist:** Eclipse workflow for R6: duplicate the real rig, beat sheet (intent, load, travel, contact, follow-through, recovery), block extremes first, owner crouch and kick rules with stated FPS.
- **Verdict:** APPLIED
- **Applies to:** C2/C3 phase tables (push, catch, flick, stroke, the leap); brief rule 10 (Eclipse for review)
- **How:** Each signature action gets the six-row beat sheet: for the stroke, intent (end it), load (two-handed wind-up 18.45–19.18), travel (none beyond the stamp), contact (19.30), follow-through (blade low across), recovery (to 19.80). Extremes are blocked first (`V_WINDUP`, `V_STROKE_END`); frame counts state 60 fps (the 7-frame stroke is 0.117 s). Eclipse is review only: values are typed into `VaderData324`.
- **Check:** QA-ANI-09, QA-VIS

### L01-0135 · global
- **Path:** `13 Tools and Plugins\Plugin Training\Eclipse cameras layers and export.md`
- **Gist:** Decide why the camera moves before using Eclipse; one runtime camera owner; editor layers, module exports and constructors are unverified contracts, never invent an API.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderDirector324 (the single camera writer); C1, C7
- **How:** No Eclipse export or invented call (`Eclipse.play` and the like) enters the runtime. The director is the only camera writer each frame; C1's keys are typed into `camera.shots`. Any Eclipse use is to preview a shot, recorded as such.
- **Check:** QA-CON-05, QA-CAM-03

### L01-0136 · K-07, K-08; QA-ANI-16
- **Path:** `13 Tools and Plugins\Plugin Training\Eclipse curves contacts and twitch diagnosis.md`
- **Gist:** Diagnose twitch at its first divergence (editor, export, runtime); keep a contact ledger with a sole diagnostic point; compare orientations, not raw Euler numbers.
- **Verdict:** APPLIED
- **Applies to:** C8 QA-ANI probes; the composer's evaluation
- **How:** A twitch is located at its first divergence between the spec data (keys), the composer's evaluated pose and the runtime frame. Plants are measured at a sole-corner diagnostic point (a rolling heel is not a slide). Rotation steps are geodesic angles between orientations, the basis of QA-ANI-01's 30°/frame rule.
- **Check:** QA-ANI-01, QA-ANI-05, QA-ANI-16

## 14 Studio Production\Studio Playbook

### L01-0137 · global; K-05
- **Path:** `09 Physics and Networking\Studio Playbook\Engineering and Physics\01 Combat contracts and legal state transitions.md`
- **Gist:** Describe each move's observable promise; a cinematic must not extend the damage window or add hits; commit points, half-open intervals and generation-safe cleanup.
- **Verdict:** CONSTRAINT
- **Applies to:** event firing in VaderDirector324/VaderFX324; DamageAt 19.30
- **How:** Events fire on half-open intervals: an event at t fires on the first frame whose interval [t_prev, t_now) contains it, exactly once, so the 4-frame hold at 19.30 cannot re-fire `stroke`. The cut adds no hit: one server consequence at 19.30. Late callbacks (asset loads) check the run's generation before acting.
- **Check:** QA-CON-01, QA-AUD-04, QA-LIF-03

### L01-0138 · B5, B6; K-01, K-03, K-04, K-06
- **Path:** `09 Physics and Networking\Studio Playbook\Engineering and Physics\03 Gravity impulses constraints and responsive motion.md`
- **Gist:** Pick the motion contract first (impulse, force, maintained velocity, visual arc); keep units explicit; v0y = √(2Gh), t_apex = v0y/G; check nonfinite values.
- **Verdict:** APPLIED
- **Applies to:** the leap (12.75 → KC at τ 13.35), the throw (14.65 → TL 15.00), T3's lift, T4/T5 flights; gCine 60; C3 §2
- **How:** All arcs are visual arcs in τ (no physics). The leap is fixed by locked times: T = 0.60 τ-s, 14.9 studs of +z travel (≈ 25 studs/s), take-off root y ≈ 3.05 and catch root y 3.2–3.75, which forces v0y ≈ 19 and an apex root ≈ 6.1 (C3 §2): the brief's "apex ≈ 4.5 above the floor" fits neither root nor feet and is best read as the hips, as C3 does. The same arithmetic shows the catch itself is low: at KC the opponent is falling at ≈ −17 studs/s with feet only 0.2–0.6 off the floor (see Open questions). Guard every solve against nonfinite values when s scales.
- **Check:** QA-ANI-14, QA-CAM-10, QA-ANI-10

### L01-0139 · —
- **Path:** `07 Game Design and Combat\Studio Playbook\Player Experience\01 Prove the ordinary fight is worth repeating.md`
- **Gist:** Judge whether an ordinary exchange gives a satisfying, readable, repeatable decision, using paired playtests and baselines rather than spectacle.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — ordinary-fight design, outside the cutscene.
- **Check:** —

## 14 Studio Production\Knowledge\Topics

### L01-0140 · —
- **Path:** `14 Studio Production\Knowledge\Topics\Animation and body mechanics.md`
- **Gist:** Navigation hub linking the support, weapon ownership, anticipation and arc concepts with deeper studies and reference cards.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — a hub; its concepts are applied at L01-0023, -0034, -0045 and -0048.
- **Check:** —

### L01-0141 · —
- **Path:** `14 Studio Production\Knowledge\Topics\Arena combat and counterplay.md`
- **Gist:** Navigation hub for startup, threat and confirmed-outcome concepts and combat reference cards.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — a hub; the confirmed-outcome concept is applied at L01-0029.
- **Check:** —

### L01-0142 · —
- **Path:** `14 Studio Production\Knowledge\Topics\Character identity and roster research.md`
- **Gist:** Navigation hub connecting heroes to dossiers, identity concepts and character reference cards.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — a hub; the Vader and Star Wars dossiers it routes to are ledgered in B08a.
- **Check:** —

### L01-0143 · S01, S02, S03, S12
- **Path:** `14 Studio Production\Knowledge\Topics\Cutscenes and cinematography.md`
- **Gist:** Hub: every shot should reveal action and return control coherently; routes to shot-purpose and camera-ownership concepts and 31 cinematic reference cards.
- **Verdict:** REFERENCE
- **Applies to:** C1, C6 reading routes for B1–B2
- **How:** Its useful routes for this cut are two reference cards: R019 *The Mimic Book III* (darkness, thresholds and restrained monster reveals) for S01–S02's withheld reveal (lights dying toward the lens, a threshold, sound before image), and R021 (cinematic faces, motivated light and material contrast) for S03's mask lit only by the blade. Both cards are ledgered with their studies in B08; the hub itself adds no values.
- **Check:** QA-VIS

### L01-0144 · —
- **Path:** `14 Studio Production\Knowledge\Topics\Maps and environmental composition.md`
- **Gist:** Navigation hub for modular kits, arena landmarks and map composition studies.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — its one relevant route (R019, darkness and thresholds) is carried by L01-0143.
- **Check:** —

### L01-0145 · —
- **Path:** `14 Studio Production\Knowledge\Topics\Modeling and materials.md`
- **Gist:** Navigation hub for silhouette, texel-density and smooth-model studies.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — a hub; its concepts are at L01-0043, -0047 and -0108.
- **Check:** —

### L01-0146 · —
- **Path:** `14 Studio Production\Knowledge\Topics\Performance and reliability.md`
- **Gist:** Navigation hub for performance budgets, cleanup and profiling studies.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — a hub; applied at L01-0037 and L01-0046.
- **Check:** —

### L01-0147 · —
- **Path:** `14 Studio Production\Knowledge\Topics\Production pipeline and constraints.md`
- **Gist:** Navigation hub for export contracts and evidence freshness.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — a hub; applied at L01-0033 and L01-0038.
- **Check:** —

### L01-0148 · —
- **Path:** `14 Studio Production\Knowledge\Topics\Reference study navigator.md`
- **Gist:** Navigation list of the 100 Quality Expansion reference cards (R001–R100), pointing to evidence-level and comparison guidance.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the cards it lists are ledgered individually in B08; the two relevant ones (R019, R021) are named at L01-0143.
- **Check:** —

### L01-0149 · —
- **Path:** `14 Studio Production\Knowledge\Topics\Research evidence and experiments.md`
- **Gist:** Navigation hub for evidence levels, controlled comparisons and study templates.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — a hub; applied at L01-0030 and L01-0032.
- **Check:** —

### L01-0150 · —
- **Path:** `14 Studio Production\Knowledge\Topics\UI and interaction design.md`
- **Gist:** Navigation hub for UI state, responsive HUD and the approved UI guide.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — no UI is designed in this cut.
- **Check:** —

### L01-0151 · —
- **Path:** `14 Studio Production\Knowledge\Topics\VFX and readable spectacle.md`
- **Gist:** Navigation hub for effect phases, screen occupancy, carrier choice and beam endpoints.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — a hub; its concepts are applied at L01-0025, -0028, -0031 and -0040.
- **Check:** —

## References

### L01-0152 · S02, S03, S08, S11, S12; B7
- **Path:** `91 Shared References\Reference Collections\Cutscene and VFX references.md`
- **Gist:** The owner's quality bar from eight sampled videos (Sukuna, Asta, Rell Seas, a camera-rig tutorial, JJS, Chromatic Opus, two packs) plus a shot, camera, post and VFX playbook.
- **Verdict:** APPLIED
- **Applies to:** C1, C4, C5 (B1–B2, B7, S12); brief §3.5
- **How:** Taken: Sukuna's one-colour world and its near-black "silhouette shot with only rim highlights" (5.03–5.23 s) for S02 and S12; Asta's lesson that darkness makes every glow read and its 0.3 s stillness before the hit, for the top of the wind-up before 19.18; layered hit stacks, flashes tinted and 2–3 frames long, shake only on impacts. Superseded here: the playbook's mesh shockwaves and Trail smears (brief rule 4), white Highlight impact frames (no Highlight on actors, no comic treatment), Bloom threshold 0.9 (brief ≥ 1.25), `AdjustSpeed` slow motion (the τ rate map) and the 18 s authored clock.
- **Check:** QA-VFX-01, QA-VFX-02, QA-VFX-04, QA-VIS

### L01-0153 · S10b, S12
- **Path:** `91 Shared References\Reference Collections\DC cinematic prompt package.md`
- **Gist:** Record of four DC prompt packages (Flash laps, Superman to space, Green Lantern corps, Batman and the Batmobile) with 30 preserved owner images.
- **Verdict:** REFERENCE
- **Applies to:** C1 S10b and S12 final composition; C6 §6 (M6)
- **How:** Viewed two of its owner images as stills. `27_Batman_Red_Sky_Silhouette.png`: a low-angle full-body silhouette standing over the frame on a dark structure, a deep red sky behind, the cape trailing as one dark shape, captioned with the owner's own word "aura". `29_Batman_Cape_Silhouette.png`: a figure framed by a huge dark cape against cold blue night. Image 27 is the owner's picture of "aura" and matches S12's intent: low lens, full silhouette, red light behind him, the cape read as a mass. The caption text is never reproduced in the cut.
- **Check:** QA-VIS

### L01-0154 · —
- **Path:** `91 Shared References\Reference Collections\Owner screenshots.md`
- **Gist:** Chronological gallery of every image the owner sent (2026-10-03 to 2026-10-10), uncaptioned.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — an uncaptioned gallery predating this work; the one image that binds animation (the crouch reference) is applied at L01-0062.
- **Check:** —

### L01-0155 · —
- **Path:** `91 Shared References\Reference Collections\VFX and animation deep dive index.md`
- **Gist:** Index to the VFX and animation deep dives, the tutorial catalog, the earlier reference library and the DC prompts, with their verification scope.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — an index; each item it lists has its own entry (L01-0152, -0153, -0156, -0157, -0160).
- **Check:** —

### L01-0156 · B3, B7; FX-BOLT, FX-BLADE
- **Path:** `91 Shared References\Reference Collections\VFX and animation tutorial catalog.md`
- **Gist:** Catalogue of twenty downloaded VFX, camera and animation tutorials with sampled-frame studies (particles, beams, flipbooks, Forge, timing, weight, foot contact).
- **Verdict:** REFERENCE
- **Applies to:** C2 (the stroke, the walk), C4 (blade and bolt Beams)
- **How:** Four entries suit this cut (catalogue descriptions only; not viewed for this ledger): "Animating HEAVY Weight" (`ZYKAMCZq2UI`) for the stroke's effort read as preparation and recovery rather than slowness; "Roblox VFX Beams Tutorial" (`exWx1kYy0P0`) for keeping the bolt and blade connections legible before endpoint flares; "Timing, Artistic Principles of VFX" (`WLMVpcK0WvA`) for short on-screen effect time; "NO SLIPPERY FEET" (`HGNEfE_ZD3Y`) for the walk's plants.
- **Check:** QA-VIS

### L01-0157 · FX-PUSH, FX-CATCH, FX-DEFLECT, FX-STROKE
- **Path:** `91 Shared References\Reference Collections\VFX and cinematic research library.md`
- **Gist:** The three owner-liked clips (purple burst, red/black strike, red radial detonation) studied as gather, release, wake, ring and fast clear-out, plus eight tutorials and engine facts.
- **Verdict:** APPLIED
- **Applies to:** C4 Force effects and the K-05 stack; QA-VFX-07; owner preference 2026-10-14
- **How:** The red/black clips are the owner's taste the brief cites (M6): dark pieces keeping direction through a bright centre, brief releases, quick clear-out. Two lines bind this cut. "Do not interpret the palette as literal blood": red stays light and energy (blade, strobes), sparks at K-05 are orange-yellow (QA-VFX-07). "A red/black shape that works on gray may vanish against a dark wall": the dark, low-alpha Force ripples (pin, push, catch) live in a near-black hall, so each needs a lighter edge or red-lit rim to read; C4's `forceEdge` ring (a faint light edge beside the dark band) is that fix and must survive look-dev at G1.
- **Check:** QA-VFX-07, QA-VIS

### L01-0158 · S09, S10, S12
- **Path:** `91 Shared References\Reference Collections\Wydkendrixk cinematic reference.md`
- **Gist:** Sampled study of the owner's Roblox cinematic clip: motivated camera, changing shot size, silhouettes, parallax, preparation before release and time for consequences; avoid its smoke-covered contacts.
- **Verdict:** APPLIED
- **Applies to:** C1 shot-size progression; B6 (the quiet reset), B7
- **How:** The clip's structure maps onto the second half: a quieter grounded reset before the final escalation (B6: the opponent rises while he walks, 15.30–18.40) makes the stroke larger; changing shot sizes (S09 closer, S10b frontal close, S11 medium-wide, S12 wide) keep the eye working; consequences get time (S12's 4.8 s). Its faults are named to avoid: smoke over contacts (K-05 envelope, L01-0129) and peak flashes that erase detail (the warm-red flash at 19.30 is ≥ 0.75 transparent).
- **Check:** QA-VFX-02, QA-CAM-10, QA-VIS

## UI

### L01-0159 · —
- **Path:** `11 UI and UX\SMASH UI\UI direction - Inked Steel.md`
- **Gist:** The owner-approved UI skin: machined gunmetal and bevelled gold under comic ink outlines, soft shadows, halftone in shadows, Bangers only for big callouts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — the cut shows only letterbox and plain-white subtitles; no Inked Steel element appears (and no comic treatment, brief rule 8).
- **Check:** —

## Workflows

### L01-0160 · B3, B6, B7; K-05
- **Path:** `02 R6 Animation\Production Guides\Animation deep dive.md`
- **Gist:** Long guide: name visible causes, fix the rig contract, block poses before curves, contact phases, transitions, jumps and landings, fast contact-driven combat, reactions, camera as action, Inspect-Fix-Test-Improve-Report.
- **Verdict:** APPLIED
- **Applies to:** C2 §5 (walk, stroke), C3 §2 (K-05 reaction, landing at TL)
- **How:** Three sections bind values. Locomotion: when stride and cadence disagree with travel, "a larger stride or a different gait may be the better solution", and a heavy character's torso settles visibly after each placement, which is Vader's walk (settle on every plant at 0.75 s). Combat: a weapon needs a grip contract and a path contract, and a long blade magnifies wrist error at the tip (L01-0034, -0048). Reactions: the response follows the force direction, so the opponent's K-05 reaction drives down and back along the stroke (−y, +z), never sideways.
- **Check:** QA-ANI-05, QA-ANI-18, QA-VIS

### L01-0161 · global
- **Path:** `02 R6 Animation\Production Guides\Animation quality workflow.md`
- **Gist:** The owner's Inspect, Fix, Test, Improve, Report workflow and defect list (foot sliding, snapping, transitions, hit reactions, clipping), plus the warning that reading it never authorizes edits and animation199 stays reverted.
- **Verdict:** CONSTRAINT
- **Applies to:** Phase C process; brief §12 report format
- **How:** Phase C follows Inspect → Fix → Test → Improve → Report, and the final owner report uses FIXED • IMPROVED • TESTED • FOUND • NEXT. The defect list is the QA-ANI set (sliding QA-ANI-05, snapping QA-ANI-01/16, hit reactions QA-ANI-18, clipping QA-ANI-12/13). Reading it authorizes nothing outside the cut; no live locomotion is changed, and animation199 stays reverted.
- **Check:** QA-ANI-01, QA-ANI-05, QA-ANI-12

### L01-0162 · B1–B7; global
- **Path:** `01 Cutscenes\Production Guides\Cinematic master prompt.md`
- **Gist:** Reusable direction prompt: task card, reference study, a sequence plan with three scale levels and a quiet beat before the biggest release, per-shot contracts, choreography before effects, causal VFX, restrained light, event-synced audio, safe integration, honest reporting.
- **Verdict:** APPLIED
- **Applies to:** brief §3, C1 §3, C4 §7 (post), C5
- **How:** Its structure is the brief's (one signature moment: the catch; a quiet beat before the biggest release: B6's walk before the stroke; three scale levels: the mask, the full-body pair, the corridor). Two technical lines matter most for the dark hall. "Global colour correction also affects effect colours; saturation −1 does not preserve coloured Neon": GRADE-PRESSURE and the Force pulses must stay modest (C4 uses saturation −0.04·prox and ≤ −0.15 per pulse) or the blade's red dies with the world. "BlurEffect is Gaussian, not directional": the push's Blur pulse can only soften; the visible wave must be particles. Shake starts at 0.5–1.25°.
- **Check:** QA-VIS, QA-CAM-08, QA-VFX-04

### L01-0163 · FX-MUZZLE, FX-BOLT, FX-AURA-RIM; B4
- **Path:** `14 Studio Production\Workflows\Compliance\rules_E_research.md`
- **Gist:** 160 distilled rules (E-001…E-160) from the Intensive Research, Deep Archive and Quality Expansion slices: ANIM, VFX, CAMERA, TIMING, LIGHT, CLEANUP, with checks and hero flags.
- **Verdict:** APPLIED
- **Applies to:** C3 (T3 pin), C4 (muzzle, bolts, rims, dark effects), C2 (two-handed grip)
- **How:** Rules that bind this cut: E-081 (from the Stormtrooper study) blaster fire is muzzle light inside the barrel, a narrow bolt, an impact and brief smoke, and never lights the whole space; E-082 dark effects need a lit rim; E-139 dark silhouettes get a narrow motivated rim, never a Highlight; E-140 every highlight has a visible source; E-143 dark scenes keep the floor plane readable; E-029 a telekinetic object starts moving on the key of a specific hand gesture and then holds a palm-relative offset, which is T3's lift (10.55, after the 10.30 raise) and the opponent's hang; E-012 both hands stay on a two-handed grip through the stroke.
- **Check:** QA-ANI-18, QA-ANI-12, QA-VFX-04, QA-VIS

### L01-0164 · K-01; S08, S09
- **Path:** `01 Cutscenes\Production Guides\Gojo makeover - director prompt.md`
- **Gist:** Gojo kit and Unlimited Void brief: JJK references, ma pauses, panel rhythm, impact frames, geometric effects, a 38 s ultimate, plus engineering lessons (no runtime fidelity writes, no mid-line comments).
- **Verdict:** APPLIED
- **Applies to:** K-01 (the Force catch), C5 catch treatment; QA-CON-05
- **How:** Gojo's Infinity is the vault's precedent for our clash: the attacker's strike stops dead, the attacker is frozen with a micro-tremble, the sound cuts to near-silence on the stop, and a ripple marks the stop point. K-01 takes exactly that grammar (hold 3, the strain tremor kept slow, C2/C3 use ≈ 3 Hz, the dark ring at the palm, a sound drop) and not its manga panels or impact frames (no comic treatment). Its engineering lessons bind C7: never write CollisionFidelity/RenderFidelity at runtime, never put a `--` comment mid-line.
- **Check:** QA-CON-05, QA-ANI-19, QA-AUD-04

### L01-0165 · K-01, K-05; B5
- **Path:** `01 Cutscenes\Production Guides\Spider-Man cutscene prompt.md`
- **Gist:** Older 32 s Web of Manhattan brief: one coherent location, named anchors, web states, a half-speed approach mapped across all layers, one kick payoff at 22.70, honest acceptance.
- **Verdict:** REFERENCE
- **Applies to:** C3 §1, §6 (target bounds), B5 slow motion
- **How:** Two of its lines carry over. "Adapt contact positions to measured target bounds" is the KC(s)/VS solve. "They do not float or fall in slow motion for ten seconds while the hero completes unrelated actions" limits the opponent's air time: the slow window is 1.05 s real and the hang after the catch 0.55 s (14.10–14.65), both short enough.
- **Check:** QA-ANI-10

### L01-0166 · global
- **Path:** `01 Cutscenes\Production Guides\Spider-Man makeover - director prompt.md`
- **Gist:** Spider-Man 316–319 makeover: elastic web system, kit, and the v319 cinematic as planned and built, with a measured review log and paid-for lessons (fidelity writes, inline comments, white, doubles' visibility).
- **Verdict:** CONSTRAINT
- **Applies to:** VaderDirector324, VaderStage324, VaderFX324; C7
- **How:** Four paid-for lessons bind Phase C: no runtime writes to plugin-only properties (CollisionFidelity, RenderFidelity); no mid-line `--` comments; key lights peak about 2 with Bloom threshold ≥ 1.25 (brief §9.8); the doubles keep the live character's visibility, so the opponent's double shows no second head under a costume head, and Vader's double hides its costume saber only through the 310 filter.
- **Check:** QA-CON-05, QA-VFX-04, QA-VIS

### L01-0167 · B7; S11, S12
- **Path:** `01 Cutscenes\Production Guides\Sukuna ultimate - director prompt.md`
- **Gist:** Sukuna's Malevolent Shrine brief: stillness against destruction, ma before the release, a splash-page wide, the longest hold before Fuga, about 18 s long with one damage event.
- **Verdict:** REFERENCE
- **Applies to:** C2 (the wind-up hold), C5 (silence before the stroke), C1 S12
- **How:** Imitate its direction, not its surface: stillness against violence (Vader still while bolts fly), silence before the big beat (the hush before 19.30), and "the bigger the action, the longer the anticipation", which is why the stroke's wind-up is the cut's longest held anticipation (18.45–19.18). Its imagery (blood pool, skulls) and manga panels are excluded by the no-gore and no-comic rules.
- **Check:** QA-AUD-03, QA-VIS

### L01-0168 · global (all QA ids)
- **Path:** `14 Studio Production\Workflows\VFX and animation compliance checklist.md`
- **Gist:** The authoritative 190-id cutscene pass/fail list (O-01…O-14, ANIM, TIMING, CAMERA, VFX, LIGHT, CLEANUP, PROCESS) with AUTO checks and a superseded-rules table.
- **Verdict:** CONSTRAINT
- **Applies to:** every chapter; C8 (audit table); Appendix A below maps each id
- **How:** C8's audit records every id as pass, fail or not run. Five ids are superseded for this cut (O-09/TIMING-01's 40 s by the 2026-10-19 direction rule, O-14/ANIM-39's Loco190 by Movement pack 322, VFX-14's weapon trails by SaberTrailPolicy133). Five conflict with locked brief values and go to the lead: TIMING-04 (slow motion ≤ 1 s; ours is 1.05 s), ANIM-15 (blade contact −0.02…+0.10 vs K-05's ≤ 0.2/0.25), CAMERA-09 (no cut within 3 frames of a contact: S09 cuts 3 frames after K-01 at 60 fps, 1.5 at 30), CAMERA-23 ("no black screen" vs the 24.30–24.60 cover) and CAMERA-02 (aim ≤ 4°/frame at 30 fps vs QA-CAM-02's 6°/frame). ANIM-21 (no 9–17 Hz tremor) is met by C2/C3's ≈ 3 Hz strain tremor.
- **Check:** all QA ids (Appendix A)

## Appendix A — compliance checklist ids mapped to this cut

Each of the 190 ids of `14 Studio Production/Workflows/VFX and animation compliance checklist.md` → the brief's QA id that checks it, or its status. "Review" means a QA-VIS item; "n/a" means the cut has no such element; "flag" means an open question below.

| Section | Mapping |
|---|---|
| Owner | O-01, O-02 → QA-VFX-01 · O-03 → QA-ANI-08/09 · O-04 n/a (no kicks) · O-05 → C8 audit table · O-06 n/a (Green Lantern) · O-07 → QA-ANI-01/05/16 + review · O-08 → QA-VIS receipts · O-09 SUPERSEDED (25.00 s, brief §3.4) · O-10 → QA-FPS-02 (flag: TIMING-04) · O-11 → QA-CON-05 · O-12 → QA-AUD-02 + letterbox · O-13 → QA-VFX-02/04/06 · O-14 SUPERSEDED in part (Loco190 → pack 322); rest → QA-CON-05 |
| ANIM | 01 QA-ANI-01 · 02 QA-ANI-16 · 03 QA-ANI-03 · 04 QA-ANI-16 · 05 QA-ANI-05 · 06, 07 QA-ANI-07 · 08 QA-ANI-01 + QA-CAM-01 · 09 QA-ANI-05 · 10 QA-ANI-08 · 11 QA-ANI-09 · 12, 13 n/a (no kicks) · 14 review (stroke line of action) · 15 QA-ANI-10 (flag) · 16 QA-ANI-18 · 17, 18, 19 QA-ANI-12 · 20 QA-ANI-14 · 21 QA-ANI-19 (tremor ≈ 3 Hz) · 22 review (V_FINAL 20.20–24.30 held) · 23, 24 QA-CON-05 · 25 brief §7.3 + C2/C3 ledgers · 26, 27 review · 28 QA-ANI-10 · 29 QA-ANI-12/14 · 30 QA-ANI-05 (one root writer) · 31 n/a (no combos; deflections vary) · 32 QA-ANI-14 · 33 review · 34 QA-ANI-19 + QA-CAM-10 · 35 QA-ANI-18 · 36 n/a · 37 QA-ANI-05 (K-11) + review · 38 QA-ANI-05 · 39 SUPERSEDED (pack 322; still never edited, QA-CON-05) · 40 n/a (no AnimationTracks, QA-CON-05) · 41 n/a (no Blender bake) · 42 L01-0051 witness · 43 review |
| TIMING | 01 SUPERSEDED (25.00 s) · 02 QA-CON-01 · 03 QA-FPS-02 (hold 4 at 60 fps = 2 at 30; full-speed stroke) · 04 QA-FPS-02 (flag) · 05 review (flag: 12.05–12.25 cluster) · 06 C2 phase tables + review · 07 review (no dead holds) · 08 QA-AUD-02 · 09 review · 10 QA-AUD-03 · 11 QA-CON-02 · 12 QA-FPS-01/03 · 13, 14 QA-FPS-02 · 15 QA-VFX-02 · 16 QA-AUD-04 · 17, 18 brief §3.2 · 19 QA-CAM-11 (ignition) · 20 QA-CON-05 |
| CAMERA | 01 QA-CAM-04 · 02 QA-CAM-02 (flag) + QA-CAM-07 · 03 QA-CAM-03 · 04 QA-CAM-06 · 05 QA-CAM-01 · 06 QA-CAM-03 · 07, 15 QA-CAM-08 · 08 review (S08 partial arc) · 09 QA-CAM-01 (flag) · 10, 11 review · 12 C1 §3 · 13 QA-CAM-04 (H space) · 14 QA-LIF-05 · 16, 17, 18 review · 19, 20 QA-CAM-10 · 21 QA-CAM-05 · 22 review (S12 designed first) · 23 QA-LIF-02 (flag) · 24 review (diagnostic camera) · 25 QA-CAM-10 (stroke plane > 20° off edge-on) · 26 QA-LIF-05 · 27 review (no void, L01-0133) · 28 QA-CAM-01 |
| VFX | 01, 11, 16 QA-VFX-01 · 02, 04 review · 03 C4 layer tables · 05 QA-VFX-02 · 06 review (origins at palm, hilt, muzzle) · 07, 24, 29 QA-VFX-07 · 08 review (K-05 stack) · 09 QA-VFX-03 · 10, 31 QA-VFX-08 · 12, 28 QA-VFX-05 · 13 n/a (no lightning) · 14 SUPERSEDED (SaberTrailPolicy133) · 15 QA-VFX-01 · 17, 18 review (rings; head-led bolts) · 19 QA-LIF-04 · 20, 22 QA-CAM-10 · 21, 23, 25, 26, 27 review · 30 n/a (no afterimages) · 32, 33 n/a · 34, 41 QA-CAM-11 · 35, 36, 37, 38, 39, 40 review · 42 review (blade flicker vs strobe rhythm distinct) · 43 QA-CON-05 · 44 review (M6) |
| LIGHT | 01 QA-VFX-02/06 · 02 QA-VFX-06 · 03 review (no Highlight on actors) · 04 C4 §4 + review · 05 QA-VFX-04 · 06, 09 QA-LIF-02 · 07, 10 review · 08 QA-VFX-02 + the luminance-probe proposal (L01-0124) |
| CLEANUP | 01 QA-VFX-05 (residual haze to 24.30 is the declared aftermath) · 02, 05, 09, 18 QA-LIF-03 · 03, 12 QA-VFX-05 · 04 n/a (no trails, no relocation) · 06 n/a (no pooling) · 07 QA-LIF-05 · 08, 11 QA-LIF-02 · 10 QA-LIF-04 · 13 QA-LIF-06 · 14 QA-VFX-04 (low tier) · 15 brief §9.8 · 16 n/a (no tracks) · 17 QA-LIF-01 (FX carriers non-colliding) · 19 QA-CON-04 (doubles at O; real actors unmoved) |
| PROCESS | 01, 02, 05, 10 QA-VIS · 03 brief §9.9 · 04, 06, 07 brief §12 (build log, report, vault record) · 08 brief §1.1 (original cut) · 09 brief §1.2 · 11 C4 tables · 12 C6 |

## Verdict counts

| Verdict | Count | Reason codes |
|---|---|---|
| APPLIED | 85 | — |
| CONSTRAINT | 21 | — |
| REFERENCE | 12 | — |
| SUPERSEDED | 0 | — |
| NOT-APPLICABLE | 50 | NA-RECORD 20 · NA-GAMEPLAY 18 · NA-UI 5 · NA-BLENDER 4 · NA-DUPLICATE 2 · NA-OTHER-HERO 1 |
| **Total** | **168** | equals the 168 lines of `batch_01.txt`, same order (checked at 50, 95 and 168 entries) |

## Proposals made in this ledger

| Entry | Proposal |
|---|---|
| L01-0006 | Proposal for C8: add a long-prop target (Poseidon) to Play session A and include the prop's bounds in QA-ANI-12's blade probe. |
| L01-0051 | Proposal for C8: a five-pose rig witness (neutral, right arm up, left arm up, head left, a 2-stud planted step, plus the hilt and a wrist flick) run on `vader` and `t1` before body authoring. |
| L01-0061 | Proposal for C3: keep every trooper blaster welded to its hand for the whole cut (no prop handoff during the pin, push and wall hits). |
| L01-0124 | Proposal for C8: a frame-mean luminance probe on S03 and S10b that fails if successive extremes differ by ≥ 10 % more than 3 times per second (blade flicker in mask close-ups). |

## Open questions for the lead

1. **K-01 reads as nearly grounded.** With gCine 60, T = 0.60 τ-s and KC root y 3.2 (C3 raises it to 3.75, the top of F ± 0.6), the opponent is caught falling at about −17 studs/s with feet 0.2–0.6 above the floor. "Stopped dead in mid-air" may read as "stopped while landing" from S08's low lens. Default: keep C3's 3.75 and let C1's low lens and the trailing legs sell the air gap; if the G1 still reads grounded, the lead may allow KC y up to ≈ 4.6 (feet ≈ 1.5 up), which needs a later apex or a shorter z travel, both outside the locked tolerances. (L01-0138)
2. **TIMING-04: slow motion totals 1.05 s** (12.85–13.90) against the checklist's ≤ 1 s. Default: keep the locked rate map; the checklist's limit is a distilled guideline and the time actually lost (real − τ) is 0.70 s. Trimming the ramp-out end to 13.85 would comply but moves a locked event. (L01-0168)
3. **ANIM-15 vs K-05 tolerance.** The checklist wants the striking edge between 0.02 inside and 0.10 outside the surface; the brief allows ≤ 0.2 at contact and ≤ 0.25 penetration. Default: the brief's tolerance stays the QA-ANI-10 pass threshold; C2/C3 author to the checklist band as the target. (L01-0168)
4. **CAMERA-09 at 30 fps.** The S08 → S09 cut at 14.10 is 3 frames after K-01 at 60 fps but 1.5 at 30 fps. Default: the brief's frame grid is 60 fps, so it passes; C1's "same side, same height" continuation already keeps the catch readable across the cut. (L01-0088)
5. **CAMERA-23 "no black screen" vs the cover at 24.30–24.60.** Default: keep the cover; the black is the scene's own ending (the dark returns, brief §3.1) and lasts at most 0.30 s before the fade-up, after the final image has played for 4.1 s. (L01-0168)
6. **TIMING-05 cluster at 12.05–12.25** (T4 wall, T5 wall, T3 drop, the opponent's charge). Default: count the wall hits and T3's out-of-focus drop as one "push consequence" group; the charge is the next action. If review finds it crammed, move T3drop to 12.10 (inside its F ± 0.10) so it joins the wall hits. (L01-0168)
7. **Kill switch flipped after server load.** The `-- 324y` config block runs at load, while `VaderDirector324.new` reads the attribute live. If the owner sets `Vader324 = false` after the server has loaded the 324 timing (25 s, DamageAt 19.30), v264 would play on 324 timing. Default: C7 states that the switch must be set before the server starts (or the config re-reads it per cast), and QA-LIF-07 tests it that way. (L01-0118)
8. **Texture ids from the MVP 314 set** (flare, ring, dust, spark, wisp, ray: existing uploads) are not in the brief's allow-list (`VFXTextures181` and the named banks). Default: do not use them unless the lead adds them to the allow-list; C4's ids from 181/165 are enough. (L01-0003)
9. **HeavyImpact shake at 19.30.** The server damage may fire the shoulder camera's HeavyImpact shake on a client that still has our lease. Default: C7 verifies in the live `CityShoulderCamera` source that shake is ignored while `Cinematic101Active` is set; if not, the director absorbs it (no edit to the camera script). (L01-0002)

