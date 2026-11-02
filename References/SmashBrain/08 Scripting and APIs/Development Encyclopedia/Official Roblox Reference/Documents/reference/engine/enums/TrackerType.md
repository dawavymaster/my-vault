---
title: TrackerType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/TrackerType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TrackerType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TrackerType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TrackerType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Specifies the type of motion tracking that an `RTAnimationTracker` performs.


`TrackerType` controls which tracking modality the `RTAnimationTracker` uses
to generate real-time animation data. Changing the `TrackerType` property
shuts down the current tracking engine and reinitializes with the newly
selected type.


## Items

### None

No tracking type is selected; the tracking engine does not initialize, and
attempting to start tracking with this type set raises
`TrackerError.UnsupportedDevice`.


**Value:** 0

### Face

Enables face tracking from a connected video device (and optionally audio)
to produce FACS blendshape weights and head-orientation data each step.


**Value:** 1

### UpperBody

Reserved for upper-body motion tracking. Setting this type raises
`TrackerError.UnsupportedDevice` on initialization.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
