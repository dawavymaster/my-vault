---
title: GraphicsOptimizationMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/GraphicsOptimizationMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/GraphicsOptimizationMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# GraphicsOptimizationMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/GraphicsOptimizationMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Specifies the player's preferred trade-off between rendering quality and frame
rate when using manual graphics quality.


Preferred trade-off between visual quality and performance for
[UserGameSettings.GraphicsOptimizationMode](../classes/UserGameSettings.md) when the player uses
**manual** graphics quality. This setting has no effect when graphics quality
is automatic. Defaults to [GraphicsOptimizationMode.Balanced](GraphicsOptimizationMode.md).


## Items

### Performance

Prefers frame rate over visual fidelity, corresponding to manual render
quality levels 1–3.


**Value:** 0

### Balanced

Middle-ground preference, corresponding to manual render quality levels
4–7. This is the default of
[UserGameSettings.GraphicsOptimizationMode](../classes/UserGameSettings.md).


**Value:** 1

### Quality

Prefers visual fidelity over frame rate, corresponding to manual render
quality levels 8–10.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
