---
title: FluidForces — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/FluidForces.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/FluidForces.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# FluidForces

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/FluidForces.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls the enablement of aerodynamic forces on parts and assemblies in the
workspace.


Used as an enum value for [Workspace.FluidForces](../classes/Workspace.md) to control the
enablement of aerodynamic forces on parts and assemblies in the workspace.
Note that this enum is not applicable in scripting and
[Workspace.FluidForces](../classes/Workspace.md) must be toggled in Studio.


## Items

### Default

Aerodynamic forces will not be calculated on any
[BaseParts](../classes/BasePart.md).


**Value:** 0

### Experimental

Aerodynamic forces will be calculated on [BaseParts](../classes/BasePart.md) with
[EnableFluidForces](../classes/BasePart.md) set to true. During
the beta phase, the behavior of the aerodynamic force model may change as
the model improves.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
