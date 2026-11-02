---
title: "Battle Beast Ultimate 324 — Ledger 07b (Knowledge N–Z: NPC AI, performance, QA, VFX production, world design, playbook)"
tags: [battle-beast, ultimate, cutscene, phase-b, ledger, update-324]
date: 2026-10-24
status: phase-b-ledger
implementation: false
---

# Ledger 07b — Knowledge, second half (batch B07b)

Related: [00 Master brief](../00%20Master%20brief.md) · [01 Chapter plan](../01%20Chapter%20plan.md) · [02 Note ledger plan](../02%20Note%20ledger%20plan.md) · [batch list](../ledger_batches/batch_07b.txt)

One entry per path in `ledger_batches/batch_07b.txt` (186 paths, all present on disk under their listed names; none needed resolving), in batch order, grouped by folder. Fields, verdicts and reason codes follow the ledger plan §2. Ids are the master brief's (S00–S09 with C1's S04b/S08a/S08b, B0–B9, K-01…K-12, FX-*, QA-*) plus the C8 additions (QA-CAM-11, QA-VFX-08/09, QA-ACC-01…08, QA-NET-01/02, QA-DMG-01, QA-PERF-01, QA-REG-03, QA-VIS-01…04). Audio is named by C5's `Q.Beast324` rows and the brief §8.3 event names (C5 uses no AU- ids). No 323 ledger covers these paths, so every note was opened and read in full for this ledger. Read before writing: `99 Vault Administration/Rules/INDEX.md`, `99 Vault Administration/Rules/Owner preferences.md`, the master brief, the chapter plan, the ledger plan, and the C1–C8 headings plus C4 §3.8/§6/§7, C5 §7 and C8 §3/§5 headings. No Studio calls, no web, no media opened: no entry claims viewing frames. "Proposal for Cn" marks a change the brief and chapters have not made; reconciliation decides (brief §11.4).

Counts: 186 entries — APPLIED 77 · CONSTRAINT 17 · REFERENCE 12 · SUPERSEDED 0 · NOT-APPLICABLE 80 (NA-GAMEPLAY 32, NA-RECORD 25, NA-UI 18, NA-DUPLICATE 4, NA-BLENDER 1). Details and open questions are at the end.

## 07 Game Design and Combat\Development Studies\NPC AI

### L07b-0001 · K-06, global
- **Path:** `07 Game Design and Combat\Development Studies\NPC AI\Bot damage attribution and reward eligibility.md`
- **Gist:** Damage credit and rewards are separate; bind them to actor generation and one outcome id so stale tags or cinematic remnants cannot settle twice.
- **Verdict:** CONSTRAINT
- **Applies to:** K-06; BeastDirector324; UltimateConfig101; C7 §5.9; QA-DMG-01, QA-CON-01
- **How:** The note's "late cinematic completion causing a second death callback" is exactly what the one-event rule prevents: the server's single `DamageAt = 9.30` is the only damage; the doubles (`CinematicActors104` clones) never carry Humanoid damage paths, and nothing in the 324 client modules calls `TakeDamage` or `BreakJoints`. A bot target is attributed exactly like a human.
- **Check:** QA-DMG-01, QA-CON-05

### L07b-0002 · —
- **Path:** `07 Game Design and Combat\Development Studies\NPC AI\Bot perception with honest last-known information.md`
- **Gist:** Bots should act on what they could perceive, with timestamped, decaying memory, not read hidden targets through walls.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — bot sensing and target memory; the cutscene stages doubles on a fixed clock and no AI decides anything inside it.
- **Check:** —

### L07b-0003 · —
- **Path:** `07 Game Design and Combat\Development Studies\NPC AI\Bot personalities as bounded decision policies.md`
- **Gist:** Bot personality changes choices among legal actions within bounded, coherent profiles, never the combat rules.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — decision tuning for live bots; the opponent's performance in the cut is authored data (C3), identical for every target.
- **Check:** —

### L07b-0004 · —
- **Path:** `07 Game Design and Combat\Development Studies\NPC AI\Decision traces that explain why a bot hesitated.md`
- **Gist:** Record compact per-bot reason traces, show belief apart from ground truth, and exclude cinematic and guard states from stuck metrics.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — AI observability; its "trace can be disabled without changing decisions" echoes the harness rule that QA flags never alter the spec (already QA-FPS-03).
- **Check:** —

### L07b-0005 · —
- **Path:** `07 Game Design and Combat\Development Studies\NPC AI\INDEX.md`
- **Gist:** Index of NPC AI notes grouped by decisions, navigation, match integration and measurement, with the evidence boundary.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — a navigation index; its member notes have their own entries (L07b-0001…0012).
- **Check:** —

### L07b-0006 · K-05, K-06, S04
- **Path:** `07 Game Design and Combat\Development Studies\NPC AI\Navigation agent clearance for varied hero rigs.md`
- **Gist:** Clearance must be measured from the actual collision envelope of each rig size, not the visible silhouette, across narrow, broad and tall rigs.
- **Verdict:** REFERENCE
- **Applies to:** C3 §6; QA-ANI-12, QA-ANI-13; scales 0.8–2.0
- **How:** Informs the target-scale clearance pass: QA-ANI-13 (no limb in set meshes) measures the six R6 parts, but broad accessories (capes, Thragg's collar, Battle Beast's mane) are outside the part boxes. Proposal for C8: the per-scale matrix (§5.16) adds one visual check per scale that accessories do not cut the NW lintel in S03 or the crater floor at K-07.
- **Check:** QA-ANI-13, QA-VIS-02

### L07b-0007 · —
- **Path:** `07 Game Design and Combat\Development Studies\NPC AI\Navigation costs and hazard semantics.md`
- **Gist:** Navigation costs express preference, hard rules forbid traversal; hazards must not be inferred from colour or VFX and must expire with the map.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — pathfinding annotations; the cut's set lives at O324, far from any navigated arena, and adds no hazards.
- **Check:** —

### L07b-0008 · global
- **Path:** `07 Game Design and Combat\Development Studies\NPC AI\Population replacement without identity inheritance.md`
- **Gist:** A filler bot's slot is not an identity; retiring it cancels its work, pays no kill, and a cinematic may still hold its rig.
- **Verdict:** REFERENCE
- **Applies to:** BeastDirector324; C7 §5.1; C8 §8 Session C; QA-LIF-03
- **How:** The note names "replacement during a cinematic": if the target bot is retired mid-scene, the double (a clone) must keep playing and the server damage at 9.30 must find no target without erroring. Proposal for C8: Session C adds "a human joins and replaces the target bot during S03"; pass = scene completes, no error, no reward.
- **Check:** QA-LIF-03, QA-DMG-01

### L07b-0009 · —
- **Path:** `07 Game Design and Combat\Development Studies\NPC AI\Stuck recovery with escalating safe choices.md`
- **Gist:** Detect lack of goal progress (excluding holds, recovery and cinematics) and escalate from renewing movement to detours to a new goal.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — bot navigation recovery; the cut's protection window is server-owned and the doubles are not navigated.
- **Check:** —

### L07b-0010 · —
- **Path:** `07 Game Design and Combat\Development Studies\NPC AI\Target scoring with commitment and crowd pressure.md`
- **Gist:** Score targets from visible, reachable information with commitment hysteresis so bots neither twitch between targets nor dogpile.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — live bot targeting; the ultimate's target comes from the server payload `{caster, target, id}` (brief §2).
- **Check:** —

### L07b-0011 · —
- **Path:** `07 Game Design and Combat\Development Studies\NPC AI\Terrain-aware spawn validation and separation.md`
- **Gist:** Spawn candidates need ground, clearance, slope and separation checks including Terrain, revalidated just before activation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — spawn placement; the cut places doubles at authored A-space roots, not spawns, and returns players to their own positions.
- **Check:** —

### L07b-0012 · —
- **Path:** `07 Game Design and Combat\Development Studies\NPC AI\Timed parries from visible cues and imperfect reactions.md`
- **Gist:** Bot parries should come from visible windups through the normal input adapter, with imperfect timing and revalidation before input.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — live defence timing; during the ultimate the server's protection owns both actors, and the cut's foe guard (C3) is authored.
- **Check:** —

## 10 Optimization and QA\Development Studies\Performance

### L07b-0013 · global
- **Path:** `10 Optimization and QA\Development Studies\Performance\Client and server bottleneck separation.md`
- **Gist:** "Lag" has different causes; record what kept updating, separate client frame cost from server work and timing, and fix the responsible side.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324; C7 §10; C8 §3.6; QA-PERF-01, QA-DMG-01
- **How:** The cut is client-heavy (camera, composer, FX) while the only server work is the 9.30 damage. QA-PERF-01 reports client timings labelled "Edit proxy"; QA-DMG-01 reads the server `hp` time separately in Play. A late hit is diagnosed from the server line, never by lowering client FX.
- **Check:** QA-PERF-01, QA-DMG-01

### L07b-0014 · global
- **Path:** `10 Optimization and QA\Development Studies\Performance\Client heap pass 322.md`
- **Gist:** Pass 322 moved per-hero ultimate data to `ServerStorage.OnDemand310`, made directors lazy with prefetch via `Heroes322`, and added kill switches.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastData324; BeastDirector324; AssetStreaming310; UltimateClient101; BeastUltPreview324; C7 §8.2/§8.4/§9; QA-CON-03, QA-LIF-06
- **How:** `BeastData324` lives only in `SS.OnDemand310` and joins `Data322.BattleBeast` (and `Folders.BattleBeast` gains `Beast324Assets`); the director resolves through `directorFor` and the existing `AS310.await(hero,3)`. The Edit harness must borrow `BeastData324` into RS and return it afterwards, as the note's preview recipe does, and the data must still load when `LazyHeroData322 = false` puts it back in RS.
- **Check:** QA-CON-03, QA-LIF-06, QA-LIF-07

### L07b-0015 · B0, S00
- **Path:** `10 Optimization and QA\Development Studies\Performance\Cold and warm load comparisons.md`
- **Gist:** State whether assets were already cached; preload only essentials per milestone, never trap players behind an endless wait, and compare cold with warm runs.
- **Verdict:** APPLIED
- **Applies to:** B0; S00; BeastDirector324 preload; C7 §5.6; C8 §8 Session A; QA-LIF-06
- **How:** The director preloads only `Beast324Assets` and the `Q.Beast324` ids, and the readiness black holds at most 1.00 s before playing with stand-ins (brief §9.7). Session A's first ultimate in a fresh server is the cold case; the second is warm; both are logged separately, never averaged.
- **Check:** QA-LIF-06, QA-PERF-01

### L07b-0016 · global
- **Path:** `10 Optimization and QA\Development Studies\Performance\CPU attribution before code rewrites.md`
- **Gist:** Attribute an expensive frame with a reproducible trace before rewriting; the Script Profiler shows CPU, not waits; verify correctness alongside speed.
- **Verdict:** APPLIED
- **Applies to:** QA-PERF-01; C8 §1.1; C7 §10
- **How:** Matches C8's lesson from 323 pass 2 (the 3.39 ms lease frame): QA-PERF-01 lists the top eight frames with their real t and attributes each over 1.5 ms before it is excused; captures are kept with the module revision in the evidence pack so later comparisons are not from memory.
- **Check:** QA-PERF-01

### L07b-0017 · global
- **Path:** `10 Optimization and QA\Development Studies\Performance\Event frequency and work scheduling.md`
- **Gist:** Run each job only as often as its staleness requires, give deferred work cancellation, and avoid stacking tasks on one periodic boundary.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324 `_update`; BeastFX324; C4 §7; C7 §5.5; QA-PERF-01, QA-LIF-02
- **How:** Only bodies, camera and prop tracks run per render frame; emitters use engine-timed `Rate`, and the 31 moving props go through one `BulkMoveTo`. Deferred work (prefetch, delayed `Destroy` at 18.00) is cancelled on interrupt, so nothing applies after restore.
- **Check:** QA-PERF-01, QA-LIF-02, QA-LIF-03

### L07b-0018 · K-05, K-06, S05, S06
- **Path:** `10 Optimization and QA\Development Studies\Performance\Frame pacing and tail latency.md`
- **Gist:** Averages hide the hitch that matters; inspect the frame-time distribution and whether spikes coincide with input, contact or camera return.
- **Verdict:** APPLIED
- **Applies to:** K-05, K-06; S05, S06; FX-CLASH, FX-BOOM; QA-PERF-01
- **How:** The heaviest spawn bursts sit on the most important frames (FX-CLASH at 9.00, FX-BOOM at 9.30, the boom aftermath ≈ 270 particles at 9.55–9.80). Proposal for C8: QA-PERF-01 fails any frame over 1.5 ms within ±3 frames of 6.20, 9.00, 9.30 or 9.55, rather than allowing it to be "attributed and excused".
- **Check:** QA-PERF-01

### L07b-0019 · FX-*, global
- **Path:** `10 Optimization and QA\Development Studies\Performance\Graceful visual quality tiers.md`
- **Gist:** Lower tiers drop decoration before information, per feature rather than one global multiplier; test that observers still read attacker, direction and timing.
- **Verdict:** APPLIED
- **Applies to:** FX-CLASH, FX-BOOM, FX-LAUNCH, FX-CRASH; C4 §3.8; QA-ACC-01, QA-ACC-06
- **How:** C4 §3.8 already halves bursts with a minimum of 1 for the contact cores (`flareCore`, `ringBright`, `shockFront`…), keeps 8 of 12 hanging rocks and drops only `lowTier = "drop"` rows. Session B adds the observer test: at Low, the reviewer must name who hits whom and the direction at 9.00 and 9.30.
- **Check:** QA-ACC-06, QA-VIS-01

### L07b-0020 · —
- **Path:** `10 Optimization and QA\Development Studies\Performance\INDEX.md`
- **Gist:** Index of the performance studies and the four implemented 322 passes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation only; each listed study has its own entry here (L07b-0013…0035).
- **Check:** —

### L07b-0021 · global
- **Path:** `10 Optimization and QA\Development Studies\Performance\Long session soak scenarios.md`
- **Gist:** A soak is a repeated, checkpointed workload including interruptions; look for drift such as repeated sounds, stacked camera effects or growing listeners.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324 teardown; C8 §3.2; QA-LIF-04, QA-LIF-02
- **How:** QA-LIF-04 compares only two runs. Proposal for C8: run five cycles in Edit (full, interrupt at 6.5, full, interrupt at 9.31, full) and require equal instance counts, equal `Lighting` snapshots, no leftover `ColorCorrection`/`DepthOfField`/`Bloom` of ours and no extra RenderStepped bindings after each cycle; any drift fails before Play.
- **Check:** QA-LIF-04, QA-LIF-02

