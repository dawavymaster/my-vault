---
title: "Task router"
tags: [studio, production]
date: 2026-10-17
status: production-guidance
implementation: false
---

# Task router

Related: [Studio playbook](INDEX.md) · [Specialist roster](../Agents/INDEX.md)

Choose the problem before choosing tools. The lead owns the result; add a supporting specialist only for a real dependency. Every route starts with current index/rules/preferences and the operating charter. Detailed per-role paths are machine-readable in [routing.json](Records/routing.json).

| Lead | Use for | Required output |
| --- | --- | --- |
| [smash-animation](../Agents/Animation%20and%20Rigging%20Specialist.md) | Pose, support, timing, rig/export/runtime continuity | Support ledger, reference excerpts, normal-speed candidate, known failing intervals |
| [smash-vfx](../Agents/VFX%20Production%20Specialist.md) | Power readability, non-mesh spatial construction and lifecycle | Layer/phase/carrier sheet, target view, effect-off comparison, cancellation and reuse |
| [smash-cinematography](../Agents/Cinematography%20Specialist.md) | Shot purpose, paired staging and camera handback | Beat/shot sheet, screen direction, contact evidence, interruption and return |
| [smash-modeling](../Agents/Modeling%20and%20Materials%20Specialist.md) | Silhouette, material response, topology and export | Scale/UV/material report, target-distance views, actual import comparison |
| [smash-world](../Agents/World%20and%20Map%20Design%20Specialist.md) | Arena routes, cover, verticality and landmarks | Route/visibility/clearance study, traversal playtest, load evidence |
| [smash-luau](../Agents/Luau%20Architecture%20Specialist.md) | State ownership, typed contracts, cancellation and maintainability | State diagram, exact diff, boundary tests, cleanup and regression scope |
| [smash-networking](../Agents/Multiplayer%20Networking%20Specialist.md) | Authority, prediction, reconciliation and bandwidth | Authority-mode inspection, message/state contract, paired-client and latency evidence |
| [smash-data](../Agents/Data%20and%20Services%20Specialist.md) | Persistence, receipts, concurrency, migration and recovery | Idempotency contract, failure matrix, rollback/reconciliation evidence |
| [smash-security](../Agents/Security%20and%20Abuse%20Specialist.md) | Trust, validation, abuse limits and safe telemetry | Threat boundary, hostile-input checks, rejection/recovery behavior |
| [smash-ai](../Agents/NPC%20AI%20Specialist.md) | Observable information, decisions, native rules and navigation | Policy/action contract, fairness scenarios, navigation recovery and cost |
| [smash-design](../Agents/Game%20Design%20Specialist.md) | Player decisions, mastery, social play and core-loop scope | Experience hypothesis, smallest playable slice, observed player evidence |
| [smash-combat](../Agents/Combat%20Design%20Specialist.md) | Character movesets, readable threats and counterplay | Phase/contact/geometry sheet, defender choices, current constraints, abuse cases |
| [smash-ui](../Agents/UI%20and%20Accessibility%20Specialist.md) | State clarity, input, feedback and accessible presentation | Theme-preserving interaction states, device/input checks, readability evidence |
| [smash-economy](../Agents/Economy%20and%20Progression%20Specialist.md) | Earn/spend/ownership promises and sustainable rewards | Sources/sinks ledger, receipt invariants, fairness and exploit checks |
| [smash-onboarding](../Agents/Player%20Onboarding%20Specialist.md) | First-session learning and early competence | Learning task, unprompted demonstration, observed confusion and exit reasons |
| [smash-audio](../Agents/Audio%20Design%20Specialist.md) | Audible combat meaning, mix and character identity | Cue ownership/priority map, overlap/attenuation review, audio receipt |
| [smash-performance](../Agents/Performance%20Engineering%20Specialist.md) | Measured client/server/loading/memory bottlenecks | Representative scene/device profile, before/after traces, visual guardrails |
| [smash-qa](../Agents/Quality%20Assurance%20Specialist.md) | Reproduction, regressions and evidence gaps | Acceptance matrix, exact build/environment, actual pass/fail/not-run artifacts |
| [smash-release](../Agents/Production%20and%20Release%20Specialist.md) | Scope, integration, deployment readiness and recovery | Dependency plan, release evidence, rollback decision, unresolved blockers |
| [smash-analytics](../Agents/Analytics%20and%20Live%20Operations%20Specialist.md) | Measurement, experiments, cohorts and service health | Event semantics, data QA, hypothesis/guardrails, defensible decision |
| [smash-physics](../Agents/Physics%20and%20Movement%20Specialist.md) | Assembly, gravity, impulses, contacts and motion ownership | Units/space ledger, assembly/constraint graph, authority timeline, reproducible motion evidence |

