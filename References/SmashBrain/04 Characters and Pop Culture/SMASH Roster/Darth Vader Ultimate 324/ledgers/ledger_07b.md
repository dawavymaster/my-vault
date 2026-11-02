---
title: "Darth Vader Ultimate 324 — Ledger 07b (Knowledge N–Z: NPC AI, performance, QA, VFX production, world design, playbook)"
tags: [darth-vader, ultimate, cutscene, phase-b, ledger, update-324]
date: 2026-10-24
status: phase-b-ledger
implementation: false
---

# Ledger 07b — Knowledge, second half (batch B07b)

Related: [00 Master brief](../00%20Master%20brief.md) · [01 Chapter plan](../01%20Chapter%20plan.md) · [02 Note ledger plan](../02%20Note%20ledger%20plan.md) · [batch list](../ledger_batches/batch_07b.txt) · prior ledger [Battle Beast 324 ledger 07b](../../Battle%20Beast%20Ultimate%20324/ledgers/ledger_07b.md)

One entry per path in `ledger_batches/batch_07b.txt` (186 paths, UTF-8 BOM stripped, all present on disk), in batch order, grouped by folder. Fields, verdicts and reason codes follow the ledger plan §2. Ids are the master brief's (S00–S12 with C1's S10a/S10b split at 17.00, B0–B7, K-01…K-12, D1–D5, T1–T5, FX-*, the aura layers of brief §3.5) and the QA ids of brief §10 plus C8's additions (QA-CAM-12, QA-VFX-09/10, QA-ACC-01…08, QA-NET-01/02, QA-DMG-01, QA-PERF-01, QA-REG-03, QA-VIS-01…04).

**Basis.** Read before writing: `99 Vault Administration/Rules/INDEX.md`, `99 Vault Administration/Rules/Owner preferences.md`, the master brief, the chapter plan, the ledger plan, and from the chapters C4 §1–§5, §8–§10 and its conflicts; C7 §0–§1, §3, §5, §7, §8.8, §9–§10 and its conflicts; C8 §1, §3, §6.17, §8–§11 and its conflicts; C3's ceiling, crate, bolt and scale passages; C1's clearance and settings passages; C2's blade-clearance table. Gists reuse the Battle Beast 324 ledger where accurate; verdict, Applies to, How and Check are written fresh for this cut. Every note given APPLIED, CONSTRAINT, REFERENCE or SUPERSEDED was opened and read for this ledger (the plan's §3.3); NOT-APPLICABLE onboarding, UI, NPC-AI, security-gameplay and index notes keep the prior gist. No Studio, no web, no media opened: no entry claims viewing frames. A change the brief and chapters have not made is written "Proposal for Cn"; reconciliation decides (brief §11.4).

Counts: 186 entries (= 186 batch lines) — APPLIED 75 · CONSTRAINT 19 · REFERENCE 14 · SUPERSEDED 1 · NOT-APPLICABLE 77 (NA-GAMEPLAY 31, NA-RECORD 24, NA-UI 18, NA-DUPLICATE 3, NA-BLENDER 1). Details and open questions are at the end.

## 07 Game Design and Combat\Development Studies\NPC AI

### L07b-0001 · K-05, global
- **Path:** `07 Game Design and Combat\Development Studies\NPC AI\Bot damage attribution and reward eligibility.md`
- **Gist:** Damage credit and rewards are separate; bind them to actor generation and one outcome id so stale tags or cinematic remnants cannot settle twice.
- **Verdict:** CONSTRAINT
- **Applies to:** K-05, K-01; VaderDirector324; UltimateConfig101; QA-DMG-01, QA-CON-05
- **How:** The note's "late cinematic completion causing a second death callback" is what the one-event rule prevents: `UltimateService101` applies the only damage at 19.30 (`DamageAt = ImpactAt`); K-01 deals nothing; T1–T5 are Parts with no Humanoid (C7 §3.4) and can take or give nothing; the doubles never call `TakeDamage`. Session C step 4 (reset at 19.5 s) checks the hit does not land twice.
- **Check:** QA-DMG-01, QA-CON-05

### L07b-0002 · —
- **Path:** `07 Game Design and Combat\Development Studies\NPC AI\Bot perception with honest last-known information.md`
- **Gist:** Bots should act on what they could perceive, with timestamped, decaying memory, not read hidden targets through walls.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — bot sensing; the troopers are authored extras (C3), no AI decides anything in the hall.
- **Check:** —

### L07b-0003 · —
- **Path:** `07 Game Design and Combat\Development Studies\NPC AI\Bot personalities as bounded decision policies.md`
- **Gist:** Bot personality changes choices among legal actions within bounded, coherent profiles, never the combat rules.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — live bot tuning; the opponent's performance is the same authored data for every target (C3).
- **Check:** —

### L07b-0004 · —
- **Path:** `07 Game Design and Combat\Development Studies\NPC AI\Decision traces that explain why a bot hesitated.md`
- **Gist:** Record compact per-bot reason traces, show belief apart from ground truth, and exclude cinematic and guard states from stuck metrics.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — AI observability; the cut's own reason codes are covered by L07b-0102.
- **Check:** —

### L07b-0005 · —
- **Path:** `07 Game Design and Combat\Development Studies\NPC AI\INDEX.md`
- **Gist:** Index of NPC AI notes grouped by decisions, navigation, match integration and measurement, with the evidence boundary.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation index; its members have their own entries (L07b-0001…0012).
- **Check:** —

### L07b-0006 · K-01, K-06, S08
- **Path:** `07 Game Design and Combat\Development Studies\NPC AI\Navigation agent clearance for varied hero rigs.md`
- **Gist:** Clearance must be measured from the actual collision envelope of each rig size, not the visible silhouette, across narrow, broad and tall rigs.
- **Verdict:** REFERENCE
- **Applies to:** K-01, K-06; S08, S09; C3 §6.5; QA-ANI-13; scales 0.8–2.65
- **How:** The hall is 13.50 under its crossbeams and 12.90 under the bulkhead beam; C3 measures part boxes only (the leap apex at s 2.0 clears crossbeam z 26 by 0.22). Hair, horns, hats and raised weapons stick out of those boxes. Proposal for C8: the per-scale matrix adds one QA-VIS still at s 2.0 at the apex (real 13.65) and at the catch (14.05) with an accessory-heavy target, checking nothing cuts the crossbeams or the bulkhead header.
- **Check:** QA-ANI-13, QA-VIS-02

### L07b-0007 · —
- **Path:** `07 Game Design and Combat\Development Studies\NPC AI\Navigation costs and hazard semantics.md`
- **Gist:** Navigation costs express preference, hard rules forbid traversal; hazards must not be inferred from colour or VFX and must expire with the map.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — pathfinding; the hall at O is never navigated and adds no hazards.
- **Check:** —

### L07b-0008 · global
- **Path:** `07 Game Design and Combat\Development Studies\NPC AI\Population replacement without identity inheritance.md`
- **Gist:** A filler bot's slot is not an identity; retiring it cancels its work, pays no kill, and a cinematic may still hold its rig.
- **Verdict:** REFERENCE
- **Applies to:** VaderDirector324; C8 §9 Sessions A/C; QA-LIF-03, QA-DMG-01
- **How:** Every owner session targets a bot, and the note names "replacement during a cinematic". The opponent double is a clone, so it plays on if the bot is retired; the server's 19.30 hit must then find no target without error. Proposal for C8: Session C adds "a second human joins during S04 so the target bot is retired"; pass = the scene completes, no error, no reward.
- **Check:** QA-LIF-03, QA-DMG-01

### L07b-0009 · —
- **Path:** `07 Game Design and Combat\Development Studies\NPC AI\Stuck recovery with escalating safe choices.md`
- **Gist:** Detect lack of goal progress (excluding holds, recovery and cinematics) and escalate from renewing movement to detours to a new goal.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — bot navigation recovery; both real bodies are parked at HOLD310 by the server for the whole cut.
- **Check:** —

### L07b-0010 · —
- **Path:** `07 Game Design and Combat\Development Studies\NPC AI\Target scoring with commitment and crowd pressure.md`
- **Gist:** Score targets from visible, reachable information with commitment hysteresis so bots neither twitch between targets nor dogpile.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — live targeting; the cut's target is `payload.target` chosen by the server (brief §3.3).
- **Check:** —

### L07b-0011 · —
- **Path:** `07 Game Design and Combat\Development Studies\NPC AI\Terrain-aware spawn validation and separation.md`
- **Gist:** Spawn candidates need ground, clearance, slope and separation checks including Terrain, revalidated just before activation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — spawn placement; the doubles stand on authored H points, the real bodies return via RETURN310.
- **Check:** —

### L07b-0012 · —
- **Path:** `07 Game Design and Combat\Development Studies\NPC AI\Timed parries from visible cues and imperfect reactions.md`
- **Gist:** Bot parries should come from visible windups through the normal input adapter, with imperfect timing and revalidation before input.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — live defence timing; the opponent's guard at 18.60 is choreography (C3), not a parry.
- **Check:** —

## 10 Optimization and QA\Development Studies\Performance

### L07b-0013 · K-05, global
- **Path:** `10 Optimization and QA\Development Studies\Performance\Client and server bottleneck separation.md`
- **Gist:** "Lag" has different causes; record what kept updating, separate client frame cost from server work and timing, and fix the responsible side.
- **Verdict:** APPLIED
- **Applies to:** VaderDirector324; C7 §5.8, §10; C8 §9; QA-PERF-01, QA-DMG-01
- **How:** The cut is all client (seven actors, 358 hall parts, camera, FX); the server does `CityDestruction.Blast` and `Combat.Hit` at 19.30 and nothing else. The `[VaderQA324]` line keeps `upd=`/`fps=` (client) and `hp=` (server damage time, pass [19.30, 19.45]) apart, so a late hit is diagnosed from `hp`, never by thinning FX.
- **Check:** QA-PERF-01, QA-DMG-01