### L07b-0022 · global
- **Path:** `10 Optimization and QA\Development Studies\Performance\Memory audit 322.md`
- **Gist:** The 322 audit found ServerStorage near the server memory cap, stripped backups at runtime, and fixed preloads that passed mesh ids as strings.
- **Verdict:** CONSTRAINT
- **Applies to:** Beast324Assets; BeastDirector324 preload; C7 §5.2/§7; QA-LIF-06
- **How:** `Beast324Assets` copies only the 281 parts the cut uses (brief §4.2 groups), not the whole `BattleBeast281Assets`, because every server loads ServerStorage. The director's `ContentProvider:PreloadAsync` receives the cloned instances (meshes) and sound instances, never mesh ids as strings, which fail with "Asset type does not match". Backups `_pre324v` sit in `UltimateBackups`, which `RuntimeStrip322` removes from live servers only.
- **Check:** QA-LIF-06, QA-CON-05

### L07b-0023 · global
- **Path:** `10 Optimization and QA\Development Studies\Performance\Memory plateaus after repeated sessions.md`
- **Gist:** One memory reading cannot tell a cache from a leak; compare settled readings over repeated cycles, never "fix" by deleting resources others still own.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324 teardown; BeastFX324; C7 §1.4; QA-LIF-02, QA-LIF-04, QA-LIF-05
- **How:** Teardown destroys only instances the 324 modules created and recorded (ownership list, C7 §1.4), never by folder name, so another player's concurrent ultimate (Spider-Man's at its own origin) is untouched. Repeat-cycle readings use the same hero (Battle Beast on a bot) and then alternate with a 323 run.
- **Check:** QA-LIF-04, QA-LIF-05

### L07b-0024 · global
- **Path:** `10 Optimization and QA\Development Studies\Performance\Network and server pass 322.md`
- **Gist:** Pass 322n removed per-frame replicated writes (WalkSpeed churn, bot telemetry), fixed leaks, and listed server-moved ability visuals as the next network cost.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastStage324; BeastFX324; BeastDirector324; C7 §1.2; QA-CON-05, QA-NET-01
- **How:** Every moving thing in the cut (doubles, props, rocks, camera) is created and moved on the participant's client; the server sends one payload and applies one damage at 9.30, and writes no per-frame attributes or CFrames. This is why QA-CON-05 forbids remotes and fidelity writes in the 324 modules.
- **Check:** QA-CON-05, QA-NET-01

### L07b-0025 · global
- **Path:** `10 Optimization and QA\Development Studies\Performance\Network payload and audience cost.md`
- **Gist:** Send only the authoritative facts, derive presentation locally, define audience and lifetime, and test late arrival, target removal and cancellation.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324; C7 §5.2; QA-NET-01, QA-NET-02, QA-LIF-03
- **How:** The only network data is `{caster, target, id}` and the server's `DamageAt`; participants rebuild everything from `BeastData324`, bystanders build nothing (QA-NET-01), and a late start at 6.5 or 9.2 enters at `C.Shot(t)` and `C.Tau(t)` with no replay of past bursts (QA-NET-02). Local reconstruction never shows a hit the server did not apply.
- **Check:** QA-NET-01, QA-NET-02

### L07b-0026 · global
- **Path:** `10 Optimization and QA\Development Studies\Performance\Performance regression evidence packets.md`
- **Gist:** Each performance claim needs a repeatable packet: build ids, scene, device, settings, captures, a behaviour check, and the source (Studio, client, live).
- **Verdict:** APPLIED
- **Applies to:** C8 §9 evidence pack; QA-PERF-01, QA-ACC-06
- **How:** The evidence pack under `04 Characters and Pop Culture/SMASH Roster/Media/Battle Beast 324/` records, per timing line, the module fingerprints, graphics level, effects tier, the run label ("Edit proxy" or Play) and the frame window; the Low-tier timing is paired with its QA-VIS readability still at 9.00 and 9.30. Budgets (≤ 0.6 ms director) are never reported as measurements unless captured.
- **Check:** QA-PERF-01

### L07b-0027 · S03, S06, FX-LAUNCH, FX-CRASH
- **Path:** `10 Optimization and QA\Development Studies\Performance\Physics collision fidelity as a contract.md`
- **Gist:** Collision should cover only interactive space; decorative pieces can drop collision, touch and query, but query-dependent gameplay must keep it.
- **Verdict:** APPLIED
- **Applies to:** BeastStage324; Beast324Assets; C7 §3, §7.2; C8 §4.7; QA-CAM-04, QA-ANI-13
- **How:** Nothing walks or collides at O324: the doubles and props are CFramed. Proposal for C7: stage clones set `CanCollide`, `CanTouch` false and `CollisionFidelity` Box on every set and prop part, so the launch rocks and pillar shards cost no physics; `CanQuery` stays true only if C8's geometry oracle raycasts the set (otherwise it reads manifest bounds and `CanQuery` goes false too).
- **Check:** QA-CAM-04, QA-PERF-01

### L07b-0028 · FX-*
- **Path:** `10 Optimization and QA\Development Studies\Performance\Pooling costs and retained resources.md`
- **Gist:** Pool only where measured churn justifies it, with a full reset contract; a pool must never show a previous owner's state.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324; C7 §4; QA-LIF-04, QA-LIF-05
- **How:** The cut runs once per ultimate, so `BeastFX324` keeps 323's create-per-scene, destroy-at-teardown model with no pool; the creation cost sits inside `new()` (≤ 60 ms) and the prefetch. Delayed callbacks check the scene's own token, so an interrupted scene cannot touch a later one.
- **Check:** QA-LIF-04, QA-LIF-05

### L07b-0029 · K-06, FX-*
- **Path:** `10 Optimization and QA\Development Studies\Performance\Queue bursts and bounded work.md`
- **Gist:** Queues need full, obsolete and orphan policies; optional presentation may be dropped, authoritative damage never.
- **Verdict:** APPLIED
- **Applies to:** K-06; BeastFX324 bursts; C4 §7; QA-FPS-01, QA-DMG-01
- **How:** Nothing in the cut queues: bursts fire once per τ crossing, so a hitched frame that crosses several burst times fires each once and never replays them. Optional layers are cut only by the authored tier tables; the 9.30 damage is server-owned and independent of client FX.
- **Check:** QA-FPS-01, QA-DMG-01

### L07b-0030 · S01, S06, S09
- **Path:** `10 Optimization and QA\Development Studies\Performance\Render and physics pass 322.md`
- **Gist:** Pass 322r cut small-prop shadows, touch and query flags, moved props to Box collision, and kept structural pieces Precise to avoid sky seams.
- **Verdict:** APPLIED
- **Applies to:** S01, S06, S09; Beast324Assets; BeastStage324; C4 §5.3; C7 §7.2
- **How:** The colosseum, cliffs and mesas keep their imported `RenderFidelity` (Precise) because they silhouette against the sky in S01, S06 and S09, where independent LODs could open seams. Proposal for C4/C7: the 12 torn rocks and 5 crash rocks (0.7–2.7 studs) get `CastShadow = false` while airborne in the slow window; the slabs keep shadows.
- **Check:** QA-VIS-01, QA-PERF-01

### L07b-0031 · S04, S06
- **Path:** `10 Optimization and QA\Development Studies\Performance\Render cost versus visual complexity.md`
- **Gist:** Find the camera views that cost most, attribute cost by controlled removal, and keep asset complexity, instance count and frame time as separate columns.
- **Verdict:** APPLIED
- **Applies to:** S04, S05, S06, S07; C8 §3.6; QA-PERF-01
- **How:** Proposal for C8: QA-PERF-01 reports average and worst director time per shot, so the expensive views (S06's 270-particle boom aftermath over the whole set, S04's slow residue around the lens) are attributed; an effects-off pass (`BeastQA324FX = false`) gives the set-only baseline for comparison.
- **Check:** QA-PERF-01

### L07b-0032 · B0, S00, global
- **Path:** `10 Optimization and QA\Development Studies\Performance\Streaming readiness and distant arenas.md`
- **Gist:** Distant content needs a dependency inventory; wait for required presentation or a coherent fallback, never hang, and check camera placement before returning control.
- **Verdict:** APPLIED
- **Applies to:** B0; BeastStage324 readiness; BeastDirector324; C7 §5.6; C8 §2.4; QA-LIF-06, QA-NET-02
- **How:** The set at O324 is about 127,000 studs from the world origin and arrives through `AssetStreaming310`; the director waits for it under the readiness black (≤ 1.00 s), else plays with stand-ins (QA-LIF-06). Restore at 17.80 happens under black so the gameplay camera is back before the fade-up at 18.00.
- **Check:** QA-LIF-06, QA-LIF-02

### L07b-0033 · FX-*
- **Path:** `10 Optimization and QA\Development Studies\Performance\Texture memory and reuse decisions.md`
- **Gist:** Size textures to what the camera resolves, reuse asset ids instead of uploading copies, and check close-up cinematics separately.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastFX324; C4 §1.3; QA-VFX-01; S07, S08b
- **How:** The cut adds no textures: every emitter uses ids already in `VFXTextures181` or the 281 manifests (owner rule 3, no uploads). The close lenses (S08b roar at about 10 studs, S07 at about 6) are where the reused sand and dust textures are checked for visible pixel edges in QA-VIS.
- **Check:** QA-VFX-01, QA-VIS-01

### L07b-0034 · global
- **Path:** `10 Optimization and QA\Development Studies\Performance\Thermal decline and device baselines.md`
- **Gist:** Sustained device behaviour needs a stated baseline device and repeated play; emulator results do not prove mobile performance.
- **Verdict:** APPLIED
- **Applies to:** C8 §10 report template; QA-PERF-01
- **How:** The owner's Play checklist runs on his desktop; the final report states that, labels Edit timings as proxies, and lists phone and low-end hardware as untested under NEXT rather than claiming the cut is "optimised for mobile".
- **Check:** QA-PERF-01

### L07b-0035 · S04, S06, S07
- **Path:** `10 Optimization and QA\Development Studies\Performance\Transparency overlap investigation.md`
- **Gist:** Overlapping large translucent layers, especially with the camera inside them, cost far more than isolated tests suggest; test on bright and dark backgrounds.
- **Verdict:** APPLIED
- **Applies to:** S04, S06, S07; FX-LAND2, FX-BOOM, FX-SUN; C4 §6; QA-PERF-01, QA-VFX-06
- **How:** The worst overdraw is the lens inside dust: S07 (LAND2 front rolling past the lens at about 6 studs, 10.70–11.20) and S06 (dome and wall, 9.55–9.80). Proposal for C8: QA-PERF-01 captures those two windows separately, and the S04 halo (23 % of frame at 0.72 transparency) is checked against both the sky and the sand.
- **Check:** QA-PERF-01, QA-VFX-06

## 07 Game Design and Combat\Development Studies\Player onboarding

### L07b-0036 · global
- **Path:** `07 Game Design and Combat\Development Studies\Player onboarding\Accessibility choices before overload.md`
- **Gist:** Motion, text and audio preferences must be honoured and persist; turning speech off must not remove essential cues.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324; C8 §5.14; QA-ACC-03, QA-ACC-04, QA-ACC-05, QA-ACC-08
- **How:** The director reads `GuiService.ReducedMotionEnabled` and the game's `CameraShake`, `ReducedFlashes`, `Subtitles` flags at `new()` each time (never cached across scenes); `Subtitles = false` removes captions only, never sounds (QA-ACC-05). The S04 orbit stays under ReducedMotion because it is the shot's path, not shake (open question 3).
- **Check:** QA-ACC-03, QA-ACC-04, QA-ACC-05

### L07b-0037 · —
- **Path:** `07 Game Design and Combat\Development Studies\Player onboarding\Choosing a first hero without overload.md`
- **Gist:** A newcomer's first hero choice should show a few clear facts using real cards, without implying rarity equals strength.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — hero selection screens; the cut has no menu and hides the HUD.
- **Check:** —

### L07b-0038 · —
- **Path:** `07 Game Design and Combat\Development Studies\Player onboarding\Contextual Q movement instruction.md`
- **Gist:** Q instruction must follow each hero's verified movement (dash or grapple) and input device, without implying damage.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — tutorial for the Q dash; nothing in the ultimate uses Q or teaches controls.
- **Check:** —

### L07b-0039 · —
- **Path:** `07 Game Design and Combat\Development Studies\Player onboarding\Cooldown hints and failed attempts.md`
- **Gist:** Repeated presses on an unavailable action need the real reason (cooldown, no target, phase) shown on the existing card, not a generic hint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — ability-card hints; the cut hides the HUD and no input is accepted during it.
- **Check:** —

### L07b-0040 · —
- **Path:** `07 Game Design and Combat\Development Studies\Player onboarding\First-session goals and a clean stopping point.md`
- **Gist:** A first session should end on a visible accomplishment and an optional next goal, with readiness kept separate from results.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — session and progression design; the ultimate is a mid-match moment with no rewards or menus.
- **Check:** —

### L07b-0041 · —
- **Path:** `07 Game Design and Combat\Development Studies\Player onboarding\From bots to unpredictable opponents.md`
- **Gist:** Teaching should move from predictable bots to human-like variety without bots knowing more than a human could.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — opponent progression for learning; the cut's opponent is a staged double.
- **Check:** —

### L07b-0042 · —
- **Path:** `07 Game Design and Combat\Development Studies\Player onboarding\Hints that respond to demonstrated difficulty.md`
- **Gist:** Hints should trigger on observed difficulty, be dismissible, and stay out of high-attention combat moments.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — tutorial hints; the only on-screen text in the cut is a subtitle while a real line plays (owner rule 8).
- **Check:** —

### L07b-0043 · —
- **Path:** `07 Game Design and Combat\Development Studies\Player onboarding\INDEX.md`
- **Gist:** Index of the eighteen player onboarding notes with one-line summaries and the protected owner rules.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation index; the member notes have their own entries (L07b-0036…0053).
- **Check:** —

