---
title: TrackerLodValueMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/TrackerLodValueMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TrackerLodValueMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TrackerLodValueMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TrackerLodValueMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls how the video LOD level is selected for the face-tracking pipeline in
`TrackerLodController`.


Specifies whether the face-tracking video LOD level is chosen automatically by
the performance-adaptive LOD controller or forced to a fixed level. Used by
`VideoLodMode`, which defaults to [TrackerLodValueMode.Auto](TrackerLodValueMode.md).


## Items

### Force0

Forces the face-tracking video pipeline to LOD level 0, the faster but
less accurate processing mode.


**Value:** 0

### Force1

Forces the face-tracking video pipeline to LOD level 1, the more accurate
but more resource-intensive processing mode.


**Value:** 1

### Auto

The LOD controller selects the video LOD level automatically based on
real-time performance metrics.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
