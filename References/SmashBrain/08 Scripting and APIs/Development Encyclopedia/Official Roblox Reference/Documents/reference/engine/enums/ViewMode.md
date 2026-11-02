---
title: ViewMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ViewMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ViewMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ViewMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ViewMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls which debug rendering visualization overlay is displayed in the
Studio viewport via [RenderSettings.ViewMode](../classes/RenderSettings.md).


Controls which debug rendering visualization overlay is drawn over the Studio
viewport. The visualization highlights overdraw for geometry, transparency, or
decals, or disables the overlay entirely. Assigned through
[RenderSettings.ViewMode](../classes/RenderSettings.md), which defaults to [ViewMode.None](ViewMode.md).


## Items

### None

Disables the debug rendering visualization overlay; the default value of
[RenderSettings.ViewMode](../classes/RenderSettings.md).


**Value:** 0

### GeometryComplexity

Displays an overdraw visualization highlighting geometric complexity
across rendered surfaces.


**Value:** 1

### Transparent

Displays an overdraw visualization highlighting surfaces rendered with
transparency.


**Value:** 2

### Decal

Displays an overdraw visualization highlighting surfaces rendered with
decals.


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
