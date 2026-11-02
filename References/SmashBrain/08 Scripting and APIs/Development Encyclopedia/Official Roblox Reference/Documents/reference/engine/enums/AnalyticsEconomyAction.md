---
title: AnalyticsEconomyAction — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AnalyticsEconomyAction.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AnalyticsEconomyAction.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AnalyticsEconomyAction

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AnalyticsEconomyAction.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the type of economic transaction in
[AnalyticsService:FireInGameEconomyEvent()](../classes/AnalyticsService.md).


This enum is used as an argument in
[AnalyticsService:FireInGameEconomyEvent()](../classes/AnalyticsService.md).


## Items

### Default

Default action. Used for an undefined Action.


**Value:** 0

### Acquire

Indicates the acquisition of an in game resource. For example, a player
acquires virtual currency by completing a specific in game task.


**Value:** 1

### Spend

Indicates the spending or loss of an in game resource. For example, a
player spends virtual currency to acquire a new item.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
