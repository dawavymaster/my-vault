---
title: ReplicateInstanceDestroySetting — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ReplicateInstanceDestroySetting.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ReplicateInstanceDestroySetting.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ReplicateInstanceDestroySetting

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ReplicateInstanceDestroySetting.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls how `Instance:Destroy()` calls are replicated from server to clients.


Determines the replication behavior the server uses when `Instance:Destroy()`
is called. This enum is used by
[Workspace.ReplicateInstanceDestroySetting](../classes/Workspace.md).


## Items

### Default

Uses the engine-default instance destroy replication behavior.


**Value:** 0

### Disabled

Uses legacy instance destroy replication behavior.


**Value:** 1

### Enabled

Uses improved instance destroy replication behavior.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
