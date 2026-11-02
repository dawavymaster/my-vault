---
title: "Darth Vader Ultimate 324 — Ledger 07a (Knowledge A–N)"
tags: [darth-vader, ultimate, cutscene, phase-b, ledger, update-324]
date: 2026-10-24
status: phase-b-ledger
implementation: false
---

# Ledger 07a — Knowledge A–N (agents, comparisons, development disciplines Analytics → NPC AI)

Batch: [`ledger_batches/batch_07a.txt`](../ledger_batches/batch_07a.txt), 186 notes: `14 Studio Production/Agents` (24), `14 Studio Production/Knowledge/Comparisons` (6) and `14 Studio Production/Knowledge/Development` from Analytics and live operations to the first four NPC AI notes (156). Plan: [02 Note ledger plan](../02%20Note%20ledger%20plan.md). Prior ledger: [Battle Beast 324 ledger 07a](../../Battle%20Beast%20Ultimate%20324/ledgers/ledger_07a.md); accurate gists were reused, every verdict, "Applies to", "How" and "Check" is new for THE HALLWAY.

Method: offline only (no Studio, no web). Every note given APPLIED, CONSTRAINT or REFERENCE was opened and read in this pass, as were all notes touching darkness, light, projectiles, smoke, rings, sound, contact or clearance (plan §3.3). NOT-APPLICABLE entries for analytics, data, economy and Blender texture authoring rest on the note title and the reused gist, checked against the opened neighbours. No media was opened for this batch: no entry claims viewing. This batch holds no lighting, camera or VFX-production knowledge folders (those are in 07b); its value for this cut is in audio (breath, hum, the hush), combat feel (holds, deflections, the catch, the stroke), the comparisons (rings, smoke, scale, energy anchors), lifecycle engineering and the specialist profiles.

Ids are those of the [master brief](../00%20Master%20brief.md) and chapters C1–C8: shots S00–S12 (S10a/S10b), beats B0–B7, contacts K-01…K-12, deflections D1–D5, troopers T1–T5, effects FX-* and the aura layers of brief §3.5, C5's cue and request names (R-D1…R-D8), C4's checklist ids (VFX-nn, LIGHT-nn), QA ids of brief §10 and C8.

**Verdict counts (186 entries):** APPLIED 43 · CONSTRAINT 9 · REFERENCE 20 · SUPERSEDED 0 · NOT-APPLICABLE 114 (NA-GAMEPLAY 90, NA-RECORD 14, NA-BLENDER 9, NA-UI 1). Folder breakdown and the count check are at the end, before the open questions.

## 14 Studio Production\Agents

### L07a-0001 · —
- **Path:** `14 Studio Production\Agents\Activation and runtime.md`
- **Gist:** How the prepared specialist profiles are invoked in Codex or Claude Code; runtime discovery of them was never confirmed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — tooling activation record; the 324 writers are already dispatched, nothing reaches a shot, cue or module.
- **Check:** —

### L07a-0002 · —
- **Path:** `14 Studio Production\Agents\Analytics and Live Operations Specialist.md`
- **Gist:** Role profile tying telemetry, cohorts and experiments to explicit decisions without false causal claims.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — live-ops measurement role; THE HALLWAY emits no telemetry or analytics event.
- **Check:** —

### L07a-0003 · global, AU-BREATH, AU-HUM, K-05
- **Path:** `14 Studio Production\Agents\Audio Design Specialist.md`
- **Gist:** Audio role: each cue gets an event, priority and cancellation owner; whoosh, confirmed contact and tail stay separate; user volume is the baseline under any duck.
- **Verdict:** APPLIED
- **Applies to:** C5 laws 2, 5, 8; `CinemaCues264.Q.Vader324`; `VaderDirector324` (R-D6); K-05; D1–D5; QA-AUD-04; QA-ACC-08; QA-LIF-03
- **How:** C5 already follows the method: one owner (`CinemaAudio264`, R-D6), and every deflection is `elecWhoosh` 4 frames before Dn, `zap`+`arc` on the frame, the bolt leaving +0.05. The profile adds the review conditions: the C5 §11.2 pass on headphones and a small speaker at ordinary volume plus muted (QA-ACC-08); interrupts at 4.31, 13.2, 14.07 and 19.31 must leave the hum and breath beds silent at once (QA-LIF-03).
- **Check:** QA-AUD-04; QA-ACC-08; QA-LIF-03

### L07a-0004 · —
- **Path:** `14 Studio Production\Agents\Data and Services Specialist.md`
- **Gist:** Role profile for durable profiles, idempotent purchases, session leases and failed-load safety.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — persistence and purchase integrity; the cut writes no DataStore and grants nothing.
- **Check:** —

### L07a-0005 · —
- **Path:** `14 Studio Production\Agents\Economy and Progression Specialist.md`
- **Gist:** Role profile for currency ledgers, random-reward policy, entitlement versus reveal and truthful pricing.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — economy and shop rules; nothing in an ultimate cutscene touches currency or packs.
- **Check:** —

### L07a-0006 · global
- **Path:** `14 Studio Production\Agents\Evaluation and learning.md`
- **Gist:** Review rubric: quote evidence per criterion, use a second reviewer for material changes, repeat the failed case after a fix, never mark an unrun check passed.
- **Verdict:** CONSTRAINT
- **Applies to:** C8 §10–§11 (evidence pack, FIXED • IMPROVED • TESTED • FOUND • NEXT); `06 Build log`; QA-VIS-04
- **How:** The owner report lists every QA id as passed, failed or not run with its environment (static / Edit harness / owner Play). Checks that cannot run in Edit (QA-ACC-04 ReducedMotion, QA-DMG-01, QA-VFX-06 zebra on Play frames) are reported "not run in Edit", never folded into a pass. A failed probe stays open until the same case (same t, scale and flags) passes again and is logged.
- **Check:** QA-VIS-04

### L07a-0007 · —
- **Path:** `14 Studio Production\Agents\Game Design Specialist.md`
- **Gist:** Role profile for player contracts, prototype questions, queue fragmentation and session scenarios.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — mode and retention design; the cut changes no loop, mode or queue.
- **Check:** —

### L07a-0008 · global
- **Path:** `14 Studio Production\Agents\Independent reviewer.md`
- **Gist:** The reviewer inspects the actual candidate under matched conditions; motion is judged at normal speed; a citation or automated pass is never visual approval.
- **Verdict:** CONSTRAINT
- **Applies to:** C8 §8 (QA-VIS); C6 §9 review criteria; QA-VIS-01…04; QA-CAM-10; QA-CAM-11
- **How:** QA-VIS is done by someone other than the builder from the shot cameras: the effects-off pass at normal speed first, then stills at the ignition (4.30–4.50), the clash frame (843), each deflection and the stroke (1158, first frame after the hold, +6). A green QA-CAM-10/-11 probe does not sign off the clash or ignition frame; findings are sorted blocker / limitation / polish.
- **Check:** QA-VIS-01; QA-VIS-02; QA-VIS-04

### L07a-0009 · —
- **Path:** `14 Studio Production\Agents\INDEX.md`
- **Gist:** Roster table of the specialists plus coordinator and reviewer, with the dispatch contract.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation index; its substance is in the profiles entered separately (L07a-0003, -0015, -0023, -0024).
- **Check:** —

### L07a-0010 · global
- **Path:** `14 Studio Production\Agents\Lead coordinator.md`
- **Gist:** The coordinator picks one lead and few supporters, gives each exact owned files, forbids concurrent edits to one file, and owns integration and the final report.
- **Verdict:** REFERENCE
- **Applies to:** 04 Reconciliation; 05 Build sheet; Phase C (≤ 2 Studio agents); the five shared scripts
- **How:** Its "weak impact" routing (combat lead with animation, VFX, audio) is how K-05 is split across C2/C3 (bodies), C4 (FX-STROKE) and C5 (stroke stack). In Phase C one agent owns each shared script (`UltimateConfig101`, `UltimateClient101`, `Cutscenes324`, `CinemaCues264`, `AssetStreaming310`), and since Battle Beast 324 edits the same five, ours are exact-string insertions re-read after the write.
- **Check:** QA-CON-05; QA-CON-03

### L07a-0011 · C7, S03
- **Path:** `14 Studio Production\Agents\Modeling and Materials Specialist.md`
- **Gist:** Modeling role: separate silhouette tessellation, normals and triangulation; check texel use and padding at game distance; treat collision as a contract; verify imports with a witness.
- **Verdict:** REFERENCE
- **Applies to:** C7 §7 (asset copy); `Vader324Assets` (`DV264_Hilt` or `Vader_SaberHilt`, dressing); S03; S11
- **How:** No new mesh is made. The hilt is the one prop seen close (S03 lens about 4 studs from the blade; S11 two-handed grip): if G1 finds it faceted or blurred, choose between `DV264_Hilt` and `BlenderAssetLibrary086.Vader_SaberHilt` by silhouette first, then shading; no re-model, no upload.
- **Check:** QA-VIS-03

### L07a-0012 · B2, global
- **Path:** `14 Studio Production\Agents\Multiplayer Networking Specialist.md`
- **Gist:** Networking role: predicted contact stays separate from accepted damage; actor generations reject stale work; late observers get the active state without replayed startup events.
- **Verdict:** REFERENCE
- **Applies to:** `VaderDirector324`; ignition 4.30; K-05; QA-NET-02; QA-DMG-01
- **How:** The server owns the one damage event at 19.30 and the double's K-05 is presentation. The late-observer rule is QA-NET-02's 4.31 start: the blade is already lit at full length with its hum bed at level, and neither the ignition flare nor the ignition stack replays; a start at 19.4 shows the stroke's residue, not a second flash.
- **Check:** QA-NET-02; QA-DMG-01

### L07a-0013 · —
- **Path:** `14 Studio Production\Agents\NPC AI Specialist.md`
- **Gist:** Bot role: honest perception, shared combat policy, stale path rejection and identity kept across bot replacement.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — bot behaviour; T1–T5 are keyed extras with no perception or AI, and a bot target is only cloned into a double.
- **Check:** —

### L07a-0014 · global
- **Path:** `14 Studio Production\Agents\Operating charter.md`
- **Gist:** Shared specialist rules: inspect current code, keep facts, sources and proposals apart, and never claim continuous viewing from samples or a runtime pass from static review.
- **Verdict:** CONSTRAINT
- **Applies to:** C6 receipts (*Rogue One* = memory/description); C2 §0 and C7 §0.1 (the save predates 2026-10-22 22:00); C8; all ledgers; Phase C
- **How:** Binds this ledger (no viewing claimed) and C6's modes: M1 is memory/description only, M2/M4 sampled frames. "Archives are not live behaviour" means G1 re-reads Vader's costume, cape and saber (another agent is rebuilding his kit now) and the v120 hall offsets before any lens or blade value is trusted. Only G stuns: the cut changes no gameplay rule.
- **Check:** QA-VIS-04; QA-CON-05

### L07a-0015 · S00, global
- **Path:** `14 Studio Production\Agents\Performance Engineering Specialist.md`
- **Gist:** Performance role: separate cold loading, frame spikes and sustained cost; judge tail frames, not averages; check pool bounds and settled memory over repeated runs.
- **Verdict:** APPLIED
- **Applies to:** brief §9.8; `VaderStage324` (≈ 358-part hall, C7 F4); `VaderFX324` bolt pool (six rigs); QA-PERF-01; QA-LIF-04; QA-ACC-06
- **How:** The "first ultimate freezes a phone" case is our `new()`: the hall build is reported separately from the 80 ms budget, with C7's park-and-reuse option if it spikes. QA-PERF-01 lists the worst eight frames with t (expect 6.70–8.10 bolts, 11.80 push, 19.30 stroke). The six-rig bolt pool must never evict a live bolt; QA-LIF-04's ten-run soak proves counts settle.
- **Check:** QA-PERF-01; QA-LIF-04

### L07a-0016 · B4, B5, B6, K-01
- **Path:** `14 Studio Production\Agents\Physics and Movement Specialist.md`
- **Gist:** Physics role: record units, frames, gravity, initial velocity and every writer of a root before touching constants; one offline equation is not a solver test.
- **Verdict:** APPLIED
- **Applies to:** C3 ballistic segments (leap, throw, T4/T5 flights); C2 §4.6 cape; `CapePhysics089`; QA-ANI-14; QA-ANI-12
- **How:** The doubles are anchored and the composer is the only root writer; arcs are closed-form in τ with gCine 60 (QA-ANI-14: g ± 1 %). The one possible second writer is Vader's cape hinge (`CapeSpring089`): `CapePhysics089` or C2's fallback, never both. G1 records which one drives the double and the harness asserts the other is off.
- **Check:** QA-ANI-14; QA-ANI-12

### L07a-0017 · —
- **Path:** `14 Studio Production\Agents\Player Onboarding Specialist.md`
- **Gist:** Onboarding role: teach demonstrable actions, skip and resume, no restored test spawning, G-only control.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — tutorial design; the cut teaches nothing and takes no player input.
- **Check:** —

### L07a-0018 · global
- **Path:** `14 Studio Production\Agents\Production and Release Specialist.md`
- **Gist:** Release role: one manifest tying source, assets, runtime references and config; layered rollback; saved, uploaded and published are separate statuses; the assistant never saves or publishes.
- **Verdict:** CONSTRAINT
- **Applies to:** C7 §8.8, §11 (`Pending324/vader324/manifest.json`); backups `_pre324y`; kill switch `Vader324`; QA-LIF-07; QA-CON-04; QA-CON-05
- **How:** Two rollback layers: config (`Vader324 = false` → v264 plays exactly as today, QA-LIF-07) and code (each of the five shared scripts restored from `UltimateBackups/<Name>_pre324y`, fingerprints checked). The manifest carries bytes and FNV-1a per file. No upload of any kind, and the handoff ends "Press Ctrl+S, then Publish."
- **Check:** QA-LIF-07; QA-CON-04; QA-CON-05

