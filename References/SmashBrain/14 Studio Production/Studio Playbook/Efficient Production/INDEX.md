---
title: Efficient production without lowering quality
tags: [claude, efficiency, studio-playbook, index]
date: 2026-10-17
status: researched-guidance
implementation: false
---
# Efficient production without lowering quality

Use this route when excessive repeated reading, oversized handoffs or repeated mistakes consume effort. The aim is to preserve the owner's acceptance standard while reducing avoidable work. These are researched protocols and proposed evaluations, not measured savings or proof of expert performance.

1. [Focused retrieval and evidence freshness](01%20Focused%20retrieval%20and%20evidence%20freshness.md): build a precise task packet, distinguish prompt caching from evidence freshness, and invalidate reused evidence when its dependencies change.
2. [Delegation and specialist boundaries](02%20Delegation%20and%20specialist%20boundaries.md): choose a lead by the disputed problem, assign disjoint responsibilities, return compact evidence, and separate prepared agent files from verified runtime dispatch.
3. [Quality gates and usage benchmarks](03%20Quality%20gates%20and%20usage%20benchmarks.md): hold acceptance criteria constant, record total usage and rework, and compare workflows without skipping reference or candidate checks.
4. [Corrective learning without prompt bloat](04%20Corrective%20learning%20without%20prompt%20bloat.md): turn observed failures into bounded lessons, useful counterexamples and repeatable evaluations.

## Evidence and scope

The author read the relevant official Anthropic documentation and audited local instructions and 22 native agent definition files. The installed Claude version was separately reported by the coordinating agent. No Claude profile invocation, context diagnostic, usage benchmark, model change, permission change, hook change, installation or live-game test was performed for these guides. Proposed changes to shared instructions and specialist routing belong to the coordinator.

Current owner rules remain binding: preserve approved locomotion and UI, preserve G-only stun/knockdown, use non-mesh spatial VFX except Green Lantern constructs, and keep physical props, weapons, costume and sets distinct from energy effects. Read the current owner preference when applying a rule rather than assuming this index is the canonical policy.

## Records

- [Source manifest](Records/source-manifest.json): exact official source URLs and bounded reading scopes.
- [Read-only workflow audit](Records/workflow-audit.json): observed file preparation, contradictions reported for coordination, and the narrow Physics Specialist recommendation.
- [Validation and file manifest](Records/manifest.json): word counts, hashes and local-link results for this folder.

Related: [Specialist roster](../../Agents/INDEX.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) · [Reference-first workflow](../../Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)
