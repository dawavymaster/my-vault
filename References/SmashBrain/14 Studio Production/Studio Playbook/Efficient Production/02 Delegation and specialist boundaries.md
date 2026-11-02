---
title: "Delegation and specialist boundaries"
tags: [claude, subagents, efficiency, handoff]
date: 2026-10-17
status: researched-guidance
implementation: false
---
# Delegation and specialist boundaries

Use a specialist when a distinct problem, independent investigation or review benefits from separate attention. Do not launch a team merely because twenty domains are available. This guide proposes a smaller, clearer division of work while preserving the quality gates. Savings remain unmeasured until the benchmark is run.

## Current host documentation

Anthropic documents custom subagents as Markdown definitions with required name and description fields. Project definitions live in `.claude/agents/` and are discovered within documented working-directory and repository scope. Normal subagents use separate context and do not inherit the parent's complete conversation; their requests still count toward usage. Returned detail can also consume the parent's context. These facts support focused handoffs, not a claim that delegation is free. [Official subagent documentation](https://code.claude.com/docs/en/sub-agents).

The local audit observed 22 native definition files: twenty domain specialists, coordinator and reviewer. Their declared names were unique, their explicit prerequisite paths existed, and their frontmatter contained only name and description. That proves file preparation. It does not prove registration, dispatch, tool access or useful output in a running Claude session. The coordinator separately reported installed Claude Code 2.1.283; this author did not launch it. In particular, a command that lists background sessions must not be presented as a test that named profiles were discovered.

The current Codex working directory is in ChatGPT/Roblox Studio, separate from RobloxGames. Absolute links to the profiles allow deliberate reading, but their existence in RobloxGames does not establish automatic discovery from this other directory. Native Claude definitions and Codex delegation tools are separate mechanisms. Verify the actual host and scope when implementation is authorized.

## Choose a lead by the disputed decision

A twitch investigation usually starts with animation if the defect exists in source motion. It starts with engineering if an otherwise clean export only twitches after competing runtime writers act. Camera direction joins when the body reads correctly in a stable view but the production shot loses the action. The role follows evidence, not the owner's first label for the symptom.

A beam that looks flat needs visual design and carrier/orientation inspection. A beam that persists after respawn needs lifecycle and networking investigation. These can be separate assignments when they have independent outputs. Asking five roles to produce complete replacement beams duplicates work and creates incompatible candidates.

Use one lead and add support only for a named uncertainty. A reviewer is useful when a consequential claim can be independently challenged. The reviewer should not simply repeat the author's checklist from memory. Give it the acceptance criteria and actual artifact, with access to source evidence. Review scope can be narrow without becoming superficial: inspect the disputed contact interval and its recovery, rather than every unrelated action in the character package.

## A handoff contract that survives isolation

Every assignment needs the objective, task mode, owned paths, input revision, relevant rules, selected evidence, dependencies and required return. “Make the animation perfect” has none of these boundaries. “Diagnose the support-foot drift in this saved clip from 1.2 to 1.8 seconds; report whether it first appears in source, bake or export; do not edit the live game” has a testable outcome.

Restate hard project constraints in the packet even when their canonical links are present. A helper must know that approved locomotion and Theme089/Inked Steel are protected, stun/knockdown is G-only and the documented punch-slowdown exception stays intact, and the current effect rule is non-mesh except Green Lantern constructs. Include the owner crouch/kick standard for relevant R6 work. Restatement should be compact and exact, with a dated canonical source, rather than a second independently maintained rulebook.

The return should begin with a decision and evidence, then actual artifact paths, checks passed/failed/not run, remaining uncertainty and the next dependency. Link longer logs instead of copying them into every return. A concise summary must not omit an unresolved failure because it would make the outcome look less complete. Return the source of the failure and the smallest useful reproduction.

Do not let two workers edit the same file simultaneously. A generated artifact can also be shared mutable state: two Blender workers using the same scene name can overwrite each other's candidate even if their scripts differ. Specify the output directory and the version being reviewed. The coordinator owns cross-cutting integration and must recheck changed dependencies before accepting a worker's earlier result.

## Physics coverage: a narrow role can fill a real gap

The existing roster covers physical concerns in pieces. Combat owns authorized contact and control-denial policy. World design owns visible-versus-collision clearance. Networking owns authoritative outcomes and correction. Luau architecture owns lifecycle and state ownership. Performance separates physics work from other costs. Animation owns authoring constraints and support poses. None of those mission statements makes one role responsible for diagnosing an assembly, constraint and ownership transition together.

A Physics Specialist is justified when recurring failures span those boundaries: an object jumps when ownership changes, a constraint fails to release, a moving support invalidates a contact assumption, or a collision proxy blocks an approved route. Its job should be diagnosis and evidence, not a general license to rewrite movement. It must not add non-G knockback, anchoring or input suppression in the name of impact feel.

Its proposed handoff is an assembly/constraint relationship map, coordinate-space and units ledger, authority timeline, contact/collision reproduction, release/restoration contract, and measured failure evidence. Networking remains responsible for the protocol, Combat for allowed gameplay, and Performance for workload conclusions. A dedicated role is not needed for every texture, billboard, UI layout or purely authored camera shot.

This is a routing recommendation, not an installed or evaluated new agent. A future competency challenge should contain a physical failure and a visually similar animation failure. The role must distinguish them before proposing a fix. If it merely routes both to “increase stiffness” or “smooth the animation,” the role has not demonstrated useful specialization.

## Right-sized delegation exercise

Compare a single qualified lead against a lead plus one independent worker on the same isolated problem. Keep inputs, model/settings and acceptance criteria constant. Record total usage across both workers, integration time, rework and missed failures. A faster wall-clock result with larger usage may still be useful, but it does not satisfy a request for lower usage by itself. Prefer the arrangement that preserves accepted quality with less total work on that workload; do not generalize one result to all development.

Related: [Retrieval and freshness](01%20Focused%20retrieval%20and%20evidence%20freshness.md) · [Quality benchmark](03%20Quality%20gates%20and%20usage%20benchmarks.md) · [Corrective learning](04%20Corrective%20learning%20without%20prompt%20bloat.md) · [Specialist roster](../../Agents/INDEX.md) · [Coordinator](../../Agents/Lead%20coordinator.md) · [Operating charter](../../Agents/Operating%20charter.md)
