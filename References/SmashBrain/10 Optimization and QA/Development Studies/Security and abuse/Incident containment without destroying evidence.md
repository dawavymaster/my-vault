---
title: "Incident containment without destroying evidence"
tags: [development, engineering, security-and-abuse ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Incident containment without destroying evidence

## SMASH production guidance

When an exploit or data-corruption report is credible, the first task is to stop the harmful operation while preserving enough evidence to understand scope. Identify the affected service, operation and deployed version. A narrow temporary disable of one purchase path may be more appropriate than shutting down unrelated combat, but the exact action requires current evidence and authorized execution.

Separate confirmed facts from reports. Record which profiles or outcomes are known affected, which are only suspected, and what logs or versions support each conclusion. Preserve transaction identities and relevant snapshots before attempting repair. Do not rewrite entire profiles merely because a balance looks surprising; legitimate purchases and rewards may explain it.

A failure occurs when a hurried rollback removes the code that interprets a newer schema, compounding the incident. Another is deleting suspicious records before determining whether they are needed for deduplication or recovery. Containment, code rollback and data reconciliation are related but distinct decisions with different reversibility.

Rehearse with synthetic incidents: duplicate pack grants, stale-writer overwrite and a faulty movement heuristic. Prepare a concrete action list, expected effect and reversal path, then verify the repaired state in isolation. Record remaining uncertainty and user impact plainly. This research performs no emergency action; it establishes how a future incident response can be reviewable and evidence-based.

Basis: Versioned data supports targeted recovery investigation. [Data store versioning listing and caching](https://create.roblox.com/docs/cloud-services/data-stores/versioning-listing-and-caching). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Security and abuse](INDEX.md), [Backup restoration as a reviewed reconciliation](../../../09%20Physics%20and%20Networking/Development%20Studies/Data%20and%20services/Backup%20restoration%20as%20a%20reviewed%20reconciliation.md), [Proportional enforcement and false-positive recovery](Proportional%20enforcement%20and%20false-positive%20recovery.md), [Admin commands with narrow capabilities](Admin%20commands%20with%20narrow%20capabilities.md), [Open issues](../../../99%20Vault%20Administration/History/Open%20issues.md)
