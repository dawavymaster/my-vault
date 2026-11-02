---
title: PathfindingModifier — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/PathfindingModifier.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PathfindingModifier.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PathfindingModifier

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PathfindingModifier.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Modifiers used to represent space that has a higher or lower cost to be
traversed when creating paths using [PathfindingService](PathfindingService.md).


Pathfinding modifiers can be used to represent space that has a higher or
lower cost to be traversed. You can include pathfinding modifiers in the
[PathfindingService:CreatePath()](PathfindingService.md) parameters and compute smarter paths
across various materials or around defined regions. See
[Pathfinding](../../../characters/pathfinding.md#pathfinding-modifiers) for
details.


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

## Properties

### PathfindingModifier.Label

The name of the navigation area inside or on top of the parts enclosed by
the modifier.


The name of the navigation area inside or on top of the parts enclosed by
the modifier.


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### PathfindingModifier.PassThrough

Determines if the parts enclosed by the modifier are traversable, even if
they would normally be collided with.


Determines if the parts enclosed by the modifier are traversable, even if
they would normally be collided with.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
