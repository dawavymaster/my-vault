---
title: "Battle Beast Ultimate 324 — Ledger 07a (Knowledge A–N)"
tags: [battle-beast, ultimate, cutscene, phase-b, ledger, update-324]
date: 2026-10-24
status: phase-b-ledger
implementation: false
---

# Ledger 07a — Knowledge notes outside the 323 set (part A–N)

Batch: [`ledger_batches/batch_07a.txt`](../ledger_batches/batch_07a.txt), 186 notes: `14 Studio Production/Agents` (24), `14 Studio Production/Knowledge/Comparisons` (6), and `14 Studio Production/Knowledge/Development` from Analytics and live operations to the first four NPC AI notes (156). Plan: [02 Note ledger plan](../02%20Note%20ledger%20plan.md). Every note was read in full offline (no Studio, no web). No media was opened for this batch: no entry claims viewing. Ids used are those of the [master brief](../00%20Master%20brief.md) and chapters C1–C8 (shots S00–S09/S04b/S08a/S08b, contacts K-01…K-12, effects FX-*, events of brief §8.3, QA ids of brief §10 and C8, C4's checklist ids VFX-nn). There are no `AU-*` ids in the chapters; audio rows are named by C5's event and cue names.

Verdict counts (186 entries): APPLIED 38 · CONSTRAINT 9 · REFERENCE 21 · SUPERSEDED 0 · NOT-APPLICABLE 118 (NA-GAMEPLAY 93, NA-RECORD 14, NA-BLENDER 10, NA-UI 1). Details at the end of this file.

## 14 Studio Production\Agents

### L07a-0001 · —
- **Path:** `14 Studio Production\Agents\Activation and runtime.md`
- **Gist:** How to invoke the 23 prepared specialist profiles in Codex or Claude Code, and that runtime discovery of them was never confirmed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — tooling activation record; the lead already dispatched the 324 writers, nothing reaches a shot, effect, cue or module.
- **Check:** —

### L07a-0002 · —
- **Path:** `14 Studio Production\Agents\Analytics and Live Operations Specialist.md`
- **Gist:** Role profile for tying telemetry, cohorts and experiments to explicit decisions without false causal claims.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — live-ops measurement role; the cut ships no telemetry and no analytics event.
- **Check:** —

### L07a-0003 · global, K-05, K-06
- **Path:** `14 Studio Production\Agents\Audio Design Specialist.md`
- **Gist:** Audio role: every cue gets an event, priority and cancellation owner; whoosh, confirmed contact and tail are separate; user volume is the baseline under any duck.
- **Verdict:** APPLIED
- **Applies to:** C5; `CinemaCues264.Q.Beast324`; `BeastDirector324`; K-05; K-06; QA-AUD-01; QA-AUD-04; QA-ACC-08; QA-LIF-03
- **How:** C5 law 2 (one owner: `CinemaAudio264` only, doubles stripped of Sounds) and law 5 (whoosh on the motion, transient on the contact frame, tail after) are this profile's method; K-05 at 9.00 and K-06 at 9.30 each get `whoosh` before, transient on the frame, tail after. The listening pass (C5 §6 QA mapping) must be done on headphones and a small speaker at recorded volume, plus muted (QA-ACC-08), and interrupts at 6.5/8.99/9.31 must give instant silence (QA-LIF-03).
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
- **Gist:** Review rubric for specialist work: quoted evidence per criterion, a second reviewer for material changes, never mark an unrun check passed.
- **Verdict:** CONSTRAINT
- **Applies to:** C8 (report template, evidence pack); `06 Build log`; QA-VIS-04
- **How:** The final owner report (FIXED • IMPROVED • TESTED • FOUND • NEXT) lists each QA id as passed, failed or not run, with environment (static / Edit / Play); a probe that could not run in Edit (QA-ACC-04 ReducedMotion, QA-DMG-01) is "not run in Edit", never folded into a pass. Lessons from Phase C go into the build log with the failing case repeated after the fix.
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
- **Gist:** The reviewer inspects the actual candidate, not the author's summary; motion is judged at normal speed; a citation or automated pass is not visual approval.
- **Verdict:** CONSTRAINT
- **Applies to:** C8 §7 (QA-VIS); QA-VIS-01…04; C6 receipts
- **How:** The QA-VIS review is done by someone other than the builder from the shot cameras: the effects-off animatic at normal speed (QA-VIS-01), contact stills at K-05/K-06 frames c−1, c, first frame after the hold, c+6 (QA-VIS-02). Probe passes (QA-ANI-01, QA-CAM-10) do not substitute for that look; findings are listed blocker / limitation / polish.
- **Check:** QA-VIS-01; QA-VIS-02; QA-VIS-04

### L07a-0009 · —
- **Path:** `14 Studio Production\Agents\INDEX.md`
- **Gist:** Roster table of the 21 specialists plus coordinator and reviewer, with the dispatch contract.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation index; its substance is in the profiles entered separately (L07a-0003, -0015, -0023, -0024).
- **Check:** —

### L07a-0010 · global
- **Path:** `14 Studio Production\Agents\Lead coordinator.md`
- **Gist:** The coordinator picks one lead and a few supporting specialists, gives each exact owned files, forbids concurrent edits to one file, and owns integration.
- **Verdict:** REFERENCE
- **Applies to:** 04 Reconciliation; 05 Build sheet; Phase C (≤ 2 Studio agents)
- **How:** Its routing example ("a weak impact: combat lead with animation, VFX, audio") is exactly how K-05/K-06 are split across C2/C3 (bodies), C4 (FX-CLASH, FX-BOOM) and C5 (the stack). For Phase C: one owner per edited module (`UltimateConfig101`, `UltimateClient101`, `Cutscenes324`, `CinemaCues264`, `AssetStreaming310`), never two agents on one script.
- **Check:** QA-REG-03

### L07a-0011 · C7
- **Path:** `14 Studio Production\Agents\Modeling and Materials Specialist.md`
- **Gist:** Modeling role: separate silhouette tessellation, normals and triangulation; check texel use and UV padding at game distance; verify the import with a witness.
- **Verdict:** REFERENCE
- **Applies to:** C7 §7 (asset copy); `Beast324Assets`; S06; S09
- **How:** No new mesh is expected (brief §4.2); the 281 slabs, debris, crater and column meshes are reused. If Phase C finds a 281 prop faceted or blurred at S09's wide distance, the fix follows this order (silhouette, then normals, then texture) in Blender with `truth.json` sizes, and goes to main as FBX; nothing is uploaded by us.
- **Check:** QA-VIS-03

### L07a-0012 · B0, global
- **Path:** `14 Studio Production\Agents\Multiplayer Networking Specialist.md`
- **Gist:** Networking role: predicted contact is separate from accepted damage; actor generations reject stale work; late observers get a snapshot without replaying startup bursts.
- **Verdict:** REFERENCE
- **Applies to:** `BeastDirector324`; K-06; QA-NET-01; QA-NET-02; QA-DMG-01
- **How:** The cut already follows it: the server owns the one damage event at 9.30 and the double's K-06 is presentation. The late-start rule (enter at `C.Shot(t)` and `C.Tau(t)`, no replay of bursts, cues or captions more than 0.25 s late) is QA-NET-02's 0.6/3.0/6.5/9.2/12.0 starts.
- **Check:** QA-NET-02; QA-DMG-01

### L07a-0013 · —
- **Path:** `14 Studio Production\Agents\NPC AI Specialist.md`
- **Gist:** Bot role profile: honest perception, shared combat policy, stale path rejection and identity on bot replacement.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — bot behaviour; a bot target is only cloned into a double, its AI never runs in the cut.
- **Check:** —

### L07a-0014 · global
- **Path:** `14 Studio Production\Agents\Operating charter.md`
- **Gist:** Shared rules for every specialist: inspect current code, keep facts and proposals separate, never claim continuous viewing from samples or a runtime pass from static review.
- **Verdict:** CONSTRAINT
- **Applies to:** C6 receipts; C8; all ledgers; Phase C
- **How:** Binds this ledger (no viewing claimed) and C6's review modes (`description` for the comic splash, `sampled frames` for M2/M3). Phase C's report must separate static, Edit and Play evidence; "historical notes are not live behaviour" means the 281 manifest positions are verified in G1 before the camera pass.
- **Check:** QA-VIS-04; QA-CON-05

### L07a-0015 · global, S00
- **Path:** `14 Studio Production\Agents\Performance Engineering Specialist.md`
- **Gist:** Performance role: separate cold loading, frame spikes and sustained cost; judge tail frames not averages; check pool bounds and settled memory across repeated runs.
- **Verdict:** APPLIED
- **Applies to:** brief §9.8; `BeastDirector324` preload; `AssetStreaming310`; QA-PERF-01; QA-LIF-04
- **How:** Its challenge ("average FPS fine but the first ultimate freezes a phone") is the S00 risk: `Beast324Assets` and the cue ids preload before 0.30 with the 1.00 s readiness black. QA-PERF-01 reports the worst eight frames with their t (any > 1.5 ms attributed), and QA-LIF-04 runs the cut twice to prove instance counts settle.
- **Check:** QA-PERF-01; QA-LIF-04

### L07a-0016 · B1, B3, B5, B6
- **Path:** `14 Studio Production\Agents\Physics and Movement Specialist.md`
- **Gist:** Physics role: record units, frames, gravity, initial velocity and every writer of a root before changing constants; one equation offline is not a solver test.
- **Verdict:** REFERENCE
- **Applies to:** C2/C3 ballistic segments; C7 composer; QA-ANI-14
- **How:** The doubles are anchored and the composer is their only root writer; the vault, launch (v ≈ (0, 58, −18)), knock-down and recoil arcs are closed-form in τ with gCine 60. C7's units/space table (A vs R, studs, τ seconds) is this note's "units and space ledger"; QA-ANI-14 tests lateral ≤ 0.05 and g ± 1 %.
- **Check:** QA-ANI-14

### L07a-0017 · —
- **Path:** `14 Studio Production\Agents\Player Onboarding Specialist.md`
- **Gist:** Onboarding role: teach demonstrable actions, skip and resume, no restored test spawning, G-only control.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — tutorial design; the cut teaches nothing and has no player input.
- **Check:** —

### L07a-0018 · global
- **Path:** `14 Studio Production\Agents\Production and Release Specialist.md`
- **Gist:** Release role: a manifest tying source, assets, runtime references and config; layered rollback; the assistant never saves or publishes.
- **Verdict:** CONSTRAINT
- **Applies to:** C7 §11 (`Pending324/beast324/manifest.json`); backups `_pre324v`; kill switch `BattleBeast324`; QA-LIF-07; QA-REG-03
- **How:** Rollback has two layers: config (attribute `BattleBeast324 = false` returns the old ultimate, QA-LIF-07) and code (each edited module restored from `UltimateBackups/<Name>_pre324v`, fingerprint-checked by QA-REG-03). The manifest lists bytes and FNV-1a per file. The handoff ends "Press Ctrl+S, then Publish."
- **Check:** QA-LIF-07; QA-REG-03; QA-CON-04

### L07a-0019 · global
- **Path:** `14 Studio Production\Agents\Quality Assurance Specialist.md`
- **Gist:** QA role: an independent oracle, risk-chosen scenarios, result records with revision and environment, execution status kept apart from evidence level.
- **Verdict:** CONSTRAINT
- **Applies to:** C8 §1 matrix; C8 report; QA-PERF-01 ("Edit proxy" label); QA-DMG-01
- **How:** Every C8 result row carries case, revision (FNV of the module), environment (static / Edit harness / owner Play), status and evidence artifact. Edit timings are labelled "Edit proxy"; QA-DMG-01 is only evidenced by the owner's Play summary line. Camera lease interruption (QA-LIF-05) and respawn mid-scene (Play session C) are the risk cases this profile names.
- **Check:** QA-LIF-05; QA-DMG-01; QA-PERF-01

### L07a-0020 · S06, FX-BOOM
- **Path:** `14 Studio Production\Agents\Review record.md`
- **Gist:** Record of 20 reviewed competency answers; useful content: VFX dome interior occlusion and trail reset at discontinuities, camera axis crossings, lease-owner restore.
- **Verdict:** REFERENCE
- **Applies to:** FX-BOOM; S06; S05→S06 cut; QA-CAM-06; QA-LIF-05
- **How:** Three answers transfer. VFX: the boom dome must keep the foe's streak readable if S06's lens sits low inside r < 58 (reduce interior density, not the boundary). Cinematography: an axis change needs a visible re-establish, which S03 provides before S04's arc. Camera: only our `CameraLease324` token is released; a foreign lease is never overwritten (QA-LIF-05).
- **Check:** QA-LIF-05; QA-CAM-06

### L07a-0021 · —
- **Path:** `14 Studio Production\Agents\Security and Abuse Specialist.md`
- **Gist:** Security role: trust maps, finite-number validation, bounded exemptions for authored cinematic movement.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — server validation; the cut adds no remote and moves only client doubles at O324 (QA-CON-05 forbids remotes).
- **Check:** —

### L07a-0022 · global
- **Path:** `14 Studio Production\Agents\UI and Accessibility Specialist.md`
- **Gist:** UI role: explicit component states, safe areas, subtitle contrast and reduced-motion equivalents that keep the information.
- **Verdict:** REFERENCE
- **Applies to:** `BeastDirector324` (letterbox, subtitles); QA-ACC-03; QA-ACC-04; QA-ACC-05; QA-CAM-05
- **How:** The cut's only UI is the 10 % letterbox and plain-white subtitles. Its reduced-motion rule is QA-ACC-03/04: shake and FOV punch go to zero but the S04 arc stays (it is the information). Subtitle legibility over the bright S09 sky is checked in the QA-VIS stills at 16:9 and 19.5:9.
- **Check:** QA-ACC-04; QA-ACC-05

### L07a-0023 · global, FX-BOOM, FX-SLOW
- **Path:** `14 Studio Production\Agents\VFX Production Specialist.md`
- **Gist:** VFX role: a layer ledger with one job per layer, non-mesh only, real origins and phases, inside-the-dome occlusion, trail history reset, quality tiers that keep phase meaning.
- **Verdict:** APPLIED
- **Applies to:** C4 §4 (every FX row); FX-BOOM; FX-SLOW; FX-DIVE; `BeastFX324`; QA-VFX-01; QA-VFX-08; QA-ACC-06
- **How:** C4's rows follow the ledger: each layer names carrier, space, clock and one job (for FX-BOOM: contact wedges, ring, dome, column dust). Low tier halves counts but keeps the rings (RISE_WAKE "never dropped"). Any trail or ribbon on the foe is cleared at each cut and at the 9.37 launch so no streak joins discontinuous positions. Forge values are typed into PRESETS, never integrated.
- **Check:** QA-VFX-01; QA-VFX-08; QA-ACC-06; QA-VFX-05

### L07a-0024 · S02, S06, S09
- **Path:** `14 Studio Production\Agents\World and Map Design Specialist.md`
- **Gist:** World role: player-height landmarks, clearance envelopes for big rigs, horizons that hold up from high viewpoints, and the owner's no-void complete-world rule.
- **Verdict:** APPLIED
- **Applies to:** S02; S06; S09; C1 §6 backdrop audit; `BeastStage324`; QA-CAM-04; QA-VIS-03
- **How:** S02 looks up from near the apex (y ≈ 90) and S06 is wide and high (above y 40): both must show the 281 mesas, cliffs and far dunes to the horizon, no stage edge or void (owner map rule). C1's backdrop audit lists the far groups in frame per shot; the clearance envelope uses sB-scaled Battle Beast (≈ 7.5 studs) under the NW lintel.
- **Check:** QA-VIS-03; QA-CAM-04; QA-ANI-13

## 14 Studio Production\Knowledge\Comparisons

### L07a-0025 · —
- **Path:** `14 Studio Production\Knowledge\Comparisons\INDEX.md`
- **Gist:** Index of eight comparisons that pair existing reference studies around one production question.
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

### L07a-0027 · FX-CLASH, FX-BOOM
- **Path:** `14 Studio Production\Knowledge\Comparisons\Lightning anchors versus electrical fields.md`
- **Gist:** Directed energy needs clear, unequally weighted endpoints; small pointed accents belong only at ignition or contact; cancellation must release every connection.
- **Verdict:** REFERENCE
- **Applies to:** FX-CLASH; FX-BOOM; K-05; K-06; QA-VFX-08
- **How:** No lightning in this cut, but the accent rule transfers: the bright star-like cores appear only at the two contacts (K-05 lesser, K-06 bigger, C4's VFX-41), never on the sprint plants or the dive. Effects anchor at the contact point (QA-VFX-08 ≤ 0.3).
- **Check:** QA-VFX-08; QA-VFX-02

### L07a-0028 · S04
- **Path:** `14 Studio Production\Knowledge\Comparisons\Portal openings versus decorative rings.md`
- **Gist:** A dark ring reads as an opening only through depth, overlap and value structure; test the design without hue to see if colour was compensating.
- **Verdict:** REFERENCE
- **Applies to:** S04 splash frame; FX-SUN; C8 §7 (QA-VIS); QA-CAM-10
- **How:** Proposal for C8: add a desaturated copy of the 8.25 splash still to the QA-VIS pack. If the two silhouettes and the FX-SUN core between them stop reading without hue, the splash relies on colour rather than value; the fix is darker actor rims or a brighter core within 255/232/190, not more saturation.
- **Check:** QA-CAM-10; QA-VIS-02

### L07a-0029 · S03, S06, S09
- **Path:** `14 Studio Production\Knowledge\Comparisons\Scale changes with a readable character anchor.md`
- **Gist:** Spectacle size only means something against an anchor (opponent, landmark, silhouette, reaction); keep or re-establish it through framing changes, with intermediate scale steps.
- **Verdict:** APPLIED
- **Applies to:** S03 (pull-back 40 → 70 FOV); S06 (boom wide); S09; C1; QA-CAM-05
- **How:** S03's dolly-out keeps Battle Beast as the anchor from shoulder to full arena, with the NW lintel and columns as the intermediate step. S06's wide keeps both bodies in frame (the foe's streak into X, Battle Beast falling) so the dome's size reads against them; S07's low reaction then reconnects. QA-CAM-05 checks both witnesses inside NDC on those shots.
- **Check:** QA-CAM-05; QA-VIS-01

### L07a-0030 · FX-BOOM, FX-CRASH, FX-LAND1
- **Path:** `14 Studio Production\Knowledge\Comparisons\Smoke mass versus smoke breakup.md`
- **Gist:** A cloud needs a coherent mass at onset to show pressure, then breakup at its edges with fragments inheriting the outward motion; overlap must not become an opaque slab.
- **Verdict:** APPLIED
- **Applies to:** FX-BOOM (dome); FX-CRASH; FX-LAND1; FX-LAND2; S06; S07; QA-VFX-06; QA-VIS-01
- **How:** The dome at 9.55 forms as one mass, then opens at its rim with outward-drifting puffs instead of a uniform fade, so it clears before S08 (owner: no lingering). Where FX-CRASH (10.20) overlaps the dome, the overlapping body layer is reduced first so the foe stays visible through the peak.
- **Check:** QA-VIS-01; QA-VFX-04

## 07 Game Design and Combat\Development Studies\Analytics and live operations

### L07a-0031 · —
- **Path:** `07 Game Design and Combat\Development Studies\Analytics and live operations\Acquisition quality beyond raw joins.md`
- **Gist:** Judge acquisition by the first playable experience and return behaviour, not raw joins; keep marketing honest to real content.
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
- **How:** Reason: NA-GAMEPLAY — balance analysis; the ultimate's damage values are copied, not tuned (C7).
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
- **How:** Reason: NA-GAMEPLAY — telemetry integrity; the cut's one accepted outcome (server damage at 9.30) is already server-owned in the brief.
- **Check:** —

### L07a-0037 · —
- **Path:** `07 Game Design and Combat\Development Studies\Analytics and live operations\Dashboards organized around decisions.md`
- **Gist:** Dashboards group measures around one decision, with owners, definitions and an action per panel.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — live-ops dashboard design; no metric is produced by this cut.
- **Check:** —

### L07a-0038 · —
- **Path:** `07 Game Design and Combat\Development Studies\Analytics and live operations\Data minimization in gameplay analytics.md`
- **Gist:** Collect only fields that serve a decision; avoid free text and identifiers; keep diagnostics separate.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — analytics data contract; nothing is collected by the cut.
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
- **Gist:** Event names are an interface: fixed meaning, units and fields, with breaks annotated when meaning changes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — analytics schema; unrelated to the cut's event table (brief §8.3), which is presentation timing.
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
- **Gist:** Annotate releases with revision, config and asset timing; choose observation windows fitting the question.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — post-release analytics; the build log (06) records 324's own changes.
- **Check:** —

## 12 Audio and Voice\Development Studies\Audio

### L07a-0049 · global
- **Path:** `12 Audio and Voice\Development Studies\Audio\Audio permissions and fallback assets.md`
- **Gist:** Keep an audio manifest (event, id, owner, permission, fallback); a missing or unpermitted sound must fall back to silence without blocking the action.
- **Verdict:** CONSTRAINT
- **Applies to:** C5 §2 (bank inventory, named gaps); `CinemaCues264.Q.Beast324`; R-D4 preload; QA-AUD-01; QA-CON-05
- **How:** Every cue id comes from the existing `B` bank or a `HeroVO_BattleBeast_*` attribute (no upload, brief rule 1.2-3); C5's three named gaps (`nil`) play silence. A failed preload of any id must not delay the 9.30 damage or hold the black beyond 1.00 s. C5's 36-sound table is the manifest this note asks for.
- **Check:** QA-AUD-01; QA-CON-05

### L07a-0050 · global
- **Path:** `12 Audio and Voice\Development Studies\Audio\Audio review evidence and listening notes.md`
- **Gist:** A listening finding names event, listener position, competing sounds, device and the missed information, with build revision; compare mixes blind with scene and volume fixed.
- **Verdict:** APPLIED
- **Applies to:** C5 §6 (listening pass); C8 evidence pack; QA-AUD-04
- **How:** The listening pass records per row: event (e.g. `clash` 9.00, `blow` 9.30, `roar` 13.30), shot, device (headphones, phone speaker), volume and what was missed. The key blind question: can a listener tell which of the two hits is the decisive one without the picture? That validates C5 law 6 (the second hit lower, deeper, out of silence).
- **Check:** QA-AUD-04; QA-VIS-04

### L07a-0051 · S00, global
- **Path:** `12 Audio and Voice\Development Studies\Audio\Cold audio starts and loading priorities.md`
- **Gist:** First use reveals load delays; preload the selected slice, label cold and warm tests, and never let audio readiness delay authority or lock input.
- **Verdict:** APPLIED
- **Applies to:** S00; sting 0.05; R-D4; `BeastDirector324` preload; QA-AUD-04; QA-LIF-04
- **How:** The sting at 0.05 is the cold-start risk: C5's R-D4 preloads the `Cues.Beast324` and `Cues.Beast324Thragg` ids at module load, not the whole roster. C8 runs one cold run (fresh session) and one warm run, labelled separately, and checks each one-shot starts within one frame of its event (QA-AUD-04); a cue more than 0.25 s late is skipped, not played late.
- **Check:** QA-AUD-04; QA-LIF-04

### L07a-0052 · B4, B5, B8, B9
- **Path:** `12 Audio and Voice\Development Studies\Audio\Ducking with explicit ownership.md`
- **Gist:** Ducks are owned, named requests combined deterministically on top of the player's volume; several scripts restoring remembered values corrupt the mix.
- **Verdict:** APPLIED
- **Applies to:** C5 §10.2; hush [9.18, 9.30); VO dip 0.7; R-D8 EQ; `CinemaAudio264`; QA-AUD-03; QA-ACC-08
- **How:** All gain changes are functions of t inside `CinemaAudio264` (bed levels, the hush before `blow`, the 0.7 sfx dip under a line), so nothing "restores" a captured value. The optional R-D8 EqualizerSoundEffect is owned by the audio folder and removed at 8.75, so an interrupt at 8.6 cannot leave it on. Player volume, including mute, is never written.
- **Check:** QA-AUD-03; QA-ACC-08; QA-LIF-03

### L07a-0053 · S01, S02, S03
- **Path:** `12 Audio and Voice\Development Studies\Audio\Environmental transitions without mix jumps.md`
- **Gist:** Ambience changes should be layered transitions sized to the space, with processing scoped to the right group and nothing left stacked afterwards.
- **Verdict:** APPLIED
- **Applies to:** C5 §1.5, §3.2 (perspective per shot); S01→S02 and S02→S03 cuts; R-D8
- **How:** The wind swaps perspective only at the two big listener jumps (floor to sky at 2.60, sky to floor at 4.40) with a 0.05 s crossfade; every other cut runs the wind as one row. R-D8's muffling applies to `CinemaSfx264` only, not `CinemaVoice264`, so a line is never muffled.
- **Check:** QA-AUD-04

### L07a-0054 · —
- **Path:** `12 Audio and Voice\Development Studies\Audio\INDEX.md`
- **Gist:** Index of eighteen audio production studies.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation; the studies in this batch are entered individually, the others belong to the 323 set.
- **Check:** —

### L07a-0055 · global
- **Path:** `12 Audio and Voice\Development Studies\Audio\Legacy and modular audio migration boundaries.md`
- **Gist:** Audio migration is a compatibility task with a parity sheet and a reversible path, driven by a needed capability, not by API age.
- **Verdict:** CONSTRAINT
- **Applies to:** `CinemaAudio264` (unchanged); C5 §1.4; R-D8
- **How:** `CinemaAudio264` and its legacy Sound/SoundGroup path are not in brief §9.1's modify list and stay as they are; 324 adds a data table only. R-D8, if adopted, uses a legacy `EqualizerSoundEffect` on the existing group rather than introducing modular audio objects for one cut.
- **Check:** QA-CON-04

### L07a-0056 · global
- **Path:** `12 Audio and Voice\Development Studies\Audio\Loop lifecycle and cancellation.md`
- **Gist:** Loops need explicit states and one owner; stale startup callbacks must not resume them; cleanup must finish even if a fade is cut off; count objects after settling.
- **Verdict:** APPLIED
- **Applies to:** C5 beds (wind, rush, `drone`, roar bed); `CinemaAudio264` Destroy; R-D6; QA-LIF-02; QA-LIF-03; QA-LIF-04
- **How:** Every bed is a level function of t that ends by `stop = "restore"` (17.80); `Destroy` at 18.00 removes the folder. Interrupts at 1.0, 6.5, 8.99, 9.31 and 13.0 must leave zero Sounds from our folder in SoundService (QA-LIF-03), and two consecutive runs must give identical counts (QA-LIF-04).
- **Check:** QA-LIF-02; QA-LIF-03; QA-LIF-04

### L07a-0057 · B1, B3, B6, B7
- **Path:** `12 Audio and Voice\Development Studies\Audio\Material response sound families.md`
- **Gist:** A contact sound has a stable attack identity plus a smaller surface layer; debris stays quieter than the confirming cue; never imply destruction that is not shown.
- **Verdict:** APPLIED
- **Applies to:** K-01 (`sledge`, `dirt`); maceRelease (`clang`); FX-LAUNCH (`rock`, `dirt`); FX-PILLAR (`statue` 9.85); K-07 (`body`, `rock`); C5 §7
- **How:** Battle Beast's weight signature (`dragonStep`) stays constant across K-01, K-03, K-08 and the rim steps while the surface layer is sand (`dirt`). Stone layers (`statue`, `rock`) play only where stone visibly breaks: the column split row must match FX-PILLAR's frame (⟂C4, 9.85). Debris rows sit below the K-06 stack.
- **Check:** QA-AUD-04; QA-VIS-02

### L07a-0058 · K-05, K-06, B8
- **Path:** `12 Audio and Voice\Development Studies\Audio\Mono speaker cue recognition.md`
- **Gist:** Cues that rely on stereo width or sub-bass vanish on phones; give each key cue a midrange onset or rhythm and test on real speakers in noise.
- **Verdict:** APPLIED
- **Applies to:** C5 §5 (the two hits), §6 (roar); `punch3`; `cracky`; `deepBoom`; QA-AUD-04
- **How:** Both hits must keep a midrange transient (`punch3`, `cracky` at 9.00; the punch layer of the K-06 stack at 9.30), because the `boomDeep`/`sub` weight disappears on a phone. The roar keeps its midrange `roar` layer above `roarBig`. The listening pass includes a phone speaker at a recorded volume; a desktop mono downmix is labelled "simulated".
- **Check:** QA-AUD-04

### L07a-0059 · global
- **Path:** `12 Audio and Voice\Development Studies\Audio\Music state transitions and recovery.md`
- **Gist:** Music follows a few owned game states, with requested state kept apart from loaded state and quiet fallbacks on failure.
- **Verdict:** REFERENCE
- **Applies to:** C5 §9 (music is a named gap); `BeastDirector324`; QA-LIF-02
- **How:** There is no score in 324 (C5 §9). If stems are added later they live inside `CinemaAudio264`'s folder and end on `restore`, and match music is never stopped or restarted by our director. A failed stem load gives silence, never a retry loop.
- **Check:** QA-LIF-02

### L07a-0060 · global
- **Path:** `12 Audio and Voice\Development Studies\Audio\Player volume settings and safe defaults.md`
- **Gist:** A cinematic mix must never overwrite player volume preferences; muted stays muted; critical information also needs a visual channel.
- **Verdict:** CONSTRAINT
- **Applies to:** C5 law 8; `CinemaAudio264`; subtitles; QA-ACC-05; QA-ACC-08
- **How:** Nothing in the 324 modules writes a volume setting; with the game muted the cut runs without error and captions keep their timing (QA-ACC-08). The decisive information (K-06 wins) is fully visual, so the cut reads with sound off.
- **Check:** QA-ACC-08; QA-ACC-05

### L07a-0061 · global
- **Path:** `12 Audio and Voice\Development Studies\Audio\Routing ownership and duplicate playback.md`
- **Gist:** Duplicates come from two owners (prediction and confirmation, or legacy and modular); late observers get active loop state, never historical startup sounds.
- **Verdict:** APPLIED
- **Applies to:** C5 law 2; R-D3; R-D7; `CinematicActors104` (strips Sounds); QA-AUD-04; QA-NET-02
- **How:** Already adopted by C5: `CinemaAudio264` is the only source, the doubles carry no Sounds and no other 324 module creates one. A late client skips one-shots more than 0.25 s old, so a start at 9.2 does not replay the 9.00 clash. C8 counts one-shot starts per participant (C5's 94) to catch a double.
- **Check:** QA-AUD-04; QA-NET-02

### L07a-0062 · global
- **Path:** `12 Audio and Voice\Development Studies\Audio\Spatial warnings and listener perspective.md`
- **Gist:** Choose each sound's reference frame deliberately; in a cutscene decide whether the listener follows the shot, without revealing hidden opponents.
- **Verdict:** APPLIED
- **Applies to:** C5 §1.3 (two-dimensional, participants only), §3.2 (perspective per shot); QA-NET-01
- **How:** The cut's audio is two-dimensional and follows the shot (distance shown only by level and speed), heard by participants only; bystanders hear nothing (QA-NET-01). Match sounds are untouched, so the cut gives no positional information about other players.
- **Check:** QA-NET-01

### L07a-0063 · B3, B8
- **Path:** `12 Audio and Voice\Development Studies\Audio\Variation without changing threat meaning.md`
- **Gist:** Variation may change texture but must keep each cue's invariant signature; record selection order so runs are reproducible.
- **Verdict:** APPLIED
- **Applies to:** C5 §7 (`each` rows on `sprintPlants` and `steps`); K-03; K-09…K-11; QA-LIF-04
- **How:** Only repeated footfalls vary (the `each` ±4.8 % pitch spread over the sprint plants and three rim steps); the clash, the blow and the roar are fixed ids at fixed speeds every run. If the spread is random it should be seeded per run so two runs sound and count the same (QA-LIF-04).
- **Check:** QA-LIF-04; QA-AUD-04

## 07 Game Design and Combat\Development Studies\Combat design

### L07a-0064 · K-05, K-06, B5
- **Path:** `07 Game Design and Combat\Development Studies\Combat design\Attack timelines as an evidence table.md`
- **Gist:** Keep input, visible anticipation, active threat, confirmed hit and recovery as separate rows per observer; never treat a dramatic contact frame as proof of a valid hit.
- **Verdict:** APPLIED
- **Applies to:** K-05; K-06; DamageAt 9.30; C3 phase tables; C8 §1; QA-DMG-01; QA-CON-02
- **How:** C8's contact evidence keeps three rows per hit: the double's visible contact (K-05 at τ 7.0875, K-06 at τ 7.3375), the real-t event (9.00, 9.30) and the server's accepted damage (Play summary `hp` time in [9.30, 9.45]). Frame counts are all on the 60 fps grid (the 4-frame hold = 0.0667 s), never imported from another game's rate.
- **Check:** QA-DMG-01; QA-CON-02; QA-ANI-10

### L07a-0065 · —
- **Path:** `07 Game Design and Combat\Development Studies\Combat design\Block and parry outcome vocabulary.md`
- **Gist:** Defensive actions need distinct readable outcomes for early, late, wrong-facing and successful blocks, kept apart from damage and movement rules.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — block and parry rules; the foe in the cut has no defensive input (the guard opening at 9.00–9.30 is authored).
- **Check:** —

### L07a-0066 · —
- **Path:** `07 Game Design and Combat\Development Studies\Combat design\Control denial audit for regular attacks.md`
- **Gist:** Audit X/C/V and basics by what the defender can actually do, since slows, forced facing or input blocks can deny control without a stun flag.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — regular-attack control audit; WORTHY ADVERSARY is Battle Beast's G, the one move allowed to deny control.
- **Check:** —

### L07a-0067 · —
- **Path:** `07 Game Design and Combat\Development Studies\Combat design\Cooldown clarity after rejected actions.md`
- **Gist:** Separate requested, accepted and completed activations so cooldowns and G meters reflect the authoritative decision.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — meter and cooldown state is server-owned; the director's fallback (brief §9.7) already keeps the 9.30 damage readable if setup fails.
- **Check:** —

### L07a-0068 · S02, S05
- **Path:** `07 Game Design and Combat\Development Studies\Combat design\Cosmetic parity in competitive readability.md`
- **Gist:** Costumes can hide facing, startup poses or reach; review real renders at distance against varied backgrounds.
- **Verdict:** REFERENCE
- **Applies to:** S02; S05; C3 §1 (costume kept); QA-ANI-12; QA-VIS-02
- **How:** The foe keeps any costume (brief §3.3), so S02's sun-backed silhouette and S05's medium-wide must still show his facing and his fist with a long cape or a dark suit. C8 Play session A uses one caped target and one bulky target; a cape crossing the K-05 fists in the S04b profile is flagged in QA-VIS-02.
- **Check:** QA-VIS-02; QA-ANI-12

### L07a-0069 · —
- **Path:** `07 Game Design and Combat\Development Studies\Combat design\Damage-over-time attribution and interruption.md`
- **Gist:** Damage-over-time needs explicit attribution, stacking and cleanup across death, respawn and round end.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — the cut has one instant damage event at 9.30 and no lingering effect.
- **Check:** —

### L07a-0070 · global, B9
- **Path:** `07 Game Design and Combat\Development Studies\Combat design\G initiation and victim participation.md`
- **Gist:** A cinematic G must make capture and outcome understandable to the victim, define restoration, and treat the first ordinary action afterwards as part of its quality.
- **Verdict:** APPLIED
- **Applies to:** brief §3.3 (the actual target); `BeastDirector324` restore; S09 end cover 17.50–18.00; QA-LIF-02; QA-LIF-03; QA-DMG-01
- **How:** The victim sees his own double take K-06, which is why the opponent is the real target. Restoration under black at 17.80 must return camera, HUD and the victim's control cleanly, and C8's Play checklist adds one ordinary move by both players right after 18.00. Interrupts (victim leaves, caster resets) restore fully with damage counted once.
- **Check:** QA-LIF-02; QA-LIF-03; QA-DMG-01

### L07a-0071 · —
- **Path:** `07 Game Design and Combat\Development Studies\Combat design\Grapple eligibility as a readable contract.md`
- **Gist:** The white aim-assist circle must match real grapple eligibility for range, obstruction and state.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — grapple targeting for Spider-Man and Batman; no grapple in this cut.
- **Check:** —

### L07a-0072 · K-06
- **Path:** `07 Game Design and Combat\Development Studies\Combat design\Hit geometry and visible attack promises.md`
- **Gist:** The visible footprint of an attack is a promise; capes and accessories are not reliable body boundaries; review at normal speed then frame by frame.
- **Verdict:** APPLIED
- **Applies to:** K-06 witness (foe Torso (0, 0.4, −0.5)); K-05 (knuckles); C3 §4; QA-ANI-10; QA-ANI-12
- **How:** K-06 lands on the torso point, never on a cape, collar or armour accessory, so the blow reads on the body at every scale; K-05 is knuckle to knuckle within 0.2. The S05 review is done at normal speed first, then at c−1, c and c+6 frames (QA-VIS-02).
- **Check:** QA-ANI-10; QA-VIS-02

### L07a-0073 · K-05, K-06, B5
- **Path:** `07 Game Design and Combat\Development Studies\Combat design\Hit stop without hidden gameplay locks.md`
- **Gist:** Define what a hit-stop pauses (a visual layer, an attacker, a victim, the simulation); punch comes from short beats, pose contrast, sound and camera accents, never hidden locks.
- **Verdict:** APPLIED
- **Applies to:** brief §8.2 holds (9.00 hold 3, 9.30 hold 4); `C.Tau`; C1 S05 shake; C5 §1.5; QA-ANI-19; QA-FPS-02; QA-CAM-08
- **How:** The two holds stop τ only: bodies, body-space FX and τ-clocked emitters freeze; sound, shake and the flash run on real t, and gameplay is untouched (server owns the 9.30 damage). Shake must not hide the contact: C1 caps S05 aim at 1.5°/frame. QA-ANI-19 proves no body moves during the holds.
- **Check:** QA-ANI-19; QA-FPS-02; QA-CAM-02

### L07a-0074 · —
- **Path:** `07 Game Design and Combat\Development Studies\Combat design\INDEX.md`
- **Gist:** Index of eighteen combat-design production questions with the G-only control rule.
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

### L07a-0076 · —
- **Path:** `07 Game Design and Combat\Development Studies\Combat design\Projectile cover and line-of-sight rules.md`
- **Gist:** Aim ray, visible projectile and damage query should express one coherent cover rule.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — projectile collision; the cut has no projectile.
- **Check:** —

### L07a-0077 · —
- **Path:** `07 Game Design and Combat\Development Studies\Combat design\Recovery windows that remain actionable.md`
- **Gist:** Recovery must leave a perceivable, reachable opening; judge it by spacing, facing and the defender's startup.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — gameplay recovery tuning; post-cut control return is covered by L07a-0070.
- **Check:** —

### L07a-0078 · K-05, K-06
- **Path:** `07 Game Design and Combat\Development Studies\Combat design\Simultaneous attacks and trade expectations.md`
- **Gist:** Apparent trades need an explicit outcome rule, and presentation must make that rule understandable; a hit reaction is not proof the other action was cancelled.
- **Verdict:** APPLIED
- **Applies to:** K-05 (no damage); K-06 (decides); C3 §2 (K-05 recoil, guard opening); C5 §5; QA-ANI-18
- **How:** K-05 is a visible trade that deals nothing, so the picture must say "even, then broken": at 9.00 both fists stop on K, then the foe's arm is driven back and wide while Battle Beast's right arm whips through. Sound escalates (BOOM, dry beat, deeper BAM) so the second contact reads as the decision. Reactions start at or after contact (QA-ANI-18).
- **Check:** QA-ANI-18; QA-VIS-02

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
- **Gist:** The daily shop needs a server rotation id and catalogue version revalidated at purchase.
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
- **How:** Reason: NA-GAMEPLAY — profile loading; the cut's own failure path is the stand-in and fallback design (QA-LIF-06).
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
- **How:** Reason: NA-GAMEPLAY — persistence schema; `BeastData324`'s `version = 324` is a spec field, not a profile.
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
- **Applies to:** `CameraLease324`; `Cinematic101Active`; `BeastDirector324` restore; QA-LIF-05
- **How:** The same fencing rule applies to the camera: our restore checks that `CameraLease324` still holds our token before touching the camera, so a newer cutscene or a respawn that took the camera is never overwritten. QA-LIF-05's foreign-lease case is the analogue of this note's delayed-writer test.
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
- **How:** Reason: NA-GAMEPLAY — shop presentation; the cut keeps the foe's costume but sells no cosmetic (see L07a-0068).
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
- **Gist:** Index of nineteen economy and progression questions.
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
- **Gist:** Record of the 2026-10-15 expansion: 364 studies across 20 disciplines, the specialist team, counts and validation limits.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — expansion bookkeeping; its useful content lives in the individual studies and profiles ledgered here and in 07b.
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
- **Gist:** A change record keeps the observed problem, what stays fixed, the evidence for acceptance and the actual result, so experiments never pose as current design.
- **Verdict:** REFERENCE
- **Applies to:** `06 Build log` (brief §12); 04 Reconciliation; open questions
- **How:** Each build-log row (date, step, id, before, after, reason) also names which locked item it touches (rate map, DamageAt 9.30, screen direction) and the evidence that justified it. This ledger's proposals are written "Proposal for Cn" so reconciliation can accept or reject them without treating them as decisions.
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
- **Gist:** Index of nineteen game-design questions.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation for a gameplay discipline.
- **Check:** —

### L07a-0121 · —
- **Path:** `07 Game Design and Combat\Development Studies\Game design\Late join expectations and fair starts.md`
- **Gist:** Late entrants need context and fair reward expectations, and must not spawn into an ongoing G.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — match entry; the cut's own late-client case is QA-NET-02 (L07a-0012).
- **Check:** —

### L07a-0122 · —
- **Path:** `07 Game Design and Combat\Development Studies\Game design\Map and mode compatibility questions.md`
- **Gist:** Judge map fit by encounter structure, routes and vantage costs for each mode.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — arena layout for play; the cut uses its own staged set at O324.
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
- **Gist:** A prototype answers one risky question, with support, reject and inconclusive outcomes written down first.
- **Verdict:** REFERENCE
- **Applies to:** brief §9.9 build order; slice 1 (camera-only pass with mannequins); C1; QA-CAM-06
- **How:** Slice 1 is this kind of prototype: its one question is "do geography and screen direction read?" (QA-CAM-06, the splash composition QA-CAM-10). Write the reject criterion before running it (e.g. the S04 lens cannot reach pitch ≥ 25° without clipping the SW column), so a failed mannequin pass changes the camera before any animation is authored.
- **Check:** QA-CAM-06; QA-CAM-10

### L07a-0129 · K-05, K-06, global
- **Path:** `07 Game Design and Combat\Development Studies\Game design\Roster slices for useful playtests.md`
- **Gist:** Test with a small roster slice chosen at interaction extremes (reach, size, mobility, silhouette), each with a stated risk.
- **Verdict:** APPLIED
- **Applies to:** C3 §5 (target scales); C8 Play session A; QA-ANI-10; QA-ANI-12; QA-CAM-05
- **How:** The target slice for C8: Thragg (the canonical flier, R-D5 cue table), a small target (0.8), a large one (2.0, plus the 2.3–2.65 report), a caped hero, a bulky armoured hero and a bot. Each covers a named risk: K-05/K-06 reach, cape interpenetration, S04 framing, Thragg-only audio. The cosmetic version is recorded with each result.
- **Check:** QA-ANI-10; QA-ANI-12; QA-CAM-05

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
- **Gist:** Index of the 364-study development library by discipline and specialist.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — library navigation; the disciplines are ledgered note by note.
- **Check:** —

## 08 Scripting and APIs\Development Studies\Luau architecture

### L07a-0135 · global
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\Boot order without require cycles.md`
- **Gist:** Separate construction from activation, draw the real require graph, and give startup explicit idempotent states so listeners never see half-built state.
- **Verdict:** REFERENCE
- **Applies to:** C7 §2 (composer purity), §5 (`BeastDirector324.new` vs first `Update`); `BeastData324` load; QA-CON-05; QA-LIF-01
- **How:** The composer copy only requires its data module and touches the DataModel only in Load/Bind (C7 §2); `BeastDirector324.new()` builds and validates, the first `Update` starts the clock. No 324 module requires `UltimateClient101` or the director back, so the new `V132N.BattleBeast` line cannot create a cycle.
- **Check:** QA-CON-05; QA-LIF-01

### L07a-0136 · —
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\Bounded work queues for expensive operations.md`
- **Gist:** Put bursty expensive server jobs behind queues with explicit concurrency, freshness and overload behaviour.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — server job scheduling (paths, costumes, saves); the cut runs one per-frame update per participant.
- **Check:** —

### L07a-0137 · S00, global
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\Cancellation tokens across yielding operations.md`
- **Gist:** Capture a generation and cancellation token; after every yield recheck both before committing; cancellation is not failure.
- **Verdict:** APPLIED
- **Applies to:** `BeastDirector324` (preload, readiness hold ≤ 1.00 s, stage bind); QA-LIF-03; QA-LIF-06
- **How:** The director's only yields are the preload and the readiness wait in S00. After each, it checks it is still the live director and both doubles still exist before building the stage or taking the camera; an interrupt at 1.0 (inside the readiness window) then restores cleanly with no late stage build. A cancelled run logs "cancelled", not a setup error, so it does not trigger the fallback.
- **Check:** QA-LIF-03; QA-LIF-06

### L07a-0138 · global, FX-LAUNCH
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\Deterministic randomness for reproducible investigations.md`
- **Gist:** Inject random sources, seed them per investigation and keep separate streams per responsibility so a new cosmetic draw does not shift other results.
- **Verdict:** APPLIED
- **Applies to:** `BeastFX324` (torn-rock and slab tracks, jitter); `CinemaAudio264` `each` spread; QA-FPS-03; QA-LIF-04
- **How:** Every random value in the cut (rock trajectories in FX-LAUNCH, particle spread seeds, the ±4.8 % step pitch) comes from a `Random.new(seed)` fixed in the spec, one stream per family, so the torn rocks hang in the same place every run and random-order sampling equals the forward pass (QA-FPS-03). Proposal for C7: name the seeds in `BeastData324.fx`.
- **Check:** QA-FPS-03; QA-LIF-04

### L07a-0139 · global
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\Error boundaries that preserve useful failure information.md`
- **Gist:** A pcall is not a recovery policy: wrap small fallible steps, return structured reasons, and enter a coherent degraded state.
- **Verdict:** APPLIED
- **Applies to:** brief §9.7 fallback; `BeastDirector324` reason codes (C7 §5); QA-LIF-06; QA-LIF-07; QA-CON-02
- **How:** The boundary sits around spec validation and stage setup only, not the whole `Update`: a validation failure or setup error picks the minimal safe version (black fade, letterbox, fixed wide camera, the two doubles performing K-06) on the same clock, with a reason code in Output. A second failure restores and exits. A missing `Beast324Assets` is not an error: stand-ins (QA-LIF-06).
- **Check:** QA-LIF-06; QA-CON-02

### L07a-0140 · global
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\Event subscriptions with explicit ownership.md`
- **Gist:** Make every connection idempotent and paired with removal; count connections after teardown rather than trusting a quiet output.
- **Verdict:** APPLIED
- **Applies to:** `BeastDirector324` (render-step binding, character-removing hooks, lease watcher); `BeastFX324`; QA-LIF-02; QA-LIF-04
- **How:** The director owns a single list of connections (render step, the target's and caster's removal, the lease attribute watcher), all disconnected in `Destroy` and safe to disconnect twice. C8's teardown probe counts our connections and instances after each run: zero after `Destroy`, identical across two runs.
- **Check:** QA-LIF-02; QA-LIF-04

### L07a-0141 · global
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\Immutable move configuration and runtime state.md`
- **Gist:** Shared definitions must not store per-use state; apply multipliers once; nested tables need deliberate ownership.
- **Verdict:** APPLIED
- **Applies to:** `BeastData324` (read-only at runtime); `UltimateConfig101` `-- 324v` block; QA-CON-01; QA-LIF-04
- **How:** The composer reads the spec and never writes it (runtime state such as latched flashes and emitter handles lives on the director instance), so the second run is identical to the first. The config block states Duration 18.0 and DamageAt 9.30 once; no other layer scales them (CooldownScale214 touches cooldowns only).
- **Check:** QA-CON-01; QA-LIF-04

### L07a-0142 · —
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\INDEX.md`
- **Gist:** Index of twenty Luau architecture studies grouped by boundary, lifetime, policy and cost.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation; the studies are entered individually.
- **Check:** —

### L07a-0143 · global
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\Lifecycle scopes for characters rounds and effects.md`
- **Gist:** Give temporary resources a scope matching their real lifetime; closing it is repeatable and stops queued callbacks; old timers must not release new owners' leases.
- **Verdict:** APPLIED
- **Applies to:** `BeastDirector324` scope (stage, doubles, FX, audio, watchdog 18 + 4 s); `CameraLease324`; QA-LIF-03; QA-LIF-05
- **How:** One director instance is the scope: the stage at O324, both doubles, `BeastFX324`, the audio folder and the watchdog all register with it. The watchdog (22 s) fires only if its scope is still live, so a finished run cannot restore over the next ultimate's camera. Interrupts at 1.0/6.5/8.99/9.31/13.0 close the scope once.
- **Check:** QA-LIF-03; QA-LIF-05

### L07a-0144 · global
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\Profiling by production decision rather than whole script.md`
- **Gist:** Put named measurement boundaries around decisions, capture repeatable scenes, and inspect the worst frames, not script totals.
- **Verdict:** APPLIED
- **Applies to:** brief §9.8 budgets; QA-PERF-01; C8 (top eight frames); `BeastChoreography324`; `BeastFX324`
- **How:** QA-PERF-01 times composer, stage update, FX and director separately per frame and lists the eight worst frames with t (323's 3.39 ms lease-check frame was found this way). The scene is fixed (same target, scale 1.0, same quality); Edit numbers are labelled "Edit proxy" and the Play summary is binding.
- **Check:** QA-PERF-01

### L07a-0145 · global
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\Pure policy functions for roster and reward rules.md`
- **Gist:** Decisions computed from a captured input snapshot, without reading the world mid-decision, are reproducible and testable.
- **Verdict:** APPLIED
- **Applies to:** `BeastChoreography324` (`C.Tau`, `C.Spider(τ)`, `C.Target(τ)`, `C.Camera(τ, t)`); QA-FPS-01; QA-FPS-03
- **How:** The composer is a pure function of (t, τ, bound scale facts): the same t always yields the same poses, camera and FX state, which is what lets QA-FPS-03 sample frames in random order and match the forward pass, and QA-FPS-01 compare 30/60/144 Hz patterns. Scale facts are captured once at bind.
- **Check:** QA-FPS-03; QA-FPS-01

### L07a-0146 · K-06
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\Result events after authoritative mutation.md`
- **Gist:** Publish a resolved outcome after the authoritative change; presentation consumers must not recompute whether a hit happened.
- **Verdict:** REFERENCE
- **Applies to:** K-06; DamageAt 9.30; `UltimateService101` (unchanged); QA-DMG-01
- **How:** The cut's K-06 is timed presentation, not a consumer of a hit result; the server applies the one damage event at 9.30 on its own clock. So the cut never reads health to decide what to show, and a protected or already-defeated target still sees the same scene.
- **Check:** QA-DMG-01

### L07a-0147 · global
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\Tag-driven components with validated contracts.md`
- **Gist:** A tag or role label does not prove an object is ready; validate the contract and reject incomplete candidates with a focused diagnostic.
- **Verdict:** APPLIED
- **Applies to:** `BeastStage324` (Offset/Role attributes on `Beast324Assets`); C7 §3, §7; QA-LIF-06
- **How:** At bind the stage checks each role it needs (ruins groups, `BB281_PillarCrack` intact and cracked, crater set, slabs, debris) for the expected parts and attributes; a missing or malformed piece is reported by name and replaced by its stand-in, rather than erroring mid-scene at the 9.85 column swap.
- **Check:** QA-LIF-06

### L07a-0148 · global
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\Test seams that exercise policy without cloning the game.md`
- **Gist:** Inject only the dependencies the system needs (clock, actor lookup), test observable results, and keep evidence labels per layer.
- **Verdict:** APPLIED
- **Applies to:** `BeastUltPreview324`; `ActorsShim324`; `QA324`; C8 §2
- **How:** The harness drives the real composer and director with an injected t and an actors shim, not a second implementation; probes assert observable results (joint angles, plant drift, camera steps, emitter TimeScale), never that a helper was called. Results are labelled static / Edit harness / Play.
- **Check:** QA-FPS-02; QA-ANI-05

### L07a-0149 · global
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\Typed records for actors moves and outcomes.md`
- **Gist:** Model actors by identity and rig generation, not as Players; bots, replaced bots and cinematic rigs need explicit variants.
- **Verdict:** REFERENCE
- **Applies to:** `BeastDirector324` payload `{caster, target, id}`; `CinematicActors104`; C3 §1; QA-LIF-03
- **How:** The target can be a bot with no Player and the double is a cinematic rig, so the director keys everything on the payload's model references and the doubles, never on `Players:GetPlayerFromCharacter(target)` being non-nil. A missing target rig at bind is a named reason (fallback), not a nil error at K-06.
- **Check:** QA-LIF-03; QA-LIF-06

### L07a-0150 · global
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\Versioned schemas for shared payloads.md`
- **Gist:** Schemas name required fields, units and versions; absent optional fields must have safe meanings; keep fixtures for rejected versions.
- **Verdict:** APPLIED
- **Applies to:** `BeastData324` (`version = 324`, `contact = 7.3375`, `timeRate`, `events.holds`, `clock`); C7 §6; C8 H26; QA-CON-02
- **How:** The spec declares its units (real t for `timeRate`, cuts and audio; τ for body data; frames for holds), and the validator rejects the C8 H26 mutations (contact ≠ τ of DamageAt, hold of 2 frames, a shifted ramp, S04 `clock = "tau"`). An absent `clock` means `"tau"`, the safe default.
- **Check:** QA-CON-02; QA-CAM-11

### L07a-0151 · —
- **Path:** `08 Scripting and APIs\Development Studies\Luau architecture\When parallel Luau is worth the coordination cost.md`
- **Gist:** Parallel Luau suits independent snapshot calculations, only after a measured serial bottleneck.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — the composer's 0.25 ms budget needs no Actors; nothing in the cut justifies parallel execution.
- **Check:** —

## 05 Models and Materials\Development Studies\Modeling and materials

### L07a-0152 · global
- **Path:** `05 Models and Materials\Development Studies\Modeling and materials\Asset acceptance when documentation and previews disagree.md`
- **Gist:** Record documentation conflicts and push one representative asset through the real pipeline before scaling; keep acceptance records.
- **Verdict:** REFERENCE
- **Applies to:** C7 §7 (asset copy); `Beast324Assets`; G1; QA-LIF-06
- **How:** G1 copies one representative group first (a column with its cap) from `BattleBeast281Assets`, checks placement against the 281 manifest in A, then copies the rest. The acceptance record lists source group, part count, sizes and the tested view (S03 wide).
- **Check:** QA-VIS-03

### L07a-0153 · —
- **Path:** `05 Models and Materials\Development Studies\Modeling and materials\Atlas grouping and material splits as a production tradeoff.md`
- **Gist:** Group texture atlases by behaviour and reuse, not by every colour patch.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — texture authoring for new assets; the cut reuses the 281 set unchanged.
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

### L07a-0156 · S01, S03, S04
- **Path:** `05 Models and Materials\Development Studies\Modeling and materials\Collision proxies that respect visible openings.md`
- **Gist:** Collision is only an approximation of the visible mesh; evaluate passages by their real shape, and never certify one from the other.
- **Verdict:** APPLIED
- **Applies to:** QA-CAM-04 (clearance); QA-ANI-13 (no limb in set meshes); NW lintel passage; C1 clearance plan; C3 §6
- **How:** Clearance probes must test against visual geometry (manifest bounds or mesh-accurate queries), not collision proxies: a coarse box on the NW lintel or a column could pass a lens or a limb that visibly clips. Battle Beast's sprint under the lintel (x = 0) and the S04 lens near the SW column are checked against visual bounds with the 0.6 / 0.3 margins.
- **Check:** QA-CAM-04; QA-ANI-13

### L07a-0157 · —
- **Path:** `05 Models and Materials\Development Studies\Modeling and materials\Dust over metal without turning everything metallic.md`
- **Gist:** Dusty metal needs coverage masks that agree across colour, roughness and metalness.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — PBR texture painting (Kahndaq context); the 281 materials are reused.
- **Check:** —

### L07a-0158 · —
- **Path:** `05 Models and Materials\Development Studies\Modeling and materials\INDEX.md`
- **Gist:** Index of eighteen modelling and materials questions.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation index.
- **Check:** —

### L07a-0159 · S02, S04, FX-SUN
- **Path:** `05 Models and Materials\Development Studies\Modeling and materials\Keeping lighting out of the base-color map.md`
- **Gist:** Light painted into a texture fights the scene light; rotate the light to expose baked illumination.
- **Verdict:** APPLIED
- **Applies to:** FX-SUN; the 281 sky (`BB281_Sky*`); G1 sun measurement; C4 §2; S02; S04; S09; QA-VIS-03
- **How:** The 281 sky has its sun glow baked into the texture, which is why the brief puts the real sun on that glow's azimuth (A −x, 27°) and G1 must hit it within 5°: otherwise the baked glow and FX-SUN show two suns. Proposal for C8: one QA-VIS still per sun-facing shot (S02, S04, S09) checks the baked glow sits behind FX-SUN, not beside it.
- **Check:** QA-VIS-03; QA-CAM-10

### L07a-0160 · —
- **Path:** `05 Models and Materials\Development Studies\Modeling and materials\Mirrored UVs and asymmetric normal details.md`
- **Gist:** Mirror UVs deliberately; asymmetric details and normal maps break when shared.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — UV authoring; no new asset.
- **Check:** —

### L07a-0161 · S06, S09
- **Path:** `05 Models and Materials\Development Studies\Modeling and materials\Modular joins without shading or texture discontinuities.md`
- **Gist:** Review modular kits assembled, under grazing light and at play height, so module seams do not show.
- **Verdict:** REFERENCE
- **Applies to:** S06 (high wide); S09 (low wide); `BeastStage324`; QA-VIS-03
- **How:** The 281 colosseum is segmented (tiers and arcade caps per segment). S06's high wide and S09's low wide under a 27° sun are grazing views where a bright seam per segment would read; the QA-VIS stills for those shots look for it, and a visible seam is solved by framing or grade, not by re-modelling.
- **Check:** QA-VIS-03

### L07a-0162 · global
- **Path:** `05 Models and Materials\Development Studies\Modeling and materials\Pivots and true dimensions through the importer.md`
- **Gist:** Treat source dimensions and pivots as a contract recorded as data; verify all three axes after import.
- **Verdict:** CONSTRAINT
- **Applies to:** C7 §7 (`truth.json` rule); `Beast324Assets` Offset convention; X crater; K-07; QA-ANI-07
- **How:** Rules/INDEX says Studio rescales and rotates FBX, so true sizes come from `truth.json`. For 324, the copied 281 props keep their imported sizes; G1 measures the crater meshes at X and the slabs in three axes against the manifest before C3's K-07 penetration (≤ 0.1) and C2's plant heights are trusted.
- **Check:** QA-ANI-07; QA-ANI-13

### L07a-0163 · —
- **Path:** `05 Models and Materials\Development Studies\Modeling and materials\Roughness variation at the scale of the material.md`
- **Gist:** Roughness detail should explain use and wear, judged under moving light.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — material authoring; no new material in 324.
- **Check:** —

### L07a-0164 · S04, S08a, FX-LAUNCH
- **Path:** `05 Models and Materials\Development Studies\Modeling and materials\Separating reversed faces from broken custom normals.md`
- **Gist:** Missing faces and odd shading are different defects; low cameras and orbits expose undersides the source preview never showed.
- **Verdict:** APPLIED
- **Applies to:** S04 (worm's-eye at y 1.5, orbit); S08a (inside the crater); `BB281_Slab1–8`; `BB281_Debris1–4`; `BB281_Crater`; QA-VIS-03
- **How:** S04 looks up at the torn rocks and slabs hanging in slow motion, so their undersides fill the frame; S08a looks out of the crater meshes from inside. Phase C checks those props from below for single-sided holes (the owner's backface rule) before the camera pass; a hole is fixed by rotating the piece or swapping a debris variant, not by an upload.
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
- **How:** Reason: NA-BLENDER — UV authoring; the set is reused as imported.
- **Check:** —

## 09 Physics and Networking\Development Studies\Networking

### L07a-0169 · global
- **Path:** `09 Physics and Networking\Development Studies\Networking\Actor generations prevent stale network actions.md`
- **Gist:** Account, roster slot and character incarnation are different identities; a cinematic may keep an old rig after the slot moves on.
- **Verdict:** REFERENCE
- **Applies to:** `BeastDirector324`; doubles (`CinematicActors104`); C8 Play session C (reset mid-scene); QA-LIF-03
- **How:** If the caster or victim resets mid-cut, the doubles keep playing or the director restores (C7's interrupt rule), but nothing binds to the new character; the restore under black targets whichever character is current at that moment. Session C checks this with a reset at about 13.0.
- **Check:** QA-LIF-03

### L07a-0170 · —
- **Path:** `09 Physics and Networking\Development Studies\Networking\Bandwidth budgets based on scene consequences.md`
- **Gist:** Budget bandwidth from the scene's streams and recipients, correctness first, with headroom for bursts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — network budgeting; the cut sends one start payload and adds no remotes (QA-CON-05).
- **Check:** —

### L07a-0171 · global, B4
- **Path:** `09 Physics and Networking\Development Studies\Networking\Clock domains for cooldowns deadlines and presentation.md`
- **Gist:** Keep server deadlines, local elapsed time and calendars apart; cinematics should derive phase from one start timestamp, with units on every field.
- **Verdict:** APPLIED
- **Applies to:** brief §8.1 clocks; `C.Tau`/`C.TauToReal`; `BeastDirector324` (real t from the start); QA-FPS-01; QA-FPS-02; QA-NET-02
- **How:** Real t is computed every frame from the scene's start time (never accumulated waits), and τ is derived from it through the rate map, so long frames or a late start land on the right phase. Units are explicit (real s, τ s, frames). The server's 9.30 damage runs on the server's clock; the client's display can differ by a frame, which QA-DMG-01 tolerates ([9.30, 9.45]).
- **Check:** QA-FPS-02; QA-NET-02; QA-DMG-01

### L07a-0172 · —
- **Path:** `09 Physics and Networking\Development Studies\Networking\INDEX.md`
- **Gist:** Index of the networking studies (commands, cross-client readability, synchronisation, measurement).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation; the relevant studies are entered individually.
- **Check:** —

### L07a-0173 · global
- **Path:** `09 Physics and Networking\Development Studies\Networking\Interest management by gameplay relevance.md`
- **Gist:** Scope presentation to the audience that can use it; clients entering mid-effect need the current phase or an effect that tolerates a missed start.
- **Verdict:** APPLIED
- **Applies to:** `UltimateClient101` (participants only); `BeastDirector324`; QA-NET-01; QA-NET-02
- **How:** Only the caster and the target build the scene; a bystander creates nothing (QA-NET-01), so the cut adds no jumble to other fights. A participant who starts late enters at the current shot and τ, with sustained beds and emitters at their current state and old one-shots skipped.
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
- **Gist:** Send only what the receiver needs; a direction, start time and effect id can drive a deterministic presentation.
- **Verdict:** REFERENCE
- **Applies to:** server payload `{caster, target, id}`; `BeastDirector324`; QA-CON-05
- **How:** The cut follows it already: the payload carries the two actors and the ultimate id, and everything else (timing, geometry, cues) comes from `BeastData324` on the client. No new remote or field is added (QA-CON-05).
- **Check:** QA-CON-05

### L07a-0177 · global
- **Path:** `09 Physics and Networking\Development Studies\Networking\Physics ownership and gameplay authority.md`
- **Gist:** Physics ownership is not gameplay authority; an assembly changed during an ultimate must have its intended policy restored.
- **Verdict:** REFERENCE
- **Applies to:** `CinematicActors104` (doubles are anchored clones); `BeastStage324` (hides other players); QA-LIF-02
- **How:** The cut moves only anchored client doubles at O324; the real characters' physics and ownership are not touched by 324 code. Whatever the stage hides (other players) or the director changes (camera) is restored exactly, and QA-LIF-02 compares the post-run state with the snapshot.
- **Check:** QA-LIF-02

### L07a-0178 · —
- **Path:** `09 Physics and Networking\Development Studies\Networking\Prediction that can be corrected without duplicate effects.md`
- **Gist:** Predict only reversible feedback and link it to the accepted or rejected command so confirmation never doubles it.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — client prediction; the cut starts only from the server's accepted payload.
- **Check:** —

### L07a-0179 · —
- **Path:** `09 Physics and Networking\Development Studies\Networking\Projectiles with separate visual and hit lifetimes.md`
- **Gist:** Server-side projectile queries with client visuals reconciled on confirmed termination.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — projectile networking; no projectile in the cut.
- **Check:** —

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
- **Gist:** Use unreliable channels only for replaceable samples; never for damage or cleanup.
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
- **How:** Reason: NA-GAMEPLAY — bot scheduling; a bot target's AI does not run inside the cut.
- **Check:** —

### L07a-0184 · —
- **Path:** `07 Game Design and Combat\Development Studies\NPC AI\An arena AI regression matrix across maps and lifecycles.md`
- **Gist:** Organise bot regressions by failure mechanism across maps, rigs and lifecycle events.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — bot QA; a bot is only one target case in C8 session A (see L07a-0129).
- **Check:** —

### L07a-0185 · —
- **Path:** `07 Game Design and Combat\Development Studies\NPC AI\Asynchronous path requests with stale-result rejection.md`
- **Gist:** Reject path results whose actor, map or goal generation is no longer current.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — pathfinding; no navigation in the cut.
- **Check:** —

### L07a-0186 · —
- **Path:** `07 Game Design and Combat\Development Studies\NPC AI\Blocked-route recovery that respects forward progress.md`
- **Gist:** React to blockages ahead on the current route with bounded, reasoned recovery.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — bot navigation; no navigation in the cut.
- **Check:** —

## Verdict counts

Entries: **186** (L07a-0001 … L07a-0186), one per path, in batch-file order; checked against `batch_07a.txt` at 50, 100, 134 and 186 (paths diffed line by line, no gaps, no repeats).

| Verdict | Count |
|---|---:|
| APPLIED | 38 |
| CONSTRAINT | 9 |
| REFERENCE | 21 |
| SUPERSEDED | 0 |
| NOT-APPLICABLE | 118 |
| **Total** | **186** |

NOT-APPLICABLE by reason: NA-GAMEPLAY 93, NA-RECORD 14, NA-BLENDER 10, NA-UI 1 (NA-API, NA-OTHER-HERO, NA-MESH-VFX, NA-DUPLICATE: 0).

By folder: Agents 24 (APPLIED 4, CONSTRAINT 5, REFERENCE 6, NA 9); Comparisons 6 (APPLIED 2, REFERENCE 2, NA 2); Analytics 18 (all NA); Audio 15 (APPLIED 10, CONSTRAINT 3, REFERENCE 1, NA 1); Combat design 15 (APPLIED 5, REFERENCE 1, NA 9); Data and services 19 (REFERENCE 1, NA 18); Economy 18 (all NA); Expansion report and Development INDEX 2 (NA); Game design 17 (APPLIED 1, REFERENCE 2, NA 14); Luau architecture 17 (APPLIED 11, REFERENCE 3, NA 3); Modeling and materials 17 (APPLIED 3, CONSTRAINT 1, REFERENCE 2, NA 11); Networking 14 (APPLIED 2, REFERENCE 3, NA 9); NPC AI 4 (all NA).

No note in this batch is SUPERSEDED: none contradicts a newer owner rule (the only VFX statements, in L07a-0008/-0014/-0023, already carry the 2026-10-17 non-mesh rule).

## Open questions for the lead

No note in this batch argues against a locked brief item. These are the proposals this ledger makes, each with the default I would take if reconciliation does not decide otherwise.

1. **Seeded randomness in the spec** (L07a-0138, L07a-0063). Should `BeastData324.fx` name one seed per random family (torn rocks, slabs, particle spread) and should the `each` step pitch spread be seeded per run? *Default: yes; C7 adds a `seeds` table; otherwise QA-FPS-03 and QA-LIF-04 can fail on harmless jitter.*
2. **Desaturated splash still** (L07a-0028). Add a greyscale copy of the 8.25 splash frame to the QA-VIS pack to prove the composition reads by value, not hue? *Default: yes, one extra still; no new probe.*
3. **Baked sky glow versus FX-SUN** (L07a-0159). Add a QA-VIS still per sun-facing shot (S02, S04, S09) checking that the 281 sky's baked glow sits behind FX-SUN, so the screen never shows two suns? *Default: yes; if G1 cannot get within 5°, C4 moves FX-SUN onto the baked glow rather than the other way round.*
4. **Clearance against visual geometry** (L07a-0156). QA-CAM-04 and QA-ANI-13 should measure against mesh-accurate bounds (manifest or precise queries), not default collision proxies? *Default: yes; C8 notes the query mode in each probe result.*
5. **Undersides of hanging props** (L07a-0164). Add a backface check of `BB281_Slab1–8`, `BB281_Debris1–4` and the crater meshes from below to G1, since S04 and S08a look up at them? *Default: yes, part of G1's set copy; fix by rotation or variant swap, never by upload.*
6. **Phone-speaker listening as a gate** (L07a-0058, L07a-0050). Is a phone-speaker pass required before QA-AUD sign-off, or is headphones-only acceptable with the gap reported? *Default: required for K-05, K-06 and the roar; a desktop mono downmix is labelled "simulated" and does not close the item.*
7. **Roster slice for owner Play session A** (L07a-0129). Fix the target set as Thragg, one 0.8 hero, one 2.0 hero, one caped hero, one bulky armoured hero and one bot? *Default: yes, using whichever roster heroes C3 names for those scales; record each target's costume version.*