### L07b-0044 · B5, B6, B9, S09
- **Path:** `07 Game Design and Combat\Development Studies\Player onboarding\Introducing G without teaching regular stun.md`
- **Gist:** G is the only stun/knockdown move; its cinematic must let attacker and victim see the outcome and know where normal control resumes.
- **Verdict:** APPLIED
- **Applies to:** B5, B6, B9; S06, S09; K-06, K-07; BeastDirector324 end cover; QA-VIS-04, QA-LIF-01
- **How:** Battle Beast's ultimate is his G, so the knock-down into the crater is legitimate. The outcome must be unmistakable to the victim: S06 shows the foe's streak into X at 10.20 and S09 holds the foe in the crater beside the victor for 3 s; control returns only after the fade-up at 18.00, never mid-image. Nothing here gives X/C/V a knockdown.
- **Check:** QA-VIS-04, QA-LIF-01

### L07b-0045 · —
- **Path:** `07 Game Design and Combat\Development Studies\Player onboarding\Joining friends without losing orientation.md`
- **Gist:** Newcomers joining friends need the round phase, the friend's location and their next possible action, without forced solo tutorials.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — lobby and round admission flow; unrelated to the cutscene.
- **Check:** —

### L07b-0046 · —
- **Path:** `07 Game Design and Combat\Development Studies\Player onboarding\Language-light instruction with precise meaning.md`
- **Gist:** Visual instructions need precise meaning, real device glyphs and whole-sentence localisation, especially for restrictions.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — instruction text and icons; the cut adds no instructional text and no comic captions (owner rule 8).
- **Check:** —

### L07b-0047 · —
- **Path:** `07 Game Design and Combat\Development Studies\Player onboarding\Learning defense through readable outcomes.md`
- **Gist:** Teach one defensive concept with a legible threat and an accepted-defence result, without slowed fake animations.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — defence tutorial; the foe's guard opening at 9.00–9.30 is choreography (C3), not a teachable defence.
- **Check:** —

### L07b-0048 · —
- **Path:** `07 Game Design and Combat\Development Studies\Player onboarding\Practice tasks without restoring test spawning.md`
- **Gist:** Practice should teach one transferable skill under real rules and never restore the removed testing spawn.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — practice modes; the cut's Edit harness is a Studio-only tool, not a player spawn option.
- **Check:** —

### L07b-0049 · —
- **Path:** `07 Game Design and Combat\Development Studies\Player onboarding\Skipping and resuming instruction safely.md`
- **Gist:** Skipping a tutorial must be safe and reversible, keeping shown lessons, demonstrated skills and rewards as separate records.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — tutorial state; ultimates are not skippable and store nothing.
- **Check:** —

### L07b-0050 · —
- **Path:** `07 Game Design and Combat\Development Studies\Player onboarding\Teaching PLAY readiness and map voting.md`
- **Gist:** Explain that PLAY marks readiness for an automatic countdown and vote, with phase and status shown together.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — lobby readiness UI; unrelated to an in-match cinematic.
- **Check:** —

### L07b-0051 · K-05, K-06
- **Path:** `07 Game Design and Combat\Development Studies\Player onboarding\Teaching regular attacks and confirmed outcomes.md`
- **Gist:** Players must tell an attempted hit from a confirmed one; feedback should never celebrate an outcome the server rejected.
- **Verdict:** REFERENCE
- **Applies to:** K-05, K-06; FX-CLASH, FX-BOOM; C4 §4.8–4.9; QA-VFX-02
- **How:** Informs the K-05/K-06 hierarchy: the clash at 9.00 deals nothing, so its stack (flare 2.6, one ring pair) stays visibly smaller than K-06's at 9.30 (flare 3.4, double ring, dome), and only K-06 is paired with the server damage. Reviewers check in S05 that the second blow reads as the decisive one.
- **Check:** QA-VFX-02, QA-VIS-02

### L07b-0052 · —
- **Path:** `07 Game Design and Combat\Development Studies\Player onboarding\The first actionable moment.md`
- **Gist:** The first session should reach a meaningful choice quickly, never accepting input before the character or UI is ready.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — first-session flow; the cut's own readiness gate (black hold ≤ 1.00 s) is covered by L07b-0015.
- **Check:** —

### L07b-0053 · —
- **Path:** `07 Game Design and Combat\Development Studies\Player onboarding\The first defeat as a learning opportunity.md`
- **Gist:** After a first defeat, explain the confirmed cause and the route back, without blame or a shop push.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — post-defeat flow; that the victim sees their own double take the blow is brief §3.3's decision.
- **Check:** —

## 14 Studio Production\Development Studies\Production and release

### L07b-0054 · global
- **Path:** `14 Studio Production\Development Studies\Production and release\A release is more than one place file.md`
- **Gist:** A release is scripts, assets, configuration and data; keep a manifest of every dependency and separate candidate, tested and published states.
- **Verdict:** APPLIED
- **Applies to:** C7 §11 staging manifest; C8 §9; QA-CON-04, QA-CON-05, QA-REG-03
- **How:** `RobloxGames/Pending324/beast324/manifest.json` lists every 324 module and edited script with bytes and FNV-1a, the asset ids the cut references (all pre-existing), and the `Beast324Assets` part list; the build log marks each item staged, installed in Edit, Edit-tested or Play-tested. Publication is the owner's (Ctrl+S, then Publish).
- **Check:** QA-CON-04, QA-REG-03

### L07b-0055 · global
- **Path:** `14 Studio Production\Development Studies\Production and release\Acceptance gates and owner handoff.md`
- **Gist:** A handoff states what changed, what was tested, the artifacts, the rollback and what remains uncertain, so the owner can decide quickly.
- **Verdict:** APPLIED
- **Applies to:** C8 §10 report template; brief §12
- **How:** The final report uses FIXED • IMPROVED • TESTED • FOUND • NEXT, says which checks were static, Edit or Play, names the kill switch `BattleBeast324` as the rollback, keeps unresolved defects in FOUND rather than hidden in counts, and ends "Press Ctrl+S, then Publish."
- **Check:** QA-VIS-04

### L07b-0056 · global
- **Path:** `14 Studio Production\Development Studies\Production and release\Asset permissions as release dependencies.md`
- **Gist:** An asset present in Studio may be unusable in the experience; permission and moderation state are part of readiness, checked on the actual runtime id.
- **Verdict:** CONSTRAINT
- **Applies to:** CinemaCues264.Q.Beast324; BeastFX324; Beast324Assets; C5 §2; C4 §1.3; QA-AUD-01, QA-VFX-01
- **How:** Only ids already in the `CinemaCues264` bank, `VFXTextures181`, the 281 manifests and the place are used; nothing is uploaded (owner rule 3; the account was banned twice for uploads). Session A must hear every bank sound and see the `BB281_Sky*` textures in Play, since Edit can show assets a live server cannot load.
- **Check:** QA-AUD-01, QA-VFX-01

### L07b-0057 · global
- **Path:** `14 Studio Production\Development Studies\Production and release\Backup restoration drills.md`
- **Gist:** A backup only counts if it holds everything needed and has actually been restored once in a separate place.
- **Verdict:** APPLIED
- **Applies to:** UltimateBackups `<Name>_pre324v`; C7 §8.6; C8 §4.6; QA-REG-03
- **How:** Each edited script (`UltimateConfig101`, `UltimateClient101`, `Cutscenes324`, `CinemaCues264`, `AssetStreaming310`) is backed up in Studio and, as source, in the offline staging folder. Proposal for C8: one restoration drill in Edit, cloning the `UltimateConfig101_pre324v` backup to a scratch location and comparing its FNV with the step-0 fingerprint (QA-REG-03), never overwriting the live module.
- **Check:** QA-REG-03

### L07b-0058 · global
- **Path:** `14 Studio Production\Development Studies\Production and release\Configuration defaults and failed retrieval.md`
- **Gist:** Treat configuration as a schema with ranges and defaults; reject inconsistent snapshots and degrade critical features explicitly.
- **Verdict:** APPLIED
- **Applies to:** UltimateConfig101 `-- 324v` block; BeastChoreography324 `C.Validate`; C7 §2.11, §8.1; QA-CON-01, QA-LIF-07
- **How:** The validator rejects a spec whose `duration`, `contact` or holds disagree with the config (Duration 18.0, DamageAt 9.30 inside the duration, contact = τ of 9.30) and the director then plays the minimal fallback. Proposal for C7: state that a missing `BattleBeast324` attribute means enabled, and only an explicit `false` skips the block.
- **Check:** QA-CON-01, QA-CON-02, QA-LIF-07

### L07b-0059 · global
- **Path:** `14 Studio Production\Development Studies\Production and release\Cross discipline definition of done.md`
- **Gist:** Done means the whole interaction works for every viewer, including interruption and cleanup, not that each discipline reported success alone.
- **Verdict:** APPLIED
- **Applies to:** C8 §3, §8; QA-LIF-01, QA-LIF-03, QA-NET-01, QA-DMG-01, QA-VIS-04
- **How:** The cut is accepted on one scenario run from three seats: caster and target see the full 18 s with damage at 9.30, a bystander sees nothing change, an interrupt at any time restores fully, and Lighting returns to its snapshot. A polished Edit animatic alone is not "done".
- **Check:** QA-LIF-01, QA-NET-01, QA-VIS-04

### L07b-0060 · global
- **Path:** `14 Studio Production\Development Studies\Production and release\Dependency ordering and readiness gates.md`
- **Gist:** Map the dependency order and track each piece as authored, exported, permitted, integrated and runtime-checked, with fallbacks for optional parts.
- **Verdict:** APPLIED
- **Applies to:** brief §9.9 build order; G1; Beast324Assets; C7 §11; QA-LIF-06
- **How:** G1 (set copy, sun measurement, sB, clearance) precedes every value that depends on it (sun direction, root heights by sB); the asset copy precedes the stage; the camera-only mannequin pass precedes animation. Missing `Beast324Assets` is the optional-dependency case with stand-ins (QA-LIF-06); the 9.30 damage never depends on any of it.
- **Check:** QA-LIF-06

### L07b-0061 · global
- **Path:** `14 Studio Production\Development Studies\Production and release\Evidence ledgers for assistant work.md`
- **Gist:** Assistant handoffs must show each claim's basis, separating downloaded from watched media and proposals from code that actually ran.
- **Verdict:** APPLIED
- **Applies to:** this ledger; C6 reference receipts; C8 §10 honesty rules
- **How:** This ledger states that no media was opened and marks every unbuilt change as "Proposal for Cn"; chapter receipts carry their review mode (`memory`, `description`, `sampled frames`…). The build log and final report keep "staged", "Edit-tested" and "Play-tested" distinct.
- **Check:** QA-VIS-04

### L07b-0062 · global
- **Path:** `14 Studio Production\Development Studies\Production and release\Incident containment before broad repair.md`
- **Gist:** Contain harm with the smallest verified control, preserve evidence, confirm it works for running sessions, then repair narrowly.
- **Verdict:** APPLIED
- **Applies to:** UltimateConfig101 kill switch `BattleBeast324`; C7 §8.6; QA-LIF-07
- **How:** If the cut misbehaves after publish, the owner sets `BattleBeast324 = false` and Battle Beast's ultimate is exactly as before. Proposal for C8: QA-LIF-07 also flips the switch while a scene is playing and checks that the running scene completes or restores cleanly and the next activation uses the old behaviour.
- **Check:** QA-LIF-07

### L07b-0063 · —
- **Path:** `14 Studio Production\Development Studies\Production and release\INDEX.md`
- **Gist:** Index of the production and release studies.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation only; its batch members have their own entries (L07b-0054…0070).
- **Check:** —

### L07b-0064 · global
- **Path:** `14 Studio Production\Development Studies\Production and release\Knowledge maintenance after implementation.md`
- **Gist:** After building, update the smallest relevant notes with current behaviour, revision and tests, and mark superseded proposals explicitly.
- **Verdict:** APPLIED
- **Applies to:** `04 Characters and Pop Culture/SMASH Roster/Battle Beast.md`; `99 Vault Administration/History/Open issues.md`; brief §12
- **How:** Proposal for the lead (after Phase C): `04 Characters and Pop Culture/SMASH Roster/Battle Beast.md` replaces "No cinematic ultimate" with the 324 cut (name, 18.0 s, DamageAt 9.30, kill switch), and the 2026-10-17 BattleBeast281 entry in `Open issues` is marked superseded by 324 so nobody revives the 281 animation.
- **Check:** —

### L07b-0065 · —
- **Path:** `14 Studio Production\Development Studies\Production and release\Migration compatibility across versions.md`
- **Gist:** Data or protocol migrations need an explicit mixed-version window: expand, adopt, retire, with retry-safe and rollback-aware steps.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — persistent-data migration; the cut stores no player data and its spec is read-only per version.
- **Check:** —

### L07b-0066 · —
- **Path:** `14 Studio Production\Development Studies\Production and release\Package updates without surprise changes.md`
- **Gist:** Packages propagate changes to every consumer; pick an update policy per dependency, record revisions and test each context before broad updates.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — package policy; `Beast324Assets` is a plain copy of 281 parts, not a package, so nothing can update under the cut.
- **Check:** —

### L07b-0067 · global
- **Path:** `14 Studio Production\Development Studies\Production and release\Reviewable change boundaries.md`
- **Gist:** Each change needs a clear reason and a limited, reversible surface; do not mix visuals, architecture and balance, and compare current files first.
- **Verdict:** APPLIED
- **Applies to:** brief §9.1; C7 §1.1, §8; QA-CON-04, QA-CON-05, QA-REG-03
- **How:** 324 is presentation only: new copied modules plus five one-block edits (config, client, `Cutscenes324`, cues, streaming); Range/aim/damage values are copied from the existing Battle Beast entry, not retuned. Phase C reads each live script immediately before its exact-string edit, so concurrent work is not overwritten.
- **Check:** QA-CON-04, QA-REG-03

### L07b-0068 · global
- **Path:** `14 Studio Production\Development Studies\Production and release\Rollback across code config and data.md`
- **Gist:** Rollback must list code, config, assets and data layers separately, with the operator, the impact and a check after restoring.
- **Verdict:** APPLIED
- **Applies to:** C7 §8.6; UltimateConfig101; UltimateBackups; QA-LIF-07
- **How:** The cut has three rollback layers and no data layer: the attribute `BattleBeast324 = false` (instant), restoring each edited script from `<Name>_pre324v`, and deleting the 324 modules and `Beast324Assets`. After any layer, QA-LIF-07's check (old ultimate behaviour, no errors) is rerun; the owner publishes.
- **Check:** QA-LIF-07, QA-REG-03

