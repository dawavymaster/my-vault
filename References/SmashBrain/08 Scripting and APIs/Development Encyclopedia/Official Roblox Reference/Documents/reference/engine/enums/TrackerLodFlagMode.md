---
title: TrackerLodFlagMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/TrackerLodFlagMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TrackerLodFlagMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TrackerLodFlagMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TrackerLodFlagMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls whether a real-time face-tracker feature (audio or video) is forced
on, forced off, or left to the automatic LOD system.


Type of the `AudioMode` and `VideoMode` properties on `TrackerLodController`.
Each defaults to [TrackerLodFlagMode.Auto](TrackerLodFlagMode.md). Lets a script force a tracker
pipeline (audio-based or video-based facial animation) on or off, or leave the
decision to the automatic LOD system.


## Items

### ForceFalse

Forces the associated tracker feature disabled, regardless of the current
LOD state.


**Value:** 0

### ForceTrue

Forces the associated tracker feature enabled, regardless of the current
LOD state.


**Value:** 1

### Auto

Defers the enabled/disabled decision to the automatic LOD system.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
