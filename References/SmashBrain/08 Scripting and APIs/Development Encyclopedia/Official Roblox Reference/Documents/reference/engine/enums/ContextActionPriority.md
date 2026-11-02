---
title: ContextActionPriority — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ContextActionPriority.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ContextActionPriority.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ContextActionPriority

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ContextActionPriority.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the priority of a context action.


`ContextActionPriority` specifies the relative priority of an action bound via
[ContextActionService:BindActionAtPriority()](../classes/ContextActionService.md). When multiple actions are
bound to the same input, [ContextActionService](../classes/ContextActionService.md) invokes them in
descending priority order — the action with the highest priority value runs
first and may sink the input before lower-priority actions receive it. The
three named levels map to the integer values `Low = 1000`, `Medium = 2000`,
and `High = 3000`; arbitrary integers are also accepted by
`BindActionAtPriority`. `Medium` is the default priority used by
[ContextActionService:BindAction()](../classes/ContextActionService.md).


## Items

### Low

The lowest named priority level (value 1000); an action at this level is
invoked after `High` and `Medium` actions bound to the same input.


**Value:** 1000

### Medium

The default priority level (value 2000); used automatically by
[ContextActionService:BindAction()](../classes/ContextActionService.md) and falls between `High` and
`Low` in processing order.


**Value:** 2000

### High

The highest named priority level (value 3000); an action at this level is
invoked before `Medium` and `Low` actions bound to the same input.


**Value:** 3000

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
