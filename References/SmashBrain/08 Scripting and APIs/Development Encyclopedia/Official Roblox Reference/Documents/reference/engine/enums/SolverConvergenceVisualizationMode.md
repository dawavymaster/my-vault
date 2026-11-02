---
title: SolverConvergenceVisualizationMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/SolverConvergenceVisualizationMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/SolverConvergenceVisualizationMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SolverConvergenceVisualizationMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/SolverConvergenceVisualizationMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls whether and at what granularity the physics solver's convergence
quality is overlaid as a debug visualization in Studio.


Controls whether and at what granularity the physics solver's convergence
quality is overlaid as a 3D debug visualization in Roblox Studio. When active,
constraint edges connecting assembly root bodies are drawn as colored
cylinders; the worst-ranked edge within each simulation island is drawn in
red, while all remaining edges stay green. This visualization is only rendered
in Studio (not in published experiences). The metric used to rank convergence
is selected separately via
[PhysicsSettings.SolverConvergenceMetricType](../classes/PhysicsSettings.md). Defaults to
[SolverConvergenceVisualizationMode.Disabled](SolverConvergenceVisualizationMode.md).


## Items

### Disabled

No solver convergence visualization is rendered; the default state.


**Value:** 0

### PerIsland

Renders a single convergence metric label at the center of each simulation
island displaying the velocity-stage and position-stage maxima, which may
come from different constraints.


**Value:** 1

### PerEdge

Renders convergence metrics as text labels on each aggregated body-pair
edge between assembly root bodies.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