### L07b-0069 · global
- **Path:** `14 Studio Production\Development Studies\Production and release\Source of truth and artifact lineage.md`
- **Gist:** Name the authoritative artifact for each decision and keep a lineage from runtime reference back to the exact source revision.
- **Verdict:** APPLIED
- **Applies to:** Beast324Assets; C7 §0.1, §7; QA-CON-05
- **How:** Runtime truth is the live place (Phase C re-reads it); the 22:00 recovery save and the staged 323 sources are older evidence; set facts come from the 281 manifests. Proposal for C7: every part copied into `Beast324Assets` carries an attribute `From281` with its source path, mirroring 322's `From322`, so the copy can be traced and reverted.
- **Check:** QA-CON-05

### L07b-0070 · global
- **Path:** `14 Studio Production\Development Studies\Production and release\Tool and plugin evaluation before adoption.md`
- **Gist:** Adopt a tool only for a named bottleneck after an isolated round trip, checking the installed version, licensing and destructive defaults.
- **Verdict:** CONSTRAINT
- **Applies to:** C4 §1.7 (VFX Forge); C2 (Eclipse); brief §1.2-10
- **How:** No new plugin is installed for 324. VFX Forge and Eclipse are used only as authoring aids whose values are typed into `BeastFX324`/`BeastData324`; the installed versions are read before use (see L07b-0159), and nothing depends on a plugin at runtime.
- **Check:** QA-CON-05

### L07b-0071 · —
- **Path:** `14 Studio Production\Knowledge\Development\Production routes.md`
- **Gist:** A list of cross-discipline note pairs that share a production dependency, such as camera lease with movement lease.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation between disciplines; the pairs it names that bear on the cut have their own entries in B07a/B07b.
- **Check:** —

## 10 Optimization and QA\Development Studies\Quality assurance

### L07b-0072 · global
- **Path:** `10 Optimization and QA\Development Studies\Quality assurance\Behavior oracles before automation.md`
- **Gist:** A test needs an independent oracle of the correct result; repeating the implementation's formula lets both share one mistake.
- **Verdict:** APPLIED
- **Applies to:** QA324; C8 §5.1; QA-FPS-02, QA-CON-02, QA-ANI-19
- **How:** C8's rate oracle recomputes the τ table of brief §8.2 from the rate keys and holds without calling `C.Tau`, and probes compare against it (τ 6.5100, 6.7000, 6.8375, 7.0875, 7.3375, 15.9708). Each probe also has a known-bad control (C8 §6), so a green result proves rejection works.
- **Check:** QA-FPS-02, QA-CON-02

### L07b-0073 · global
- **Path:** `10 Optimization and QA\Development Studies\Quality assurance\Cancellation matrix for temporary features.md`
- **Gist:** List every way a temporary feature can end and define the camera, input, sound, effect and callback state for each ending.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324; C8 §3.2, §8 Session C; QA-LIF-03, QA-LIF-05
- **How:** QA-LIF-03 interrupts at 1.0, 6.5, 8.99, 9.31 and 13.0. Proposal for C8: add 0.15 (inside the readiness black, before stage ready) and 17.85 (after restore, before 18.00), plus caster leave, target leave and a second ultimate taking the lease; each must leave camera, `MouseBehavior`, HUD, letterbox, sounds and Lighting as the snapshot.
- **Check:** QA-LIF-03, QA-LIF-05

### L07b-0074 · global
- **Path:** `10 Optimization and QA\Development Studies\Quality assurance\Evidence labels and test completion.md`
- **Gist:** Label evidence by the work actually done (read, sampled, viewed, static, runtime); a failed test plus an edit stays open until rerun.
- **Verdict:** APPLIED
- **Applies to:** C8 §9, §10; this ledger's header
- **How:** Every QA line in the evidence pack carries its label (static, Edit harness, Edit proxy timing, owner Play) and a probe that failed then had a fix is reported only after it reruns green. Reference receipts keep `description` for the comic splash, which nobody has seen as a file.
- **Check:** QA-VIS-04

### L07b-0075 · —
- **Path:** `10 Optimization and QA\Development Studies\Quality assurance\INDEX.md`
- **Gist:** Index of the quality assurance studies.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation only; the batch's QA notes have their own entries (L07b-0072…0088).
- **Check:** —

### L07b-0076 · B9, S09
- **Path:** `10 Optimization and QA\Development Studies\Quality assurance\Input switching and focus recovery.md`
- **Gist:** Test device switches during menus, cutscenes and actions; hidden controls must not consume input and held buttons must not fire on return.
- **Verdict:** REFERENCE
- **Applies to:** B9; BeastDirector324 restore; C8 §8 Session C
- **How:** Informs the return at 17.80–18.00: the director restores `MouseBehavior` and camera only; input handling belongs to existing systems. Proposal for C8: Session C adds "hold W and M1 through the end of the scene"; pass = no stray attack or lurch on the first gameplay frame, and the camera does not snap.
- **Check:** QA-LIF-02

### L07b-0077 · global
- **Path:** `10 Optimization and QA\Development Studies\Quality assurance\Minimal reproduction and state capture.md`
- **Gist:** Bug reports record build, hero, map, input, start state, actions and expected versus observed; narrow to the first divergence.
- **Verdict:** APPLIED
- **Applies to:** C8 §7.4 defect log; BeastUltPreview324 `step`
- **How:** Each defect row records the module fingerprints, target hero and scale, real t and τ, frame pattern (30/60/144/irregular) and shot; it is reproduced with the harness `step t` on that exact frame before any fix, and re-run after the fix with the neighbouring frames.
- **Check:** QA-FPS-01

### L07b-0078 · global
- **Path:** `10 Optimization and QA\Development Studies\Quality assurance\Multi client observation matrices.md`
- **Gist:** Build a matrix of roles (attacker, target, bystander, late observer) against event stages; viewpoints may differ in look but never in outcome.
- **Verdict:** APPLIED
- **Applies to:** C8 §3.6; QA-NET-01, QA-NET-02, QA-DMG-01
- **How:** Rows request → Start → 9.30 damage → restore; columns caster, target, bystander, late joiner. Caster and target both run the director; the bystander builds nothing; a late joiner enters mid-scene only if a participant. Proposal for C8: an optional owner session in Studio's two-player local server, so caster and target clients are both human.
- **Check:** QA-NET-01, QA-NET-02

### L07b-0079 · global
- **Path:** `10 Optimization and QA\Development Studies\Quality assurance\Network adversity without changing rules.md`
- **Gist:** Under delay, old confirmations must not damage new targets or restart ended camera sequences; test with recorded simulation settings.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324 `new()`; C7 §5.1, §5.9; QA-NET-02, QA-LIF-05
- **How:** The director refuses a second Start for an id it already played or a payload arriving after its own end, and a late start enters at the current shot (QA-NET-02). Proposal for C8: one optional owner run with Studio's incoming replication lag at 0.25 s, checking that the client still joins at the right shot and the server damage time stays in [9.30, 9.45].
- **Check:** QA-NET-02, QA-DMG-01

