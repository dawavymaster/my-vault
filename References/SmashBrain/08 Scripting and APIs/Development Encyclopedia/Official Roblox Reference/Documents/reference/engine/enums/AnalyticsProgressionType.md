---
title: AnalyticsProgressionType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AnalyticsProgressionType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AnalyticsProgressionType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AnalyticsProgressionType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AnalyticsProgressionType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Specifies the player's progression status in a level-progression event logged
by [AnalyticsService:LogProgressionEvent()](../classes/AnalyticsService.md).


Passed as the `status` argument to
[AnalyticsService:LogProgressionEvent()](../classes/AnalyticsService.md) to indicate whether a player is
starting, completing, or failing a level attempt. The convenience methods
[AnalyticsService:LogProgressionStartEvent()](../classes/AnalyticsService.md),
[AnalyticsService:LogProgressionCompleteEvent()](../classes/AnalyticsService.md), and
[AnalyticsService:LogProgressionFailEvent()](../classes/AnalyticsService.md) set this value
automatically; use [Custom](AnalyticsProgressionType.md) for
progression events that fall outside the standard lifecycle.


## Items

### Custom

A custom progression status for events outside the standard
start/fail/complete lifecycle.


**Value:** 0

### Start

The player started the level attempt.


**Value:** 1

### Fail

The player failed the level attempt.


**Value:** 2

### Complete

The player completed the level successfully.


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
