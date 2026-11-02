---
title: TickCountSampleMethod — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/TickCountSampleMethod.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TickCountSampleMethod.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TickCountSampleMethod

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TickCountSampleMethod.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls the precision and performance trade-off used when sampling the
current time.


Controls the precision and performance trade-off used when sampling the
current time via [DebugSettings.TickCountPreciseOverride](../classes/DebugSettings.md).


## Items

### Fast

Compute time using a faster, but less precise method.


**Value:** 0

### Benchmark

Dynamically decide between using `Fast` and `Precise` depending on the
value of `DebugSettings.TickCountPreciseOverride`.


**Value:** 1

### Precise

Compute time using a precise method.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
