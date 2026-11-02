---
title: StreamingPauseMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/StreamingPauseMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/StreamingPauseMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# StreamingPauseMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/StreamingPauseMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Determines how a client should handle not having enough content streamed in to
continue playing properly.


This enum is used to control [Workspace.StreamingPauseMode](../classes/Workspace.md) behavior.
The `Disabled` mode indicates that gameplay continues unchanged even if player
does not have the minimum streaming radius available. In `ClientPhysicsPause`
mode, client-side physics is paused when the player doesn't have the minimum
radius present and resumed when the minimum radius is available.


**Deprecation Message:** Please use `Class.Workspace.StreamingIntegrityMode` instead.


## Items

### Default

Default behavior (subject to change).


**Value:** 0

**Tags:** ["Deprecated"]

### Disabled

No change to gameplay due to streaming region availability.


**Value:** 1

**Tags:** ["Deprecated"]

### ClientPhysicsPause

Client owned physics is paused.


**Value:** 2

**Tags:** ["Deprecated"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