### L07b-0080 · global
- **Path:** `10 Optimization and QA\Development Studies\Quality assurance\Regression boundaries for approved behavior.md`
- **Gist:** Protect approved locomotion, UI, controls and the G-only rule as fixed baselines, checked against the current revision.
- **Verdict:** CONSTRAINT
- **Applies to:** brief §1.3; C8 §4.6; QA-CON-04, QA-CON-05, QA-REG-03, QA-LIF-07
- **How:** The protected list is fingerprinted before and after: all 323 modules (Spider-Man's cut byte-identical), `UltimateService101`, `CinematicActors104`, `Anim323`, `LocoPack322`, `LocomotionMotion178`, `CombatTiming324`, `HeroPower323` and the Batman files. With the switch false, Battle Beast's G is exactly as before.
- **Check:** QA-CON-04, QA-CON-05, QA-LIF-07

### L07b-0081 · global
- **Path:** `10 Optimization and QA\Development Studies\Quality assurance\Release acceptance with unresolved defects.md`
- **Gist:** Release decisions need explicit criteria and an honest, classified defect list; cosmetic issues may ship, control or data failures may not.
- **Verdict:** APPLIED
- **Applies to:** C8 §10; brief §12; UltimateConfig101 kill switch
- **How:** Proposal for C8: the report marks blocking classes. Any failure of QA-LIF-02/03 (restore), QA-DMG-01, QA-CON-04/05 or QA-VFX-07 keeps `BattleBeast324 = false`; cosmetic failures (a QA-VIS note, a probe margin) may ship with the switch on and are listed under FOUND with their mitigation.
- **Check:** QA-LIF-02, QA-DMG-01

### L07b-0082 · global
- **Path:** `10 Optimization and QA\Development Studies\Quality assurance\Respawn and character replacement testing.md`
- **Gist:** Respawn is a boundary; the new character must not inherit old camera, sound, animation or restrictions, checked over several cycles.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324 restore; C8 §8 Session C; QA-LIF-03
- **How:** Session C resets the caster mid-scene; pass = the new character has the gameplay camera, HUD, no letterbox and no stale sounds, and the doubles are gone. Proposal for C8: repeat the reset three times in one session, since a duplicated subscription would only show on the second or third cycle.
- **Check:** QA-LIF-03, QA-LIF-04

### L07b-0083 · global
- **Path:** `10 Optimization and QA\Development Studies\Quality assurance\Risk based test selection.md`
- **Gist:** Spend testing where failure costs most and uncertainty is highest; pick a normal path, a boundary and an interruption, and say why others were omitted.
- **Verdict:** APPLIED
- **Applies to:** C8 §3; QA-LIF-03, QA-ANI-10, QA-CAM-10
- **How:** Highest risk for this cut: camera and Lighting restore (QA-LIF-02/03), the clash contacts across target scale (QA-ANI-10 at 0.8–2.0), the slow-motion clock (QA-ANI-19, QA-VFX-09) and protected bytes. The report states omitted cases with reasons: scales above 2.0 (known 323 limit), phones, and two human clients unless the owner runs them.
- **Check:** QA-ANI-10, QA-LIF-03

### L07b-0084 · global
- **Path:** `10 Optimization and QA\Development Studies\Quality assurance\Security regression at interaction boundaries.md`
- **Gist:** A button is not an authorisation boundary; test invalid, repeated and stale requests and confirm rejections leave state unchanged.
- **Verdict:** CONSTRAINT
- **Applies to:** UltimateService101 (unchanged); BeastDirector324; QA-CON-04, QA-CON-05
- **How:** The cut adds no client-to-server path: activation, target choice and the 9.30 damage stay in the untouched `UltimateService101`, and the 324 client modules contain no RemoteEvent or RemoteFunction. The director is built only from a server Start, so nothing expensive is created before authorisation.
- **Check:** QA-CON-04, QA-CON-05

### L07b-0085 · global
- **Path:** `10 Optimization and QA\Development Studies\Quality assurance\Static analysis and runtime evidence.md`
- **Gist:** Static diagnostics and runtime tests answer different questions; record baseline warnings and say which branches actually ran.
- **Verdict:** APPLIED
- **Applies to:** C8 §3.1, §4; QA-CON-05; Phase C rules
- **How:** Static checks run offline on the staged sources (purity, no remotes, no Animation instances, no stray asset ids, no mid-line comments), not through Studio Script Analysis, which stays off on this PC because it used about 15 GB. The Edit harness supplies runtime evidence; the report lists unexecuted branches (for example the mace-detach fallback if unused).
- **Check:** QA-CON-05

### L07b-0086 · global
- **Path:** `10 Optimization and QA\Development Studies\Quality assurance\Test data and repeatable fixtures.md`
- **Gist:** A repeatable test needs a known minimal fixture, its revision recorded, a restored environment afterwards and recorded seeds.
- **Verdict:** APPLIED
- **Applies to:** BeastUltPreview324 `setup`/`teardown`; ActorsShim324; C8 §4.2, §5.16
- **How:** Fixtures are the shim doubles at scales 0.8, 1.0, 1.3, 1.6, 2.0 plus a Thragg-named target, built through the real `setup` path; `teardown` must leave nothing (census). Any random stream (motes, grain jitter) uses a fixed seed per scene so two runs match (QA-LIF-04).
- **Check:** QA-LIF-04, QA-ANI-10

### L07b-0087 · global
- **Path:** `10 Optimization and QA\Development Studies\Quality assurance\Test doubles and service failure boundaries.md`
- **Gist:** Simulated services narrow what a test proves; list every substitution beside its result and keep a real integration check.
- **Verdict:** APPLIED
- **Applies to:** ActorsShim324; C8 §5.14; QA-ACC-04, QA-PERF-01
- **How:** The Edit results list their substitutions: `ActorsShim324` stands in for `CinematicActors104`, `ReducedMotionEnabled` is stubbed through the flag table, timing is an Edit proxy, and audio is not heard. Each substituted item has a matching owner Play check in Sessions A–C.
- **Check:** QA-ACC-04, QA-PERF-01

### L07b-0088 · S04, global
- **Path:** `10 Optimization and QA\Development Studies\Quality assurance\Visual regression with matched conditions.md`
- **Gist:** Compare images only under matched camera, FOV, viewport, settings, lighting and time; pair stills with normal-speed playback and judge invariants.
- **Verdict:** APPLIED
- **Applies to:** C8 §7.3; QA-VIS-01, QA-VIS-02, QA-VIS-03; QA-CAM-10
- **How:** Every still is taken from the shot camera at a fixed real t (S04 at 8.25, K-05 at 9.00, K-06 at 9.30…) at 16:9 with the graphics level and tier recorded, beside its receipt; particles vary, so the judged invariants are the unobscured fists, torsos and sun core, then the normal-speed recording confirms timing.
- **Check:** QA-VIS-02, QA-CAM-10

## 10 Optimization and QA\Development Studies\Security and abuse

### L07b-0089 · global
- **Path:** `10 Optimization and QA\Development Studies\Security and abuse\A trust map for every consequential action.md`
- **Gist:** Trace every consequential action from entry point to mutation, listing what the client may choose and what the server derives.
- **Verdict:** CONSTRAINT
- **Applies to:** UltimateService101; UltimateConfig101; QA-CON-04
- **How:** In the G row of the trust map the client chooses nothing the cut depends on: the server picks the target, the time base and the single damage. The 324 work changes only presentation and one config block, so the trust map is unchanged.
- **Check:** QA-CON-04

### L07b-0090 · —
- **Path:** `10 Optimization and QA\Development Studies\Security and abuse\Admin commands with narrow capabilities.md`
- **Gist:** Admin tools need an allowlist of explicit, authenticated, audited operations, never generic dynamic execution.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — admin tooling; the cut's QA attribute `BeastQA324FX` is Studio-only and read only by the Edit harness.
- **Check:** —

### L07b-0091 · global
- **Path:** `10 Optimization and QA\Development Studies\Security and abuse\Defensive fuzzing of request handlers.md`
- **Gist:** Feed validators bounded malformed cases locally and check independent invariants: rejected input changes nothing and stays cheap.
- **Verdict:** APPLIED
- **Applies to:** BeastChoreography324 `C.Validate`; C8 §4.3 (H26); QA-CON-02
- **How:** C8's validator mutations (wrong contact, wrong hold, shifted rate key, `clock = "tau"` on S04) are a fuzz set for the spec. Proposal for C8: add NaN and ±inf in a key time, a negative duration, a hold of 0 frames and an unknown space name; each must fail validation and play the fallback, never error.
- **Check:** QA-CON-02

### L07b-0092 · —
- **Path:** `10 Optimization and QA\Development Studies\Security and abuse\Economy validation from catalogue to committed grant.md`
- **Gist:** Prices and grants come from the server catalogue with atomic, idempotent debit-and-grant; reveals never decide rewards.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — shop and pack economy; the ultimate touches no currency or inventory.
- **Check:** —

### L07b-0093 · global
- **Path:** `10 Optimization and QA\Development Studies\Security and abuse\Finite numbers units and range validation.md`
- **Gist:** Check numbers are finite before range checks, make units explicit, and normalise only after validation.
- **Verdict:** APPLIED
- **Applies to:** BeastData324 `timeRate`, `events.holds`; C7 §6.3; QA-CON-02, QA-FPS-02
- **How:** The spec mixes three units: real seconds (cuts, cues), τ seconds (bodies) and frames (holds 3 and 4 at 60 fps = 0.0500 and 0.0667 s). `C.Validate` checks every time is finite and inside [0, 18], converts holds once with `/60`, and rejects a body key written in real t (any body key above τ 15.9708).
- **Check:** QA-CON-02, QA-FPS-02

### L07b-0094 · K-06, global
- **Path:** `10 Optimization and QA\Development Studies\Security and abuse\Hit plausibility beyond a claimed target.md`
- **Gist:** A named target is only a claim; the server checks actor, reach and protection, and never accepts a cinematic remnant as a roster actor.
- **Verdict:** CONSTRAINT
- **Applies to:** K-06; BeastStage324; CinematicActors104 doubles; C7 §5.4; QA-CON-05, QA-DMG-01
- **How:** The doubles exist only on participant clients, carry no CollectionService tags or player-character markers, and live 127k studs from any arena, so no server query or hit validator can mistake them for the real target. The 9.30 damage is applied by `UltimateService101` to the real target it chose.
- **Check:** QA-DMG-01, QA-NET-01

### L07b-0095 · —
- **Path:** `10 Optimization and QA\Development Studies\Security and abuse\Incident containment without destroying evidence.md`
- **Gist:** Stop the harmful operation while preserving logs and snapshots; containment, code rollback and data repair are separate decisions.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — containment by the `BattleBeast324` switch is L07b-0062; the cut has no data to reconcile, and its reason codes stay in Output for diagnosis.
- **Check:** —

### L07b-0096 · —
- **Path:** `10 Optimization and QA\Development Studies\Security and abuse\INDEX.md`
- **Gist:** Index of the security and abuse notes grouped by trust boundary, game rules, privileged surfaces and recovery.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation index; its member notes have their own entries (L07b-0089…0106).
- **Check:** —

### L07b-0097 · —
- **Path:** `10 Optimization and QA\Development Studies\Security and abuse\Proportional enforcement and false-positive recovery.md`
- **Gist:** Refuse invalid effects first and escalate only on strong, reviewable evidence; heuristics such as movement anomalies need authored-motion context.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — anti-cheat consequences; the cut never moves the real characters (only client doubles move), so no movement heuristic sees it.
- **Check:** —

### L07b-0098 · —
- **Path:** `10 Optimization and QA\Development Studies\Security and abuse\Rate limits that reflect operation cost.md`
- **Gist:** Rate limits protect server work, including rejected requests, separately from gameplay cooldowns, scoped per player and operation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — request throttling; the cut adds no client requests and the ultimate's activation path is unchanged.
- **Check:** —

### L07b-0099 · —
- **Path:** `10 Optimization and QA\Development Studies\Security and abuse\Release and entitlement gates on the server.md`
- **Gist:** Release, staff, ownership and bot exceptions are server-enforced at selection and at each dependent action.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — roster entitlement; who may play Battle Beast is the existing release policy, which 324 does not touch.
- **Check:** —

### L07b-0100 · —
- **Path:** `10 Optimization and QA\Development Studies\Security and abuse\Replay resistance for claims and completions.md`
- **Gist:** Bind consequential claims to server-issued identity and scope deduplication to the consequence's lifetime.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — ignoring a repeated Start id is L07b-0079; the director keeps only its current scene id, so the history stays bounded.
- **Check:** —

### L07b-0101 · —
- **Path:** `10 Optimization and QA\Development Studies\Security and abuse\Secrets and external-service boundaries.md`
- **Gist:** Keep credentials server-side in the secret store, fix destinations on the server and never log sensitive request details.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — external services; the cut makes no HTTP calls and uses no credentials.
- **Check:** —

### L07b-0102 · global
- **Path:** `10 Optimization and QA\Development Studies\Security and abuse\Security telemetry that supports investigation.md`
- **Gist:** Logs should record compact reason codes, session, operation and rule version, bounded in volume and without raw payloads.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324 reason codes; C7 §5.8; QA-LIF-06, QA-LIF-07
- **How:** The director prints each reason code once per client (`fallback`, `standins`, `lease-foreign`, `killswitch`…) with the spec version 324, never the payload or player data, so a burst of activations cannot flood Output; Session C reads those lines after Play stops.
- **Check:** QA-LIF-06

### L07b-0103 · global
- **Path:** `10 Optimization and QA\Development Studies\Security and abuse\Structural validation before expensive work.md`
- **Gist:** Reject malformed input with cheap type and shape checks before searches, loads or raycasts, and summarise rejections.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324 `new(payload)`; C7 §5.2, §5.7
- **How:** `new()` first checks the payload shape (caster and target are Models with a Humanoid and HumanoidRootPart, `id` a string) and the spec version, before cloning doubles, preloading or building the stage; a failure prints one reason code and exits (or plays the minimal fallback if the server clock is already running).
- **Check:** QA-LIF-06, QA-CON-02

### L07b-0104 · global
- **Path:** `10 Optimization and QA\Development Studies\Security and abuse\Third-party scripts and asset dependency review.md`
- **Gist:** Imported assets and plugins may carry code; enumerate executable descendants, record source and version, and keep a removal plan.
- **Verdict:** CONSTRAINT
- **Applies to:** Beast324Assets; C7 §7.2; QA-CON-05
- **How:** No third-party asset or plugin is added. Proposal for C7: the asset copy step asserts that `Beast324Assets` contains no Script, LocalScript or ModuleScript descendants (the 281 import should hold only meshes, parts, decals and textures) and reports the class census.
- **Check:** QA-CON-05

### L07b-0105 · S08b, S09
- **Path:** `10 Optimization and QA\Development Studies\Security and abuse\User text filtering and authored-content review.md`
- **Gist:** Player text needs platform filtering; authored lines and textures need the owner's stricter moderation review before use.
- **Verdict:** CONSTRAINT
- **Applies to:** C5 VO and subtitles; S08b, S09; QA-AUD-02; brief §1.2-11/12
- **How:** Any subtitle is the exact text of an existing Battle Beast line, checked against the moderation list (no "kill", "blood", "die" or harm wording), and the cut adds no text to any texture. If no line exists, there is no subtitle.
- **Check:** QA-AUD-02

### L07b-0106 · —
- **Path:** `10 Optimization and QA\Development Studies\Security and abuse\World interactions need the same trust boundary.md`
- **Gist:** Prompts and clickable world objects need the same server validation as remotes, including current map membership.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — world prompts; the cut's set has no prompts, click detectors or touch triggers.
- **Check:** —

## 14 Studio Production\Knowledge\Development

### L07b-0107 · —
- **Path:** `14 Studio Production\Knowledge\Development\Sources and evidence.md`
- **Gist:** Source list for the 2026-10-15 development notes, with the statement that no footage was watched and no scripts were inspected for them.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — a citation index; its evidence boundary is why entries here treat these notes as guidance, not verified behaviour.
- **Check:** —

## 11 UI and UX\Development Studies\UI and accessibility

### L07b-0108 · —
- **Path:** `11 UI and UX\Development Studies\UI and accessibility\Color meaning with redundant labels.md`
- **Gist:** Rarity and ability-type colours need redundant text or symbols so colour alone never carries a decision.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — menu and HUD colour coding; the cut hides the HUD and shows no coloured UI.
- **Check:** —

### L07b-0109 · S08b, S09
- **Path:** `11 UI and UX\Development Studies\UI and accessibility\Contrast over metal and moving worlds.md`
- **Gist:** Judge text contrast against the real moving background; white subtitles over a bright effect can vanish, so give critical text a backing.
- **Verdict:** APPLIED
- **Applies to:** S08b, S09; BeastDirector324 subtitles; C5 VO; QA-AUD-02, QA-ACC-07
- **How:** C5 §8.7 places Battle Beast's existing line in S08/S09 with 323's placement ("bottom centre inside the letterbox"), where the image behind is bright sun-lit sky and sand. Proposal for C7: make that mean on the black 10 % bar itself, never over the picture, so plain white keeps its contrast; check the text height fits the bar at 4:3 and 21:9.
- **Check:** QA-AUD-02, QA-ACC-07

### L07b-0110 · —
- **Path:** `11 UI and UX\Development Studies\UI and accessibility\Gamepad focus across nested panels.md`
- **Gist:** Controller navigation needs initial focus, predictable neighbours, a clear back action and focus restored after closing panels.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — menu navigation; the cut has no focusable UI.
- **Check:** —

### L07b-0111 · —
- **Path:** `11 UI and UX\Development Studies\UI and accessibility\Handoff records for exact visual values.md`
- **Gist:** UI handoffs record exact frame, variant, sizes, gradients, slants, strokes and shadows, plus every state, so nothing is approximated.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — Figma component handoff; the cut's only overlays (letterbox, fade, vignette) reuse 323's values.
- **Check:** —

### L07b-0112 · —
- **Path:** `11 UI and UX\Development Studies\UI and accessibility\Health trails and truthful damage reading.md`
- **Gist:** The red trailing health segment shows recent loss and must stay distinct from current health under rapid hits, healing and respawn.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — health bar behaviour; the HUD is hidden during the cut and its existing bar shows the 9.30 loss when it returns.
- **Check:** —

### L07b-0113 · —
- **Path:** `11 UI and UX\Development Studies\UI and accessibility\Hero cards that separate lore and gameplay.md`
- **Gist:** Hero cards should separate story identity, rarity, ownership and verified moveset values, using real renders without stars.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — selection cards; unrelated to the cutscene.
- **Check:** —

### L07b-0114 · —
- **Path:** `11 UI and UX\Development Studies\UI and accessibility\INDEX.md`
- **Gist:** Index of the eighteen UI and accessibility notes with one-line summaries.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation index; its member notes have their own entries (L07b-0108…0123).
- **Check:** —

### L07b-0115 · —
- **Path:** `11 UI and UX\Development Studies\UI and accessibility\Input glyphs that follow actual context.md`
- **Gist:** Control hints must show the binding usable now and hide while a cinematic or overlay owns input.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — control hints; all hints are hidden with the HUD for the whole cut.
- **Check:** —

### L07b-0116 · —
- **Path:** `11 UI and UX\Development Studies\UI and accessibility\Loading and stale data as explicit states.md`
- **Gist:** Interfaces must distinguish loading, missing, unavailable and empty, never showing placeholder values as confirmed data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — menu data states; the cut's own loading state is the readiness black (L07b-0015).
- **Check:** —

### L07b-0117 · —
- **Path:** `11 UI and UX\Development Studies\UI and accessibility\Localization expansion in fixed chrome.md`
- **Gist:** Translations change length and word order; store whole messages and let fixed chrome grow or wrap safely.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — UI string layout; the cut shows at most one existing subtitle line.
- **Check:** —

### L07b-0118 · —
- **Path:** `11 UI and UX\Development Studies\UI and accessibility\Owned equipped and purchase states.md`
- **Gist:** Shop cards must show whether an action spends, equips or inspects, and never celebrate an unconfirmed grant.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — shop states; unrelated to the cutscene.
- **Check:** —

### L07b-0119 · —
- **Path:** `11 UI and UX\Development Studies\UI and accessibility\Preferred text size without hidden clipping.md`
- **Gist:** Larger preferred text can clip in fixed containers; TextScaled ignores the preference, so adaptations need explicit design.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — menu typography; the subtitle keeps 323's drawing (C5 §8.7).
- **Check:** —

### L07b-0120 · —
- **Path:** `11 UI and UX\Development Studies\UI and accessibility\Responsive layout with an approved baseline.md`
- **Gist:** Keep the approved canvas at its size and specify how groups adapt across narrow, wide and short viewports.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — HUD and menu layout; the letterbox and framing across aspects are QA-ACC-07 and QA-CAM-05.
- **Check:** —

### L07b-0121 · S08b, S09, K-06
- **Path:** `11 UI and UX\Development Studies\UI and accessibility\Subtitle lanes and audio independence.md`
- **Gist:** Subtitles repeat speech but do not explain consequences; essential events must read without sound, and subtitle lanes must not collide.
- **Verdict:** APPLIED
- **Applies to:** K-05, K-06, K-07; S08b, S09; BeastDirector324; C5 §8.7; QA-VIS-01, QA-AUD-02, QA-ACC-08
- **How:** The decisive blow must read with sound off: QA-VIS-01's effects-off animatic is also watched muted (QA-ACC-08), and K-06 must still be the obvious winner. Proposal for C7: while the director is active it also suppresses the gameplay bottom-right voice-subtitle lane (a nearby bot's spawn line), so only the cinematic caption can appear.
- **Check:** QA-VIS-01, QA-AUD-02

