---
title: "Battle Beast Ultimate 324 — Ledger 01 (core knowledge and project records)"
tags: [battle-beast, ultimate, cutscene, phase-b, ledger, update-324]
date: 2026-10-24
status: phase-b-ledger
implementation: false
---

# Ledger 01 — Core knowledge and project records (batch B01)

Related: [00 Master brief](../00%20Master%20brief.md) · [01 Chapter plan](../01%20Chapter%20plan.md) · [02 Note ledger plan](../02%20Note%20ledger%20plan.md) · [batch list](../ledger_batches/batch_01.txt) · precedent [323 ledger 01](../../Spider-Man%20Ultimate%20323/ledgers/ledger_01.md)

One entry per path in `ledger_batches/batch_01.txt` (168 paths; all present on disk under their listed names, none needed resolving), in batch order, grouped by folder. Fields, verdicts and reason codes follow the ledger plan §2. Ids are the master brief's (S00–S09 with C1's S04b/S08a/S08b, B0–B9, K-01…K-12, FX-*, QA-*) plus the C8 additions (QA-CAM-11, QA-VFX-08/09, QA-ACC-01…08, QA-NET-01/02, QA-DMG-01, QA-PERF-01, QA-VIS-01…04). Audio cues are named by C5's `Q.Beast324` rows and brief §8.3 event names (C5 uses no AU- ids). Read before writing: `99 Vault Administration/Rules/INDEX.md`, `99 Vault Administration/Rules/Owner preferences.md`, the whole master brief, the chapter plan, the ledger plan, and the C1–C8 headings plus the sections cited below. Every note was opened and its body read in full for this ledger (the long workflow notes included); the generated "Reference connections" link lists at the foot of the Concepts and Topics notes were skimmed as lists. The 323 ledger was used only to cross-check gists. No Studio calls, no web, no media opened: no entry claims viewing frames. "Proposal for Cn" marks a change the brief and chapters have not made; reconciliation decides (brief §11.4).

**Counts:** 168 entries · APPLIED 80 · CONSTRAINT 22 · REFERENCE 18 · SUPERSEDED 0 · NOT-APPLICABLE 48. Appendix A maps all 190 compliance-checklist ids and the 16 master-prompt sections. Verdict counts by reason code and the open questions are at the end.

## Game

### L01-0001 · S01, S03, S05, S06, S07, S09; K-01, K-03, K-06, K-07
- **Path:** `02 R6 Animation\SMASH Production\Animations 323.md`
- **Gist:** Purchased hit, tactical, movement and fist packs are baked into data modules and played through the game's pose pipeline; Battle Beast's welded-mace grip was fixed in 324s/324w.
- **Verdict:** APPLIED
- **Applies to:** S03 (sprint 3.40–5.85), S05–S06 (K-06 reaction), S06–S09 (TG_DOWN); K-01 (mace head plant), K-03; BeastChoreography324 clip loader; BeastDirector324 dress; C2, C3, C7
- **How:** The sprint legs are `LocoPack322/Run2` (33 keys, 0.55 s cycle, starting at the right-foot contact) and the foe's K-06 reaction and crater lie come from `HitPack323` Heavy/Middle/Downed (bakes within 0.022° of engine playback, decoded once at `new()`, never uploaded). The 324w pass fixes the mace at `A.MACE324.hold` (shaft forward-up 30° out of the right fist on `MaceGrip135F`): that is the geometry C2 §6 must use for the three-point landing on the mace head at 1.43. The double must not inherit `Anim323`'s live arm-clearing correction (cinematic bodies are excluded via `CinematicUntil`). Pack hits play upper-body-only on airborne victims, which matches the foe being airborne at K-06.
- **Check:** QA-ANI-01, QA-ANI-05, QA-ANI-13, QA-CON-05 (Anim323/LocoPack322 bytes unchanged)

### L01-0002 · global
- **Path:** `07 Game Design and Combat\SMASH Systems\Camera and controls.md`
- **Gist:** The over-the-shoulder gameplay camera (pitch −8°, zoom 6.5–11.5) adds shake on FX HeavyImpact; HitFeedback198 draws crosshair strokes on server damage confirmations.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastDirector324 lease (`CameraLease324`, brief §9.7); K-06 DamageAt 9.30; C7 §5.3, C8
- **How:** The director saves and restores exactly what CityShoulderCamera expects (CameraType, Subject, CFrame, FOV, MouseBehavior) at 17.80, so gameplay resumes without a snap. The server damage at 9.30 sends a Damage confirmation and possibly a HeavyImpact; the note says cinematics suppress the crosshair marker but is silent on the shake path, so C7 must confirm the shoulder camera's shake stands down while `Cinematic101Active` is set, or the boom gets a foreign shake.
- **Check:** QA-LIF-02, QA-LIF-05, QA-CAM-08, QA-DMG-01

### L01-0003 · S01, S05, S06, S07; FX-LAND1, FX-CLASH, FX-BOOM, FX-LAND2
- **Path:** `01 Cutscenes\SMASH Production\MVP cutscene.md`
- **Gist:** The 314 MVP scene rebuilt every mesh effect as particles, beams and flipbooks, pinned landing soles with IK, and logged engine quirks and still-frame receipts.
- **Verdict:** APPLIED
- **Applies to:** FX-LAND1 (1.43), FX-LAND2 (10.70), FX-CLASH/FX-BOOM ring stacks; K-01, K-08; BeastFX324; C2, C4, C8
- **How:** Three engine facts go into BeastFX324: Beam/Trail textures run down the image's vertical axis (top at Attachment0); a Beam at Brightness 0 still draws (hide with `Enabled`/`Transparency`); Trails do not render in the Edit harness (C8 reviews any trail in Play only). Its landing method (soles pinned, two-leg IK, head and arms trailing the root by 1–2 frames) models BB_FERAL_LAND at 1.43 and 10.70, and "flat rings never hang over an edge" fits FX-LAND1 on the mound flank. Its hit-stop that keeps camera and VFX running is superseded by brief §8.2.
- **Check:** QA-ANI-05, QA-ANI-07, QA-VFX-01, QA-VIS-02

### L01-0004 · global; K-06
- **Path:** `01 Cutscenes\SMASH Production\Ultimates and cutscenes system.md`
- **Gist:** The server owns charge, targeting and one damage application at DamageAt; each hero has a client director in the V132 table; scenes abort when the arena changes.
- **Verdict:** CONSTRAINT
- **Applies to:** K-06 (9.30); UltimateConfig101, UltimateClient101 (`V132N.BattleBeast`), BeastDirector324, BeastUltPreview324; C7 §5.9, §8; C8
- **How:** The cut keeps this contract: one server damage at DamageAt = ImpactAt = 9.30 to enemies not already in a cinematic, with `Timing = nil` replacing the old 18-s authored map, and a full restore whenever the server aborts ("Arena changed"), which QA-LIF-03 exercises at 1.0, 6.5, 8.99, 9.31 and 13.0. QAUlt188's headless Edit run is the ancestor of BeastUltPreview324.
- **Check:** QA-CON-01, QA-CON-04, QA-LIF-03, QA-DMG-01

## Heroes

### L01-0005 · —
- **Path:** `04 Characters and Pop Culture\SMASH Roster\Anime.md`
- **Gist:** Index of the 28 anime heroes with franchise, role text and whether each has a cinematic ultimate.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — a roster list; any of these can be the target, which brief §3.3 and C3's scale rules cover generically.
- **Check:** —

### L01-0006 · S02, S06, S09
- **Path:** `04 Characters and Pop Culture\SMASH Roster\Poseidon.md`
- **Gist:** Poseidon's record: a mythology hero with trident, tidal and maelstrom moves, standard speed and no cinematic ultimate.
- **Verdict:** REFERENCE
- **Applies to:** S02 apex (non-flier target), S06–S09 (target with a held prop); C3 §1.1; C8 target list
- **How:** A representative non-flier target with a large held prop: C3's "top of a leap" apex must read for a hero without flight, and the director's hide-held-weapons dress must keep his trident out of the crater floor at K-07. Proposal for C8: add a prop-holding non-flier (Poseidon or Aquaman) beside Thragg in Session A's target list.
- **Check:** QA-ANI-13, QA-VIS-02

## History

### L01-0007 · —
- **Path:** `99 Vault Administration\History\2026-10-16 - Cinematic and AI VFX Atlas first session.md`
- **Gist:** Log of the atlas campaign's first session: 40 cutscene studies, 40 VFX/AI studies, 11 saved videos sampled at 185 timestamps, an offline validator experiment.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — a session log; its studies are ledgered in B02/B03 and its evidence-scope wording is already brief rule 9.
- **Check:** —

### L01-0008 · —
- **Path:** `99 Vault Administration\History\2026-10-16 - Cinematic atlas motion and AI authoring experiments.md`
- **Gist:** Log of 39 more atlas studies, dense sampled frames, an isolated Blender experiment and a corrected hand-release comparison.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — session record; the hand-release lesson itself is applied at L01-0061 for the mace release at 1.80.
- **Check:** —

### L01-0009 · —
- **Path:** `99 Vault Administration\History\2026-10-16 - Cinematic intent and VFX appearance research.md`
- **Gist:** Log of 23 studies on cinematic intent and VFX appearance with new source evidence and acting and width experiments.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — a session pointer with counts only; the studies themselves are in B02.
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
- **Gist:** Log of the doubled non-mesh pass: recipes, engine studies, sampled visual studies, an offline experiment and a cumulative audit.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — the recipes (R6 clocks, event authority, contact geometry) are ledgered in B03; this is the count log.
- **Check:** —

### L01-0012 · —
- **Path:** `99 Vault Administration\History\2026-10-16 - Non-mesh VFX production research.md`
- **Gist:** Log of the first non-mesh pass: six recipes, seven engine studies, five visual studies and a timing and ownership experiment.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — process log; the cancellation contract it mentions reaches this cut through L01-0046 and C7's teardown.
- **Check:** —

### L01-0013 · —
- **Path:** `99 Vault Administration\History\2026-10-16 - Performance and motion sampling research.md`
- **Gist:** Log of 22 notes including a failed dense Euler bake, its continuity-aware fix and a random-sampling blind spot.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — record only; the Euler and sampling lessons are applied via L01-0066 and L01-0090.
- **Check:** —

### L01-0014 · —
- **Path:** `99 Vault Administration\History\2026-10-16 - Support contact and phase timing research.md`
- **Gist:** Log of 21 notes exposing reach, surface-contact, foot-placement, subframe-bake and flipbook-clock limits.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — record only; the flipbook-clock limit reaches FX-SLOW through L01-0127.
- **Check:** —

### L01-0015 · global
- **Path:** `99 Vault Administration\History\2026-10-17 - Encyclopedia and motion research expansion.md`
- **Gist:** Record of the encyclopedia and motion atlas expansion; it states the newer non-mesh-only VFX rule and the R6 tucked-crouch standard outrank older generic advice.
- **Verdict:** CONSTRAINT
- **Applies to:** global; C2 §8, C4 §1.1; brief §11.2
- **How:** Its precedence sentence governs every older B01 note: where a note suggests mesh carriers or forbids torso-leg overlap, the 2026-10-17 non-mesh rule and the tucked-thigh crouch (BB_FERAL_LAND, BB_LOAD, the braced roar) win. Deliberate thigh-into-torso overlap is one actor's own parts and is outside QA-ANI-12's inter-actor check.
- **Check:** QA-VFX-01, QA-ANI-08, QA-ANI-09

## 14 Studio Production\Agents

### L01-0016 · global; K-01…K-12
- **Path:** `14 Studio Production\Agents\Animation and Rigging Specialist.md`
- **Gist:** Animator profile: contact ledger first, compare constrained, baked and imported motion with a witness, keep deliberate snap, record tool versions and review at normal speed.
- **Verdict:** APPLIED
- **Applies to:** K-01…K-12 (brief §7.3, C3 §3); BeastData324 `cons`; C2 §0, §8; C8 §7
- **How:** The brief's contact ledger is this profile's step 2 made concrete: every support interval (K-01 mace head and soles 1.43–1.80, K-03 sprint plants ≥ 3 frames, K-08, K-09…K-12) has a start, an end and a tolerance before any pose is polished. Step 3's three-way comparison maps onto C8: offline FK, Edit harness and a Play recording of the same witness (QA-VIS). Its "retain deliberate sharp spacing" protects the 4-frame K-05 strike and the 7-frame K-06 haymaker from any smoothing pass.
- **Check:** QA-ANI-05, QA-ANI-10, QA-ANI-16, QA-VIS-01

### L01-0017 · S00–S09
- **Path:** `14 Studio Production\Agents\Cinematography Specialist.md`
- **Gist:** Camera profile: a shot-purpose ledger before keys, lens and aspect conversion, swept clearance, an explicit camera-ownership and fallback contract, time-based sampling.
- **Verdict:** APPLIED
- **Applies to:** S00–S09; BeastDirector324 (lease, fallback); C1 §3, §5, §8; C7 §5.3, §5.7
- **How:** C1 already follows its four steps: each shot has a purpose line (S03 "pull-back reveal", S08a "threat from below"), the lens table converts FOV per aspect, clearance is a swept 0.6-stud sphere, and the fallback of brief §9.7 (fixed wide on the doubles performing K-06) must not invent a hit the server did not make: it plays on the same clock so the 9.30 damage still reads. Its competency challenge (an axis crossing, a cape clip on mobile, an empty frame when the target vanishes) is three C8 cases: QA-CAM-06, QA-CAM-04 at 19.5:9, and a target-destroyed interrupt.
- **Check:** QA-CAM-04, QA-CAM-05, QA-CAM-06, QA-LIF-03

### L01-0018 · K-05, K-06
- **Path:** `14 Studio Production\Agents\Combat Design Specialist.md`
- **Gist:** Combat profile: build an attack timeline (input, contact, server acceptance, damage), separate predicted cues from confirmed outcomes, audit hidden non-G control denial.
- **Verdict:** CONSTRAINT
- **Applies to:** K-05 (9.00, no damage), K-06 (9.30, DamageAt); UltimateConfig101; C7 §5.9; QA-DMG-01
- **How:** The cut is a G-class ultimate, so the stun and lock it imposes are inside the owner's G-only rule; what this profile still binds is the separation of cue and outcome: the K-05 clash flash and boom are presentation with no damage, and only the server event at 9.30 deals damage. No local effect, flash or number may claim the hit before the server's `DamageAt` (QA-DMG-01: summary `hp` time in [9.30, 9.45]).
- **Check:** QA-DMG-01, QA-CON-01

### L01-0019 · global
- **Path:** `14 Studio Production\Agents\Luau Architecture Specialist.md`
- **Gist:** Luau profile: explicit ownership and lifecycle, actor-generation checks before every mutation after a yield, idempotent release, focused fixes over rewrites.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324 (`new`, watchdog 18 + 4, restore at 17.80), BeastFX324 teardown; C7 §5.1–§5.8; QA-LIF
- **How:** The director's restore must be idempotent and lease-checked: a second Destroy, the watchdog firing after a normal end, or an interrupt after `CameraLease324` passed to another owner must change nothing it no longer owns (QA-LIF-05 sentinel test). Copying the 323 modules with the smallest diff is this profile's "focused correction, not a rewrite" applied to the composer.
- **Check:** QA-LIF-02, QA-LIF-04, QA-LIF-05

## 14 Studio Production\Knowledge\Comparisons

### L01-0020 · B3, B7, B8; K-03, K-08…K-12
- **Path:** `14 Studio Production\Knowledge\Comparisons\Foot contact versus whole body coordination.md`
- **Gist:** A sliding-looking step can be a support defect or a coordination defect; mark which part of the foot holds and when, then judge pelvis, chest and arms around it.
- **Verdict:** APPLIED
- **Applies to:** B3 sprint (K-03), B7 rise, B8 three rim steps (K-09…K-11, 11.95/12.45/12.95), K-12 braced roar; C2 §4.3, §4.7
- **How:** For the three rim steps, C2 must name the holding region per phase (heel strike, flat sole, toe pivot at push-off) so QA-ANI-05's five far-face witnesses do not reject a legitimate heel lift; the stalk's predator character (low chest, heavy pelvis drop per step) is judged as coordination on top of a clean plant, not by freezing the whole foot.
- **Check:** QA-ANI-05, QA-ANI-07, QA-VIS-02