### L07b-0014 · global
- **Path:** `10 Optimization and QA\Development Studies\Performance\Client heap pass 322.md`
- **Gist:** Pass 322 moved per-hero ultimate data to `ServerStorage.OnDemand310`, made directors lazy with prefetch via `Heroes322`, and added kill switches.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderData324; Vader324Assets; AssetStreaming310; UltimateClient101; VaderUltPreview324; C7 §8.5, §9; QA-CON-03, QA-LIF-06
- **How:** `VaderData324` (seven actors, ≤ 180,000 chars per child) lives only in `SS.OnDemand310` and goes first in `Data322.DarthVader`; `Vader264Data` (2.4 MB retained) stays listed for the v264 fallback. The harness BORROWs data and assets and returns them (the note's preview recipe), and the scene must still load with `LazyHeroData322 = false` putting data back in RS.
- **Check:** QA-CON-03, QA-LIF-06

### L07b-0015 · B0, S00
- **Path:** `10 Optimization and QA\Development Studies\Performance\Cold and warm load comparisons.md`
- **Gist:** State whether assets were already cached; preload only essentials per milestone, never trap players behind an endless wait, and compare cold with warm runs.
- **Verdict:** APPLIED
- **Applies to:** B0; S00; VaderDirector324 preload and warm-up (C7 §5.1, §5.6); C8 §9 Session A; QA-LIF-06
- **How:** Preload is `Vader324Assets` (21 MeshParts) plus the `Q.Vader324` ids; a local Darth Vader warms `C.Load` and audio by `task.defer`. The black holds ≤ 1.00 s, then plays with stand-ins. Session A step 1 is the cold run in a fresh server; later runs are warm; `ready=` is logged per run, never averaged.
- **Check:** QA-LIF-06, QA-PERF-01

### L07b-0016 · global
- **Path:** `10 Optimization and QA\Development Studies\Performance\CPU attribution before code rewrites.md`
- **Gist:** Attribute an expensive frame with a reproducible trace before rewriting; the Script Profiler shows CPU, not waits; verify correctness alongside speed.
- **Verdict:** APPLIED
- **Applies to:** QA-PERF-01; C8 §1.1; C7 §10 decision rules
- **How:** C7's decision rules act only on measured triggers (hall build > 25 ms → park cache; director > 0.6 ms in the 0.35 s TimeScale ramps → quantise; `new()` > 80 ms → bind cache; composer > 0.30 ms → extras every second frame). QA-PERF-01 lists the top eight frames with t; none is excused unattributed, and the poses after any optimisation must equal the forward pass (QA-FPS-03).
- **Check:** QA-PERF-01, QA-FPS-03

### L07b-0017 · global
- **Path:** `10 Optimization and QA\Development Studies\Performance\Event frequency and work scheduling.md`
- **Gist:** Run each job only as often as its staleness requires, give deferred work cancellation, and avoid stacking tasks on one periodic boundary.
- **Verdict:** APPLIED
- **Applies to:** VaderStage324 `Update`/`PoseExtras`; VaderFX324; C4 §4, §9; C7 §3.3, §10; QA-PERF-01, QA-LIF-03
- **How:** Per frame only bodies, camera, hilt, blade and bolts are evaluated; the 65 trooper parts move in one `BulkMoveTo`; strobes write ≤ 8 Neon colours and ≤ 3 lights only when a value changes by > 0.01; TimeScale is written only on change; the late prop scan runs every 0.5 s. Deferred work (warm-up, watchdog 25 + 4) is cancelled by `Destroy`, so nothing applies after the 24.60 restore.
- **Check:** QA-PERF-01, QA-LIF-03

### L07b-0018 · S02, S04, S08, S11
- **Path:** `10 Optimization and QA\Development Studies\Performance\Frame pacing and tail latency.md`
- **Gist:** Averages hide the hitch that matters; inspect the frame-time distribution and whether spikes coincide with input, contact or camera return.
- **Verdict:** APPLIED
- **Applies to:** FX-IGNITE, FX-DEFLECT, FX-PIN, FX-PUSH, FX-CATCH, FX-STROKE; S02, S04, S06–S08, S11; QA-PERF-01
- **How:** The heaviest frames fall on the beats that matter: D3 + K-02 (≈ 250 particles, 7.90–8.10), the pin and push (≈ 265, 10.30–12.30), the stroke stack at 19.30. A hitch at 4.30 or 13.90 (slow-out) would read as a stutter, and one at 14.05 would lengthen the 3-frame hold. Proposal for C8: QA-PERF-01 flags any frame > 1.5 ms within ±3 frames of 4.30, 7.90, 8.05, 10.55, 11.80, 13.90, 14.05 or 19.30 for a Play re-measure instead of excusing it.
- **Check:** QA-PERF-01

### L07b-0019 · FX-*, global
- **Path:** `10 Optimization and QA\Development Studies\Performance\Graceful visual quality tiers.md`
- **Gist:** Lower tiers drop decoration before information, per feature rather than one global multiplier; test that observers still read attacker, direction and timing.
- **Verdict:** APPLIED
- **Applies to:** C4 §5.5; FX-AURA-HAZE, FX-DEFLECT, FX-CATCH, FX-STROKE; strobes; QA-ACC-01, QA-ACC-06, QA-VFX-08
- **How:** C4's tiers are per feature: Low halves bursts with `MIN1` on the contact cores, thins the aura (never removes it), drops AURA_WISP, PIN_HOLD, PUSH_FLOOR_3, FINAL_MOTES and the impact and rim lights, and calms the strobes; the blade and its timing never change. Session B1 adds the observer read: name who stops whom at 14.05 and who strikes at 19.30, and C8 pass 6 checks silhouettes at Graphics Quality 1.
- **Check:** QA-ACC-06, QA-VFX-08, QA-VIS-01

### L07b-0020 · —
- **Path:** `10 Optimization and QA\Development Studies\Performance\INDEX.md`
- **Gist:** Index of the performance studies and the four implemented 322 passes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation only; each study has its own entry (L07b-0013…0035).
- **Check:** —

### L07b-0021 · global
- **Path:** `10 Optimization and QA\Development Studies\Performance\Long session soak scenarios.md`
- **Gist:** A soak is a repeated, checkpointed workload including interruptions; look for drift such as repeated sounds, stacked camera effects or growing listeners.
- **Verdict:** APPLIED
- **Applies to:** VaderDirector324 teardown; VaderStage324; C8 QA-LIF-04 (ten-run soak); QA-LIF-02
- **How:** C8 already runs ten scenes (five full, five interrupted at seeded times). Proposal for C8: after each cycle also compare the drift items this cut can stack: enabled lights under our roots = 0, `VaderBlur324`/`VaderGrade324` absent, Lighting snapshot incl. `GlobalShadows` and `ExposureCompensation`, no `CinemaAudio264` folder, one `UltimateDirector101` render binding, the map's Atmosphere and Sky re-parented.
- **Check:** QA-LIF-04, QA-LIF-02

### L07b-0022 · global
- **Path:** `10 Optimization and QA\Development Studies\Performance\Memory audit 322.md`
- **Gist:** The 322 audit found ServerStorage near the server memory cap, stripped backups at runtime, and fixed preloads that passed mesh ids as strings.
- **Verdict:** CONSTRAINT
- **Applies to:** Vader324Assets; VaderDirector324 preload; C7 §7; QA-LIF-06, QA-CON-05
- **How:** `Vader324Assets` copies only 21 MeshParts (hilt, 18 debris, WallDent, Scorch), not the 73-piece `Vader264Assets.FX` or the reactor, because every server holds ServerStorage. `PreloadAsync` receives instances, never mesh ids as strings ("Asset type does not match"). The `_pre324y` backups live in `UltimateBackups`, which `RuntimeStrip322` removes on live servers only.
- **Check:** QA-LIF-06, QA-CON-05

### L07b-0023 · global
- **Path:** `10 Optimization and QA\Development Studies\Performance\Memory plateaus after repeated sessions.md`
- **Gist:** One memory reading cannot tell a cache from a leak; compare settled readings over repeated cycles, never "fix" by deleting resources others still own.
- **Verdict:** APPLIED
- **Applies to:** VaderDirector324, VaderFX324, VaderStage324 teardown; C7 §1.4, §9; QA-LIF-02, QA-LIF-04, QA-LIF-05
- **How:** Teardown destroys only what the 324 modules recorded (`VaderStage324_<id>`, `VaderActors324_<id>`, `VaderFX324_<id>`, Lighting names ending `324` of Vader's set), never BB's `Beast…324` names, so a Battle Beast scene at (−90000, 1600, 90000) survives ours. Repeat cycles use Vader on a bot, then alternate with one 323 run.
- **Check:** QA-LIF-04, QA-LIF-05

### L07b-0024 · global
- **Path:** `10 Optimization and QA\Development Studies\Performance\Network and server pass 322.md`
- **Gist:** Pass 322n removed per-frame replicated writes (WalkSpeed churn, bot telemetry), fixed leaks, and listed server-moved ability visuals as the next network cost.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderStage324; VaderFX324; VaderDirector324; QA-CON-05, QA-NET-01
- **How:** Everything that moves (seven doubles, hilt, bolts, lamps, camera) is created and moved on participant clients; the server sends one payload and applies one hit. No 324 module writes attributes or CFrames per frame on replicated instances, and none touches the kit's per-frame `StunnedUntil` writes the note lists for DarthVader (the kit is off limits, brief §1.3).
- **Check:** QA-CON-05, QA-NET-01

### L07b-0025 · global
- **Path:** `10 Optimization and QA\Development Studies\Performance\Network payload and audience cost.md`
- **Gist:** Send only the authoritative facts, derive presentation locally, define audience and lifetime, and test late arrival, target removal and cancellation.
- **Verdict:** APPLIED
- **Applies to:** VaderDirector324; C7 §5.2, §5.9; QA-NET-01, QA-NET-02, QA-LIF-03
- **How:** The only data is `{caster, target, id}` plus the server's 25.0 / 19.30 profile; participants rebuild the hall, troopers and bolts from `VaderData324`; bystanders get the no-op object. A late start at 4.31, 13.2 or 19.4 enters at `C.Shot(t)`/`C.Tau(t)` with the blade already lit and no K-05 flash replay; local presentation never shows a hit the server did not apply.
- **Check:** QA-NET-01, QA-NET-02

### L07b-0026 · global
- **Path:** `10 Optimization and QA\Development Studies\Performance\Performance regression evidence packets.md`
- **Gist:** Each performance claim needs a repeatable packet: build ids, scene, device, settings, captures, a behaviour check, and the source (Studio, client, live).
- **Verdict:** APPLIED
- **Applies to:** C8 §10 evidence pack (`11 QA reports`, `07 Aura and light`); QA-PERF-01, QA-VFX-04
- **How:** Each timing line carries module FNVs, graphics level, tier, sV, target scale and label ("Edit proxy" or Play), paired with its behaviour check (the Low-tier timing beside the B1 stills at 14.05 and 19.30). Budgets (≤ 0.30 / 0.6 / 1.5 ms, `new()` ≤ 80 ms, C7's "8–15 ms" stage estimate) are never reported as measurements until G1 captures them.
- **Check:** QA-PERF-01

### L07b-0027 · global
- **Path:** `10 Optimization and QA\Development Studies\Performance\Physics collision fidelity as a contract.md`
- **Gist:** Collision should cover only interactive space; decorative pieces can drop collision, touch and query, but query-dependent gameplay must keep it.
- **Verdict:** APPLIED
- **Applies to:** VaderStage324 hall (C7 §3.2 H9); Vader324Assets; QA-CAM-04, QA-ANI-13, QA-CON-05
- **How:** Nothing walks or collides at O: doubles and troopers are CFramed and the camera is Scriptable. C7 keeps `CanQuery = true` because the harness raycasts the hall (QA-CAM-04, -ANI-13), and QA-CON-05 forbids fidelity writes, so MeshPart props keep theirs (21 meshes, negligible). Proposal for C7: every hall Part, crate and prop gets `CanCollide = false`, `CanTouch = false` at build (the v120 builder leaves shell parts collidable).
- **Check:** QA-CAM-04, QA-CON-05

### L07b-0028 · FX-BOLT, global
- **Path:** `10 Optimization and QA\Development Studies\Performance\Pooling costs and retained resources.md`
- **Gist:** Pool only where measured churn justifies it, with a full reset contract; a pool must never show a previous owner's state.
- **Verdict:** APPLIED
- **Applies to:** VaderFX324 bolt pool (6 two-Beam rigs); strobe light pool (3); VaderStage324 park cache (C7 §3.7); QA-LIF-04, QA-LIF-05
- **How:** This cut has two intra-scene pools (C4: six bolt rigs for 17+ bolts; three strobe PointLights reassigned on cut frames) and one optional cross-scene cache (the parked hall, built only if the stage build exceeds 25 ms in Play). Each needs the reset contract of L07b-0137; the park cache must also drop every scorch, dent and debris prop and reset the light programme before reuse.
- **Check:** QA-LIF-04, QA-LIF-05

### L07b-0029 · FX-*, K-05
- **Path:** `10 Optimization and QA\Development Studies\Performance\Queue bursts and bounded work.md`
- **Gist:** Queues need full, obsolete and orphan policies; optional presentation may be dropped, authoritative damage never.
- **Verdict:** APPLIED
- **Applies to:** VaderFX324 bursts (C4 §1.4: half-open window, LATE 0.25); bolts; K-05; QA-FPS-01, QA-DMG-01
- **How:** Nothing queues: each burst fires once per τ crossing, a burst older than 0.25 τ-s on a late frame is dropped as obsolete (C4's LATE rule), and a hitched frame that crosses several bolt fire times fires each once. Optional layers are shed only by the tier tables; the 19.30 hit is the server's and never depends on client FX.
- **Check:** QA-FPS-01, QA-DMG-01

### L07b-0030 · S01, S12
- **Path:** `10 Optimization and QA\Development Studies\Performance\Render and physics pass 322.md`
- **Gist:** Pass 322r cut small-prop shadows, touch and query flags, moved props to Box collision, and kept structural pieces Precise to avoid sky seams.
- **Verdict:** APPLIED
- **Applies to:** VaderStage324 (C7 §3.2); C4 §5.1 (Technology read-only, ShadowMap); Vader324Assets; QA-PERF-01
- **How:** The hall has no sun (ClockTime 0, Brightness 0) and only the door-spill SpotLight has `Shadows = true`, which under the place's ShadowMap does not render; shadow casters cost only under Future. Proposal for C7: apply the 322r rule to the ~24 greebles and dressing whose two largest dimensions multiply to ≤ 4 studs² (`CastShadow = false`); troopers, crates, doubles and shell keep theirs.
- **Check:** QA-PERF-01, QA-VIS-01

### L07b-0031 · S01, S04, S03, S10b
- **Path:** `10 Optimization and QA\Development Studies\Performance\Render cost versus visual complexity.md`
- **Gist:** Find the camera views that cost most, attribute cost by controlled removal, and keep asset complexity, instance count and frame time as separate columns.
- **Verdict:** APPLIED
- **Applies to:** S01, S03, S04, S07, S10b; C8 §3.6; QA-PERF-01
- **How:** The likely expensive views differ by cause: S01 and S04 look down the whole lane (≈ 358 parts, 19 panels, 8 lamps in frame), S03 and S10b put the lens close to the aura haze, S07 fills the frame with the push rings. Proposal for C8: QA-PERF-01 reports average and worst director time per shot, plus one run with `VaderQA324FX = false` as the set-only baseline, so cost is attributed by removal.
- **Check:** QA-PERF-01

### L07b-0032 · B0, global
- **Path:** `10 Optimization and QA\Development Studies\Performance\Streaming readiness and distant arenas.md`
- **Gist:** Distant content needs a dependency inventory; wait for required presentation or a coherent fallback, never hang, and check camera placement before returning control.
- **Verdict:** APPLIED
- **Applies to:** B0; VaderStage324 `Ready()`; AssetStreaming310 (C7 F9); VaderDirector324 end cover; QA-LIF-06, QA-NET-02
- **How:** The inventory is short: the hall is Parts (no fetch), so readiness waits only on the hilt and dressing meshes; `AS310.has` needs every listed folder, so assets and data are installed before the streaming edit (C7 §11.4). The black holds ≤ 1.00 s then plays stand-ins; the restore runs at 24.60 under black so the gameplay camera is back before the fade-up at 25.00.
- **Check:** QA-LIF-06, QA-LIF-02

### L07b-0033 · FX-*
- **Path:** `10 Optimization and QA\Development Studies\Performance\Texture memory and reuse decisions.md`
- **Gist:** Size textures to what the camera resolves, reuse asset ids instead of uploading copies, and check close-up cinematics separately.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderFX324; C4 §1.3 (13 keys from `VFXTextures181`/`165`); S03, S08; QA-VFX-01, QA-VIS-01
- **How:** No texture is added (owner rule 3; the account was banned for uploads): every emitter and Beam uses the 13 existing keys. The close lenses are where reuse can show: S03 (≈ 4 studs from the blade, `VFX_trail_soft` stretched over 0.36 studs; haze `VFX_smoke_puff` at 1–3 studs) and S08 (≈ 4.5 studs, `ring_soft` at the palm) are checked for pixel edges in QA-VIS.
- **Check:** QA-VFX-01, QA-VIS-01

### L07b-0034 · global
- **Path:** `10 Optimization and QA\Development Studies\Performance\Thermal decline and device baselines.md`
- **Gist:** Sustained device behaviour needs a stated baseline device and repeated play; emulator results do not prove mobile performance.
- **Verdict:** APPLIED
- **Applies to:** C8 §9 (owner sessions), §11 report; QA-PERF-01
- **How:** The only device is the owner's desktop (i9-14900KF, unstable on its old BIOS; C8 asks for ≥ 8 GB free before Play). The report names that machine, labels Edit timings as proxies and lists phones and low-end hardware under NEXT as untested; nothing claims the 25 s cut is "optimised for mobile".
- **Check:** QA-PERF-01

### L07b-0035 · S03, S07, S10b
- **Path:** `10 Optimization and QA\Development Studies\Performance\Transparency overlap investigation.md`
- **Gist:** Overlapping large translucent layers, especially with the camera inside them, cost far more than isolated tests suggest; test on bright and dark backgrounds.
- **Verdict:** APPLIED
- **Applies to:** FX-AURA-HAZE, FX-PUSH, FX-FINAL; hall haze and fog bank (≈ 100 live); S03, S07, S10b, S12; QA-PERF-01, QA-VFX-06
- **How:** Overdraw peaks where the lens sits in layered haze: S03's close mask (body haze and wisps at ≈ 4 studs), S07 (push rings growing to 145 % of frame height at 0.86–0.93 transparency), S10b (he walks out of haze toward the lens) and S12 over 100 hall-haze particles. Proposal for C8: QA-PERF-01 captures 4.90–6.40, 11.80–12.10 and 17.00–18.40 as separate windows, and the haze is judged against both black and the door spill.
- **Check:** QA-PERF-01, QA-VFX-06

## 07 Game Design and Combat\Development Studies\Player onboarding

### L07b-0036 · global, CAM-PRESSURE
- **Path:** `07 Game Design and Combat\Development Studies\Player onboarding\Accessibility choices before overload.md`
- **Gist:** Motion, text and audio preferences must be honoured and persist; turning speech off must not remove essential cues.
- **Verdict:** APPLIED
- **Applies to:** VaderDirector324 flags; CAM-PRESSURE; strobes, panel deaths (C4 §4.2–4.4); C1 §1; C8 §6.17; QA-ACC-01…08, QA-CAM-08
- **How:** Flags are read at each `new()`. ReducedFlashes swaps the panel stutters for 0.20 s fades and the strobes for a cosine with no misses or stutter; Subtitles off removes captions only. C1 and C8 disagree on the breath dolly under ReducedMotion (C1 removes it with the drift; C8 QA-CAM-08/ACC-03 keep it as path). Proposal for C1/C8: one rule; default C1's (it is a periodic oscillation, the motion ReducedMotion targets).
- **Check:** QA-CAM-08, QA-ACC-01, QA-ACC-03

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
- **How:** Reason: NA-GAMEPLAY — Q dash tutorial; nothing in the ultimate uses Q or teaches controls.
- **Check:** —

### L07b-0039 · —
- **Path:** `07 Game Design and Combat\Development Studies\Player onboarding\Cooldown hints and failed attempts.md`
- **Gist:** Repeated presses on an unavailable action need the real reason (cooldown, no target, phase) shown on the existing card, not a generic hint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — ability-card hints; the HUD is hidden and Session C2's second T press must simply change nothing.
- **Check:** —

### L07b-0040 · —
- **Path:** `07 Game Design and Combat\Development Studies\Player onboarding\First-session goals and a clean stopping point.md`
- **Gist:** A first session should end on a visible accomplishment and an optional next goal, with readiness kept separate from results.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — session progression; the ultimate is a mid-match moment with no rewards or menus.
- **Check:** —

### L07b-0041 · —
- **Path:** `07 Game Design and Combat\Development Studies\Player onboarding\From bots to unpredictable opponents.md`
- **Gist:** Teaching should move from predictable bots to human-like variety without bots knowing more than a human could.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — opponent progression; the cut's opponent is a staged double.
- **Check:** —

### L07b-0042 · —
- **Path:** `07 Game Design and Combat\Development Studies\Player onboarding\Hints that respond to demonstrated difficulty.md`
- **Gist:** Hints should trigger on observed difficulty, be dismissible, and stay out of high-attention combat moments.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — tutorial hints; C5 places no voice line, so the cut shows no text at all.
- **Check:** —

### L07b-0043 · —
- **Path:** `07 Game Design and Combat\Development Studies\Player onboarding\INDEX.md`
- **Gist:** Index of the eighteen player onboarding notes with one-line summaries and the protected owner rules.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation index; members have their own entries (L07b-0036…0053).
- **Check:** —

### L07b-0044 · B6, B7, S11, S12
- **Path:** `07 Game Design and Combat\Development Studies\Player onboarding\Introducing G without teaching regular stun.md`
- **Gist:** G is the only stun/knockdown move; its cinematic must let attacker and victim see the outcome and know where normal control resumes.
- **Verdict:** REFERENCE
- **Applies to:** B6, B7; S11, S12; K-05, K-12; VaderDirector324 end cover; QA-VIS-04, QA-LIF-01
- **How:** Vader's ultimate is on T and changes no gameplay rule (brief §1.2-12); the server's existing finish and knockdown at 25.00 are untouched. The transferable part is the victim's read: the collapse 19.37–20.10 and the held final image make the outcome plain, and control returns only after the fade 24.60–25.00, never mid-image. Reviewers check that in the Session A recording.
- **Check:** QA-VIS-04, QA-LIF-01

### L07b-0045 · —
- **Path:** `07 Game Design and Combat\Development Studies\Player onboarding\Joining friends without losing orientation.md`
- **Gist:** Newcomers joining friends need the round phase, the friend's location and their next possible action, without forced solo tutorials.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — lobby and round admission; unrelated to the cutscene.
- **Check:** —

### L07b-0046 · —
- **Path:** `07 Game Design and Combat\Development Studies\Player onboarding\Language-light instruction with precise meaning.md`
- **Gist:** Visual instructions need precise meaning, real device glyphs and whole-sentence localisation, especially for restrictions.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — instruction text and icons; the cut adds no text and no comic captions (owner rule 8).
- **Check:** —

### L07b-0047 · —
- **Path:** `07 Game Design and Combat\Development Studies\Player onboarding\Learning defense through readable outcomes.md`
- **Gist:** Teach one defensive concept with a legible threat and an accepted-defence result, without slowed fake animations.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — defence tutorial; the opponent's guard at 18.60 is choreography (C3), not a teachable defence.
- **Check:** —

### L07b-0048 · —
- **Path:** `07 Game Design and Combat\Development Studies\Player onboarding\Practice tasks without restoring test spawning.md`
- **Gist:** Practice should teach one transferable skill under real rules and never restore the removed testing spawn.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — practice modes; the Edit harness is Studio-only, not a player spawn option.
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

### L07b-0051 · K-01, K-05
- **Path:** `07 Game Design and Combat\Development Studies\Player onboarding\Teaching regular attacks and confirmed outcomes.md`
- **Gist:** Players must tell an attempted hit from a confirmed one; feedback should never celebrate an outcome the server rejected.
- **Verdict:** REFERENCE
- **Applies to:** K-01, K-05; FX-CATCH, FX-STROKE; C4 §7.1; QA-VFX-02
- **How:** Informs the cut's two-contact hierarchy: the catch at 14.05 deals nothing, so its stack is dark (a dark pulse, never brighter than the frame before, no FX light), while only K-05 at 19.30 gets the warm-red frame, the 2.0 impact light and the sparks, and only K-05 is paired with the server hit. Reviewers check in S11 that the stroke reads as the decisive blow.
- **Check:** QA-VFX-02, QA-VIS-02

### L07b-0052 · —
- **Path:** `07 Game Design and Combat\Development Studies\Player onboarding\The first actionable moment.md`
- **Gist:** The first session should reach a meaningful choice quickly, never accepting input before the character or UI is ready.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — first-session flow; the cut's readiness gate (black ≤ 1.00 s) is L07b-0015.
- **Check:** —

### L07b-0053 · —
- **Path:** `07 Game Design and Combat\Development Studies\Player onboarding\The first defeat as a learning opportunity.md`
- **Gist:** After a first defeat, explain the confirmed cause and the route back, without blame or a shop push.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — post-defeat flow; the victim seeing their own double take the stroke is brief §3.3's decision.
- **Check:** —

## 14 Studio Production\Development Studies\Production and release

### L07b-0054 · global
- **Path:** `14 Studio Production\Development Studies\Production and release\A release is more than one place file.md`
- **Gist:** A release is scripts, assets, configuration and data; keep a manifest of every dependency and separate candidate, tested and published states.
- **Verdict:** APPLIED
- **Applies to:** C7 §11 (`Pending324/vader324/manifest.json`); C8 §10; QA-CON-04, QA-CON-05, QA-REG-03
- **How:** The manifest lists every 324 module, data child and the four `Q.Vader324` / config / client / streaming insertions with bytes and FNV-1a, the allow-listed asset ids (bank, `HeroVO_DarthVader_*`, `VFXTextures181`/`165`, the 21 copied meshes) and the expected fingerprints after both 324 installs; the build log marks each item staged, installed, Edit-verified or Play-verified. Publishing stays the owner's.
- **Check:** QA-CON-04, QA-REG-03

### L07b-0055 · global
- **Path:** `14 Studio Production\Development Studies\Production and release\Acceptance gates and owner handoff.md`
- **Gist:** A handoff states what changed, what was tested, the artifacts, the rollback and what remains uncertain, so the owner can decide quickly.
- **Verdict:** APPLIED
- **Applies to:** C8 §11 report; brief §12
- **How:** The report opens with the `headline` block, uses FIXED • IMPROVED • TESTED • FOUND • NEXT, labels every claim static / Edit-verified / Play-verified, names `Vader324 = false` on `UltimateConfig101` as the one-step rollback, keeps unresolved defects in FOUND with severity, and ends "Press Ctrl+S, then Publish."
- **Check:** QA-VIS-04

### L07b-0056 · global
- **Path:** `14 Studio Production\Development Studies\Production and release\Asset permissions as release dependencies.md`
- **Gist:** An asset present in Studio may be unusable in the experience; permission and moderation state are part of readiness, checked on the actual runtime id.
- **Verdict:** CONSTRAINT
- **Applies to:** CinemaCues264.Q.Vader324; VaderFX324; Vader324Assets; C4 §1.3; C5 §9; QA-AUD-01, QA-VFX-01
- **How:** Only ids already in the place are used (the `Sound135` bank, the 13 texture keys, the hilt and 189/264 prop meshes); nothing is uploaded (owner rule 3; two bans for voice-clone uploads). Edit can show assets a live server cannot load, so Session A must hear the breath and saber approximations and see the blade texture in Play.
- **Check:** QA-AUD-01, QA-VFX-01

### L07b-0057 · global
- **Path:** `14 Studio Production\Development Studies\Production and release\Backup restoration drills.md`
- **Gist:** A backup only counts if it holds everything needed and has actually been restored once in a separate place.
- **Verdict:** APPLIED
- **Applies to:** UltimateBackups `<Name>_pre324y`; C7 §8.8; C8 §5.6; QA-REG-03
- **How:** The five shared scripts are backed up in Studio and as source offline. Restoring a backup over a live script would erase Battle Beast's rows (C7 §8.8), so the drill is a clone: copy `UltimateConfig101_pre324y` to a scratch folder, compare its FNV with the step-0 fingerprint and check that "live minus our exact insertions" equals it (C8 §5.6). The live module is never overwritten.
- **Check:** QA-REG-03, QA-CON-05

### L07b-0058 · global
- **Path:** `14 Studio Production\Development Studies\Production and release\Configuration defaults and failed retrieval.md`
- **Gist:** Treat configuration as a schema with ranges and defaults; reject inconsistent snapshots and degrade critical features explicitly.
- **Verdict:** APPLIED
- **Applies to:** UltimateConfig101 `-- 324y` block; VaderDirector324 `new()` (C7 §5.2); `C.Validate`; QA-CON-01, QA-CON-02, QA-LIF-07
- **How:** The block runs when `GetAttribute("Vader324") ~= false`, so a missing attribute means enabled; the director plays 324 only when `profile.Duration == 25.0`, else v264. A half-consistent snapshot (25.0 with a stale DamageAt from a later retime line) would pass that test. Proposal for C7: the director also requires `profile.DamageAt == 19.3` (±0.001) before choosing 324, else `Fallback264`, with reason code `profile_mismatch`.
- **Check:** QA-CON-01, QA-LIF-07

### L07b-0059 · global
- **Path:** `14 Studio Production\Development Studies\Production and release\Cross discipline definition of done.md`
- **Gist:** Done means the whole interaction works for every viewer, including interruption and cleanup, not that each discipline reported success alone.
- **Verdict:** APPLIED
- **Applies to:** C8 §1 (completion levels), §9; QA-LIF-01, QA-LIF-03, QA-NET-01, QA-DMG-01, QA-VIS-04
- **How:** "Done" is one scenario seen from three seats: caster and target see the 25.00 s with the hit at 19.30, a bystander sees nothing change, an interrupt at any of C8's nine times restores fully, and Lighting equals its snapshot. A strong Edit animatic of the hallway, or a passing headline block alone, is "Edit-verified", not done.
- **Check:** QA-LIF-01, QA-VIS-04

### L07b-0060 · global
- **Path:** `14 Studio Production\Development Studies\Production and release\Dependency ordering and readiness gates.md`
- **Gist:** Map the dependency order and track each piece as authored, exported, permitted, integrated and runtime-checked, with fallbacks for optional parts.
- **Verdict:** APPLIED
- **Applies to:** brief §9.9; G1; C7 §7, §11.4; QA-LIF-06
- **How:** G1 (hall at O in the dark, light census, sV, the hilt's emitter end, trooper R6 frames, `Technology`, TimeScale emission) precedes every value that depends on it; the asset copy and data precede the `AssetStreaming310` edit, because `AS310.has` waits for every listed folder (C7 F9). Missing `Vader324Assets` is the optional case (stand-ins); the 19.30 damage depends on none of it.
- **Check:** QA-LIF-06

### L07b-0061 · global
- **Path:** `14 Studio Production\Development Studies\Production and release\Evidence ledgers for assistant work.md`
- **Gist:** Assistant handoffs must show each claim's basis, separating downloaded from watched media and proposals from code that actually ran.
- **Verdict:** APPLIED
- **Applies to:** this ledger; C6 receipts (Rogue One = memory/description); C8 §11 rules
- **How:** This ledger states what was read, that no media was opened, and marks every unbuilt change "Proposal for Cn"; C7's offline facts are labelled as the 2026-10-22 save, which predates the kit upgrade and `Cutscenes324`. The build log keeps staged, Edit-verified and Play-verified apart.
- **Check:** QA-VIS-04

### L07b-0062 · global
- **Path:** `14 Studio Production\Development Studies\Production and release\Incident containment before broad repair.md`
- **Gist:** Contain harm with the smallest verified control, preserve evidence, confirm it works for running sessions, then repair narrowly.
- **Verdict:** APPLIED
- **Applies to:** UltimateConfig101 kill switch `Vader324`; VaderDirector324 (C7 §5.2, §8.8); QA-LIF-07
- **How:** The smallest control is `Vader324 = false`: the profile reverts to v264's 40 / 32.0 and `VaderDirector324.new` returns `VaderDirector264.new`. The note asks whether it reaches running sessions: it does not, because the block is read at module load (C7: "servers started afterwards"). Proposal for C8: the report says so in plain words, and QA-LIF-07 also flips the attribute while a scene plays, checking that scene completes or restores cleanly.
- **Check:** QA-LIF-07

### L07b-0063 · —
- **Path:** `14 Studio Production\Development Studies\Production and release\INDEX.md`
- **Gist:** Index of the production and release studies.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation only; its members have their own entries (L07b-0054…0070).
- **Check:** —

### L07b-0064 · global
- **Path:** `14 Studio Production\Development Studies\Production and release\Knowledge maintenance after implementation.md`
- **Gist:** After building, update the smallest relevant notes with current behaviour, revision and tests, and mark superseded proposals explicitly.
- **Verdict:** APPLIED
- **Applies to:** `04 Characters and Pop Culture/SMASH Roster/Darth Vader.md`; `99 Vault Administration/History/Open issues.md`; brief §12
- **How:** Proposal for the lead (after Phase C): `04 Characters and Pop Culture/SMASH Roster/Darth Vader.md` records the 324 cut (THE HALLWAY, 25.00 s, DamageAt 19.30, `V132N` order 324 → 264 → 120, kill switch) and marks v264's tube glow and 33.03 graze as superseded faults; `Open issues` keeps `B.saber`/`B.vaderBreath` open as bank gaps (approximated, not solved).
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
- **How:** Reason: NA-RECORD — package policy; `Vader324Assets` is a plain 21-part copy, not a package.
- **Check:** —

### L07b-0067 · global
- **Path:** `14 Studio Production\Development Studies\Production and release\Reviewable change boundaries.md`
- **Gist:** Each change needs a clear reason and a limited, reversible surface; do not mix visuals, architecture and balance, and compare current files first.
- **Verdict:** APPLIED
- **Applies to:** brief §1.3, §9.1; C7 §8.1; QA-CON-04, QA-CON-05, QA-REG-03
- **How:** 324 is presentation only: copied modules plus exact-string insertions into five shared scripts, each re-read at install time because Battle Beast 324 edits the same scripts the same day. Range 60, aim, damage 100 and splash values are copied, not retuned, and Vader's kit (being upgraded by another agent) is read as data only.
- **Check:** QA-CON-04, QA-REG-03

### L07b-0068 · global
- **Path:** `14 Studio Production\Development Studies\Production and release\Rollback across code config and data.md`
- **Gist:** Rollback must list code, config, assets and data layers separately, with the operator, the impact and a check after restoring.
- **Verdict:** APPLIED
- **Applies to:** C7 §8.8; UltimateConfig101; UltimateBackups; QA-LIF-07
- **How:** Three layers, no data layer: the attribute (instant, new servers); removing our inserted strings from the five scripts in reverse install order (never restoring `_pre324y` copies if Battle Beast installed after us); then deleting the inert modules and `Vader324Assets` once no streaming row lists them. QA-LIF-07 and session D rerun after any layer.
- **Check:** QA-LIF-07, QA-REG-03

### L07b-0069 · global
- **Path:** `14 Studio Production\Development Studies\Production and release\Source of truth and artifact lineage.md`
- **Gist:** Name the authoritative artifact for each decision and keep a lineage from runtime reference back to the exact source revision.
- **Verdict:** APPLIED
- **Applies to:** Vader324Assets (C7 §7.2 `Src324`, `Built324`); VaderStage324 (v120 lines 34–171); QA-CON-05
- **How:** Runtime truth is the live place (Phase C step 0 re-reads it); the 2026-10-22 save and the staged 323 sources are older evidence. Lineage is already in C7: each copied part carries `Src324 = <source full name>`, the folder `Built324` and `PartCount324 = 21`, and the hall's copied v120 builder lines are cited by range, with `VaderStage120` itself untouched.
- **Check:** QA-CON-05

### L07b-0070 · global
- **Path:** `14 Studio Production\Development Studies\Production and release\Tool and plugin evaluation before adoption.md`
- **Gist:** Adopt a tool only for a named bottleneck after an isolated round trip, checking the installed version, licensing and destructive defaults.
- **Verdict:** CONSTRAINT
- **Applies to:** C4 §1.6 (VFX Forge); C2 (Eclipse review); brief §1.2-10
- **How:** No plugin is installed or updated for 324. Forge previews presets in Edit and its values are typed into `VaderFX324.PRESETS`; Eclipse is used for pose review; nothing depends on either at runtime, and their installed versions are recorded when used (L07b-0162).
- **Check:** QA-CON-05

### L07b-0071 · —
- **Path:** `14 Studio Production\Knowledge\Development\Production routes.md`
- **Gist:** A list of cross-discipline note pairs that share a production dependency, such as camera lease with movement lease.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation between disciplines; the pairs that bear on the cut have their own entries in B07a/B07b.
- **Check:** —

## 10 Optimization and QA\Development Studies\Quality assurance

### L07b-0072 · global
- **Path:** `10 Optimization and QA\Development Studies\Quality assurance\Behavior oracles before automation.md`
- **Gist:** A test needs an independent oracle of the correct result; repeating the implementation's formula lets both share one mistake.
- **Verdict:** APPLIED
- **Applies to:** QA324V; C8 §5.7, §6.1, §7; QA-FPS-02, QA-CON-02, QA-ANI-19, QA-ANI-13
- **How:** C8's rate oracle recomputes brief §8.2 without `C.Tau` (τ 12.94, 13.08, 13.20, 13.35, 18.55, 24.1833), its geometry oracle reads the hall from the brief's dimensions confirmed by rays, and contacts come from posed doubles and the evaluated blade, never the composer's tables. Every probe has a known-bad control (C8 §7) so a green result proves rejection works.
- **Check:** QA-FPS-02, QA-CON-02

### L07b-0073 · global
- **Path:** `10 Optimization and QA\Development Studies\Quality assurance\Cancellation matrix for temporary features.md`
- **Gist:** List every way a temporary feature can end and define the camera, input, sound, effect and callback state for each ending.
- **Verdict:** APPLIED
- **Applies to:** VaderDirector324; C8 QA-LIF-03, §9 Session C; QA-LIF-05
- **How:** C8 interrupts at 0.10, 2.0, 4.31, 13.2, 14.07, 19.31, 23.0, 24.45, 24.80 plus a fault at 9.0. Two endings this cut can leave dirty are missing. Proposal for C8: add 7.95 (D3 rebound in flight, bolt pool and impact light live) and 11.85 (the push's `VaderBlur324` and grade pulse at peak); each must leave camera, `MouseBehavior`, HUD, letterbox, Lighting, Blur Size and sounds as the snapshot.
- **Check:** QA-LIF-03, QA-LIF-05

### L07b-0074 · global
- **Path:** `10 Optimization and QA\Development Studies\Quality assurance\Evidence labels and test completion.md`
- **Gist:** Label evidence by the work actually done (read, sampled, viewed, static, runtime); a failed test plus an edit stays open until rerun.
- **Verdict:** APPLIED
- **Applies to:** C8 §1 (evidence table, "not run is not pass"), §10, §11; this ledger's header
- **How:** Every QA line carries static / Edit-verified / Play-verified / visually reviewed (mode); a probe that failed and was then fixed is reported only after its rerun. QA-CAM-11's "brightest pixel" is labelled Edit proxy until the Play cluster check runs; *Rogue One* receipts stay `memory`/`description`.
- **Check:** QA-VIS-04

### L07b-0075 · —
- **Path:** `10 Optimization and QA\Development Studies\Quality assurance\INDEX.md`
- **Gist:** Index of the quality assurance studies.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation only; the QA notes have their own entries (L07b-0072…0088).
- **Check:** —

### L07b-0076 · B7, S12
- **Path:** `10 Optimization and QA\Development Studies\Quality assurance\Input switching and focus recovery.md`
- **Gist:** Test device switches during menus, cutscenes and actions; hidden controls must not consume input and held buttons must not fire on return.
- **Verdict:** REFERENCE
- **Applies to:** B7; S12; VaderDirector324 restore (24.60) and fade (25.00); C8 §9 Session C
- **How:** Informs the return: the director restores camera and `MouseBehavior` only; input belongs to existing systems. Session C1 already presses Esc in the slow window. Proposal for C8: Session C adds "hold W and M1 from 24.0 through the return"; pass = no stray attack or lurch on the first gameplay frame and no camera snap.
- **Check:** QA-LIF-02

### L07b-0077 · global
- **Path:** `10 Optimization and QA\Development Studies\Quality assurance\Minimal reproduction and state capture.md`
- **Gist:** Bug reports record build, hero, map, input, start state, actions and expected versus observed; narrow to the first divergence.
- **Verdict:** APPLIED
- **Applies to:** C8 §8.4 defect log; VaderUltPreview324 `step`, `tau`, `blade`, `bolts`
- **How:** Each defect row records first visible frame, shot, t, τ, rate, layer (body, contact, blade, bolt, camera, VFX, light, audio, stage, clock), hypothesis and a one-variable retest from the same camera. A clock-layer defect is first re-run on a spec copy with `timeRate = {{0, 1}}` and no holds, to separate the body from the slow motion.
- **Check:** QA-FPS-01

### L07b-0078 · global
- **Path:** `10 Optimization and QA\Development Studies\Quality assurance\Multi client observation matrices.md`
- **Gist:** Build a matrix of roles (attacker, target, bystander, late observer) against event stages; viewpoints may differ in look but never in outcome.
- **Verdict:** APPLIED
- **Applies to:** C8 §3.6; QA-NET-01, QA-NET-02, QA-DMG-01
- **How:** Rows Start → ignition 4.30 → catch 14.05 → hit 19.30 → restore 24.60; columns caster, target, bystander, late joiner. Every owner session uses a bot target, so the target seat (which also runs the director and sees the stroke on itself) is never observed by a human. Proposal for C8: one optional run in Studio's two-player local server with the second client as the target.
- **Check:** QA-NET-01, QA-NET-02

### L07b-0079 · global
- **Path:** `10 Optimization and QA\Development Studies\Quality assurance\Network adversity without changing rules.md`
- **Gist:** Under delay, old confirmations must not damage new targets or restart ended camera sequences; test with recorded simulation settings.
- **Verdict:** APPLIED
- **Applies to:** VaderDirector324 `new()`; C7 §5.9; QA-NET-02, QA-LIF-05
- **How:** A repeated Start for the same id is ignored (`stop("replaced")` then one director), and a late first Update enters at the current shot with no ignition or flash replay (QA-NET-02 at 0.6, 4.31, 13.2, 19.4, 23.0). Proposal for C8: an optional owner run with Studio's incoming replication lag at 0.25 s, checking the join shot and that `hp=` stays in [19.30, 19.45].
- **Check:** QA-NET-02, QA-DMG-01

### L07b-0080 · global
- **Path:** `10 Optimization and QA\Development Studies\Quality assurance\Regression boundaries for approved behavior.md`
- **Gist:** Protect approved locomotion, UI, controls and the G-only rule as fixed baselines, checked against the current revision.
- **Verdict:** CONSTRAINT
- **Applies to:** brief §1.3; C7 §1.1 "Never edited"; C8 §5.6; QA-CON-04, QA-CON-05, QA-REG-03, QA-LIF-07
- **How:** The protected list is fingerprinted before and after: Vader's kit (`ServerScriptService.DarthVader`, Duel and Blender clip modules), `RosterWardrobe`, `Anim323`, `LocoPack322`, `LocomotionMotion178`, `CombatTiming324`, `HeroPower323`, all 323, Battle Beast 324, v120 and v264 modules, `UltimateService101`, `CinematicActors104`. With `Vader324 = false`, v264 plays exactly as today (session D).
- **Check:** QA-CON-05, QA-LIF-07

### L07b-0081 · global
- **Path:** `10 Optimization and QA\Development Studies\Quality assurance\Release acceptance with unresolved defects.md`
- **Gist:** Release decisions need explicit criteria and an honest, classified defect list; cosmetic issues may ship, control or data failures may not.
- **Verdict:** APPLIED
- **Applies to:** C8 §11; brief §12; UltimateConfig101 kill switch
- **How:** Proposal for C8: the report marks blocking classes. Any failure of QA-LIF-02/03 (restore), QA-DMG-01, QA-CON-04/05, QA-VFX-07 (gore reading), QA-VFX-02 (a white flash) or QA-ACC-01 (strobes under ReducedFlashes) keeps `Vader324 = false`; cosmetic findings (a QA-VIS note, a probe margin, the 2.3/2.65 scale reports) may ship with the switch on, listed under FOUND with mitigation.
- **Check:** QA-LIF-02, QA-VFX-07

### L07b-0082 · global
- **Path:** `10 Optimization and QA\Development Studies\Quality assurance\Respawn and character replacement testing.md`
- **Gist:** Respawn is a boundary; the new character must not inherit old camera, sound, animation or restrictions, checked over several cycles.
- **Verdict:** APPLIED
- **Applies to:** VaderDirector324 restore; C8 §9 Session C steps 3–5; QA-LIF-03, QA-LIF-04
- **How:** Already adopted by C8: reset at the catch (14 s) and just after the stroke (19.5 s), then a third full cycle after respawn; pass = gameplay camera, HUD and arena lighting back, with no letterbox, dark hall, strobes, haze, blade light or slowed breath left. A duplicated subscription would first show on that third cycle.
- **Check:** QA-LIF-03, QA-LIF-04

### L07b-0083 · global
- **Path:** `10 Optimization and QA\Development Studies\Quality assurance\Risk based test selection.md`
- **Gist:** Spend testing where failure costs most and uncertainty is highest; pick a normal path, a boundary and an interruption, and say why others were omitted.
- **Verdict:** APPLIED
- **Applies to:** C8 §1 rule 6; QA-ANI-01, QA-ANI-05, QA-ANI-10, QA-ANI-12, QA-CAM-10, QA-LIF-03
- **How:** C8 orders risk as the note asks: pops and plants on seven bodies (the owner's standing complaint), K-01/K-05 and the blade rows at every scale (also the no-gore guarantee), the clash and ignition frames, then lifecycle and effects. The report names the omissions with reasons: scales 2.3/2.65 reported only (C3 §6.5), phones, and two human clients.
- **Check:** QA-ANI-10, QA-LIF-03

### L07b-0084 · global
- **Path:** `10 Optimization and QA\Development Studies\Quality assurance\Security regression at interaction boundaries.md`
- **Gist:** A button is not an authorisation boundary; test invalid, repeated and stale requests and confirm rejections leave state unchanged.
- **Verdict:** CONSTRAINT
- **Applies to:** UltimateService101 (unchanged); VaderDirector324; QA-CON-04, QA-CON-05
- **How:** The cut adds no client-to-server path: activation, target choice and the 19.30 hit stay in the untouched `UltimateService101`, and no 324 module contains a RemoteEvent or RemoteFunction. The director exists only after a server Start, so nothing heavy (358 hall parts, seven actors) is built before authorisation; Session C2's second T press must change nothing.
- **Check:** QA-CON-04, QA-CON-05

### L07b-0085 · global
- **Path:** `10 Optimization and QA\Development Studies\Quality assurance\Static analysis and runtime evidence.md`
- **Gist:** Static diagnostics and runtime tests answer different questions; record baseline warnings and say which branches actually ran.
- **Verdict:** APPLIED
- **Applies to:** C7 §0 (`apply324y.py`, selene), §2.14; C8 §3.1; QA-CON-05
- **How:** Static checks run offline on the staged sources (selene parse of every edited file, purity, no remotes, no Animation instances, no `Trail`, no stray ids, no mid-line comments), not through Studio Script Analysis, which stays off on this PC (it used about 15 GB). The report lists unexecuted branches: `Fallback324`, `Fallback264` remap and the hall park cache unless they ran.
- **Check:** QA-CON-05

### L07b-0086 · global
- **Path:** `10 Optimization and QA\Development Studies\Quality assurance\Test data and repeatable fixtures.md`
- **Gist:** A repeatable test needs a known minimal fixture, its revision recorded, a restored environment afterwards and recorded seeds.
- **Verdict:** APPLIED
- **Applies to:** VaderUltPreview324 `setup`/`teardown`; ActorsShim324V; VaderStage324 (`Random.new(324)`, C7 H2); QA-LIF-04, QA-ANI-10
- **How:** Fixtures are the shim doubles at 0.8, 1.0, 1.3, 1.6, 2.0 (2.3, 2.65 reported), a caped target (`o.targetCape`), a dressed Vader from `RosterWardrobe` plus a data copy of the kit's saber lines, built through the real `setup` path; the hall greebles use seed 324 and the payload seed 324, so two runs match; teardown must leave nothing (census).
- **Check:** QA-LIF-04, QA-ANI-10

### L07b-0087 · global
- **Path:** `10 Optimization and QA\Development Studies\Quality assurance\Test doubles and service failure boundaries.md`
- **Gist:** Simulated services narrow what a test proves; list every substitution beside its result and keep a real integration check.
- **Verdict:** APPLIED
- **Applies to:** ActorsShim324V; VaderUltPreview324 config stub and `killswitch`; C8 §6.17; QA-ACC-04, QA-LIF-07, QA-PERF-01
- **How:** Edit results list their substitutions: `ActorsShim324V` for `CinematicActors104`, a config stub (or a clone with `Vader324 = false`), `VaderDirector264` as a stub in the kill-switch test, ReducedMotion through the flag table, timing as an Edit proxy, no audio heard. Each has its Play counterpart: Sessions A (look, damage), B (settings), C (interrupts), D (real v264).
- **Check:** QA-LIF-07, QA-PERF-01

### L07b-0088 · global, S08
- **Path:** `10 Optimization and QA\Development Studies\Quality assurance\Visual regression with matched conditions.md`
- **Gist:** Compare images only under matched camera, FOV, viewport, settings, lighting and time; pair stills with normal-speed playback and judge invariants.
- **Verdict:** APPLIED
- **Applies to:** C8 §8.1–8.3; QA-VIS-01…03; QA-CAM-10, QA-CAM-11
- **How:** Every still is slated (spec FNV, frame, t, τ, rate, FOV, aspect, target and scale, sV, fx on/off) and taken from the shot camera at fixed frames (ignition 258–270, clash 843, contact 1158); particles vary, so the judged invariants are the unobscured palm, helmet and opponent torso and the blade line, then normal-speed playback (and the S08 τ-paced strip) confirms timing.
- **Check:** QA-CAM-10, QA-VIS-02

## 10 Optimization and QA\Development Studies\Security and abuse

### L07b-0089 · global
- **Path:** `10 Optimization and QA\Development Studies\Security and abuse\A trust map for every consequential action.md`
- **Gist:** Trace every consequential action from entry point to mutation, listing what the client may choose and what the server derives.
- **Verdict:** CONSTRAINT
- **Applies to:** UltimateService101; UltimateConfig101; QA-CON-04
- **How:** In the ultimate's row the client chooses nothing the cut depends on: the server picks the target, the start stamp, the 25.0 / 19.30 profile and the single hit. 324 changes presentation and one config block, so the trust map is unchanged and `UltimateService101` stays byte-identical.
- **Check:** QA-CON-04

### L07b-0090 · —
- **Path:** `10 Optimization and QA\Development Studies\Security and abuse\Admin commands with narrow capabilities.md`
- **Gist:** Admin tools need an allowlist of explicit, authenticated, audited operations, never generic dynamic execution.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — admin tooling; `VaderQA324`/`VaderQA324FX` act only under `RunService:IsStudio()`.
- **Check:** —

### L07b-0091 · global
- **Path:** `10 Optimization and QA\Development Studies\Security and abuse\Defensive fuzzing of request handlers.md`
- **Gist:** Feed validators bounded malformed cases locally and check independent invariants: rejected input changes nothing and stays cheap.
- **Verdict:** APPLIED
- **Applies to:** VaderChoreography324 `C.Validate` (C7 §2.13); C8 §7; QA-CON-02, QA-LIF-06
- **How:** C8's known-bad controls already mutate the spec. Proposal for C8: add NaN and ±inf in a key time, a hold of 0 frames, a rate key after a hold (C7 F11's ordering rule), `space = "train"`, a body key written in real t inside 12.85–13.90, a bolt whose deflect τ follows its end τ, and a `lightProgram` with five lit lamps (rule 14); each must fail validation and play `Fallback324`, never error.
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
- **Applies to:** VaderData324 `timeRate`, `events.holds`, `blade`, `bolts`; C7 §6.3–6.4 and F12; QA-CON-02, QA-FPS-02
- **How:** The spec mixes real seconds (cuts, cues, strobes), τ seconds (bodies, bolts, blade) and frames (holds 3 and 4 = 0.0500 and 0.0667 s). `C.Validate` checks every time is finite and inside [0, 25], converts holds once, snaps to the 60 fps grid (strokeStart 19.18 → 19.1833, oppCollapse 19.37 → 19.3667) and rejects a body key above τ 24.1833.
- **Check:** QA-CON-02, QA-FPS-02

### L07b-0094 · K-05, global
- **Path:** `10 Optimization and QA\Development Studies\Security and abuse\Hit plausibility beyond a claimed target.md`
- **Gist:** A named target is only a claim; the server checks actor, reach and protection, and never accepts a cinematic remnant as a roster actor.
- **Verdict:** CONSTRAINT
- **Applies to:** K-05; VaderStage324 troopers; CinematicActors104 doubles; QA-DMG-01, QA-NET-01
- **How:** The doubles exist only on participant clients at O, about 127,000 studs from any arena, with no tags or player markers; the troopers are anchored Parts with no Humanoid (C7 §3.4), so no hit validator can mistake them for actors. The 19.30 hit is applied by `UltimateService101` to the real target at its arena position.
- **Check:** QA-DMG-01, QA-NET-01

### L07b-0095 · —
- **Path:** `10 Optimization and QA\Development Studies\Security and abuse\Incident containment without destroying evidence.md`
- **Gist:** Stop the harmful operation while preserving logs and snapshots; containment, code rollback and data repair are separate decisions.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — containment by `Vader324 = false` is L07b-0062; the cut has no data to repair and its reason codes stay in Output.
- **Check:** —

### L07b-0096 · —
- **Path:** `10 Optimization and QA\Development Studies\Security and abuse\INDEX.md`
- **Gist:** Index of the security and abuse notes grouped by trust boundary, game rules, privileged surfaces and recovery.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation index; members have their own entries (L07b-0089…0106).
- **Check:** —

### L07b-0097 · —
- **Path:** `10 Optimization and QA\Development Studies\Security and abuse\Proportional enforcement and false-positive recovery.md`
- **Gist:** Refuse invalid effects first and escalate only on strong, reviewable evidence; heuristics such as movement anomalies need authored-motion context.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — anti-cheat consequences; only client doubles move, the real bodies stay parked by the server.
- **Check:** —

### L07b-0098 · —
- **Path:** `10 Optimization and QA\Development Studies\Security and abuse\Rate limits that reflect operation cost.md`
- **Gist:** Rate limits protect server work, including rejected requests, separately from gameplay cooldowns, scoped per player and operation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — request throttling; the cut adds no client requests.
- **Check:** —

### L07b-0099 · —
- **Path:** `10 Optimization and QA\Development Studies\Security and abuse\Release and entitlement gates on the server.md`
- **Gist:** Release, staff, ownership and bot exceptions are server-enforced at selection and at each dependent action.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — roster entitlement; who may play Darth Vader is the existing release policy.
- **Check:** —

### L07b-0100 · —
- **Path:** `10 Optimization and QA\Development Studies\Security and abuse\Replay resistance for claims and completions.md`
- **Gist:** Bind consequential claims to server-issued identity and scope deduplication to the consequence's lifetime.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — ignoring a repeated Start id is L07b-0079; the director keeps only its current scene id.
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
- **Applies to:** VaderDirector324 reason codes (C7 §5.8); `[VaderQA324]` summary line; QA-LIF-06, QA-LIF-07
- **How:** Each reason code (`fallback_264`, `spec_invalid`, `setup_failed`, `lease_lost`, `stage_assets_missing`, `hilt_missing`, `extras_missing`, `fallback_minimal`…) prints once per client with the spec version, never the payload or player data, so repeated ultimates cannot flood Output. The summary line is Studio-only (`IsStudio()` and `VaderQA324`), and the lead reads it only after `get_studio_state` reports Edit.
- **Check:** QA-LIF-06, QA-LIF-07

### L07b-0103 · global
- **Path:** `10 Optimization and QA\Development Studies\Security and abuse\Structural validation before expensive work.md`
- **Gist:** Reject malformed input with cheap type and shape checks before searches, loads or raycasts, and summarise rejections.
- **Verdict:** APPLIED
- **Applies to:** VaderDirector324 `new(payload)` (C7 §5.2 steps 1–4); QA-LIF-06, QA-CON-02
- **How:** The cheap checks come first, in C7's order: the profile (Duration 25.0, else v264), the bystander no-op, then `C.Load("strict")`, all before the 358-part hall, five troopers or two doubles are built. A failure prints one reason code and plays `Fallback324`, whose own hall is five Parts, so the rejection path stays cheaper than the scene.
- **Check:** QA-LIF-06, QA-CON-02

### L07b-0104 · global
- **Path:** `10 Optimization and QA\Development Studies\Security and abuse\Third-party scripts and asset dependency review.md`
- **Gist:** Imported assets and plugins may carry code; enumerate executable descendants, record source and version, and keep a removal plan.
- **Verdict:** CONSTRAINT
- **Applies to:** Vader324Assets (C7 §7.2); VaderStage324 troopers (C7 F7, §3.4); QA-CON-05
- **How:** C7 already avoids the case the note warns about: `StarterCharacter` brings an `Animate` script with 10 Animations, so the troopers are built from Parts. No third-party asset or plugin is added. Proposal for C7: §7.2 step 4 also asserts zero `LuaSourceContainer` descendants in `Vader324Assets` (the hilt carries only a SurfaceAppearance) and prints the class census.
- **Check:** QA-CON-05

### L07b-0105 · S02, S12
- **Path:** `10 Optimization and QA\Development Studies\Security and abuse\User text filtering and authored-content review.md`
- **Gist:** Player text needs platform filtering; authored lines and textures need the owner's stricter moderation review before use.
- **Verdict:** CONSTRAINT
- **Applies to:** C5 §8 (no voice; optional line gate closed); VaderDirector324 subtitles; brief §1.2-11; QA-AUD-02, QA-VFX-01
- **How:** C5 places no voice line, so no subtitle ever shows (QA-AUD-02). If the optional line opens, its caption is the exact text of an existing `HeroVO_DarthVader_*` line checked against the moderation list (no "kill", "die", "blood"); the only TextLabels are `Subtitle` and the Studio timecode, and no texture carries text.
- **Check:** QA-AUD-02, QA-VFX-01

### L07b-0106 · —
- **Path:** `10 Optimization and QA\Development Studies\Security and abuse\World interactions need the same trust boundary.md`
- **Gist:** Prompts and clickable world objects need the same server validation as remotes, including current map membership.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — world prompts; the hall has no prompts, click detectors or touch triggers.
- **Check:** —

## 14 Studio Production\Knowledge\Development

### L07b-0107 · —
- **Path:** `14 Studio Production\Knowledge\Development\Sources and evidence.md`
- **Gist:** Source list for the 2026-10-15 development notes, with the statement that no footage was watched and no scripts were inspected for them.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — a citation index; its evidence boundary is why these entries treat the notes as guidance, not verified behaviour.
- **Check:** —

## 11 UI and UX\Development Studies\UI and accessibility

### L07b-0108 · —
- **Path:** `11 UI and UX\Development Studies\UI and accessibility\Color meaning with redundant labels.md`
- **Gist:** Rarity and ability-type colours need redundant text or symbols so colour alone never carries a decision.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — menu and HUD colour coding; the cut hides the HUD and shows no coloured UI.
- **Check:** —

### L07b-0109 · S02, S12
- **Path:** `11 UI and UX\Development Studies\UI and accessibility\Contrast over metal and moving worlds.md`
- **Gist:** Judge text contrast against the real moving background; white subtitles over a bright effect can vanish, so give critical text a backing.
- **Verdict:** REFERENCE
- **Applies to:** C5 §8.3–8.4 (optional line); VaderDirector324 subtitles; QA-AUD-02, QA-ACC-07
- **How:** Dormant while C5's gate stays closed. If a line is ever placed (C5's candidates sit in B2's dark or at the catch), the worst backgrounds are the cold door spill (S01, S12) and the blade core near frame centre (S02, S08); the plain white caption then goes on the black 10 % bottom bar, sized to fit at 4:3 and 21:9.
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
- **How:** Reason: NA-UI — Figma component handoff; the cut's overlays (letterbox, fade, vignette) reuse 323's values.
- **Check:** —

### L07b-0112 · —
- **Path:** `11 UI and UX\Development Studies\UI and accessibility\Health trails and truthful damage reading.md`
- **Gist:** The red trailing health segment shows recent loss and must stay distinct from current health under rapid hits, healing and respawn.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — health bar; the HUD is hidden and shows the 19.30 loss when it returns at 25.00.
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
- **How:** Reason: NA-RECORD — navigation index; members have their own entries (L07b-0108…0123).
- **Check:** —

### L07b-0115 · —
- **Path:** `11 UI and UX\Development Studies\UI and accessibility\Input glyphs that follow actual context.md`
- **Gist:** Control hints must show the binding usable now and hide while a cinematic or overlay owns input.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — control hints; all hints hide with the HUD for the whole cut.
- **Check:** —

### L07b-0116 · —
- **Path:** `11 UI and UX\Development Studies\UI and accessibility\Loading and stale data as explicit states.md`
- **Gist:** Interfaces must distinguish loading, missing, unavailable and empty, never showing placeholder values as confirmed data.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — menu data states; the cut's loading state is the readiness black (L07b-0015).
- **Check:** —

### L07b-0117 · —
- **Path:** `11 UI and UX\Development Studies\UI and accessibility\Localization expansion in fixed chrome.md`
- **Gist:** Translations change length and word order; store whole messages and let fixed chrome grow or wrap safely.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — UI string layout; the cut shows no text (C5 §8.2).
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
- **How:** Reason: NA-UI — menu typography; the cut's subtitle label keeps 323's drawing and is unused.
- **Check:** —

### L07b-0120 · —
- **Path:** `11 UI and UX\Development Studies\UI and accessibility\Responsive layout with an approved baseline.md`
- **Gist:** Keep the approved canvas at its size and specify how groups adapt across narrow, wide and short viewports.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — HUD and menu layout; framing across aspects is QA-CAM-05 and QA-ACC-07.
- **Check:** —

### L07b-0121 · B2, K-01, K-05
- **Path:** `11 UI and UX\Development Studies\UI and accessibility\Subtitle lanes and audio independence.md`
- **Gist:** Subtitles repeat speech but do not explain consequences; essential events must read without sound, and subtitle lanes must not collide.
- **Verdict:** APPLIED
- **Applies to:** B1, B2, B5, B7; AU-BREATH, AU-HUM; VaderDirector324; QA-VIS-01, QA-ACC-08, QA-AUD-02
- **How:** Half the aura is sound (breath before image, hum), so the muted pass matters more here: QA-VIS-01's effects-off animatic is also watched muted (QA-ACC-08), and the panels dying, the ignition reveal, the catch and the stroke must still read. Proposal for C7: while the director runs it also suppresses the gameplay bottom-right voice-caption lane (a nearby bot's spawn line), so no caption appears in a cut that has none.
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
- **Applies to:** FX-IGNITE, blade, FX-BOLT, FX-DEFLECT, FX-PUSH, FX-CATCH, FX-AURA-HAZE; C8 §8; QA-VIS-01…03, QA-LIF-03
- **How:** One named question per effect, each at its failure axis: the blade at 4 studs (S03 halo fit) and end-on (S02, `bladeEndOn`); bolts at 35 studs (S04: still a narrow streak?); FX-PUSH with the lens inside the rings (S07); FX-CATCH interrupted at 14.07; the aura against black and against the door spill; strobes at Low. Each is logged with condition, result and fix.
- **Check:** QA-VIS-03, QA-LIF-03

### L07b-0125 · FX-IGNITE, FX-STROKE, S02
- **Path:** `03 VFX\Development Studies\VFX production\Asset readiness and honest visual fallbacks.md`
- **Gist:** Plan first-use presentation for effects whose textures may not be ready; fallbacks must already be loaded and late assets must not spawn obsolete effects.
- **Verdict:** APPLIED
- **Applies to:** VaderDirector324 preload (C7 §5.1); blade; FX-IGNITE, FX-DEFLECT, FX-CATCH, FX-STROKE; QA-CAM-11, QA-LIF-06
- **How:** On a cold client a blade whose `VFX_trail_soft` strip has not loaded is invisible at the ignition, and QA-CAM-11 and the reveal fail. Proposal for C7: the preload list adds the essential textures as instances: `VFX_trail_soft` (blade, bolts), `orb` (ignite, deflect, stroke flares), `ring_soft`/`ring_sharp` (catch), `VFX_spark_streak` (K-05 sparks), `VFX_smoke_puff` (aura). Emitters are built at `new()`, never on a late callback.
- **Check:** QA-CAM-11, QA-LIF-06

### L07b-0126 · FX-*
- **Path:** `03 VFX\Development Studies\VFX production\Assigning one visual responsibility to each effect layer.md`
- **Gist:** Give every layer one job (volume, direction, edge break, recent motion) so the effect still reads when optional layers are hidden.
- **Verdict:** APPLIED
- **Applies to:** blade (core / glow / halo); FX-AURA-HAZE (feet, body, shadow, wisp); FX-STROKE; C4 §2.2, §3.2, §6.10; QA-VIS-01
- **How:** C4 already assigns one job per layer: `bladeCore` the line (the only thing over bloom threshold), `bladeGlow` the body, `bladeHalo` the air; AURA_FEET the mist he walks out of, AURA_BODY the lit haze, AURA_SHADOW the one darkening layer, AURA_WISP the curl (droppable). The effects-off pass keeps a thin blade core (C7 `VaderQA324FX`), so the essential layer is reviewed alone.
- **Check:** QA-VIS-01, QA-VFX-08

### L07b-0127 · blade, FX-BOLT
- **Path:** `03 VFX\Development Studies\VFX production\Beam tangents and moving endpoint stability.md`
- **Gist:** Beam curvature comes from attachment orientation and curve sizes; a rotating source can flip a tangent and kink the beam.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderFX324 kind `blade` (C4 §2.2), bolt rigs (§6.2); D1–D5; S03, S05, S11; QA-ANI-12, QA-VIS-02
- **How:** The blade is three FaceCamera Beams E → E + d·L whose source turns fast on the wrist-led deflections and the 7-frame stroke. Rule for C7: `CurveSize0 = CurveSize1 = 0` on every blade and bolt Beam, both attachments on one carrier aligned to the hilt's −Z (never one on the hand and one on the tip part), so no tangent can flip mid-stroke; the start cap is checked against the hilt at S03's 4 studs.
- **Check:** QA-VIS-02, QA-ANI-12

### L07b-0128 · global
- **Path:** `03 VFX\Development Studies\VFX production\Clearing trail history at discontinuous movement.md`
- **Gist:** Trails record history, so relocations, respawns and cinematic teleports need an explicit clear or they bridge unrelated places.
- **Verdict:** APPLIED
- **Applies to:** VaderDirector324 doubles (C7 §5.4); CinematicActors104; QA-VFX-01, QA-LIF-01
- **How:** The cut creates no Trails, but the opponent's double is a clone of any hero moved 127,000 studs to O; a costume Trail would bridge the world, and C8's QA-VFX-01 fails on any Trail "anywhere in the roots", ours or not. Proposal for C7: after placing each double, set every costume Trail `Enabled = false` and `Clear()` it, and `Clear()` every costume ParticleEmitter, repeating on root jumps at cuts; QA-VFX-01 then counts enabled Trails.
- **Check:** QA-VFX-01, QA-LIF-01

### L07b-0129 · S04, S05, FX-DEFLECT
- **Path:** `03 VFX\Development Studies\VFX production\Concurrent effects and palette collision.md`
- **Gist:** Overlapping effects merge into white patches; keep a distinct structural shape per effect and reserve the brightest accent for the meaningful release.
- **Verdict:** APPLIED
- **Applies to:** blade, strobes, FX-BOLT, FX-MUZZLE, FX-DEFLECT, FX-STROKE; C4 §1.2; QA-VFX-06
- **How:** This cut is one hue family: the blade at 1–5° with a pale core, bolts at 10–21° (0.07 thick, 2.4 long), strobes at 2°, sparks at 23–43°. C4 separates them by shape (line, short streak, wall pool, falling streak) and reserves the brightest value for the blade core and K-05. Proposal for C8: a greyscale still at D3 (7.90), where blade, bolt, muzzle and deflect flare coexist, must still show four distinct shapes.
- **Check:** QA-VFX-06, QA-VIS-02

### L07b-0130 · FX-PUSH, FX-CATCH
- **Path:** `03 VFX\Development Studies\VFX production\Flipbook fallback that preserves the effect message.md`
- **Gist:** Flipbooks can be disabled under memory pressure, so an essential cue needs a simpler layer with the same origin, direction and timing.
- **Verdict:** APPLIED
- **Applies to:** `dustFront` (`VFX_smoke_flip4x4`, Grid4x4) in PUSH_FLOOR, CATCH_FLOOR, LAND; C4 §1.3, §6.6–6.9; QA-ACC-06
- **How:** The only flipbook layers are the dust fronts; each shares its row with a static-texture `floorRipple` at the same origin and time, and the Force message itself rides on `forceDark`/`forceEdge` and the post pulse. A disabled flipbook therefore removes only inner dust turbulence, never the catch or the push.
- **Check:** QA-ACC-06, QA-VIS-02

### L07b-0131 · S07, S09
- **Path:** `03 VFX\Development Studies\VFX production\Flipbook gutters and frame-edge contamination.md`
- **Gist:** Atlas frames need gutters and empty first and last frames, or small or distant particles show seams and pops.
- **Verdict:** REFERENCE
- **Applies to:** `dustFront`; S07, S08, S09, S12; QA-VIS-01
- **How:** Only the existing 4×4 smoke atlas is used, so the risk is in viewing: check the dust fronts where they are smallest (the push sweep far down S07) and where backlit (the LAND dust at TL, z ≈ 30, inside the cold spill pool seen in S09/S12) for rectangular borders or frame jumps; a seam goes to FOUND and the row falls back to `VFX_smoke_puff`.
- **Check:** QA-VIS-01

### L07b-0132 · K-03, S06, FX-PIN
- **Path:** `03 VFX\Development Studies\VFX production\Ground effects on slopes and broken surfaces.md`
- **Gist:** Ground rings cannot assume a flat plane; check the perimeter on steps and seams, and shrink the effect where ground is ambiguous.
- **Verdict:** APPLIED
- **Applies to:** FX-PIN `ceilRipple` (size 6), bolt ceiling impacts (C3 B10, B14 at y 14.0); FX-IMPACT-WALL Scorch; S06; QA-VFX-10, QA-VIS-01
- **How:** The floor is flat, the ceiling is not: crossbeams (underside 13.50, every 4 z), panels (13.57), trough (13.65) and the hidden plate (14.0, C3). A flat 6-stud ripple at K-03 cuts the neighbouring beams, and C3's ceiling hits at y 14.0 put sparks and a Scorch on the hidden plate. Proposal for C3/C4: re-solve ceiling impacts to the first surface an oracle ray hits; `ceilRipple` ≤ 3.6 studs (inside one beam bay) or faded before it crosses a beam.
- **Check:** QA-VFX-10, QA-VIS-01

### L07b-0133 · —
- **Path:** `03 VFX\Development Studies\VFX production\INDEX.md`
- **Gist:** Index of the VFX production notes with routes to the non-mesh production atlas, its expansion and the plugin training.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation index; the non-mesh atlas notes it links are in batch B08b.
- **Check:** —

### L07b-0134 · FX-AURA-HAZE, FX-PIN, FX-PUSH
- **Path:** `03 VFX\Development Studies\VFX production\Lighting responses for Gotham and Metropolis effects.md`
- **Gist:** Tune effects in the real map light; avoid white bloom, give bright-sky effects darker structural edges, and compare peak, midlife and tail.
- **Verdict:** APPLIED
- **Applies to:** FX-AURA-HAZE, FX-PIN, FX-PUSH, FX-CATCH, blade; C4 §3.2, §5.3, §8; QA-VFX-06, QA-VFX-08
- **How:** The note's dark-map failure ("dark smoke disappearing in Gotham") is this cut's main risk: AURA_SHADOW and the Force rings vanish against black. C4 tunes the haze with LightInfluence 1 so only the blade and strobes reveal it, and C8 checks a ≥ 3 code-value change around each Force ring against the effects-off still at peak, +6 frames and tail; a diagnostic still with post off separates particle value from the grade.
- **Check:** QA-VFX-08, QA-VFX-06

### L07b-0135 · S05, S06
- **Path:** `03 VFX\Development Studies\VFX production\Mesh effect thickness and material responsibility.md`
- **Gist:** Mesh effects need real thickness and must be checked from back and grazing views; texture cannot supply a missing silhouette.
- **Verdict:** REFERENCE
- **Applies to:** props `C189_DarthVader_Scorch` (0.54 thick × ≈ 0.05), `WallDent`; hilt; S05, S06, S11; QA-VIS-01
- **How:** No mesh effect is used, but the props take the same check: a Scorch at ≈ 0.05 scale is about 0.03 studs thick and is seen at grazing angles by S05's lateral dolly along the −x wall, and the ceiling dent is seen from below in S06. Review both from those lenses for vanishing edges or open backs (single-sided rendering), and the hilt at S03's 4 studs.
- **Check:** QA-VIS-01

### L07b-0136 · FX-*
- **Path:** `03 VFX\Development Studies\VFX production\Quality tiers that preserve phase and threat meaning.md`
- **Gist:** A low tier tells the same story at the same time: keep origin, direction, active phase and ending, and drop only embellishment.
- **Verdict:** APPLIED
- **Applies to:** C4 §5.5 (`MIN1`, `lowTier = "drop"`); FX-DEFLECT, FX-CATCH, FX-STROKE, FX-AURA-HAZE; QA-ACC-01, QA-ACC-06
- **How:** C4 cites this note: Low keeps `deflectFlare`, `strokeFlare`, `strokeRing`, `igniteFlare`, `forceDark`, `forceEdge`, `floorRipple`, `ceilRipple` and `sparks` at a minimum of 1, every timing, the blade and the strobe rhythm. Proposal for C8: QA-ACC-06 also checks that no frame in 14.05–14.10 or 19.30–19.37 is empty of contact particles at Low.
- **Check:** QA-ACC-06

### L07b-0137 · FX-BOLT, strobes
- **Path:** `03 VFX\Development Studies\VFX production\Reusable effect objects need a complete reset contract.md`
- **Gist:** Pooled effect objects must reset every visual property and reject callbacks from their previous owner via a generation id.
- **Verdict:** APPLIED
- **Applies to:** VaderFX324 bolt pool (6 rigs, C4 §6.2); VaderStage324 strobe pool (3 PointLights, C4 §4.3); FX `bolt`/`impact` light slots; QA-LIF-04, QA-VFX-05
- **How:** This cut reuses objects inside one scene: six two-Beam rigs serve 17+ bolts, and three PointLights hop between lamps on cut frames. Proposal for C7: each rig carries the bolt id it serves; reassignment resets both attachments, widths, transparency and `Enabled`, and a muzzle or impact callback that names a different id does nothing; a pooled lamp light is reset to Brightness 0 and moved only on its cut frame (as C4 says).
- **Check:** QA-LIF-04, QA-VIS-02

### L07b-0138 · blade
- **Path:** `03 VFX\Development Studies\VFX production\Trail attachment frames and ribbon twisting.md`
- **Gist:** A trail's two attachments define the ribbon; a wrist twist can turn it edge-on or through the body, so place them on the intended edge.
- **Verdict:** SUPERSEDED
- **Applies to:** blade; D1–D5; K-05; brief §1.2-4, §11.2
- **How:** Superseded for this cut by SaberTrailPolicy133 (no `Trail`, no swept arc sheets; brief §1.2-4 and §11.2). The blade's motion reads from the light it throws on the walls and haze (C4 §1.1); the note's edge-on and through-the-torso failures are covered instead by the blade-versus-body rows of QA-ANI-12.
- **Check:** QA-CON-05, QA-VFX-01

## 14 Studio Production\Knowledge\Development\World design

### L07b-0139 · S01, S02, S04
- **Path:** `14 Studio Production\Knowledge\Development\World design\Atmospheric depth without erasing navigation cues.md`
- **Gist:** Atmosphere should layer depth by distance roles without hiding fighters or landmarks, and must not mask missing content.
- **Verdict:** APPLIED
- **Applies to:** VaderStage324 `VaderAir324` (density 0.36, G1 knob 0.25–0.45); S01, S02, S04; C4 §5.2; QA-VIS-01
- **How:** In this cut the haze is supposed to hide him, but only until the light reaches him: the far end sinks into red-brown, and defenders must never vanish at 20 studs in S04. Proposal for C4: G1 sets density from a distance ladder (a defender at 10/20/30 studs from S04's lens, Vader at 22 from S02's after 4.30) and records the first distance where each silhouette is lost; density is never raised to hide gaps (L07b-0145).
- **Check:** QA-VIS-01

### L07b-0140 · K-01, K-06, S08
- **Path:** `14 Studio Production\Knowledge\Development\World design\Clearance envelopes for walking turning and dashing.md`
- **Gist:** A route needs an envelope for moving, turning and camera, measured with the real body sizes, not just a stationary fit.
- **Verdict:** APPLIED
- **Applies to:** K-01, K-06; the leap and throw; T3's lift; C1 §2 working volume; C3 §6.5; QA-ANI-13, QA-CAM-04
- **How:** The corridor is a fixed envelope (x ±8, 13.50 under crossbeams, 12.90 under the bulkhead beam), and the chapters measure moving bodies against it: C3 clears the leap apex by 5.3 at s 1.0 and 0.22 at s 2.0, warns at 2.3 and reports 2.65 as un-poseable; C1 keeps every lens ≥ 1.0 from the set. These numbers stand until G1 measures the built hall; QA-ANI-13 and QA-CAM-04 recheck them against the real parts.
- **Check:** QA-ANI-13, QA-CAM-04

### L07b-0141 · global
- **Path:** `14 Studio Production\Knowledge\Development\World design\Dark-map character separation without glowing avatars.md`
- **Gist:** Separate characters from backgrounds through composition and motivated light, never by making avatars glow.
- **Verdict:** CONSTRAINT
- **Applies to:** FX-AURA-RIM; the door spill; strobe pool; VaderDirector324 (no Highlight, no actor key); C4 §3.3, §4.5, §5.4; QA-VFX-04, QA-VIS-01
- **How:** Owner rule 2026-10-10: no Highlight, no emissive shell. Vader separates by backlight (strobes behind him, the rim behind his right shoulder, the blade from below); the defenders and opponent by the cold spill on their backs (S01, S10a, S12). A dark-costumed opponent is the hard case between z 18 and 28, where the spill falls off. Proposal for C8: Session A's caped and armed target is a dark costume, or a fourth run uses one.
- **Check:** QA-VIS-01, QA-VFX-04

### L07b-0142 · —
- **Path:** `14 Studio Production\Knowledge\Development\World design\Energy barrier walls and ceiling as one readable boundary.md`
- **Gist:** The approved map edge is a plain animated ForceField wall and visible ceiling forming one continuous boundary.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — arena boundaries; the hall at O has no playable edge and shows no barrier.
- **Check:** —

### L07b-0143 · —
- **Path:** `14 Studio Production\Knowledge\Development\World design\Grapple anchors as authored route opportunities.md`
- **Gist:** Grapple anchors should be authored route opportunities that match the white aim-assist cue and lead to usable landings.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — grapple traversal; nobody grapples in the cut.
- **Check:** —

### L07b-0144 · S01, S12
- **Path:** `14 Studio Production\Knowledge\Development\World design\Ground material variation without patchwork noise.md`
- **Gist:** Ground should vary at broad, medium and local scales without a mosaic that hides fighters, foot contacts and effect rings.
- **Verdict:** REFERENCE
- **Applies to:** VaderStage324 floor and kick plates (v120 builder); STEP_nn pushes, `floorRipple`; S01, S08, S12; QA-VIS-01
- **How:** Informs the low lenses (S12 at y 1.6, S08 1.0 above the deck, S01 at 3.6): the v120 deck should read as one calm plated surface on which the step pushes, the push sweep and the landing ripple read; the floor debris props (`DV264_Debris`) stay local clusters near the impacts, never spread evenly. Nothing is changed in the builder; a visible seam goes to FOUND.
- **Check:** QA-VIS-01

### L07b-0145 · S01, S06, S12
- **Path:** `14 Studio Production\Knowledge\Development\World design\Horizon construction that survives high viewpoints.md`
- **Gist:** Map edges need a complete horizon from high and cinematic cameras; fog must not be the only cover for missing scenery.
- **Verdict:** APPLIED
- **Applies to:** VaderStage324 shell, door crack, vestibule; `VaderVoid324` sky; C1 §6 backdrop audit; S01, S06, S12; QA-VIS-01
- **How:** Inside a corridor the "horizon" is closure: the dark end at z −36, the vestibule back wall at z 53 seen through the 0.6 crack, and the ceiling behind the dead panels (S06 looks up). The void sky stops a map skybox leaking. Proposal for C8: G1 adds a bright diagnostic pass of every lens (Atmosphere off, Ambient 128 grey, Exposure 0) before the dark look, so a gap, backface or missing greeble is found before the grade hides it.
- **Check:** QA-VIS-01

### L07b-0146 · —
- **Path:** `14 Studio Production\Knowledge\Development\World design\INDEX.md`
- **Gist:** Index of the world design notes, treating arena art as a playable spatial system.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation index; members have their own entries (L07b-0139…0153).
- **Check:** —

### L07b-0147 · global
- **Path:** `14 Studio Production\Knowledge\Development\World design\Reusable world kits with controlled local variation.md`
- **Gist:** Map kits share structure and collision contracts while allowing a few controlled local variations, without automatic package updates.
- **Verdict:** REFERENCE
- **Applies to:** VaderStage324 (`VaderStage120._buildHall` copied, C7 §3.2 H1–H9); crates C1/C2; props; QA-LIF-04
- **How:** Informs how the v120 hall is reused: the builder is copied as a kit (shell, ribs, panels, lamps, bulkhead, door) with its structure untouched and only controlled changes (H offsets, seed 324, five light changes, a fixed door gap); local variation is the two crates, the dents, scorch marks and debris. `VaderStage120` itself is never edited, so v120 stays as it was.
- **Check:** QA-LIF-04, QA-CON-05

### L07b-0148 · —
- **Path:** `14 Studio Production\Knowledge\Development\World design\Route choices with distinct costs and information.md`
- **Gist:** Route choices should differ in readable tactical ways such as distance, exposure and elevation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — arena route design; the cut has one authored path down the corridor.
- **Check:** —

### L07b-0149 · S04, D1–D5, K-02
- **Path:** `14 Studio Production\Knowledge\Development\World design\Sightline corridors and cover that agree with queries.md`
- **Gist:** Visible cover and query cover must agree, judged from fighter height and camera positions.
- **Verdict:** APPLIED
- **Applies to:** crates C1/C2; T1/T2 (`TR_AIM_KNEEL`, T2 muzzle 3.0 over a 2.4 crate); the bolt table (C3 §4); K-02; QA-ANI-12
- **How:** The defenders fire over real cover in a long sightline corridor, so the bolts must agree with it: crates are Parts, so visual and query boxes are the same, and C3 gives each bolt a clearance column. Proposal for C8: the `bolts` probe asserts each bolt segment, muzzle to deflection or impact, misses both crate boxes (inflated 0.05) except B08's rebound end at K-02, and passes through no trooper, Vader or the opponent.
- **Check:** QA-ANI-12, QA-VFX-10

### L07b-0150 · —
- **Path:** `14 Studio Production\Knowledge\Development\World design\Spawn approaches that reveal choices before exposure.md`
- **Gist:** Spawn approaches should orient players with a landmark and a route choice before exposing them to long sightlines.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — spawn layout; unrelated to the cutscene.
- **Check:** —

### L07b-0151 · K-02, K-03, K-04
- **Path:** `14 Studio Production\Knowledge\Development\World design\Terrain-to-mesh joins in dusty Kahndaq streets.md`
- **Gist:** Join sand to foundations as an overlapping band with matching material; check seams, flicker and catches at low camera height.
- **Verdict:** APPLIED
- **Applies to:** props Scorch, WallDent (PIN_DENT, T4_DENT, T5_DENT); crates; debris; C4 §6.4–6.6; C7 §3.5; S05, S06, S07, S12; QA-VIS-01
- **How:** There is no terrain, but the same join problem sits where props meet hall surfaces: a Scorch or dent placed exactly on a wall, crate top or crossbeam face z-fights, and crates set at floor y 0 flicker with the deck. Proposal for C4/C7: every surface prop is placed 0.02 proud along its normal, and crates sit 0.01 above the deck; the low lenses that look at those joins (S05 along the wall, S06 up at the dent, S12 at y 1.6) review them.
- **Check:** QA-VIS-01

### L07b-0152 · —
- **Path:** `14 Studio Production\Knowledge\Development\World design\Vertical routes need readable landing and exit space.md`
- **Gist:** Vertical routes need readable approach, landing and exit space, with landing surfaces distinct from decorative roofs.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — traversal design; the landings in the cut (K-06, T3's drop) are authored contacts owned by C3.
- **Check:** —

### L07b-0153 · global
- **Path:** `14 Studio Production\Knowledge\Development\World design\World acceptance routes before a detailed art sign-off.md`
- **Gist:** Accept maps with repeatable routes and separate evidence for navigation, camera, visibility, materials and content presence, reviewed in Studio.
- **Verdict:** APPLIED
- **Applies to:** brief §9.9 step 1 (camera-only mannequin pass); G1; C1 §2–§3; QA-CAM-04, QA-CAM-06, QA-VIS-01
- **How:** The thirteen shot cameras are the acceptance route: build step 1 flies S01–S12 with mannequins through the built hall (clearance ≥ 0.6, backdrop, screen direction on the −x half) before any animation, and the same route is re-flown after any set, crate or prop change; the owner's "reviewed in Studio before done" rule holds, with offline transcriptions (C1's 180 boxes) as planning only.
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
- **How:** Reason: NA-RECORD — navigation; the concepts on its cutscene reading path are in batch B07a.
- **Check:** —

## 13 Tools and Plugins\Plugin Training

### L07b-0157 · —
- **Path:** `13 Tools and Plugins\Plugin Training\Blender exchange and source limits.md`
- **Gist:** Source review of the Eclipse–Blender companion (axis, unit, FPS and quaternion handling) and a proposed round-trip witness; nothing installed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — no Blender interchange is expected for 324 (brief §1.2-10); if one is used, this round-trip witness runs first.
- **Check:** —

### L07b-0158 · global, K-01, K-05
- **Path:** `13 Tools and Plugins\Plugin Training\Eclipse and Forge synchronization.md`
- **Gist:** Use one cue sheet with frame, FPS, seconds and cue ids; give root, pose and camera one owner each; no assumed Eclipse-to-Forge link.
- **Verdict:** APPLIED
- **Applies to:** brief §8.3; C7 §6.4 (real ↔ τ table); VaderData324; VaderFX324; C1 shake; QA-FPS-02, QA-VFX-10
- **How:** The brief's event table is the one cue sheet, kept in zero-based 60 fps frames with both clocks (ignition 4.30 = frame 258; catch 14.05 = 843, τ 13.35; strokeStart 1151; contact 19.30 = 1158, τ 18.55). Forge supplies only typed preset values, never runtime calls or a second shake (C1 owns shake on real t); origins are explicit (FX-CATCH on `palm_L`, FX-STROKE at the captured K-05 point).
- **Check:** QA-FPS-02, QA-VFX-10

### L07b-0159 · FX-*
- **Path:** `13 Tools and Plugins\Plugin Training\Forge installed-runtime compatibility.md`
- **Gist:** The place's EmitModule offers init, deinit and emit with a Finished promise but no Clear; never assume upstream API or call deinit per cutscene.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderFX324 (C4 §1.6); C7 §4; QA-LIF-02, QA-LIF-03, QA-VFX-05
- **How:** `VaderFX324` (copied from `SpiderFX323U`) builds and destroys its own emitters, Beams and carriers and never requires `EmitModule`, so its cleanup does not rely on a Clear the live runtime lacks, and "Finished" is never read as "residue gone". Routing any preset through `EmitModule` would be a C7 change with its own cancel test; `deinit` is never called.
- **Check:** QA-LIF-03, QA-VFX-05

### L07b-0160 · FX-*
- **Path:** `13 Tools and Plugins\Plugin Training\Forge non-mesh authoring playbook.md`
- **Gist:** Author each non-mesh effect from cause, origin, direction, required read and ending; build the contact core without shake or bloom, then add layers.
- **Verdict:** APPLIED
- **Applies to:** FX-IGNITE, FX-DEFLECT, FX-PIN, FX-PUSH, FX-CATCH, FX-STROKE; C4 §1.5, §6; QA-VIS-02, QA-VFX-10
- **How:** Each C4 row answers the five questions (FX-STROKE: caused by K-05, origin the captured blade-chest point, force along d₅, read "this is the blow", gone within 1.6 τ-s). The contact core is checked with shake off and bloom off first; transcribed Forge values keep `EmitDelay`, `EmitCount`, `EmitDuration` and `Lifetime` as separate fields, with fixed durations on contact rows.
- **Check:** QA-VIS-02, QA-VFX-10

### L07b-0161 · —
- **Path:** `13 Tools and Plugins\Plugin Training\INDEX.md`
- **Gist:** Index of the Eclipse and VFX Forge curriculum, with the finding that the inspected EmitModule has no Clear.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation; its compatibility finding is applied in L07b-0159.
- **Check:** —

### L07b-0162 · global
- **Path:** `13 Tools and Plugins\Plugin Training\Plugin identity and version evidence.md`
- **Gist:** Records Eclipse and Forge asset ids, versions and hashes, and requires recording the actual editor build used without updating or downgrading tools.
- **Verdict:** CONSTRAINT
- **Applies to:** C2, C4 receipts; `06 Build log`; brief §1.2-10
- **How:** When Eclipse (pose review) or Forge (preset preview) is used in Phase C, the build log records the editor build seen in Studio at that moment; nothing is installed, updated or downgraded, and no Eclipse-to-Forge integration is claimed.
- **Check:** —

### L07b-0163 · K-05, global
- **Path:** `13 Tools and Plugins\Plugin Training\Practice ladder and production prompt.md`
- **Gist:** Twelve unrun Eclipse/Forge exercises with pass evidence (punch, kick, prop transfer, layered impact, finish/cancel/replay) and a reusable production prompt.
- **Verdict:** REFERENCE
- **Applies to:** K-05; the hilt (C7 §5.4, two-hand grip D25); blade and bolt Beams; QA-ANI-09, QA-LIF-03, QA-VIS-02
- **How:** Four exercises map onto parts of the cut: E3 (contact with effects off) for the K-05 stroke, E5 (prop transfer without a jump) for the hilt in the right hand and the left hand joining it for the wind-up, F2 (beam direction and cessation) for the blade and bolts, F4 (finish, cancel, replay) for QA-LIF-03. The prompt's "preserve Loco190" line is superseded by the movement pack 322 rule (brief §11.2).
- **Check:** QA-ANI-09, QA-LIF-03

### L07b-0164 · —
- **Path:** `13 Tools and Plugins\Plugin Training\Reference study and source ledger.md`
- **Gist:** Ledger of the official Eclipse tutorial (18 sampled frames, timestamps for keys, layers, cameras, events, export) and Forge documentation gaps.
- **Verdict:** REFERENCE
- **Applies to:** C2 (Eclipse pose review); C7 §6.12 data build
- **How:** If Eclipse is used to review Vader's poses, the tutorial's save-versus-export controls (2:53–3:01) and layer panel (4:16–5:29) are the sections to check first; its event window is not evidence of Forge integration. Not viewed for this ledger.
- **Check:** —

### L07b-0165 · —
- **Path:** `14 Studio Production\Knowledge\Roster navigation.md`
- **Gist:** Table pairing each of 141 roster heroes with their project note and research dossier.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation; the Vader and Star Wars records it links are in batch B08a.
- **Check:** —

## 14 Studio Production\Studio Playbook

### L07b-0166 · global
- **Path:** `14 Studio Production\Studio Playbook\Competency scenarios.md`
- **Gist:** Unrun competency scenarios per discipline with required evidence and a list of blocking failures that good prose cannot average away.
- **Verdict:** APPLIED
- **Applies to:** C8 §1, §8, §9, §11; QA-VFX-01, QA-LIF-03, QA-VIS-04
- **How:** Four scenarios name this cut's risks: "mesh shockwave and retained trail" (v264/189 mesh effects stay unused, no Trails), "camera locked after respawn" (Session C3–C4), "audio loop survives respawn" (no slowed breath left after a reset) and "offline checks pass but normal speed never inspected" (QA-VIS-04 mandatory). Its blocking list (prohibited carrier, fabricated observation, known visual defect) feeds the release classes in L07b-0081.
- **Check:** QA-VIS-04, QA-LIF-03

## 14 Studio Production\Studio Playbook\Efficient Production

### L07b-0167 · global
- **Path:** `14 Studio Production\Studio Playbook\Efficient Production\01 Focused retrieval and evidence freshness.md`
- **Gist:** Build a decision packet from the narrowest relevant evidence, record what would make each item stale, and never reuse an approval after its artifact changed.
- **Verdict:** APPLIED
- **Applies to:** C8 §8.2, §10; `06 Build log`; Phase C step 0; QA-VIS-01…04
- **How:** Each QA-VIS sign-off records the FNV of `VaderData324` children, `VaderFX324`, the stage and the director; any later change voids it. Freshness bites twice here: the 2026-10-22 save predates the kit upgrade and `Cutscenes324` (Phase C re-reads them live), and v120/v264's blade meshes are the stale permission this cut must not carry forward.
- **Check:** QA-VIS-04

### L07b-0168 · global
- **Path:** `14 Studio Production\Studio Playbook\Efficient Production\02 Delegation and specialist boundaries.md`
- **Gist:** Delegate only distinct problems with one lead, give each helper a bounded packet and owned paths, and never let two workers edit one file.
- **Verdict:** APPLIED
- **Applies to:** brief §1.3; 01 Chapter plan §0; 02 Ledger plan §3.10; Phase C
- **How:** Phase B already follows it (one file per writer). For Phase C: at most two Studio agents, never in Play, each owning disjoint instances (for example FX and props versus composer and data), each packet restating the hard rules (no uploads, non-mesh VFX, no saber trails, no gore, protected modules, exact-string edits because Battle Beast 324 edits the same scripts), and the lead alone integrating and re-checking fingerprints.
- **Check:** QA-CON-04, QA-CON-05

### L07b-0169 · global
- **Path:** `14 Studio Production\Studio Playbook\Efficient Production\03 Quality gates and usage benchmarks.md`
- **Gist:** Fix pass conditions and blocking failures before running; reuse a pass only while its artifact, environment and contract are unchanged.
- **Verdict:** APPLIED
- **Applies to:** C8 §3, §4, §10; QA-* reuse
- **How:** C8's thresholds and the headline block are fixed before Phase C. Proposal for C8: a small invalidation map so reruns stay targeted: `VaderFX324`/`fx`/`lightProgram` changes rerun QA-VFX, QA-PERF, QA-CAM-11 and QA-VIS; `vader`/`target`/`extras`/`poses`/`blade`/`bolts` rerun QA-ANI and QA-VIS; `camera` reruns QA-CAM; any composer or rate-map change reruns everything.
- **Check:** QA-VIS-04

### L07b-0170 · K-01, K-05, global
- **Path:** `14 Studio Production\Studio Playbook\Efficient Production\04 Corrective learning without prompt bloat.md`
- **Gist:** Record each failure as observation, candidate cause, discriminating check and verified fix; keep lessons scoped and never flatten intentional accents.
- **Verdict:** APPLIED
- **Applies to:** `06 Build log`; K-01, K-05 holds; panel and strobe stutters (C4 §4.2–4.4); QA-ANI-19
- **How:** Owner feedback after Play is logged in the four fields. A "twitchy" complaint is located before any smoothing, because this cut has deliberate snaps that must survive: the 3- and 4-frame holds, K-01's declared 2-frame stop, the 0.30 s panel-death stutters and the strobes' 2-frame dropouts near him. Reusable lessons (τ-clock, the blade light) go into the existing notes after the build, not into startup prompts.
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
- **Applies to:** VaderDirector324; C7 §1.3, §5.9; QA-NET-02, QA-LIF-06
- **How:** C7 names each: the server owns the consequence and its clock (`GetServerTimeNow()`, hit at 19.30), the client's t is `GameClock150.Now() − startedAt`, bodies run on τ, and the doubles are presentation clones with no simulation owner. Waits are bounded (`AS310.has` ≤ 3 s, readiness ≤ 1.00 s, then stand-ins); Phase C records the place's `AuthorityMode` before trusting `time()` anywhere.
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
- **Applies to:** VaderDirector324, VaderFX324, VaderStage324 profile labels; C7 §5.5, §10; QA-PERF-01, QA-ANI-05
- **How:** 16.67 ms is the whole 60 Hz frame, of which the cut may use ≤ 0.6 ms on average. C7 labels only `VaderDirector324`. Proposal for C7: add `debug.profilebegin` labels `VaderFX324` and `VaderStage324` inside the director's update so a bad frame names the culprit. Foot slides are measured on the sole witness in H (QA-ANI-05), never inferred from joint values.
- **Check:** QA-PERF-01, QA-ANI-05

### L07b-0175 · —
- **Path:** `09 Physics and Networking\Studio Playbook\Engineering and Physics\INDEX.md`
- **Gist:** Router for the engineering guides, restating that forced relocation, drag, anchoring and stun are G-only and authority, simulation and presentation are separate.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation; its rules are applied in L07b-0172 and L07b-0177.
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

### L07b-0177 · B4, B5, global
- **Path:** `07 Game Design and Combat\Studio Playbook\Player Experience\02 Preserve character identity with explicit ability tradeoffs.md`
- **Gist:** Keep source observation, chosen character version, owner requirement and game proposal in separate columns; a cinematic may depict force without runtime displacement.
- **Verdict:** APPLIED
- **Applies to:** B4, B5, B6; K-01, K-03, K-04; C6 receipts; brief §1.1, §3.3, §7.4
- **How:** C6's receipts keep the four columns apart: *Rogue One* (observation, memory/description only), the game's Darth Vader with his costume cape (chosen version), no gore, no trails, non-mesh effects (owner requirements), the mid-air catch as "the clash" (game proposal). The pin, push, catch and throw happen to doubles only; the real target is never moved, and the cut changes no control rule.
- **Check:** QA-VFX-07, QA-NET-01

### L07b-0178 · —
- **Path:** `07 Game Design and Combat\Studio Playbook\Player Experience\03 Make the first session understandable on every input.md`
- **Gist:** First-session understanding is an action plus an explanation, checked across input changes, text size, reduced motion and sound-off conditions.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — its transferable part (ReducedMotion must be honoured explicitly, sound-off readability) is L07b-0036 and L07b-0121.
- **Check:** —

### L07b-0179 · global
- **Path:** `07 Game Design and Combat\Studio Playbook\Player Experience\04 Measure enjoyment without confusing it with retention.md`
- **Gist:** Start from a decision, define measures carefully, avoid causal claims from before/after graphs, and ask neutral questions telemetry cannot answer.
- **Verdict:** REFERENCE
- **Applies to:** C8 §9 (after Session A); QA-VIS-04
- **How:** Informs how the owner's reaction is collected: neutral prompts after Session A ("when did you first know he was there?", "what happened at the door?", "was any moment hard to follow?") rather than "was the aura chilling?", recorded verbatim in the build log; no telemetry is added for the cut.
- **Check:** QA-VIS-04

### L07b-0180 · global
- **Path:** `07 Game Design and Combat\Studio Playbook\Player Experience\05 Run a content cadence the team and players can trust.md`
- **Gist:** Ship small complete improvements a team can maintain; reusing a framework cuts work but not validation of new cancellation, target-loss and loading cases.
- **Verdict:** APPLIED
- **Applies to:** brief §3.4, §9.9; C8; QA-LIF-03, QA-LIF-06, QA-ANI-10
- **How:** 324 is one complete 25.00 s scene on the 323 engine with Battle Beast's generalisations, and the reuse does not waive its own new cases: seven actors, the τ rate map, the kill-switch delegate (C7 F1), the cape kept against the 310 filter (F2), missing assets and every target scale. Nothing is announced as done until the acceptance packet exists.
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
- **Applies to:** brief §1.2; C4 §1.1; C8 §8; QA-VFX-01, QA-VIS-01, QA-VIS-04, QA-LIF-02
- **How:** Three lines bind the cut: a glow cannot be reclassified as a prop (so v264's Blade, ForcePushWave, SparkBurst and the 189 Saber/Bolt/ForceRing meshes stay unused while the hilt, crates, dents and scorch are legitimate props); motion is approved only at normal speed, effects off first; a cutscene is accepted only with interruption and return checked. Its "Trails" carrier is overridden by SaberTrailPolicy133 here and its "preserve Loco190" by the movement pack 322 rule.
- **Check:** QA-VFX-01, QA-VIS-04

### L07b-0183 · —
- **Path:** `14 Studio Production\Studio Playbook\Task router.md`
- **Gist:** Table of twenty-one specialist leads with required outputs, useful combinations and the packet and API lookup tools.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — agent routing; Phase B's chapter split already assigns one lead per discipline.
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
- **Applies to:** `06 Build log`; G1; C4 open questions 1, 7, 8; C5 §2.6
- **How:** The G1 trials with a real alternative are logged in this shape: whether TimeScale slows emission (compensation on or off), the strobe Neon at peak against bloom threshold 1.30, ExposureCompensation in −0.4…0 and Atmosphere density in 0.25–0.45, bank 1's edge versus V0 staying black, and C5's breath approximation versus its pressure-pulse fallback; each keeps baseline, variant, observation and decision.
- **Check:** —

### L07b-0186 · —
- **Path:** `14 Studio Production\Templates\Reference study.md`
- **Gist:** Template for a reference study: question, source and exact review scope, observations, proposed application, next test and connections.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — template; the chapters' reference receipts (chapter plan §0.5) already carry its fields.
- **Check:** —

## Verdict counts

Count checks against `batch_07b.txt` were made at entries 50, 100, 150 and 186 with a script that compares ids and paths line by line; the final check confirms 186 ids in order (L07b-0001…0186), every path equal to its batch line (186 lines).

| Verdict | Count |
|---|---|
| APPLIED | 75 |
| CONSTRAINT | 19 |
| REFERENCE | 14 |
| SUPERSEDED | 1 |
| NOT-APPLICABLE | 77 |
| **Total** | **186** |

NOT-APPLICABLE by reason: NA-GAMEPLAY 31 · NA-RECORD 24 · NA-UI 18 · NA-DUPLICATE 3 (L07b-0095 → 0062, L07b-0100 → 0079, L07b-0178 → 0036/0121) · NA-BLENDER 1 · NA-API, NA-OTHER-HERO, NA-MESH-VFX 0.

SUPERSEDED: L07b-0138 (trail attachment frames), by SaberTrailPolicy133 and brief §1.2-4 / §11.2. Superseded lines inside otherwise valid notes: "preserve Loco190" in L07b-0163 and L07b-0182 (movement pack 322 rule, owner 2026-10-21); the "Trails" carrier in L07b-0182 for the blade (SaberTrailPolicy133); the v120/v264 blade-mesh permission named in L07b-0167.

Compared with the Battle Beast 324 ledger for the same paths: performance, QA, release and playbook verdicts mostly carry over with Vader values; the corridor turns several world-design and VFX-production notes into concrete checks (L07b-0132 ceiling surfaces, L07b-0149 cover and bolts, L07b-0151 prop joins, L07b-0141 dark separation); L07b-0137 moves from NA-DUPLICATE to APPLIED because this cut pools bolt rigs and strobe lights; L07b-0138 moves from REFERENCE to SUPERSEDED.

## Open questions for the lead

None of these changes a locked item; each carries this ledger's default.

1. **Costume Trails on the doubles versus QA-VFX-01 (L07b-0128).** C8's QA-VFX-01 fails on any `Trail` "anywhere in the roots"; a speedster or caped opponent's clone may carry costume Trails, which would also bridge the 127,000-stud move to O. *Default:* after placing each double, costume Trails get `Enabled = false` and `Clear()`, costume emitters get `Clear()` (kept for identity); QA-VFX-01 counts enabled Trails, and the cut still creates none.
2. **Ceiling impact surfaces (L07b-0132).** C3's bolts B10 and B14 end at y 14.0, the hidden ceiling plate above the trough (13.65), panels (13.57) and crossbeams (13.50); FX-PIN's flat 6-stud `ceilRipple` crosses neighbouring beams. *Default:* ceiling impacts re-solved to the first surface an oracle ray hits; `ceilRipple` ≤ 3.6 studs or faded before a beam; Scorch placed 0.02 proud.
3. **Breath dolly under ReducedMotion (L07b-0036).** C1 removes it with the drift; C8 QA-CAM-08/QA-ACC-03 keep it as path. *Default:* C1's rule (a periodic oscillation is what ReducedMotion targets); C8 updates both rows. Push-ins and FOV narrowing stay in both.
4. **Frame pacing at the key frames (L07b-0018).** *Default:* in Edit, any frame over 1.5 ms within ±3 frames of 4.30, 7.90, 8.05, 10.55, 11.80, 13.90, 14.05 or 19.30 is flagged for a Play re-measure rather than excused; confirmed in Play, it blocks enabling the switch.
5. **Essential textures in the preload (L07b-0125).** A cold client could show no blade at the 4.30 ignition. *Default:* `VFX_trail_soft`, `orb`, `ring_soft`, `ring_sharp`, `VFX_spark_streak` and `VFX_smoke_puff` are preloaded as instances with the 21 meshes.
6. **Pool reset contracts (L07b-0137, L07b-0028).** *Default:* each bolt rig carries the id of the bolt it serves and resets on reassignment; callbacks naming another id do nothing; pooled strobe lights move only on cut frames at Brightness 0; the hall park cache, if ever enabled, drops all scorch, dent and debris props.
7. **Profile consistency check (L07b-0058).** *Default:* the director plays 324 only when `Duration == 25.0` and `DamageAt == 19.3`, else `Fallback264` with reason `profile_mismatch`.
8. **Hall part flags (L07b-0027, L07b-0030).** *Default:* hall parts, crates and props `CanCollide = false`, `CanTouch = false`, `CanQuery = true` (harness rays); greebles and dressing at ≤ 4 studs² silhouette `CastShadow = false`; no fidelity writes (QA-CON-05).
9. **Dark-costumed opponent (L07b-0141).** Separation relies on the spill and strobes, and the spill falls off between z 18 and 28. *Default:* Session A's caped and armed target is a dark costume, or a fourth run uses one.
10. **Kill switch reach (L07b-0062).** The switch reaches only servers started after it is set. *Default:* the owner report says so plainly, and QA-LIF-07 adds a flip while a scene plays (that scene completes or restores cleanly).
