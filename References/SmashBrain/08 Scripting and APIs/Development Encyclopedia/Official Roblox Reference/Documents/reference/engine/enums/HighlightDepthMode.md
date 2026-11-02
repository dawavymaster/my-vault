---
title: HighlightDepthMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/HighlightDepthMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/HighlightDepthMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# HighlightDepthMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/HighlightDepthMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls how the [Highlight](../classes/Highlight.md) effect displays with respect to other
objects in the world.


Controls how the [Highlight](../classes/Highlight.md) effect displays with respect to other
objects in the world.


## Items

### AlwaysOnTop

Allows the [Highlight](../classes/Highlight.md) to display regardless if there are objects
between the camera and the highlighted object. This means the viewer is
always able to see the highlight regardless of what is between the
highlighted object and the camera.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/highlighting-objects/DepthMode-AlwaysOnTop.jpg)


**Value:** 0

### Occluded

Hides the [Highlight](../classes/Highlight.md) if there are objects between the camera and
the highlighted object. This means the viewer is only able to see the
object if there are no obstructing objects between the highlighted object
and the camera's view.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/highlighting-objects/DepthMode-Occluded.jpg)


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