### L01-0021 · K-05, K-06; FX-CLASH, FX-BOOM
- **Path:** `14 Studio Production\Knowledge\Comparisons\Slash silhouette versus confirmed impact.md`
- **Gist:** The path shape of a swing and the hit accent are different messages; keep the bright contact cue for the confirmed hit and judge crescents edge-on as well as face-on.
- **Verdict:** APPLIED
- **Applies to:** FX-SLOW wakes (`wakeCres`), FX-CLASH (9.00), FX-BOOM (9.30); C4 §4.7–§4.9
- **How:** Route cues (the rising fist's crescent wake in slow motion) stay dim and directional, while the compact bright accent is reserved for the two contacts, the bigger one on K-06 only. C4's crescents (`crescent_thin`) must be checked from the S05 +x lens, where a crescent in the action plane is seen nearly edge-on and collapses to a line: orient them across the axis or accept the line deliberately.
- **Check:** QA-VFX-08, QA-VIS-02

### L01-0022 · K-01; S01, S03, S09
- **Path:** `14 Studio Production\Knowledge\Comparisons\Small prop contact and large mechanical action.md`
- **Gist:** Small grips and big set pieces need the same clarity: who controls the object, when the hand takes and releases it, and what happens next.
- **Verdict:** APPLIED
- **Applies to:** the mace (K-01 plant 1.43, release 1.80); S01 framing, S03/S09 background; C2 §6.1, C1 S01
- **How:** The mace release is a prop-ownership beat and must be readable in S01: the head drives into the sand as the third support at 1.43, the fist stays closed on the grip through the rise, opens at 1.80 and leaves the mace standing. C1's S01 lens must keep the mace head and the right fist both in frame between 1.43 and 1.85; afterwards the standing mace is a background landmark in S03 and S09.
- **Check:** QA-CAM-05, QA-VIS-02

## 14 Studio Production\Knowledge\Concepts

### L01-0023 · B3, B4, B5; K-04, K-05, K-06
- **Path:** `14 Studio Production\Knowledge\Concepts\Anticipation within responsive combat.md`
- **Gist:** Anticipation should start promptly and inform direction (shoulder turn, stance compression) rather than lengthen windups; body initiates, extremities follow with overlap.
- **Verdict:** APPLIED
- **Applies to:** K-04 load (5.85–6.20), K-05 strike (τ 7.0208–7.0875), K-06 anticipation (τ 7.0875–7.2208); C2 §4.3, §4.5
- **How:** C2's phase tables already follow it: the slow-motion rise is the K-05 wind-up (chest opens, right arm cocked to −78), and K-06's eight-frame anticipation is driven by the torso unwinding (Root Y −30 → −6) before the right arm whips through in 7 frames. The review experiment applies to S05: watch the effects-off pass (QA-VIS-01) and confirm the haymaker's direction is readable from the torso turn before FX-BOOM fires.
- **Check:** QA-ANI-09, QA-VIS-01

### L01-0024 · S01, S03, S06, S09
- **Path:** `14 Studio Production\Knowledge\Concepts\Arena landmarks routes and visual noise.md`
- **Gist:** Landmarks orient, routes offer choices and detail must not hide the opponent; compare a low-detail layout with the dressed one and fix ambiguous dressing.
- **Verdict:** REFERENCE
- **Applies to:** S01, S03, S06, S09 backdrops; BeastStage324 set; C1 §6 backdrop audit
- **How:** The 281 colosseum is a fixed set, so this informs framing rather than layout: the columns, NW lintel, gate and the planted mace are the landmarks that keep geography readable across cuts (C1 §6). Look for the foe's red-and-black or dark costume vanishing against shadowed tiers in S03 and S06, and keep the 183 rubble rocks out of the lower third where they compete with the sprint feet.
- **Check:** QA-VIS-02

### L01-0025 · FX-DIVE, FX-SUN
- **Path:** `14 Studio Production\Knowledge\Concepts\Beam endpoints and power paths.md`
- **Gist:** A connected effect needs a source, route and destination that stay attached through motion and cancellation, with one owner per endpoint.
- **Verdict:** APPLIED
- **Applies to:** any Beam in BeastFX324 (FX-SUN rays, FX-DIVE streaks, FX-VAULT wind strips); C4 §1.4, §4.6; C7 §4
- **How:** No beam in this cut connects two actors, but every Beam has attachments that follow a body or the sky carrier; each must name its owner and be removed by teardown on interrupt (a streak left on a destroyed double is the orphan this note warns about). FX-SUN's attachments move with the camera every frame (§2.4), so their endpoints are re-placed, never left at the last shot's position after a cut.
- **Check:** QA-VFX-05, QA-LIF-03

### L01-0026 · global; S00, S09
- **Path:** `14 Studio Production\Knowledge\Concepts\Camera ownership and safe return.md`
- **Gist:** A cinematic is a temporary camera owner; list every exit (end, cancel, target loss, respawn, newer owner) and never restore stale state over a newer owner.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324 lease `CameraLease324`, end cover 17.50/17.80/18.00; S00 readiness hold ≤ 1.00 s; C7 §5.3, §5.6; C8 Session C
- **How:** The exits it lists are QA-LIF-03's interrupt times plus QA-LIF-05's foreign lease; the "content availability" point is the readiness hold (black up to 1.00 s while `Beast324Assets` streams) and the stand-in path (QA-LIF-06), a simpler shot that still carries the server result. The owner's Play checklist Session C (Esc, reset mid-scene) is its review experiment.
- **Check:** QA-LIF-03, QA-LIF-05, QA-LIF-06

### L01-0027 · S02; K-05, K-06
- **Path:** `14 Studio Production\Knowledge\Concepts\Character identity and version boundaries.md`
- **Gist:** Pick the character version first; define invariants (silhouette, stance, signature object, power source, effort) and do not blend every incarnation.
- **Verdict:** APPLIED
- **Applies to:** BB poses (§7.4), the opponent decision (brief §3.3); C2 §3, C3 §1, C6 §2
- **How:** Battle Beast's version here is the Invincible comic/series fighter: lion warrior, bare fists for this clash (the comic), the mace as his signature object planted in the sand, raw effort and respect for a worthy rival. His invariants for C2: forward predator lean without collapsing the spine, heavy weight transfer, head readable, mane moving. The foe keeps their own version (costume kept), and Thragg's comic clash staging is a choreography, not a costume swap.
- **Check:** QA-VIS-02

### L01-0028 · FX-*
- **Path:** `14 Studio Production\Knowledge\Concepts\Choosing sprites beams trails or meshes.md`
- **Gist:** Pick the carrier from the shape the viewer must read; all VFX are spatial non-mesh; props, weapons and sets stay meshes; test sprites on dark, mid and bright backgrounds.
- **Verdict:** CONSTRAINT
- **Applies to:** all FX rows; the solid props (torn rocks, `BB281_Slab1–8`, `BB281_Debris1–4`, `BB281_PillarCrack`, craters, mace); C4 §1.1, §5
- **How:** It draws the exact line C4 uses: dust, sand, rings, flares, sparks and the sun are emitters and beams; the rocks that hang in slow motion, the slabs, the cracked column and the crater floor are props on prop tracks, not "mesh VFX". The background test (dark tiers, ochre sand, bright sky near the sun) is the one to run on `VFX_smoke_puff` and `VFX_smoke_flip4x4`, since the dust dome crosses all three in S06.
- **Check:** QA-VFX-01, QA-VIS-02

### L01-0029 · K-05, K-06
- **Path:** `14 Studio Production\Knowledge\Concepts\Confirmed outcomes and visual feedback.md`
- **Gist:** Effects may show intent but must not invent an outcome; cinematic stand-in actors must never become a second damage system.
- **Verdict:** CONSTRAINT
- **Applies to:** K-06 (9.30); BeastDirector324, BeastChoreography324, CinematicActors104 doubles; QA-CON-05, QA-DMG-01
- **How:** The doubles and the composer are presentation only: no `Humanoid:TakeDamage`, no remote, no hit call anywhere in the four new modules (QA-CON-05's text audit). The fallback plays K-06 on the same clock so the server's damage still reads, but does not deal it.
- **Check:** QA-CON-05, QA-DMG-01

### L01-0030 · global
- **Path:** `14 Studio Production\Knowledge\Concepts\Controlled comparisons and useful conclusions.md`
- **Gist:** Compare variants under identical camera, action and settings; state the question, keep the baseline and record observation, interpretation and uncertainty separately.
- **Verdict:** APPLIED
- **Applies to:** C8 §6 known-good and known-bad controls, §7 QA-VIS passes; build log (brief §12)
- **How:** Every probe in C8 runs against a known-good and a known-bad control, and every visual revision in Phase C is compared from the same shot camera at the same real t (stills at each K-id, the splash 8.25, the final image 16.0). Effects-off and effects-on passes are the controlled pair for "does the effect hide the action".
- **Check:** QA-VIS-01, QA-VIS-03

### L01-0031 · FX-CLASH, FX-BOOM, FX-CRASH, FX-ROAR
- **Path:** `14 Studio Production\Knowledge\Concepts\Effect phases and primary shapes.md`
- **Gist:** An effect is a changing message (prepare, release, contact, dissipate) with one primary shape per action; extra layers must strengthen direction or identity, not hide the opponent.
- **Verdict:** APPLIED
- **Applies to:** FX-CLASH (ring across the axis), FX-BOOM (dome and double ring), FX-CRASH (column burst), FX-ROAR (ground-hugging ring); C4 §1.6
- **How:** C4's five phases (gather 0.1–0.4 s, release 0.07–0.12 s flare and 0.20–0.36 s ring, carry 0.14–0.26 s, residue 0.6–1.8 s, clear) are this note's language with numbers. One primary shape per event: a thin ring across the axis for K-05, an expanding dome for K-06, a vertical column for the crash, a flat outward ring for the roar, so the four events never read as the same burst in different sizes.
- **Check:** QA-VIS-02, QA-VFX-08

### L01-0032 · global
- **Path:** `14 Studio Production\Knowledge\Concepts\Evidence levels for reference studies.md`
- **Gist:** Keep discovery, download, sampled frames, continuous viewing, audio review and runtime testing as distinct evidence levels; never upgrade a claim beyond its review.
- **Verdict:** CONSTRAINT
- **Applies to:** every chapter's reference receipts (chapter plan §0.5); C6 §1.1; C8 §10 honesty rules
- **How:** The receipt "review mode" column (memory, description, sampled frames, continuous viewing, audio) is this ladder. The comic splash M1 is `description` only; C6's frame sheets are `sampled frames`; nothing is "tested" until a harness or Play run produced it, and the final owner report says which checks were static, Edit or Play.
- **Check:** QA-VIS-04

### L01-0033 · global
- **Path:** `14 Studio Production\Knowledge\Concepts\Export contracts and round trip checks.md`
- **Gist:** Write the import contract (units, axes, pivots, hierarchy) before finishing an asset and prove it with a small asymmetric round-trip test.
- **Verdict:** REFERENCE
- **Applies to:** C7 §7 asset copy; any Blender prop (brief §1.2 rule 3, not expected)
- **How:** No new asset is exported: the set and props are copies of `BattleBeast281Assets`. The contract still applies to the copy itself: C7 records each part's Offset and Role in R, and the `truth.json` rule (re-apply Blender's true sizes after FBX import) governs any future prop. The 281 manifest positions are the "source" side of the round trip that Phase C checks with the geometry oracle (C8 §4.7).
- **Check:** QA-ANI-13, QA-CAM-04

### L01-0034 · K-01; B1
- **Path:** `14 Studio Production\Knowledge\Concepts\Hand and weapon ownership.md`
- **Gist:** A weapon needs one motion owner at a time; write the ownership sequence (held, planted, released) and track the weapon head, not only the wrist.
- **Verdict:** APPLIED
- **Applies to:** the mace (K-01 1.43–1.80, release 1.80); C2 §6.1, C7 §2.9, §5.4
- **How:** C2 §6.1's sequence is this note: held in the right fist through the vault; the head becomes a support at 1.43 (the mace now supports the body, so the body is posed around it); the fist releases at 1.80; from then the anchored mace owns itself and stands still. The tracked point is the mace head (QA-ANI-05 plant ≤ 0.05/frame on the head during 1.43–1.80), and the detach happens on the double only, the real character untouched.
- **Check:** QA-ANI-05, QA-ANI-13, QA-LIF-02

### L01-0035 · —
- **Path:** `14 Studio Production\Knowledge\Concepts\Interface state before motion polish.md`
- **Gist:** Define UI states (available, cooling, unavailable, awaiting outcome) before animating them, inside the approved Theme089 and Inked Steel style.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — the HUD is hidden for the whole cut; the only interface elements are letterbox bars and plain-white subtitles, both fixed by brief rule 8.
- **Check:** —

### L01-0036 · S01, S03, S04, S06
- **Path:** `14 Studio Production\Knowledge\Concepts\Modular kits and playable clearances.md`
- **Gist:** A modular kit repeats a construction contract; test playable and camera clearances in a compact pocket before building large.
- **Verdict:** REFERENCE
- **Applies to:** C1 §1.7 clearance, C3 §6; the 281 colosseum set
- **How:** The set is fixed, so the useful part is "a route wide enough for the avatar can still crush the camera": C1's low lenses near the toppled E and N columns (capitals to y 5.9) are why S04's arc starts high at y 11.6. Look there first when QA-CAM-04 fails.
- **Check:** QA-CAM-04

### L01-0037 · global
- **Path:** `14 Studio Production\Knowledge\Concepts\Performance budgets from repeatable scenes.md`
- **Gist:** Tie budgets to a repeatable measured scenario; measure hitches, not just averages; cut decorative layers before information-bearing ones on lower settings.
- **Verdict:** APPLIED
- **Applies to:** brief §9.8 budget; BeastFX324 tier tables (C4 §9.8); QA-PERF-01, QA-VFX-04
- **How:** The harness `run` is the repeatable scene; QA-PERF-01 reports the top 8 worst frames with t, which catches a hitch at 9.30 that an average hides. On Low and ReducedFlashes C4 halves particles and drops the FX light, but keeps each event's primary shape (the K-05 ring, the K-06 dome, the crater burst) so the information survives the cut in detail.
- **Check:** QA-PERF-01, QA-VFX-04, QA-ACC-01

### L01-0038 · global
- **Path:** `14 Studio Production\Knowledge\Concepts\Project constraints and evidence freshness.md`
- **Gist:** Current owner rules and live implementation govern; historical notes explain intent but may hold superseded values; keep each work packet small and labelled.
- **Verdict:** CONSTRAINT
- **Applies to:** brief §11 rules of authority; C7 §0 (offline facts, recovery save predates 2026-10-22 22:00)
- **How:** The 281 animation and its unfinished modules are history, not a spec; the place file used offline predates `Cutscenes324` and the newer voice attributes, so every chapter marks those facts for Phase C re-verification. Older notes that conflict with the 2026-10-17 non-mesh rule or the 2026-10-21 movement pack are read as superseded.
- **Check:** QA-CON-03, QA-AUD-01

### L01-0039 · —
- **Path:** `14 Studio Production\Knowledge\Concepts\Responsive HUD and input continuity.md`
- **Gist:** HUDs must survive device and screen changes with deliberate reflow, valid focus and prompts that update without resetting state.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — no HUD or input during the cut; aspect behaviour of the picture itself is covered by L01-0076 and QA-CAM-05.
- **Check:** —

### L01-0040 · S04, S05, S06, S08b
- **Path:** `14 Studio Production\Knowledge\Concepts\Screen occupancy and combat readability.md`
- **Gist:** Judge effect coverage at the actual camera distance and the release peak; protect body landmarks; dark smoke can hide more than bright arcs.
- **Verdict:** APPLIED
- **Applies to:** FX-SLOW (S04), FX-CLASH/FX-BOOM (S05), FX-BOOM dome (S06), FX-ROAR (S08b); C4 §6 readability audit
- **How:** Owner rule "nothing that blocks the screen" made measurable: at 9.00 and 9.30 both torsos and both heads must stay visible in the S05 frame (QA-CAM-05 witnesses), and the S06 dust dome must not cover the foe's streak into X at 10.20. FX-ROAR is ground-hugging so it never hides his face. Count coverage on the recorded Play frames with a stated method, not by eye.
- **Check:** QA-CAM-05, QA-VFX-06, QA-VIS-02

### L01-0041 · S00–S09
- **Path:** `14 Studio Production\Knowledge\Concepts\Shot purpose and spatial continuity.md`
- **Gist:** Give each shot one job (establish, disclose threat, reveal scale, isolate, confirm); establish positions before complex motion; prefer partial arcs; watch parallax.
- **Verdict:** APPLIED
- **Applies to:** S01 establish, S02 disclose threat, S03 pull-back reveal of scale and the line, S04 partial 40° arc, S06 scale, S08a/S09 consequence; C1 §3
- **How:** C1's shot headers are this note's jobs. S04 is the textbook partial arc (about 40° of azimuth, never a full orbit), and S03's pull-back is "a pullback can explain size". Its review experiment is QA-VIS-01: play the cut with shake and effects off and ask a viewer who is where and what comes next at each cut.
- **Check:** QA-CAM-06, QA-CAM-11, QA-VIS-01

### L01-0042 · B1, B4, B8; K-05, K-06
- **Path:** `14 Studio Production\Knowledge\Concepts\Signature motion and power shape.md`
- **Gist:** Identity comes from effort, rhythm and the link between body and power; a bruiser and a cosmic fighter should not share preparation and recovery.
- **Verdict:** APPLIED
- **Applies to:** BB_VAULT, BB_FERAL_LAND, BB_HAYMAKER, BB_ROAR; TG_APEX, TG_DIVE; C2 §3, C3 §2.3
- **How:** The two fighters get opposite efforts: Battle Beast is animal and heavy (feral three-point landings, a predator sprint, a whole-body haymaker, the roar as his aftermath), the opponent is still and chosen (TG_APEX authority, a clean diagonal dive). The grayscale test is the effects-off pass: names hidden, S01 and S02 alone should read "beast" and "commander".
- **Check:** QA-VIS-01, QA-VIS-02

### L01-0043 · S06, S09
- **Path:** `14 Studio Production\Knowledge\Concepts\Silhouette detail and viewing distance.md`
- **Gist:** Spend model detail where the actual camera sees it; large forms first, fine treatment last; check exported normals under more than one light.
- **Verdict:** REFERENCE
- **Applies to:** the 281 props seen close (S07 slabs and rocks near L2, S08a crater rim); C4 §5
- **How:** No modelling is done; the useful check is that the 281 crater, slabs and debris were authored for a wider camera than S07's low lens and S08a's in-crater lens. Look for faceted rock silhouettes there (owner rule: smooth, never faceted) and, if seen, move the lens or swap to a smoother 281 piece rather than add geometry.
- **Check:** QA-VIS-02

### L01-0044 · —
- **Path:** `14 Studio Production\Knowledge\Concepts\Startup threat and recovery as promises.md`
- **Gist:** Startup, active threat and recovery must tell both players the same truth; only G may stun or knock down.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — the ultimate's activation and server stun are existing gameplay, unchanged by this cut; the cinematic has no interactive exchange.
- **Check:** —

### L01-0045 · B1, B3, B7, B8; K-01…K-04, K-08…K-12
- **Path:** `14 Studio Production\Knowledge\Concepts\Support contacts and root motion.md`
- **Gist:** A support contact is a relationship over time; draw the root route separately and check the supports can survive it; diagnose source before controller.
- **Verdict:** APPLIED
- **Applies to:** every support interval in brief §7.3; BeastData324 root segments and `plant` constraints; C2 §4, C3 §3.1
- **How:** The composer's two-pass constraints are this note's method: author the root route (vault ballistic, sprint keys, launch, recoil), then plant constraints pin the supports and QA flags any root path the plants cannot survive. Special care at the transitions it names: lift-off at 6.20 (toe-off), landing at 1.43 and 10.70 (skid ≤ 0.6 and ≤ 0.4 declared), and the turn into the rim stance at 13.05.
- **Check:** QA-ANI-05, QA-ANI-06, QA-ANI-07

### L01-0046 · global
- **Path:** `14 Studio Production\Knowledge\Concepts\Temporary objects and interruption cleanup.md`
- **Gist:** Every temporary thing needs an owner and exit; cleanup of an old activation must not remove a newer one; repeated use reveals leaks.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324, BeastStage324, BeastDirector324 teardown; the props (craters, rocks, cracked column, detached mace); C7 §4, §5; C8 §3.2
- **How:** Every emitter, beam, light, prop track, the anchored mace, the crater swap and the Lighting changes are owned by one module and released under black at 17.80 or on interrupt. QA-LIF-04's ten-run soak (five complete, five interrupted at seeded times) is the repeated-use test; the census must be identical. Instances are per-scene, so two back-to-back casts cannot delete each other's folders.
- **Check:** QA-LIF-02, QA-LIF-04, QA-VFX-05

### L01-0047 · —
- **Path:** `14 Studio Production\Knowledge\Concepts\Texel density and material responsibilities.md`
- **Gist:** Texture consistency depends on surface size, UV allocation and viewing distance; keep colour, roughness and relief responsibilities separate.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-MESH-VFX — no new textures or materials are made; the 281 set's materials are reused as imported and effects use existing bank textures only.
- **Check:** —

### L01-0048 · K-05, K-06; B5
- **Path:** `14 Studio Production\Knowledge\Concepts\Weapon arcs and motion spacing.md`
- **Gist:** A smooth path and good spacing are different; track the striking extremity, grips and pelvis separately and inspect acceleration, closest approach, contact and settle.
- **Verdict:** APPLIED
- **Applies to:** K-05 left jab (4 frames, 15°/frame linear), K-06 haymaker (7 frames, 21.7°/frame); C2 §4.5
- **How:** C2's strikes are linear (constant fast spacing) into contact, then `out`/`out2` settles; the fist tip path and the pelvis path are tracked separately (the root drives 0.72 toward the rival during the haymaker). Phase C reviews the haymaker frame by frame for the fist tip's closest approach to the foe's arm before 9.30 (QA-ANI-12) as well as at normal speed.
- **Check:** QA-ANI-09, QA-ANI-12, QA-ANI-16

## 07 Game Design and Combat\Development Studies\Analytics and live operations

### L01-0049 · —
- **Path:** `07 Game Design and Combat\Development Studies\Analytics and live operations\Incident learning and follow through.md`
- **Gist:** Incident reviews should separate observed timeline from hypotheses and end with a few owned, evidenced follow-ups rather than vague promises.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — live-operations process; the cut's equivalent (build log with before, after and reason) is already brief §12.
- **Check:** —

## 02 R6 Animation\Development Studies\Animation and rigging

### L01-0050 · B1, B3, B7, B8; K-01…K-12
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\A contact ledger for changing support.md`
- **Gist:** Write a contact ledger before polishing curves: which support holds, when it unloads and releases; one witness point per contact; pivots and steps change support deliberately.
- **Verdict:** APPLIED
- **Applies to:** brief §7.3 K-01…K-12; C3 §3.4 per-frame windows; BeastData324 `plant` constraints; QA-ANI-05
- **How:** The brief's K-ledger is this note made binding. Per contact one witness: the mace head's tip and both sole far faces at K-01 (1.43–1.80), the toe at K-04's toe-off (6.20), palm_R plus soles at K-08 (10.70). The failure it names, a punch whose pelvis passes beyond the support without a step, is the K-06 risk inverted: both bodies are airborne, so the haymaker's drive (root 0.72 forward) must come from the torso unwind, not a dragged root.
- **Check:** QA-ANI-05, QA-ANI-06, QA-ANI-07

### L01-0051 · global
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\A minimal animation round-trip witness scene.md`
- **Gist:** Keep a tiny witness scene (neutral pose, a planted step, a shoulder turn, a prop attachment, one fast extremity) to catch pipeline changes before reviewing hero sequences.
- **Verdict:** APPLIED
- **Applies to:** BeastUltPreview324 / QA324 controls; C8 §6 known-good controls; C2 §1.2 sign table
- **How:** C8's known-good controls are the witness: before any shot is judged, a mannequin pose with one joint at +30° per axis must match C2's sign table under the `C0rot⁻¹ · pose · C0rot` convention, the mace attachment must sit at the 324w hold, and a 4-frame jab must reach its peak on the authored frame. If that fails, fix the conversion, not the 18 s of data.
- **Check:** QA-ANI-01, QA-FPS-03

### L01-0052 · global
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Animation markers as semantic production cues.md`
- **Gist:** Name cues after the intended event (palm contact, release), keep effect, sound and confirmed-hit cues separate, and test cancel-before and cancel-after.
- **Verdict:** APPLIED
- **Applies to:** brief §8.3 event names (land1, launch, clash, blow, crash, roar); C5 `Q.Beast324` rows; C4 `fx` rows; QA-LIF-03
- **How:** Every cue in this cut is keyed to a named event (`clash`, `blow`, `crash`, `land2`, `roar`), not to a raw time, so a reconciliation shift moves body, effect and sound together. The note's double-fire and late-fire failures map to C4's burst rule (half-open window, LATE 0.25 s, re-arm on rewind) and C5's "skipped if more than 0.25 s late"; QA-LIF-03's interrupts at 8.99 and 9.31 are its cancel-before and cancel-after tests around K-06.
- **Check:** QA-AUD-04, QA-LIF-03, QA-FPS-03

### L01-0053 · B1, B3, B7; K-01, K-04, K-08
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Blend windows that preserve contact poses.md`
- **Gist:** A blend is its own motion: classify what must survive each handoff (support, aim, grip, silhouette) and choose compatible exit poses and windows; a blend can rob a strike of its extension.
- **Verdict:** APPLIED
- **Applies to:** BeastData324 layer blends (Run clip into the load, keys into landings, K-06 follow-through into BB_RECOIL); C2 §2 engine fact 3; QA-ANI-01
- **How:** C2's rule that an outgoing override layer keeps blendOut 0 until the next is fully in (323's 89° pop) is this note's "third pose nobody intended". Contact poses are protected by placing blends after the plant (the Run layer hands over at τ 5.4667, before the K-04 load plant), and no blend may start inside the K-05 or K-06 strike frames, so both fists reach full extension on the contact frame.
- **Check:** QA-ANI-01, QA-ANI-10, QA-ANI-16

