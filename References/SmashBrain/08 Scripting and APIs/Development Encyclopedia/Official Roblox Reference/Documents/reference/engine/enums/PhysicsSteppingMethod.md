---
title: PhysicsSteppingMethod — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/PhysicsSteppingMethod.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PhysicsSteppingMethod.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PhysicsSteppingMethod

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PhysicsSteppingMethod.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls how the physics engine advances simulation time for assemblies in a
[Workspace](../classes/Workspace.md).


The `PhysicsSteppingMethod` enum determines the timestep arbiter strategy used
by the physics engine for all simulated assemblies in a place. It is set via
the [Workspace.PhysicsSteppingMethod](../classes/Workspace.md) property. The default value is
[PhysicsSteppingMethod.Default](PhysicsSteppingMethod.md), which currently resolves to the same
behavior as [PhysicsSteppingMethod.Adaptive](PhysicsSteppingMethod.md).


## Items

### Default

The current default is `Adaptive`.


**Value:** 0

### Fixed

All simulated assemblies inside the workspace will advance forward at 240
Hz. This option is best for optimal stability and simulation accuracy.


**Value:** 1

### Adaptive

The engine attempts to assign optimal simulation rates for individual
assemblies of either 240 Hz, 120 Hz, or 60 Hz. This setting is optimized
for performance.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
