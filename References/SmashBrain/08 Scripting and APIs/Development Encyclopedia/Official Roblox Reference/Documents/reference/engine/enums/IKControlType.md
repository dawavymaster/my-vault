---
title: IKControlType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/IKControlType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/IKControlType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# IKControlType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/IKControlType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Used on [IKControl](../classes/IKControl.md) to specify their [Type](../classes/IKControl.md), to
change their behavior.


Used on [IKControl](../classes/IKControl.md) to specify their [Type](../classes/IKControl.md), to
change their behavior.


## Items

### Transform

It is a full 6-DoF constraint. Aligns the
[EndEffector](../classes/IKControl.md) [CFrame](../datatypes/CFrame.md) to that of the
[Target](../classes/IKControl.md). It is the default value.


**Value:** 0

### Position

Aligns the [EndEffector](../classes/IKControl.md) position to that of
the [Target](../classes/IKControl.md) .


**Value:** 1

### Rotation

Aligns the [EndEffector](../classes/IKControl.md) rotation to that of
the [Target](../classes/IKControl.md).


**Value:** 2

### LookAt

Moves and orients the whole chain to make the forward axis on the
[EndEffector](../classes/IKControl.md) point at a position in the world
specified by [Target](../classes/IKControl.md).


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
