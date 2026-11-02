---
title: AdUnitStatus — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AdUnitStatus.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AdUnitStatus.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AdUnitStatus

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AdUnitStatus.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Exposes the status of an immersive ad.


Exposes the status of an immersive ad.


## Items

### Inactive

The ad unit isn't currently serving an ad and it may be configured
incorrectly. An [AdGui](../classes/AdGui.md) with this status will display its fallback
image.


**Value:** 0

### Active

The ad unit is currently serving an ad. Players will observe sponsored
content in an [AdGui](../classes/AdGui.md) and an [AdPortal](../classes/AdPortal.md) will teleport users
that walk through.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
