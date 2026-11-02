---
title: RunContext — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/RunContext.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/RunContext.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# RunContext

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/RunContext.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls the execution context of a [Script](../classes/Script.md), determining whether it
runs as server, client, plugin, or legacy container-based code.


The `RunContext` enum is used with the [BaseScript.RunContext](../classes/BaseScript.md) property
to specify the context in which a [Script](../classes/Script.md) executes. The default value
is [RunContext.Legacy](RunContext.md), which preserves the original container-based
behavior where a [Script](../classes/Script.md) runs on the server and a [LocalScript](../classes/LocalScript.md)
runs on the client depending on its placement in the instance hierarchy.

Setting a non-`Legacy` value allows a [Script](../classes/Script.md) to run explicitly on the
server, client, or as plugin code, regardless of container placement.
[LocalScript](../classes/LocalScript.md) objects cannot use this property — only [Script](../classes/Script.md)
objects support non-`Legacy` run contexts.

Changing this property while the script is running terminates any active
threads and restarts the script under the new context if conditions permit.


## Items

### Legacy

Runs with legacy container-based behavior that depends on the script type,
such as [LocalScript](../classes/LocalScript.md) or [Script](../classes/Script.md).


**Value:** 0

### Server

Runs on the server.


**Value:** 1

### Client

Runs on the client.


**Value:** 2

### Plugin

Runs as a descendant of [Plugin](../classes/Plugin.md) instances.


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
