---
title: "Campaign result receipts and reward reconciliation"
tags: [development, engineering, data-and-services ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Campaign result receipts and reward reconciliation

## SMASH production guidance

A campaign completion combines several consequences: progression, experience, unlocks and possibly economy rewards. Give the completed run a stable server-issued identity and record the accepted result before downstream presentation. The run identity should bind the player, scenario version and authoritative completion context so a client cannot submit a fabricated victory or reuse another run's result.

Within one profile, apply related progression fields coherently. If campaign and economy use separate stores, explicitly design a reconciliation record that can resume partial completion. Do not assume two successful-looking callbacks form an atomic transaction across keys. Each side must recognize the same operation and refuse duplicate grants while allowing an incomplete counterpart to finish.

A failure occurs when campaign progression saves but the Credit grant fails, leaving the player with no clear recovery. The reverse order can grant currency without recording completion. A durable pending/complete settlement model can make the uncertainty inspectable, but its complexity should be justified by the actual current architecture.

Validate repeated result delivery, server interruption between stores, delayed economy availability and a replayed old run after scenario updates. Compare the final progression and reward records, not only the victory screen. The existing Campaign note locates historical services and receipt concepts; current source review is required before choosing whether to consolidate data or add reconciliation.

Basis: Atomic update semantics apply to an individual data-store key. [GlobalDataStore reference](https://create.roblox.com/docs/reference/engine/classes/GlobalDataStore). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Data and services](INDEX.md), [Idempotent transactions under ambiguous retries](Idempotent%20transactions%20under%20ambiguous%20retries.md), [Leaderboards as rebuildable projections](Leaderboards%20as%20rebuildable%20projections.md), [Profile lifecycle from loading to released ownership](Profile%20lifecycle%20from%20loading%20to%20released%20ownership.md), [Campaign](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Campaign.md)
