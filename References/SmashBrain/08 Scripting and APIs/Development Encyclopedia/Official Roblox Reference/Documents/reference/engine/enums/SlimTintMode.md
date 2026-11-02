---
title: SlimTintMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/SlimTintMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/SlimTintMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SlimTintMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/SlimTintMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Determines the color-coding mode used by the SLIM debug tint overlay in the
Developer Console.


Determines the color-coding mode used by the SLIM debug tint overlay. Select a
mode via the **DebugVisualizations** panel in the Developer Console to
color-code meshes by different criteria.


## Items

### None

No tint is applied. Meshes render with their normal appearance.


**Value:** 0

### LevelOfDetail

Colors each mesh by its current level of detail. Blue is the coarsest, red
the finest, and every rank in between maps to a fixed color. A given color
always means the same LOD rank across every mesh, with the exception that
each mesh's own highest available LOD is always shown red.


**Value:** 1

### DataModelState

Colors SLIM models by whether their DataModel instances are streamed in or
out. Green indicates streamed in (full DataModel present); yellow
indicates streamed out (a placeholder). Both are still rendered via SLIM.


**Value:** 5

### TranscoderStatus

Colors each SLIM model by its [SlimTranscoderStatus](SlimTranscoderStatus.md). Follow the link
to see which color maps to each status.


**Value:** 6

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
