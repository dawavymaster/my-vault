---
title: SolverConvergenceMetricType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/SolverConvergenceMetricType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/SolverConvergenceMetricType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SolverConvergenceMetricType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/SolverConvergenceMetricType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Specifies the metric used to identify the least-converged constraint when
visualizing physics solver convergence.


Specifies the metric used to determine which constraint is least converged
within a solver island when
[PhysicsSettings.SolverConvergenceVisualizationMode](../classes/PhysicsSettings.md) is active. The
selected metric controls what data is gathered per constraint and displayed in
the per-edge and per-island overlay. The default value, stored on
[PhysicsSettings.SolverConvergenceMetricType](../classes/PhysicsSettings.md), is
[SolverConvergenceMetricType.AlgorithmAgnostic](SolverConvergenceMetricType.md).


## Items

### IterationBased

Identifies the least-converged constraint using the estimated force change
from an additional, non-applied solver iteration.


**Value:** 0

### AlgorithmAgnostic

Identifies the least-converged constraint using a residual-based
convergence metric supported across solver algorithms.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
