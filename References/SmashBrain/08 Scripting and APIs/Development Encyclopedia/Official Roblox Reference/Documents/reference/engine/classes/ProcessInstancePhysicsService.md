---
title: ProcessInstancePhysicsService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ProcessInstancePhysicsService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ProcessInstancePhysicsService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ProcessInstancePhysicsService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ProcessInstancePhysicsService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An internal engine service that generates collision geometry (physics data)
for [MeshPart](MeshPart.md) and [PartOperation](PartOperation.md) instances that need new
physics.


An internal engine service with no scriptable properties, methods, events, or
callbacks. It computes collision geometry (physics data) for instances whose
collision mesh needs to be built or rebuilt, including [MeshPart](MeshPart.md)
instances (from [MeshId](https://create.roblox.com/docs/reference/engine/classes/MeshPart.md%29) and [PartOperation](PartOperation.md)
instances from solid modeling, at the requested [CollisionFidelity](../enums/CollisionFidelity.md).


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service"]

**Memory Category:** Instances

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
