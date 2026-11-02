---
title: "Battle Beast Ultimate 324 — Ledger 04 (studies and curricula)"
tags: [battle-beast, ultimate, cutscene, phase-b, ledger, update-324]
date: 2026-10-24
status: phase-b-ledger
implementation: false
---

# Ledger 04 — studies and curricula (batch B04)

Related: [00 Master brief](../00%20Master%20brief.md) · [01 Chapter plan](../01%20Chapter%20plan.md) · [02 Note ledger plan](../02%20Note%20ledger%20plan.md) · [batch list](../ledger_batches/batch_04.txt) · precedent [323 ledger 04](../../Spider-Man%20Ultimate%20323/ledgers/ledger_04.md)

One entry per path in `ledger_batches/batch_04.txt` (137 paths), in batch order, grouped by folder. **Counts:** APPLIED 65 · CONSTRAINT 11 · REFERENCE 41 · SUPERSEDED 0 · NOT-APPLICABLE 20 (total 137). Every note was opened and read in full for this ledger (2026-10-24). Ids are the master brief's (S00–S09 with C1's S08a/S08b, B0–B9, K-01…K-12, FX-* as named in C4, QA ids of brief §10 plus C8's additions QA-CAM-11, QA-VFX-08/09, QA-ACC, QA-DMG-01, QA-NET). "Proposal for Cn" marks a change the brief and chapters have not made; reconciliation decides. No entry claims viewing media: where a note cites frames or video, the entry relies on the note's own written observations only. Verdict counts and open questions for the lead are at the end.

## 90 Research Archive\Campaigns\Deep Archive

### L04-0001 · global
- **Path:** `90 Research Archive\Campaigns\Deep Archive\How to use this archive.md`
- **Gist:** Retrieval guide: state the scope, read rules first, pull a few focused notes, and keep source claims, observations, proposals and test evidence apart.
- **Verdict:** CONSTRAINT
- **Applies to:** global; C6 (receipts), C8 §10 (final report); QA-VIS-01…04
- **How:** The four evidence kinds are the review-mode column of every 324 receipt: M1 is `description` only (no file), M2/M3/M4 are `sampled frames` only where C6 opened sheets. C8's FIXED • IMPROVED • TESTED • FOUND • NEXT report keeps static, Edit-harness and Play evidence in separate lines; no ledger or chapter line may say "viewed" for media it did not open.
- **Check:** QA-VIS-01

## 90 Research Archive\Campaigns\Deep Archive\Studies

### L04-0002 · S00–S09
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\AN01 From reference collection to a useful animatic.md`
- **Gist:** Write a one-sentence production question before viewing references; block a rough set and an animatic; keep a short decision record per shot.
- **Verdict:** APPLIED
- **Applies to:** S00–S09; C1 §3; brief §9.9 step 1; QA-VIS-01, QA-CAM-01
- **How:** Build step 1 (camera-only pass with mannequins at O324) is this note's animatic: geography, the +x side law and the S04 arc are reviewed before any body data. Each C1 shot already lists purpose and information; Proposal for C1: add "ends because" and "must match next" lines (for example S03 ends because time starts to slow at 6.40 and the S04 lens must keep Battle Beast screen-left).
- **Check:** QA-VIS-01, QA-CAM-01

### L04-0003 · B1, B3, B7, K-01, K-03, K-04, K-08
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\AN02 Whole-body contact and momentum laboratory.md`
- **Gist:** Mark support intervals and the root route before editing curves; design contact and root together; give the hand its prop only after the legs work.
- **Verdict:** APPLIED
- **Applies to:** K-01, K-02a, K-03, K-04, K-08; B1 mace release; C2 §4, §6; BeastChoreography324 `plant`/`hand`; QA-ANI-05, QA-ANI-06
- **How:** C2 authors the support intervals of brief §7.3 first (K-01 three-point with the mace head 1.43–1.80, K-03 sprint plants each ≥ 3 frames), then the root. The mace follows the note's prop rule: the hand owns it until 1.80, then the mace is anchored where it stands and the fist opens; no prop motion contradicts the rise. Sprint stride is matched to the 26 studs/s root so Run2 legs do not drift.
- **Check:** QA-ANI-05, QA-ANI-06

### L04-0004 · —
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\AN03 Facial rigs that survive close-up cinematography.md`
- **Gist:** Facial rigs: define what the face must communicate at shot distance, build a small expression matrix, test transitions and export a proof first.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER. R6 doubles have no facial rig and 324 authors no face; the roar (S08b) reads through chest, head and arms, not facial controls.
- **Check:** —

### L04-0005 · global
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\AN04 Publishing rigs and shots without breaking continuity.md`
- **Gist:** Treat a rig as a contract; keep working and approved states separate; publish revisions with compatibility tests; never let one file silently become another's master.
- **Verdict:** CONSTRAINT
- **Applies to:** global; brief §1.3 (copies, never edits of 323); C7 §1, §11; QA-CON-04, QA-CON-05
- **How:** The 324 modules are copies with the smallest diff; `SpiderChoreography323` and every protected module (`Anim323`, `LocoPack322`, `CombatTiming324`, `HeroPower323`) stay byte-identical, proved by C8's bytes/FNV fingerprints before and after. The staging manifest (`Pending324/beast324/manifest.json`) is the note's dependency record.
- **Check:** QA-CON-04, QA-CON-05

### L04-0006 · S03, S04, S09
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\AN05 Camera movement that reveals action rather than obscures it.md`
- **Gist:** A camera move must change understanding; prefer a partial arc keeping the side relationship; separate translation from aim; always define the return.
- **Verdict:** APPLIED
- **Applies to:** S03 pull-back, S04 orbit, S09; C1 §4.2–4.3; brief §9.7; QA-CAM-06, QA-CAM-10, QA-LIF-03
- **How:** S04's ~40° partial orbit on the +x side (not a full circle) reveals the splash composition and keeps Battle Beast screen-left, exactly the note's preferred arc. S03's pull-back (FOV 40 → 70) exposes scale and the collision line. Review the camera-only pass without shake first. The return contract is CameraLease324 plus restore under black at 17.80, tested by the interrupt list.
- **Check:** QA-CAM-06, QA-CAM-10, QA-LIF-03

### L04-0007 · —
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\AN06 Combat UI state before decorative motion.md`
- **Gist:** Model ability UI states (ready, committed, cooldown, interrupted) before animating; separate press feedback from confirmed hits.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI. The cut hides the HUD; no ability tile or crosshair is touched by 324.
- **Check:** —

### L04-0008 · S08b, S09
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\AN07 Responsive combat HUD across input and screen changes.md`
- **Gist:** HUD must respond to input mode and safe areas; reserve subtitle space so dramatic framings do not put text over key action.
- **Verdict:** REFERENCE
- **Applies to:** S08b, S09; C5 §8.7; C1 §1.5; QA-CAM-05, QA-AUD-02
- **How:** Only the subtitle point transfers. If C5 places a Battle Beast line in S08/S09, its plain-white band must not cover his feet on the rim; C8's framing rule (y ≥ −0.65 while a subtitle shows) is the check. The rest (input modes, HUD layout) is UI and out of scope.
- **Check:** QA-CAM-05, QA-AUD-02

### L04-0009 · S04, S05, S06
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\AN08 Profiling cinematic spectacle as a repeatable experiment.md`
- **Gist:** Make the expensive moment reproducible, profile with a fixed camera and layers toggled, judge cost from the player's view, and check repeat runs for accumulation.
- **Verdict:** APPLIED
- **Applies to:** S04 (slow-motion particle peak), S05–S06 (FX-CLASH, FX-BOOM); C7 §10; brief §9.8; QA-PERF-01, QA-VFX-04, QA-LIF-04
- **How:** The worst case is fixed: S04 with FX-SLOW particles held at TimeScale 0.1 plus FX-LAUNCH rocks, and S06 with the boom dome; C8 profiles these frames from the shot cameras. Layers are toggled one at a time (effects-off pass exists). Ten-run soak with identical `FX:Stats()` proves no accumulation.
- **Check:** QA-PERF-01, QA-VFX-04, QA-LIF-04

### L04-0010 · global
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\AN10 Current animation graphs and replication boundaries.md`
- **Gist:** Animation graphs exist in Roblox but are not a free migration; inventory state owners; separate presentation cues from authoritative outcomes; test observers and interruptions.
- **Verdict:** CONSTRAINT
- **Applies to:** global; brief §2 (server owns DamageAt), §9.2; C7 §5.9; QA-CON-05, QA-DMG-01, QA-NET-01
- **How:** 324 uses no Animation, Animator or graph: bodies are composer-driven CFrames on client doubles, and the only gameplay outcome is the server's one damage at 9.30. Visual K-06 is a presentation cue, never the damage trigger. QA-CON-05 bans Animation instances; QA-NET-01 covers bystander and late-start observers.
- **Check:** QA-CON-05, QA-DMG-01

### L04-0011 · global
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\Animation and production curriculum INDEX.md`
- **Gist:** Index of ten animation and production studies plus 21 long-form video leads; metadata only for most; start with animatic and contact studies before effects.
- **Verdict:** REFERENCE
- **Applies to:** global; brief §9.9 build order
- **How:** Its recommended order (legible event and supported body mechanics first, effects after) matches brief §9.9: camera-only pass, then bodies B3–B6 with effects off, then VFX. Evidence levels are captions and metadata; no shot detail transfers directly.
- **Check:** —

### L04-0012 · B4, B5, K-05, K-06
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\BG01 Responsive combat as a conversation between two players.md`
- **Gist:** Combat as an exchange: write the interaction first; startup, active and recovery are distinct promises; anticipation coexists with responsiveness; only G knocks down.
- **Verdict:** REFERENCE
- **Applies to:** B4–B5; K-05, K-06; C2 §4.5, C3 §2.5–2.7; QA-ANI-09, QA-ANI-18
- **How:** Inside a cinematic the "promise" vocabulary still structures the clash: the slow-motion cock (B4) is the startup, K-05 at 9.00 is the first active contact the foe answers, K-06 at 9.30 is the decisive one, and the knock-down is the G-only consequence (this is a G ultimate, so it is allowed). Both punches keep a visible draw-back (≥ 0.15 s τ) before the 4–8-frame strike.
- **Check:** QA-ANI-09, QA-ANI-18

### L04-0013 · S03, S05, S06, FX-CLASH, FX-BOOM
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\BG02 Ability readability and camera feedback in a crowded arena.md`
- **Gist:** Give every ability an information hierarchy (source, direction, contact, aftermath); silhouette first; separate danger from decoration; camera intensity follows participation.
- **Verdict:** APPLIED
- **Applies to:** S03, S05, S06; FX-CLASH, FX-BOOM, FX-CRASH; C4 §6 readability audit; C1 §4.4; QA-VFX-08, QA-VIS-02
- **How:** The phase order is the note's: during S03/S04 the two bodies and the line between them dominate (no effect brighter than the sun core); at K-05 the contact point at K leads, then FX-BOOM's ring and dome take over, then the crater and the bodies regain priority in S07. Effects sit on their contact (FX-CLASH within 0.3 of K). The heavy-bruiser vocabulary (compression at the body, delayed environmental response) matches the column dust peeling after the boom.
- **Check:** QA-VFX-08, QA-VIS-02

### L04-0014 · —
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\Battlegrounds combat curriculum INDEX.md`
- **Gist:** Index of four battlegrounds combat studies and ten video leads, with an evidence ladder from descriptions to controlled play.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY. A curriculum for ordinary repeated combat exchanges; its two transferable studies (BG01, BG02) carry their own entries (L04-0012, L04-0013).
- **Check:** —

### L04-0015 · —
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\Combat UI production and Figma handoff.md`
- **Gist:** Ability-card component exercise in Figma: state table first, meaningful properties, stable Inked Steel chrome, 9-slice export, stress states.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI. The cut hides the HUD and adds no interface art; only the letterbox and the plain-white subtitle are drawn.
- **Check:** —

## 90 Research Archive\Campaigns\Deep Archive\Studies\Combat

