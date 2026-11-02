---
title: VisibilityCheckDispatcher — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/VisibilityCheckDispatcher.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VisibilityCheckDispatcher.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# VisibilityCheckDispatcher

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VisibilityCheckDispatcher.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Service that schedules and runs viewability checks for immersive ad instances
in a place.


Not accessible from scripts. [VisibilityCheckDispatcher](VisibilityCheckDispatcher.md) measures the
viewability of on-screen ads, such as those rendered by [AdGui](AdGui.md). On
every [RunService](RunService.md) heartbeat, it selects pending ad instances and runs
the on-screen and occlusion checks that determine whether an ad impression
should be counted, then reports the results through [AdService](AdService.md).

This service is created and managed by the engine.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service"]

**Memory Category:** Instances

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
