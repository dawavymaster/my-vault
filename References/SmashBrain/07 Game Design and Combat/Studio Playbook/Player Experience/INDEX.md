---
title: "Studio Playbook — Player Experience and Sustainability"
date: 2026-10-17
verified_utc: 2026-10-18
tags: [studio-playbook, player-experience, game-design, production]
status: researched-decision-guides
implementation: false
---

# Player Experience and Sustainability

Related: [Studio playbook](../../../14%20Studio%20Production/Studio%20Playbook/INDEX.md)

Use these guides to make a bounded player-facing decision, identify the evidence that would change it and preserve the result for the next task. They add cross-discipline decision protocols to the existing specialist libraries. They are not a new live design, a completed playtest or a claim that documentation permanently trains Claude.

| Current question | Retrieve | Required result |
| --- | --- | --- |
| Why does an ordinary exchange feel weak, confusing or unfair? | [Ordinary fight](01%20Prove%20the%20ordinary%20fight%20is%20worth%20repeating.md) | Attacker/defender hypothesis, unchanged comparison and counterexample |
| Does this move fit the chosen character while preserving counterplay? | [Character tradeoffs](02%20Preserve%20character%20identity%20with%20explicit%20ability%20tradeoffs.md) | Version record, ability card, declared strength and limitation |
| Can a new player enter and understand the real game on their input? | [First session](03%20Make%20the%20first%20session%20understandable%20on%20every%20input.md) | Unassisted observation, input transition and accessibility checks |
| What does the data actually support? | [Enjoyment and evidence](04%20Measure%20enjoyment%20without%20confusing%20it%20with%20retention.md) | Definitions, denominators, confounds and a falsifiable decision |
| Can the team support this update after release? | [Sustainable cadence](05%20Run%20a%20content%20cadence%20the%20team%20and%20players%20can%20trust.md) | Capacity, service-health, compatibility and recovery packet |

## Read this boundary before applying a guide

Current [owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) and the actual implementation take precedence over historical move descriptions. Preserve approved locomotion and Theme089/Inked Steel. Use rigid R6 with the [owner crouch/kick standard](../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md). All VFX are spatial non-mesh except Green Lantern constructs; physical props, weapons, costumes and sets remain mesh objects. Only G may deny opponent control through stun, knockdown, anchoring, dragging, forced motion or input freezing. Preserve the specifically approved short-tail punch slowdown and audit overlapping refreshes rather than treating it as blanket permission.

This research does not authorize live changes, publishing, new monetization or new public modes. The [public sixty](../../SMASH%20Systems/Public%20release.md) is a dated vault snapshot; no fresh release-script or live roster audit was performed for this packet. No E-RIDE material is included.

## Known historical conflicts to resolve at implementation time

| Record | Conflict | Safe interpretation |
| --- | --- | --- |
| Earlier owner VFX wording | Geometry-only wording predates the October 17 non-mesh requirement | Follow the newest owner rule; do not restore the old blanket restriction |
| Captain America hero table | RMB Tactical Tumble and V launch descriptions | Treat as historical; inspect current scripts and obey Q/no-RMB and G-only rules |
| Spider-Man C/V descriptions | Drag, yank and lift descriptions | Do not reintroduce non-G forced opponent movement from old text |
| Earlier Match flow sections | Prior timings and test-spawn paths coexist with later changes | Read the newest dated flow and verify the current build |
| Combat specialist | Short-tail punch slowdown is explicitly preserved | Do not erase that exception or expand it into sustained denial |

No historical record was silently rewritten during this work. These conflicts are documented so a future implementation cannot treat every linked note as simultaneously current.

## Evidence and efficient retrieval

The guides contain current primary documentation facts, dated primary production perspectives and original proposed protocols. Source paragraphs are linked to their supporting pages. GDC evidence is extracted presentation text, not continuous viewing or audio review. There are no invented player quotes, telemetry results, commercial forecasts or universal retention targets. Tests described inside the guides are proposed human or integration tests; the completed checks for this packet are file, metadata and link validation only.

Begin with one question, current rules, the relevant guide and its focused existing contracts. Add actual reference media when creating visual work, following the [reference-first workflow](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md). Escalate only unresolved dependencies to the relevant specialist. Preserve the baseline, decisions and failed hypotheses so the next task can reuse them. Lower usage should come from less repeated retrieval and rework, not omitted evidence.

Sources, counts, inspected context and limitations are in the [manifest](manifest.json). Full validation receipts are kept in the workspace outputs under `StudioPlaybook/player-*`; they are not new live-game behavior.

## Existing specialist routes

- [Game design](../../../14%20Studio%20Production/Agents/Game%20Design%20Specialist.md)
- [Combat design](../../../14%20Studio%20Production/Agents/Combat%20Design%20Specialist.md)
- [Player onboarding](../../../14%20Studio%20Production/Agents/Player%20Onboarding%20Specialist.md)
- [Economy and progression](../../../14%20Studio%20Production/Agents/Economy%20and%20Progression%20Specialist.md)
- [Analytics and Live Operations](../../../14%20Studio%20Production/Agents/Analytics%20and%20Live%20Operations%20Specialist.md)
- [Production and release](../../../14%20Studio%20Production/Agents/Production%20and%20Release%20Specialist.md)
