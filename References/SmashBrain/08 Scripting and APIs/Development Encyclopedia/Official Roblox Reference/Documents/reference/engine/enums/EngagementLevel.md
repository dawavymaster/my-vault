---
title: EngagementLevel — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/EngagementLevel.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/EngagementLevel.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# EngagementLevel

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/EngagementLevel.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes how many days a player played the current experience in the last 7
days, represented as a bucket.


The `EngagementLevel` enum describes how many days a player played the current
experience in the last 7 days, represented as a bucket.


## Items

### Unknown

Segment data is unavailable.


**Value:** 0

### Inactive

The player did not play the experience in the last 7 days.


**Value:** 1

### Low

The player played the experience on 1 of the last 7 days.


**Value:** 2

### Medium

The player played the experience on 2 or 3 of the last 7 days.


**Value:** 3

### High

The player played the experience on 4 to 7 of the last 7 days.


**Value:** 4

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
