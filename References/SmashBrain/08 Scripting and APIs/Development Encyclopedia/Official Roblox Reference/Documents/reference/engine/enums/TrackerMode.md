---
title: TrackerMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/TrackerMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TrackerMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TrackerMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TrackerMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the combination of input sources an `RTAnimationTracker` is
currently using to drive animation.


Describes what combination of input inference modes an `RTAnimationTracker` is
currently using. The value is read-only and reflects whether audio-to-curve
(a2c) inference, video-to-curve (v2c) inference, both, or neither is active at
a given moment.


## Items

### None

No tracking inference is active; the tracker is idle or has not
successfully started.


**Value:** 0

### Audio

Only audio-to-curve (lipsync) inference is active; no camera-based facial
tracking is running.


**Value:** 1

### Video

Only video-to-curve facial tracking is active; audio-based lipsync
inference is not running.


**Value:** 2

### AudioVideo

Both audio-to-curve lipsync inference and video-to-curve facial tracking
are active simultaneously.


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
