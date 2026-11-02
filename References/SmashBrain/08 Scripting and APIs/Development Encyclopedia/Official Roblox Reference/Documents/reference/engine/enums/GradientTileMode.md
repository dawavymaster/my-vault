---
title: GradientTileMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/GradientTileMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/GradientTileMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# GradientTileMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/GradientTileMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Used alongside [UIGradient.TileMode](../classes/UIGradient.md) to set how the gradient repeats.


Used alongside [UIGradient.TileMode](../classes/UIGradient.md) to set how the gradient repeats
when the full sequence does not fully cover the parent [GuiObject](../classes/GuiObject.md).


## Items

### Clamp

Default mode where the color/transparency values at the start and end of
the sequence extend infinitely, so the start values fill any area before
the gradient and the end values fill any area after it.


**Value:** 0

### Repeat

The gradient repeats by wrapping the color/transparency sequence tiles
seamlessly from end back to start. This can produce a visible seam if the
first and last color/transparency values in the sequence differ.


**Value:** 1

### Mirror

The gradient reflects at each boundary so the color/transparency sequence
ping-pongs. This produces a smooth repetition with no seam, since the
direction reverses at each tile edge.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
