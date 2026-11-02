---
title: AnalyticsProgressionStatus — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AnalyticsProgressionStatus.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AnalyticsProgressionStatus.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AnalyticsProgressionStatus

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AnalyticsProgressionStatus.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

This enum is used as an argument in
[AnalyticsService:FirePlayerProgressionEvent()](../classes/AnalyticsService.md) to describe the status
of progression.


This enum is used as an argument in
[AnalyticsService:FirePlayerProgressionEvent()](../classes/AnalyticsService.md) to describe the status
of progression.


## Items

### Default

Default status. Used for an undefined status.


**Value:** 0

### Begin

Indicates the beginning of progression.


**Value:** 1

### Complete

Indicates the progression completed.


**Value:** 2

### Abandon

Indicates the progression abandoned.


**Value:** 3

### Fail

Indicates the progression failed.


**Value:** 4

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
