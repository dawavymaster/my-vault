---
title: InputType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/InputType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/InputType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# InputType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/InputType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The InputType Enum controls the SurfaceInputs of [Part](../classes/Part.md).


The InputType Enum controls the SurfaceInputs of [Part](../classes/Part.md). Several
parameters here are left-overs from 2005, before Roblox was a multiplayer
game, and are used by [Part.BackSurfaceInput](../classes/Part.md),
[Part.BottomSurfaceInput](../classes/Part.md), [Part.FrontSurfaceInput](../classes/Part.md),
[Part.LeftSurfaceInput](../classes/Part.md), [Part.RightSurfaceInput](../classes/Part.md),
[Part.TopSurfaceInput](../classes/Part.md).


**Deprecation Message:** This enum is deprecated as it is used by deprecated methods. It should not be
used in new work.


## Items

### NoInput

Behaves like a weld and does nothing.


**Value:** 0

### Constant

Rotate at a constant velocity of [BasePart](../classes/BasePart.md) `ParamB`.


**Value:** 12

### Sin

Rotate at a velocity of:
`ParamA * math.sin(workspace.DistributedGameTime * ParamB)`, where
[BasePart](../classes/BasePart.md) `ParamA` determines the maximum speed at which the part
spins, and [BasePart](../classes/BasePart.md) `ParamB` determines how frequently it changes
direction.


**Value:** 13

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