### L04-0016 · S04, S05, S06, FX-CLASH, FX-BOOM
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\Combat\Combat readability and camera feedback.md`
- **Gist:** Readable combat: shape before brightness, negative space, phase-distinct danger and residue, contact aligned with force direction, bounded camera impulses, no full-screen white.
- **Verdict:** APPLIED
- **Applies to:** FX-CLASH, FX-BOOM; S05 shake and FOV punch; C4 §1.2, §4.8–4.9; C1 §1.4; QA-VFX-02, QA-VFX-06, QA-CAM-08
- **How:** FX-CLASH's principal burst is a ring across the action axis (the force direction at K); FX-BOOM's dominant streak follows the knock-down along −z and down; random radial sand sparks are secondary. Both flashes are warm and ≥ 0.75 transparent so both bodies stay visible (zebra ≤ 0.5 %). Each shake impulse has start, peak and decay and is zero with CameraShake off. "A small clear accent beats a large flare" keeps FX-SUN's core small.
- **Check:** QA-VFX-02, QA-VFX-06, QA-CAM-08

### L04-0017 · global
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\Combat\Responsive combat states and fair network feedback.md`
- **Gist:** Separate input, acceptance, presentation and outcome; one owner per transform; events carry identity and expiry; G restrictions need an owned lifecycle.
- **Verdict:** CONSTRAINT
- **Applies to:** global; brief §2, §9.2, §9.7; C7 §5.1, §5.9; BeastDirector324; QA-DMG-01, QA-NET-01, QA-LIF-03
- **How:** The server owns the one damage at 9.30; the director only presents. Every visible transform has one owner (composer for the doubles, director for the camera under CameraLease324). A late start enters at `C.Shot(t)` and `C.Tau(t)` without replaying old bursts or cues (the note's expired presentation). Non-participants create nothing. Interrupts at 1.0, 6.5, 8.99, 9.31 and 13.0 must restore.
- **Check:** QA-DMG-01, QA-NET-01, QA-LIF-03

## 90 Research Archive\Campaigns\Deep Archive\Studies

### L04-0018 · FX-BOOM, B4, S03
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\TikTok VFX and combat animation field notes.md`
- **Gist:** Six sampled TikTok clips: wall staging for elevation, boxing poses with negative space, aura hierarchy, Bezier paths, a haymaker's ring before debris.
- **Verdict:** REFERENCE
- **Applies to:** FX-CLASH, FX-BOOM; B4 punch poses (`BB_RISE_PUNCH`, `TG_DIVE`); S04 orbit path; C4, C2
- **How:** Two written observations transfer: a haymaker effect reads by its large radial shape before small debris, so FX-BOOM's double ring is authored before its sand sparks; boxing poses read through negative space between forearm, torso and head, which `BB_RISE_PUNCH` keeps (left arm forward, right drawn back, chest open). The Bezier note supports keeping path shape and speed separate for the S04 orbit.
- **Check:** QA-VIS-02

### L04-0019 · FX-LAND1, FX-LAUNCH, FX-CRASH, FX-LAND2
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\VE04 Fire ice smoke and impacts as distinct materials.md`
- **Gist:** Material identity is shape, motion and persistence; impacts read as contact, displacement, aftermath; sand dust expands, loses contrast and settles without glowing.
- **Verdict:** APPLIED
- **Applies to:** FX-LAND1, FX-LAUNCH, FX-CRASH, FX-LAND2, FX-ROAR, FX-SETTLE; C4 §1.6, §4; QA-VFX-07, QA-VIS-02
- **How:** Every sand hit is staged contact (a short warm accent at the feet or fist, 1–2 frames), displacement (a low expanding dust front with darker grains near the impact, directional, not equal-radial), aftermath (contrast falls and settles below head height before the next beat). Sand never glows: dust layers keep LightEmission near 0; only the clash core is light. Layers end staggered, never switched off together.
- **Check:** QA-VFX-07, QA-VIS-02

### L04-0020 · —
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\VE05 Smooth model silhouettes topology and sculpting.md`
- **Gist:** Smooth shading does not add silhouette geometry; spend detail where the outline changes; sculpt large forms first; separate source and game representations.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER. 324 builds no new mesh; the 281 ruins and props are reused as imported (brief §4.2). A future prop would follow this note and the smooth-model owner rule.
- **Check:** —

### L04-0021 · S01–S09
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\VE09 Cinematic sets lighting and camera clearance.md`
- **Gist:** Plan camera and set together; write a shot contract; design foreground depth, avoid tangencies; light roles separately; temporary lights must restore.
- **Verdict:** APPLIED
- **Applies to:** S01–S09; C1 §1.7, §6; C4 §3; BeastStage324 light save/restore; QA-CAM-04, QA-LIF-02
- **How:** C1 sweeps every lens against the 281 meshes inside the camera-safe volume (r < 58 at y < 7, or y > 40). S03 uses the NW lintel as a deliberate foreground frame, never an accidental crossing. Lighting separates roles: warm tawny key on Battle Beast, sun rim on the foe, the ruins darker. Lighting, Atmosphere, Sky and post are snapshot and restored exactly.
- **Check:** QA-CAM-04, QA-LIF-02

## 90 Research Archive\Campaigns\Development Showcase Studies 2026-10-15

### L04-0022 · FX-BOOM, S06
- **Path:** `90 Research Archive\Campaigns\Development Showcase Studies 2026-10-15\Arcane VALORANT - silhouette, energy body and cosmetic spectacle.md`
- **Gist:** Sampled VALORANT reveal: a large energy body reads through silhouette before surface activity; a small figure gives scale; cosmetic spectacle must not redefine gameplay authority.
- **Verdict:** REFERENCE
- **Applies to:** FX-BOOM dome; S06; C4 §4.9
- **How:** The scale lesson transfers to S06: the dust-and-sand dome reads big because columns and the falling foe give a size reference, not because it fills the screen. Its outline (a denser sand rim) stays readable while the interior is thinner so the ruins show through. Palette and energy-body construction do not transfer.
- **Check:** QA-VIS-02

### L04-0023 · S01, S06, S09
- **Path:** `90 Research Archive\Campaigns\Development Showcase Studies 2026-10-15\Beyond the Dark - architectural depth and focal hierarchy.md`
- **Gist:** Large detailed spaces stay organised through a destination, route and local hierarchy, three visual scales, and contained accents that do not all peak together.
- **Verdict:** REFERENCE
- **Applies to:** S01, S06, S09 backdrop; C1 §6; C4 §3.6
- **How:** The colosseum works the same way: arcade ring and mesas are the large scale, columns and stumps the middle, rubble the close. In S06 and S09 the brightest accent is FX-SUN; ruins and banners stay below it so the clash and the final silhouette remain the focal point. No numbers transfer.
- **Check:** QA-VIS-02

## 90 Research Archive\Campaigns\Intensive Research 2026-10-15\Prompts

### L04-0024 · B1–B9
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Prompts\Animation diagnosis and contact polish.md`
- **Gist:** Diagnose motion by layer, name defects precisely, keep a contact ledger, match stride to travel, and report FIXED…NEXT with real evidence.
- **Verdict:** APPLIED
- **Applies to:** B1–B9; C2, C3 §3; C8 §7.4 defect log, §10; QA-ANI-05, QA-ANI-07, QA-ANI-14
- **How:** C8's defect log names defects in this form ("left sole moves 0.08 during a K-03 plant, S03 frame 300") and routes them to root, layer or constraint. K-01…K-12 is the note's contact ledger. The sprint stride matches 26 studs/s; both landings (1.43, 10.70) start from the incoming velocity, not a reset pose; both punches follow through past contact.
- **Check:** QA-ANI-05, QA-ANI-07, QA-ANI-14

### L04-0025 · S04, S03, S09
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Prompts\Camera paths with readable action.md`
- **Gist:** Directing brief: per shot state subject, compositions and reason to cut; orbits need explicit angle, centre, radius and target; design restoration first.
- **Verdict:** APPLIED
- **Applies to:** S04 orbit; S03; S09; C1 §4.3, §7; BeastChoreography324 camera `orbit`; QA-CAM-11, QA-CAM-02, QA-LIF-02
- **How:** S04's orbit is written as a monotone azimuth parameter (about 40° on real t) about the pair's midpoint, with radius and elevation separate, so it cannot snap when the midpoint moves; the centre never switches target mid-shot. Shake is removed in review. The last cinematic frame (restore under black at 17.80) and the first controllable frame are tested together.
- **Check:** QA-CAM-11, QA-CAM-02, QA-LIF-02

### L04-0026 · —
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Prompts\Combat UI quality within approved art direction.md`
- **Gist:** Future UI prompt: preserve Inked Steel, define component states and their source of truth, protect safe areas, motion explains change, test in combat context.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI. No interface changes in 324; the director only hides the HUD and draws letterbox and subtitle.
- **Check:** —

### L04-0027 · global, S05, S07
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Prompts\Production prompt for models maps UI and cinematic contact.md`
- **Gist:** Production brief: Inspect, Fix, Test, Improve, Report; one focal point per beat; a quiet frame before a big event; contact ledgers; honest reporting.
- **Verdict:** APPLIED
- **Applies to:** global; B4 (the quiet before the boom), S05; C5 §5.3 the dry beat; C8 §10; brief §12; QA-AUD-03, QA-VIS-02
- **How:** "A quiet frame before a major event makes it larger" is the 324 hush: beds silent in [9.18, 9.30) and the slow-motion window, so the K-06 boom lands on near-silence. One focal point per beat: in S05 the fists at K, in S07 his landing. The final report uses FIXED • IMPROVED • TESTED • FOUND • NEXT and ends with Ctrl+S, then Publish.
- **Check:** QA-AUD-03, QA-VIS-02

### L04-0028 · FX-CLASH, FX-BOOM, S04, S05
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Prompts\Production prompt for readable arena spectacle and animation contracts.md`
- **Gist:** Spectacle prompt: layers with origin, direction, change and decay; animate contact before effects; reasoned camera moves; cues have owner, trigger and cleanup.
- **Verdict:** APPLIED
- **Applies to:** FX-* layer plan; K-05, K-06; S04 orbit; C4 §1.6, §9.1 `LAYERS`; C7 §5.8; QA-VFX-05, QA-LIF-03, QA-ANI-10
- **How:** Each 324 effect is split into the note's layers (pose, primary matter, directional accent, contact accent, environmental response, residue), so FX-BOOM can be reviewed layer by layer. Bodies B3–B6 are built and passed with effects off first (brief §9.9), so no flash conceals a contact miss. Every burst and cue fires once per run (event latch) and is released by teardown; interrupts restore once.
- **Check:** QA-ANI-10, QA-VFX-05, QA-LIF-03

### L04-0029 · B1, K-01
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Prompts\Weapon rigs and constrained animation review.md`
- **Gist:** Weapon interactions: map each hand and prop through free, attached, releasing states; one owner per relationship; match world transforms at ownership changes.
- **Verdict:** APPLIED
- **Applies to:** B1 mace plant and release (1.43–1.85); K-01; C2 §6; C7 §2.9 (D20), §5.4; QA-ANI-01, QA-VFX-01
- **How:** The mace has an ownership table: attached to `MaceGrip135F` (fist space) until the release frame, then world-anchored at the CFrame it had on that frame (C7 freezes it from the double's evaluated pose), so there is no parent-space snap. The fist opens only after ownership changes. The frame before, at and after release are probed; the fallback hides the mace for the whole scene rather than masking a bad transfer.
- **Check:** QA-ANI-01, QA-VFX-01

## 90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies

### L04-0030 · S06, S09
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Arena footage and combat information.md`
- **Gist:** Sampled JJS footage: a frame must show opponent, actions and fantasy together; distinguish attack from aftermath; destruction must not imply holes; HUD stays stable.
- **Verdict:** REFERENCE
- **Applies to:** S06 (aftermath vs active), S07–S09 crater; C4 §5.5; owner rule "craters clear fast"
- **How:** The attack-versus-aftermath distinction applies to the boom: after 9.37 the dome must read as rolling dust (losing contrast), not a second active blast, and the crater at X reads as cracked sand under a settling haze, not a glowing scar. The cut ends before the crater would need clearing. HUD lessons do not apply (HUD hidden).
- **Check:** QA-VIS-02

### L04-0031 · FX-LAUNCH, FX-CRASH, FX-BOOM
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Battleground combat footprints and persistent HUD.md`
- **Gist:** Sampled TSB footage: a quiet floor lets bursts mark contact; directional trace plus endpoint states cause and effect; debris outlasts the light.
- **Verdict:** APPLIED
- **Applies to:** FX-DIVE, FX-CRASH, FX-BOOM; S06; C4 §4.6, §4.10; QA-VFX-08
- **How:** The knock-down uses the note's pair: a short directional streak along the foe's path K → X (FX-DIVE's air cone reused on the fall, ≤ 0.5 s) and a concentrated crater burst at X at 10.20, then fragments and dust that outlast the light. The sandy floor stays low-contrast so these read. The crash origin sits within 0.5 of K-07.
- **Check:** QA-VFX-08

### L04-0032 · S02, S09
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Character identity and signature staging.md`
- **Gist:** Sampled hero trailers: decide what the hero watches; presence is stillness with controlled secondary motion; disappearances need departure and destination cues.
- **Verdict:** REFERENCE
- **Applies to:** S02 `TG_APEX` hold (2.60–3.00); S09 final stance; C3 §2.3; C2 §7
- **How:** The Batman rooftop advice transfers to two still moments: the foe at the apex holds with a small breathing motion and one chosen head turn toward Battle Beast below (he is watching his rival, not posing), and Battle Beast on the rim in S09 keeps mane motion and slow breathing under the 2° noise cap, no shoulder rocking. Other characters' kit advice is not used.
- **Check:** QA-ANI-16, QA-VIS-02

### L04-0033 · K-05, K-06, S05, FX-CLASH
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Charge mechanical contact and environment storytelling.md`
- **Gist:** Sampled CHARGE short: environment supports action; reaction inserts clarify intent; sparks stay at the contact; block approach, contact, release in one space.
- **Verdict:** APPLIED
- **Applies to:** K-05, K-06; FX-CLASH; C3 §4; C4 §4.8; QA-ANI-10, QA-VFX-08
- **How:** Both actors are authored in arena space A and K-05/K-06 are solved together (C3's two-body solve), with three readable poses per hit: approach (`BB_RISE_PUNCH`/`TG_DIVE`), established contact at K, resolved (`TG_RECOIL`, `BB_HAYMAKER`). FX-CLASH's sand-light sparks are localized at the fist pair, a concentrated burst plus a short directional scatter, then a fade, never spread over the frame. Effects-off review first.
- **Check:** QA-ANI-10, QA-VFX-08

### L04-0034 · FX-CLASH, FX-BOOM, FX-ROAR
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Directional slashes and shape hierarchy.md`
- **Gist:** Sampled sword-VFX showcase: one dominant gesture per effect; a near-source cue links cause to result; residue must not look like active danger.
- **Verdict:** APPLIED
- **Applies to:** FX-CLASH (ring across the axis), FX-BOOM (double ring and dome), FX-ROAR (ground-hugging push); C4 §4.8, §4.9, §4.12; QA-VIS-02
- **How:** Each effect gets a one-sentence dominant gesture: FX-CLASH "a thin ring blowing out across the action axis at K"; FX-BOOM "a double ring and a dome rolling down over the ruins"; FX-ROAR "a low pressure front pushing sand outward from his feet". Any layer pointing against that gesture is removed. Grayscale review of the three keeps them distinct. Beam endpoints are explicit attachments.
- **Check:** QA-VIS-02

### L04-0035 · S03, S04
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Doctor Strange color roles and temporal staging.md`
- **Gist:** Sampled Strange clip: stable colour-and-shape jobs per effect; a tiny figure against a giant form needs a closer follow-up; visuals never repeat gameplay.
- **Verdict:** REFERENCE
- **Applies to:** S03 → S04 scale alternation; brief §3.5 palette roles; C4 §1.2
- **How:** Two lessons apply: colour roles (tawny sand for matter, pale warm core only for the two contacts and FX-SUN, never red), and the wide/close alternation: S03's wide pull-back (bodies small, FX-SUN and the arena large) is followed by S04's arc that recovers both bodies' intent. Time-loop and spell content does not apply.
- **Check:** QA-VFX-07

### L04-0036 · S05, S06, S08a
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Fight coverage reactions and reflected staging.md`
- **Gist:** Sampled shot-list breakdown: label shots by information delivered (setup, contact, reaction, threat, recovery); map positions first; contact and reaction differ.
- **Verdict:** APPLIED
- **Applies to:** S01–S09 shot labels; C1 §2.2 overhead map; S05 contact, S06 consequence, S08a reaction; QA-ANI-18, QA-CAM-06
- **How:** C1's shots map to the note's labels: S01 setup, S02 new threat, S03 setup, S04 anticipation, S05 contact (twice), S06 consequence and scale, S07 recovery, S08a reaction (he looks down at the beaten foe), S08b release, S09 result. The overhead map in A fixes positions before lenses. The foe's reaction starts at or after contact (τ ≥ 7.0875 / 7.3375), never before.
- **Check:** QA-ANI-18, QA-CAM-06

### L04-0037 · S04, S01–S03
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Flash orbital scale and Lantern construct staging.md`
- **Gist:** Owner Injustice clips sampled: mawarikomi circles a framed subject; each sector reveals something; aim separate from position; slow orbits around frozen action show speed.
- **Verdict:** APPLIED
- **Applies to:** S04 orbit (6.60–8.75, clock real); S01→S03 continuity anchors; C1 §4.3; C6 §7.3; QA-CAM-11, QA-CAM-02, QA-CAM-10
- **How:** S04 is this note's case: bodies at rate 0.1 while the lens orbits at real speed (≥ 10°/s azimuth, QA-CAM-11), the single dominant change of the beat. The aim tracks one evaluated point (the pair midpoint), never jumping between heads and fists; each sector reveals more (S04 opens on both bodies side-on, ends on the splash with FX-SUN between them). Across cuts the sun stays on the −x side as the continuity anchor.
- **Check:** QA-CAM-11, QA-CAM-10, QA-CAM-02

### L04-0038 · —
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Inventory motion and temporary affordances.md`
- **Gist:** Sampled inventory concept: a lifted active card with a contextual destination; define drag states and keep the visual proxy separate from authoritative inventory.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI. Inventory interaction; nothing in 324 is an interface interaction.
- **Check:** —

### L04-0039 · S03, S06, S09
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Map detail that supports arena combat.md`
- **Gist:** Map detail is a hierarchy (fight area, navigation, identity); open space works; geometry and collision are checked separately; destruction tracks authoritative state.
- **Verdict:** REFERENCE
- **Applies to:** S03, S06, S09 backdrop; the clear floor r < 59.5; C1 §6; brief §4.2
- **How:** The 281 set already follows the hierarchy: a clear sand floor where the action is (sprint lane at x = 0, crater at X), columns and stumps as the middle layer framing it, the arcade ring and mesas as identity. 324 adds no props to the floor beyond C4's torn rocks and slabs; the empty floor is doing the "open space" job in S03 and S09. Collision is irrelevant (doubles are anchored client clones).
- **Check:** QA-ANI-13

### L04-0040 · B1, K-01
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Maul performance and weapon contact.md`
- **Gist:** Sampled Maul feature: hilt, tips, palms, pelvis and feet form one system; hand states are intervals; compare world pose across ownership changes.
- **Verdict:** APPLIED
- **Applies to:** B1 mace head plant and release; K-01; C2 §6.1–6.4; QA-ANI-05, QA-ANI-01
- **How:** The mace is part of the K-01 support system: head on the sand, grip in the right fist, both soles planted, pelvis sinking over them. The right hand's state runs grip (1.43–1.80) → release (1.80, fist opens over 3–4 frames) → free, and the mace's world pose before and after the attachment change is compared (no teleport). The far end of the mace (its head) is the witness, not the grip.
- **Check:** QA-ANI-05, QA-ANI-01

### L04-0041 · K-05, K-06, S05
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Naruto contact chains and clone staging.md`
- **Gist:** Sampled Naruto vs Sasuke: a held forearm clash establishes opposition; close views carry intent, wide views restore space; contacts are specific limb relationships.
- **Verdict:** APPLIED
- **Applies to:** K-05 (fist to fist), K-06; S04 → S05 → S06 distance rhythm; C3 §4.1; C1 §3; QA-ANI-10, QA-ANI-12
- **How:** K-05 is a specific limb relationship (left knuckles to right knuckles, arms anti-parallel within 35°), held 3 frames, not a flash hiding a near miss. The cut alternates distance like the source: S04 frames the opposition, S05 medium-wide keeps both full bodies for the two hits, S06 goes wide to restore the space the knock-down travels. Both rigs share one scene (A) for the solve.
- **Check:** QA-ANI-10, QA-ANI-12

### L04-0042 · B1, B4, S08b, S09
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Promotional animation and controlled spectacle.md`
- **Gist:** Promo study: give a release an emotional cause; write camera beats as start, revealed fact, end; leave a readable interval after the peak.
- **Verdict:** APPLIED
- **Applies to:** B1 head snap (2.25, the cause of the cut), B4, S08b inhale before the roar, S09 hold after the roar; C2 §4.2, §4.7; C1 §3
- **How:** Each big release in 324 has a visible cause: the head snap to the sky at 2.25 motivates the cut to the foe; the crouch-load 5.85–6.20 precedes the launch; the inhale 13.05–13.30 (chest up, braced plants) precedes the roar. After the boom (S06) and after the roar (S09, 3.4 s) the cut leaves readable time to see the result. One objective per beat: Battle Beast wants a worthy fight.
- **Check:** QA-VIS-02

### L04-0043 · S04, S05, S06, FX-CLASH, FX-BOOM
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Release staging and cinematic contact.md`
- **Gist:** Sampled releases: gesture, peak, consequence; one stable anchor in anticipation; one cue survives the peak; consequence where expected; fine detail decays first.
- **Verdict:** APPLIED
- **Applies to:** S04 anticipation anchor; S05 peak; S06 consequence; FX-CLASH, FX-BOOM decay order; C4 §1.6; C1 §4.3; QA-VFX-06, QA-VIS-02
- **How:** In S04 the stable anchor is the pair's midpoint at K with FX-SUN behind it while the lens orbits. Through the K-05/K-06 peaks the flashes stay ≥ 0.75 transparent so the foe's silhouette and the action axis survive (no white frame). S06 then shows the consequence at X where the knock-down vector predicts. Decay order: sparks first, ring next, dust dome last.
- **Check:** QA-VFX-06, QA-VIS-02

### L04-0044 · global
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Research questions that drive quality.md`
- **Gist:** Research as concrete questions: what survives at play distance, what identifies a power without colour, when the camera moves, what optimized means.
- **Verdict:** REFERENCE
- **Applies to:** global; C1 (camera-move justification), C7 §10 (performance with stated conditions)
- **How:** Its "when should the camera move" test is satisfied by C1's per-shot purpose lines (only S03 pull-back, S04 orbit and S09 push-out move substantially). Its performance rule is met by QA-PERF-01 reporting device and pattern ("Edit proxy" labelled). No new value for 324.
- **Check:** QA-PERF-01

### L04-0045 · FX-CLASH, FX-BOOM, FX-SUN
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Showcase contrast and combat readability.md`
- **Gist:** Sampled previews: dark centres keep contrast, large white centres erase characters; split direction, contact and energy layers with own ends; budget brightness.
- **Verdict:** APPLIED
- **Applies to:** FX-CLASH, FX-BOOM, FX-SUN core; C4 §1.2, §3.5; brief §1.2-5; QA-VFX-06, QA-VFX-04
- **How:** The brightness budget is explicit: the brightest small area is the contact point (pale tawny 255, 232, 190 core, small) and FX-SUN's core; surrounding forms stay darker. No large white mass ever covers a torso; FX-BOOM's dome has a denser darker rim. Each layer has its own end condition, and Low/ReducedFlashes remove fine streaks first, keeping the ring and contact cue longest.
- **Check:** QA-VFX-06, QA-VFX-04

### L04-0046 · S02, S04
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Storm weather hierarchy and cinematic release.md`
- **Gist:** Sampled Storm showcase: several scales at once; contained preparation then large release; camera scene to hands to wide; near-white peaks erase space.
- **Verdict:** REFERENCE
- **Applies to:** S02 → S03 → S04 scale progression; C1 §3
- **How:** The scene → body → wide progression informs the S02 (the foe close against the sun) → S03 (wide collision line) → S04 (arc to the splash) order, and the warning about a near-white peak backs the no-white flash rule. Weather layers and palette do not transfer.
- **Check:** QA-VFX-06

### L04-0047 · S02
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Stormtrooper corridor staging and blaster readability.md`
- **Gist:** Sampled Tantive IV boarding: shared gaze establishes a threat before it appears; silhouettes emerge from haze; narrow bolts read; consequence without gore.
- **Verdict:** REFERENCE
- **Applies to:** B1 head snap → S02 (attention establishes the threat); FX-SETTLE haze; brief §1.2-2 (no gore)
- **How:** Battle Beast's look up at 2.25 is the note's "attention toward an off-screen threat": the cut to the foe in S02 pays it off. Its gore-free consequence matches the brief (the beaten foe reads through posture, dust and cracked sand). Blaster and corridor content does not transfer.
- **Check:** QA-VIS-02

### L04-0048 · K-05, K-06, B5
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Sword arcs and compact attack readability.md`
- **Gist:** Sampled sword showcase: preparation, arc and recovery are separate; recovery is an action; trails are short, secondary and reset on teleport.
- **Verdict:** APPLIED
- **Applies to:** B5 both punches; `BB_HAYMAKER` follow-through and recovery into the recoil arc; FX-SLOW trails; C2 §4.5; C4 §4.7; QA-ANI-09, QA-VFX-05
- **How:** Each punch has a named recovery: after K-05 his left arm folds back as the right whips through; after K-06 the haymaker follows through into his recoil fall toward L2 (no snap to idle). Any Trail used for FX-SLOW wakes is enabled only during the slow window and cleared when the doubles are placed at O324 (no stretched ribbon from the old position).
- **Check:** QA-ANI-09, QA-VFX-05

### L04-0049 · —
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Thor identity and weapon led motion.md`
- **Gist:** Thor spotlight sampled for identity only; brief: define grip and release moment, one owner each side, compare weapon location across ownership changes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE. Its weapon-ownership rule for the mace release is carried by L04-0029 and L04-0040; Thor's kit itself is NA-OTHER-HERO.
- **Check:** —

## 04 Characters and Pop Culture\Motion Atlas\Character Combat Profiles

### L04-0050 · B5, B7
- **Path:** `04 Characters and Pop Culture\Motion Atlas\Character Combat Profiles\Batman - economical gadget combat.md`
- **Gist:** Batman profile: compact guard, distinct strike jobs, recovery solving the next decision; whole-body kicks; no snap to idle on contact; non-mesh effects.
- **Verdict:** REFERENCE
- **Applies to:** B5 (K-05 → K-06 transition), B7; C2 §4.5; QA-ANI-01, QA-ANI-16
- **How:** One rule transfers: never snap both shoulders to a neutral pose on a contact frame. After K-05 Battle Beast's body carries the accumulated rotation straight into the haymaker; after K-06 into the recoil arc. Batman's gadget kit is otherwise other-hero material.
- **Check:** QA-ANI-01, QA-ANI-16

### L04-0051 · —
- **Path:** `04 Characters and Pop Culture\Motion Atlas\Character Combat Profiles\Wonder Woman - defensive purpose and weapon transitions.md`
- **Gist:** Diana profile: defensive purpose, shield and bracelet silhouettes on rigid R6, an equipment ownership ledger, whole-body kicks, no non-G target control.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO. Its transferable rules (ownership ledger, crouch standard, non-mesh around solid props) are carried by L04-0029, L04-0040 and the B01 owner-standard entries.
- **Check:** —

## 02 R6 Animation\Motion Atlas\Manga Anime and Cartoon

### L04-0052 · S04, S03, S05, M1
- **Path:** `02 R6 Animation\Motion Atlas\Manga Anime and Cartoon\01 Translate manga panels into causal R6 shots.md`
- **Gist:** A panel is not a shot: per cut note known, new and omitted motion; separate world and screen positions; keep one cue; effects keep history.
- **Verdict:** APPLIED
- **Applies to:** M1 splash → S04; S03 → S04 → S05 cuts; C6 §2.5–2.6; C1 §2.4 cut audit; BeastFX324 world-space emitters; QA-CAM-06, QA-CAM-10, QA-VIS-02
- **How:** The comic splash is earned causally: S03 establishes both bodies and the line, S04 arrives on the splash by a continuous arc (no cut into the composition), S05 keeps the action axis as the persistent cue. C1's cut audit records known/new/omitted for each cut. FX-LAUNCH rocks and FX-SLOW wakes are world-space and keep their state across the 6.60 and 8.75 cuts; no effect restarts at a cut.
- **Check:** QA-CAM-06, QA-CAM-10, QA-VIS-02

### L04-0053 · K-05, K-06, FX-CLASH, FX-BOOM
- **Path:** `02 R6 Animation\Motion Atlas\Manga Anime and Cartoon\03 Build impact accents without inventing source timing.md`
- **Gist:** Impact packet: event sentence, effect-free pose pair, one accent, four intervals (approach, contact, restoration, aftermath); a hold states exactly what it holds.
- **Verdict:** APPLIED
- **Applies to:** K-05, K-06; FX-CLASH, FX-BOOM; holds 3 and 4 frames (brief §8.2); C4 §4.8–4.9; C6 §7.5; QA-ANI-19, QA-VFX-02
- **How:** Each hit has its sentence ("his left fist meets the foe's right fist at K, both driving along the axis"; "his right fist drives through the open guard into the chest, down along −z") and an effects-off pose pair. The hold freezes τ only: bodies and τ-clocked emitters stop, real-t camera shake and flash run, nothing gameplay pauses. Envelope: approach (bodies clear) → contact (small warm core, ring) → restoration (flash gone within 2 frames) → aftermath (sand settling).
- **Check:** QA-ANI-19, QA-VFX-02

### L04-0054 · FX-VAULT, FX-LAUNCH, FX-DIVE, FX-ROAR, FX-LAND2
- **Path:** `02 R6 Animation\Motion Atlas\Manga Anime and Cartoon\06 Choreograph effects as part of the body performance.md`
- **Gist:** Effects/body contract: write the body event first; decide whether each effect belongs to character, world or motion history; layers need carrier, space, release.
- **Verdict:** APPLIED
- **Applies to:** every FX row's `space` field; C4 §1.4 spaces; BeastFX324; QA-VFX-08, QA-VFX-09
- **How:** C4's rows declare space per the note: body-attached (FX-VAULT wind off his body, FX-DIVE air on the foe, FX-ROAR's breath origin), world-located (FX-LAND1/LAND2 dust at the sand, FX-CLASH at K, FX-CRASH at X: they never slide with the actor), history (FX-SLOW wakes). Each layer has its own release condition; a world burst finishes after the actor leaves. Body performance passes with effects hidden first.
- **Check:** QA-VFX-08, QA-VFX-09

## 14 Studio Production\Motion Atlas\Production Bridges

### L04-0055 · global
- **Path:** `14 Studio Production\Motion Atlas\Production Bridges\06 Claude must earn animation approval with evidence.md`
- **Gist:** Animation approval contract: report media actually opened; separate source-observed, owner-required and proposed; author in passes (plan, effects-off blockout, transitions, effects); grade dimensions separately.
- **Verdict:** CONSTRAINT
- **Applies to:** global; C2/C3 receipts; brief §9.9 build slices; C8 §7 QA-VIS, §10 report; QA-VIS-01…04
- **How:** Every 324 chapter receipt names the media opened and its mode; C2/C3 pose rows mark observed (M2 frames), owner-required (crouch tuck, 4–8-frame strikes) and proposed. Build order follows the four passes (camera with mannequins, bodies effects-off, transitions and interrupts, then VFX). C8 reports separate outcomes (silhouette, contact, continuity, ownership, runtime), never a single quality score.
- **Check:** QA-VIS-01, QA-VIS-04

## 02 R6 Animation\Motion Atlas\Real Motion

### L04-0056 · K-05, K-06, C3
- **Path:** `02 R6 Animation\Motion Atlas\Real Motion\03 Judo balance and redirection as a two-body animation problem.md`
- **Gist:** Two bodies, two support systems; contacts have start, interval and release in the right frame; never parent one actor to the other; G-only control.
- **Verdict:** APPLIED
- **Applies to:** K-05, K-06; C3 §3.3, §4, §5; BeastChoreography324 `strike` constraints; QA-ANI-10, QA-ANI-12
- **How:** Both doubles keep independent roots; K-05/K-06 are strike constraints with a start window, the held contact frames and a release, measured in the foe's body-local frame (fist tip to the foe's Torso front face), not world space. The foe is never parented to Battle Beast during the knock-down; his launch is his own ballistic segment from K to X. The knock-down is G-authorised (this is the G).
- **Check:** QA-ANI-10, QA-ANI-12

### L04-0057 · B1, B7, K-01, K-08
- **Path:** `02 R6 Animation\Motion Atlas\Real Motion\04 Landing and deceleration as contact then settling.md`
- **Gist:** Landings are arrival, absorption, readiness; R6 compresses by root lowering, leg pitch and thigh-torso overlap, never splits; no rebound; dust cannot hide contact.
- **Verdict:** APPLIED
- **Applies to:** B1 `BB_FERAL_LAND` (1.43), B7 landing at L2 (10.70); K-01, K-08; C2 §3.1, §4.6; FX-LAND1, FX-LAND2; QA-ANI-08, QA-ANI-09, QA-ANI-07
- **How:** Both landings split into the note's three events: arrival (1.43 / 10.70, sole and palm or mace contact), absorption (2–4 frames sinking with thighs tucked into the torso, hip roll ≤ 20°), readiness (rise at 1.75 / 11.20). No second rebound. The skid is declared (≤ 0.6 / ≤ 0.4). FX-LAND dust originates at the support points and clears before the rise; the feet are checked with effects off.
- **Check:** QA-ANI-07, QA-ANI-08, QA-ANI-09

### L04-0058 · B4, C2
- **Path:** `02 R6 Animation\Motion Atlas\Real Motion\06 Translate human and mocap reference into deliberate R6 staging.md`
- **Gist:** Mocap to R6: timestamped observations, a rig contract without knees or elbows, a retain/reinterpret/omit table; named thigh overlap allowed; smoothing keeps snap.
- **Verdict:** APPLIED
- **Applies to:** C2 §1, §3 pose library (rig contract, poses from M2); C6 §3.4; QA-ANI-09, QA-ANI-16
- **How:** C2's poses derived from M2 Viltrumite frames follow the table: retain the drawn-back punch and diagonal body; reinterpret the bent elbow as a shoulder-only arm block angle and the bent knee as named thigh-torso overlap; omit fingers and wrists. Noise is limited to 2° and never filters the 4–8-frame strikes (no runtime smoothing that dulls snap, the Spider197 lesson).
- **Check:** QA-ANI-09, QA-ANI-16

## 90 Research Archive\Campaigns\Plugin Ecosystem and Game Studies 2026-10-17

### L04-0059 · global, FX-*
- **Path:** `90 Research Archive\Campaigns\Plugin Ecosystem and Game Studies 2026-10-17\Cross-game animation and VFX transfer.md`
- **Gist:** Sampled cross-game matrix: body first with fixed camera and effects off, then a contact core, then camera and secondary layers; grade dimensions separately.
- **Verdict:** APPLIED
- **Applies to:** brief §9.9 build order; C4 §1.7 VFX Forge; QA-VIS-01; QA-ANI-10
- **How:** The 324 slice order is this note's: bodies B3–B6 effects-off on fixed harness cameras, then FX-CLASH/FX-BOOM contact cores only, then shot cameras, then secondary sand, motes and FX-SUN. A failure is then localised (pose vs anchor vs staging). Its "contact core then fading residue" pattern is FX-CLASH's structure.
- **Check:** QA-VIS-01, QA-ANI-10

### L04-0060 · FX-CLASH, FX-BOOM, FX-SLOW
- **Path:** `90 Research Archive\Campaigns\Plugin Ecosystem and Game Studies 2026-10-17\Forge property animation visual laboratory.md`
- **Gist:** Sampled Forge demos: effect timeline and particle lifetime are separate dimensions; animate few properties; two pulses read as two hits.
- **Verdict:** APPLIED
- **Applies to:** FX-CLASH (9.00) and FX-BOOM (9.30); FX-SLOW TimeScale; C4 §1.7, §4.7–4.9; QA-VFX-09, QA-VFX-02
- **How:** 324 has exactly two contacts, so exactly two pulses: FX-CLASH is the smaller (one ring, one flash), FX-BOOM the larger (double ring, dome, bigger flash), never a third accent between them (QA-VFX-02's flash count). Emitter-level curves (source rate over the beat) are kept separate from per-particle Size/Transparency sequences; during slow motion only `TimeScale` changes, never lifetimes, so the per-particle shapes stay as authored in Forge.
- **Check:** QA-VFX-02, QA-VFX-09

### L04-0061 · S03, S05, S06
- **Path:** `90 Research Archive\Campaigns\Plugin Ecosystem and Game Studies 2026-10-17\Jujutsu Shenanigans punch and camera study.md`
- **Gist:** Sampled JJS capture: road edges anchor travel and spacing; restore spatial reference quickly after disruption; finishers differ by consequence, not brightness.
- **Verdict:** APPLIED
- **Applies to:** S03 sprint (the x = 0 lane under the lintel), S06 after the boom; C1 §4.2; QA-CAM-06, QA-VIS-02
- **How:** The sand floor has few lines, so S03 uses the colonnade and the NW lintel as its road edges: Battle Beast's travel reads against them. After the boom's dome rolls over the lens (S06), the column tops and the crater at X are back in frame within 0.5 s so the space is restored. The finisher (K-06) differs from K-05 by consequence (the foe leaves frame and craters), not just a bigger flash.
- **Check:** QA-CAM-06, QA-VIS-02

### L04-0062 · B4, B5, C2
- **Path:** `90 Research Archive\Campaigns\Plugin Ecosystem and Game Studies 2026-10-17\Strongest Battlegrounds and anime translation.md`
- **Gist:** Sampled TSB vs anime: transfer force start, commitment and defender direction, not joint angles; block arms sweep via shoulder and counter-rotation; three-view test.
- **Verdict:** APPLIED
- **Applies to:** `BB_RISE_PUNCH`, `BB_HAYMAKER`, `TG_DIVE`; C2 §3.3, §8; QA-ANI-09, QA-CAM-05
- **How:** The haymaker is sold by shoulder swing, torso counter-rotation and root orientation staggered by 1–2 τ-frames (torso leads, arm follows), not by rapid small rotations. Each key pose (splash, K-05, K-06) passes a three-view test: side, front-oblique and the actual S04/S05 lens, so the rigid blocks never collapse into one mass from the shot camera.
- **Check:** QA-ANI-09, QA-CAM-05

## 04 Characters and Pop Culture\Quality Expansion\Characters

### L04-0063 · —
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Poseidon.md`
- **Gist:** Poseidon dossier from museum sources: monumental stance with living water, trident grip and release, wave and maelstrom shapes, surf balance.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO. Water and trident direction for another hero; no staging idea transfers that other entries do not already carry.
- **Check:** —

## 90 Research Archive\Campaigns\Quality Expansion\References

### L04-0064 · S01, S04
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R001 Frontlines  grounded camera and material hierarchy.md`
- **Gist:** Sampled Frontlines trailer: a bounded sky opening reads as a destination; a quiet preparation frame gives the release room; selective highlights beat uniform detail.
- **Verdict:** REFERENCE
- **Applies to:** S01 wall-crest silhouette (0.30–0.70); S04 → S05 contrast; C1 §4.1
- **How:** S01's opening uses the note's bounded-sky idea: the arcade top and the ruin wall frame a limited bright sky, and Battle Beast's silhouette crosses into it at the crest (0.55). The quiet-before-release contrast is already applied via the hush (L04-0027). Weapon content does not transfer.
- **Check:** QA-VIS-02

### L04-0065 · S03, S04, FX-SUN
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R003 Doors Floor 2  visibility tension and environmental staging.md`
- **Gist:** Sampled DOORS trailer: restraint is not emptiness; small accents gain power from subdued palettes; judge sets beside the rig; withhold information only purposefully.
- **Verdict:** REFERENCE
- **Applies to:** S03–S04 value plan; FX-SUN; C4 §3.6 grade
- **How:** The restraint lesson supports the grade plan: the arena stays mid-value tawny so FX-SUN's small pale core and the two warm contact cores are the only near-highlights. The S04 worm's-eye toward the sun may silhouette the bodies; it is acceptable only because the splash's job is composition, and S05 restores full readability.
- **Check:** QA-VFX-06, QA-CAM-10

### L04-0066 · B1, B5, B8
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R004 Arsenal  expressive block rigs and readable weapon staging.md`
- **Gist:** Sampled Arsenal trailer: block rigs carry role through pose; few strong poses beat long interpolation; solve grips before flourish; blur is not hit evidence.
- **Verdict:** REFERENCE
- **Applies to:** C2 §3 pose library (`BB_VAULT`, `BB_FERAL_LAND`, `BB_RISE_PUNCH`, `BB_ROAR`); QA-ANI-09
- **How:** Supports C2's method: a small library of strongly differentiated key poses (shoulder level, head angle, foot spacing distinct per pose) carries Battle Beast's predator identity on R6, rather than many interpolated in-betweens. The mace grip is solved before the release flourish. No numbers transfer.
- **Check:** QA-ANI-09

### L04-0067 · S07, S08a, S09
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R007 Arcane Odyssey world scale, palette chapters, and heroic staging.md`
- **Gist:** Sampled Arcane Odyssey trailer: three environment scales; offset chest, pelvis and feet; finishes need readable consequences; beaten bodies show recovery potential.
- **Verdict:** APPLIED
- **Applies to:** `TG_DOWN` (10.70–18.00), foeStir 15.50; S08a, S09; C3 §2.8; brief §7.1; QA-VIS-02
- **How:** The foe in the crater lies with shoulder support and bent limbs (alive, beaten), not a limp ragdoll; his weak head lift at 15.50 proves recovery potential, matching the no-gore rule. Battle Beast's rim stance offsets chest, pelvis and feet (weight on the back leg, chest turned toward the sun in S09) instead of a symmetrical idle.
- **Check:** QA-VIS-02, QA-ANI-07

### L04-0068 · FX-CLASH, FX-BOOM, FX-CRASH
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R008 Tower Defense X ensemble silhouettes and battlefield hierarchy.md`
- **Gist:** Sampled TDX trailer: shared objectives for ensembles; silhouettes before labels; colour roles for identity, contact and residue; dust shows the receiving material.
- **Verdict:** REFERENCE
- **Applies to:** C4 §1.2 palette roles; FX-BOOM, FX-CRASH
- **How:** Backs C4's role split: warm pale tawny is the contact accent, ochre sand dust is the receiving material, dark sand rims the residue; no third hue. Battle Beast carries no energy colour of his own, so the warm accent is the clash itself. Ensemble content does not apply (two actors).
- **Check:** QA-VFX-07

### L04-0069 · S02
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R012 Loomian Legacy Worlds Apart  historical portal continuity and encounter staging.md`
- **Gist:** Historical Loomian teaser: portals need framed thresholds; a persistent cue bridges abstract transitions; establish destinations; participants must look aware of each other.
- **Verdict:** REFERENCE
- **Applies to:** S02 apex hold; B1–B2 mutual awareness; C3 §2.3
- **How:** The awareness point applies: the foe's chosen head turn toward Battle Beast (below, +z) at 2.60–3.00 answers Battle Beast's look up at 2.25, so the two are visibly aware of each other across the cut. Portal content does not apply.
- **Check:** QA-VIS-02

### L04-0070 · S01, S04, S05
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R013 Creatures of Sonaria  biome identity and nonhuman silhouette design.md`
- **Gist:** Sampled Sonaria trailer: nonhuman silhouettes need turn checkpoints; flight needs landmarks for height; peaks keep the head visible; motion shares one force direction.
- **Verdict:** APPLIED
- **Applies to:** S01 vault, S04 splash (column tops as height references for K at y 28), S05; FX-WIND and mane direction; C1 §4.1, §4.3; C2 §7; QA-CAM-10, QA-VIS-02
- **How:** Battle Beast's lion head and mane are his nonhuman feature: C1 checks they read at the vault crest (0.55), the splash (8.25) and the roar. Height is told by stable landmarks: the column tops (23.7) at the S04 frame edges sit just below K (28). Mane, dust and motes share one wind direction (FX-WIND), flipped only where the boom's pressure wave passes. At K-05/K-06 both heads stay readable through the flash.
- **Check:** QA-CAM-10, QA-VIS-02

### L04-0071 · S06, FX-BOOM
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R016 Dungeon Quest Yokai Peak  combat scale and equipment readability.md`
- **Gist:** Sampled Dungeon Quest trailer: attacks read on subdued arenas; one dominant footprint beats scattered sparks; partial concealment sells scale, then confirm it.
- **Verdict:** REFERENCE
- **Applies to:** S06 boom dome footprint; C4 §4.9
- **How:** Supports FX-BOOM's footprint discipline: the dome and ground ring are one dominant circular footprint centred under K, not scattered bursts; the wide S06 view confirms the scale the S05 close shot implied. Equipment content does not apply.
- **Check:** QA-VIS-02

### L04-0072 · K-06, S06
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R020 Fisch launch trailer  small actions, water staging, and surprise scale.md`
- **Gist:** Sampled Fisch trailer: small clear actions can trigger large consequences if causality holds; splashes matter after restraint; check tether attachments first.
- **Verdict:** REFERENCE
- **Applies to:** K-06 → S06; the small-to-large escalation
- **How:** The S05 → S06 cut is this shape: a fist at the scale of a body (S05) and then an arena-wide consequence (S06 dome, column crack, crater). The causal link is kept by the knock-down direction (−z and down) carrying across the cut and the dome centred on K. No numbers transfer.
- **Check:** QA-CAM-06

### L04-0073 · S02, S05, S09
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R021 Dress To Impress Halloween  cinematic faces, motivated light, and material contrast.md`
- **Gist:** Sampled DTI cinematic: separate dark figures with a narrow motivated rim, not outlines; test several lights; tilt only on a change, keeping an anchor.
- **Verdict:** APPLIED
- **Applies to:** the foe's sun rim (S02, S05), Battle Beast's tawny key; C4 §3.3 actor lights; C1 §1.4 roll; QA-CAM-07, QA-VFX-04
- **How:** The foe (often dark-costumed, Thragg red-black) is separated by a narrow warm rim motivated by the sun direction (−x), not a Highlight outline; Battle Beast gets the warm key. Both are checked against the bright S02 sky and the darker S07 floor. Camera roll stays within ±0.5° except where C1 declares it; at most one authored tilt, with a column as the vertical anchor.
- **Check:** QA-CAM-07, QA-VFX-04

### L04-0074 · S03, FX-SPRINT
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R024 Sonic Speed Simulator Sky Sanctuary  speed through architecture and route rhythm.md`
- **Gist:** Sampled Sonic trailer: speed reads through landmark passage and pose, not blur; partial camera tracking keeps background change; trails never hide feet.
- **Verdict:** APPLIED
- **Applies to:** S03 sprint (4.40–6.20); FX-SPRINT; C1 §4.2; C4 §4.4; QA-ANI-05, QA-VIS-02
- **How:** In S03 the camera starts over the shoulder and pulls back slower than he runs, so the colonnade, the NW lintel and stumps pass him: speed is told by landmarks at 26 studs/s, not by a speed-line overlay (banned). FX-SPRINT is one small sand puff per plant at the sole, behind the foot, never covering it; plants are checked with effects off.
- **Check:** QA-ANI-05, QA-VIS-02

### L04-0075 · S08a, S09
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R025 BedWars The Cage  ensemble acting, grounded contact, and a dramatic reveal.md`
- **Gist:** Sampled BedWars animation: each participant has a role and attention; low cameras expose support; reveals must leave a visibly changed state.
- **Verdict:** REFERENCE
- **Applies to:** S08a low camera from the crater (steps K-09…K-11); S09 final state; C1 §3
- **How:** S08a's low lens inside the crater makes his three steps' plants highly visible, so K-09…K-11 must hold (the note's warning). The ending reads as a changed state (foe down in the crater, Battle Beast standing on the rim against the sun), not as fading dust. Ensemble content does not apply.
- **Check:** QA-ANI-05, QA-VIS-02

### L04-0076 · S02, S03, S04, S07, M5
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R026 Wydkendrixk Roblox cinematic comparison.md`
- **Gist:** Owner's Wydkendrixk reference (M5), sampled: foreground body, distant destination and sky between tell airborne distance; grounded recovery differs from flight; rim dark faces.
- **Verdict:** APPLIED
- **Applies to:** M5; S02, S03 (unequal screen sizes across the sky), S04, S07 grounded landing; C6 §6; C1 §3; QA-CAM-10, QA-VIS-02
- **How:** The airborne composition is the note's: in S03 the foe is small upper-right against open sky while Battle Beast is large lower-left, so distance and approach read before slow motion. After the clash the state change is explicit: S07 is low and grounded (feral three-point, broad contact with the sand) after the airborne S04–S06. The foe's face keeps the sun rim in S02 (L04-0073). No comparison text or overlays.
- **Check:** QA-CAM-10, QA-VIS-02

### L04-0077 · S04, S05
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R027 Sukuna showcase and graphic staging.md`
- **Gist:** Sampled Sukuna showcase: reveals bracket everyday, theatrical, everyday; pose masses separate from the shot camera; extreme graphic frames are rare punctuation.
- **Verdict:** REFERENCE
- **Applies to:** S03 → S04 → S05 bracket (real → slow → real); `BB_RISE_PUNCH` mass separation
- **How:** The slow-motion window is bracketed the same way (real speed S03, theatrical S04, real speed S05), and the splash pose keeps head, arms and legs as separated masses from the S04 lens. Its inverted black-white graphic frames are not used: comic treatment and white blow-outs are banned in 324.
- **Check:** QA-VFX-06

### L04-0078 · FX-CLASH, FX-BOOM
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R028 Asta ultimate and controlled spectacle.md`
- **Gist:** Sampled Asta cutscene: a clean visual premise before complexity; one directional event outperforms many sparks; before, change and after must be distinguishable, never all white.
- **Verdict:** REFERENCE
- **Applies to:** FX-CLASH → FX-BOOM; C4 §4.8–4.9
- **How:** Supports the 324 hit stack: a clean premise (two fists converging in the slow-motion S04), one directional event per hit (ring across the axis; then the boom along the knock-down), and a recognisable after-state (the foe driven down, the dome rolling). Promotional overlays and long bright fields are not taken.
- **Check:** QA-VFX-06

### L04-0079 · K-06, S05, S06
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R029 Batman super and mechanical choreography.md`
- **Gist:** Owner Injustice Batman super, sampled: a wide frame holding everyone explains payoffs; contact and reaction are paired; chest hits chain head, chest, pelvis, feet.
- **Verdict:** APPLIED
- **Applies to:** K-06 reaction (`TG_HIT`); S05 medium-wide (both full bodies), S06 wide; C3 §2.7, §2.10; QA-ANI-18, QA-ANI-03
- **How:** K-06 enters at the chest (Torso (0, 0.4, −0.5)·s), so the foe's reaction chain starts at the chest, then the head whips back, then the pelvis and trailing legs follow 1–2 τ-frames later, launched along −z and down; not a whole-body simultaneous rotation. S05 keeps both full bodies in frame and S06 shows the foe, Battle Beast and the crater site together.
- **Check:** QA-ANI-18, QA-ANI-03

### L04-0080 · B8
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R031 Nisky Roblox animation bridge.md`
- **Gist:** Sampled Blender-to-Roblox tutorial: labelled diagnostic rigs expose axis errors; validate a small pose set; vary mass arrival order instead of symmetric arrival.
- **Verdict:** REFERENCE
- **Applies to:** `BB_ROAR` build (13.05–13.30), `BB_LOOKUP`; C2 §4.7
- **How:** The arrival-order exercise informs the roar: head leads back, chest opens, arms arrive last and asymmetric (one fist a beat behind), rather than all joints reaching `BB_ROAR` together. The Blender export path does not apply: 324 bodies are composer keys, no Animation assets.
- **Check:** QA-VIS-02

### L04-0081 · K-03, K-09…K-12
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R032 Joey Carlino foot contact study.md`
- **Gist:** Sampled foot-slip tutorial: name the support region per phase; compare world position over plants; stride matches root travel; rigid feet lift whole.
- **Verdict:** APPLIED
- **Applies to:** K-03 sprint plants, K-09…K-11 rim steps, K-12 roar plants; C2 §4.3, §4.7; C3 §3.1; QA-ANI-05, QA-ANI-07
- **How:** Each plant names its witness (far-face corners of the R6 leg block, the sole); C8's `plants` probe compares world position across the interval (≤ 0.05/frame, ≤ 0.10 total). Sprint stride equals root travel per cycle at 26 studs/s (LocoPack322 Run2 legs retimed to the root, never the root to the legs). Rigid feet lift whole; hips and torso show the transfer.
- **Check:** QA-ANI-05, QA-ANI-07

### L04-0082 · B4, B5, K-05, K-06
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R034 Pierrick motion paths and weapon arcs.md`
- **Gist:** Sampled motion-path tutorial: inspect the far tip, not only the hand; separate path shape from spacing; name features intent or accident; use the final camera.
- **Verdict:** APPLIED
- **Applies to:** both fist tips' paths into K-05/K-06; the mace head path 1.20–1.43; C2 §4.5; C8 §5.9; QA-ANI-14, QA-ANI-10
- **How:** Diagnostic traces are drawn for the fist tips (the contact witnesses) and the mace head, not the shoulders: the haymaker's right fist tip must sweep a clean arc ending at the foe's chest, and its spacing accelerates into contact (slow-in from the draw-back, fast through strike frames). Any reversal in the trace must be a named anticipation; otherwise it is fixed. Reviewed from the S05 lens and a side view.
- **Check:** QA-ANI-14, QA-ANI-10

### L04-0083 · S09, B9
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R036 Riot character animation and readable intention.md`
- **Gist:** Riot lesson, sampled: attitude must read before effects; appeal is unequal but balanced shapes; easing expresses a cause, not a preset.
- **Verdict:** REFERENCE
- **Applies to:** `BB_STAND_RIM` (14.60–18.00); C2 §7
- **How:** The final stance reads with effects off: weight on one leg, chest turned toward the sun, fists low, head up: unequal but balanced, vigilant and proud rather than a symmetric idle. Its slow head turn to the sun eases like a deliberate look, not a generic ease. No numbers transfer.
- **Check:** QA-VIS-02

### L04-0084 · global, S09
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R039 Roblox cutscene tutorial and camera handoff.md`
- **Gist:** Sampled cutscene tutorial: prototype with proxies; staging must survive positions and target sizes; review camera and body separately; ownership and cancellation matter.
- **Verdict:** APPLIED
- **Applies to:** brief §9.7 (CameraLease324), §9.9 step 1; C7 §5.3; C3 §5 target scales; QA-LIF-03, QA-LIF-05, QA-ANI-10
- **How:** 324 stages at a fixed remote origin O324, so position independence is by construction; the size variation the note warns about is handled by C3's bind-time scale solve (K-05/K-06 at 0.8–2.0). The camera path is first reviewed with mannequins (static proxies), bodies later. Lease ownership: a foreign lease at 8.0 leaves the sentinel camera untouched; interrupts restore once.
- **Check:** QA-LIF-03, QA-LIF-05, QA-ANI-10

### L04-0085 · FX-LAUNCH, S03, S04
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R040 Gravity cinematics and spatial legibility.md`
- **Gist:** Sampled gravity comparison: floating rocks need a causing gesture, body-relative scale and a foreground depth cue; establish still support first; keep one stable relationship.
- **Verdict:** APPLIED
- **Applies to:** FX-LAUNCH torn rocks and slabs (6.20) hanging through S04; C4 §5.2–5.3; C6 §2 (the comic's floating debris); QA-VFX-01, QA-CAM-04, QA-VIS-02
- **How:** The rocks are caused by the launch: the floor is still (B3), his toe-off at 6.20 tears them up, so the viewer links cause and effect. In S04 they hang at rate 0.1 at varied depths, with one larger slab near the lens as the foreground depth cue (clear of the lens by ≥ 0.6) and smaller pieces around the pair; the pair midpoint stays the stable relationship while the camera orbits. Rocks are solid props (meshes), not VFX.
- **Check:** QA-VFX-01, QA-CAM-04, QA-VIS-02

### L04-0086 · S09
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R043 Charge mechanical contact and restrained acting.md`
- **Gist:** Sampled CHARGE film card: one dominant relationship per shot; organic versus mechanical silhouettes; displacement before sparks; a small aftermath gesture defines character.
- **Verdict:** REFERENCE
- **Applies to:** S09 aftermath gesture; C2 §4.8
- **How:** Contact staging duplicates L04-0033. It adds one point: the aftermath gesture should come from the preceding action and the character; for Battle Beast that is the slow head turn to the sun after the roar (respect for a worthy rival, not an idle loop).
- **Check:** QA-VIS-02

### L04-0087 · S02, S09
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R045 Coffee Run lateral staging and environmental rhythm.md`
- **Gist:** Sampled Coffee Run: readable lateral travel; returning to a landmark lets a changed pose show the result; never match the nearest background's value.
- **Verdict:** REFERENCE
- **Applies to:** S09 return to the sun and colosseum composition seen in S02; C1 §4.5
- **How:** S09 returns to the image language of S02 (a figure on the +x side against the sun), now with Battle Beast standing where his rival hung: a familiar landmark with a changed state. The value rule supports keeping the warm-keyed body darker than the sun haze behind him (rim, not merge).
- **Check:** QA-VIS-02

### L04-0088 · B1, B7, K-01, K-08
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R046 Hero drawn poses and dimensional staging.md`
- **Gist:** Sampled HERO film: in grounded poses every limb has a job (support, gather, brace, counter); compression is not uniform; check weight from the final camera.
- **Verdict:** APPLIED
- **Applies to:** `BB_FERAL_LAND` (1.43, three-point on the mace head) and the K-08 landing at L2 (10.70, palm_R + soles); C2 §3.1, §3.3; QA-ANI-08, QA-ANI-09, QA-VIS-02
- **How:** Each feral landing assigns jobs: K-01 right fist drives the mace head into the sand (support), left leg tucked under the torso (gathering), right leg wider back (base), left arm out (counterbalance), head up toward the lens. K-08 repeats with the palm instead of the mace. Joints do not compress equally or simultaneously; weight is checked from the S01 and S07 lenses.
- **Check:** QA-ANI-08, QA-ANI-09

### L04-0089 · —
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R048 Charge making of and surface hierarchy.md`
- **Gist:** Sampled CHARGE making-of: facial sculpt form before wrinkles; a sculpt view is not a topology audit; review form, texture, deformation and lighting as separate representations.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER. Facial sculpting and retopology; 324 builds no model and the R6 doubles have no facial rig.
- **Check:** —

### L04-0090 · B1, K-01
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R050 Snow acting workflow and hand contact.md`
- **Gist:** Sampled Snow workflow: small acting tasks expose contact problems; keep presentation and diagnostic views side by side; stage grip changes as actions.
- **Verdict:** REFERENCE
- **Applies to:** K-01 mace grip and release; C8 §7.3 captures
- **How:** The two-view habit is used for the mace: the S01 lens plus a side diagnostic camera at L1 during 1.43–1.85, so a fist floating off the grip or a mace head sinking below the sand cannot hide behind the dust. The release is a staged action (fist opens), not a fade. Other content duplicates L04-0029/0040.
- **Check:** QA-ANI-05

### L04-0091 · FX-CLASH
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R053 Red slash hierarchy.md`
- **Gist:** Sampled red-slash GIF: one strong shape survives small size; brightest regions need a job; directional strokes differ from radial contacts; residue stays dimmer.
- **Verdict:** REFERENCE
- **Applies to:** FX-CLASH layer hierarchy; C4 §4.8
- **How:** Backs CLASH_A's structure: the compact pale core (2.6) is the only near-white spot and sits at the contact; the ring is the one strong shape; sparks and dust are residue at lower brightness. The red palette is excluded in 324 (no red hues, QA-VFX-07); only the hierarchy transfers.
- **Check:** QA-VFX-07

### L04-0092 · FX-BOOM, FX-CRASH
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R054 Explosion timing and scale.md`
- **Gist:** Sampled explosion GIF: announce, expand, decay; core and perimeter never both dominate; sparks keep dominant directions; chart each layer; choose ground or airborne rings.
- **Verdict:** APPLIED
- **Applies to:** FX-BOOM (BOOM_A core → BOOM_FRONT perimeter → BOOM_DOME dust → BOOM_GROUND ground ring), FX-CRASH; C4 §4.9–4.10; QA-VFX-04, QA-VFX-06, QA-VIS-02
- **How:** FX-BOOM already follows the order: core at 9.30 (held 4 frames), then the camera-facing shock front grows at 120 studs/τ-s while the core fades (the ring takes over, the core does not compete), the dome lags and thins, and a separate ground ring at 9.60 is the floor arrival (ground, not airborne). Sparks go in a 40° cone along d₆, not a symmetric starburst. Proposal for C4: publish the per-layer onset/peak/decay/end chart for FX-BOOM and FX-CRASH next to the rows so C8 can check that no two layers peak on the same frame.
- **Check:** QA-VFX-06, QA-VIS-02

### L04-0093 · FX-CLASH, S05
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R060 Red slash contact shapes.md`
- **Gist:** Sampled red-slash showcase: 3D arrangements project differently by view; an action plane seen edge-on collapses to a thin line; design for the cameras used.
- **Verdict:** APPLIED
- **Applies to:** FX-CLASH CLASH_A orientation versus the S05 lens; C4 §4.8; C1 S05; QA-VIS-02, QA-VFX-08
- **How:** CLASH_A puts the ring, crescents and sparks in the plane with normal (0, 0, 1), the action axis. The S05 lens sits on +x looking −x, so that plane contains the view direction and the whole sheet is seen exactly edge-on: a vertical line between the fists, not a ring. That works as a sharp accent but loses the "ring blows out" read. Proposal for C4: keep crescents and sparks in-plane (the edge-on sheet), but make `ringBright` camera-facing or tilt the plane 25–30° toward the S05 lens, and verify in the S05 still at 9.0667.
- **Check:** QA-VIS-02, QA-VFX-08

### L04-0094 · FX-CRASH, FX-LAND2
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R063 Cross impact and ground geometry.md`
- **Gist:** Sampled cross impact: a compact central symbol organises a wide release; dark ground patches can read as holes; group vertical elements; coplanar layers flicker.
- **Verdict:** REFERENCE
- **Applies to:** FX-CRASH at X (10.20), the 281 crater props; C4 §4.10, §5.5
- **How:** The crater at X is real geometry (281 crater meshes), so its dark sand reads as a physical dent, not an ambiguous decal; the burst above it is a compact centre with grouped dust columns. Ground-hugging layers are offset from the crater surfaces to avoid z-fighting (the note's coplanar warning). The cut ends before the crater would need clearing.
- **Check:** QA-VIS-02

### L04-0095 · FX-LAUNCH, FX-CRASH
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R068 Earth spikes material and contact.md`
- **Gist:** Sampled earth-spike demo: start from the substrate; rocks leaving sand need displaced sand; related fracture angles; texture scale matches the world; decide endings.
- **Verdict:** APPLIED
- **Applies to:** FX-LAUNCH torn rocks and slabs (`BB281_Slab1–8`, `BB281_Debris1–4`); FX-CRASH; C4 §5.2–5.6; QA-VFX-01, QA-VIS-02
- **How:** The torn rocks are the 281 set's own Debris and Slab meshes (same sandstone material and texel scale as the ruins), so they belong to the floor they leave; their tilt directions share the launch's radial pattern from L. Proposal for C4: give each heave a sand collar (a low dust puff at its socket on the launch frame) so no rock appears to start above the sand. They land and stay as rubble (C4 §5.6), which is inside the cut, so nothing needs to vanish on screen.
- **Check:** QA-VFX-01, QA-VIS-02

### L04-0096 · FX-ROAR, S08b
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R071 Transformation aura and character framing.md`
- **Gist:** Sampled transformation aura: effects should make the character more present; keep head, hands and chest visible; tall columns steal focus; debris obeys cleanup.
- **Verdict:** REFERENCE
- **Applies to:** FX-ROAR (13.30–14.20); S08b; C4 §4.12
- **How:** Supports FX-ROAR's constraint that nothing hides his face: the pressure ring hugs the ground and pushes sand outward from his feet, leaving head, mane, chest and fists clear in the S08b frontal lens. No vertical column of energy is added; the sand pushed away settles within the shot.
- **Check:** QA-VIS-02

### L04-0097 · FX-DIVE, FX-VAULT
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R073 Tesla arcs spatial endpoints.md`
- **Gist:** Sampled Tesla-arc breakdown: arcs are anchor graphs with stable endpoints; test effects on stationary, translating and rotating objects to catch mixed coordinate spaces.
- **Verdict:** REFERENCE
- **Applies to:** body-attached rows FX-VAULT, FX-DIVE; C4 §1.4; QA-VFX-08
- **How:** No electricity in 324; one QA idea transfers: body-attached streaks and wind (FX-DIVE on the diving foe, FX-VAULT on Battle Beast) are tested on a translating and rotating double so their anchors stay on the body and nothing stretches between local and world space.
- **Check:** QA-VFX-08

### L04-0098 · —
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R076 Daily rewards hierarchy.md`
- **Gist:** Owner-supplied daily-reward screen: asymmetric calendar climax, ambiguous countdown-as-button, punitive warning weight; Figma component exercise.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI. Reward-screen design; nothing in the cutscene.
- **Check:** —

### L04-0099 · —
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R079 Ability key hierarchy.md`
- **Gist:** Owner crop of two ability cards under a slanted meter: key tab hierarchy, label sizing, distinct cooldown versus unavailable states.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI. HUD card design; the HUD is hidden during 324 and no card changes.
- **Check:** —

### L04-0100 · —
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R087 Anime unit inventory.md`
- **Gist:** Portfolio inventory board: thin cyan frame, currency readouts, risky adjacent equip/unequip actions, empty-state limits.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI. Inventory interface; not used by the cut.
- **Check:** —

## 14 Studio Production\Quality Expansion\Workflows

### L04-0101 · B1–B9, B4, K-06
- **Path:** `14 Studio Production\Quality Expansion\Workflows\Animation principles and Blender quality.md`
- **Gist:** Twelve principles for R6: compress through pose, anticipation prepares attention, timing versus spacing, record seconds and fps, brief stillness beats long slow motion.
- **Verdict:** APPLIED
- **Applies to:** B1–B9; brief §8.1–8.2 (60 fps grid, τ); C2 §1.5, §4; QA-ANI-09, QA-ANI-19, QA-FPS-02
- **How:** Landings compress through root lowering and tucked legs, never by scaling the double. All 324 times are on the 60 fps grid in seconds with τ beside real t, so recording rates never leak in. The slow motion is one owner-requested 2.35 s window; the hits themselves are fast (4–8 frames) with hit-stop holds, matching "brief stillness and a fast release". Exaggeration is chosen once per beat: at K-06 the foe and the arena react hugely while Battle Beast's own motion stays compact.
- **Check:** QA-ANI-09, QA-ANI-19, QA-FPS-02

### L04-0102 · S04, S05, global
- **Path:** `14 Studio Production\Quality Expansion\Workflows\Cutscene directing and camera craft.md`
- **Gist:** Directing method: a question per cut, a job per shot, a stable origin with markers, explicit cuts, mawarikomi proved by parallax; one timeline for everything.
- **Verdict:** APPLIED
- **Applies to:** S04 orbit → S05 release; brief §4.1 (O324, arena space A, markers K, P0, L1, L, Apex, X, L2, Rim); BeastChoreography324 `C.Shot`, `C.Tau`; C1 §1.1–1.3, §4.3; QA-CAM-01, QA-CAM-11, QA-AUD-02, QA-NET-01
- **How:** 324 already has the note's stable origin and named markers. The S04 orbit centres on the pair midpoint, its rotation is proved by parallax of columns at different distances (NE column, the stumps, the arcade), and at 8.75 the release keeps the established axis (Battle Beast screen-left, foe screen-right). Cuts are discrete shot rows, never interpolated; captions, camera and FX all read the same real t; a late start samples the current state.
- **Check:** QA-CAM-01, QA-CAM-11, QA-AUD-02, QA-NET-01

## 02 R6 Animation\Development Encyclopedia\Animation Research

### L04-0103 · global
- **Path:** `02 R6 Animation\Development Encyclopedia\Animation Research\02 Compose procedural motion without accumulating stale poses.md`
- **Gist:** Procedural layers compose from a fresh authored base each frame, one owner per joint, stated frames and order; never multiply into last output.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastChoreography324 pose evaluation (C7 §2.12 purity); BeastDirector324 `_update` order (C7 §5.5); QA-FPS-03, QA-ANI-16
- **How:** The composer copy stays stateless: every frame the pose is rebuilt from the authored data at τ (base keys → clips → noise → constraints), so a constant look constraint cannot accumulate a twist; the director is the only writer of the doubles' joints. C8's random-order sampling (600 times, equal to the forward pass within 10⁻⁴) is the direct test of this note.
- **Check:** QA-FPS-03, QA-ANI-16

### L04-0104 · global
- **Path:** `02 R6 Animation\Development Encyclopedia\Animation Research\03 Prove animation replication with three observers.md`
- **Gist:** Compare performer, server and a remote observer for one action occurrence; name each replicated channel's sender and late behaviour; animation markers never authorise damage.
- **Verdict:** REFERENCE
- **Applies to:** brief §9.2 (participant clients each run their own director on local doubles); QA-NET-01, QA-DMG-01
- **How:** 324 replicates no animation: each participant client builds its own doubles and plays the same deterministic spec on the shared server clock, so the "three observers" become caster client, target client and a bystander (who creates nothing). The late-join rule (enter at the current t, skip expired bursts) is C8's QA-NET case. Damage stays server-side at 9.30.
- **Check:** QA-NET-01, QA-DMG-01

### L04-0105 · B3, B4, B5, C2
- **Path:** `02 R6 Animation\Development Encyclopedia\Animation Research\04 Design a per-joint blend matrix for combat.md`
- **Gist:** Write a per-joint, per-phase ownership matrix before choosing priorities; blending two planted poses is not a planted transition; test entries from asymmetric locomotion phases.
- **Verdict:** APPLIED
- **Applies to:** C2 §4 layer stacks (LocoPack322 Run2 legs + keyed upper body in B3; keys only in B4–B5); BeastChoreography324 layer masks and blends; QA-ANI-05, QA-ANI-01
- **How:** C2's layer tables are this matrix: in the sprint the Run2 clip owns hips and legs while keys own torso, arms and neck; from the brake into `BB_LOAD` (5.85) ownership of the legs passes to keys over a blend window that starts on a planted foot (not mid-swing), so the K-04 plant survives the hand-over. Entry into the load is checked from both leg phases in case the sprint start moves within its F±0.10.
- **Check:** QA-ANI-05, QA-ANI-01

### L04-0106 · B1, K-01
- **Path:** `02 R6 Animation\Development Encyclopedia\Animation Research\06 Export equipment animation with a stable joint topology.md`
- **Gist:** Equipment is part of the rig contract: record anchor, joint and rest offsets; parent switches preserve world pose; freeze topology per revision; test interrupts.
- **Verdict:** APPLIED
- **Applies to:** the mace (`Wardrobe134B`, `MaceGrip135F` Motor6D, pose key `Weapon`); C7 §2.9 (D20), §5.4; C2 §6.2; QA-ANI-01, QA-LIF-03
- **How:** G1 records a topology receipt for the double: which part is the mace, its Motor6D (`MaceGrip135F`), Part0/Part1, C0/C1 at rest. At the release frame the world CFrame of the mace is computed from that chain and the mace is re-anchored at exactly that pose (no snap). An interrupt at 1.0 (before the release) and at 6.5 (after) must both clean up the double and the anchored mace.
- **Check:** QA-ANI-01, QA-LIF-03

### L04-0107 · B4, B5, K-05, K-06
- **Path:** `02 R6 Animation\Development Encyclopedia\Animation Research\07 Preserve anime timing through curve representation changes.md`
- **Gist:** Curve conversion changes between-key motion; plan beats; annotate intended discontinuities; holds are not frame-rate artefacts; retiming must move its events too.
- **Verdict:** APPLIED
- **Applies to:** the τ rate map (brief §8.2) as a retiming of B4–B5; declared snaps; composer quaternion interpolation; C7 §2.3, §6.4; QA-ANI-02, QA-ANI-16, QA-FPS-02
- **How:** Body keys are authored in τ and interpolated as quaternions (shortest path except declared spins), so slow motion retimes without changing paths. Intended discontinuities (K-05/K-06 hit snaps) are declared in `snaps` so cleanup never smooths them. Every event (contacts, FX births, cues) is re-expressed through `C.TauToReal`, so the retiming moves its event map with it; the hit-stop holds are authored holds, not dropped frames.
- **Check:** QA-ANI-02, QA-ANI-16, QA-FPS-02

### L04-0108 · K-05, K-06, C3 §5
- **Path:** `02 R6 Animation\Development Encyclopedia\Animation Research\09 Evaluate R6 contact reachability before adding IK.md`
- **Gist:** Before solvers, define surface contact witnesses, map rigid-chain reach without wrecking the pose, rank competing contacts, and lock support identity per interval.
- **Verdict:** APPLIED
- **Applies to:** K-05/K-06 strike constraints at target scales 0.8–2.0 (and the 2.3–2.65 ceiling); K-01, K-08 plants; C3 §4.3, §5.2–5.5; BeastChoreography324 `strike`, `plant`; QA-ANI-10, QA-ANI-12
- **How:** The witnesses are surface points (fist tips, the foe's Torso front face, far-face sole corners), not part centres. C3's bind-time solve moves roots and the shell (body spacing), never stretches a rigid arm; above the reach envelope (2.3–2.65) the miss is reported, not forced. Where K-05 and K-06 compete for the same arm chain, K-06 (damage) has priority. Plants keep one support identity for their interval.
- **Check:** QA-ANI-10, QA-ANI-12

### L04-0109 · —
- **Path:** `02 R6 Animation\Development Encyclopedia\Animation Research\11 Treat animation assets and track caches as stateful resources.md`
- **Gist:** Animation descriptors, loaded tracks and playback occurrences have different lifetimes; cache per Animator and character generation; explicit readiness states and bounded failure.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API. 324 uses no Animation, Animator or AnimationTrack (QA-CON-05); its readiness concerns (Beast324Assets preload, bounded black hold ≤ 1.00 s) are covered by brief §9.7 and the B01–B03 streaming entries.
- **Check:** —

### L04-0110 · global
- **Path:** `02 R6 Animation\Development Encyclopedia\Animation Research\12 Test interruptions as animation state transitions.md`
- **Gist:** Interruptions are transitions: name reasons, test ownership boundaries, rank cases, make cleanup idempotent with tokens, separate visual fade from logical release.
- **Verdict:** APPLIED
- **Applies to:** C8 QA-LIF-03 interrupt list (0.10, 1.0, 6.5, 7.5, 8.99, 9.02, 9.31, 13.0, 17.6, 17.85); BeastDirector324 `Destroy`; C7 §5.1; QA-LIF-03, QA-LIF-04
- **How:** C8's interrupt times are boundary cases in this note's sense: inside the black hold, before the mace release, inside the slow ramp, at full slow, a frame before K-05, inside each hold, during the walk, under the cover and after restore. Cleanup is idempotent (calling `Destroy` twice is harmless; a stale callback from an old run checks its token), and the camera lease is released immediately while particle tails may finish.
- **Check:** QA-LIF-03, QA-LIF-04

## 02 R6 Animation\Development Encyclopedia\Combat Animation Studies\Animation Direction

### L04-0111 · B4, B5, K-05, K-06
- **Path:** `02 R6 Animation\Development Encyclopedia\Combat Animation Studies\Animation Direction\01 Direct intentional anime timing without excusing twitch.md`
- **Gist:** Label suspicious intervals (accent, hold, transition, settling, unexplained); separate symptom from cause; hit stops state which channels pause; effects never hide repairs.
- **Verdict:** APPLIED
- **Applies to:** holds 3 and 4 frames (brief §8.2); C8 §7.4 defect log; C2 §4.5; QA-ANI-16, QA-ANI-19, QA-CAM-08
- **How:** The 324 hit stops say exactly what pauses: τ (both bodies, τ-clocked emitters, ballistic props) stops; real-t camera shake, FOV punch, flash and audio continue; no gameplay pauses. C8's defect log uses the five labels so a deliberate K-05 snap is never "fixed" into mush, while an unexplained shoulder reversal near the guard is. Reviews are effects-off first.
- **Check:** QA-ANI-16, QA-ANI-19

### L04-0112 · global, C6
- **Path:** `02 R6 Animation\Development Encyclopedia\Combat Animation Studies\Animation Direction\04 Compare combat references without false quality scores.md`
- **Gist:** Compare bounded claims: give sources jobs, write comparison cards with review mode, transfer question and exclusion; mark criteria by evidence state; no averaged scores.
- **Verdict:** APPLIED
- **Applies to:** C6 receipts (M1–M6) and §8 per-shot reference map; C8 §7 QA-VIS stills beside receipts; QA-VIS-01…04
- **How:** Each 324 receipt is a comparison card: M2 frames answer "drawn-back punch silhouette and dark-rimmed ring" and exclude "timing, sound, blood"; M3 answers "frontal authority framing" and excludes "cape physics". Seek times are recorded as requested positions. QA-VIS sign-off marks each criterion (intent, silhouette, support, continuity, recovery, presentation) per still; no single quality number.
- **Check:** QA-VIS-01, QA-VIS-04

## 02 R6 Animation\Development Encyclopedia\Combat Animation Studies\Anime and Fighting Games

### L04-0113 · B3, B5, K-04, K-05, K-06
- **Path:** `02 R6 Animation\Development Encyclopedia\Combat Animation Studies\Anime and Fighting Games\03 Ryu - clean staging and a legible attack chain.md`
- **Gist:** Sampled Ryu guide: plain stages make range comparable; match end and start poses before blending; author take-off and landing; keep range honest.
- **Verdict:** APPLIED
- **Applies to:** the chain K-05 → K-06 (9.00 → 9.30); B3 load → launch (5.85–6.20); C2 §4.3, §4.5; QA-ANI-01, QA-ANI-14
- **How:** The pose at the K-05 hold end and the haymaker's first key share root orientation and left-arm position, so the 0.25 s between hits is one continuous body action, not a blend of two unrelated clips. The launch has a real take-off (load crouch, toe-off at 6.20) and the vault a real landing, both ballistic in τ. Range is honest: K-06 is reached by the fist travelling, not by teleporting the root.
- **Check:** QA-ANI-01, QA-ANI-14

### L04-0114 · K-05, K-06, B5
- **Path:** `02 R6 Animation\Development Encyclopedia\Combat Animation Studies\Anime and Fighting Games\04 Naruto and Sasuke - purposeful hand-to-hand choreography.md`
- **Gist:** Sampled Naruto/Sasuke exchange: poses answer each other; R6 arm ends meet in broad zones; store spatial relations at contacts; holds are authored.
- **Verdict:** APPLIED
- **Applies to:** K-05 meeting zone, the foe's guard opening (9.05–9.30) as the answer to K-05, K-06 as the answer to that opening; C3 §2.6, §4.1; QA-ANI-10, QA-ANI-18
- **How:** The exchange is written as question and answer: fists meet (K-05) → his arm is driven back and wide, guard open (answer) → Battle Beast's right fist enters the opening (K-06). The K-05 contact is an arm-end zone (±0.2 knuckle boxes, arms anti-parallel within 35°), not fingers. C3 stores the relative distance and facing at each contact so both actors are solved together.
- **Check:** QA-ANI-10, QA-ANI-18

### L04-0115 · B4, K-05
- **Path:** `02 R6 Animation\Development Encyclopedia\Combat Animation Studies\Anime and Fighting Games\05 Jin Mori - kick silhouettes and intentional exposure.md`
- **Gist:** Sampled Jin Mori kicks: three masses, one strong diagonal and a counter-diagonal torso; phase boards must be orderable; deliberate holds versus stutter.
- **Verdict:** REFERENCE
- **Applies to:** `BB_RISE_PUNCH` / `TG_DIVE` silhouettes; C2 §3.3; C3 §2.4
- **How:** The splash pose uses one main diagonal per body (his rising line lower-left to K, the foe's dive line upper-right to K) with the torsos as counter-diagonals and arms spread to frame, not hide, the fists. The four-board test (cock, strike, recoil, recovery) is a useful C2 review step. Kick content and reaction inserts do not apply.
- **Check:** QA-ANI-09

### L04-0116 · B4, B5, K-06, FX-SLOW
- **Path:** `02 R6 Animation\Development Encyclopedia\Combat Animation Studies\Anime and Fighting Games\06 Naoya - speed staging without invisible gameplay.md`
- **Gist:** Sampled Naoya scene: stillness then sudden displacement shows speed; head turns give impacts direction; close for expression, wide for space; declare trail space.
- **Verdict:** APPLIED
- **Applies to:** B4 → B5 (slow window then full-speed release at 8.75); K-06 foe head response; FX-SLOW wakes; S05 then S06; C3 §2.7; C4 §4.7; QA-ANI-18, QA-VFX-09
- **How:** The cut's speed read is this contrast: near-still bodies in S04 (rate 0.1), then 0.25 s of full speed into two contacts. At K-06 the foe's rigid head turns back along the blow (chin up and away from the fist) one τ-frame after the chest, within the 45° snap allowance, so the impact has a direction. FX-SLOW wakes are released into world space (they stay where the bodies were) and are cleared before S05.
- **Check:** QA-ANI-18, QA-ANI-02, QA-VFX-09

## 02 R6 Animation\Development Encyclopedia\Combat Animation Studies

### L04-0117 · global
- **Path:** `02 R6 Animation\Development Encyclopedia\Combat Animation Studies\Claude combat animation brief.md`
- **Gist:** Execution brief: read rules and rig, write an action contract, block an isolated study, preview effects-off from several views, then add effects; never claim perfection.
- **Verdict:** CONSTRAINT
- **Applies to:** C2 §4 beat contracts; brief §9.9 slices; C8 §7, §10; QA-VIS-01, QA-ANI-09
- **How:** Each beat B1–B9 in C2 carries the brief's action contract (emotion, direction, contact region, grounded/airborne, support leg, root owner, duration, rig limits). Phase C blocks B3–B6 effects-off first and reviews front, side, three-quarter and the shot lens. Hit/miss previews collapse to the one authored outcome (a cinematic), but interrupt previews are kept (QA-LIF-03). Reports use pass/revise/unknown and never "perfect".
- **Check:** QA-VIS-01, QA-ANI-09

## 02 R6 Animation\Development Encyclopedia\Combat Animation Studies\Production Lab

### L04-0118 · B4, B5, K-05, K-06
- **Path:** `02 R6 Animation\Development Encyclopedia\Combat Animation Studies\Production Lab\03 Compose anime fight rhythm without jitter.md`
- **Gist:** Align gameplay, body and presentation timelines; name the dominant beat; each strike changes something; contrast buildup, pause and release; accents peak separately.
- **Verdict:** APPLIED
- **Applies to:** brief §8 (server DamageAt 9.30 / body τ / presentation real t); the two-hit phrase; C5 §5.1 one escalating stack; C4 §4.8–4.9; QA-CON-02, QA-AUD-04, QA-VFX-02
- **How:** The three rows exist: gameplay (one damage at 9.30, server), body (τ, rate map and holds), presentation (camera, flash, audio on real t). The phrase's dominant beat is K-06; K-05 is the lesser beat (smaller flare, no dome), and between them the change is specific (other arm, chest instead of fist, downward direction). Buildup (slow window) → pause (hush) → release (two hits) is the contrast the note asks for.
- **Check:** QA-CON-02, QA-AUD-04, QA-VFX-02

### L04-0119 · global
- **Path:** `02 R6 Animation\Development Encyclopedia\Combat Animation Studies\Production Lab\04 Audit R6 combat animation with reproducible evidence.md`
- **Gist:** Audit with a bounded claim and baseline; find the first failing stage; one repair at a time; defect ledger statuses from observed to verified remotely.
- **Verdict:** APPLIED
- **Applies to:** C8 §7.4 defect log, §9 build log; brief §12 change control; QA-VIS-04, QA-LIF-04
- **How:** C8's defect log adopts the status ladder (observed → hypothesis → repaired in data → verified in Edit harness → verified in Play by the owner), so "fixed" never hides which boundary was checked. Each Phase C repair changes one thing and reruns the same harness probe on the same frames; the 06 build log records before/after per brief §12.
- **Check:** QA-VIS-04, QA-LIF-04

## 02 R6 Animation\Development Encyclopedia\Combat Animation Studies\Roblox Combat

### L04-0120 · K-05, K-06, FX-CLASH, FX-BOOM
- **Path:** `02 R6 Animation\Development Encyclopedia\Combat Animation Studies\Roblox Combat\02 Tze - early Jujutsu Shenanigans impact readability.md`
- **Gist:** Sampled early JJS clips: body gives direction before the flash; centre impacts on the contact, not the root; check the first clear frame; ablate layers.
- **Verdict:** APPLIED
- **Applies to:** FX-CLASH at the fist-pair midpoint, FX-BOOM at the foe's chest; C4 §4.8–4.9; C8 §5 `origins`, §7 effects-off pass; QA-VFX-08, QA-VIS-02
- **How:** Both bursts are anchored to the contact witnesses (K-05 midpoint of the two fist tips, K-06 chest point), checked within 0.3 by `origins`, never at a root. The approach is fully visible before each flash (S04 → S05 bodies). C8's review captures the first clear frame after each hold release (9.0667, 9.3833) to confirm a coherent follow-through, and ablates flash, ring, dust and shake one at a time.
- **Check:** QA-VFX-08, QA-VIS-02

## 08 Scripting and APIs\Development Encyclopedia\Engineering Recipes

### L04-0121 · S00, global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Engineering Recipes\03 Streaming readiness for distant cinematic stages.md`
- **Gist:** Distant stages are readiness dependencies: required versus optional anchors, bounded preparation, one stable stage frame, no effects at missing targets, release on cancel.
- **Verdict:** CONSTRAINT
- **Applies to:** O324 stage (brief §4.1); `Beast324Assets` via `AssetStreaming310`; S00 black hold (max 1.00 s); BeastStage324 readiness; brief §9.7 stand-ins; QA-LIF-06, QA-LIF-03
- **How:** Required anchors are the sand floor, the columns and lintel the lenses frame, and the crater/prop handles; optional are far dunes and mesas. The director holds black until required anchors exist (≤ 1.00 s), else uses stand-ins and completes. Every camera key, actor root and FX anchor derives from the single O324/A transform, so a late-arriving mesa cannot move anything. No unbounded waits on optional parts.
- **Check:** QA-LIF-06, QA-LIF-03

### L04-0122 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Engineering Recipes\06 Camera leases and recovery when cinematics overlap.md`
- **Gist:** Camera control is a lease: owner, priority, token; stale writes ignored; release only what you own; shake composed over the base; test overlapping cancels.
- **Verdict:** CONSTRAINT
- **Applies to:** `CameraLease324`, `Cinematic101Active` (brief §9.7); BeastDirector324 lease and shake composition (C7 §5.3); hiding other players; QA-LIF-05, QA-CAM-08, QA-LIF-03
- **How:** The director writes the camera only while it holds `CameraLease324`; a foreign lease at 8.0 makes it stop writing and skip camera restore (QA-LIF-05). Shake and FOV punch are composed on top of the authored base path, so CameraShake off returns the exact base. Restore under black at 17.80 resolves the current character, not a captured old one; other-player hiding is restored only for what 324 hid.
- **Check:** QA-LIF-05, QA-CAM-08, QA-LIF-03

### L04-0123 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Engineering Recipes\09 Bounded observability that explains a bad cinematic.md`
- **Gist:** Trace one accepted action's lifecycle with bounded IDs, generations, phases and reason codes; label clocks; count drops; never upload or log personal data.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324 reason codes, printed once per client (C7 §5.8); the Play summary line (QA-DMG-01); C8 §8 "read Output after Play stops"; QA-DMG-01, QA-LIF-01
- **How:** The director emits a fixed vocabulary of reason codes (for example stage timeout, missing assets, foreign lease, validation fallback) once per client per run, plus one summary line with run id, clock source and the damage time; nothing per frame, nothing personal. The owner's Play checklist reads only these lines after Play stops.
- **Check:** QA-DMG-01, QA-LIF-01

### L04-0124 · B4, B5, global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Engineering Recipes\11 Timeline intervals keep R6 contact and VFX on one clock.md`
- **Gist:** Fire cues on interval crossing, never equality; define seek and late-arrival policies; drive outputs from one clock and map time scaling once.
- **Verdict:** CONSTRAINT
- **Applies to:** every one-shot (FX bursts, flashes, audio cues) in BeastFX324 / `CinemaCues264.Q.Beast324`; the τ rate map as the single time transform; QA-AUD-04, QA-FPS-01, QA-NET-01, QA-VFX-03
- **How:** One-shots fire on interval crossing on their own clock (body-space bursts in τ, flashes and audio in real t), so a 30 Hz client never misses the 9.30 cue. Slow motion is one mapping (`C.Tau`) used by bodies, ballistic props and `TimeScale`, never separately stretched effects. A late start skips expired decorative bursts and reconstructs the current phase. Rewinds fire nothing.
- **Check:** QA-AUD-04, QA-FPS-01, QA-NET-01

## 90 Research Archive\Campaigns\Roblox Development Encyclopedia 2026-10-17\Reference Video Library

### L04-0125 · —
- **Path:** `90 Research Archive\Campaigns\Roblox Development Encyclopedia 2026-10-17\Reference Video Library\Animation Craft.md`
- **Gist:** Catalog of about fifty animation-craft video leads (timing, weight, quaternions, graph editor, foot-slide fixes), nearly all downloaded but not visually reviewed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Unreviewed leads cannot be cited as receipts (reference-first rule); the principles they point to are carried by the reviewed studies in this batch (L04-0101, L04-0107, L04-0081).
- **Check:** —

### L04-0126 · —
- **Path:** `90 Research Archive\Campaigns\Roblox Development Encyclopedia 2026-10-17\Reference Video Library\Cinematic Transitions.md`
- **Gist:** Two GDC talk leads (Uncharted 4 physics animation, The Last of Us melee), downloaded, not reviewed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Unviewed catalog entries; no 324 value can rest on them.
- **Check:** —

### L04-0127 · B4, B5
- **Path:** `90 Research Archive\Campaigns\Roblox Development Encyclopedia 2026-10-17\Reference Video Library\Combat Animation.md`
- **Gist:** Route to combat references with sampled-frame studies (Steve Fox, Hwoarang, Jin Mori, Naoya, Naruto vs Sasuke, Ryu) plus unreviewed GDC leads.
- **Verdict:** REFERENCE
- **Applies to:** C2/C6 retrieval for B4–B5 pose and rhythm questions
- **How:** Index only: the reviewed studies it routes to carry their own entries (L04-0113…L04-0116). It warns that the Naoya "24 fps" title is not a frame-rate rule, which 324 respects (60 fps grid, τ).
- **Check:** —

### L04-0128 · —
- **Path:** `90 Research Archive\Campaigns\Roblox Development Encyclopedia 2026-10-17\Reference Video Library\Fighting-game Animation.md`
- **Gist:** Two GDC leads on fighting-game animation (Animation Bootcamp tricks, Skullgirls live 2D demo), downloaded, not reviewed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Unviewed leads only.
- **Check:** —

### L04-0129 · —
- **Path:** `90 Research Archive\Campaigns\Roblox Development Encyclopedia 2026-10-17\Reference Video Library\Gameplay Animation.md`
- **Gist:** Overwatch animation talk and process leads (Mei, first-person animation), downloaded, not reviewed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Unviewed gameplay-animation leads; nothing transfers to a cinematic without review.
- **Check:** —

### L04-0130 · global
- **Path:** `90 Research Archive\Campaigns\Roblox Development Encyclopedia 2026-10-17\Reference Video Library\R6 Animation.md`
- **Gist:** Route to about forty R6 animation leads (Moon Animator fights, weapon parenting, Motor6D, cutscene tests); only the Janxt and distovi items have sampled studies.
- **Verdict:** REFERENCE
- **Applies to:** C2 retrieval; C6 receipts
- **How:** Only the two sampled studies may be cited (distovi is L04-0134). The unreviewed weapon-parenting and Motor6D leads are candidate reading for the mace detach (C7 D20) if Phase C hits an attachment problem; until viewed they are not receipts.
- **Check:** —

### L04-0131 · FX-CLASH, FX-BOOM
- **Path:** `90 Research Archive\Campaigns\Roblox Development Encyclopedia 2026-10-17\Reference Video Library\Roblox Combat.md`
- **Gist:** Route to five sampled Roblox combat sources; the HBTV trailer was excluded from combat study because presentation graphics and flashes dominate.
- **Verdict:** REFERENCE
- **Applies to:** C6 receipts; the flash rule
- **How:** Its exclusion reason is itself a lesson the cut applies: a sequence dominated by flashes cannot be judged for body mechanics, which is why 324 keeps two latched warm flashes at ≥ 0.75 transparency only. The Tze study is L04-0120.
- **Check:** QA-VFX-02

### L04-0132 · —
- **Path:** `90 Research Archive\Campaigns\Roblox Development Encyclopedia 2026-10-17\Reference Video Library\Traversal and Combat.md`
- **Gist:** Two Insomniac Spider-Man GDC leads on cinematic production and character research, one downloaded, neither reviewed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Unviewed leads only.
- **Check:** —

## 90 Research Archive\Campaigns\Roblox Development Encyclopedia 2026-10-17\Sampled Showcase Studies

### L04-0133 · FX-SLOW, FX-DIVE
- **Path:** `90 Research Archive\Campaigns\Roblox Development Encyclopedia 2026-10-17\Sampled Showcase Studies\Slythe - musical trails and color hierarchy.md`
- **Gist:** Sampled sonic-effect showcase: a layer hierarchy (actor, path, notes, bursts); a Beam connects attachments while a Trail records history; test from side, above and behind.
- **Verdict:** REFERENCE
- **Applies to:** FX-SLOW wakes and FX-DIVE streak carriers; C4 §4.6–4.7
- **How:** The carrier rule supports C4's choices: motion-history wakes behind the two bodies are Trails (history), any streak between two known points is a Beam (attachments); each is reviewed from the S04 orbit positions, not only one lens.
- **Check:** QA-VIS-02

### L04-0134 · B4, B5
- **Path:** `90 Research Archive\Campaigns\Roblox Development Encyclopedia 2026-10-17\Sampled Showcase Studies\distovi - R6 attack pose planning.md`
- **Gist:** Sampled R6 attack tutorial: idle, anticipation, strike, follow-through as distinct poses; colour-coded test-rig faces expose rotations; helper controls add no R6 joints.
- **Verdict:** REFERENCE
- **Applies to:** C8 harness mannequins (brief §9.9 step 1); C2 §1 sign table
- **How:** Proposal for C8: give the camera-pass mannequins and `ActorsShim324` stand-ins coloured front/back/side faces so a flipped pose sign (C2's torso-space sign table) shows immediately in the first harness run. Pose-phase separation is already in C2.
- **Check:** QA-ANI-01

## 03 VFX\Development Encyclopedia\Spatial Non-mesh VFX

### L04-0135 · S04, FX-SLOW, FX-LAUNCH, FX-SUN
- **Path:** `03 VFX\Development Encyclopedia\Spatial Non-mesh VFX\01 Camera orbit exposes billboard assumptions.md`
- **Gist:** Camera orbits expose camera-facing cards: define the camera domain; separate direction cues from decoration; classify rings; never rotate effects toward viewers as fixes.
- **Verdict:** APPLIED
- **Applies to:** S04 orbit (about 40° on real t) around FX-SLOW wakes, hanging sand and the far FX-SUN; FX-BOOM BOOM_FRONT (camera-facing shock front); FX-CLASH ring; C4 §1.4, §4.7, §4.9; QA-CAM-11, QA-VIS-02
- **How:** S04 is the cut's one orbit, so its camera domain (azimuth range, pitch about 29°) is written into C4 for every emitter visible in it: directional wakes use velocity-parallel orientation so their direction survives the arc; dust motes may stay camera-facing (decoration). BOOM_FRONT is declared a shock front whose silhouette is a circle from any lens (camera-facing is correct). The CLASH ring must be declared too (see L04-0093). C8 reviews S04 at its start, middle and end azimuths.
- **Check:** QA-CAM-11, QA-VIS-02

### L04-0136 · FX-SLOW, FX-DIVE
- **Path:** `03 VFX\Development Encyclopedia\Spatial Non-mesh VFX\11 Curved ribbons expose sampling and twist errors.md`
- **Gist:** Trail strips twist, facet on tight curves and connect falsely after teleports; document attachment edges; width implies reach; break history before repositioning.
- **Verdict:** REFERENCE
- **Applies to:** any Trail in FX-SLOW or the fall streaks; C4 §4.7; BeastStage324 double placement at O324
- **How:** Duplicates the history-break point of L04-0048 and adds: wake ribbons on the punching arms stay narrow so they never read as extra reach at K, and attachment edge order is documented on the rigid arm block so the strip cannot flip during the haymaker's rotation.
- **Check:** QA-VFX-05

## 90 Research Archive\Campaigns\Roblox Development Encyclopedia 2026-10-17

### L04-0137 · global, C7
- **Path:** `90 Research Archive\Campaigns\Roblox Development Encyclopedia 2026-10-17\Using the API and code archive.md`
- **Gist:** Use the pinned API archive for concrete questions; check security and deprecation; examples are not recipes; keep evidence levels separate in reports.
- **Verdict:** CONSTRAINT
- **Applies to:** C7 (every property the 324 modules call), C8 §10 report; chapter plan §0.2 (offline sources only); QA-CON-05
- **How:** Code facts for 324 come from the offline place and the staged 323 sources, checked against the pinned archive pages for `ParticleEmitter.TimeScale`, `Lighting:GetSunDirection`, `Camera` and `RunService` rather than memory. Each claim in the final report is labelled static, Edit-harness or Play-verified, and unrun checks are listed.
- **Check:** QA-CON-05


## Verdict counts

137 entries (L04-0001…L04-0137), one per path of `ledger_batches/batch_04.txt`, in batch order; paths checked against the batch file at entries 50, 100 and 137 (all match).

| Verdict | Count |
|---|---|
| APPLIED | 65 |
| CONSTRAINT | 11 |
| REFERENCE | 41 |
| SUPERSEDED | 0 |
| NOT-APPLICABLE | 20 |
| **Total** | **137** |

NOT-APPLICABLE by reason: NA-UI 7, NA-RECORD 5, NA-BLENDER 3, NA-OTHER-HERO 2, NA-GAMEPLAY 1, NA-API 1, NA-DUPLICATE 1.

Most-cited targets: S04 orbit and splash (L04-0006, -0025, -0037, -0052, -0085, -0102, -0135); K-05/K-06 two-body contact (L04-0033, -0041, -0056, -0108, -0113, -0114); FX-CLASH/FX-BOOM construction (L04-0016, -0045, -0053, -0060, -0092, -0093, -0120); the mace plant and release (L04-0003, -0029, -0040, -0090, -0106); clocks, holds and lifecycle (L04-0017, -0103, -0107, -0110, -0111, -0121, -0122, -0124).

## Open questions for the lead

1. **FX-CLASH is edge-on in S05** (L04-0093, L04-0135). CLASH_A lays the ring, crescents and sparks in the plane with normal (0, 0, 1); the S05 lens on +x looking −x sees that plane exactly edge-on, so the ring reads as a vertical line between the fists. *Default:* keep crescents and sparks in-plane (the sharp sheet), make `ringBright` camera-facing (as BOOM_FRONT already is), and check the S05 still at 9.0667 in QA-VIS.
2. **Sand collars for torn rocks** (L04-0095). C4 has no socket dust where slabs and debris leave the sand at 6.20. *Default:* one low `dustPuff` per heave socket on the launch frame, counted inside FX-LAUNCH's existing particle allowance (no budget increase).
3. **Per-layer timing chart for FX-BOOM and FX-CRASH** (L04-0092). *Default:* C4 publishes onset, peak, decay and end per layer in reconciliation; C8 adds a manual QA-VIS line that no two primary layers peak on the same frame.
4. **Diagnostic faces on harness stand-ins** (L04-0134). *Default:* `ActorsShim324` mannequins for the camera-only pass get distinct part colours on front, back and sides (part `Color` only, no textures, no uploads), removed with the harness.
5. **"Ends because / must match next" per shot** (L04-0002). *Default:* add both lines to each S01–S09 row of the 05 build sheet as review comments; no data change.
6. **Foe head response at K-06** (L04-0079, L04-0116). *Default:* C3 declares a neck snap row at K-06 (≤ 45°, ≤ 3 τ-frames, starting one τ-frame after the chest response) so QA-ANI-02 treats it as declared, not as a pop.
7. **Emitter orientation inside the S04 orbit** (L04-0135). *Default:* C4 marks every emitter visible in S04 as directional (VelocityParallel, for wakes and streaks) or decorative (camera-facing, for motes and haze) and C8 reviews S04 at its start, middle and end azimuths.
