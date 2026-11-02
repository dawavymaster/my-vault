---
title: StreamOutBehavior — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/StreamOutBehavior.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/StreamOutBehavior.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# StreamOutBehavior

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/StreamOutBehavior.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Determines how content is streamed out from [Player](../classes/Player.md) clients.


Determines how content is streamed out from [Player](../classes/Player.md) clients.


## Items

### Default

Default behavior (subject to change).


**Value:** 0

### LowMemory

Only stream out when memory is low.


**Value:** 1

### Opportunistic

Stream out content that is significantly outside of the current
[Workspace.StreamingTargetRadius](../classes/Workspace.md).


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
