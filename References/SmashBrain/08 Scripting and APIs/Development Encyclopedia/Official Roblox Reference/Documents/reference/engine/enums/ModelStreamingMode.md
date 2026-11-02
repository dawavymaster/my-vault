---
title: ModelStreamingMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ModelStreamingMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ModelStreamingMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ModelStreamingMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ModelStreamingMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls stream in and out behavior of a model.


Controls how model is streamed in and out when used in an experience that is
streaming enabled. Has no effect when experience is not streaming enabled.


## Items

### Default

Default behavior (subject to change).


**Value:** 0

### Atomic

The [Model](../classes/Model.md) and all of its descendants are streamed in/out together.
For streaming in, this applies when **any** descendant [BasePart](../classes/BasePart.md) is
eligible for streaming in. For streaming out, this applies when **all**
descendant [BaseParts](../classes/BasePart.md) are eligible for streaming out.


**Value:** 1

### Persistent

Persistent models are sent as a complete atomic unit soon after the player
joins and before the [Workspace.PersistentLoaded](../classes/Workspace.md) event fires.
Persistent models and their descendants are never streamed out.


**Value:** 2

### PersistentPerPlayer

Behaves as a persistent model for players that have been added using
[Model:AddPersistentPlayer()](../classes/Model.md). For other players, behavior is the
same as `Atomic`. You can revert a model from player persistence via
[Model:RemovePersistentPlayer()](../classes/Model.md).


**Value:** 3

### Nonatomic

When a nonatomic model is streamed, descendants are also sent, except for
part descendants. Nonatomic models that are not descendants of parts are
sent during experience loading.


**Value:** 4

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
