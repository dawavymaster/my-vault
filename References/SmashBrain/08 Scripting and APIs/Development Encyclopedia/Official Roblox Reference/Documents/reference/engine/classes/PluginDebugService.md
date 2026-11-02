---
title: PluginDebugService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/PluginDebugService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginDebugService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PluginDebugService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginDebugService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A service that holds the debuggable [Plugin](Plugin.md) instances that are
currently being debugged in Studio, parenting them into the data model.


Studio-only service for plugin debugging — not available in published games.
It holds the [Plugin](Plugin.md) instances currently being debugged and parents
them into the data model so the debugger can treat stepped scripts as
data-model descendants, while keeping them out of serialization and under
Studio Explorer visibility control.

Only a [Plugin](Plugin.md) marked as debuggable can be parented here; any other
child raises an error. Debugging is opt-in through Studio settings and applies
only to local plugins the user placed in their local plugins directory.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Instances

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
