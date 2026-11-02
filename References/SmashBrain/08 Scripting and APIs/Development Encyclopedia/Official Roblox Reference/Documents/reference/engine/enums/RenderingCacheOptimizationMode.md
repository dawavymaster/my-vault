---
title: RenderingCacheOptimizationMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/RenderingCacheOptimizationMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/RenderingCacheOptimizationMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# RenderingCacheOptimizationMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/RenderingCacheOptimizationMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls rendering cache optimization behavior.


Determines whether the renderer caches per-object rendering state to avoid
redundant per-frame work. This enum is used by
[Workspace.RenderingCacheOptimizations](../classes/Workspace.md).


## Items

### Default

Uses the engine-default rendering cache state.


**Value:** 0

### Disabled

Rendering cache optimizations are disabled.


**Value:** 1

### Enabled

Rendering cache optimizations are enabled.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
