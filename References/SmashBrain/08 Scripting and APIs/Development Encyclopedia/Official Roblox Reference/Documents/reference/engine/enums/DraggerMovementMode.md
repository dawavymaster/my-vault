---
title: DraggerMovementMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/DraggerMovementMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/DraggerMovementMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# DraggerMovementMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/DraggerMovementMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls whether [DraggerService](../classes/DraggerService.md) moves parts geometrically or with
physics simulation during Studio drag operations.


Controls whether Studio's drag tool moves parts by directly setting their
positions and orientations ([DraggerMovementMode.Geometric](https://create.roblox.com/docs/reference/engine/enums/DraggerMovementMode.md%29) or by
simulating physics and respecting [Constraints](../classes/Constraint.md) during the
drag ([DraggerMovementMode.Physical](https://create.roblox.com/docs/reference/engine/enums/DraggerMovementMode.md%29). The active mode is set via
[DraggerService.DraggerMovementMode](../classes/DraggerService.md), which defaults to
[DraggerMovementMode.Geometric](DraggerMovementMode.md).


## Items

### Geometric

Parts are moved by directly updating their position and orientation,
ignoring physics and constraints.


**Value:** 0

### Physical

Parts are moved by applying physics impulses, so constraints and
collisions are respected during the drag.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