### L07a-0019 · global
- **Path:** `14 Studio Production\Agents\Quality Assurance Specialist.md`
- **Gist:** QA role: independent oracle, risk-chosen scenarios, result records with revision and environment, execution status kept apart from evidence level.
- **Verdict:** CONSTRAINT
- **Applies to:** C8 §3 matrix and §6.1 (independent rate oracle); C8 report; QA-PERF-01; QA-DMG-01; QA-LIF-05
- **How:** C8's τ oracle is recomputed independently of `C.Tau`, which is what this note asks. Each result row carries case, module FNV, environment, status and artifact; Edit timings are "Edit proxy"; QA-DMG-01 is evidenced only by the owner's Play summary line. The risk cases it names are ours: camera lease theft at 12.0 (QA-LIF-05) and reset mid-scene (Play session C).
- **Check:** QA-LIF-05; QA-DMG-01; QA-PERF-01

### L07a-0020 · S03, S06, S10b
- **Path:** `14 Studio Production\Agents\Review record.md`
- **Gist:** Record of twenty reviewed competency answers; transferable ones: smoke-dome interior occlusion, trail history reset, axis crossing, cape-versus-camera clipping, owner-token camera restore.
- **Verdict:** REFERENCE
- **Applies to:** S03; S06; S10b; FX-AURA-HAZE; `VaderFX324` bolt pool; `CameraLease324`; QA-CAM-04; QA-CAM-06; QA-LIF-05
- **How:** Cinematography answer: sweep the lens and its near plane through the *animated* cape envelope; S06 sits behind Vader's left shoulder and S03/S10b are close, so Proposal for C8: QA-CAM-04's 0.5 actor clearance uses the cape at its driven pose each frame, not the rest pose. VFX answer maps to S06's lens inside the body haze (thin interior, keep the boundary). Restore releases only our lease token.
- **Check:** QA-CAM-04; QA-LIF-05

### L07a-0021 · —
- **Path:** `14 Studio Production\Agents\Security and Abuse Specialist.md`
- **Gist:** Security role: trust maps, finite-number validation, bounded exemptions for authored cinematic movement.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — server validation; the cut adds no remote and moves only client doubles at O (QA-CON-05).
- **Check:** —

### L07a-0022 · global
- **Path:** `14 Studio Production\Agents\UI and Accessibility Specialist.md`
- **Gist:** UI role: explicit component states, safe areas, subtitle contrast, and reduced-motion equivalents that keep the information.
- **Verdict:** REFERENCE
- **Applies to:** `VaderDirector324` (letterbox 10 %, subtitles); C5 §8 (no voice, gate closed); QA-ACC-01…05; QA-CAM-05
- **How:** The cut's only UI is the letterbox (and a plain-white caption only if C5's optional line is opened). Reduced motion keeps the information: shake, FOV punch and the 0.15° drift go to zero, but the push-ins, breath dolly and S08 orbit stay because they are paths (QA-ACC-03/04). ReducedFlashes swaps the 19.30 warm frame for a vignette pulse (QA-ACC-01).
- **Check:** QA-ACC-01; QA-ACC-04; QA-ACC-05