### L01-0054 · S03, S04, S05
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Comparing world arcs with camera-space arcs.md`
- **Gist:** A world arc and its screen projection answer different questions; a fist travelling toward the lens looks still, and a tracking camera can cancel a lunge's acceleration.
- **Verdict:** APPLIED
- **Applies to:** S03 (pull-back while both converge), S04 (orbit while bodies move at rate 0.1), S05 (+x perpendicular lens); C1 §4.2–§4.4
- **How:** S05 sits perpendicular to the action axis so both punches travel across the screen, not toward the lens. In S04 the orbit makes nearly static bodies appear to sweep; QA-CAM-11 requires the lens to orbit the pair's midpoint at ≥ 10°/s so the screen motion comes from the camera, while QA-ANI-19 measures body motion in τ. Proposal for C8: add a screen-space plot of fist_L and fist_R tips in S05 between 8.93 and 9.30 to prove both strikes cross the frame.
- **Check:** QA-CAM-11, QA-VIS-02

### L01-0055 · global
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Constraint baking without changing the pose.md`
- **Gist:** Bake constrained authoring motion into only the channels the game receives, then compare constrained and baked copies at anticipation, contact and recovery.
- **Verdict:** REFERENCE
- **Applies to:** Eclipse review passes (brief rule 10); BeastChoreography324 constraint pass vs data; C8 §5.6
- **How:** The cut does not bake: the composer solves plant and strike constraints at runtime from data. The comparison still applies to any pose reviewed or adjusted in Eclipse: an Eclipse-edited key must be compared against the composer's evaluated pose at τ 7.0875 and 7.3375 before it is typed into `BeastData324`.
- **Check:** QA-ANI-10, QA-FPS-03

### L01-0056 · —
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\INDEX.md`
- **Gist:** Index of the animation-and-rigging research, flagging the R6 crouch/kick owner standard and Movement pack 322 as current rules.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — an index; each listed note has its own entry here (L01-0050…L01-0070).
- **Check:** —

### L01-0057 · B9; S09
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Loop boundaries beyond matching the first pose.md`
- **Gist:** A loop needs matched velocity and direction at the seam, not just the same first and last pose; avoid dead holds and nervous micro-motion alike.
- **Verdict:** APPLIED
- **Applies to:** B9 final stance breathing (14.60–18.00), mane motion, the foe's breathing in the crater; C2 §7 noise layers
- **How:** The S09 breathing and mane are noise layers (seeded, at most three joints, 2° cap), so they have no seam; the risk this note names is a dead hold, which the owner forbids. Keep the 3.4 s final image alive with the slow head turn to the sun and the foe's stir at 15.50, and check that no noise phase visibly repeats inside the shot.
- **Check:** QA-ANI-16, QA-VIS-02

### L01-0058 · B3; K-03
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Movement pack 322.md`
- **Gist:** The BZ1 pack is the default walk and run (Run, Run 2, Walk, strafes), baked exactly; brutes like Battle Beast are rebased on it; fliers like Thragg are untouched.
- **Verdict:** APPLIED
- **Applies to:** B3 sprint (τ 3.50–5.4667), K-03 plants; BB_SPRINT; C2 §2, C2 conflict 4; brief §7.1
- **How:** The pack's runs play at their authored 1.0× and slide at game speed; a cutscene cannot slide (QA-ANI-05). C2 therefore uses `LocoPack322/Run` (Battle Beast is a rebased brute, and Run is what the game gives him) at 4/3 on the upper body only, with keyed legs holding 3–4-frame plants at about 21.6 studs/s; Run2's 38.9°/frame leg step fails QA-ANI-01. The brief's "Run2 legs" (§7.1, §7.4) needs reconciliation (open question 1). Thragg as the foe is a flier, so no pack gait applies to him.
- **Check:** QA-ANI-01, QA-ANI-05, QA-CON-05

### L01-0059 · K-05, K-06; B5
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Preserving snap when smoothing noisy motion.md`
- **Gist:** Mark extrema and contacts before filtering; repair the responsible control locally; heavy smoothing dulls strikes (owner: 8-pass smoothing killed the snap).
- **Verdict:** CONSTRAINT
- **Applies to:** K-05 (4-frame strike), K-06 (7-frame strike), the clash recoil; BeastChoreography324 (no runtime smoothing); BeastDirector324
- **How:** No smoothing filter runs on the doubles: poses come straight from the composer at τ, and the strike segments are linear into contact by design. If QA-ANI-16 finds jitter, the fix is the responsible key or constraint in a narrow window, never a global filter that would ease the fists into 9.00 and 9.30.
- **Check:** QA-ANI-09, QA-ANI-16

### L01-0060 · K-05, K-06; S04, S05
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Preventing elbow and knee pole flips.md`
- **Gist:** Near a straight limb the bend direction becomes ambiguous; keep the bend plane readable and sweep the reach to find the first flip.
- **Verdict:** REFERENCE
- **Applies to:** BB_RISE_PUNCH, BB_HAYMAKER, TG_DIVE (extended right fist); C2 §3.3
- **How:** R6 arms are single rigid blocks with no elbow, so no pole can flip; the transferable part is "a slight bend reads as tension": the extended arms in the splash (TG_DIVE fist forward, BB lead arm forward) read stronger slightly off the camera line. Look at the S04 splash still at 8.25 for an arm pointing straight down the lens.
- **Check:** QA-CAM-10, QA-VIS-02

### L01-0061 · K-01; B1
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Prop release and handoff without a jump.md`
- **Gist:** A released prop must occupy the same world pose (position and orientation) at the handoff frame; the hand may follow through but must not drag it.
- **Verdict:** APPLIED
- **Applies to:** the mace detach (1.50) and release (1.80); C2 §6.4, C7 §2.9 (D20), §5.4
- **How:** C2 detaches the mace at the contact (1.50) rather than at the release, so its head drift is exactly 0 and its world CFrame is frozen from the double's own grip at that frame (C7 D20); from 1.50 to 1.80 the hand stays on the grip, then opens and the arm follows through without moving the mace. The orientation check matters: the 324w hold is forward-up 30°, so the anchored mace must keep that tilt, not snap upright.
- **Check:** QA-ANI-05, QA-ANI-13

### L01-0062 · B1, B3, B7, B8; K-01, K-04, K-08, K-12
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\R6 crouches and kicks owner standard.md`
- **Gist:** Owner hard rule: crouches drop the root and pitch the leg into the torso (hip roll ≤ 20°, no splits); kicks are whole-body with anticipation, a 3–6-frame strike, a contact hold and a recovery.
- **Verdict:** CONSTRAINT
- **Applies to:** BB_FERAL_LAND (1.43, 10.70), BB_LOAD (5.85–6.20), the braced roar (K-12); TG_DOWN; QA-ANI-08, QA-ANI-09; C2 §8
- **How:** Every crouch here is built the owner's way: root lowered, leg pitched forward into the torso, feet hip-width and planted, hip roll ≤ 20° whenever the root is more than 0.6·sB below standing (QA-ANI-08). There are no kicks in the cut; the whole-body principle transfers to both punches, whose torso rotation exceeds the 15° threshold (K-06 Root Y −6 → +34 in the strike).
- **Check:** QA-ANI-08, QA-ANI-09

### L01-0063 · —
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Reducing animation keys by contact error.md`
- **Gist:** Key count is not quality; judge key reduction by spatial error at supports, strike tips and props between keys, against a dense reference.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — no curve decimation or export reduction happens; poses are authored keys evaluated by the composer.
- **Check:** —

### L01-0064 · global
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Rest-pose axes as a rig compatibility contract.md`
- **Gist:** Record joint names, rest transforms and local axes as a rig contract; test with a one-joint-at-a-time diagnostic action, especially the mirrored side.
- **Verdict:** APPLIED
- **Applies to:** brief §9.5 pose convention; C2 §1.1–§1.3 sign table and worked examples; QA324 controls
- **How:** The brief's sign table (Shoulder +X forward; Right Shoulder +Z raises right arm sideways, Left Shoulder −Z raises left) is the contract. The mirrored-side warning matters because K-05 is the left fist and K-06 the right: C8's known-good control rotates each shoulder one at a time and checks the fist's world direction before any K probe runs.
- **Check:** QA-ANI-10

### L01-0065 · B4; S04; K-05, K-06
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Retiming an action without moving its meaning.md`
- **Gist:** Uniform speed changes compress every phase; retime phase by phase, keep named cues on their poses, and check independently timed cameras, sounds and effects.
- **Verdict:** APPLIED
- **Applies to:** the τ rate map (brief §8.2) and holds; S04 `clock = "real"`; C5 §4 slow motion; C4 §1.5 FX-SLOW
- **How:** The slow motion is a retime of the body clock only, and this note names its failure: audio, cuts, flash and the S04 camera run on real t, so they must be checked against τ, not assumed to follow. Cues stay tied to events: the clash sound lands on real 9.00, which is τ 7.0875 where both fists meet. The sprint was retimed phase by phase (21.6 cruise with a stop for the 0.35 s load), not by stretching the clip.
- **Check:** QA-FPS-02, QA-AUD-04, QA-CAM-11

### L01-0066 · B6, B7, B9; K-06
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Rotation continuity through turns and spins.md`
- **Gist:** A spin is a trajectory: keep turn count and direction through checkpoints, avoid shortest-path flips and representation changes, and check the centre of rotation separately.
- **Verdict:** APPLIED
- **Applies to:** the foe's tumble after K-06 (knock-down to X), BB recoil arc, the S09 turn to the sun; BeastChoreography324 quaternion keys; QA-ANI-03
- **How:** Root rotations are quaternion keys; any turn over 180° (a tumble in the knock-down, if C3 adds one) must be keyed through intermediate checkpoints and declared in `spins` with its total and direction, which QA-ANI-03 checks to ±15°. The final head turn toward the sun (C2 default 65°) uses a single short path.
- **Check:** QA-ANI-03, QA-ANI-02

### L01-0067 · K-05, K-06, K-07; S02, S05
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Scale variants without stretching contact logic.md`
- **Gist:** Evaluate shared actions by contact logic across body sizes; scaling one participant differs from scaling the scene; compatibility is a tested list.
- **Verdict:** APPLIED
- **Applies to:** C3 §5 scale rule (s 0.8–2.65), §5.6 scale test list; BeastChoreography324 bind; QA-ANI-10
- **How:** C3 §5.2 applies it: airborne segments are not scaled; a constant shift Δ5 = K − fist_R moves the apex and dive rigidly so K-05 lands at K for any s; a linear ramp to Δ6 brings the chest to Battle Beast's fist at K-06; the crater rescales (cs = max(1, 0.9·s)) with the soles anchored at z −21. The tested list is {0.8, 1.0, 1.3, 1.6, 2.0}; 2.3–2.65 is reported, not claimed.
- **Check:** QA-ANI-10, QA-ANI-12

### L01-0068 · B1, B9; S01, S09
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Secondary motion with an explicit settling deadline.md`
- **Gist:** Give capes, hair and loose parts a settling deadline before the next readable pose; different materials lag differently; never let them cover the face.
- **Verdict:** APPLIED
- **Applies to:** the mane (BB_VAULT streaming, S09 "mane in the wind"), the foe's cape if any (C3 §1.1); C2 §7
- **How:** Battle Beast's mane is costume, so its motion is the noise layer on the head and neck (≤ 2°) plus whatever the accessory physics does on the anchored double; it must settle before each held pose (BB_LOOKUP 2.25, BB_ROAR 13.30). A target's cape must never sit in front of the face at S08a's look up from the crater.
- **Check:** QA-VIS-02, QA-CAM-05

### L01-0069 · B1, B3, B4, B6; K-01, K-03, K-04
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Separating body motion from travel distance.md`
- **Gist:** Decide which system owns travel; pair action time with root and support-foot positions; push-off and root motion must start together.
- **Verdict:** APPLIED
- **Applies to:** root segments (`ballistic` vault, `keys` sprint, `ballistic` launch at 6.20, recoil, knock-down); C2 §4; C7 §2.4
- **How:** In the composer the root segment owns all travel and the layers own the pose, so there is no double travel; the note's two failures are timing ones: the launch root must not leave before the toe-off at 6.20 (K-04 lift), and the sprint's root speed (21.6 cruise) must match the keyed legs' stride so the plants hold. A travel sheet (τ, root, support foot) is the C2 §4.3 table.
- **Check:** QA-ANI-05, QA-ANI-14

### L01-0070 · K-05, K-06
- **Path:** `02 R6 Animation\Development Studies\Animation and rigging\Two-actor contact as a shared spatial solve.md`
- **Gist:** Paired action needs one shared contact plan around a common origin with an owner and witness per contact; solving the hand by dragging the receiver causes sliding.
- **Verdict:** APPLIED
- **Applies to:** K-05 (fist_L ↔ fist_R at K (0, 28, 0), τ 7.0875), K-06 (fist_R → chest, τ 7.3375); arena space A; C3 §4, §5
- **How:** Both bodies are authored in arena space A around the clash point K, with K-05 witnessed knuckle to knuckle (≤ 0.2, arms anti-parallel within 35°) and K-06 fist tip to the torso front face. C3's shift solver moves the receiver's root along its own dive line (rigid Δ5, linear ramp to Δ6), not by dragging a limb, and with both actors airborne there are no feet to slide.
- **Check:** QA-ANI-10, QA-ANI-12, QA-ANI-18

## 12 Audio and Voice\Development Studies\Audio

### L01-0071 · K-01, K-05, K-06, K-07, K-08; B5
- **Path:** `12 Audio and Voice\Development Studies\Audio\Audio event timing and visual contact.md`
- **Gist:** Separate whoosh (accelerating motion), contact transient (the accepted collision) and aftermath tail; never slide an impact early as a false promise.
- **Verdict:** APPLIED
- **Applies to:** `CinemaCues264.Q.Beast324`: clash (9.00), blow (9.30), crash (10.20), land1/land2; C5 §1.2 law 5, §5.2
- **How:** C5's law 5 is this note: `whoosh` 0.15 s before the clash, the transient stack (`punch3`, `cracky`, `sonicBoom`, `boomDeep`) on the clash frame, tails after; for K-06 `growl` at 9.10 and `heavySwing` at 9.15 ride the haymaker's acceleration and the six-layer stack sits exactly on 9.30 = DamageAt. Cues run on real t, so the transient lands on the contact frame even though bodies are on τ; QA-AUD-04 checks each one-shot within one real frame.
- **Check:** QA-AUD-04, QA-AUD-03