### L07b-0122 · —
- **Path:** `11 UI and UX\Development Studies\UI and accessibility\Theme089 states before new visual surfaces.md`
- **Gist:** Define each component's states (selectable, owned, equipped, locked…) in Theme089 variants before adding texture or motion.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — Theme089 components; the cut adds no UI component.
- **Check:** —

### L07b-0123 · —
- **Path:** `11 UI and UX\Development Studies\UI and accessibility\Touch intent and simultaneous actions.md`
- **Gist:** Touch layouts must support simultaneous move, camera and ability actions and end held actions cleanly when a finger leaves.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — touch controls; none are shown during the cut.
- **Check:** —

## 03 VFX\Development Studies\VFX production

### L07b-0124 · FX-*
- **Path:** `03 VFX\Development Studies\VFX production\An effect review matrix that finds different failures.md`
- **Gist:** Review each effect along the axes most likely to break it (angle, distance, lighting, concurrency, speed, interruption), not repeated ideal shots.
- **Verdict:** APPLIED
- **Applies to:** FX-SUN, FX-LAUNCH, FX-CLASH, FX-BOOM, FX-CRASH, FX-ROAR; C8 §7; QA-VIS-01…03
- **How:** Proposal for C8: one named question per effect row: FX-SUN across S02/S04/S09 angles (does the core stay in the gap?); FX-LAUNCH rocks at rate 0.1 (do they hang, QA-VIS-03?); FX-BOOM with the lens inside the dome in S06; FX-CRASH on the crater lip; FX-CLASH interrupted at 9.01; each logged with condition, result and fix.
- **Check:** QA-VIS-03, QA-LIF-03

### L07b-0125 · FX-CLASH, FX-BOOM
- **Path:** `03 VFX\Development Studies\VFX production\Asset readiness and honest visual fallbacks.md`
- **Gist:** Plan first-use presentation for effects whose textures may not be ready; fallbacks must already be loaded and late assets must not spawn obsolete effects.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324 preload; BeastFX324; FX-CLASH, FX-BOOM, FX-SUN; QA-LIF-06
- **How:** The director's preload list includes every texture of the essential contact layers (`flareCore`, `ringBright`, `shockFront`, `VFX_shockwave_ring`, `ring_soft`) so the 9.00 and 9.30 stacks never appear blank on a cold first run; Session A's very first activation in a fresh server is the check. Emitters are created at `new()`, never on a late asset callback.
- **Check:** QA-LIF-06, QA-VIS-02

### L07b-0126 · FX-CLASH, FX-BOOM
- **Path:** `03 VFX\Development Studies\VFX production\Assigning one visual responsibility to each effect layer.md`
- **Gist:** Give every layer one job (volume, direction, edge break, recent motion) so the effect still reads when optional layers are hidden.
- **Verdict:** APPLIED
- **Applies to:** FX-CLASH, FX-BOOM, FX-CRASH; C4 §4.8–4.10, §6; QA-VIS-01
- **How:** C4's K-06 stack maps one message per layer: flare = the contact, rings = the shock across the axis, sparks and crescents = direction d₆, dome and wall = scale, peels and pillar = consequence. Proposal for C8: QA-VIS adds an "essential layers only" still at 9.00 and 9.30 that must still show who hits whom and the direction.
- **Check:** QA-VIS-02

### L07b-0127 · FX-DIVE, FX-SUN
- **Path:** `03 VFX\Development Studies\VFX production\Beam tangents and moving endpoint stability.md`
- **Gist:** Beam curvature comes from attachment orientation and curve sizes; a rotating source can flip a tangent and kink the beam.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324 beams; FX-DIVE, FX-SUN; C4 §2.4, §4.6
- **How:** Any Beam C4 uses (sun rays, dive air streaks) gets both attachments in a static or root-aligned frame, never on a spinning limb, and `CurveSize0 = CurveSize1 = 0` unless a bow is authored, so the S04 orbit and the foe's tip-over cannot flip a tangent. Endpoint shortening near contact is checked at 9.00.
- **Check:** QA-VIS-02

### L07b-0128 · global
- **Path:** `03 VFX\Development Studies\VFX production\Clearing trail history at discontinuous movement.md`
- **Gist:** Trails record history, so relocations, respawns and cinematic teleports need an explicit clear or they bridge unrelated places.
- **Verdict:** APPLIED
- **Applies to:** BeastStage324 doubles; CinematicActors104; C7 §5.4; QA-LIF-01, QA-VIS-01
- **How:** The doubles are cloned from live characters and moved 127k studs to O324; any Trail in a target's costume or kit (speedster ribbons, cape trails) would draw a bridge across the world. Proposal for C7: after placing each double, disable or `Clear()` every Trail and `Clear()` every ParticleEmitter it carries, and repeat on any root jump (shot cut or hold release).
- **Check:** QA-VIS-01, QA-LIF-01