### L07a-0023 · global, FX-AURA-HAZE, FX-CATCH, FX-BOLT
- **Path:** `14 Studio Production\Agents\VFX Production Specialist.md`
- **Gist:** VFX role: a layer ledger with one job and cancellation owner per layer, non-mesh only, real origins and phases, bright and dark comparisons, quality tiers that keep phase meaning, pooled reset.
- **Verdict:** APPLIED
- **Applies to:** C4 §6 (every row's carrier, space, clock, job), §8 (the dark scene), §5.5 tiers; `VaderFX324`; QA-VFX-01; QA-VFX-04; QA-VFX-08; QA-ACC-06
- **How:** In a dark hall the failure is vanishing, not hiding: C4 §8 requires each Force ring to change luminance ≥ 3 code values against the effects-off still. Low tier halves rates but keeps every palm ring, the catch ring and aura presence (QA-ACC-06 still passes QA-VFX-08). The six bolt rigs are pooled: each re-aims from its own bolt's analytic path, never from the previous owner's. No Trail anywhere (SaberTrailPolicy133).
- **Check:** QA-VFX-01; QA-VFX-04; QA-VFX-08; QA-ACC-06

### L07a-0024 · S02, S04, S08, S12
- **Path:** `14 Studio Production\Agents\World and Map Design Specialist.md`
- **Gist:** World role: measure avatar and camera envelopes against doors, ceilings and cover; compare collision with visible barriers; keep horizons complete with no void.
- **Verdict:** APPLIED
- **Applies to:** brief §4.2 camera-safe volume; `VaderStage324`; C1 §1.8; C3 §7; QA-CAM-04; QA-ANI-13; QA-VIS-03
- **How:** Envelopes: lenses inside x ±7.4, y 0.4–13.4 with 0.6 clearance to ribs (every 4 z), crossbeams (y 13.25) and the bulkhead (z 17.2); a 2.0-scale opponent at KC (root y 3.2) and T3 pinned at y 14 stay below the ceiling. The no-void rule: S02/S04 look −z at the dark end (z −36) and S12 down the hall, so G1 confirms a closed end wall that a strobe or the blade can light without showing an opening.
- **Check:** QA-CAM-04; QA-ANI-13; QA-VIS-03

## 14 Studio Production\Knowledge\Comparisons

### L07a-0025 · —
- **Path:** `14 Studio Production\Knowledge\Comparisons\INDEX.md`
- **Gist:** Index of comparisons that pair existing reference studies around one production question.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation only; the five comparisons in this batch are entered individually.
- **Check:** —

### L07a-0026 · —
- **Path:** `14 Studio Production\Knowledge\Comparisons\Input labels state meaning and mobile space.md`
- **Gist:** Compares ability-key, settings and mobile-layout references: state tables before rearranging HUD art.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — HUD and input labelling; the HUD is hidden for the whole cut.
- **Check:** —

### L07a-0027 · FX-BOLT, FX-DEFLECT, FX-HOLD, FX-IGNITE, FX-STROKE
- **Path:** `14 Studio Production\Knowledge\Comparisons\Lightning anchors versus electrical fields.md`
- **Gist:** Directed energy needs clear, unequally weighted endpoints; small pointed accents only at ignition or contact; cancellation must release every connection; an attached look is not a hit.
- **Verdict:** APPLIED
- **Applies to:** FX-BOLT (head bright, tail tapered, VFX-18); FX-HOLD `HOLD_RINGS` (palm → torso); `igniteFlare`, `deflectFlare`, `strokeFlare` (VFX-41); QA-VFX-10; QA-LIF-03
- **How:** Bolts and the hold line are source-to-destination energy: the bolt's head leads at 0.05 transparency while its tail fades to 0.6; the hold rings start at the palm and shrink toward the opponent's torso, never the head. Pointed flares appear only at 4.30, D1–D5 and 19.30. An interrupt at 14.07 or 13.2 must release every hold ring and bolt rig at once.
- **Check:** QA-VFX-10; QA-LIF-03; QA-VFX-05

### L07a-0028 · S08, S09, FX-CATCH, FX-PUSH, FX-PIN
- **Path:** `14 Studio Production\Knowledge\Comparisons\Portal openings versus decorative rings.md`
- **Gist:** A dark ring reads as an opening or object only through depth, overlap and value; test without hue; edge-on and oblique views break camera-dependent illusions.
- **Verdict:** APPLIED
- **Applies to:** FX-CATCH (`CATCH_PALM`, `CATCH_RING` 9 studs at 14.1167); FX-PUSH `PUSH_WAVE`; FX-PIN `ceilRipple`; S08; S09; QA-CAM-10; QA-VIS-02
- **How:** Our Force rings are dark and hollow, so they risk reading as holes or nothing. `CATCH_RING` bursts at 14.1167, after the cut to S09 (14.10), aimed palm → torso (≈ +z) and seen from S09's −x lateral lens: edge-on if it keeps that fixed plane. Proposal for C4: give `CATCH_RING` camera-facing orientation, or tilt it ≥ 30° toward the S09 lens. Add a greyscale still at 14.12 (C8 §8 already lists greyscale as an aid).
- **Check:** QA-VIS-02; QA-CAM-10

### L07a-0029 · S02, S04, S10a, S10b
- **Path:** `14 Studio Production\Knowledge\Comparisons\Scale changes with a readable character anchor.md`
- **Gist:** Size means something only against an anchor (opponent, landmark, silhouette, reaction); keep or re-establish it across framing changes, with intermediate scale steps.
- **Verdict:** APPLIED
- **Applies to:** S02 (long lens ~22 studs to V0); S04 ("he grows in frame step by step"); S10a (12 → 5 studs); S10b; C1 §3; QA-CAM-05
- **How:** His menace is a scale progression with the ribs (every 4 studs) as the ruler: a small red stroke far down the hall in S02/S04, a figure filling more of the frame each step, then a looming frontal in S10b. The opponent or a trooper silhouette stays in frame as the anchor in S04 (T4/T5 foreground) and S10a (the opponent's shoulder), so his growth reads as approach, not a zoom.
- **Check:** QA-CAM-05; QA-VIS-01

### L07a-0030 · S06, S10a, S11, FX-AURA-HAZE, FX-STROKE
- **Path:** `14 Studio Production\Knowledge\Comparisons\Smoke mass versus smoke breakup.md`
- **Gist:** A cloud needs a coherent mass at onset to show pressure, then breakup at its edges with fragments inheriting motion; overlapping layers must not become an opaque slab.
- **Verdict:** APPLIED
- **Applies to:** `HALL_HAZE`; FX-AURA-HAZE (`AURA_FEET`, `AURA_BODY`, `AURA_SHADOW`); `STROKE_SMOKE`; `PIN_CEIL` dust; `PUSH_FLOOR_1…4`; S06; S10a; S11; QA-VIS-01; QA-VFX-08
- **How:** Impact residue (stroke smoke, ceiling dust, push fronts) forms as one mass, then thins and drifts outward and never re-expands (C4 §1.5, CLEANUP-01 ≤ 1.6 τ-s). Where hall haze and the aura overlap in S10a (he walks out of strobing haze toward the lens), his silhouette must still read; Proposal for C8: one QA-VIS still at 16.8 with effects on; if the silhouette drowns, thin `HALL_HAZE` first, never `AURA_SHADOW`.
- **Check:** QA-VIS-01; QA-VFX-08

## 07 Game Design and Combat\Development Studies\Analytics and live operations

### L07a-0031 · —
- **Path:** `07 Game Design and Combat\Development Studies\Analytics and live operations\Acquisition quality beyond raw joins.md`
- **Gist:** Judge acquisition by first playable experience and return behaviour, not raw joins; keep marketing honest to real content.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — acquisition analytics; no promotional or telemetry work in this cut.
- **Check:** —

### L07a-0032 · —
- **Path:** `07 Game Design and Combat\Development Studies\Analytics and live operations\Alert ownership and actionable thresholds.md`
- **Gist:** Every alert needs an owner, a first action, baseline-derived thresholds and a recovery condition.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — live-ops alerting; the cut adds no monitored signal.
- **Check:** —

### L07a-0033 · —
- **Path:** `07 Game Design and Combat\Development Studies\Analytics and live operations\Balance telemetry without false causality.md`
- **Gist:** Win rates mix skill, map and matchup; pair telemetry with observation before changing a hero's numbers.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — balance analysis; Vader's ultimate damage values are kept from the current entry (brief §9.1).
- **Check:** —

### L07a-0034 · —
- **Path:** `07 Game Design and Combat\Development Studies\Analytics and live operations\Cardinality and field budgets.md`
- **Gist:** Keep analytics fields to small stable vocabularies; unique identifiers belong in a separate diagnostic path.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — event schema design; the cut emits no analytics.
- **Check:** —

### L07a-0035 · —
- **Path:** `07 Game Design and Combat\Development Studies\Analytics and live operations\Cohort interpretation and retention windows.md`
- **Gist:** Retention compares first-play cohorts over mature windows; before/after changes are not causal proof.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — retention analysis; outside a cutscene build.
- **Check:** —

### L07a-0036 · —
- **Path:** `07 Game Design and Combat\Development Studies\Analytics and live operations\Confirmed outcomes and event integrity.md`
- **Gist:** Record outcomes from the system that knows them; attempts, accepted results and deliveries are distinct events.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — telemetry integrity; the one accepted outcome (damage at 19.30) is already server-owned by the brief.
- **Check:** —

### L07a-0037 · —
- **Path:** `07 Game Design and Combat\Development Studies\Analytics and live operations\Dashboards organized around decisions.md`
- **Gist:** Dashboards group measures around one decision, with owners, definitions and an action per panel.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — dashboard design; the cut produces no metric.
- **Check:** —

### L07a-0038 · —
- **Path:** `07 Game Design and Combat\Development Studies\Analytics and live operations\Data minimization in gameplay analytics.md`
- **Gist:** Collect only fields that serve a decision; avoid free text and identifiers; keep diagnostics separate.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — analytics data contract; the cut collects nothing.
- **Check:** —

### L07a-0039 · —
- **Path:** `07 Game Design and Combat\Development Studies\Analytics and live operations\Decision first instrumentation.md`
- **Gist:** Start from the decision, then define the minimal event with owner, unit and deduplication rule.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — instrumentation planning; the cut has no instrumentation.
- **Check:** —

### L07a-0040 · —
- **Path:** `07 Game Design and Combat\Development Studies\Analytics and live operations\Event dictionaries and semantic versioning.md`
- **Gist:** Event names are an interface with fixed meaning, units and fields; annotate breaks when meaning changes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — analytics schema; unrelated to the brief §8.3 event table, which is presentation timing.
- **Check:** —

### L07a-0041 · —
- **Path:** `07 Game Design and Combat\Development Studies\Analytics and live operations\Experiment hypotheses and guardrails.md`
- **Gist:** Experiments need a falsifiable hypothesis, guardrails and a pre-chosen observation window.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — product experimentation; the cut is not A/B tested.
- **Check:** —

### L07a-0042 · —
- **Path:** `07 Game Design and Combat\Development Studies\Analytics and live operations\INDEX.md`
- **Gist:** Index of the eighteen analytics and live-operations studies.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation index for a gameplay-only discipline.
- **Check:** —

### L07a-0043 · —
- **Path:** `07 Game Design and Combat\Development Studies\Analytics and live operations\Live content calendars and player trust.md`
- **Gist:** Timed content needs a server clock, eligibility, fallbacks and honest urgency.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — event scheduling; the cut is not timed content.
- **Check:** —

### L07a-0044 · —
- **Path:** `07 Game Design and Combat\Development Studies\Analytics and live operations\Metric guardrails and tradeoffs.md`
- **Gist:** Pair every primary metric with companion guardrails that expose a worsening experience.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — rollout metrics; the cut's acceptance is the QA list, not a metric.
- **Check:** —

### L07a-0045 · —
- **Path:** `07 Game Design and Combat\Development Studies\Analytics and live operations\Metric validation in published environments.md`
- **Gist:** Validate analytics with a known sequence in a published game, since server events do not report from Studio.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — telemetry validation; no analytics call exists in the 324 modules.
- **Check:** —

### L07a-0046 · —
- **Path:** `07 Game Design and Combat\Development Studies\Analytics and live operations\Onboarding funnels with observable steps.md`
- **Gist:** Funnel steps must be meaningful actions; skipped steps can imply earlier completion in reports.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — onboarding analytics; outside a cutscene.
- **Check:** —

### L07a-0047 · —
- **Path:** `07 Game Design and Combat\Development Studies\Analytics and live operations\Recurring sessions and funnel identity.md`
- **Gist:** Define one attempt for repeated funnels with a lifecycle-bound session identifier.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — funnel identity; nothing in the cut is measured.
- **Check:** —

### L07a-0048 · —
- **Path:** `07 Game Design and Combat\Development Studies\Analytics and live operations\Release annotations and observation windows.md`
- **Gist:** Annotate releases with revision, config and asset timing; choose observation windows that fit the question.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — post-release analytics; the 06 build log records 324's own changes.
- **Check:** —

## 12 Audio and Voice\Development Studies\Audio

### L07a-0049 · global, AU-BREATH, AU-HUM
- **Path:** `12 Audio and Voice\Development Studies\Audio\Audio permissions and fallback assets.md`
- **Gist:** Keep an audio manifest (event, id, owner, permission, fallback); an unavailable sound falls back to silence without blocking the action or retrying forever.
- **Verdict:** CONSTRAINT
- **Applies to:** C5 §9 (39 sources, four built-in keys, named gaps); `CinemaCues264.Q.Vader324`; R-D2–R-D5 preload; QA-AUD-01; QA-CON-05
- **How:** Every id is a `Sound135` `B` key, an existing `HeroVO_DarthVader_*` attribute or one of the four `rbxasset://sounds/*` built-ins (`action_falling.ogg` breath air, `clickfast.wav` regulator click, `electronicpingshort.wav` blade buzz); `B.saber` and `B.vaderBreath` stay `nil` and unreferenced. C5's §9.1 table is the manifest. A failed preload never delays the 19.30 damage or extends the black past 1.00 s.
- **Check:** QA-AUD-01; QA-CON-05

### L07a-0050 · AU-BREATH, global
- **Path:** `12 Audio and Voice\Development Studies\Audio\Audio review evidence and listening notes.md`
- **Gist:** A listening finding names event, listener position, competing sounds, device and the missed information, with revision; compare mixes blind with scene and volume held fixed.
- **Verdict:** APPLIED
- **Applies to:** C5 §2.6 (breath fallback), §11.2 (listening pass); `06 Build log`; QA-AUD-04
- **How:** The pass's key blind question is C5's own gate: played without picture, does cycle 1 (2.80–5.60) read as a respirator or as wind? Listeners answer before being told; a "wind" verdict on both devices flips `VADER324_BREATH_PULSE = true`. Each row logs event, shot, device, volume and what was missed; untested suggestions stay separate from findings.
- **Check:** QA-AUD-04; QA-VIS-04

### L07a-0051 · S00, S02, global
- **Path:** `12 Audio and Voice\Development Studies\Audio\Cold audio starts and loading priorities.md`
- **Gist:** First use reveals load delays; preload the selected slice, label cold and warm tests, and never let audio readiness delay authority or lock input.
- **Verdict:** APPLIED
- **Applies to:** sting 0.05; ignition 4.30 (the loudest clean event, C5 §3.2); R-D2–R-D5; `VaderDirector324` preload; QA-AUD-04; QA-NET-02
- **How:** Because `CinemaAudio264` skips any cue more than 0.25 s late, a cold `zap`/`unsheath` load could silently drop the ignition stack, the reveal's sound. So every `Cues.Vader324` id, the built-in breath and click files included, preloads at module load, not the roster's audio. C8 runs one cold (fresh session) and one warm run, labelled, and checks the 4.30 stack lands within one frame.
- **Check:** QA-AUD-04; QA-LIF-04

### L07a-0052 · B7, AU-BREATH
- **Path:** `12 Audio and Voice\Development Studies\Audio\Ducking with explicit ownership.md`
- **Gist:** Ducks are owned, named requests combined deterministically on top of player volume; several scripts restoring remembered values corrupt the mix.
- **Verdict:** APPLIED
- **Applies to:** C5 §10.2 (no duck with the voice gate closed); the hush (beds 0 in [19.18, 19.30)); R-D7 slow-motion EQ; R-D8 helmet group; `CinemaAudio264`; QA-AUD-03; QA-ACC-08
- **How:** Every gain change is a function of real t inside `CinemaAudio264` (the hush window, the bed envelopes, the 0.7 voice dip if the gate opens), so nothing restores a captured value. R-D7's EQ exists only in [12.85, 13.90] and is computed from `C.Rate(t)`; R-D8's group lives in the audio folder. An interrupt at 13.2 leaves neither behind; player volume is never written.
- **Check:** QA-AUD-03; QA-ACC-08; QA-LIF-03

### L07a-0053 · S01, S02, S10a
- **Path:** `12 Audio and Voice\Development Studies\Audio\Environmental transitions without mix jumps.md`
- **Gist:** Ambience changes should be layered transitions sized to the space, with processing scoped to the right group and nothing left stacked afterwards.
- **Verdict:** APPLIED
- **Applies to:** C5 §1.5, §3.3, §4.1 (bed architecture); the panel buzz bed (`arcing`, .12 → 0 over panelsDie1…5); R-D8; QA-AUD-04
- **How:** Floor, far alarm and breath run straight through all twelve cuts; only the hum changes level per shot, with 0.05 s overlaps, and its one moving row is S10a (.16 → .38 over 1.4 s as he leaves the haze). The lit hall's buzz steps down per dying bank instead of cutting. R-D8's echo and EQ touch only the breath beds, never the hum or a voice line.
- **Check:** QA-AUD-04

### L07a-0054 · —
- **Path:** `12 Audio and Voice\Development Studies\Audio\INDEX.md`
- **Gist:** Index of the audio production studies.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation; the studies in this batch are entered individually, the rest sit in other batches.
- **Check:** —

### L07a-0055 · global
- **Path:** `12 Audio and Voice\Development Studies\Audio\Legacy and modular audio migration boundaries.md`
- **Gist:** Audio migration is a compatibility task with a parity sheet and reversible path, driven by a needed capability, not by API age.
- **Verdict:** CONSTRAINT
- **Applies to:** `CinemaAudio264` (unchanged); C5 §1.4 R-D7/R-D8; QA-CON-05
- **How:** `CinemaAudio264` and its legacy Sound/SoundGroup path are not on brief §9.1's modify list; 324 adds a data table only. R-D7 and R-D8, if adopted, use legacy `EqualizerSoundEffect`/`EchoSoundEffect` objects on groups inside our audio folder, not modular audio objects, so no cue is routed through two systems.
- **Check:** QA-CON-05; QA-CON-04

### L07a-0056 · AU-HUM, AU-BREATH, global
- **Path:** `12 Audio and Voice\Development Studies\Audio\Loop lifecycle and cancellation.md`
- **Gist:** Hums need explicit states and one owner; stale startup callbacks must not resume them; cleanup completes even if a fade is cut off; count objects after settling.
- **Verdict:** APPLIED
- **Applies to:** the hum bed (fades to 0 over 22.80–22.95); the 66 bed Sounds (C5 §10.3); `stop = 24.60`; `Destroy` 25.00; QA-LIF-02; QA-LIF-03; QA-LIF-04
- **How:** The saber hum is exactly this note's "persistent power hum": a bed whose level is a function of t, ended by the deactivation fade and removed with the folder. Interrupts at 0.10, 4.31, 13.2, 14.07, 19.31 and 23.0 must leave zero Sounds of ours in SoundService, and two consecutive runs give identical Sound and connection counts.
- **Check:** QA-LIF-02; QA-LIF-03; QA-LIF-04

### L07a-0057 · D1–D5, K-02, K-03, K-04, K-05
- **Path:** `12 Audio and Voice\Development Studies\Audio\Material response sound families.md`
- **Gist:** A contact sound keeps a stable attack identity plus a smaller surface layer; debris stays quieter than the confirming cue; never imply destruction that is not shown.
- **Verdict:** APPLIED
- **Applies to:** C5 law 7 (one job per key), §3.5, §4.3, §6.2; `zap`, `arc`, `sizzle`, `clang`, `discharge`; FX-IMPACT-WALL; PIN_DENT/T4_DENT/T5_DENT; QA-AUD-04
- **How:** The blade's identity (`zap`) is constant on every bolt (D1–D5, with `arc`) and on armour at K-05 (with `discharge`); the surface layer varies: `sizzle` on walls, `clang` on crate C2 at K-02. The ceiling pin (K-03) and wall hits (K-04) are steel on steel: each sound row must match a visible `WallDent` prop, so nothing breaks in sound that does not dent on screen.
- **Check:** QA-AUD-04; QA-VIS-02

### L07a-0058 · AU-BREATH, K-05, B2
- **Path:** `12 Audio and Voice\Development Studies\Audio\Mono speaker cue recognition.md`
- **Gist:** Cues relying on stereo width or sub-bass vanish on phones; give each key cue a midrange onset or rhythm and test on real speakers in noise.
- **Verdict:** APPLIED
- **Applies to:** C5 §2.3 (breath cycle), §3.2 (ignition), §6.3 (stroke ladder); `valveClick` (`clickfast.wav`); `steam`; `zap`; `cracky2`; QA-AUD-04
- **How:** The breath's air is slowed low noise (`action_falling.ogg` at 0.30–0.42) that a phone flattens; its phone-speaker identity is the regulator click at each turn and the `steam` valve attack. Proposal for C5: make `valveClick` non-deletable (C5 §2.2 marks it "deletable") and keep the phone-speaker row in the §11.2 pass as a gate for the breath and the stroke.
- **Check:** QA-AUD-04

### L07a-0059 · global
- **Path:** `12 Audio and Voice\Development Studies\Audio\Music state transitions and recovery.md`
- **Gist:** Music follows a few owned game states, with requested state kept apart from loaded state and quiet fallbacks on failure.
- **Verdict:** REFERENCE
- **Applies to:** C5 §1.1 ("no score and no voice"); `VaderDirector324`; QA-LIF-02
- **How:** There is no score: breath, hum and silence do the music's work. The cut never stops or restarts match music; if stems are added later they live in the `CinemaAudio264` folder and end at `stop = 24.60`, and a failed load gives silence, never a retry loop.
- **Check:** QA-LIF-02

### L07a-0060 · global
- **Path:** `12 Audio and Voice\Development Studies\Audio\Player volume settings and safe defaults.md`
- **Gist:** A cinematic mix never overwrites player volume; muted stays muted; critical information also needs a visual channel.
- **Verdict:** CONSTRAINT
- **Applies to:** C5 law 8, §10.4; `CinemaAudio264`; QA-ACC-05; QA-ACC-08
- **How:** No 324 module reads or writes a volume setting. With the game muted the cut runs without error (QA-ACC-08), and every decisive moment is visual: the ignition as the brightest frame (QA-CAM-11), the catch's frozen leap and dark ring, the stroke's warm sparks and collapse. The breath's rhythm is mirrored visually by C2's chest layer and C1's breath dolly.
- **Check:** QA-ACC-08; QA-ACC-05

### L07a-0061 · global, AU-BREATH
- **Path:** `12 Audio and Voice\Development Studies\Audio\Routing ownership and duplicate playback.md`
- **Gist:** Duplicates come from two owners (prediction and confirmation, legacy and modular); late observers get active loop state, never historical startup sounds.
- **Verdict:** APPLIED
- **Applies to:** C5 law 2; R-D6 (`Cinematic101Active` silences `HeroVoice200`); `CinematicActors104` doubles; QA-AUD-04; QA-NET-02
- **How:** `CinemaAudio264` is the only source; R-D6 keeps a gameplay voice line (e.g. `_Ability1`) from landing on a breath peak. The doubles and the costume saber the 310 filter hides must carry no live Sound. A 4.31 late start gets the hum bed at level but not the ignition stack. C8 counts one-shot starts per participant against C5's 148.
- **Check:** QA-AUD-04; QA-NET-02; QA-AUD-05

### L07a-0062 · AU-BREATH, AU-HUM, S10a
- **Path:** `12 Audio and Voice\Development Studies\Audio\Spatial warnings and listener perspective.md`
- **Gist:** Choose each sound's reference frame deliberately; in a cutscene decide whether audio follows the shot, without revealing hidden opponents.
- **Verdict:** APPLIED
- **Applies to:** C5 §1.3 (two-dimensional, participants only), §2.5 (breath placed in the audience), §3.3 (hum tells distance); QA-NET-01
- **How:** The frames are chosen and documented: the breath is not in the room (a slow crescendo, 0.16 → 0.34 over eight cycles, no jump when the lens cuts from 40 studs to 3); the hum carries distance per shot. Everything is 2D and heard by participants only, so bystanders gain no positional information (QA-NET-01).
- **Check:** QA-NET-01

### L07a-0063 · AU-BREATH, D1–D5, global
- **Path:** `12 Audio and Voice\Development Studies\Audio\Variation without changing threat meaning.md`
- **Gist:** Variation may change texture but keeps each cue's invariant signature; record selection order so runs are reproducible.
- **Verdict:** APPLIED
- **Applies to:** C5 law 7, §2.4 (fixed grid), §3.5 (D1 1.10, D2 1.04, D3 0.96, D4 1.12, D5 1.06); `each` spread on `boltFire`, `boltImpact`, `steps`; QA-LIF-04
- **How:** The breath is the invariant: same five rows every 2.8 s, only the level grows. Deflections keep one signature with fixed per-Dn pitches (D3 heavier because it returns). Only bolts and footfalls use the ±4.8 % `each` spread; if that spread is random rather than index-derived, seed it per run so two runs sound the same (QA-LIF-04).
- **Check:** QA-LIF-04; QA-AUD-04

## 07 Game Design and Combat\Development Studies\Combat design

### L07a-0064 · K-05, K-01, B7
- **Path:** `07 Game Design and Combat\Development Studies\Combat design\Attack timelines as an evidence table.md`
- **Gist:** Keep input, anticipation, active threat, confirmed hit and recovery as separate rows per observer; a dramatic contact frame is not proof of a valid hit.
- **Verdict:** APPLIED
- **Applies to:** K-05; DamageAt 19.30; K-01 (no damage); C3 §5; C8 §6.4; QA-DMG-01; QA-CON-02
- **How:** C8 keeps three rows for the stroke: the double's visible contact (τ 18.55), the real event (19.30, frame 1158) and the server's accepted damage (Play summary `hp` time in [19.30, 19.45], never before 19.283). K-01 has rows for contact geometry only (fist ≥ 1.0 from the blade, ≥ 2.0 from the palm) and none for damage. Frame counts sit on the 60 fps grid.
- **Check:** QA-DMG-01; QA-CON-02; QA-ANI-10

### L07a-0065 · D1–D5, K-05
- **Path:** `07 Game Design and Combat\Development Studies\Combat design\Block and parry outcome vocabulary.md`
- **Gist:** Defensive outcomes (early, late, wrong facing, success) need distinct readable signals kept apart from damage and movement rules; a successful block must not look like a hit.
- **Verdict:** REFERENCE
- **Applies to:** FX-DEFLECT; C2 §5.3 (`V_DEFLECT_*`); C4 §6.3; K-05 (the opponent's guard); QA-VFX-10
- **How:** The deflections are successful blocks and must never read as hits on him: the red flare sits on the blade (C4 `deflectFlare`), sparks leave along the outgoing direction away from his helmet, the bolt continues, and his walk and head stay level. At K-05 the opponent's raised guard is the failed block: the stroke goes through the guard pose, so the guard visibly breaks before the collapse.
- **Check:** QA-VFX-10; QA-ANI-18

### L07a-0066 · —
- **Path:** `07 Game Design and Combat\Development Studies\Combat design\Control denial audit for regular attacks.md`
- **Gist:** Audit X/C/V and basics by what the defender can actually do; slows, forced facing or input blocks can deny control without a stun flag.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — regular-attack control audit; THE HALLWAY is Vader's G, the one move allowed to deny control.
- **Check:** —

### L07a-0067 · —
- **Path:** `07 Game Design and Combat\Development Studies\Combat design\Cooldown clarity after rejected actions.md`
- **Gist:** Separate requested, accepted and completed activations so cooldowns and G meters reflect the authoritative decision.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — meter and cooldown state is server-owned; the cut only presents an accepted ultimate.
- **Check:** —

### L07a-0068 · S01, S08, S11, K-01
- **Path:** `07 Game Design and Combat\Development Studies\Combat design\Cosmetic parity in competitive readability.md`
- **Gist:** Costumes can hide facing, startup poses or reach; dark costumes vanish against night maps; review real renders at distance against varied backgrounds.
- **Verdict:** APPLIED
- **Applies to:** brief §3.3 (costume kept); S01 (door-spill rim); S08 (blade light across the face, shotGain 0.9); S11; C8 §9 Session A; QA-CAM-10; QA-VIS-02
- **How:** A black-suited opponent in a near-black hall is this note's failure case. Their read rests on the cold door spill (S01, S12), the blade light in S08 and the strobes. Proposal for C8: Session A and the QA-VIS clash (843) and stroke (1158) stills add one dark-costumed target with no bright accents; the torso and striking arm must read in a greyscale still.
- **Check:** QA-VIS-02; QA-CAM-10

### L07a-0069 · —
- **Path:** `07 Game Design and Combat\Development Studies\Combat design\Damage-over-time attribution and interruption.md`
- **Gist:** Damage-over-time needs explicit attribution, stacking and cleanup across death, respawn and round end.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — the cut has one instant damage event at 19.30 and no lingering effect.
- **Check:** —

### L07a-0070 · global, B7
- **Path:** `07 Game Design and Combat\Development Studies\Combat design\G initiation and victim participation.md`
- **Gist:** A cinematic G must make capture and outcome clear to the victim, define restoration, and count the first ordinary action afterwards as part of its quality.
- **Verdict:** APPLIED
- **Applies to:** brief §3.3 (the actual target); S01 (the victim's POV at the door); restore under black 24.60; QA-LIF-02; QA-LIF-03; QA-DMG-01
- **How:** The victim starts in the defenders' position (S01 over their own shoulder) and sees their own double caught, thrown and struck, which is why the opponent is the real target. Restore at 24.60 returns camera, HUD and control; C8's Play checklist adds one ordinary move by both players after 25.00. A victim leaving or the caster resetting restores fully with damage counted once.
- **Check:** QA-LIF-02; QA-LIF-03; QA-DMG-01

### L07a-0071 · —
- **Path:** `07 Game Design and Combat\Development Studies\Combat design\Grapple eligibility as a readable contract.md`
- **Gist:** The white aim-assist circle must match real grapple eligibility for range, obstruction and state.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — grapple targeting for Spider-Man and Batman; no grapple in this cut.
- **Check:** —

### L07a-0072 · K-05, S11
- **Path:** `07 Game Design and Combat\Development Studies\Combat design\Hit geometry and visible attack promises.md`
- **Gist:** An attack's visible footprint is a promise; capes and accessories are not body boundaries; fast swings can skip a target between samples; review normal speed, then frame by frame.
- **Verdict:** APPLIED
- **Applies to:** K-05 witness (Torso (0, 0.4, −0.5)·s, the guard); C2 §5.7 (7-frame stroke); C8 §6.5 `blade` probe; QA-ANI-10; QA-ANI-12; QA-VFX-07
- **How:** The stroke's blade mid-segment must cross the chest/guard witness, never a cape, collar or weapon accessory, at every scale 0.8–2.0. In a 7-frame fall the 3.0-stud blade's tip moves roughly a stud per frame, so the contact is verified on T240 sub-samples, not only frame 1158. Penetration ≤ 0.25, never through the far side (QA-VFX-07). Review at normal speed, then 1157, 1158, 1162 and 1164.
- **Check:** QA-ANI-10; QA-ANI-12; QA-VFX-07

### L07a-0073 · K-01, K-05, B5, B7
- **Path:** `07 Game Design and Combat\Development Studies\Combat design\Hit stop without hidden gameplay locks.md`
- **Gist:** Define exactly what a hit-stop pauses (a visual layer, an actor, the simulation); punch comes from short beats, pose contrast, sound and camera, never hidden locks.
- **Verdict:** APPLIED
- **Applies to:** brief §8.2 holds (14.05 hold 3, 19.30 hold 4); `C.Tau`; C4 §6.7 (TimeScale 0.05 in holds); C5 §1.5; QA-ANI-19; QA-FPS-02; QA-CAM-02
- **How:** The two holds stop τ only: bodies, bolts, τ-clocked emitters and the blade flicker freeze; the dark pulse, the flash, sound and shake run on real t; gameplay is untouched (the server owns 19.30). Shake must not hide the stroke: S11 aim ≤ 9°/frame in [19.18, 19.50]. QA-ANI-19 proves nothing moves in the holds except the declared tremor after 14.10.
- **Check:** QA-ANI-19; QA-FPS-02; QA-CAM-02

### L07a-0074 · —
- **Path:** `07 Game Design and Combat\Development Studies\Combat design\INDEX.md`
- **Gist:** Index of combat-design production questions with the G-only control rule.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation index; the relevant studies are entered individually.
- **Check:** —

### L07a-0075 · —
- **Path:** `07 Game Design and Combat\Development Studies\Combat design\Input buffering and unintended commitments.md`
- **Gist:** Buffered inputs need eligibility, expiry and cancel events such as death, round change or cinematic entry.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — input handling belongs to the combat layer; the cut takes no input.
- **Check:** —

### L07a-0076 · B3, D1–D5, K-02, FX-BOLT
- **Path:** `07 Game Design and Combat\Development Studies\Combat design\Projectile cover and line-of-sight rules.md`
- **Gist:** Aim ray, visible projectile and damage query should express one coherent cover rule; a decorative trail can imply a wider danger area than the projectile.
- **Verdict:** APPLIED
- **Applies to:** C3 §4 bolt table; C4 §6.2 (`boltGlow` width 0.24); crates C1/C2; T1/T2 kneeling behind cover; K-02; QA-VFX-10; QA-ANI-13
- **How:** The bolt's drawn path is its only rule: every bolt starts at a visible muzzle clear of the crate top (T1/T2 kneel behind C1/C2), travels straight in τ, and ends on a visible surface (wall, ceiling, C2's top edge for D3's rebound, ≤ 0.1 at K-02), never inside a rib or crate. The glow stays 0.24 wide so it never suggests a broader beam.
- **Check:** QA-VFX-10; QA-ANI-13

### L07a-0077 · —
- **Path:** `07 Game Design and Combat\Development Studies\Combat design\Recovery windows that remain actionable.md`
- **Gist:** Recovery must leave a perceivable, reachable opening, judged by spacing, facing and the defender's startup.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — gameplay recovery tuning; post-cut control return is covered by L07a-0070.
- **Check:** —

### L07a-0078 · K-01, B5, S08
- **Path:** `07 Game Design and Combat\Development Studies\Combat design\Simultaneous attacks and trade expectations.md`
- **Gist:** Apparent trades need an explicit outcome rule that presentation makes understandable; a reaction is not proof the other action was cancelled.
- **Verdict:** APPLIED
- **Applies to:** K-01 (no contact: fist ≥ 1.0 from the blade, ≥ 2.0 from the palm); C3 §2.4; C5 law 5 ("the catch is not a hit"); FX-CATCH; QA-ANI-10; QA-CAM-10
- **How:** The leap and the raised palm arrive together, so the picture must say "stopped", not "traded": the striking fist freezes in the air at KC with clear space before the blade and palm, the catch has a pressure layer and no hit transient, and the dark ring opens only after the hold. The clash frame (843) shows that gap.
- **Check:** QA-ANI-10; QA-CAM-10

## 09 Physics and Networking\Development Studies\Data and services

### L07a-0079 · —
- **Path:** `09 Physics and Networking\Development Studies\Data and services\Autosave scheduling with dirty revisions.md`
- **Gist:** Autosave from dirty revisions with one writer, staggered schedules and ordered retries.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — profile persistence; the cut saves nothing.
- **Check:** —

### L07a-0080 · —
- **Path:** `09 Physics and Networking\Development Studies\Data and services\Backup restoration as a reviewed reconciliation.md`
- **Gist:** Restore player data from versions by reconciling damaged fields under ownership checks, not whole-profile rollback.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — DataStore recovery; script backups for 324 are covered by L07a-0018.
- **Check:** —

### L07a-0081 · —
- **Path:** `09 Physics and Networking\Development Studies\Data and services\Campaign result receipts and reward reconciliation.md`
- **Gist:** Campaign completions need a server-issued run identity and reconciliation across stores.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — campaign rewards; unrelated to an ultimate cutscene.
- **Check:** —

### L07a-0082 · —
- **Path:** `09 Physics and Networking\Development Studies\Data and services\Cross-server messages as refresh hints.md`
- **Gist:** Cross-server messages are small invalidations; authoritative state stays recoverable from storage.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — MessagingService design; the cut is local to one server's participants.
- **Check:** —

### L07a-0083 · —
- **Path:** `09 Physics and Networking\Development Studies\Data and services\Daily and weekly rollover without double claims.md`
- **Gist:** Quest periods use server keys and idempotent claim identities across rollover.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — quest data; nothing in the cut touches quests.
- **Check:** —

### L07a-0084 · —
- **Path:** `09 Physics and Networking\Development Studies\Data and services\Daily shop rotation with a versioned catalogue.md`
- **Gist:** The daily shop needs a server rotation id and a catalogue version revalidated at purchase.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — shop data; unrelated to the cutscene.
- **Check:** —

### L07a-0085 · —
- **Path:** `09 Physics and Networking\Development Studies\Data and services\Developer-product receipts and durable fulfillment.md`
- **Gist:** Robux products are fulfilled through the server receipt path with durable deduplication.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — monetisation fulfilment; outside the cut.
- **Check:** —

### L07a-0086 · —
- **Path:** `09 Physics and Networking\Development Studies\Data and services\Failed loads must not become writable defaults.md`
- **Gist:** A failed profile read must stay a non-writable state, never an empty account that overwrites real data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — profile loading; the cut's own failure path is the stand-ins and fallback (QA-LIF-06).
- **Check:** —

### L07a-0087 · —
- **Path:** `09 Physics and Networking\Development Studies\Data and services\Idempotent transactions under ambiguous retries.md`
- **Gist:** Consequential operations carry stable ids so retries return the same outcome without double grants.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — transaction design; the cut performs no transaction.
- **Check:** —

### L07a-0088 · —
- **Path:** `09 Physics and Networking\Development Studies\Data and services\INDEX.md`
- **Gist:** Index of the data and services studies grouped by ownership, settlement, load and derived services.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation for a gameplay-only discipline.
- **Check:** —

### L07a-0089 · —
- **Path:** `09 Physics and Networking\Development Studies\Data and services\Leaderboards as rebuildable projections.md`
- **Gist:** Leaderboards project authoritative totals and can be rebuilt; duplicates must not inflate them.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — ranking data; the cut changes no score.
- **Check:** —

### L07a-0090 · —
- **Path:** `09 Physics and Networking\Development Studies\Data and services\Memory-store queues for temporary coordination.md`
- **Gist:** Ephemeral queues need expiry, idempotent claims and session revalidation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — matchmaking infrastructure; outside the cut.
- **Check:** —

### L07a-0091 · —
- **Path:** `09 Physics and Networking\Development Studies\Data and services\Profile lifecycle from loading to released ownership.md`
- **Gist:** Profiles move through loading, writable, fallback and releasing states behind one mutation interface.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — profile lifecycle; the cut reads no profile.
- **Check:** —

### L07a-0092 · —
- **Path:** `09 Physics and Networking\Development Studies\Data and services\Request budgets and service backpressure.md`
- **Gist:** Centralise cloud request scheduling with bounded, jittered retries and visible queue age.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — DataStore budgets; the cut makes no cloud request.
- **Check:** —

### L07a-0093 · —
- **Path:** `09 Physics and Networking\Development Studies\Data and services\Retention boundaries for diagnostics and receipts.md`
- **Gist:** Classify stored records by purpose with separate retention and deletion paths.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — data retention; nothing is stored by the cut.
- **Check:** —

### L07a-0094 · —
- **Path:** `09 Physics and Networking\Development Studies\Data and services\Schema migrations that preserve old ownership.md`
- **Gist:** Version profile schemas with ordered pure migrations that keep retired ownership.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — persistence schema; `VaderData324`'s `version = 324` is a spec field, not a profile (see L07a-0150).
- **Check:** —

### L07a-0095 · —
- **Path:** `09 Physics and Networking\Development Studies\Data and services\Serialization contracts for durable profiles.md`
- **Gist:** Serialize only bounded, validated data; keep Instances and leases out of stored profiles.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — profile serialization; the cut persists nothing.
- **Check:** —

### L07a-0096 · global
- **Path:** `09 Physics and Networking\Development Studies\Data and services\Session leases and stale-writer fencing.md`
- **Gist:** A lease has an owner token checked on every write; a stalled old owner must never release or overwrite the new owner's lease.
- **Verdict:** REFERENCE
- **Applies to:** `CameraLease324`; `Cinematic101Active`; `VaderDirector324` restore and watchdog (25 + 4 s); QA-LIF-05
- **How:** The same fencing applies to the camera: our restore, and the 29 s watchdog, check that `CameraLease324` still holds our token before touching the camera, so a newer cutscene or respawn that took it is never overwritten. QA-LIF-05 (foreign lease written at 12.0, sentinel camera kept) is this note's delayed-writer test.
- **Check:** QA-LIF-05

### L07a-0097 · —
- **Path:** `09 Physics and Networking\Development Studies\Data and services\Shutdown draining and the limits of final saves.md`
- **Gist:** Shutdown drains dirty profiles with bounded concurrency; a close callback does not guarantee lossless saves.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — server shutdown persistence; outside the cut.
- **Check:** —

## 07 Game Design and Combat\Development Studies\Economy and progression

### L07a-0098 · —
- **Path:** `07 Game Design and Combat\Development Studies\Economy and progression\Bundle value and truthful comparisons.md`
- **Gist:** "Best value" claims must be reproducible from contents and the player's real prices.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — shop bundle honesty; the cut sells nothing.
- **Check:** —

### L07a-0099 · —
- **Path:** `07 Game Design and Combat\Development Studies\Economy and progression\Collection completion and long-term ownership.md`
- **Gist:** Collections need a meaningful end state and stable completion counts as the roster grows.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — collection design; unrelated to an ultimate cutscene.
- **Check:** —

### L07a-0100 · —
- **Path:** `07 Game Design and Combat\Development Studies\Economy and progression\Cosmetic value without competitive pressure.md`
- **Gist:** Sell cosmetics on identity and craft, shown with real renders, without implying power.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — shop presentation; the opponent's costume is kept but nothing is sold (see L07a-0068).
- **Check:** —

### L07a-0101 · —
- **Path:** `07 Game Design and Combat\Development Studies\Economy and progression\Currency sources and sinks as a ledger.md`
- **Gist:** Model every Credit source and sink as a reconciled ledger before tuning prices.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — economy accounting; the cut grants no currency.
- **Check:** —

### L07a-0102 · —
- **Path:** `07 Game Design and Combat\Development Studies\Economy and progression\Daily shop rollover without false urgency.md`
- **Gist:** Shop timers must mark real availability boundaries with stable offer identity.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — shop rotation; outside the cut.
- **Check:** —

### L07a-0103 · —
- **Path:** `07 Game Design and Combat\Development Studies\Economy and progression\Displayed prices and managed pricing.md`
- **Gist:** Displayed prices must come from the current authoritative source, not historical labels.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — pricing; outside the cut.
- **Check:** —

### L07a-0104 · —
- **Path:** `07 Game Design and Combat\Development Studies\Economy and progression\Duplicate compensation and perceived value.md`
- **Gist:** Duplicate pulls are economic outcomes; explain compensation and new-unlock chance honestly.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — pack economics; unrelated to the cut.
- **Check:** —

### L07a-0105 · —
- **Path:** `07 Game Design and Combat\Development Studies\Economy and progression\Economic scenarios before price changes.md`
- **Gist:** Compare player scenarios and boundary cases before changing prices or rewards.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — economy modelling; outside the cut.
- **Check:** —

### L07a-0106 · —
- **Path:** `07 Game Design and Combat\Development Studies\Economy and progression\Guaranteed progression alongside collections.md`
- **Gist:** Guaranteed routes toward a favourite hero need clear effort and retained progress.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — progression design; outside the cut.
- **Check:** —

### L07a-0107 · —
- **Path:** `07 Game Design and Combat\Development Studies\Economy and progression\INDEX.md`
- **Gist:** Index of the economy and progression questions.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation for a gameplay-only discipline.
- **Check:** —

### L07a-0108 · —
- **Path:** `07 Game Design and Combat\Development Studies\Economy and progression\Individual reward odds and actual outcomes.md`
- **Gist:** Paid random items must disclose every outcome and its real odds from the actual generator.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — odds disclosure policy; outside the cut.
- **Check:** —

### L07a-0109 · —
- **Path:** `07 Game Design and Combat\Development Studies\Economy and progression\Owned content and catalog migrations.md`
- **Gist:** Removing an item from sale must never remove it from inventories; keep stable item identity.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — catalogue migration; outside the cut.
- **Check:** —

### L07a-0110 · —
- **Path:** `07 Game Design and Combat\Development Studies\Economy and progression\Paid random rewards and eligibility boundaries.md`
- **Gist:** Credit-bought random packs can count as paid random items; audit every path and policy lookup.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — monetisation policy; outside the cut.
- **Check:** —

### L07a-0111 · —
- **Path:** `07 Game Design and Combat\Development Studies\Economy and progression\Product type follows the promised entitlement.md`
- **Gist:** Pick pass, product or season mechanism from the entitlement it promises.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — product design; outside the cut.
- **Check:** —

### L07a-0112 · —
- **Path:** `07 Game Design and Combat\Development Studies\Economy and progression\Purchase pending is not purchase failure.md`
- **Gist:** Purchases need pending, cancelled, confirmed and unresolved states tied to receipts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — purchase flow; outside the cut.
- **Check:** —

### L07a-0113 · —
- **Path:** `07 Game Design and Combat\Development Studies\Economy and progression\Quest rewards and unintended farming.md`
- **Gist:** Quest objectives should reward intended play, checked against shortcut and farming routes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — quest incentives; outside the cut.
- **Check:** —

### L07a-0114 · —
- **Path:** `07 Game Design and Combat\Development Studies\Economy and progression\Season progression and realistic commitment.md`
- **Gist:** Seasons are promises about time and effort; design from ordinary sessions and deadlines.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — season design; outside the cut.
- **Check:** —

### L07a-0115 · —
- **Path:** `07 Game Design and Combat\Development Studies\Economy and progression\Session earning pace and reachable goals.md`
- **Gist:** Price against realistic session earnings for different player types, not an ideal maximum.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — earning pace; outside the cut.
- **Check:** —

## 14 Studio Production\Knowledge\Development

### L07a-0116 · —
- **Path:** `14 Studio Production\Knowledge\Development\Expansion report.md`
- **Gist:** Record of the 2026-10-15 expansion: studies across twenty disciplines, the specialist team, counts and validation limits.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — expansion bookkeeping; its usable content lives in the studies and profiles ledgered here and in 07b.
- **Check:** —

## 07 Game Design and Combat\Development Studies\Game design

### L07a-0117 · —
- **Path:** `07 Game Design and Combat\Development Studies\Game design\Bot participation as a player contract.md`
- **Gist:** Bots change what a result means; keep bot, combatant and human identities separate across replacement.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — bot participation rules; a bot target is simply cloned like any target.
- **Check:** —

### L07a-0118 · global
- **Path:** `07 Game Design and Combat\Development Studies\Game design\Design change records that preserve intent.md`
- **Gist:** A change record keeps the observed problem, what stays fixed, the acceptance evidence and the actual result, so experiments never pose as current design.
- **Verdict:** REFERENCE
- **Applies to:** `06 Build log` (brief §12); 04 Reconciliation; `04a Ledger adoptions`; this ledger's proposals
- **How:** Each build-log row (date, step, id, before, after, reason) also names which locked item it touches (rate map, DamageAt 19.30, ignition 4.30, the screen-direction law) and the evidence behind it. This ledger writes every change as "Proposal for Cn" so reconciliation accepts or rejects it rather than treating it as decided.
- **Check:** QA-CON-02

### L07a-0119 · —
- **Path:** `07 Game Design and Combat\Development Studies\Game design\Ending a session without punishment.md`
- **Gist:** End-of-round flows should be clear stopping points that never lose earned results.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — session end and results flow; outside the cut.
- **Check:** —

### L07a-0120 · —
- **Path:** `07 Game Design and Combat\Development Studies\Game design\INDEX.md`
- **Gist:** Index of the game-design questions.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation for a gameplay discipline.
- **Check:** —

### L07a-0121 · —
- **Path:** `07 Game Design and Combat\Development Studies\Game design\Late join expectations and fair starts.md`
- **Gist:** Late entrants need context and fair reward expectations, and must not spawn into an ongoing G.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — match entry; the cut's own late-client case is QA-NET-02 (L07a-0012, -0173).
- **Check:** —

### L07a-0122 · —
- **Path:** `07 Game Design and Combat\Development Studies\Game design\Map and mode compatibility questions.md`
- **Gist:** Judge map fit by encounter structure, routes and vantage costs for each mode.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — arena layout for play; the cut uses its own staged hall at O.
- **Check:** —

### L07a-0123 · —
- **Path:** `07 Game Design and Combat\Development Studies\Game design\Mastery goals beyond ownership.md`
- **Gist:** Mastery goals should teach transferable decisions, not repetition counts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — progression goals; outside the cut.
- **Check:** —

### L07a-0124 · —
- **Path:** `07 Game Design and Combat\Development Studies\Game design\Mode populations and queue fragmentation.md`
- **Gist:** New modes split the population; test the social promise before adding queues.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — mode and queue design; outside the cut.
- **Check:** —

### L07a-0125 · —
- **Path:** `07 Game Design and Combat\Development Studies\Game design\Participation and contribution rewards.md`
- **Gist:** Reward legitimate contribution, not only the last hit, with rules players can follow.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — scoring attribution; outside the cut.
- **Check:** —

### L07a-0126 · —
- **Path:** `07 Game Design and Combat\Development Studies\Game design\Party skill gaps and shared fun.md`
- **Gist:** Mixed-skill friends want different things; map modes to the social promise they make.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — party design; outside the cut.
- **Check:** —

### L07a-0127 · —
- **Path:** `07 Game Design and Combat\Development Studies\Game design\Player choice and avoidable friction.md`
- **Gist:** Keep friction only where it protects a meaningful decision; test cancel as carefully as confirm.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — menu flow; the cut has no choices.
- **Check:** —

### L07a-0128 · global
- **Path:** `07 Game Design and Combat\Development Studies\Game design\Prototype questions before feature scope.md`
- **Gist:** A prototype answers one risky question, with support, reject and inconclusive outcomes written down before it runs.
- **Verdict:** REFERENCE
- **Applies to:** brief §9.9 build order slice 1 (G1 light look-dev, camera-only mannequin pass); C1; C4 §4; QA-CAM-06; QA-CAM-11
- **How:** Slice 1 is such a prototype with two questions: do geography and screen direction read (QA-CAM-06), and does the dark hall read at all (does the S02 ignition win the frame, QA-CAM-11)? Write the reject criteria first, e.g. "with strobes only, the S01 defenders' silhouettes are not separable from the door spill", so a failed look-dev changes light or lenses before any animation.
- **Check:** QA-CAM-06; QA-CAM-11

### L07a-0129 · K-01, K-05, global
- **Path:** `07 Game Design and Combat\Development Studies\Game design\Roster slices for useful playtests.md`
- **Gist:** Test with a small roster slice chosen at interaction extremes (reach, size, mobility, silhouette), each with a stated risk and recorded cosmetic version.
- **Verdict:** APPLIED
- **Applies to:** C3 §6.6 (scale test list); C8 §6.19, §9 Session A; QA-ANI-10; QA-ANI-12; QA-CAM-05; QA-CAM-10
- **How:** The target slice for C8: scales 0.8, 1.0, 1.3, 1.6, 2.0 (and the 2.3–2.65 report), a caped and armed hero (cape vs K-05, weapon vs the blade), a dark-costumed hero (L07a-0068), a flier, and a bot. Each names its risk: K-01 stand-off gap, KC height under the ceiling, the clash-frame composition, K-05 penetration. Record each target's costume version with its result.
- **Check:** QA-ANI-10; QA-ANI-12; QA-CAM-10

### L07a-0130 · —
- **Path:** `07 Game Design and Combat\Development Studies\Game design\Round phases as player promises.md`
- **Gist:** Each round phase needs entry, permitted actions, explanation and exit; interfaces must tell one story.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — round controller design; the cut lives inside one round.
- **Check:** —

### L07a-0131 · —
- **Path:** `07 Game Design and Combat\Development Studies\Game design\Skill depth without control denial.md`
- **Gist:** Regular combat gets depth from spacing and timing, never from stacked control denial.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — regular-move design; the cut is a G sequence.
- **Check:** —

### L07a-0132 · —
- **Path:** `07 Game Design and Combat\Development Studies\Game design\Spawn placement as reengagement design.md`
- **Gist:** Spawns should return players to a legible choice, judged by threats, cover and routes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — spawn design; outside the cut.
- **Check:** —

### L07a-0133 · —
- **Path:** `07 Game Design and Combat\Development Studies\Game design\Ties and results that explain themselves.md`
- **Gist:** Results separate placement, contribution and rewards from one authoritative snapshot.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — results screen; outside the cut.
- **Check:** —

## 14 Studio Production\Knowledge\Development

### L07a-0134 · —
- **Path:** `14 Studio Production\Knowledge\Development\INDEX.md`
- **Gist:** Index of the development library by discipline and specialist.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — library navigation; the disciplines are ledgered note by note.
- **Check:** —

## 08 Scripting and APIs\Development Studies\Luau architecture

### L07a-0135 · global
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\Boot order without require cycles.md`
- **Gist:** Separate construction from activation, draw the real require graph, and give startup explicit idempotent states so listeners never see half-built state.
- **Verdict:** REFERENCE
- **Applies to:** `VaderDirector324.new` (kill-switch check first, then stage/doubles/troopers) vs first `Update`; `VaderData324` load; C7 §5.1–5.2; QA-LIF-07; QA-CON-05
- **How:** `new()` reads `UltimateConfig101:GetAttribute("Vader324")` before building anything and returns nil if false, so the client falls through to v264 without a half-built hall. The first `Update` starts the clock. No 324 module requires `UltimateClient101` or `Cutscenes324` back, so the new `V132N.DarthVader` list cannot form a cycle.
- **Check:** QA-LIF-07; QA-CON-05

### L07a-0136 · —
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\Bounded work queues for expensive operations.md`
- **Gist:** Put bursty expensive server jobs behind queues with explicit concurrency, freshness and overload behaviour.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — server job scheduling; the cut's one burst (the hall build in `new()`) is a client build budgeted by QA-PERF-01 (L07a-0015).
- **Check:** —

### L07a-0137 · S00, global
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\Cancellation tokens across yielding operations.md`
- **Gist:** Capture a generation and cancellation token; after every yield recheck both before committing; cancellation is not failure.
- **Verdict:** APPLIED
- **Applies to:** `VaderDirector324` (preload, readiness black ≤ 1.00 s, stage bind); C7 §5.7–5.8 reason codes; QA-LIF-03 (interrupt at 0.10); QA-LIF-06
- **How:** The director's yields are the preload and the readiness hold. After each it checks it is still the live director and both doubles exist before building the hall or taking the camera; C8's 0.10 interrupt (inside the black hold) must restore with no late hall build. A cancelled run logs "cancelled", not a setup error, so it never triggers the minimal fallback or `VaderDirector264`.
- **Check:** QA-LIF-03; QA-LIF-06

### L07a-0138 · global, FX-AURA-RIM, FX-AURA-FLICKER
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\Deterministic randomness for reproducible investigations.md`
- **Gist:** Inject random sources, seed them per investigation, and keep separate streams per responsibility so one cosmetic draw does not shift other results.
- **Verdict:** APPLIED
- **Applies to:** C1 drift seeds 3241–3249; C3 noise seeds 51–66; C7 hall `rng = Random.new(324)`; harness payload `seed = 324`; C4 flicker n(τ); `CapePhysics089`; QA-FPS-03; QA-LIF-04
- **How:** The spec already seeds each family separately, and the blade and strobe flicker are analytic functions of τ or real t, so random-order sampling can match the forward pass. Two gaps: engine particle spread is unseeded (QA-LIF-04 compares counts, not positions), and the cape, if `CapePhysics089` drives it, depends on frame history. Proposal for C8: exclude the cape hinge from QA-FPS-03, or run the harness on C2's deterministic cape fallback.
- **Check:** QA-FPS-03; QA-LIF-04

### L07a-0139 · global
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\Error boundaries that preserve useful failure information.md`
- **Gist:** A pcall is not a recovery policy: wrap small fallible steps, return structured reasons, and enter a coherent degraded state.
- **Verdict:** APPLIED
- **Applies to:** brief §9.7 fallback; C7 §5.7 (fallbacks), §5.8 (reason codes printed once); QA-LIF-06; QA-LIF-07
- **How:** The boundary wraps spec validation and setup, not the whole `Update`: a failure plays the minimal safe version (letterbox, dark hall, fixed lens, the two doubles performing the stroke on the same clock, so 19.30 still reads), then `VaderDirector264` in list order, then restore and exit. A missing `Vader324Assets` is not an error: the hall builds from Parts and only the hilt and dressing fall back.
- **Check:** QA-LIF-06; QA-LIF-07

### L07a-0140 · global
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\Event subscriptions with explicit ownership.md`
- **Gist:** Make every connection idempotent and paired with removal; count connections after teardown rather than trusting a quiet output.
- **Verdict:** APPLIED
- **Applies to:** `VaderDirector324` (render step, actor-removal hooks, lease watcher); `CapePhysics089` (registers Humanoid models added to workspace, C2 §4.6); C8 `census`; QA-LIF-02; QA-LIF-04
- **How:** The director owns one connection list, all disconnected in `Destroy` and safe to disconnect twice. A foreign subscriber also attaches to our models: `CapePhysics089` registers every Humanoid model added to workspace, so the two doubles and five trooper rigs may enter its registry. Proposal for C8: the census counts that registry before and after a run and must find it unchanged.
- **Check:** QA-LIF-02; QA-LIF-04

### L07a-0141 · global
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\Immutable move configuration and runtime state.md`
- **Gist:** Shared definitions must not store per-use state; apply multipliers once; nested tables need deliberate ownership.
- **Verdict:** APPLIED
- **Applies to:** `VaderData324` (read-only at runtime); `UltimateConfig101` `-- 324y` block after `retime("DarthVader", 40, 32.0)`; QA-CON-01; QA-LIF-04
- **How:** The composer never writes the spec; latches, emitter handles and the bolt pool live on the director and FX instances, so run two equals run one. The 324y block sets Duration 25.0 and DamageAt 19.30 once with `Timing = nil`, after the older `retime` line, so no earlier layer rescales them; CooldownScale214 touches cooldowns only.
- **Check:** QA-CON-01; QA-LIF-04

### L07a-0142 · —
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\INDEX.md`
- **Gist:** Index of the Luau architecture studies grouped by boundary, lifetime, policy and cost.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation; the studies are entered individually.
- **Check:** —

### L07a-0143 · global
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\Lifecycle scopes for characters rounds and effects.md`
- **Gist:** Give temporary resources a scope matching their real lifetime; closing it is repeatable and stops queued callbacks; old timers must not release new owners' leases.
- **Verdict:** APPLIED
- **Applies to:** `VaderDirector324` scope (hall, two doubles, T1–T5, `VaderFX324`, audio folder, watchdog 25 + 4 s); `CameraLease324`; QA-LIF-03; QA-LIF-05
- **How:** One director instance is the scope everything registers with. The 29 s watchdog fires only if its scope is still live and the lease token is ours, so a finished run cannot restore over the next ultimate. Interrupts at 0.10 … 24.4 close the scope once; the troopers and scorch/dent props go with it.
- **Check:** QA-LIF-03; QA-LIF-05

### L07a-0144 · global
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\Profiling by production decision rather than whole script.md`
- **Gist:** Put named measurement boundaries around decisions, capture repeatable scenes, and inspect the worst frames rather than script totals.
- **Verdict:** APPLIED
- **Applies to:** brief §9.8; QA-PERF-01; `VaderChoreography324` (seven actors); `VaderStage324:Update` (strobes, panels); `VaderFX324`; `VaderDirector324`
- **How:** QA-PERF-01 times composer (≤ 0.30 ms for seven actors), stage update, FX and director (≤ 0.6 ms average, ≤ 1.5 ms worst) separately, lists the eight worst frames with t, and reports the hall build apart from `new()`'s 80 ms. The scene is fixed (same target, scale 1.0, same quality); Edit numbers are labelled "Edit proxy".
- **Check:** QA-PERF-01

### L07a-0145 · global, FX-AURA-FLICKER
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\Pure policy functions for roster and reward rules.md`
- **Gist:** Decisions computed from a captured input snapshot, without reading the world mid-decision, are reproducible and testable.
- **Verdict:** APPLIED
- **Applies to:** `VaderChoreography324` (`C.Tau`, `C.Actor(name, τ)`, `C.Blade`, `C.Bolt`, `C.Camera(τ, t)`); C4 §4.3–4.4 strobe programme; C8 §6.13 flicker probe; QA-FPS-01; QA-FPS-03
- **How:** The composer is a pure function of (t, τ, bound scale facts captured once at bind), and C4's strobe and panel programme is a function of real t, not accumulated state: any frame can be computed alone. That lets QA-FPS-03 sample 600 random times in random order and QA-FPS-01 compare 30/60/144 Hz patterns, and C8's flicker probe treat the blade light as a seeded function.
- **Check:** QA-FPS-03; QA-FPS-01

### L07a-0146 · K-05
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\Result events after authoritative mutation.md`
- **Gist:** Publish a resolved outcome after the authoritative change; presentation consumers must not recompute whether a hit happened.
- **Verdict:** REFERENCE
- **Applies to:** K-05; DamageAt 19.30; `UltimateService101` (unchanged); QA-DMG-01; QA-CON-04
- **How:** K-05 is timed presentation, not a consumer of a hit result; the server applies the one damage event at 19.30 on its own clock. The cut never reads health to choose what to show, so a protected or already-beaten target sees the same stroke and collapse.
- **Check:** QA-DMG-01

### L07a-0147 · global
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\Tag-driven components with validated contracts.md`
- **Gist:** A tag or role label does not prove an object is ready; validate the contract and reject incomplete candidates with a focused diagnostic.
- **Verdict:** APPLIED
- **Applies to:** `VaderStage324` and `VaderFX324` bind; `Vader324Assets` (hilt, dressing); `DarthVader189Assets` (`WallDent`, `Scorch`); trooper rig source; C7 §3.6 stand-ins; QA-LIF-06
- **How:** At bind each role is checked for its parts and witnesses: the hilt's emitter end (C4 `emitter` witness), the trooper rig's six R6 joints and a `muzzle` witness, the dent and scorch props' faces. A missing or malformed piece is named once with a reason code and replaced by its stand-in, rather than failing at D1 or at the 10.55 dent.
- **Check:** QA-LIF-06

### L07a-0148 · global
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\Test seams that exercise policy without cloning the game.md`
- **Gist:** Inject only the dependencies a system needs (clock, actor lookup), test observable results, and keep evidence labels per layer.
- **Verdict:** APPLIED
- **Applies to:** `VaderUltPreview324`; `QA324V`; `ActorsShim324V`; C8 §5 (H12–H18 injected t, `ctx.poseTau`); QA-FPS-02; QA-ANI-05
- **How:** The harness drives the real composer and director with an injected t and an actors shim, not a second implementation; probes assert observable results (joint steps, plant drift, blade-vs-body depth, camera steps, emitter TimeScale, bed volumes in the hush). Results are labelled static / Edit harness / Play.
- **Check:** QA-FPS-02; QA-ANI-05

### L07a-0149 · T1–T5, global
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\Typed records for actors moves and outcomes.md`
- **Gist:** Model actors by identity and rig generation, not as Players; bots, replaced bots and cinematic rigs need explicit record variants.
- **Verdict:** REFERENCE
- **Applies to:** payload `{caster, target, id}`; `actors = { vader, target, t1…t5 }` (C7 §2.8); `CinematicActors104`; QA-LIF-03; QA-LIF-06
- **How:** Seven actors, of which at most two belong to players and T1–T5 to no one: the director keys everything on the payload's models and the doubles, never on `Players:GetPlayerFromCharacter` being non-nil (a bot target has no Player). Extras are a declared variant with a reduced feature set; a missing target rig at bind is a reason code, not a nil error at K-01.
- **Check:** QA-LIF-06; QA-LIF-03

### L07a-0150 · global
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\Versioned schemas for shared payloads.md`
- **Gist:** Schemas name required fields, units and versions; absent optional fields must have safe meanings; keep fixtures for rejected versions.
- **Verdict:** APPLIED
- **Applies to:** `VaderData324` (`version = 324`, `contact = 18.55`, `contactReal = 19.30`, `timeRate`, `events.holds`, `clock`, `blade`, `bolts`); C7 §2.13 validator; C8 H26; QA-CON-02
- **How:** The spec declares units (real t for `timeRate`, cuts, audio, strobes; τ for bodies and bolts; frames for holds), and the validator rejects C8's H26 fixtures (contact 18.56, a 2-frame hold, a shifted ramp, S08 `clock = "tau"`, a gap in `actors.t3.root`). An absent `clock` means "tau"; an extra using a strike constraint is rejected.
- **Check:** QA-CON-02

### L07a-0151 · —
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\When parallel Luau is worth the coordination cost.md`
- **Gist:** Parallel Luau suits independent snapshot calculations, and only after a measured serial bottleneck.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — the composer's 0.30 ms budget for seven actors needs no Actors; nothing measured justifies parallel execution.
- **Check:** —

## 05 Models and Materials\Development Studies\Modeling and materials

### L07a-0152 · global
- **Path:** `05 Models and Materials\Development Studies\Modeling and materials\Asset acceptance when documentation and previews disagree.md`
- **Gist:** Record documentation conflicts and push one representative asset through the real pipeline before scaling; keep acceptance records with tested views.
- **Verdict:** REFERENCE
- **Applies to:** C7 §7 (asset copy); `Vader324Assets`; G1; QA-LIF-06; QA-VIS-03
- **How:** G1 copies one representative piece first (the hilt with its grip and emitter witness, plus one `WallPanel` dressing piece), checks it against the v264 manifest and the S03 close-up, then copies the rest. The acceptance record lists source, part count, sizes and the tested view.
- **Check:** QA-VIS-03; QA-LIF-06

### L07a-0153 · —
- **Path:** `05 Models and Materials\Development Studies\Modeling and materials\Atlas grouping and material splits as a production tradeoff.md`
- **Gist:** Group texture atlases by behaviour and reuse, not by every colour patch.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — texture authoring for new assets; the hall is Parts and the props are reused unchanged.
- **Check:** —

### L07a-0154 · —
- **Path:** `05 Models and Materials\Development Studies\Modeling and materials\Bake cages that avoid detail from neighboring surfaces.md`
- **Gist:** Control bake cages and ray distance so details project from the intended surface.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender baking; no bake is planned for 324.
- **Check:** —

### L07a-0155 · —
- **Path:** `05 Models and Materials\Development Studies\Modeling and materials\Bevel width and weighted normals as separate choices.md`
- **Gist:** Bevel silhouette and weighted-normal shading are separate edge decisions per material.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — modelling detail; no new mesh is authored.
- **Check:** —

### L07a-0156 · S06, S10a, S12, global
- **Path:** `05 Models and Materials\Development Studies\Modeling and materials\Collision proxies that respect visible openings.md`
- **Gist:** Collision only approximates the visible mesh; evaluate passages by their real shape, and never certify one from the other.
- **Verdict:** APPLIED
- **Applies to:** QA-CAM-04 (clearance via `GetPartsInPart`); QA-ANI-13 (no limb in the hall); C8 §5.1 rule 8 (`CollisionFidelity` on harness clones only); `Vader264Assets` dressing; C1 §1.8
- **How:** The v120 hall is box Parts, so collision equals the visible shape; the risk is the mesh dressing (`Vents`, `PanelCavity`, `WallPanel1–4`, floor `Debris`) and the hilt, whose default collision can be a hull. QA-CAM-04 and QA-ANI-13 therefore run on harness clones set to precise fidelity, and each probe result states the query mode used.
- **Check:** QA-CAM-04; QA-ANI-13

### L07a-0157 · —
- **Path:** `05 Models and Materials\Development Studies\Modeling and materials\Dust over metal without turning everything metallic.md`
- **Gist:** Dusty metal needs coverage masks that agree across colour, roughness and metalness.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — PBR texture painting (Kahndaq context); the hall uses built-in Part materials and no new texture.
- **Check:** —

### L07a-0158 · —
- **Path:** `05 Models and Materials\Development Studies\Modeling and materials\INDEX.md`
- **Gist:** Index of the modelling and materials questions.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation index.
- **Check:** —

### L07a-0159 · S01, S05, S10a
- **Path:** `05 Models and Materials\Development Studies\Modeling and materials\Keeping lighting out of the base-color map.md`
- **Gist:** Light painted into a texture fights the scene's real lights; rotate or move the light to expose baked illumination.
- **Verdict:** REFERENCE
- **Applies to:** `Vader264Assets` dressing (`WallPanel1–4`, `PanelCavity`, `Vents`); brief §4.4 (only four light sources after the blackout); C4 §5.4; G1 light look-dev; QA-VIS-03
- **How:** After 2.70 the hall may show only strobe, blade, door-spill and muzzle light. Any reused dressing mesh with highlights baked into its texture would glow where no source reaches. Proposal for C7: in G1, view each dressing piece with strobes only and with the blade light moving past; drop any piece showing light without a source (the Parts-only hall is the fallback).
- **Check:** QA-VIS-03

### L07a-0160 · —
- **Path:** `05 Models and Materials\Development Studies\Modeling and materials\Mirrored UVs and asymmetric normal details.md`
- **Gist:** Mirror UVs deliberately; asymmetric details and normal maps break when shared.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — UV authoring; no new asset.
- **Check:** —

### L07a-0161 · S05, S07, S10a
- **Path:** `05 Models and Materials\Development Studies\Modeling and materials\Modular joins without shading or texture discontinuities.md`
- **Gist:** Review modular kits assembled, under grazing light and at play height; some joins are legal construction lines, others must disappear.
- **Verdict:** REFERENCE
- **Applies to:** `VaderStage324` (v120 hall: ribs every 4 studs, recessed wall panels); dressing mixed into Part walls; E1–E8 on the walls; S05; S07; S10a; QA-VIS-03
- **How:** The lamps sit on the walls (x ±7.86), so each strobe rakes along the wall panels: the grazing case. The ribs are the legal joints; a `WallPanel` mesh set into a Part wall is where a scale or material seam would show. S05's lateral track and S07's wide are the stills that check it; a seam is solved by placement or by dropping the piece, not re-modelling.
- **Check:** QA-VIS-03

### L07a-0162 · global, K-05, D1–D5
- **Path:** `05 Models and Materials\Development Studies\Modeling and materials\Pivots and true dimensions through the importer.md`
- **Gist:** Treat source dimensions and pivots as a recorded contract; verify all three axes and the pivot after import before trusting placement.
- **Verdict:** CONSTRAINT
- **Applies to:** C7 §7; `DV264_Hilt` / `Vader_SaberHilt` (grip CFrame, emitter 1.15 from the grip per v264); `WallDent`, `Scorch` (placed along surface normals); C2 §4.1; QA-ANI-12; QA-VFX-10
- **How:** Rules/INDEX: Studio rescales and rotates FBX, so true sizes come from `truth.json`. The blade starts at the hilt's emitter end, so D1–D5 (≤ 0.15) and K-05 (≤ 0.2) inherit any pivot error. G1 measures the hilt in three axes and its grip-to-emitter distance before C2's grip and C4's emitter witness are trusted, and checks dent/scorch pivots sit on their faces.
- **Check:** QA-ANI-12; QA-VFX-10

### L07a-0163 · S05, S10b
- **Path:** `05 Models and Materials\Development Studies\Modeling and materials\Roughness variation at the scale of the material.md`
- **Gist:** Roughness detail should explain use and wear, judged through moving highlights, not still thumbnails.
- **Verdict:** REFERENCE
- **Applies to:** hall Part materials (Metal floor, walls); E1–E8 strobe sweep; the blade light moving with him; S05; S10b; G1 look-dev; QA-VIS-03
- **How:** The hall is lit only by moving lights (strobes pulsing, the blade travelling with him), the case where noisy roughness glitters. G1's look-dev watches the S05 track and S10b push-in at normal speed with strobes running; a floor or wall that sparkles under the strobes gets a calmer built-in material, chosen by eye, not by a new texture.
- **Check:** QA-VIS-03

### L07a-0164 · S06, S10a, S12
- **Path:** `05 Models and Materials\Development Studies\Modeling and materials\Separating reversed faces from broken custom normals.md`
- **Gist:** Missing faces and odd shading are different defects; low cameras and orbits expose undersides the source preview never showed.
- **Verdict:** APPLIED
- **Applies to:** S06 (up-angle at the ceiling); S10a (low over the opponent's shoulder); S12 (lens y ≈ 1.6); S08 (low orbit); `Vader264Assets` dressing and floor `Debris`; `WallDent` on the ceiling; QA-VIS-03
- **How:** S06 looks up at T3 pinned against the ceiling and the ceiling dent; S12 and S10a sit near floor height, where floor debris and low wall pieces show their undersides. G1 checks each reused mesh from those angles with backface culling (the owner's rule) before the camera pass; a hole is fixed by rotating or swapping the piece, never by an upload.
- **Check:** QA-VIS-03; QA-VIS-02

### L07a-0165 · —
- **Path:** `05 Models and Materials\Development Studies\Modeling and materials\Texel allocation by visible information value.md`
- **Gist:** Spend texture resolution where detail is visible at the expected screen size.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — UV and texture budgeting for new assets; none are made.
- **Check:** —

### L07a-0166 · —
- **Path:** `05 Models and Materials\Development Studies\Modeling and materials\Triangulation as a controlled export decision.md`
- **Gist:** Control triangulation where diagonals affect shading or bakes; keep an editable source.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — export topology; no export planned.
- **Check:** —

### L07a-0167 · —
- **Path:** `05 Models and Materials\Development Studies\Modeling and materials\UV padding that survives distant views.md`
- **Gist:** Review UV padding at effective display size to avoid bleeding at distance.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — texture authoring; no new texture.
- **Check:** —

### L07a-0168 · —
- **Path:** `05 Models and Materials\Development Studies\Modeling and materials\UV seams chosen for material flow and visibility.md`
- **Gist:** Place seams for material flow and hidden views, checked with checker and arrow patterns.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — UV authoring; the props are reused as imported.
- **Check:** —

## 09 Physics and Networking\Development Studies\Networking

### L07a-0169 · global
- **Path:** `09 Physics and Networking\Development Studies\Networking\Actor generations prevent stale network actions.md`
- **Gist:** Account, roster slot and character incarnation are different identities; a cinematic may keep an old rig after the slot moves on.
- **Verdict:** REFERENCE
- **Applies to:** `VaderDirector324`; the doubles (`CinematicActors104`); C8 §9 Session C (reset mid-scene); QA-LIF-03
- **How:** If the caster or victim resets mid-cut, the doubles keep playing or the director restores (C7's interrupt rule), but nothing binds to the new character; the restore under black targets whichever character is current at 24.60. Session C checks a reset during the slow motion (about 13.2).
- **Check:** QA-LIF-03

### L07a-0170 · —
- **Path:** `09 Physics and Networking\Development Studies\Networking\Bandwidth budgets based on scene consequences.md`
- **Gist:** Budget bandwidth from the scene's streams and recipients, correctness first, with headroom for bursts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — network budgeting; the cut sends one start payload and adds no remotes (QA-CON-05).
- **Check:** —

### L07a-0171 · global
- **Path:** `09 Physics and Networking\Development Studies\Networking\Clock domains for cooldowns deadlines and presentation.md`
- **Gist:** Keep server deadlines, local elapsed time and calendars apart; cinematics derive phase from one start timestamp, with units on every field.
- **Verdict:** APPLIED
- **Applies to:** brief §8.1; C7 §1.3 (t = `GameClock150.Now() − startedAt`, clamped 0..25); `C.Tau`/`C.TauToReal`; strobes, breath, S08 orbit on real t; QA-FPS-02; QA-NET-02; QA-DMG-01
- **How:** Real t is recomputed every frame from the start time (never accumulated waits), and τ is derived from it through the rate map, so a long frame or a late start lands on the right phase. The server's 19.30 damage runs on the server clock; the client may show the stroke a frame apart, which QA-DMG-01's [19.30, 19.45] window tolerates.
- **Check:** QA-FPS-02; QA-NET-02; QA-DMG-01

### L07a-0172 · —
- **Path:** `09 Physics and Networking\Development Studies\Networking\INDEX.md`
- **Gist:** Index of the networking studies (commands, cross-client readability, synchronisation, measurement).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation; the relevant studies are entered individually.
- **Check:** —

### L07a-0173 · global, B2
- **Path:** `09 Physics and Networking\Development Studies\Networking\Interest management by gameplay relevance.md`
- **Gist:** Scope presentation to the audience that can use it; clients entering mid-effect need its current phase or an effect that tolerates a missed start.
- **Verdict:** APPLIED
- **Applies to:** `UltimateClient101` (participants only); `VaderDirector324`; C4 §2.3 (blade from the track, not from the ignition event); QA-NET-01; QA-NET-02
- **How:** Only the caster and the target build the hall; a bystander creates nothing and hears nothing. A participant starting late enters at `C.Shot(t)` and `C.Tau(t)`: at 4.31 the blade is evaluated from the `blade` track (already near full length) and the aura from its rate state, not from a missed ignition burst; old one-shots are skipped.
- **Check:** QA-NET-01; QA-NET-02

### L07a-0174 · —
- **Path:** `09 Physics and Networking\Development Studies\Networking\Lag compensation as a bounded fairness decision.md`
- **Gist:** Rewinding to a client's view needs an explicit bounded fairness policy and current legality checks.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — hit validation; the ultimate's hit is decided before the cut starts.
- **Check:** —

### L07a-0175 · —
- **Path:** `09 Physics and Networking\Development Studies\Networking\Network observability with action correlation.md`
- **Gist:** Correlate input, acceptance and presentation with one action id and bounded traces.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — network diagnostics; the cut's evidence is the harness and the Play summary line.
- **Check:** —

### L07a-0176 · global
- **Path:** `09 Physics and Networking\Development Studies\Networking\Payload design before compression.md`
- **Gist:** Send only what the receiver needs; a start time and effect id can drive a deterministic presentation.
- **Verdict:** REFERENCE
- **Applies to:** server payload `{caster, target, id}`; `VaderDirector324`; QA-CON-05
- **How:** The cut already follows it: the payload carries the two actors and the ultimate id, and everything else (timing, bolts, light programme, cues) comes from `VaderData324` and `Q.Vader324` on the client. No field or remote is added (QA-CON-05).
- **Check:** QA-CON-05

### L07a-0177 · global
- **Path:** `09 Physics and Networking\Development Studies\Networking\Physics ownership and gameplay authority.md`
- **Gist:** Physics ownership is not gameplay authority; an assembly changed during an ultimate must have its intended policy restored afterwards.
- **Verdict:** REFERENCE
- **Applies to:** `CinematicActors104` (anchored doubles at O); `VaderStage324` (hides other players); T1–T5 rigs; QA-LIF-02
- **How:** The cut moves only anchored client doubles and trooper rigs at O; the real characters' physics and ownership are untouched by 324 code. Whatever the stage hides (other players) or the director changes (camera, Lighting) is restored exactly, and QA-LIF-02 compares the state after `Destroy` with the snapshot.
- **Check:** QA-LIF-02

### L07a-0178 · —
- **Path:** `09 Physics and Networking\Development Studies\Networking\Prediction that can be corrected without duplicate effects.md`
- **Gist:** Predict only reversible feedback and link it to the accepted or rejected command so confirmation never doubles it.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — client prediction; the cut starts only from the server's accepted payload.
- **Check:** —

### L07a-0179 · B3, B4, FX-BOLT, D1–D5
- **Path:** `09 Physics and Networking\Development Studies\Networking\Projectiles with separate visual and hit lifetimes.md`
- **Gist:** A projectile's visual path must agree with its confirmed termination; tie every update and cleanup to one action instance so stale messages never touch a reused pooled projectile.
- **Verdict:** APPLIED
- **Applies to:** C3 §4.1 bolt table; C4 §6.2 (`BOLTS` row, pool of six rigs, 80 studs/s, 2.4-stud segment); C7 §4.3 (X13); QA-VFX-03; QA-VFX-05; QA-FPS-03
- **How:** Our bolts are presentation only, but the lifetime rule holds: each rig's head is `C.Bolt(id, τ)` from the table, it ends exactly at its endτ surface (never drawn past a wall or the crate), and a rig reused from the pool shows nothing of its previous bolt. Because the head is analytic, random-order sampling and 30/60/144 Hz give the same bolts.
- **Check:** QA-VFX-03; QA-VFX-05; QA-FPS-03

### L07a-0180 · —
- **Path:** `09 Physics and Networking\Development Studies\Networking\Remote function waits and bounded request recovery.md`
- **Gist:** Never let server progress or cleanup wait on a client RemoteFunction reply.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — request design; the cut uses no RemoteFunction and its cleanup is local.
- **Check:** —

### L07a-0181 · —
- **Path:** `09 Physics and Networking\Development Studies\Networking\Sequence numbers and action identity.md`
- **Gist:** Give actions server-recognised ids and scoped sequences to handle retries and reordering.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — input protocol; the cut has no input stream.
- **Check:** —

### L07a-0182 · —
- **Path:** `09 Physics and Networking\Development Studies\Networking\Unreliable streams for replaceable presentation state.md`
- **Gist:** Use unreliable channels only for replaceable samples; never for damage or the only cleanup command.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — transport choice; the cut sends nothing after its start payload.
- **Check:** —

## 07 Game Design and Combat\Development Studies\NPC AI

### L07a-0183 · —
- **Path:** `07 Game Design and Combat\Development Studies\NPC AI\AI scheduling by perception decision and movement need.md`
- **Gist:** Schedule bot perception, decisions and routes separately and stagger them under a shared budget.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — bot scheduling; T1–T5 are keyed extras evaluated by the composer, with no perception or decisions.
- **Check:** —

### L07a-0184 · —
- **Path:** `07 Game Design and Combat\Development Studies\NPC AI\An arena AI regression matrix across maps and lifecycles.md`
- **Gist:** Organise bot regressions by failure mechanism across maps, rigs and lifecycle events.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — bot QA; a bot is only one target case in C8 Session A (L07a-0129).
- **Check:** —

### L07a-0185 · —
- **Path:** `07 Game Design and Combat\Development Studies\NPC AI\Asynchronous path requests with stale-result rejection.md`
- **Gist:** Reject path results whose actor, map or goal generation is no longer current.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — pathfinding; no navigation in the cut (the troopers' moves are authored roots).
- **Check:** —

### L07a-0186 · —
- **Path:** `07 Game Design and Combat\Development Studies\NPC AI\Blocked-route recovery that respects forward progress.md`
- **Gist:** React to blockages ahead on the current route with bounded, reasoned recovery.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — bot navigation; no navigation in the cut.
- **Check:** —

## Verdict counts

Entries: **186** (L07a-0001 … L07a-0186), one per path, in batch-file order; checked against `batch_07a.txt` (paths compared line by line, no gaps, no repeats) after entries 48, 97, 150 and 186.

| Verdict | Count |
|---|---:|
| APPLIED | 43 |
| CONSTRAINT | 9 |
| REFERENCE | 20 |
| SUPERSEDED | 0 |
| NOT-APPLICABLE | 114 |
| **Total** | **186** |

NOT-APPLICABLE by reason: NA-GAMEPLAY 90, NA-RECORD 14, NA-BLENDER 9, NA-UI 1 (NA-API, NA-OTHER-HERO, NA-MESH-VFX, NA-DUPLICATE: 0).

By folder: Agents 24 (APPLIED 5, CONSTRAINT 5, REFERENCE 5, NA 9); Comparisons 6 (APPLIED 4, NA 2); Analytics 18 (all NA); Audio 15 (APPLIED 10, CONSTRAINT 3, REFERENCE 1, NA 1); Combat design 15 (APPLIED 7, REFERENCE 1, NA 7); Data and services 19 (REFERENCE 1, NA 18); Economy 18 (all NA); Expansion report and Development INDEX 2 (NA); Game design 17 (APPLIED 1, REFERENCE 2, NA 14); Luau architecture 17 (APPLIED 11, REFERENCE 3, NA 3); Modeling and materials 17 (APPLIED 2, CONSTRAINT 1, REFERENCE 4, NA 10); Networking 14 (APPLIED 3, REFERENCE 3, NA 8); NPC AI 4 (all NA).

Against the Battle Beast 324 ledger of the same batch, 9 verdicts changed (diffed id by id). Eight move up because THE HALLWAY has projectiles, dark Force rings, a second writer on the cape, deflections that are successful blocks, moving lights only, and a costumed victim in near darkness: L07a-0016, -0027, -0028, -0068, -0076, -0179 (to APPLIED), -0065, -0163 (to REFERENCE). One moves down: L07a-0159 (APPLIED → REFERENCE; there is no baked-sky sun to match here, only a dressing check). All other entries keep their verdict but have new "Applies to", "How" and "Check" for this cut.

No note in this batch is SUPERSEDED: none contradicts a newer owner rule. The non-mesh statements in L07a-0008, -0014 and -0023 already carry the 2026-10-17 rule; their general allowance of Trails is narrowed for this cut by `SaberTrailPolicy133` (no Trail instances at all, QA-VFX-01), which these entries follow.

## Open questions for the lead

No note in this batch argues against a locked brief item (holds, rate map, DamageAt 19.30, ignition 4.30, screen direction, the opponent decision, no gore, no trails). These are the proposals made here, each with the default I would take if reconciliation does not decide otherwise.

1. **The catch ring seen edge-on** (L07a-0028). `CATCH_RING` bursts at 14.1167, after the cut to S09 at 14.10, aimed palm → torso (≈ +z) and viewed from S09's −x lateral lens. With a fixed orientation it reads as a line. *Default: Proposal for C4 adopted: camera-facing orientation for `CATCH_RING` and its edge ring (or a ≥ 30° tilt toward the S09 lens), confirmed on a greyscale QA-VIS still at 14.12.*
2. **The regulator click is not optional** (L07a-0058). C5 §2.2 marks `valveClick` deletable; on phone speakers it and the `steam` attack are the breath's only midrange onset. *Default: keep it; the §11.2 listening pass must include a phone speaker for the breath and the stroke; a desktop mono downmix is labelled "simulated" and does not close the item.*
3. **A dark-costumed target in the test slice** (L07a-0068, -0129). Add one black-suited, accent-free hero to C8 Session A and to the QA-VIS stills at 843 (clash) and 1158 (stroke)? *Default: yes; if the torso and striking arm do not read in greyscale, raise the door-spill rim in S01/S12 or S08's blade shotGain within the 2.0 cap; never add a Highlight (characters must not glow).*
4. **Cape envelope in camera clearance** (L07a-0020). Should QA-CAM-04's 0.5-stud actor clearance use the cape at its driven pose each frame (`CapePhysics089` or C2's fallback) for S03, S06 and S10b? *Default: yes; the rest-pose box under-reports the swing.*
5. **Cape physics and stateless sampling** (L07a-0016, -0138). If `CapePhysics089` drives the double's cape from root displacement, the hinge depends on frame history, so QA-FPS-03 cannot match in random order. *Default: G1 records which writer drives the hinge; QA-FPS-03 excludes the cape hinge when `CapePhysics089` runs, and the harness can force C2's deterministic fallback for that probe.*
6. **Foreign registry left clean** (L07a-0140). `CapePhysics089` registers every Humanoid model added to workspace, so the doubles and five trooper rigs may be registered by it. *Default: C8's census counts that registry before setup and after `Destroy`; any growth across QA-LIF-04's ten-run soak is a defect owned by C7.*
7. **Stacked haze over the walk-out** (L07a-0030). Add a QA-VIS still at 16.8 (S10a, effects on) to prove Vader's silhouette survives `HALL_HAZE` plus the aura? *Default: yes; if it drowns, thin `HALL_HAZE` first and never `AURA_SHADOW`.*
8. **Baked light on reused dressing** (L07a-0159, -0161, -0163, -0164). Add a G1 look-dev step viewing each `Vader264Assets` dressing piece with strobes only, with the blade light passing, from the S06/S10a/S12 angles and with backface culling? *Default: yes; drop any piece that shows light without a source, a seam, glitter or a hole; the Parts-only hall is the fallback and nothing is uploaded.*
9. **Seeded `each` spread** (L07a-0063). Is `CinemaAudio264`'s ±4.8 % `each` pitch spread index-derived or random? *Default: read it in Phase C; if random, seed it per run (`seed = 324`) so two runs sound identical; counts are unaffected either way.*
