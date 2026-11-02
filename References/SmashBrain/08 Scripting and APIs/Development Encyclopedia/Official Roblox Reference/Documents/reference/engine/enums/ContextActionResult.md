---
title: ContextActionResult — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ContextActionResult.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ContextActionResult.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ContextActionResult

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ContextActionResult.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes whether a contextual action should sink or pass input events.


`ContextActionResult` controls the behavior of multiple bound actions. It
gives the option of controlling whether or not a bound action should sink or
pass the input event, meaning other things (including other bound actions) can
process it.


## Items

### Sink

If `functionToBind` from [ContextActionService:BindAction()](../classes/ContextActionService.md) returns
[ContextActionResult.Sink](ContextActionResult.md), the input event will stop at that
function and no other bound actions under it will be processed. This is
the default behavior if `functionToBind` does not return anything or
yields in any way.


**Value:** 0

### Pass

If `functionToBind` from [ContextActionService:BindAction()](../classes/ContextActionService.md) returns
[ContextActionResult.Pass](ContextActionResult.md), the input event is considered to have not
been handled by `functionToBind` and will continue being passed to actions
bound to the same input type.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