### L01-0072 · B5, B8
- **Path:** `12 Audio and Voice\Development Studies\Audio\Combat cue priority and masking.md`
- **Gist:** Give each cue a job and a priority; reserve a short dry transient for actual contact and let low tails recede; test the mix with layers removable.
- **Verdict:** APPLIED
- **Applies to:** C5 §5.1–§5.3 (one escalating stack, the dry beat), §10 mix; QA-AUD-03 hush
- **How:** The two hits are ranked: K-05 is bright and wide, K-06 lower, deeper and wider and coming out of silence (beds at 0 from 9.05 to 9.50, containing QA-AUD-03's [9.18, 9.30) hush), so the decisive blow is not masked by the clash tail. The roar is the second peak and gets its own clear window (13.30–14.20) with no competing impact.
- **Check:** QA-AUD-03, QA-VIS-04

### L01-0073 · B5, B6
- **Path:** `12 Audio and Voice\Development Studies\Audio\Impact tails and overlapping frequency space.md`
- **Gist:** Split an impact's onset from its low rumble, debris and decay; limit overlapping tails so the next event stays distinct; check at low volume.
- **Verdict:** APPLIED
- **Applies to:** the clash tail into the blow (9.00 → 9.30), the blow tail into S06 (`drone` 9.50, `avalanche` 9.60), the crash (10.20); C5 §5.5 risk
- **How:** C5 §5.5 names the risk this note describes: the clash's `sonicBoom`/`boomDeep` tail must be short enough that 9.30's onset is heard as new. Cap the clash's low layers to end before 9.18 or duck them under the hush; S06's rumble and `avalanche` then carry the blow's scale without re-triggering. Listening pass at low master volume (C5 §6 QA mapping).
- **Check:** QA-AUD-03, QA-AUD-04

### L01-0074 · S02, S09
- **Path:** `12 Audio and Voice\Development Studies\Audio\Voice concurrency in crowded fights.md`
- **Gist:** Categorize voice lines by function and audience, give each a concurrency policy, never postpone action-specific lines, and caption only the line actually chosen.
- **Verdict:** APPLIED
- **Applies to:** C5 §8.5: `HeroVO_BattleBeast_Ability2` at roarEnd + 0.45 (14.65), and `HeroVO_Thragg_Kill_2` at apexHold + 0.10 only when the target is Thragg; subtitles; QA-AUD-02
- **How:** Exactly two lines can play and never together (2.70 and 14.65), each in a clear window with no impact under it, effects dipping to 0.7. Captions show only for a line that actually started (QA-AUD-02), so the Thragg caption never appears for another target. Both clips are existing voice-clone ids; see open question 2 on moderation risk.
- **Check:** QA-AUD-01, QA-AUD-02

## 01 Cutscenes\Development Studies\Cinematography

### L01-0075 · S00–S09
- **Path:** `01 Cutscenes\Development Studies\Cinematography\A cinematic validation pass organized by shot intent.md`
- **Gist:** Validate each shot against its own job with a shot ledger (purpose, subject, critical moment, dependencies, fallback); review animatic, then effects, then interrupts.
- **Verdict:** APPLIED
- **Applies to:** C8 §7.2 per-shot sign-off; brief §9.9 build order (camera-only pass with mannequins first)
- **How:** The build order already follows its sequence: a camera-only pass with mannequins before animation, then bodies with effects off, then VFX, then interrupts. C8's per-shot sign-off should list each shot's one "must read" line (S04: the splash composition 8.10–8.40; S05: two hits 0.30 s apart; S06: the crater burst at 10.20) and record the first visible frame of any defect.
- **Check:** QA-VIS-01, QA-VIS-02

### L01-0076 · S02, S04, S05, S08b, S09
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Action-safe framing across viewport shapes.md`
- **Gist:** Define an action-safe region from the real viewport and letterbox; check key moments at every supported aspect; re-stage deeper rather than shrink the actors.
- **Verdict:** APPLIED
- **Applies to:** C1 §1.5–§1.6 (box u 0.05–0.95, v 0.0625–0.9375 inside the 80 % band; 16:9, 4:3, 21:9, 19.5:9); QA-CAM-05; subtitle window in S09
- **How:** Roblox fixes vertical FOV, so 4:3 loses width: S05's two full bodies (pair at 22.5 studs) and S04's splash pair are the fragile shots. C1 measures QA-CAM-10 at 16:9 and allows 21:9 to relax the thirds; any 4:3 crop is fixed by re-staging deeper, never by widening. With C5 placing a line in S09 (14.65–17.73), the box tightens to v ≤ 0.906 while the subtitle shows; the S09 crater foe at v 0.73–0.80 still fits.
- **Check:** QA-CAM-05, QA-CAM-10

### L01-0077 · S04, S06
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Avoiding unintended roll in overhead camera paths.md`
- **Gist:** Treat position, aim and roll as separate decisions; near-vertical aims flip roll; an authored Dutch angle is a choice, an accidental flip is a defect.
- **Verdict:** APPLIED
- **Applies to:** S04 authored roll 0 → +6.98° (the splash's Dutch angle), S06 high wide (pitch −30°), S02 looking up 35–39°; C1 §1.4; QA-CAM-07
- **How:** No lens in the cut aims near vertical (steepest pitch about 39° in S02, −30° in S06), so `lookAt` with world up is stable; the only roll is S04's authored +6.98°, declared for QA-CAM-07, every other shot holds ±0.5°. Proposal for C8: add a guard to the `camera` probe that fails any frame whose aim is within 10° of vertical.
- **Check:** QA-CAM-07, QA-CAM-02

### L01-0078 · S01, S03, S04, S07, S08a, S09
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Camera clearance as a swept volume problem.md`
- **Gist:** A lens route is a volume, not a point; sample densely near turns, check frame edges as well as the centre, prefer a fallback angle to pushing through scenery.
- **Verdict:** APPLIED
- **Applies to:** C1 §1.7, §5 (swept minimum at 240 Hz); QA-CAM-04 (0.6 to the set, 0.5 to actors, a 1.2-stud ball swept at ≤ 0.25-stud spacing)
- **How:** QA-CAM-04 is the swept version, and nothing queries the set at runtime (323's raycast oracle hit box hulls 140 studs off). The tight cases are the low lenses: S01 1.8 to sand, S07 1.4 to sand, S04 3.2 to the E-toppled capital, S03 2.1 to a rock. If one fails, slide the key along its view axis and log it (C1 rule); no solver pumps the distance.
- **Check:** QA-CAM-04

### L01-0079 · global
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Camera ownership as a temporary lease.md`
- **Gist:** Own the camera through acquire, update and release with a generation token; old cleanup must not restore over a newer owner or to a removed character.
- **Verdict:** APPLIED
- **Applies to:** `CameraLease324` (BeastDirector324); `Cinematic101Active`; C7 §5.3; QA-LIF-05
- **How:** The 323 lease pattern is copied with the 324 attribute: the director writes the camera only while it holds `CameraLease324`, and on restore skips the camera if another owner has taken it (QA-LIF-05 writes "qa-other" at 8.0 and expects the sentinel kept). The restore subject is the player's current character at 17.80, not the one captured at start, which matters if they respawned.
- **Check:** QA-LIF-05, QA-LIF-02

### L01-0080 · S01, S03, S05, S09
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Choosing a dolly move or a field-of-view change.md`
- **Gist:** A dolly changes parallax, a FOV change only reframes; choose by beat, change one variable at a time and record position and FOV curves separately.
- **Verdict:** APPLIED
- **Applies to:** S03 dolly-out plus FOV 40 → 70 (brief: "pulls back and down"), S05 FOV punches (−5 % at K-05, −10 % at K-06), S01 50 → 44; C1 §4.2
- **How:** S03 deliberately combines both: the dolly-out gives the parallax that reveals geography, the FOV widening fits both fighters and K into one frame; review each separately in the camera-only pass. S05's punches are pure FOV (no positional parallax), which reads as impact without moving the axis, and they are removed with CameraShake off (QA-CAM-08).
- **Check:** QA-CAM-03, QA-CAM-08

### L01-0081 · global
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Cinematic interruption with a useful fallback shot.md`
- **Gist:** A failed cinematic should leave the player oriented; fallbacks must not invent an outcome; avoid long black waits; test each dependency missing at each phase.
- **Verdict:** APPLIED
- **Applies to:** brief §9.7 fallback (black fade, letterbox, fixed wide on the doubles performing K-06, same clock); readiness hold ≤ 1.00 s; C7 §5.7; QA-LIF-06
- **How:** The fallback shows only true facts: it plays K-06 on the real clock so the server's 9.30 damage still lines up, with no victory pose if the target double is missing. The black wait is capped at 1.00 s, and QA-LIF-06 removes `Beast324Assets` to prove stand-ins complete the run. Missing-target-mid-scene is not in QA-LIF yet. Proposal for C8: destroy the target double at 7.5 and expect a clean continue or restore with no error.
- **Check:** QA-LIF-03, QA-LIF-06

### L01-0082 · S05, S07, S08a, S08b, S09
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Depth of field that supports the action hierarchy.md`
- **Gist:** Depth blur should direct attention, not rescue staging; start sharp; keep both contact participants in focus; never let DOF leak into gameplay.
- **Verdict:** APPLIED
- **Applies to:** C1 DOF per shot (off in S01–S04 and S06; S05 focus = aim, radius 8; S07 radius 6; S08a radius 7; S08b radius 5; S09 radius 14); BeastDirector324 DOF ownership
- **How:** C1's choices follow it: the splash S04 is sharp edge to edge; S05 keeps both bodies within ±6 studs of the focus at the hits; S08a keeps the foe in the crater within the focus band. The director's DepthOfField effect is created and destroyed by the director, and QA-LIF-02 checks Lighting and post effects equal the snapshot after restore.
- **Check:** QA-LIF-02, QA-VIS-02

### L01-0083 · S00
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Distant cinematic staging and streamed content.md`
- **Gist:** A distant stage is a dependency: list required content, verify it is present on the viewer before taking the camera, and exercise the fallback when it is absent.
- **Verdict:** APPLIED
- **Applies to:** the stage at O324 (−90000, 1600, 90000); `Beast324Assets` via AssetStreaming310; BeastDirector324 readiness; C7 §5.6, §7
- **How:** The far stage is built client-side from `ServerStorage.OnDemand310.Beast324Assets` streamed by AssetStreaming310 rows; the director's readiness check holds black up to 1.00 s for set, props and textures (`ContentProvider:PreloadAsync`), then plays with stand-ins. That keeps the owner's complete-world preference for the arena untouched. QA-NET-01's late starts at 6.5 and 9.2 test a client that arrives mid-scene.
- **Check:** QA-LIF-06, QA-NET-01

### L01-0084 · S02, S07, S08a, S08b
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Eyeline targets and headroom during moving close-ups.md`
- **Gist:** Aim at what matters (eyes, chest, fist, the gap between actors), not the root; give look room; document target offsets so a size change does not reframe.
- **Verdict:** APPLIED
- **Applies to:** C1 aim targets `{actor, part, lag, off}` (no shot aims at the HumanoidRootPart); S02 apex (foe looks down toward +z), S08b roar (head), S09 look room toward the sun
- **How:** C1 never aims at the root: S02 aims a fixed point near the apex chest with look room toward the arena below; S08b aims his Head with headroom for the head-back roar; S04 aims a fixed point so FX-SUN stays put on screen. Offsets for the foe scale with s (C1 open question 3), so a 2.0 target in S02 keeps its head inside the box.
- **Check:** QA-CAM-05

### L01-0085 · —
- **Path:** `01 Cutscenes\Development Studies\Cinematography\INDEX.md`
- **Gist:** Index of the cinematography production notes with their shared scope statement.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — an index; each listed note has its own entry (L01-0075…L01-0093).
- **Check:** —

### L01-0086 · global; S00–S09
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Local post-processing without leaking into gameplay.md`
- **Gist:** A cinematic grade must have an owner and lifetime, restore the current context, avoid leaking to other players, and respect the no-white, no-heavy-bloom rule.
- **Verdict:** APPLIED
- **Applies to:** C4 §3.6 per-shot grade (real-t keys), §3.7 bloom and DOF; BeastStage324 Lighting save/restore; brief §9.8 bloom threshold ≥ 1.25
- **How:** The grade, bloom, sun rays, atmosphere and sky are saved and restored exactly as in 323, under black at 17.80; the warm grade is client-local to participants. Bloom threshold ≥ 1.25 and intensity ≤ 1 keep the boom from blowing out; the zebra probe (QA-VFX-06) checks ≤ 0.5 % pixels at 250+ on the hit frames.
- **Check:** QA-LIF-02, QA-VFX-04, QA-VFX-06

### L01-0087 · —
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Matching Blender lenses to Roblox field of view.md`
- **Gist:** A lens number is not a shot spec; record sensor, fit and aspect and convert with FOV = 2·atan(sensor / 2f); compare landmark projections.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — the camera is authored directly in Roblox vertical FOV (C1 §5); no Blender lens is converted. The aspect conversion itself is in L01-0076.
- **Check:** —

### L01-0088 · S03→S04, S04→S05, S05→S06, S06→S07
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Matching action across cuts without hiding the hit.md`
- **Gist:** A cut must preserve the action phase; do not skip both the approach and the contact, do not repeat an extension, and never rely on a flash to fix geography.
- **Verdict:** APPLIED
- **Applies to:** cuts at 6.60, 8.75, 9.55, 10.55 (brief §8.3); C1 §2.4 cut audit
- **How:** The cut into S05 at 8.75 comes 0.25 s before K-05, so the final approach and the contact are both on screen; no cut falls between 9.00 and 9.55, so both hits play in one shot. The cut to S06 at 9.55 happens after the K-06 follow-through, and the foe's flight continues in the same screen direction (down and right on the +x side). The flashes are warm accents at 9.00 and 9.30, not the means of explaining the hit.
- **Check:** QA-CAM-01, QA-CAM-06, QA-VIS-01

### L01-0089 · S03, S08b, S09
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Near-plane clipping in costume and weapon close-ups.md`
- **Gist:** Close lenses can slice shoulders, masks and props via the near plane; check full animated bounds including head turns and secondary motion.
- **Verdict:** APPLIED
- **Applies to:** S03 over-the-shoulder at 4.40 (closest actor clearance, ≥ 2.8 beyond body radius), S08b frontal-low roar, S07 low landing; QA-CAM-04 actor term (0.5)
- **How:** The closest approach is S03's over-the-shoulder on a 7-studs-tall Battle Beast with mane accessories; QA-CAM-04's actor distance uses the double's part boxes, not the costume accessories. Proposal for C8: include accessory handles (mane, foe capes and helmets) in the actor clearance set, since the mane extends beyond the head box.
- **Check:** QA-CAM-04, QA-VIS-02

### L01-0090 · global
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Sampling camera motion from time instead of frame count.md`
- **Gist:** Evaluate the camera at the sequence time, never by adding per-frame deltas; avoid smoothing lag; recover to the current beat after a hitch; never interpolate across a cut.
- **Verdict:** APPLIED
- **Applies to:** `C.Camera(τ, t, flags)` (stateless); S04 orbit on real t; S05 on τ; C1 §1.2; QA-FPS-01, QA-FPS-03
- **How:** The composer is stateless: every frame evaluates the shot from t (or τ for S05) with no accumulated deltas, so a 30 Hz device arrives on the splash at 8.10 exactly as a 144 Hz one. Cuts select the shot by t, so a hitch over 8.75 lands straight in S05. QA-FPS-03's 600 random-order samples equal to the forward pass within 10⁻⁴ is the proof; QA-FPS-01 compares 30/60/144 Hz and irregular patterns.
- **Check:** QA-FPS-01, QA-FPS-03, QA-CAM-01

### L01-0091 · S02–S05
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Screen direction continuity through an attack exchange.md`
- **Gist:** Draw an overhead diagram of attacker, receiver and the line of action; label screen sides per shot; cross only deliberately with a re-establishing view.
- **Verdict:** APPLIED
- **Applies to:** brief §4.1 law (cameras on +x: Battle Beast screen left → right, the foe right → left); C1 §2.2 overhead map; QA-CAM-06
- **How:** C1 §2.2 is the overhead diagram. From 2.60 to 9.55 every lens stays at x_A ≥ −0.5; S01, S08a and S08b sit on the axis and are neutral. The landmarks that help recovery (the NW lintel Battle Beast sprints under, the gate on the −z side) are named in C1's backdrop audit.
- **Check:** QA-CAM-06

### L01-0092 · S03, S06, S09
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Selling large scale with stable spatial anchors.md`
- **Gist:** Scale needs a reference: a familiar silhouette, horizon or architecture; show hero, power and destination together before an abstract close-up.
- **Verdict:** APPLIED
- **Applies to:** S03 wide (columns, lintel, arena floor and K in one frame), S06 the boom (column tops peeling, the ring rolling over the tiers), S09 final wide; C4 §4.9 FX-BOOM dome
- **How:** The boom's size is sold against fixed architecture: the dust dome is sized relative to the 23.7-high column tops and the 21.4-high tier rim, and the cracked column (FX-PILLAR) is the anchor that shows force at distance. In S06 Battle Beast is 12 % of picture height at 72 studs: still a recognizable silhouette, not lost. Keep at least one column in frame through every wide.
- **Check:** QA-VIS-02

### L01-0093 · S00–S09; B0–B9
- **Path:** `01 Cutscenes\Development Studies\Cinematography\Shot timing driven by information rather than duration.md`
- **Gist:** Each shot earns its duration by what the viewer learns; remove shots that add nothing; a fixed runtime is no excuse to fill time with slow motion.
- **Verdict:** APPLIED
- **Applies to:** brief §3.4 (18.00 s argued, not padded to 323's 28.5 s); §8.2 (one slow-motion window, owner-requested); C1 shot headers
- **How:** The brief's 18-second argument is this note: five beats around one clash. The single slow-motion window (2.35 s) exists because the owner asked for it and because it is where the splash composition is read, not to fill time. Proposal for C1: if the S04b fist close-up cannot show near-contact (C2 conflict 8: the fists are still about 20 studs apart at 8.40–8.75), drop S04b rather than show a shot with no new information.
- **Check:** QA-VIS-01

## 07 Game Design and Combat\Development Studies\Combat design

### L01-0094 · K-05, K-06
- **Path:** `07 Game Design and Combat\Development Studies\Combat design\Confirmed hits versus predicted contact.md`
- **Gist:** Fast and trustworthy feedback differ; distinguish attempt from damage with a result matrix (accepted, blocked, invulnerable, out of range, target gone).
- **Verdict:** CONSTRAINT
- **Applies to:** K-06 (9.30, the only damage); BeastDirector324; UltimateService101 (unchanged); QA-DMG-01
- **How:** The cut's visuals are scripted, so it plays its K-06 boom for every eligible target, but no damage number, crosshair marker or HP change is produced by the client; the server's single DamageAt event is the truth, and its exclusions (target already in another cinematic, target in the lobby) are the result matrix. If the target is protected and takes no damage, the cut still plays the choreography; that is existing ultimate behaviour, not a new promise.
- **Check:** QA-DMG-01, QA-CON-04

### L01-0095 · —
- **Path:** `07 Game Design and Combat\Development Studies\Combat design\Non-damaging mobility and combat value.md`
- **Gist:** Q movement has tactical value without damage; never let a reused effect helper give it damage or stun.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — Q dash tuning; the cut touches no ability, and Battle Beast's shoulder-charge dash is untouched.
- **Check:** —

### L01-0096 · —
- **Path:** `07 Game Design and Combat\Development Studies\Combat design\Outnumbered fights and stacked pressure.md`
- **Gist:** In free-for-all, judge combined exposure from several attackers; regular attacks must not stack into effective stun; consider a G scene's effect on bystanders.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — bystander handling during ultimates is existing server behaviour (UltimateService101, unchanged); QA-NET-01's bystander case only checks our client creates nothing.
- **Check:** —

### L01-0097 · global
- **Path:** `07 Game Design and Combat\Development Studies\Combat design\Target selection during crowded fights.md`
- **Gist:** Target assistance should express intent; a cinematic G that captures one opponent needs a clear commitment boundary; record selected identity at request, acceptance and playback.
- **Verdict:** CONSTRAINT
- **Applies to:** brief §3.3 (the opponent is the actual target from the payload `{caster, target, id}`); `CinematicActors104.new(payload.target)`; C3 §1.1
- **How:** The double is always built from the server payload's target, never re-chosen on the client, so the player who takes the 9.30 damage is the one shown in the crater. The Thragg-specific VO table is chosen from `target:GetAttribute("Hero") == "Thragg"` on the same payload target, not from any nearby character.
- **Check:** QA-CON-03, QA-AUD-02

## 07 Game Design and Combat\Development Studies\Economy and progression

### L01-0098 · —
- **Path:** `07 Game Design and Combat\Development Studies\Economy and progression\Mastery progression without combat inflation.md`
- **Gist:** Recognize mastery without increasing combat statistics; keep cosmetic tracks free of hidden power.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — progression design; the cut grants nothing.
- **Check:** —

### L01-0099 · —
- **Path:** `07 Game Design and Combat\Development Studies\Economy and progression\Reward grants independent of reveal animation.md`
- **Gist:** A reveal presents an outcome; the grant must be durable whether the animation finishes, skips or is interrupted.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — rewards and inventory; the parallel principle for damage (the server applies it whatever the presentation does) is L01-0004.
- **Check:** —

## 07 Game Design and Combat\Development Studies\Game design

### L01-0100 · K-05, K-06; FX-CLASH, FX-BOOM
- **Path:** `07 Game Design and Combat\Development Studies\Game design\Novelty versus learned combat language.md`
- **Gist:** Heroes can look distinctive, but shared signals (confirmed hit, G-level threat) need consistent meaning; colour alone cannot separate mechanics.
- **Verdict:** REFERENCE
- **Applies to:** FX-CLASH vs FX-BOOM; C4 §1.2 palette
- **How:** Within the cut the shared language is "bright warm accent = contact", used twice; the bigger, lower accent marks the one that hurts. Look in S05 that the K-05 and K-06 accents differ in shape (ring across the axis vs dome and double ring), not only in size or tint, as L01-0031 sets.
- **Check:** QA-VIS-02

### L01-0101 · —
- **Path:** `07 Game Design and Combat\Development Studies\Game design\Spectator information and combat boundaries.md`
- **Gist:** Decide what spectators may see and keep watching separate from controlling; a cinematic camera must not outlive its subject for a spectator.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — the director runs for participants only (brief §9.2); spectators keep their own camera, which QA-NET-01's bystander role confirms.
- **Check:** —

### L01-0102 · —
- **Path:** `07 Game Design and Combat\Development Studies\Game design\The repeatable fight decision loop.md`
- **Gist:** The arena needs a repeatable fight decision worth returning to; activity is not agency.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — core loop design, outside an 18-second cinematic.
- **Check:** —

## 08 Scripting and APIs\Development Studies\Luau architecture

### L01-0103 · global
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\Allocation discipline in repeated combat loops.md`
- **Gist:** Measure before pooling; separate immutable definitions, per-actor buffers and result records; pooling needs a full reset contract.
- **Verdict:** APPLIED
- **Applies to:** BeastChoreography324 per-frame evaluation (≤ 0.25 ms); BeastFX324 (no pooling across casts); QA-PERF-01
- **How:** The composer's spec is immutable after `Load` and the per-frame pose and camera are computed into reused per-scene buffers, as in 323; effects are created per scene and destroyed at teardown rather than pooled, so no cast inherits stale emitters. The 0.25 ms composer and 0.6 ms director averages are measured by QA-PERF-01.
- **Check:** QA-PERF-01, QA-LIF-04

### L01-0104 · global; K-06
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\Module contracts that isolate combat policy.md`
- **Gist:** Keep command acceptance, combat resolution, rewards and presentation separate; a cosmetic callback must never be the route that records a hit.
- **Verdict:** CONSTRAINT
- **Applies to:** brief §9.1 module list; the four new modules are presentation only; C7 §2.12 purity proof; QA-CON-05
- **How:** The composer is pure (no DataModel access outside Load and Bind); the director, stage and FX only present; UltimateService101 alone resolves the damage at 9.30. Only `UltimateConfig101`, `UltimateClient101`, `Cutscenes324`, `CinemaCues264` and `AssetStreaming310` are edited, each with a backup.
- **Check:** QA-CON-04, QA-CON-05

### L01-0105 · global
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\Movement ownership leases across combat systems.md`
- **Gist:** Temporary movement authority should be an owned lease with explicit release; presentation pauses (hit-stop) must not become gameplay stun.
- **Verdict:** CONSTRAINT
- **Applies to:** the τ holds at 9.00 and 9.30 (presentation only); doubles vs real characters; UltimateService101
- **How:** The holds freeze the doubles' τ, not any player: the real characters' control state is whatever the server's existing ultimate protection sets, unchanged by this cut. The doubles are cosmetic copies, so no movement, AutoRotate or constraint on a real character is touched by the director.
- **Check:** QA-CON-05, QA-LIF-02

### L01-0106 · global
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\State machines for legal combat transitions.md`
- **Gist:** Model legal transitions explicitly; cancellations release only tokens their action owns; cinematic exit restores only what the cinematic acquired.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324 lifecycle (new → ready → playing → restore → done; fallback; watchdog); C7 §5.1, §5.8 reason codes
- **How:** The director is a small state machine: a scene in `restore` cannot re-enter `playing`, the watchdog (18 + 4 s) only fires from `playing`, and restore touches only Lighting, camera and UI state the scene captured. Each abnormal path prints one reason code once per client (C7 §5.8), which gives Phase C the transition trace.
- **Check:** QA-LIF-01, QA-LIF-03, QA-LIF-04

## 05 Models and Materials\Development Studies\Modeling and materials

### L01-0107 · S01, S06, S09
- **Path:** `05 Models and Materials\Development Studies\Modeling and materials\Distance simplification that protects the silhouette.md`
- **Gist:** Protect the contour features that identify a model at distance (crowns, poses, rooflines); review the engine result, not the reduction ratio.
- **Verdict:** REFERENCE
- **Applies to:** the 281 colosseum tiers, columns and mesas in the wide shots; C1 §6 backdrop audit
- **How:** No asset is simplified. In the high wide S06 (lens above y 40) and the S09 final wide, look at the column capitals and the arcade crest silhouette against the sky for angular contours; if a mesh reads faceted, pick a lens where it is behind dust or out of frame rather than modify the set.
- **Check:** QA-VIS-02

### L01-0108 · S07, S08a, S09
- **Path:** `05 Models and Materials\Development Studies\Modeling and materials\Smooth shading cannot repair a faceted silhouette.md`
- **Gist:** Contour smoothness and surface shading are separate checks; inspect rims and organic forms against contrasting backgrounds at the nearest approved camera.
- **Verdict:** CONSTRAINT
- **Applies to:** close props: `BB281_Crater` rim (S08a in-crater lens), `BB281_Slab1–8` and `BB281_Debris1–4` near the lens (S07), the planted mace (S09); owner rule "smooth and sculpted, never faceted"
- **How:** The owner rule binds the props we show close: QA-VIS stills from S07 (11.70), S08a (12.95) and S09 must be inspected at the rock and crater rims against the bright sky or sand. A faceted rim fails the still; the fix is lens or prop choice among existing 281 pieces, since no new mesh is uploaded.
- **Check:** QA-VIS-02, QA-VIS-03

## 07 Game Design and Combat\Development Studies\NPC AI

### L01-0109 · —
- **Path:** `07 Game Design and Combat\Development Studies\NPC AI\Bots use the same combat policy through an adapter.md`
- **Gist:** Bots should act through the same server combat policy as players; unsupported actions such as some cinematic ultimates stay explicit.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — bot casting policy is unchanged; bots appear only as targets, which C8 Session A (a bot target, a Thragg bot) already uses.
- **Check:** —

### L01-0110 · —
- **Path:** `07 Game Design and Combat\Development Studies\NPC AI\Direct steering without fighting authored movement.md`
- **Gist:** Keep bot steering under one movement owner; ordinary steering yields during abilities and cinematics.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — bot steering; during the cut the bot target is represented by a cosmetic double and its real steering is the server's concern.
- **Check:** —

### L01-0111 · —
- **Path:** `07 Game Design and Combat\Development Studies\NPC AI\Tactical spacing around approved move ranges.md`
- **Gist:** Bots should hold spacing for a reason tied to their available attacks and usable space.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — bot spacing behaviour; nothing in the cinematic.
- **Check:** —

## 09 Physics and Networking\Development Studies\Networking

### L01-0112 · —
- **Path:** `09 Physics and Networking\Development Studies\Networking\A latency laboratory for combat disagreements.md`
- **Gist:** Test networking under controlled delay, loss and stalls with paired perspectives and command ids, one variable at a time.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — combat netcode lab; the cut's only network dependency (start time and late join) is L01-0113 and QA-NET-01.
- **Check:** —

### L01-0113 · global
- **Path:** `09 Physics and Networking\Development Studies\Networking\Cinematic synchronization with phase and cancellation.md`
- **Gist:** Synchronize a cinematic's phase from a start time rather than chained waits; define a late-arrival policy per shot; use generation tokens for start and end.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324 (`C.Shot(t)`, `C.Tau(t)` from the server start); C7 §5.9 timing contract; QA-NET-01 late starts at 0.6, 3.0, 6.5, 9.2, 12.0
- **How:** The director derives t from the server's start and evaluates statelessly, so a client that arrives at 6.5 enters S03 inside the slow-motion ramp at the right τ without replaying earlier one-shots (QA-NET-01), and every client sees K-06 at 9.30 relative to the same start. Cancellation comes from the server's stop ("Arena changed") and the watchdog; each scene has its own lease value so a stale finish cannot unlock a newer cinematic.
- **Check:** QA-NET-01, QA-LIF-03, QA-LIF-05

### L01-0114 · —
- **Path:** `09 Physics and Networking\Development Studies\Networking\Combat intent as the network contract.md`
- **Gist:** Client requests should carry intent; the server resolves legality, cooldown and damage from authoritative state and rejects stale generations.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — the ultimate request path (`Ultimate101` remote) is unchanged; the cut adds no remote (QA-CON-05).
- **Check:** —

### L01-0115 · S00
- **Path:** `09 Physics and Networking\Development Studies\Networking\Late join snapshots and incremental updates.md`
- **Gist:** A late joiner needs a current snapshot with generation and phase, not a replay of past events; drop historical one-shots.
- **Verdict:** REFERENCE
- **Applies to:** QA-NET-01 (late start), C5 §10.4 late joiners and cold clients
- **How:** The cut's late-start behaviour is the snapshot principle applied to presentation: enter at the current shot and τ, fire no one-shot more than 0.25 s late (C4 and C5 rule), and set beds by level-of-t so a late client hears the correct bed immediately. Look at QA-NET-01's 9.2 entry: it must not replay the 9.00 clash stack.
- **Check:** QA-NET-01, QA-AUD-04

### L01-0116 · —
- **Path:** `09 Physics and Networking\Development Studies\Networking\Remote fighter interpolation without changing move timing.md`
- **Gist:** Smooth remote fighters without delaying threats; do not blend teleports or cinematic placements as walking.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — the doubles are client-local anchored copies at O324, never replicated or interpolated.
- **Check:** —

## 07 Game Design and Combat\Development Studies\Player onboarding

### L01-0117 · —
- **Path:** `07 Game Design and Combat\Development Studies\Player onboarding\Teaching movement while preserving locomotion.md`
- **Gist:** Tutorials teach existing controls without changing gait, camera ownership or facing.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — onboarding; no tutorial content in the cut.
- **Check:** —

## 14 Studio Production\Development Studies\Production and release

### L01-0118 · global
- **Path:** `14 Studio Production\Development Studies\Production and release\Configuration snapshots between rounds.md`
- **Gist:** Define when live tuning is adopted (round boundaries) so one match uses one coherent rule set; missing keys need a deliberate fallback.
- **Verdict:** REFERENCE
- **Applies to:** `UltimateConfig101` `-- 324v` block and kill switch `BattleBeast324`; C7 §8.1, §8.6; QA-LIF-07
- **How:** The kill switch is a config value that changes what `ForHero("BattleBeast")` returns; read when the ultimate starts, it must apply to the next cast, not change a scene mid-play. Look at QA-LIF-07: flipping it during a running scene must leave that scene intact and the next cast on the old behaviour.
- **Check:** QA-LIF-07

### L01-0119 · global
- **Path:** `14 Studio Production\Development Studies\Production and release\Staging parity and deliberate differences.md`
- **Gist:** Know exactly how staging differs from production; a pass in staging is evidence only for what staging reproduces; never publish as part of a research task.
- **Verdict:** APPLIED
- **Applies to:** offline staging `RobloxGames/Pending324/beast324/` (manifest bytes and FNV-1a); Edit harness vs Play; brief §12 report; owner Play checklist
- **How:** Three evidence tiers are kept separate: offline (the staged sources and the 2026-10-22 recovery save, which lacks Cutscenes324 and batch-5 voice attributes), Edit (BeastUltPreview324: no trails, frozen particle simulation, an "Edit proxy" timing label) and Play (the owner's sessions). The final report says which checks ran where and ends with "Press Ctrl+S, then Publish"; no agent saves or publishes.
- **Check:** QA-PERF-01, QA-VIS-04

## 10 Optimization and QA\Development Studies\Quality assurance

### L01-0120 · global
- **Path:** `10 Optimization and QA\Development Studies\Quality assurance\Error triage by player impact.md`
- **Gist:** Rank errors by player impact, not frequency; record owner, reproduction status and containment; never silence warnings to clean a dashboard.
- **Verdict:** APPLIED
- **Applies to:** C8 §7.4 defect log; BeastDirector324 reason codes; QA-LIF-01 (0 errors, 0 undeclared warnings)
- **How:** C8's defect log ranks by impact: anything that can leave the camera, Lighting or HUD wrong after the cut, or move the damage off 9.30, blocks; a cosmetic glitch inside one shot does not. Reason codes print once per client rather than every frame, and declared warnings (missing assets → stand-ins) are listed in the spec so QA-LIF-01 can stay strict.
- **Check:** QA-LIF-01, QA-LIF-02

### L01-0121 · global
- **Path:** `10 Optimization and QA\Development Studies\Quality assurance\Timing defects and diagnostic interference.md`
- **Gist:** Instrumentation and pauses change timing; prefer compact event traces over heavy logging and re-check fixes with instrumentation removed.
- **Verdict:** APPLIED
- **Applies to:** BeastUltPreview324 probes (`LogService.MessageOut` connected and disconnected inside the call); QA-FPS-01, QA-PERF-01
- **How:** Probes run inside one Edit call and disconnect their listeners before returning (C8 §4.1), and performance figures are labelled "Edit proxy", never compared with an instrumented baseline. Timing-sensitive cases (interrupts at 9.02 and 9.31 inside the holds) are traced as compact (t, τ, shot, state) rows.
- **Check:** QA-FPS-01, QA-PERF-01, QA-LIF-03

## 10 Optimization and QA\Development Studies\Security and abuse

### L01-0122 · —
- **Path:** `10 Optimization and QA\Development Studies\Security and abuse\Movement anomaly checks with authored-motion context.md`
- **Gist:** Speed and displacement checks must know the legitimate action context (dash, ability travel, cinematic placement, respawn) before flagging anything.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — anti-cheat; the real characters are never moved by the cut (only client-side doubles at O324 travel).
- **Check:** —

## 11 UI and UX\Development Studies\UI and accessibility

### L01-0123 · global
- **Path:** `11 UI and UX\Development Studies\UI and accessibility\Notification priority during combat.md`
- **Gist:** Define notification priority, concurrency and dismissal; stale messages must not appear after the moment has changed; nothing should cover the return of control after G.
- **Verdict:** REFERENCE
- **Applies to:** BeastDirector324 HUD hide and restore at 17.80; brief rule 8 (HUD hidden)
- **How:** The HUD is hidden for the whole cut, so ultimate-ready callouts, damage popups or quest toasts triggered during it must not pile up and flash on at 17.80; look at the first gameplay frames after the fade-up (18.00) in Session A for a burst of queued notices covering the player's return.
- **Check:** QA-LIF-02, QA-VIS-04

### L01-0124 · global
- **Path:** `11 UI and UX\Development Studies\UI and accessibility\Reduced motion with equivalent information.md`
- **Gist:** Reducing motion must keep the information motion carried; inventory motions by purpose and give each an equivalent alternative.
- **Verdict:** APPLIED
- **Applies to:** `GuiService.ReducedMotionEnabled` and `CameraShake = false` (no shake, no FOV punch), ReducedFlashes (× 0.4), Low graphics (half particles); C1 §1.4, C4 §3.8; QA-CAM-08, QA-ACC-01…08
- **How:** With reduced motion the two hits lose shake and FOV punch but keep the information: the hit-stop holds (τ freezes 3 and 4 frames), the warm flash at reduced strength, the shock ring and the audio stack still mark K-05 and K-06. S04's arc and roll are path, not shake, so they stay; if the owner wants a reduced-motion S04, that is a separate decision (open question 5).
- **Check:** QA-CAM-08, QA-ACC-01

### L01-0125 · —
- **Path:** `11 UI and UX\Development Studies\UI and accessibility\Safe areas and combat control reservations.md`
- **Gist:** Reserve platform and touch-control safe areas before placing combat UI; occupancy includes visual obstruction.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — no combat controls show during the cut; the picture's own safe box is L01-0076.
- **Check:** —

## 03 VFX\Development Studies\VFX production

### L01-0126 · FX-SUN, FX-DIVE, FX-VAULT
- **Path:** `03 VFX\Development Studies\VFX production\Beam texture motion across changing lengths.md`
- **Gist:** A Beam's texture flow must keep direction and scale as its length changes; test with an asymmetric texture; separate pattern speed from endpoint speed.
- **Verdict:** APPLIED
- **Applies to:** the Beams in BeastFX324: FX-SUN rays (`VFX_flare`, sky carrier), FX-DIVE and FX-VAULT wind strips (`VFX_wind_strip`); C4 §4.1, §4.6
- **How:** Wind strips on the vault and dive change length with body speed, so their `TextureMode` should be Wrap with `TextureLength` fixed (streak size constant) rather than Stretch, and their `TextureSpeed` must follow τ (scaled by the rate) so the strips slow with the bodies in FX-SLOW. FX-SUN rays sit at a fixed screen size, so Stretch is fine there.
- **Check:** QA-VFX-09, QA-VIS-02

### L01-0127 · FX-CLASH, FX-BOOM, FX-CRASH, FX-SLOW
- **Path:** `03 VFX\Development Studies\VFX production\Burst timing that survives variable playback speed.md`
- **Gist:** Author impacts as explicit Emit bursts tied to the release cue, separate from sustained layers and tails; test at slow, normal and fast playback and under interruption.
- **Verdict:** APPLIED
- **Applies to:** C4 §1.5 FX-SLOW contract; burst rows (half-open window (prev, cur], LATE 0.25, re-arm on rewind); particle `TimeScale` = C.Rate(t), 0.05 in holds
- **How:** Every impact is an `Emit(n)` burst fired when τ crosses its event (K-05 τ 7.0875, K-06 τ 7.3375, crash τ 8.1708), never a timed enable. "Slow, normal, fast playback" is literally the cut's slow-motion window: particles slow through `TimeScale`, and if emission does not slow with it (unverified, C4 R11) BeastFX324 multiplies `Rate` by TimeScale every frame. QA-VFX-09 checks the TimeScale curve; QA-VFX-03 checks 30/60/144 Hz agree within 10 %.
- **Check:** QA-VFX-03, QA-VFX-09, QA-VFX-04

### L01-0128 · FX-VAULT, FX-DIVE, FX-SLOW, FX-SPRINT
- **Path:** `03 VFX\Development Studies\VFX production\Emission space and inherited motion on moving heroes.md`
- **Gist:** Decide whether an effect belongs to the hero now or to where the hero was; separate inherited velocity from launch direction; clear old particles at discontinuities.
- **Verdict:** APPLIED
- **Applies to:** C4 §1.4 "Body" space (carrier placed at a witness each frame, particles world-space, no inherited velocity); FX-SPRINT puffs in A space; cuts at 2.60, 4.40, 6.60
- **How:** C4 takes the note's world-trailing choice: wakes and wind off the vault and dive are emitted at the body each frame but live in world space with zero `VelocityInheritance`, so they read as air left behind; foot puffs and the launch crater are A-space bursts at the contact. The doubles never teleport inside a shot, but S02's foe moves 90 studs between shots; clear body-space emitters when their actor jumps between segments so no trail draws across the sky.
- **Check:** QA-VFX-08, QA-VIS-02

### L01-0129 · FX-CLASH, FX-BOOM, FX-CRASH, FX-LAND1, FX-LAND2, FX-ROAR
- **Path:** `03 VFX\Development Studies\VFX production\Smoke occlusion envelopes around the contact point.md`
- **Gist:** Give smoke an occlusion envelope: where it may hide, when concealment peaks and when the target must be readable again; prefer rings with a clear centre to filled spheres.
- **Verdict:** APPLIED
- **Applies to:** FX-BOOM dust dome (S06), FX-CRASH dust column at X (10.20), FX-LAND2 dust past the S07 lens, FX-ROAR ground ring; C4 §1.6, §6
- **How:** Each dust layer gets an envelope: the K-06 dome expands as a shell with an open centre and never sits between the S05 lens and the two torsos; the crash column rises behind the foe from the S06 high lens; FX-LAND2's dust rolls past the S07 lens for under 0.7 s and clears before the rise at 11.20; FX-ROAR hugs the ground below his chin. Residue lasts 0.6–1.8 s and impact layers are gone within 2.0 τ-s (CLEANUP-01), matching the owner's quick dissipation.
- **Check:** QA-VIS-02, QA-CAM-05, QA-VFX-04

## 14 Studio Production\Knowledge\Development\World design

### L01-0130 · S03, S07, S08a
- **Path:** `14 Studio Production\Knowledge\Development\World design\Clutter clusters that leave movement and target silhouettes clear.md`
- **Gist:** Place clutter in purposeful clusters with open space between; quiet backgrounds behind engagement zones keep silhouettes readable.
- **Verdict:** REFERENCE
- **Applies to:** the 281 rubble (183 rocks) and mounds (14) at R radius 28–58; the sprint lane x = 0 (S03), L2 (S07), the rim (S08a)
- **How:** The set is fixed, so the question is framing: the sprint lane, L2 and the rim must have clear sand under the feet, and C2/C3 clearance checks the rocks against limbs (QA-ANI-13). Look in S03's wide and S07's low lens for rubble rocks breaking the leg silhouette at the plants.
- **Check:** QA-ANI-13, QA-VIS-02

### L01-0131 · S01, S03, S06, S09
- **Path:** `14 Studio Production\Knowledge\Development\World design\Landmark hierarchy from skyline to local doorway.md`
- **Gist:** Landmarks at several scales (skyline, mid route, local doorway) orient the viewer; protect a few dominant silhouettes and their viewing cones; atmosphere can hide them.
- **Verdict:** APPLIED
- **Applies to:** the hierarchy in this set: mesas and cliffs (skyline), the colosseum arcade and gate (mid), the NW lintel, columns and planted mace (local); C4 §2.5 Atmosphere; C1 §6
- **How:** The three scales carry geography across the cuts: the gate and arcade establish the −z end in S01 and S03, the NW lintel frames the sprint, the mesas and the sun anchor the S04 and S09 horizon. C4's Atmosphere density must leave the mesas visible behind the sun haze (the "landmark hidden by haze" failure), most of all in S09's final wide.
- **Check:** QA-VIS-02

### L01-0132 · S01, S04, S07, S08a, S09
- **Path:** `14 Studio Production\Knowledge\Development\World design\Reserving camera space inside detailed architecture.md`
- **Gist:** Plan a camera-space envelope beside the walking space; detailed architecture can block views even when floors are open.
- **Verdict:** APPLIED
- **Applies to:** brief §4.2 camera-safe volume (r < 58 below y 7; anywhere inside r < 120 above y 40); C1 §1.7; QA-CAM-04(a)
- **How:** The brief's camera-safe volume is this envelope for the 281 set, and C1 checks every lens between y 7 and 40 mesh by mesh. The obstruction this note names is exactly why S04 starts at y 11.6 above the toppled E and N capitals (y 5.9) and descends; the in-crater S08a lens must be checked against the crater rim prop (radius 5.8, height 1.18).
- **Check:** QA-CAM-04

### L01-0133 · S00
- **Path:** `14 Studio Production\Knowledge\Development\World design\Streaming research under the complete-world preference.md`
- **Gist:** Treat the owner's no-void, complete-world preference as an acceptance rule; map content presence per viewpoint; cinematic stages need their own readiness.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastStage324 at O324; `ServerStorage.OnDemand310.Beast324Assets` via AssetStreaming310; far dunes, mesas and cliffs (Ground 49, Mesas 10, Cliffs 24)
- **How:** The stage brings its own horizon (far dunes, 10 mesas, 24 cliffs and the 281 sky), so no shot looks into a void at O324: C1's backdrop audit must confirm every lens sees set or sky, never the empty far world, including S06's high wide. The asset folder is streamed on demand for this cut only, so the arena's own complete-world behaviour is untouched.
- **Check:** QA-LIF-06, QA-VIS-02

## 13 Tools and Plugins\Plugin Training

### L01-0134 · B1, B3, B5, B7; K-05, K-06
- **Path:** `13 Tools and Plugins\Plugin Training\Eclipse R6 animation workflow.md`
- **Gist:** Eclipse workflow for R6: duplicate the real rig, beat sheet (intent, load, travel, contact, follow-through, recovery), block extremes first, owner crouch and kick rules with stated FPS.
- **Verdict:** APPLIED
- **Applies to:** brief rule 10 (Eclipse for review and authoring, values typed into `BeastData324`); C2 §4 beat tables; all crouches
- **How:** C2's phase tables are written on the 60 fps grid in τ, which is the "state the FPS" rule (K-05 strike 4 frames = 0.067 τ-s; K-06 strike 7 frames). If Eclipse is used, it is for blocking and reviewing BB_RISE_PUNCH, BB_HAYMAKER and BB_FERAL_LAND on a duplicate of his real double (sB about 1.18 measured, not a stock rig), and the keys are transcribed into the data; Eclipse never exports an Animation asset (no uploads, QA-CON-05).
- **Check:** QA-ANI-08, QA-ANI-09, QA-CON-05

### L01-0135 · S00–S09
- **Path:** `13 Tools and Plugins\Plugin Training\Eclipse cameras layers and export.md`
- **Gist:** Decide why the camera moves before using Eclipse; one runtime camera owner; editor layers, module exports and constructors are unverified contracts, never invent an API.
- **Verdict:** CONSTRAINT
- **Applies to:** C1 `camera.shots` (the composer is the only camera writer); BeastDirector324; brief rule 10
- **How:** The composer's camera is the single owner: no Eclipse camera export, Forge shake or second script writes the camera CFrame during the cut. An Eclipse camera draft may inform C1's keys, but is transcribed as numbers; no `Eclipse.play` or module exporter is called at runtime.
- **Check:** QA-CAM-02, QA-CON-05, QA-LIF-05

### L01-0136 · global; K-01, K-03, K-08…K-12
- **Path:** `13 Tools and Plugins\Plugin Training\Eclipse curves contacts and twitch diagnosis.md`
- **Gist:** Diagnose twitch at its first divergence (editor, export, runtime); keep a contact ledger with a sole diagnostic point; compare orientations, not raw Euler numbers.
- **Verdict:** APPLIED
- **Applies to:** C8 §6 controls and §7.4 defect log; QA-ANI-05 far-face witnesses; QA-ANI-16 one-frame jitter
- **How:** For this cut the three stages are offline FK (C2's own numbers), the Edit harness and Play. A defect seen only in Play points at a competing writer on the doubles (C7 must confirm `CinematicActors104` leaves no Animator or animate script on the doubles), seen in Edit but not offline points at the composer copy. QA-ANI-05 measures the sole far face, not the leg centre, so the rim steps' toe pivots are not false slides; rotations are compared as quaternion angles.
- **Check:** QA-ANI-05, QA-ANI-16, QA-FPS-03

## 14 Studio Production\Studio Playbook

### L01-0137 · global; K-06
- **Path:** `09 Physics and Networking\Studio Playbook\Engineering and Physics\01 Combat contracts and legal state transitions.md`
- **Gist:** Describe each move's observable promise; a cinematic must not extend the damage window or add hits; commit points, half-open intervals and generation-safe cleanup.
- **Verdict:** CONSTRAINT
- **Applies to:** K-06 = DamageAt 9.30 (one event); the cue rule (half-open windows, LATE 0.25); BeastDirector324 restore; QA-DMG-01
- **How:** The cut keeps one consequence, the server's damage at 9.30; the clash at 9.00 deals nothing and no visual adds a hit. Cues and bursts use half-open intervals (prev, cur], so a frame landing exactly on 9.30 fires the blow stack once. Restore releases only what this scene acquired, checked by the `lease` and `interrupt` probes.
- **Check:** QA-DMG-01, QA-AUD-04, QA-LIF-05

### L01-0138 · B1, B3, B4, B6, B7; K-07
- **Path:** `09 Physics and Networking\Studio Playbook\Engineering and Physics\03 Gravity impulses constraints and responsive motion.md`
- **Gist:** Pick the motion contract first (impulse, force, maintained velocity, visual arc); keep units explicit; v0y = √(2Gh), t_apex = v0y/G; check nonfinite values.
- **Verdict:** APPLIED
- **Applies to:** ballistic segments in τ with gCine = 60 (brief §9.3): vault P0 → L1, launch L → K, recoil K → L2; the foe's knock-down (C3 g 36); C2 conflict 6; QA-ANI-14
- **How:** Every arc is a visual ballistic on the double, not engine physics: x(τ) = x0 + v0·τ − ½g·τ². Check: launch vy 52.2 at g 60 gives an apex 22.7 above the 2.5 start, which lands the torso at about 25.2, matching contact at K just after the apex (C2 conflict 6). The composer rejects a nonfinite or zero-duration segment at `Load`; QA-ANI-14 fits a parabola per axis (lateral ≤ 0.05 studs/s², vertical g ± 1 %). No `Workspace.Gravity` change and no force on any real character.
- **Check:** QA-ANI-14, QA-CON-02

### L01-0139 · —
- **Path:** `07 Game Design and Combat\Studio Playbook\Player Experience\01 Prove the ordinary fight is worth repeating.md`
- **Gist:** Judge whether an ordinary exchange gives a satisfying, readable, repeatable decision, using paired playtests and baselines rather than spectacle.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — ordinary-fight design and playtesting; its warning that dust must not out-shout the next threat applies only inside a match, after the cut ends.
- **Check:** —

## 14 Studio Production\Knowledge\Topics

### L01-0140 · —
- **Path:** `14 Studio Production\Knowledge\Topics\Animation and body mechanics.md`
- **Gist:** Navigation hub linking the support, weapon ownership, anticipation and arc concepts with deeper studies and reference cards.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — hub; its four concepts are applied at L01-0023, L01-0034, L01-0045 and L01-0048.
- **Check:** —

### L01-0141 · —
- **Path:** `14 Studio Production\Knowledge\Topics\Arena combat and counterplay.md`
- **Gist:** Navigation hub for startup, threat and confirmed-outcome concepts and combat reference cards.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — hub; the outcome rule is L01-0029, the gameplay rule NA at L01-0044.
- **Check:** —

### L01-0142 · —
- **Path:** `14 Studio Production\Knowledge\Topics\Character identity and roster research.md`
- **Gist:** Navigation hub connecting heroes to dossiers, identity concepts and character reference cards.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — hub; identity concepts at L01-0027 and L01-0042; the Battle Beast and Thragg dossiers are in B04/B08.
- **Check:** —

### L01-0143 · S00–S09
- **Path:** `14 Studio Production\Knowledge\Topics\Cutscenes and cinematography.md`
- **Gist:** Hub: every shot should reveal action and return control coherently; routes to shot-purpose and camera-ownership concepts and 31 cinematic reference cards.
- **Verdict:** REFERENCE
- **Applies to:** C1, C6 §6–§7 reference map
- **How:** Its concepts are applied at L01-0026 and L01-0041. Its reference routes point C6 to the cards most relevant here: R026 Wydkendrixk (M5, the quality bar), R028 Asta (controlled spectacle around one release), R040 Gravity (spatial legibility in a suspended world, useful for S04's hanging debris). C6 opens those cards' frames before citing them.
- **Check:** QA-VIS-02

### L01-0144 · —
- **Path:** `14 Studio Production\Knowledge\Topics\Maps and environmental composition.md`
- **Gist:** Navigation hub for modular kits, arena landmarks and map composition studies.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — hub; set-related framing is covered at L01-0024, L01-0036 and L01-0131.
- **Check:** —

### L01-0145 · —
- **Path:** `14 Studio Production\Knowledge\Topics\Modeling and materials.md`
- **Gist:** Navigation hub for silhouette, texel-density and smooth-model studies.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — hub; the smooth-model constraint on close props is L01-0108.
- **Check:** —

### L01-0146 · —
- **Path:** `14 Studio Production\Knowledge\Topics\Performance and reliability.md`
- **Gist:** Navigation hub for performance budgets, cleanup and profiling studies.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — hub; budgets at L01-0037, cleanup at L01-0046.
- **Check:** —

### L01-0147 · —
- **Path:** `14 Studio Production\Knowledge\Topics\Production pipeline and constraints.md`
- **Gist:** Navigation hub for export contracts and evidence freshness.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — hub; applied at L01-0033 and L01-0038.
- **Check:** —

### L01-0148 · —
- **Path:** `14 Studio Production\Knowledge\Topics\Reference study navigator.md`
- **Gist:** Navigation list of the 100 Quality Expansion reference cards (R001–R100), pointing to evidence-level and comparison guidance.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — a list; the cards themselves are ledgered in B04, and the route to the relevant ones is L01-0143.
- **Check:** —

### L01-0149 · —
- **Path:** `14 Studio Production\Knowledge\Topics\Research evidence and experiments.md`
- **Gist:** Navigation hub for evidence levels, controlled comparisons and study templates.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — hub; applied at L01-0030 and L01-0032.
- **Check:** —

### L01-0150 · —
- **Path:** `14 Studio Production\Knowledge\Topics\UI and interaction design.md`
- **Gist:** Navigation hub for UI state, responsive HUD and the approved UI guide.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — no HUD during the cut; the letterbox and subtitle rules come from the owner (brief rule 8).
- **Check:** —

### L01-0151 · —
- **Path:** `14 Studio Production\Knowledge\Topics\VFX and readable spectacle.md`
- **Gist:** Navigation hub for effect phases, screen occupancy, carrier choice and beam endpoints.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — hub; its concepts are applied at L01-0025, L01-0028, L01-0031 and L01-0040.
- **Check:** —

## References

### L01-0152 · S01–S09; FX-CLASH, FX-BOOM, FX-LAUNCH, FX-SLOW
- **Path:** `91 Shared References\Reference Collections\Cutscene and VFX references.md`
- **Gist:** The owner's quality bar from eight sampled videos (Sukuna, Asta, Rell Seas gravity, a camera-rig tutorial, JJS, Chromatic Opus, two packs) plus a shot, camera, post and VFX playbook.
- **Verdict:** APPLIED
- **Applies to:** M5 (brief §3.6); S04 (Rell Seas floating rocks → FX-LAUNCH rocks hanging in the slow motion; Asta's stillness before the hit → the hush 9.18–9.30); S05 layering; S06 sky-scale wide; FX clear-out; C1, C4, C6 §6
- **How:** Taken: hold still before the big hit (the slow window plus the hush), physical rocks lifting and hanging around the fighters (the 281 Slab/Debris props on τ tracks), five-plus layers per hit (flash, ring, vertical, sparks, dust), shake only on impacts, a Dutch tilt for intensity (S04's +6.98°), everything cleared within 1.5–2 s, HUD hidden, full restore. Superseded by later owner rules (brief §1.2): the mesh-effect recipes, Neon cores and torus rings (non-mesh rule 2026-10-17), white impact-frame strobes and white-outs (no white), `AnimationTrack:AdjustSpeed` slow motion (the τ rate map replaces it), and bloom threshold 0.9 (the brief requires ≥ 1.25).
- **Check:** QA-VFX-01, QA-VFX-02, QA-VFX-06, QA-VIS-02

### L01-0153 · —
- **Path:** `91 Shared References\Reference Collections\DC cinematic prompt package.md`
- **Gist:** Record of four DC prompt packages (Flash laps, Superman to space, Green Lantern corps, Batman and the Batmobile) with 30 preserved owner images.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — DC hero briefs; its "Superman flying strike" and contact images are other characters' staging, already superseded by their built cuts.
- **Check:** —

### L01-0154 · B1, B3, B7
- **Path:** `91 Shared References\Reference Collections\Owner screenshots.md`
- **Gist:** Chronological gallery of every image the owner sent (2026-10-03 to 2026-10-10), uncaptioned.
- **Verdict:** REFERENCE
- **Applies to:** BB_FERAL_LAND, BB_LOAD (crouch look); C2 receipts
- **How:** None of the listed images is captioned for this cut; the owner image that matters here, the tucked-leg crouch reference `91 Shared References/Reference Collections/owner-screenshots/r6-crouch-tucked-leg-20261017.png`, sits in the same folder but postdates this gallery. C2 cites that image (receipt) for both three-point landings and the load; open it when reviewing those poses.
- **Check:** QA-ANI-09, QA-VIS-02

### L01-0155 · —
- **Path:** `91 Shared References\Reference Collections\VFX and animation deep dive index.md`
- **Gist:** Index to the VFX and animation deep dives, the tutorial catalog, the earlier reference library and the DC prompts, with their verification scope.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — an index; the animation deep dive is L01-0160 and the libraries are L01-0156/L01-0157.
- **Check:** —

### L01-0156 · FX-SLOW, FX-CLASH, FX-BOOM
- **Path:** `91 Shared References\Reference Collections\VFX and animation tutorial catalog.md`
- **Gist:** Catalogue of twenty downloaded VFX, camera and animation tutorials with sampled-frame studies (particles, beams, flipbooks, Forge, timing, weight, foot contact).
- **Verdict:** REFERENCE
- **Applies to:** C4 (flipbook `VFX_smoke_flip4x4` OneShot, Forge authoring), C2 (weight, foot contact); C6 receipts
- **How:** Two items inform this cut: the "One Shot Dissipate" flipbook lesson for the dust wall and roar sheet (OneShot Grid4x4 playback, padding, frame alignment) and Sir Wade's heavy-weight study for the haymaker and the feral landings (effort and recovery rather than slowing the whole move). Look at their contact sheets before tuning FX-BOOM's dust and BB_HAYMAKER's follow-through; the catalog itself certifies nothing at runtime.
- **Check:** QA-VIS-02

### L01-0157 · FX-CLASH, FX-BOOM, FX-SLOW, FX-ROAR; S05
- **Path:** `91 Shared References\Reference Collections\VFX and cinematic research library.md`
- **Gist:** The three owner-liked clips (purple burst, red/black strike, red radial detonation) studied as gather, release, wake, ring and fast clear-out, plus eight tutorials and engine facts.
- **Verdict:** APPLIED
- **Applies to:** M4 (brief §3.6); FX-CLASH (thin ring across the axis, crescents), FX-BOOM (dome, double ring, ground ring), FX-SLOW crescent wakes; C4 §1.6; C6 §5
- **How:** The owner's liked construction carried into tawny and sand: one primary shape with interleaved tapered crescents (`crescent_thin`), the ring as the largest diameter, a short-lived bright accent then a quick clear. The library's "do not read red as blood" warning becomes QA-VFX-07 (no hue in 340°–20° above saturation 0.35). Its five-phase starting ranges (0.10–0.25 s gather, 0.03–0.08 s accent, 0.15–0.40 s primary, 0.25–0.70 s fade) are C4 §1.6's basis. Its mesh-core proposal is superseded by the non-mesh rule.
- **Check:** QA-VFX-07, QA-VFX-02, QA-VIS-02

### L01-0158 · S01, S03, S06, S09
- **Path:** `91 Shared References\Reference Collections\Wydkendrixk cinematic reference.md`
- **Gist:** Sampled study of the owner's Roblox cinematic clip: motivated camera, changing shot size, silhouettes, parallax, preparation before release and time for consequences; avoid its smoke-covered contacts.
- **Verdict:** APPLIED
- **Applies to:** M5; S01 (low framing and silhouette against the sky), S03 (scale change, approach geography), S06 (the largest view for the largest consequence), S07–S09 (a quieter reset, then a held result); C1, C6 §6
- **How:** The cut's arc follows its lessons: establish geography before the collision (S03 shows both on one line under the lintel), the biggest wide for the boom (S06), a quieter reset (S07–S08a) before the second peak (the roar), and an image that settles (S09, 3.4 s). Its weaknesses are rules here: no smoke over the contact frames at 9.00 and 9.30, exposure recovered promptly after each warm flash, and an explicit triumphant final pose (owner preference).
- **Check:** QA-VIS-01, QA-VIS-02, QA-VFX-06

## UI

### L01-0159 · —
- **Path:** `11 UI and UX\SMASH UI\UI direction - Inked Steel.md`
- **Gist:** The owner-approved UI skin: machined gunmetal and bevelled gold under comic ink outlines, soft shadows, halftone in shadows, Bangers only for big callouts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — the HUD is hidden during the cut and brief rule 8 forbids comic treatment (no Bangers callouts, halftone or captions) in the cinematic.
- **Check:** —

## Workflows

### L01-0160 · B1, B3–B9; S00–S09
- **Path:** `02 R6 Animation\Production Guides\Animation deep dive.md`
- **Gist:** Long guide: name visible causes, fix the rig contract, block poses before curves, contact phases, transitions, jump and landing arcs, fast contact-driven combat, reactions, camera as action, one owner per joint, Inspect-Fix-Test-Improve-Report.
- **Verdict:** APPLIED
- **Applies to:** C2 (§3 pose library, §4 beats), C3 (reactions), C1 (camera), C7 (ownership), C8 (evidence pack, report)
- **How:** Its §6 governs the airborne beats: the vault, launch and recoil poses must explain the real ballistic root, the landings transfer momentum (first contact, compression, overshoot, settle), and a heavy hero recovers with little wobble but a strong environmental consequence (FX-LAND1/FX-LAND2). §7: the receiver reacts at the shared contact landmark (QA-ANI-18), and §7's hit-stop questions (who freezes, what continues, how time resumes) are answered by the τ holds. §11: one writer per joint, so the doubles carry no Animator and the composer is the only pose writer. §12: the report uses FIXED, IMPROVED, TESTED, FOUND, NEXT honestly, saying which checks were Edit-only.
- **Check:** QA-ANI-05, QA-ANI-14, QA-ANI-18, QA-VIS-01

### L01-0161 · global
- **Path:** `02 R6 Animation\Production Guides\Animation quality workflow.md`
- **Gist:** The owner's Inspect, Fix, Test, Improve, Report workflow and defect list (foot sliding, snapping, transitions, hit reactions, clipping), plus the warning that reading it never authorizes edits and animation199 stays reverted.
- **Verdict:** CONSTRAINT
- **Applies to:** Phase C process (brief §9.9, §12); C8 §10 report template
- **How:** The build follows Inspect → Fix → Test → Improve → Report per vertical slice and ends with the FIXED • IMPROVED • TESTED • FOUND • NEXT report. Its defect list is the target list of QA-ANI-01/05/12/18, and its correction (R6 cannot have IK knees; smoothness is not uniform easing) is why C2 keys rigid poses with linear strike segments. Nothing in the cut touches the reverted animation199 files or approved locomotion (QA-CON-05).
- **Check:** QA-ANI-01, QA-ANI-05, QA-CON-05

### L01-0162 · S00–S09; B0–B9
- **Path:** `01 Cutscenes\Production Guides\Cinematic master prompt.md`
- **Gist:** Reusable direction prompt: task card, reference study, a sequence plan with three scale levels and a quiet beat before the biggest release, per-shot contracts, choreography before effects, causal VFX, restrained light, event-synced audio, safe integration, honest reporting.
- **Verdict:** APPLIED
- **Applies to:** brief §3 (signature moment: the splash; progression: approach, convergence, suspension, release, consequence), §5–§6; C1 shot contracts; C4; C5; Appendix A
- **How:** Flexible guidance, adapted not copied (owner 2026-10-11): the 30 s template becomes 18 s around one clash. Taken: the signature image (the S04 splash), three scale levels (close S05, full-body S03, environment S06), the quieter beat before the release (slow window and the hush), shot contracts in C1, bodies before effects (brief §9.9 slice 3 with effects off), contact view that exposes the hit, cues on visible events, and §12's warning that a speed ramp must remap animation, camera, cues and DamageAt coherently, which is the τ map. Its §8 line "authored meshes for large waves, rocks and destruction" is superseded for effects by the 2026-10-17 non-mesh rule (rocks and slabs remain props). Section-by-section mapping is in Appendix A.
- **Check:** QA-CAM-11, QA-FPS-02, QA-VIS-01, QA-VIS-02

### L01-0163 · global
- **Path:** `14 Studio Production\Workflows\Compliance\rules_E_research.md`
- **Gist:** 160 distilled rules (E-001…E-160) from the Intensive Research, Deep Archive and Quality Expansion slices: ANIM, VFX, CAMERA, TIMING, LIGHT, CLEANUP, with checks and hero flags.
- **Verdict:** APPLIED
- **Applies to:** source rules behind Appendix A's checklist ids; directly: E-035 (Thragg flight shoulder-led → TG_DIVE), E-096 (sand impacts: low dust front, a few darker grains, small accent, no glow after → FX-LAND1, FX-LAUNCH, FX-CRASH), E-054 (quiet interval before the biggest release → the hush), E-061 (impact along the force direction → FX-BOOM oriented along −z and down)
- **How:** Most E-rules reach the cut through the merged checklist (L01-0168). Four apply directly and are not otherwise explicit in C3/C4: TG_DIVE must lead with the shoulder and chest along the dive vector with the head aimed along travel (E-035); every sand impact keeps its glow to the accent only, so C4's FX light must be back to 0 before the dust residue (E-096); the K-06 burst scatters along the knock-down direction, not radially (E-061); emitter counts and brightness drop in the window before 9.30 (E-054).
- **Check:** QA-VFX-08, QA-VFX-04, QA-VIS-02

### L01-0164 · global
- **Path:** `01 Cutscenes\Production Guides\Gojo makeover - director prompt.md`
- **Gist:** Gojo kit and Unlimited Void brief: JJK references, ma pauses, panel rhythm, impact frames, geometric effects, a 38 s ultimate, plus engineering lessons (no runtime fidelity writes, no mid-line comments, Studio rules).
- **Verdict:** CONSTRAINT
- **Applies to:** BeastDirector324, BeastStage324, BeastFX324 code rules; QA-CON-05; Studio rules (brief §1.3)
- **How:** The creative content is Gojo's (NA-OTHER-HERO; its manga panels, title cards and focus lines are forbidden here by brief rule 8). Its engineering lessons bind this build: never write CollisionFidelity or RenderFidelity at runtime (it broke Sukuna 315 on clients), never put an inline `--` comment mid-line, at most two Studio agents, agents never start or stop Play, back up every edited script. The "ma" principle (a held silence before the release) is the 9.18–9.30 hush.
- **Check:** QA-CON-05, QA-AUD-03

### L01-0165 · B3, B4, B5
- **Path:** `01 Cutscenes\Production Guides\Spider-Man cutscene prompt.md`
- **Gist:** Older 32 s Web of Manhattan brief: one coherent location, named anchors, web states, a slingshot launch, a half-speed approach mapped across all layers, one kick payoff at 22.70, honest acceptance.
- **Verdict:** REFERENCE
- **Applies to:** S03 launch (6.20), S04 slow window, S05 contact; C1, C3, C7
- **How:** Spider-Man's own content is NA-OTHER-HERO; three directions transfer. Its slow approach says hero, target, camera and effect cues must share one deliberate time mapping (our τ map), and the payoff must not move off the server event. Its slingshot rule (launch along the visible tension geometry, the quietest concentrated beat just before release) matches BB_LOAD at 5.85–6.20 and the hush. Its warning against long unsupported flight fits the launch-to-clash interval: 2.8 s real but only 0.89 τ-s, so the airborne body must keep moving visibly in τ (QA-ANI-19).
- **Check:** QA-FPS-02, QA-ANI-19, QA-ANI-14

### L01-0166 · S05; K-05, K-06
- **Path:** `01 Cutscenes\Production Guides\Spider-Man makeover - director prompt.md`
- **Gist:** Spider-Man 316–319 makeover: elastic web system, kit, and the v319 cinematic as planned and built, with a measured review log and paid-for lessons (fidelity writes, inline comments, white, doubles' visibility).
- **Verdict:** CONSTRAINT
- **Applies to:** BeastDirector324 dress (doubles keep the live costume, no second head), C8 review process; QA-CON-05, QA-VFX-04
- **How:** Its lessons list binds: no runtime fidelity writes, no mid-line comments, key lights peak about 2 and Bloom threshold ≥ 1.25 (the brief's §9.8 values), no finger models, and the double keeps the live character's visibility (no second head under a costume head, no smile under a mask), which matters for Battle Beast's mane and a masked foe. v319's review log is the model for C8 §7.4: per-shot fixes found by looking (cameras on the wrong side, a target snapping 127° on a slam, swings flipping an arm). Its "web-yank flying kick" staging is Spider-Man's own and not reused.
- **Check:** QA-CON-05, QA-VFX-04, QA-VIS-02

### L01-0167 · S04, S05, S06
- **Path:** `01 Cutscenes\Production Guides\Sukuna ultimate - director prompt.md`
- **Gist:** Sukuna's Malevolent Shrine brief: stillness against destruction, ma before the release, a splash-page wide, the longest hold before Fuga, about 18 s long with one damage event.
- **Verdict:** REFERENCE
- **Applies to:** brief §3.4 length; S04 (the held splash), S05 (release after the held anticipation); C5 silence design
- **How:** It is a precedent for an 18 s ultimate built around one release, and for "the biggest action gets the longest anticipation": here the slow window is the hold and the release comes at full speed. Its blood pool, skulls, title cards, panel overlays and white-core slash beams are all excluded by brief rules 2, 8 and 5.
- **Check:** QA-VIS-01

### L01-0168 · global
- **Path:** `14 Studio Production\Workflows\VFX and animation compliance checklist.md`
- **Gist:** The authoritative 190-id cutscene pass/fail list (O-01…O-14, ANIM, TIMING, CAMERA, VFX, LIGHT, CLEANUP, PROCESS) with AUTO checks and a superseded-rules table.
- **Verdict:** CONSTRAINT
- **Applies to:** every QA id of brief §10 and C8; Appendix A maps each checklist id to a 324 QA id, a manual check, NOT-APPLICABLE or SUPERSEDED
- **How:** C8 records every id as pass, fail or not run with an evidence path (O-05). Three ids conflict with the brief's locked items and are SUPERSEDED for this cut by the owner's 2026-10-24 request and brief §11: TIMING-01 (about 40 s; ours is 18.00 as argued in §3.4 under the 2026-10-19 "not longer duration" line), TIMING-03 (climax hit-stop ≤ 2 frames, no slowed approach; ours holds 3 and 4 frames after a requested slow approach) and TIMING-04 (slow motion ≤ 1 s; ours is 2.35 s). O-10's "the final punch is never slowed" still holds: K-06 plays at full speed from 8.75. See open question 3.
- **Check:** QA-CON-01, QA-FPS-02, QA-ANI-19, QA-VIS-01

## Appendix A — The compliance checklist and the master prompt, line by line

Ledger plan §4 asks that each line of the [compliance checklist](../../../../14%20Studio%20Production/Workflows/VFX%20and%20animation%20compliance%20checklist.md) (L01-0168) and the [cinematic master prompt](../../../../01%20Cutscenes/Production%20Guides/Cinematic%20master%20prompt.md) (L01-0162) map to a 324 QA id or be SUPERSEDED. "Manual" means a QA-VIS review item in C8 §7; "NA" means the rule's subject does not occur in this cut. Thresholds that differ from the brief are noted; the stricter one applies unless the brief locks the value.

### A.1 Checklist: owner hard rules

| Id | 324 mapping | Note |
|---|---|---|
| O-01 | QA-VFX-01 | every effect layer non-mesh |
| O-02 | QA-VFX-01 | C4 §5 props (rocks, slabs, PillarCrack, craters, mace) are the declared meshes |
| O-03 | QA-ANI-08, QA-ANI-09 | BB_FERAL_LAND, BB_LOAD, braced roar |
| O-04 | NA | no kicks; the whole-body principle carries to both punches (QA-ANI-09) |
| O-05 | QA-VIS-04 (C8 audit table) | every id pass, fail or not run with evidence |
| O-06 | NA | Green Lantern only |
| O-07 | QA-ANI-01, QA-ANI-05, QA-ANI-16, QA-VIS-01 | |
| O-08 | chapter receipts; QA-VIS-02 | |
| O-09 | SUPERSEDED | 18.00 s by brief §3.4 under the 2026-10-19 owner line |
| O-10 | QA-FPS-02 (holds); partly SUPERSEDED | hit-stops kept; "hit-stops replace slow motion" yields to the owner's 2026-10-24 explicit slow-motion request; the final punch stays at full speed |
| O-11 | QA-CON-05, QA-DMG-01 | the cut is the G ultimate; no control writes on real characters by our modules |
| O-12 | QA-AUD-02; manual | plain-white captions, letterbox 10 % |
| O-13 | QA-VFX-02, QA-VFX-04, QA-VFX-06, QA-VFX-07 | craters persist only to 17.80 (CLEANUP-01 exception) |
| O-14 | QA-CON-05 | protected modules byte-identical |

### A.2 ANIM

| Id | 324 mapping | Note |
|---|---|---|
| ANIM-01 | QA-ANI-01 | 30°/frame at 60 fps (stricter than the checklist's 30 fps) |
| ANIM-02 | QA-ANI-16 | |
| ANIM-03 | QA-ANI-03 | spins declared with total and direction |
| ANIM-04 | QA-ANI-04 (report only) | Proposal for C8: gate root translation pops (step > 0.25 and > 3× neighbours outside declared impulses) instead of only reporting |
| ANIM-05 | QA-ANI-05 | identical thresholds |
| ANIM-06 | QA-ANI-07 | ours ≤ 0.1 below while planted; checklist 0.05 on every grounded frame (stricter: adopt 0.05 for non-planted grounded frames) |
| ANIM-07 | QA-ANI-07 | |
| ANIM-08 | QA-ANI-01, QA-ANI-03 across cut frames | no declared time jumps at cuts |
| ANIM-09 | QA-ANI-05; C2 step ledger | rim steps K-09…K-11 |
| ANIM-10 | QA-ANI-08 | |
| ANIM-11 | QA-ANI-08, QA-ANI-05 | |
| ANIM-12, ANIM-13 | NA | no kicks |
| ANIM-14 | QA-ANI-09 | K-06 torso Root Y −6 → +34 |
| ANIM-15 | QA-ANI-10 | ours ±0.2; checklist −0.02…+0.10 for surfaces (K-06 chest face uses the tighter band) |
| ANIM-16 | QA-ANI-18 | |
| ANIM-17 | QA-ANI-12, QA-ANI-13 | |
| ANIM-18 | QA-ANI-05 on the mace grip 1.43–1.80 | |
| ANIM-19 | manual + C7 D20 | mace world CFrame continuous at the 1.50 detach |
| ANIM-20 | QA-ANI-19a; manual | vault, dive, launch carry lean |
| ANIM-21 | QA-ANI-16; C2 §7 noise cap 2° | |
| ANIM-22 | manual (S09 14.60–17.50) | final hold far above 1 s |
| ANIM-23 | QA-CON-05 | no smoothing passes in composer or director |
| ANIM-24 | QA-CON-05 | R6 joints only |
| ANIM-25 | C3 §3 contact ledger | exists |
| ANIM-26 | C2 §3 pose library; manual | |
| ANIM-27 | QA-VIS-01 | effects-off pass |
| ANIM-28 | QA-ANI-10 | both actors in arena space A |
| ANIM-29 | NA | no weapon strikes; the mace is planted, not swung |
| ANIM-30 | QA-CON-05; C7 ownership table | |
| ANIM-31 | QA-ANI-09; manual | jab then haymaker change intention |
| ANIM-32 | QA-ANI-14 | |
| ANIM-33 | manual | heavy hero: longer settle |
| ANIM-34 | manual; QA-CAM-05 | mane, foe capes |
| ANIM-35, ANIM-36, ANIM-37 | NA | no casts, mechanisms or ensembles |
| ANIM-38 | QA-ANI-01; C2 blendOut rule | |
| ANIM-39 | QA-CON-05 | LocoPack322, Anim323 unchanged |
| ANIM-40 | NA | no AnimationTracks (QA-CON-05 forbids Animation/Animator) |
| ANIM-41, ANIM-42 | NA | no Blender bake or export; witness controls in C8 §6 instead |
| ANIM-43 | manual | grayscale silhouette pass |

### A.3 TIMING

| Id | 324 mapping | Note |
|---|---|---|
| TIMING-01 | SUPERSEDED | brief §3.4 (18.00 s) |
| TIMING-02 | QA-CON-01, QA-DMG-01 | one damage event at 9.30 |
| TIMING-03 | SUPERSEDED | brief §8.2 locks 3- and 4-frame holds after a requested slow approach (open question 3) |
| TIMING-04 | SUPERSEDED (≤ 1 s); one-transform clause → QA-FPS-02, QA-VFX-09, QA-CAM-11 | 2.35 s owner-requested window |
| TIMING-05 | manual | clash and blow count as one deliberate group |
| TIMING-06 | QA-ANI-09 | strikes 4 and 7 frames |
| TIMING-07 | manual | S04 8.10–8.40 hold is declared |
| TIMING-08 | QA-AUD-02 | two lines, never overlapping |
| TIMING-09 | manual | |
| TIMING-10 | QA-AUD-03 | the hush and the slow window |
| TIMING-11 | QA-CON-02 | brief §8.3 event names |
| TIMING-12 | QA-FPS-03 | |
| TIMING-13 | QA-CON-01, QA-CON-02 | Timing = nil; τ map applied once |
| TIMING-14 | QA-ANI-19b, QA-CAM-08 | holds touch only τ |
| TIMING-15 | QA-VFX-02; C4 §1.6 | flashes 2 frames |
| TIMING-16 | QA-AUD-04, QA-VFX-08 | |
| TIMING-17 | manual | brief §3.1 logline |
| TIMING-18 | manual | the planted mace set up in S01, paid off in S03/S09 |
| TIMING-19 | manual | the slow rise is the charge; no release before 9.00 |
| TIMING-20 | QA-CON-05, QA-LIF-03 | |

### A.4 CAMERA

| Id | 324 mapping | Note |
|---|---|---|
| CAMERA-01 | QA-CAM-04 | |
| CAMERA-02 | QA-CAM-02, QA-CAM-07 | ours ≤ 6°/frame at 60 Hz; add the 10°-from-vertical guard (L01-0077) |
| CAMERA-03 | QA-CAM-03; C1 §1.3 | |
| CAMERA-04 | QA-CAM-06 | |
| CAMERA-05 | QA-CAM-01, QA-CAM-06 | no cut under a flash |
| CAMERA-06 | C1 §5 lens table | vFOV 38–62 |
| CAMERA-07 | QA-CAM-08; C1 §1.4 | the roar's 0.6 s rumble exceeds 0.25–0.4 by design (declared) |
| CAMERA-08 | QA-CAM-11 | S04 partial 40.7° arc |
| CAMERA-09 | QA-CAM-01, QA-CAM-05 | nearest cuts are 15 frames from K-05/K-06 |
| CAMERA-10 | C1 §5 subject share; manual | |
| CAMERA-11 | manual | Proposal for C1: S04's 6.60–8.10 segment changes orbit, aim (mix → fixed), FOV 56 → 44.1 and roll 0 → 6.98 together; stagger the FOV and roll into the last 0.5 s of the deceleration (open question 4) |
| CAMERA-12 | C1 §3 shot contracts | |
| CAMERA-13 | arena space A | |
| CAMERA-14 | QA-LIF-05; C7 | single writer |
| CAMERA-15 | QA-CAM-08 | |
| CAMERA-16 | manual | S05 close, S03 full body, S06 widest |
| CAMERA-17 | manual | S03 lintel parallax |
| CAMERA-18 | manual | S03 wide before S04/S05 |
| CAMERA-19 | QA-CAM-05; manual | |
| CAMERA-20 | C1 aim targets and DOF | |
| CAMERA-21 | QA-CAM-05 | four aspects |
| CAMERA-22 | manual | the splash is the signature image mid-cut; S09 must still be the strongest resolution image |
| CAMERA-23 | SUPERSEDED | brief §8.3 locks returnCover 17.50 / restore under black 17.80 (0.30 s of black after a 2.9 s final hold) |
| CAMERA-24 | manual | Proposal for C8: one fixed side diagnostic camera per shot in the effects-off pass |
| CAMERA-25 | manual | crescents not edge-on in S05 (L01-0021) |
| CAMERA-26 | QA-NET-01 | participants only |
| CAMERA-27 | manual; C4 §2.5 sky | |
| CAMERA-28 | QA-CAM-01, QA-ANI-18 | |

### A.5 VFX

| Id | 324 mapping | Note |
|---|---|---|
| VFX-01 | QA-VFX-01 | |
| VFX-02 | manual | |
| VFX-03 | C4 §9 fx rows | the layer table |
| VFX-04 | manual; L01-0031 | |
| VFX-05 | C4 §1.6 | |
| VFX-06 | QA-VFX-08 | |
| VFX-07 | QA-VFX-08 | always a confirmed hit inside the cut |
| VFX-08 | C4 §4.8–§4.9 | |
| VFX-09 | QA-VFX-03; code review | Emit per event |
| VFX-10 | C4 §1.4 spaces | |
| VFX-11 | QA-VFX-09; property audit | TimeScale 0.05 in holds is inside 0–1 |
| VFX-12 | manual; L01-0126 | |
| VFX-13 | NA | no lightning |
| VFX-14 | NA unless a Trail is added | Trails reviewed in Play only (L01-0003) |
| VFX-15 | manual | `VFX_smoke_flip4x4` OneShot |
| VFX-16 | QA-VFX-01 | bank ids only, no new textures |
| VFX-17 | manual | |
| VFX-18 | manual | FX-DIVE streaks |
| VFX-19 | QA-LIF-04, QA-FPS-03 | seeded per cast |
| VFX-20 | QA-CAM-05; manual | |
| VFX-21 | manual | Proposal for C8: compute burst diameter / frame height at 9.00 and 9.30 from the S05 lens (< 60 %) |
| VFX-22 | manual; L01-0129 | |
| VFX-23 | QA-VFX-06 | clash and boom overlap |
| VFX-24 | QA-VFX-07 | tawny, sand, warm sun |
| VFX-25 | manual | |
| VFX-26 | C4 §4.9 ground ring arrival | the BOOM ground ring fires when the front reaches the floor (0.2333 τ-s), satisfying "no ring under an airborne hit" |
| VFX-27 | NA | no hitbox inside the cinematic |
| VFX-28 | manual | |
| VFX-29 | C4 §5 families | |
| VFX-30, VFX-31, VFX-32, VFX-33 | NA | no afterimages, auras, constructs or shields |
| VFX-34 | QA-VFX-04 | FX-SUN core reads with bloom low |
| VFX-35 | manual; L01-0163 (E-096) | sand impacts |
| VFX-36 | NA | |
| VFX-37 | QA-LIF-02 | Lighting writes only by the stage, restored |
| VFX-38 | QA-VIS-01 | |
| VFX-39 | QA-VIS-01…04, QA-ACC-01…08 | |
| VFX-40 | brief §9.9 | |
| VFX-41 | manual | one brightest accent per moment |
| VFX-42 | NA | no emissive props |
| VFX-43 | QA-CON-05 | no invented Forge calls |
| VFX-44 | manual vs M4 | construction carried into tawny |

### A.6 LIGHT, CLEANUP, PROCESS

| Id | 324 mapping | Note |
|---|---|---|
| LIGHT-01 | QA-VFX-02, QA-VFX-06 | brief bloom threshold ≥ 1.25 is stricter than 0.9 |
| LIGHT-02 | QA-VFX-06; manual | |
| LIGHT-03 | manual | sun rim on the foe, no Highlight outline |
| LIGHT-04 | manual | |
| LIGHT-05 | QA-VFX-04 | brief ≤ 3 lights, brightness ≤ 2 (stricter) |
| LIGHT-06 | QA-LIF-02 | |
| LIGHT-07 | manual | |
| LIGHT-08 | QA-CAM-08, QA-ACC-01…08 | |
| LIGHT-09 | QA-LIF-02 | participants only |
| LIGHT-10 | manual | mane and face detail at the warm flash |
| CLEANUP-01 | QA-VFX-05 | crater exception to 17.80 |
| CLEANUP-02 | QA-LIF-03, QA-LIF-04 | |
| CLEANUP-03 | QA-VFX-05 | Enabled = false plus Clear on hard stop |
| CLEANUP-04 | manual | Trails, if any, cleared at cuts |
| CLEANUP-05 | QA-LIF-03 | generation guard |
| CLEANUP-06 | NA | no pooling across casts (L01-0103) |
| CLEANUP-07 | QA-LIF-05 | |
| CLEANUP-08 | QA-LIF-02, QA-LIF-03 | |
| CLEANUP-09 | QA-LIF-03, QA-LIF-06 | |
| CLEANUP-10 | QA-LIF-04 | |
| CLEANUP-11 | QA-LIF-02 | |
| CLEANUP-12 | QA-VFX-05 | |
| CLEANUP-13 | QA-LIF-06 | readiness hold ≤ 1.00 s |
| CLEANUP-14 | QA-ACC-01…08 | |
| CLEANUP-15 | QA-PERF-01 | "Edit proxy" label |
| CLEANUP-16 | NA | no marker connections |
| CLEANUP-17 | QA-VFX-01 | props CanCollide/CanQuery/CanTouch false |
| CLEANUP-18 | QA-NET-01 | |
| CLEANUP-19 | QA-CON-04 | the server's HOLD flow, unchanged |
| PROCESS-01 | chapter receipts | |
| PROCESS-02 | QA-VIS-04 | |
| PROCESS-03 | brief §9.9 | |
| PROCESS-04 | C8 §7.4 defect log | |
| PROCESS-05 | QA-VIS-01…04 | |
| PROCESS-06 | C8 §10 | |
| PROCESS-07 | brief §12 build log | |
| PROCESS-08 | L01-0162 | |
| PROCESS-09 | brief §1.2 rule 1 | |
| PROCESS-10 | C6 §1.1 | |
| PROCESS-11 | C4 §9, C7 §11 | |
| PROCESS-12 | C6 receipts | |

Totals (counted from the tables): 190 ids. Mapped to a QA id or a named manual check: 164, of which 2 are partly superseded (O-10, TIMING-04). NOT-APPLICABLE: 22. Wholly SUPERSEDED: 4 (O-09, TIMING-01, TIMING-03, CAMERA-23).

### A.7 Cinematic master prompt sections

| § | 324 mapping |
|---|---|
| 1 task card | brief §1–§3 |
| 2 reference study | C6; M5 |
| 3 sequence plan, three scales, quiet beat before release | brief §3.2, §5; QA-AUD-03 |
| 4 shot contracts | C1 §3; QA-CAM-04 |
| 5 continuity, FOV ranges, no singularities | QA-CAM-02, QA-CAM-06, QA-CAM-07 |
| 6 bodies before effects; one root owner | brief §9.9; QA-VIS-01; QA-CON-05 |
| 7 contact and reactions | QA-ANI-10, QA-ANI-18 |
| 8 causal effect layers | C4; "authored meshes for rocks and destruction" SUPERSEDED for effects by the 2026-10-17 non-mesh rule (rocks stay props) |
| 9 light with restraint; settings | QA-VFX-02, QA-VFX-06, QA-CAM-08 |
| 10 audio on visible events | C5; QA-AUD-04 |
| 11 hero visual languages | NA (other heroes); Battle Beast's language is C2 §3 |
| 12 safe integration; one coherent speed mapping | QA-CON-01, QA-CON-02, QA-FPS-02 |
| 13 subagents | the 324 chapter and ledger process |
| 14 Inspect → Fix → Test → Improve → Report | brief §9.9, §12 |
| 15 defect table | QA-ANI-05, QA-CAM-04, QA-ANI-10, QA-FPS-02, QA-LIF-04 |
| 16 honest package | C8 §10 |

## Verdict counts

Entries: **168** (L01-0001…L01-0168), one per batch line, in batch order; checked against `batch_01.txt` at 15, 48, 70, 93, 121, 133, 151, 159 and 168 entries (paths and order identical at every check).

| Verdict | Count |
|---|---|
| APPLIED | 80 |
| CONSTRAINT | 22 |
| REFERENCE | 18 |
| SUPERSEDED | 0 (partial supersessions are recorded inside entries L01-0003, L01-0152, L01-0157, L01-0162, L01-0168 and Appendix A) |
| NOT-APPLICABLE | 48 |
| **Total** | **168** |

NOT-APPLICABLE by reason: NA-GAMEPLAY 16, NA-DUPLICATE 13, NA-RECORD 9, NA-UI 5, NA-OTHER-HERO 2, NA-BLENDER 2, NA-MESH-VFX 1.

Proposals for chapters (reconciliation decides): for C1, drop S04b if it cannot show near-contact (L01-0093) and stagger S04's FOV and roll (Appendix A, CAMERA-11); for C8, a prop-holding non-flier target (L01-0006), a screen-space fist-path plot in S05 (L01-0054), a near-vertical aim guard (L01-0077), a destroyed-target interrupt (L01-0081), accessory handles in actor clearance (L01-0089), gated root-translation pops (ANIM-04), a fixed diagnostic camera pass (CAMERA-24) and a burst-size check at the hits (VFX-21).

## Open questions for the lead

1. **Sprint clip.** Brief §7.1/§7.4 name `LocoPack322/Run2` legs; Movement pack 322 and C2 show Run2 steps 38.9°/frame (QA-ANI-01 fail) and the game runs Battle Beast, a rebased brute, on Run (L01-0058). **Default:** adopt C2: `LocoPack322/Run` at 4/3 on the upper body with keyed legs and 3–4-frame plants; amend the brief's wording in reconciliation.
2. **Voice-clone lines.** C5 places two existing ElevenLabs voice-clone clips (`HeroVO_BattleBeast_Ability2`, and `HeroVO_Thragg_Kill_2` for a Thragg target). Nothing is uploaded, but the owner's account was moderated on 2026-10-22 (`02 R6 Animation/SMASH Production/Animations 323.md`), and these clips are the same kind of asset (L01-0074). **Default:** keep C5's placement with its `BEAST324_VO` gate on, per the owner's recorded "keep the existing voice lines" decision; the lead confirms with the owner before Phase C, and the cut is complete with the gate off.
3. **Checklist timing rules against the locked brief.** TIMING-03 (climax hit-stop ≤ 2 frames, no slowed approach), TIMING-04 (slow motion ≤ 1 s) and TIMING-01/O-09 (about 40 s) conflict with brief §8.2's 3- and 4-frame holds, the 2.35 s slow window and the 18.00 s length (L01-0168). **Default:** the brief stands (the owner asked for this slow motion on 2026-10-24, and §11.1 ranks newer owner instructions and locked items first); the conflicts are recorded as SUPERSEDED for this cut only. If the owner's "boom boom bam" reading is preferred for the hits, the cheapest change is holds of 2 and 3 frames, which moves τ but not any real-time event.
4. **S04 does everything at once.** Between 6.60 and 8.10 the S04 lens orbits 40.7°, changes radius and height, switches aim from a body mix to a fixed point, narrows FOV 56 → 44.1 and rolls 0 → 6.98°, all on one "out" segment; CAMERA-11/E-105 say one dominant change per beat. **Default:** keep C1's arc (slow, smooth, inside the step limits) but stagger it in reconciliation: hold vFOV 56 until 7.60, then ease FOV and roll together into 8.10 while the orbit decelerates, and re-run the splash solver.
5. **Reduced motion and the S04 arc.** C1 keeps S04's orbit and roll under `ReducedMotionEnabled` because they are path, not shake (L01-0124). **Default:** keep them (the arc is the owner-requested splash and moves at ≤ 1.17°/frame); revisit only if the owner asks for a still reduced-motion variant.
6. **The mace detach time.** The brief detaches the mace "at the release frame" (1.80); C2 detaches at the contact (1.50) and releases the hand at 1.80, which the prop-handoff note supports (zero head drift, L01-0061). **Default:** adopt C2 (detach 1.50, release 1.80).
7. **Foreign camera shake at the damage frame.** The gameplay shoulder camera adds shake on FX `HeavyImpact`; whether it stands down while `Cinematic101Active` is set is not recorded (L01-0002). **Default:** C7 reads `CityShoulderCamera` offline; if it does not gate on the attribute, the director's camera write must run after it each frame (render priority after Camera), with no edit to the shoulder camera.
8. **Ground contact tolerance.** QA-ANI-07 allows 0.1 below the sand while planted; ANIM-06 requires ≥ −0.05 on every grounded frame (Appendix A). **Default:** adopt the checklist's 0.05 for non-planted grounded frames (landing compressions, the rim turn) and keep 0.1 for plants on the mound flank where the sand height is measured, not analytic.

## Ledger adoptions

(Filled in reconciliation.)