## Useful combinations

- A twitching kick: animation leads; physics helps only if simulation/ownership causes the defect; combat verifies defender meaning. View actual motion before assuming smoothing is the fix.
- A new hero ability: combat leads with the relevant character dossier; networking reviews authority, animation/VFX/audio contribute the needed artifacts. No default 21-person review.
- An unreliable reward: data leads; security and economy inspect validation/idempotency and promise semantics. Art research is irrelevant to this failure.
- A polished game people abandon: design leads; onboarding and analytics test comprehension and cohort evidence; QA checks whether technical failures explain exits.
- A heavy city/arena: performance leads from a trace, world/modeling/VFX address measured costs. A lower triangle count is not automatically the relevant solution.
- A release candidate: release leads with QA and only changed systems. Rollback/recovery and unresolved blockers remain visible.

## Packet tool

Use this absolute PowerShell invocation from any directory; the script resolves the vault from its own path:

```powershell
& 'C:/Users/hayks/AppData/Local/Programs/Python/Python312/python.exe' 'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/14 Studio Production/Studio Playbook/Tools/build_task_packet.py' --role combat
```

`--role physics --role networking` produces a joint plan without launching agents. `--receipt path.json` compares source hashes against a prior receipt. `--write-receipt path.json` writes a new receipt to an explicitly selected path outside the vault. An unchanged file can be reused only if its relevant content is genuinely still available in the current context. A receipt is a retrieval aid, not proof of reading.

The tool prints paths, purpose, byte sizes and freshness, not every file's contents. Open the selected sections and actual media separately. Unknown roles and missing required files cause a failure rather than silently dropping a constraint. Do not treat a route as permission to modify a live game.

<!-- studio-symbol-retrieval -->
## Precise API lookup

After choosing a production approach, use [Roblox symbols](../../08%20Scripting%20and%20APIs/Capability%20Library/Roblox%20Symbols/INDEX.md), [Blender members](../../05%20Models%20and%20Materials/Capability%20Library/Blender%20Members/INDEX.md) or [Blender operators](../../05%20Models%20and%20Materials/Capability%20Library/Blender%20Operators/INDEX.md). Retrieve the relevant symbol, owner and required context; do not load the entire reference layer into a worker. Source metadata is not permission, tested behavior or a substitute for visual inspection.

The [local symbol lookup](Tools/lookup_api.py) searches all 16,440 eligible cards and returns a small set of exact paths, versions and evidence labels. It checks source-manifest and returned-card hashes. It does not read the full archive into model context or execute API examples. For example:

```powershell
& 'C:/Users/hayks/AppData/Local/Programs/Python/Python312/python.exe' 'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/14 Studio Production/Studio Playbook/Tools/lookup_api.py' --query 'BasePart:ApplyImpulse' --engine roblox
```

Use `--query 'bpy.types.FCurve.evaluate' --engine blender` for a member or `--query 'bpy.ops.object.delete' --engine blender` for an operator reference; looking up that name does not run it. Exact case is preferred. Case-insensitive collisions remain visible, and a missing eligible card does not prove the API does not exist. After an intentional source-manifest update, review it and run the same utility with `--build` to refresh its derived index. The lookup is a navigation aid; open the returned card and relevant current project evidence before implementation.
<!-- /studio-symbol-retrieval -->

<!-- directed-production-20261019 -->
## Directed visual production

Animation, cinematography, VFX and modeling now route to the [directed production collection](../../90%20Research%20Archive/Campaigns/Directed%20Production%20Expansion%202026-10-19/INDEX.md). Read only the relevant track and exact media excerpts. The shared directive adds scene objectives, shot timing, contacts, prop/effect ownership and evidence gates; it does not launch agents or change game permissions.
<!-- /directed-production-20261019 -->


