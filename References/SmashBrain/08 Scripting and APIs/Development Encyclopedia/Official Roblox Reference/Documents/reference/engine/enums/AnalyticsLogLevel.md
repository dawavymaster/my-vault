---
title: AnalyticsLogLevel — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AnalyticsLogLevel.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AnalyticsLogLevel.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AnalyticsLogLevel

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AnalyticsLogLevel.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Specifies the severity level of an analytics log event passed to
[AnalyticsService:FireLogEvent()](../classes/AnalyticsService.md).


This enum is used as an argument in [AnalyticsService:FireLogEvent()](../classes/AnalyticsService.md) to
describe the error severity level.


## Items

### Trace

Trace is the noisiest level, rarely (if ever) enabled for a production
app.


**Value:** 0

### Debug

Used for debugging.


**Value:** 1

### Information

Used for general informational messages that highlight progress or state
changes during normal operation.


**Value:** 2

### Warning

Used for warning.


**Value:** 3

### Error

When functionality is unavailable or expectations broken.


**Value:** 4

### Fatal

The most critical level, Fatal events demand immediate attention.


**Value:** 5

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
