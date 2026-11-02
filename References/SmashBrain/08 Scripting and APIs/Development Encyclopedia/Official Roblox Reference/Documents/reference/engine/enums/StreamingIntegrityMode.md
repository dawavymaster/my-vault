---
title: StreamingIntegrityMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/StreamingIntegrityMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/StreamingIntegrityMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# StreamingIntegrityMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/StreamingIntegrityMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Determines how a user's client should handle not having enough content
streamed in.


This enum is used to control [Workspace.StreamingIntegrityMode](../classes/Workspace.md)
behavior. For all modes, the replication focus defaults to be the local
character model unless explicitly set via [Player.ReplicationFocus](../classes/Player.md).

Note that `MinimumRadiusPause` and `PauseOutsideLoadedArea` both set the
[Player.GameplayPaused](../classes/Player.md) property when their respective pause logic is
triggered, and a default message is displayed on the client.


## Items

### Default

Default behavior (subject to change).


**Value:** 0

### Disabled

Simulation of the replication focus is never paused, regardless of the
amount of content streamed in on the client.


**Value:** 1

### MinimumRadiusPause

All client-side simulation is paused when content is not streamed in up to
the minimum radius.


**Value:** 2

### PauseOutsideLoadedArea

Simulation of the replication focus is paused when any part of its
bounding box is not in a streamed-in area.


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
