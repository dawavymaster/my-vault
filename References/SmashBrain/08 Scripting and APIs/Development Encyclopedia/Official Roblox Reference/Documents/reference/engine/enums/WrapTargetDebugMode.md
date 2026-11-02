---
title: WrapTargetDebugMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/WrapTargetDebugMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/WrapTargetDebugMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# WrapTargetDebugMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/WrapTargetDebugMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The Studio-only property for quickly visualizing and debugging meshes with
only outer cages.


The Studio-only property for quickly visualizing and debugging meshes with
only outer cages.

This debug visualization only works when the WrapTarget is active and does not
work if WrapTarget is not active or incorrectly configured.


## Items

### None

This debug rendering mode does nothing, and this is the default value.


**Value:** 0

### TargetCageOriginal

This debug mode shows the original cage mesh as it was created.


**Value:** 1

### TargetCageCompressed

This debug mode shows corresponding cage mesh compressed by clothing
layers above it. This debug mode is intended to validate that the
compression algorithm and corresponding cages work as intended.


**Value:** 2

### TargetCageInterface

This debug mode shows the resulting cage mesh for the corresponding Wrap
Instance. This debug mode is intended to validate that the final deformed
cage looks as intended.


**Value:** 3

### TargetLayerCageOriginal

The same as TargetCageOriginal but affects all WrapTargets that belong to
the Wrap Deformer simultaneously. It doesn't matter which particular
WrapTarget you enable this debug visualization option.


**Value:** 4

### TargetLayerCageCompressed

The same as TargetCageCompressed but affects all WrapTargets that belong
to the Wrap Deformer simultaneously. It doesn't matter which particular
WrapTarget you enable this debug visualization option.


**Value:** 5

### TargetLayerInterface

The same as TargetCageInterface but affects all WrapTargets that belong to
the Wrap Deformer simultaneously. It doesn't matter which particular
WrapTarget you enable this debug visualization option.


**Value:** 6

### Rbf

This debug mode visualizes the internal RBF solver state. You can estimate
the wrap deformer expected behavior by looking at this state. All
renderable mesh vertices move from a "big sphere" to a "small sphere"
along a corresponding line connecting two spheres.


**Value:** 7

### OuterCageDetail

Visualizes outer cage vertices and related cage faces when hovering a mesh
triangle in Studio.


**Value:** 8

### PreWrapDeformerCage

Renders the outer cage as wireframe with vertex markers in its
pre-deformation state.


**Value:** 9

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
