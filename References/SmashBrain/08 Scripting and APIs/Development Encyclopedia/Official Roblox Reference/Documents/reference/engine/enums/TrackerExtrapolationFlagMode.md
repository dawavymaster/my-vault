---
title: TrackerExtrapolationFlagMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/TrackerExtrapolationFlagMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TrackerExtrapolationFlagMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TrackerExtrapolationFlagMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TrackerExtrapolationFlagMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls how the face-tracking pipeline extrapolates animation data between
camera frames on the `TrackerLodController`.


Controls how the face-tracking pipeline extrapolates animation data between
camera frames. This mode is set via `VideoExtrapolationMode` on
`TrackerLodController` and determines whether the tracker infers intermediate
facial poses and FACS (Facial Action Coding System) blend-shape values when
the camera delivers frames at a lower rate than the animation update rate.


## Items

### ForceDisabled

Disables all extrapolation so that facial animation updates only when a
new camera frame is processed.


**Value:** 0

### ExtrapolateFacsAndPose

Extrapolates both FACS blend-shape values and head-pose data between
camera frames.


**Value:** 1

### ExtrapolateFacsOnly

Extrapolates only FACS blend-shape values between camera frames, leaving
head-pose data unchanged.


**Value:** 2

### Auto

Lets the `TrackerLodController` automatically select the extrapolation
strategy based on current performance conditions.


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
