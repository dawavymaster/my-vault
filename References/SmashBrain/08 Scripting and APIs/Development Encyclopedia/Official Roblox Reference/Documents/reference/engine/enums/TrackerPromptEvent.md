---
title: TrackerPromptEvent — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/TrackerPromptEvent.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TrackerPromptEvent.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TrackerPromptEvent

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TrackerPromptEvent.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Indicates the type of prompt fired by the face tracker when a runtime
condition requires user attention.


Enumerates the categories of prompt events raised by `RTAnimationTracker` and
`FaceAnimatorService` via their `TrackerPrompt` events. Each value describes a
distinct condition that the face-tracking system wants to surface to
experience code so that the experience can react — for example, by displaying
UI guidance to the user.


## Items

### LODCameraRecommendDisable

The LOD controller has determined that device performance is insufficient
to sustain camera-based face tracking and recommends disabling camera
input.


**Value:** 0

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
