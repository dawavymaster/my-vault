---
title: ModelStreamingBehavior — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ModelStreamingBehavior.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ModelStreamingBehavior.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ModelStreamingBehavior

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ModelStreamingBehavior.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls how [Models](../classes/Model.md) are sent to clients in experiences with
instance streaming enabled.


Controls how [Models](../classes/Model.md) are replicated in experiences when instance
[streaming](../../../workspace/streaming/index.md) is enabled. Only affects
models with [ModelStreamingMode](../classes/Model.md) set to
[Default](https://create.roblox.com/docs/reference/engine/enums/ModelStreamingMode.md%29/%5BNonatomic%5D%28ModelStreamingMode).


## Items

### Default

Default behavior (subject to change).


**Value:** 0

### Legacy

Models are sent when their parent is sent, typically during player join.
Models are never streamed out unless an ancestor of the model is streamed
out.


**Value:** 1

### Improved

Models are never sent during player join. See
[model streaming controls](../../../workspace/streaming/index.md#model-streaming-controls)
for detailed behavioral notes.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
