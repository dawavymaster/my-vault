---
title: IKCollisionsMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/IKCollisionsMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/IKCollisionsMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# IKCollisionsMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/IKCollisionsMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls which parts in the workspace participate in collision resolution when
[WorldRoot:IKMoveTo()](../classes/WorldRoot.md) drives a part toward a target [CFrame](../datatypes/CFrame.md).


Controls which parts in the workspace participate in collision resolution when
[WorldRoot:IKMoveTo()](../classes/WorldRoot.md) drives a part toward a target [CFrame](../datatypes/CFrame.md)
via inverse kinematics.

The three [IKCollisionsMode](IKCollisionsMode.md) values offer a spectrum of collision
fidelity. [IKCollisionsMode.NoCollisions](IKCollisionsMode.md) ignores the rest of the
workspace and moves only the mechanism being dragged (fastest, most
permissive). [IKCollisionsMode.OtherMechanismsAnchored](IKCollisionsMode.md) keeps the dragged
mechanism physically correct against the scene but treats other objects as
immovable anchors. [IKCollisionsMode.IncludeContactedMechanisms](IKCollisionsMode.md) lets the
dragged mechanism push unanchored objects, so the entire contacted set
participates in resolution.

[WorldRoot:IKMoveTo()](../classes/WorldRoot.md) defaults to
[IKCollisionsMode.OtherMechanismsAnchored](IKCollisionsMode.md) when no collisions mode is
supplied.


## Items

### NoCollisions

Only the part and any parts directly joined to it via
joints/[constraints](../classes/Constraint.md) will be involved in the resolution;
everything else in the workspace will be treated as though it doesn't
exist.


**Value:** 0

### OtherMechanismsAnchored

Only the part and any parts directly joined to it via
joints/[constraints](../classes/Constraint.md) will be moved during resolution, but
they will collide with other objects in the workspace.


**Value:** 1

### IncludeContactedMechanisms

The part, any parts directly joined to it via
joints/[constraints](../classes/Constraint.md), and any parts which it comes into
contact with during the solve will be moved during the resolution. That
is, the moved parts will be allowed to "push" other unanchored parts in
the workspace out of the way in order to get to the target position.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