<!-- studio-practice-20261024 -->
For reference-driven Blender modeling, foot-slide/twitch diagnosis or directed cutscene work, use [Studio Practice Expansion](../../90%20Research%20Archive/Campaigns/Studio%20Practice%20Expansion%202026-10-24/INDEX.md). Its five tracks also extend engineering, gameplay, UI/accessibility, production and art/VFX/audio. Use the matching route, not every track for every task.
<!-- /studio-practice-20261024 -->


<!-- studio-second-pass-20261024 -->
For a concrete failure, retrieve the matching [second-pass exercise](../../90%20Research%20Archive/Campaigns/Studio%20Practice%20Expansion%202026-10-24/Second%20Pass/INDEX.md). Animation work can use the new contact proposal and rigid-six transfer lab; engineering, art/world and player/production tracks remain equally available. Load focused evidence, not the whole archive.
<!-- /studio-second-pass-20261024 -->


<!-- professional-knowledge-library-20261024 -->
## Broad genres and optimization training

Use the [Professional Knowledge Library](../../90%20Research%20Archive/Campaigns/Professional%20Knowledge%20Library%202026-10-24/INDEX.md) for new engineering/graphics/tooling references and production/genre studies. Its [tool guide](../../90%20Research%20Archive/Campaigns/Professional%20Knowledge%20Library%202026-10-24/Tool%20guide.md) provides focused full-text retrieval and measurement comparison. Use current native Roblox references for Roblox implementation; imported Godot, web and renderer APIs require explicit platform translation. For performance work, start with a matched baseline and quality guardrails, not universal part limits or blanket visual reductions.
<!-- /professional-knowledge-library-20261024 -->

<!-- tool-integration-research-20261024 -->
## Choosing or connecting tools

Use [the integration plan](../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md) and its current audit when adding plugins, MCP servers, authoring tools or testing services. Reuse working tools first. Verify client/version/source identity, then the smallest useful acceptance exercise. Native Roblox tests, web tests, source renders and destination playback are distinct evidence.
<!-- /tool-integration-research-20261024 -->

<!-- studio-mastery-session012 -->
## R6 motion and effect review packet

[R6 twelve-principle checks](../../01%20Cutscenes/Studio%20Mastery/Visual%20Evidence%20and%20Character%20Studies/55%20Twelve%20animation%20principles%20as%20R6%20acceptance%20checks.md) · [Effect ownership](../../01%20Cutscenes/Studio%20Mastery/Visual%20Evidence%20and%20Character%20Studies/50%20Moving%20nonmesh%20VFX%20needs%20a%20spatial%20contract.md) · [Measured optimization](../../01%20Cutscenes/Studio%20Mastery/Visual%20Evidence%20and%20Character%20Studies/56%20Optimize%20VFX%20with%20matched%20evidence%20and%20readability%20guardrails.md) · [Claude task packet](../../01%20Cutscenes/Studio%20Mastery/Visual%20Evidence%20and%20Character%20Studies/57%20Claude%20packet%20for%20R6%20motion%20effects%20and%20optimization.md)

Retrieve the smallest relevant packet and inspect its evidence. The owner requested stronger RAG on2026-10-26; retrieval implementation/evaluation is now active work, not a claim of model training.

<!-- smashbrain-rag-20261026 -->
## Retrieve the actual passages

Use [SmashBrain RAG](SmashBrain%20RAG.md) to turn the selected route into a compact evidence packet. Include the concrete defect, character/system and acceptance question. The existing role planner still identifies required reading; passage retrieval adds actual excerpts and provenance.

<!-- creative-priority-20261026 -->
2026-10-26: Owner prioritized creative categories. Added four top-level category hubs, preserving existing source paths and references: [Cutscenes](../../01%20Cutscenes/INDEX.md) · [R6 Animation](../../02%20R6%20Animation/INDEX.md) · [VFX](../../03%20VFX/INDEX.md) · [Characters](../../04%20Characters%20and%20Pop%20Culture/INDEX.md). New15GB qualified Roblox cutscene-media target and licensed asset/character research scope recorded; not yet complete.
