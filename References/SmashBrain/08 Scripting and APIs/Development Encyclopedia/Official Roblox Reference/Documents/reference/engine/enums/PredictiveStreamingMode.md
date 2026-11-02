---
title: PredictiveStreamingMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/PredictiveStreamingMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PredictiveStreamingMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PredictiveStreamingMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PredictiveStreamingMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Used with [Workspace.PredictiveStreamingMode](../classes/Workspace.md) to control whether the
engine streams instances predictively.


Used by [Workspace.PredictiveStreamingMode](../classes/Workspace.md) to control whether streaming
pre-fetches content in the predicted direction of player movement, reducing
visible pop-in. [PredictiveStreamingMode.Enabled](PredictiveStreamingMode.md) uses player velocity
and heading to pre-fetch beyond the current position-based radius.
[PredictiveStreamingMode.Disabled](PredictiveStreamingMode.md) uses only the position-based radius.
[PredictiveStreamingMode.Default](PredictiveStreamingMode.md) uses the engine's current default
behavior for predictive streaming.


## Items

### Default

Uses the engine's current default behavior for predictive streaming.


**Value:** 0

### Enabled

Enables predictive streaming, pre-fetching content in the direction of
player movement to reduce pop-in.


**Value:** 1

### Disabled

Disables predictive streaming; content is streamed based on the player's
current position radius only.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
