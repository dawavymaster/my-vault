---
title: SignalBehavior — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/SignalBehavior.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/SignalBehavior.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SignalBehavior

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/SignalBehavior.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Determines when the engine resumes event handlers.


Determines when the engine resumes event handlers. At some future point, the
default mode will be `Deferred` but opt-out will still be possible through use
of `Immediate`.

For more information, see
[Deferred Events](../../../scripting/events/deferred.md).


## Items

### Default

The default behavior; currently equivalent to `Immediate` but this will
eventually change to `Deferred`.


**Value:** 0

### Immediate

Event handlers are resumed immediately when the event occurs.


**Value:** 1

### Deferred

All events are deferred and their handlers resumed at specific resumptions
points each frame.


**Value:** 2

### AncestryDeferred

Equivalent to `Deferred` but only for events triggered by changes in
ancestry.


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