### L07b-0129 · S04, S05, FX-SUN, FX-CLASH, FX-BOOM
- **Path:** `03 VFX\Development Studies\VFX production\Concurrent effects and palette collision.md`
- **Gist:** Overlapping effects merge into white patches; keep a distinct structural shape per effect and reserve the brightest accent for the meaningful release.
- **Verdict:** APPLIED
- **Applies to:** S04, S05; FX-SUN, FX-CLASH, FX-BOOM, FX-ROAR; C4 §1.2, §6; QA-VFX-06
- **How:** At K-05/K-06 the flares sit beside the pale-tawny sun core, so the two must differ by shape (the sun a soft disc with halo, the clash flare plus rays and rings with dark warm twins), and only K-06 reaches the brightest value (C4's single brightest moment). FX-ROAR's flat rings stay sand-coloured so they never read as a second boom.
- **Check:** QA-VFX-06, QA-VIS-02

### L07b-0130 · FX-BOOM, FX-CRASH
- **Path:** `03 VFX\Development Studies\VFX production\Flipbook fallback that preserves the effect message.md`
- **Gist:** Flipbooks can be disabled under memory pressure, so an essential cue needs a simpler layer with the same origin, direction and timing.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324; C4 §1.3, §9.1; QA-ACC-06
- **How:** Rule for C4's rows: any emitter with `FlipbookLayout` other than None is decorative; the contact's origin, direction and phase are always carried by a static-texture layer in the same row (`flareCore`, `ringBright`, `shockFront`), so a disabled flipbook only removes inner turbulence, never the hit.
- **Check:** QA-ACC-06, QA-VIS-02

### L07b-0131 · S06, FX-*
- **Path:** `03 VFX\Development Studies\VFX production\Flipbook gutters and frame-edge contamination.md`
- **Gist:** Atlas frames need gutters and empty first and last frames, or small or distant particles show seams and pops.
- **Verdict:** REFERENCE
- **Applies to:** S06, S09; BeastFX324 texture bank; QA-VIS-01
- **How:** Only existing atlases are used, so the risk is in viewing, not authoring: check flipbook dust at its smallest on screen (S06's high wide, ≈ 4 % of frame height) and in S09's pull-out for rectangular borders or frame jumps; any atlas that shows seams is swapped for a static bank texture rather than re-authored.
- **Check:** QA-VIS-01

### L07b-0132 · FX-BOOM, FX-ROAR, FX-CRASH, FX-LAND1
- **Path:** `03 VFX\Development Studies\VFX production\Ground effects on slopes and broken surfaces.md`
- **Gist:** Ground rings cannot assume a flat plane; check the perimeter on steps and seams, and shrink the effect where ground is ambiguous.
- **Verdict:** APPLIED
- **Applies to:** FX-BOOM `ringGroundBig`, FX-ROAR, FX-CRASH, FX-LAND1; C4 §4.9, §4.12; QA-VIS-01
- **How:** The arena floor is flat only to r 59.5 (podium at 60–63). Proposal for C4: `ringGroundBig` (size 120 at about 9.60) must be ≥ 0.9 transparent before its edge reaches r 58, or it cuts the podium wall in S06; FX-ROAR's flat rings at y 0.1 start at the Rim, 5.5 studs from the crater centre, so they spread over the +z half only and never float over the crater hollow.
- **Check:** QA-VIS-01

### L07b-0133 · —
- **Path:** `03 VFX\Development Studies\VFX production\INDEX.md`
- **Gist:** Index of the VFX production notes with routes to the non-mesh production atlas, its expansion and the plugin training.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation index; the non-mesh atlas notes it links are in batch B08b.
- **Check:** —

### L07b-0134 · FX-*, S04, S05
- **Path:** `03 VFX\Development Studies\VFX production\Lighting responses for Gotham and Metropolis effects.md`
- **Gist:** Tune effects in the real map light; avoid white bloom, give bright-sky effects darker structural edges, and compare peak, midlife and tail.
- **Verdict:** APPLIED
- **Applies to:** FX-CLASH, FX-BOOM, FX-SUN; S04, S05, S06; C4 §1.2, §3.7; QA-VFX-06, QA-VFX-02
- **How:** The clash happens against bright sky, the hardest case: each pale layer keeps a dark warm twin and modest `LightEmission`, bloom stays at threshold 1.4, and the zebra probe (≤ 0.5 % clipped) is read at peak, at +6 frames and at the tail. A diagnostic still with post-processing off separates particle colour from grade.
- **Check:** QA-VFX-06, QA-VFX-02

### L07b-0135 · S08a, K-07
- **Path:** `03 VFX\Development Studies\VFX production\Mesh effect thickness and material responsibility.md`
- **Gist:** Mesh effects need real thickness and must be checked from back and grazing views; texture cannot supply a missing silhouette.
- **Verdict:** REFERENCE
- **Applies to:** S08a; FX-CRASH props (`BB281_Crater`, slabs); C4 §5.5; QA-VIS-01
- **How:** No mesh effects are used, but the solid props obey the same check: S08a looks up from inside the crater, so the `BB281_Crater` pieces and the heaved slabs are reviewed from below and at grazing angles for missing back faces or open seams (single-sided rendering).
- **Check:** QA-VIS-01

### L07b-0136 · FX-*
- **Path:** `03 VFX\Development Studies\VFX production\Quality tiers that preserve phase and threat meaning.md`
- **Gist:** A low tier tells the same story at the same time: keep origin, direction, active phase and ending, and drop only embellishment.
- **Verdict:** APPLIED
- **Applies to:** C4 §3.8; FX-CLASH, FX-BOOM, FX-LAUNCH; QA-ACC-01, QA-ACC-06
- **How:** C4 §3.8 already cites this note: Low keeps every contact core at a minimum count of 1, keeps 8 of the 12 hanging rocks and keeps all timings. Proposal for C8: QA-ACC-06 also checks that no frame from 9.00 to 9.05 or 9.30 to 9.37 is empty of contact particles at Low.
- **Check:** QA-ACC-06

### L07b-0137 · —
- **Path:** `03 VFX\Development Studies\VFX production\Reusable effect objects need a complete reset contract.md`
- **Gist:** Pooled effect objects must reset every visual property and reject callbacks from their previous owner via a generation id.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — L07b-0028 already decides no pooling and a per-scene token for delayed callbacks.
- **Check:** —

### L07b-0138 · FX-VAULT, FX-DIVE
- **Path:** `03 VFX\Development Studies\VFX production\Trail attachment frames and ribbon twisting.md`
- **Gist:** A trail's two attachments define the ribbon; a wrist twist can turn it edge-on or through the body, so place them on the intended edge.
- **Verdict:** REFERENCE
- **Applies to:** FX-VAULT, FX-DIVE; BeastFX324 ribbons; C4 §4.9 ("no limb smear"); QA-VIS-02
- **How:** C4 rightly puts no ribbon on the fists at K-05/K-06. If any body ribbon is kept (the vault's air shed or the foe's dive wake), its two attachments sit across the travel direction on the torso, not on a rotating limb, and are inspected effects-alone at the vault crest (0.55) and the tip-over (3.00–3.40) where the body rotates most.
- **Check:** QA-VIS-02

## 14 Studio Production\Knowledge\Development\World design

### L07b-0139 · S02, S03, S06, S09
- **Path:** `14 Studio Production\Knowledge\Development\World design\Atmospheric depth without erasing navigation cues.md`
- **Gist:** Atmosphere should layer depth by distance roles without hiding fighters or landmarks, and must not mask missing content.
- **Verdict:** APPLIED
- **Applies to:** S02, S03, S06, S09; BeastStage324 `Atmosphere`; C4 §2.5, §3.1; QA-VIS-01
- **How:** The warm haze may soften the mesas and cliffs, but the foe must stay legible at the cut's longest actor distances (the apex in S03's wide, roughly 100–130 studs from the lens). Proposal for C4: set Atmosphere density from a distance ladder (foe silhouette contrast checked at 60, 100 and 130 studs against the sky), and never raise haze to hide gaps beyond the cliffs.
- **Check:** QA-VIS-01

### L07b-0140 · B3, K-03, S03
- **Path:** `14 Studio Production\Knowledge\Development\World design\Clearance envelopes for walking turning and dashing.md`
- **Gist:** A route needs an envelope for moving, turning and camera, measured with the real body sizes, not just a stationary fit.
- **Verdict:** APPLIED
- **Applies to:** B3; K-03; S03; C2 §4, C3 §6; QA-ANI-13, QA-CAM-04
- **How:** The sprint line x = 0 passes the NW column (A x −5.1, shaft radius ≈ 2.1, surface at x ≈ −3.0) near z 45.7. At sB 1.5 his shoulder-to-arm half-width is about 3 studs, so the left arm reaches x ≈ −3.0 with no margin, before counting a plinth. Proposal for C2: bow the sprint path to x ≈ +1.0 between z 52 and 40 (back on x = 0 by z 30; screen direction unchanged) unless G1's measured shaft radius gives ≥ 0.3.
- **Check:** QA-ANI-13

### L07b-0141 · global
- **Path:** `14 Studio Production\Knowledge\Development\World design\Dark-map character separation without glowing avatars.md`
- **Gist:** Separate characters from backgrounds through composition and motivated light, never by making avatars glow.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324 actor lights; C4 §3.3; QA-VFX-04
- **How:** The two actor lights are motivated by the sun (warm key on Battle Beast, sun rim on the foe), brightness ≤ 2 and no `Highlight` outline; separation against the bright sky comes from the backlit silhouette and the dark warm sand, not from emissive bodies (owner: characters must not glow).
- **Check:** QA-VFX-04, QA-VIS-01

### L07b-0142 · —
- **Path:** `14 Studio Production\Knowledge\Development\World design\Energy barrier walls and ceiling as one readable boundary.md`
- **Gist:** The approved map edge is a plain animated ForceField wall and visible ceiling forming one continuous boundary.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — arena boundaries; the cut's set at O324 has no playable edge and shows no barrier.
- **Check:** —

### L07b-0143 · —
- **Path:** `14 Studio Production\Knowledge\Development\World design\Grapple anchors as authored route opportunities.md`
- **Gist:** Grapple anchors should be authored route opportunities that match the white aim-assist cue and lead to usable landings.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — grapple traversal; nobody grapples in the cut.
- **Check:** —

### L07b-0144 · S03, S06
- **Path:** `14 Studio Production\Knowledge\Development\World design\Ground material variation without patchwork noise.md`
- **Gist:** Ground should vary at broad, medium and local scales without a mosaic that hides fighters, foot contacts and effect rings.
- **Verdict:** REFERENCE
- **Applies to:** S03, S06; Beast324Assets ground (49 objects); FX-SPRINT, FX-BOOM; QA-VIS-01
- **How:** Informs the high and wide views: from S06 (y > 40) and S03's pull-back, check that the 281 sand floor's pieces read as one calm surface without visible tile seams, so the sprint puffs and `ringGroundBig` read on it; any seam goes to FOUND rather than being covered with dust.
- **Check:** QA-VIS-01

### L07b-0145 · S02, S06, S09
- **Path:** `14 Studio Production\Knowledge\Development\World design\Horizon construction that survives high viewpoints.md`
- **Gist:** Map edges need a complete horizon from high and cinematic cameras; fog must not be the only cover for missing scenery.
- **Verdict:** APPLIED
- **Applies to:** S02, S06, S09; Beast324Assets mesas, cliffs, far dunes, `BB281_Sky*`; C1 §6 backdrop audit; QA-VIS-01
- **How:** S02's lens near the apex (about y 90) and S06's high wide see far past the colosseum; C1's backdrop audit must confirm that the 10 mesas, 24 cliffs and far dunes close the horizon in those directions with no shell backsides or void, using a bright diagnostic look before the grade.
- **Check:** QA-VIS-01

### L07b-0146 · —
- **Path:** `14 Studio Production\Knowledge\Development\World design\INDEX.md`
- **Gist:** Index of the world design notes, treating arena art as a playable spatial system.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation index; its member notes have their own entries (L07b-0139…0153).
- **Check:** —

### L07b-0147 · —
- **Path:** `14 Studio Production\Knowledge\Development\World design\Reusable world kits with controlled local variation.md`
- **Gist:** Map kits share structure and collision contracts while allowing a few controlled local variations, without automatic package updates.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — map kit maintenance; the cut reuses the finished 281 set as plain copies.
- **Check:** —

### L07b-0148 · —
- **Path:** `14 Studio Production\Knowledge\Development\World design\Route choices with distinct costs and information.md`
- **Gist:** Route choices should differ in readable tactical ways such as distance, exposure and elevation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — arena route design; the cut has one authored path.
- **Check:** —

### L07b-0149 · —
- **Path:** `14 Studio Production\Knowledge\Development\World design\Sightline corridors and cover that agree with queries.md`
- **Gist:** Visible cover and query cover must agree, judged from fighter height and camera positions.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — combat sightlines; the cut's sightlines are the authored camera framings (C1).
- **Check:** —

### L07b-0150 · —
- **Path:** `14 Studio Production\Knowledge\Development\World design\Spawn approaches that reveal choices before exposure.md`
- **Gist:** Spawn approaches should orient players with a landmark and a route choice before exposing them to long sightlines.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — spawn layout; unrelated to the cutscene.
- **Check:** —

### L07b-0151 · K-01, K-07, S07, S08a
- **Path:** `14 Studio Production\Knowledge\Development\World design\Terrain-to-mesh joins in dusty Kahndaq streets.md`
- **Gist:** Join sand to foundations as an overlapping band with matching material; check seams, flicker and catches at low camera height.
- **Verdict:** APPLIED
- **Applies to:** K-01, K-07; S01, S07, S08a; FX-CRASH crater meshes; the planted mace; C4 §5.5, §5.7; QA-VIS-01
- **How:** The lowest lenses (S07 near the floor, S08a inside the crater, S01's landing) look straight at joins: the swapped-in `BB281_Crater` pieces on the sand floor and the mace head in the sand. Proposal for C4/C7: the crater rim sits a few hundredths of a stud proud of (or sunk under) the floor, never coplanar, so it cannot z-fight, and the mace head is sunk about 0.4 into the sand with the LAND1 dust covering the join.
- **Check:** QA-VIS-01

### L07b-0152 · —
- **Path:** `14 Studio Production\Knowledge\Development\World design\Vertical routes need readable landing and exit space.md`
- **Gist:** Vertical routes need readable approach, landing and exit space, with landing surfaces distinct from decorative roofs.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — traversal design; the cut's landings (K-01, K-08) are authored contacts covered by C2.
- **Check:** —

### L07b-0153 · global
- **Path:** `14 Studio Production\Knowledge\Development\World design\World acceptance routes before a detailed art sign-off.md`
- **Gist:** Accept maps with repeatable routes and separate evidence for navigation, camera, visibility, materials and content presence, reviewed in Studio.
- **Verdict:** APPLIED
- **Applies to:** brief §9.9 step 1; C1; C8 §7; QA-VIS-01, QA-CAM-04
- **How:** The shot cameras are the acceptance route: build step 1 runs the camera-only pass with mannequins through S01–S09 on the copied set (clearance, backdrop, screen direction) before any animation, and the same route is re-run after every set or prop change; the owner's rule that it is reviewed in Studio before "done" holds.
- **Check:** QA-CAM-04, QA-VIS-01

## Knowledge

### L07b-0154 · —
- **Path:** `14 Studio Production\Knowledge\Expansion audit.md`
- **Gist:** Record of the 2026-10-15 graph-organisation pass: hubs, concepts, counts, verification and remaining work.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — vault bookkeeping; no production rule for the cut.
- **Check:** —

### L07b-0155 · —
- **Path:** `14 Studio Production\Knowledge\Graph guide.md`
- **Gist:** How to read the Obsidian graph, colour groups and filters, and why node counts are not understanding.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — vault navigation guide.
- **Check:** —

### L07b-0156 · —
- **Path:** `14 Studio Production\Knowledge\INDEX.md`
- **Gist:** Knowledge home: topic hubs, practical reading paths, roster links, templates, comparisons, development library and playbook links.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation; the concepts its "cutscene loses the action" path names are in batch B07a.
- **Check:** —

## 13 Tools and Plugins\Plugin Training

### L07b-0157 · —
- **Path:** `13 Tools and Plugins\Plugin Training\Blender exchange and source limits.md`
- **Gist:** Source review of the Eclipse–Blender companion (axis, unit, FPS and quaternion handling) and a proposed round-trip witness; nothing installed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — no Blender exchange is planned for 324 (no new meshes, key poses typed in data); if C2 does route a pose through Blender, this witness test applies first.
- **Check:** —

### L07b-0158 · global, K-05, K-06
- **Path:** `13 Tools and Plugins\Plugin Training\Eclipse and Forge synchronization.md`
- **Gist:** Use one cue sheet with frame, FPS, seconds and cue ids; give root, pose and camera one owner each; no assumed Eclipse-to-Forge link.
- **Verdict:** APPLIED
- **Applies to:** brief §8.3 events; BeastData324; BeastFX324; C1 shake; C4 §1.7; C7 §6.4; QA-FPS-02, QA-VFX-08
- **How:** The brief's event table is the one cue sheet (real t, τ, zero-based 60 fps frames: 9.00 = frame 540, the hold ends at frame 543); Forge only supplies preset values typed into `BeastFX324`, never runtime calls or a second camera shake (shake belongs to C1 on real t). Origins are explicit: FX-CLASH world-fixed at K, FX-CRASH dust at X.
- **Check:** QA-VFX-08, QA-CAM-08

### L07b-0159 · FX-*
- **Path:** `13 Tools and Plugins\Plugin Training\Forge installed-runtime compatibility.md`
- **Gist:** The place's EmitModule offers init, deinit and emit with a Finished promise but no Clear; never assume upstream API or call deinit per cutscene.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastFX324; C4 §1.7; C7 §4; QA-LIF-02, QA-LIF-03, QA-VFX-05
- **How:** `BeastFX324` (copied from `SpiderFX323U`) creates and destroys its own emitters and never requires `EmitModule`, so its cleanup does not depend on a Clear the local runtime lacks. If C4 ever routes a preset through `EmitModule`, that is a C7 change needing its own cancel test; `deinit` is never called by the cut.
- **Check:** QA-LIF-03, QA-VFX-05

### L07b-0160 · FX-CLASH, FX-BOOM, FX-*
- **Path:** `13 Tools and Plugins\Plugin Training\Forge non-mesh authoring playbook.md`
- **Gist:** Author each non-mesh effect from cause, origin, direction, required read and ending; build the contact core without shake or bloom, then add layers.
- **Verdict:** APPLIED
- **Applies to:** FX-CLASH, FX-BOOM, FX-LAUNCH, FX-CRASH; C4 §1.7, §4; QA-VIS-02, QA-VFX-08
- **How:** Each C4 row states those five answers (FX-BOOM: caused by K-06, origin the fist-chest point, force along d₆, read "he won", ends with the dome by about 10.5). When Forge values are transcribed, `EmitDelay`, `EmitCount`, `EmitDuration` and `Lifetime` are copied as separate fields (the docs' typo is ignored), and contact rows use fixed durations, not random ranges.
- **Check:** QA-VFX-08, QA-VIS-02

### L07b-0161 · —
- **Path:** `13 Tools and Plugins\Plugin Training\INDEX.md`
- **Gist:** Index of the Eclipse and VFX Forge curriculum, with the finding that the inspected EmitModule has no Clear.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation; its compatibility finding is applied in L07b-0159, and the Eclipse workflow notes are in batch B07a.
- **Check:** —

### L07b-0162 · global
- **Path:** `13 Tools and Plugins\Plugin Training\Plugin identity and version evidence.md`
- **Gist:** Records Eclipse and Forge asset ids, versions and hashes, and requires recording the actual editor build used without updating or downgrading tools.
- **Verdict:** CONSTRAINT
- **Applies to:** C2, C4 reference receipts; `06 Build log`; brief §1.2-10
- **How:** Whenever Eclipse (pose review) or Forge (preset values) is used in Phase C, the build log records the editor build seen in Studio at that moment; nothing is installed, updated or downgraded for 324, and no claim of Eclipse-to-Forge integration is made.
- **Check:** —

### L07b-0163 · K-06, FX-BOOM
- **Path:** `13 Tools and Plugins\Plugin Training\Practice ladder and production prompt.md`
- **Gist:** Twelve unrun Eclipse/Forge exercises with pass evidence (punch, kick, prop transfer, layered impact, finish/cancel/replay) and a reusable production prompt.
- **Verdict:** REFERENCE
- **Applies to:** K-06, K-01 (mace release); FX-BOOM; C2 §6; QA-ANI-10, QA-LIF-03, QA-VIS-02
- **How:** Three exercises match parts of the cut: E3 (anime punch, contact with effects off) for K-06, E5 (prop transfer without a jump) for the mace release at 1.80, and F4 (finish, cancel, replay with no residue) for QA-LIF-03. The prompt's "preserve Loco190" line is superseded by the movement pack 322 rule (owner 2026-10-21; brief §11.2).
- **Check:** QA-ANI-10, QA-LIF-03

### L07b-0164 · —
- **Path:** `13 Tools and Plugins\Plugin Training\Reference study and source ledger.md`
- **Gist:** Ledger of the official Eclipse tutorial (18 sampled frames, timestamps for keys, layers, cameras, events, export) and Forge documentation gaps.
- **Verdict:** REFERENCE
- **Applies to:** C2 (Eclipse pose review); C7 §6.10 data build
- **How:** If Eclipse is used to review or block the 324 poses, the tutorial's project-save versus export controls (2:53–3:01) and layer panel (4:16–5:29) are the sections to check first; its event window is not evidence of Forge integration. Not viewed for this ledger.
- **Check:** —

### L07b-0165 · —
- **Path:** `14 Studio Production\Knowledge\Roster navigation.md`
- **Gist:** Table pairing each of 141 roster heroes with their project note and research dossier.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation; the Battle Beast and Thragg records it links are in batches B04 and B08.
- **Check:** —

## 14 Studio Production\Studio Playbook

### L07b-0166 · S06, global
- **Path:** `14 Studio Production\Studio Playbook\Competency scenarios.md`
- **Gist:** Unrun competency scenarios per discipline with required evidence and a list of blocking failures that good prose cannot average away.
- **Verdict:** APPLIED
- **Applies to:** S06, K-07; C8 §3, §7, §10; QA-VIS-04, QA-LIF-03
- **How:** Two scenarios describe this cut's risks exactly: "a finisher hides contact behind a crater and leaves the camera locked after respawn" (S06 at 10.20 and Session C's reset) and "offline checks pass but normal-speed motion was never inspected" (QA-VIS-04 is mandatory). Its blocking list (prohibited VFX carrier, hidden control denial, unresolved visual defect) feeds the release classes in L07b-0081.
- **Check:** QA-VIS-04, QA-LIF-03

## 14 Studio Production\Studio Playbook\Efficient Production

### L07b-0167 · global
- **Path:** `14 Studio Production\Studio Playbook\Efficient Production\01 Focused retrieval and evidence freshness.md`
- **Gist:** Build a decision packet from the narrowest relevant evidence, record what would make each item stale, and never reuse an approval after its artifact changed.
- **Verdict:** APPLIED
- **Applies to:** C8 §7.2, §9; `06 Build log`; QA-VIS-01…04
- **How:** Every QA-VIS sign-off records the FNV of `BeastData324` children, `BeastFX324` and the director; any later change to animation, camera or effects voids that sign-off and the stills are retaken. The superseded 281 mesh effects (RoarCone, ShockRing…) are the live example of an old permission the packet must not carry forward.
- **Check:** QA-VIS-04

### L07b-0168 · global
- **Path:** `14 Studio Production\Studio Playbook\Efficient Production\02 Delegation and specialist boundaries.md`
- **Gist:** Delegate only distinct problems with one lead, give each helper a bounded packet and owned paths, and never let two workers edit one file.
- **Verdict:** APPLIED
- **Applies to:** brief §1.3; 01 Chapter plan §0; 02 Ledger plan §3; Phase C
- **How:** Phase B already follows it (one file per writer, constraints restated in each brief). For Phase C: at most two Studio agents, each owning disjoint instances (for example one on `BeastFX324` and props, one on the composer and data), each packet restating the hard rules (no uploads, non-mesh VFX, no Play, protected modules), and the lead alone integrating and re-checking fingerprints.
- **Check:** QA-CON-04

### L07b-0169 · global
- **Path:** `14 Studio Production\Studio Playbook\Efficient Production\03 Quality gates and usage benchmarks.md`
- **Gist:** Fix pass conditions and blocking failures before running; reuse a pass only while its artifact, environment and contract are unchanged.
- **Verdict:** APPLIED
- **Applies to:** C8 §3, §9; QA-* reuse
- **How:** C8's thresholds are frozen before Phase C starts. Proposal for C8: a small invalidation map so reruns stay targeted: a change to `BeastFX324` or `fx` data reruns QA-VFX, QA-PERF and QA-VIS; a change to `beast`/`target`/`poses` reruns QA-ANI and QA-VIS; a camera change reruns QA-CAM; any composer change reruns everything.
- **Check:** QA-VIS-04

### L07b-0170 · K-05, K-06, global
- **Path:** `14 Studio Production\Studio Playbook\Efficient Production\04 Corrective learning without prompt bloat.md`
- **Gist:** Record each failure as observation, candidate cause, discriminating check and verified fix; keep lessons scoped and never flatten intentional accents.
- **Verdict:** APPLIED
- **Applies to:** `06 Build log`; K-05, K-06 holds; C2, C3; QA-ANI-19
- **How:** Owner feedback after Play is logged in those four fields. A "twitchy" complaint must be located before any smoothing: the 3- and 4-frame hit-stops at 9.00 and 9.30 and the slow-motion freeze are deliberate accents, not pops. Reusable lessons (for example the τ-clock rules) go into the existing animation or VFX notes after the build, not into startup prompts.
- **Check:** QA-ANI-19

### L07b-0171 · —
- **Path:** `14 Studio Production\Studio Playbook\Efficient Production\INDEX.md`
- **Gist:** Index of the four efficient-production guides and their evidence boundary.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation; the four guides have their own entries (L07b-0167…0170).
- **Check:** —

## 09 Physics and Networking\Studio Playbook\Engineering and Physics

### L07b-0172 · B0, global
- **Path:** `09 Physics and Networking\Studio Playbook\Engineering and Physics\02 Network authority prediction and trust.md`
- **Gist:** Name the authority mode, simulation owner, consequence owner and clock domain; streamed-out actors and indefinite waits need bounded fallbacks.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastDirector324 `new()`; C7 §5.2, §5.9; QA-NET-02, QA-LIF-06
- **How:** The scene clock derives from the server's start stamp through `workspace:GetServerTimeNow()`, not `time()`, which rewinds under server-authority mode; Phase C records the place's `AuthorityMode`. Waits for the target's character parts are bounded inside the 1.00 s readiness hold, then stand-ins play; the server damage at 9.30 never depends on the client finding the target.
- **Check:** QA-NET-02, QA-LIF-06

### L07b-0173 · —
- **Path:** `09 Physics and Networking\Studio Playbook\Engineering and Physics\04 Reliable data and secure service boundaries.md`
- **Gist:** Durable data needs explicit load states, idempotent operation ids, bounded retries, revision tracking and stale-writer fencing.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — persistence; the cut reads and writes no DataStore.
- **Check:** —

### L07b-0174 · global
- **Path:** `09 Physics and Networking\Studio Playbook\Engineering and Physics\05 Debugging performance and efficient evidence.md`
- **Gist:** Turn complaints into observable failures, test one falsifiable hypothesis, and choose MicroProfiler or Script Profiler for the question.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324, BeastFX324 profile labels; C7 §10; QA-PERF-01, QA-ANI-05
- **How:** The director and FX update run inside `debug.profilebegin("BeastDirector324")`/`("BeastFX324")` labels so a bad frame is attributable; 16.67 ms is the whole frame at 60 Hz, of which the cut may use ≤ 0.6 ms on average. Foot slides are measured on the world position of the sole witness, not inferred from joint values, since a planted pose on a sliding root still slides.
- **Check:** QA-PERF-01, QA-ANI-05

### L07b-0175 · —
- **Path:** `09 Physics and Networking\Studio Playbook\Engineering and Physics\INDEX.md`
- **Gist:** Router for the engineering guides, restating that forced relocation, drag, anchoring and stun are G-only and authority, simulation and presentation are separate.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation; its G-only and ownership rules are already applied in L07b-0044 and L07b-0172.
- **Check:** —

## 14 Studio Production\Studio Playbook

### L07b-0176 · —
- **Path:** `14 Studio Production\Studio Playbook\INDEX.md`
- **Gist:** Index of the studio playbook: operating contract, task router, engineering, player experience, efficient production, competency scenarios and tools.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation; the playbook notes in this batch have their own entries.
- **Check:** —

## 07 Game Design and Combat\Studio Playbook\Player Experience

### L07b-0177 · B5, B6, global
- **Path:** `07 Game Design and Combat\Studio Playbook\Player Experience\02 Preserve character identity with explicit ability tradeoffs.md`
- **Gist:** Keep source observation, chosen character version, owner requirement and game proposal in separate columns; a cinematic may depict force without runtime displacement.
- **Verdict:** APPLIED
- **Applies to:** B5, B6; K-06, K-07; C6 receipts; C3 §1; brief §3.3, §7.4
- **How:** C6's receipts keep the four columns apart: the comic splash (observation, description only), the in-game Battle Beast avatar fighting bare-fisted with his mace planted (chosen version), no blood and non-mesh effects (owner requirements), the S04 composition (proposal). The foe's flight into the crater is presentation on the double; the real target is never moved, and it is a G anyway.
- **Check:** QA-VFX-07, QA-NET-01

### L07b-0178 · —
- **Path:** `07 Game Design and Combat\Studio Playbook\Player Experience\03 Make the first session understandable on every input.md`
- **Gist:** First-session understanding is an action plus an explanation, checked across input changes, text size, reduced motion and sound-off conditions.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the transferable part (ReducedMotion does not repair world shake by itself, so the director must honour it explicitly) is L07b-0036.
- **Check:** —

### L07b-0179 · global
- **Path:** `07 Game Design and Combat\Studio Playbook\Player Experience\04 Measure enjoyment without confusing it with retention.md`
- **Gist:** Start from a decision, define measures carefully, avoid causal claims from before/after graphs, and ask neutral questions telemetry cannot answer.
- **Verdict:** REFERENCE
- **Applies to:** C8 §8 owner Play checklist; QA-VIS-04
- **How:** Informs how the owner's reaction is collected after Session A: neutral prompts ("what did you expect at the clash?", "who won, and when did you know?", "was any moment hard to follow?") rather than leading ones, recorded verbatim in the build log; no telemetry is added for the cut.
- **Check:** QA-VIS-04

### L07b-0180 · global
- **Path:** `07 Game Design and Combat\Studio Playbook\Player Experience\05 Run a content cadence the team and players can trust.md`
- **Gist:** Ship small complete improvements a team can maintain; reusing a framework cuts work but not validation of new cancellation, target-loss and loading cases.
- **Verdict:** APPLIED
- **Applies to:** brief §3.4, §9.9; C8; QA-LIF-03, QA-LIF-06
- **How:** The 281 cut is the cautionary case (stopped unfinished). 324 is one complete 18 s scene on the 323 engine, and the reuse does not waive its own cancellation (QA-LIF-03), missing-asset (QA-LIF-06) and target-scale (QA-ANI-10) checks; nothing is announced as done until the acceptance packet exists.
- **Check:** QA-LIF-03, QA-LIF-06

### L07b-0181 · —
- **Path:** `07 Game Design and Combat\Studio Playbook\Player Experience\INDEX.md`
- **Gist:** Router for the player-experience guides with the binding owner rules and a table of historical conflicts (geometry-only VFX, old drag moves).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation; its "geometry-only wording is superseded" row matches brief §1.2-4.
- **Check:** —

## 14 Studio Production\Studio Playbook

### L07b-0182 · global
- **Path:** `14 Studio Production\Studio Playbook\Studio operating contract.md`
- **Gist:** Working standard: start from the player promise, protect identity rules, keep all VFX non-mesh, make ownership explicit, inspect the real experience, and spend context wisely.
- **Verdict:** CONSTRAINT
- **Applies to:** brief §1.2; C4 §1.1; C8 §7; QA-VFX-01, QA-VIS-01, QA-VIS-04, QA-LIF-02
- **How:** Three lines bind the cut: a glow or shockwave cannot be reclassified as a prop (so the 281 DustWall, SandBlast and ShockRing meshes stay unused while rocks, slabs and crater pieces are legitimate props); motion is approved only at normal speed, effects off first; and a cutscene is accepted only with interruption and return checked. Its "preserve Loco190" line is superseded by the movement pack 322 rule.
- **Check:** QA-VFX-01, QA-VIS-04

### L07b-0183 · —
- **Path:** `14 Studio Production\Studio Playbook\Task router.md`
- **Gist:** Table of twenty-one specialist leads with required outputs, useful combinations and the packet and API lookup tools.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — routing for agents; Phase B's chapter split already assigns one lead per discipline.
- **Check:** —

### L07b-0184 · —
- **Path:** `14 Studio Production\Studio Playbook\Validation and limitations.md`
- **Gist:** What the playbook upgrade checked (routing files, utility tests) and what it did not (no specialist runs, no gameplay or visual tests).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — validation record for the playbook itself.
- **Check:** —

## 14 Studio Production\Templates

### L07b-0185 · global
- **Path:** `14 Studio Production\Templates\Production experiment.md`
- **Gist:** Template for an experiment: question and hypothesis, constraints and baseline, comparison, results, decision and project record.
- **Verdict:** REFERENCE
- **Applies to:** `06 Build log`; C2 §6 (mace); C4 §1.5; C7 §2.9
- **How:** The Phase C trials with a real alternative are logged in this shape: the mace detach versus the palm-landing fallback, the `TimeScale` value during holds (C7's constant versus 0), and the G1 sun search; each keeps baseline, variant, observed result and decision, with unrun steps marked pending.
- **Check:** —

### L07b-0186 · —
- **Path:** `14 Studio Production\Templates\Reference study.md`
- **Gist:** Template for a reference study: question, source and exact review scope, observations, proposed application, next test and connections.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — template; the chapters' reference receipts (chapter plan §0.5) already carry its fields.
- **Check:** —

## Verdict counts

Count checks against `batch_07b.txt` were made at entries 38, 65, 93, 113, 137, 158, 176 and 186; the final check confirms 186 ids in order (L07b-0001…0186) with every path equal to its batch line.

| Verdict | Count |
|---|---|
| APPLIED | 77 |
| CONSTRAINT | 17 |
| REFERENCE | 12 |
| SUPERSEDED | 0 |
| NOT-APPLICABLE | 80 |
| **Total** | **186** |

NOT-APPLICABLE by reason: NA-GAMEPLAY 32 · NA-RECORD 25 · NA-UI 18 · NA-DUPLICATE 4 (L07b-0095, 0100, 0137, 0178) · NA-BLENDER 1 · NA-API, NA-OTHER-HERO, NA-MESH-VFX 0.

No note in this batch is SUPERSEDED as a whole; three carry superseded lines noted in their entries (the "preserve Loco190" line in L07b-0163 and L07b-0182, overridden by the movement pack 322 rule; the 281 mesh-effect permission in L07b-0167).

## Open questions for the lead

1. **Sprint clearance at the NW column (L07b-0140).** On x = 0, Battle Beast's left arm at sB 1.5 reaches about x −3.0, the column's surface. *Default:* C2 bows the sprint path to x ≈ +1.0 between z 52 and 40 (back on x = 0 by z 30), unless G1's measured shaft radius and sB leave ≥ 0.3.
2. **`ringGroundBig` against the podium (L07b-0132).** A 120-stud ground ring centred near the arena centre reaches the podium wall at r 60. *Default:* it is ≥ 0.9 transparent before its edge passes r 58; FX-ROAR's flat rings spread only over the +z half, away from the crater hollow.
3. **ReducedMotion and the S04 orbit (L07b-0036).** C8 keeps the slow-motion arc under ReducedMotion because it is path, not shake. *Default:* keep it (it carries the splash composition); only shake and FOV punch go to zero.
4. **Subtitle placement (L07b-0109).** C5 §8.7 keeps 323's "bottom centre inside the letterbox" over a bright sky. *Default:* draw the line on the black bottom bar, sized to fit at 4:3 and 21:9.
5. **Gameplay subtitle lane during the cut (L07b-0121).** *Default:* the director suppresses the bottom-right gameplay voice-caption lane while active, so only the cinematic caption appears.
6. **Costume Trails and emitters on the doubles (L07b-0128).** Clones moved to O324 can draw trails across the world, and a red costume aura would trip QA-VFX-07. *Default:* Trails on doubles are disabled for the scene; costume ParticleEmitters are cleared after placement but kept (identity), and QA-VFX-07 applies to the cut's own emitters only.
7. **Tail frames near contacts (L07b-0018).** *Default:* in Edit, any frame over 1.5 ms within ±3 frames of 6.20, 9.00, 9.30 or 9.55 is flagged for a Play re-measure rather than excused; in the owner's Play summary it blocks enabling the switch.
8. **Kill-switch default (L07b-0058).** *Default:* a missing `BattleBeast324` attribute means enabled; only an explicit `false` skips the 324v block.
9. **Lineage and safety of the asset copy (L07b-0069, L07b-0104, L07b-0027).** *Default:* every part copied into `Beast324Assets` carries `From281` (source path); the copy asserts zero Script descendants; set parts get `CanCollide`/`CanTouch` false and Box collision, keeping `CanQuery` only if C8's geometry oracle raycasts.
10. **Cancellation matrix additions (L07b-0073, L07b-0082).** *Default:* QA-LIF-03 adds interrupts at 0.15 and 17.85, caster leave, target leave and a foreign lease; Session C repeats the mid-scene reset three times.
