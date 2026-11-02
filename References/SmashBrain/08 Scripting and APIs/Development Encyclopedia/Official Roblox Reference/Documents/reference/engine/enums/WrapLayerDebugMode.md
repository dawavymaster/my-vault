---
title: WrapLayerDebugMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/WrapLayerDebugMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/WrapLayerDebugMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# WrapLayerDebugMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/WrapLayerDebugMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The Studio-only property for quickly visualizing and debugging meshes with
inner cage and outer cages.


The Studio-only property for quickly visualizing and debugging meshes with
inner and outer cages.

This debug visualization only works when the WrapLayer is active and does not
work if WrapLayer is not active or incorrectly configured.


## Items

### None

This debug rendering mode does nothing. This is the default value.


**Value:** 0

### BoundCage

This debug mode visualizes corresponding cage mesh vertices bound to an
underlying [WrapTarget](../classes/WrapTarget.md). In order to find corresponding vertices
between different cages, the Wrap Deformer algorithm uses UV matching. As
long as your [WrapLayer](../classes/WrapLayer.md) cage mesh share the same UV layout as
[WrapTarget](../classes/WrapTarget.md), its vertices will be marked as "bound".


**Value:** 1

### LayerCage

This debug mode shows the resulting layer mesh as a whole. The deformer
will use vertex locations from the previous layer for all unbound
vertices.


**Value:** 2

### BoundCageAndLinks

The same as BoundCage but also visualizes how bound vertices were moved.
You can use this mode to identify where they belong on a previous layer
and where they are located on the current layer.


**Value:** 3

### Reference

This debug mode shows the original inner cage mesh as it was created.


**Value:** 4

### Rbf

This debug mode visualizes the internal RBF solver state. You can estimate
the wrap deformer's expected behavior by looking at this state. All
renderable mesh vertices move from a "big sphere" to a "small sphere"
along a corresponding line connecting two spheres.


**Value:** 5

### OuterCage

This debug mode shows the original outer cage mesh as it was created.


**Value:** 6

### ReferenceMeshAfterMorph

Renders the layer's outer cage after the morph step that aligns it to the
previous layer's outer cage surface, prior to HSR processing.


**Value:** 7

### HSROuterDetail

Interactive mode that highlights the render-mesh triangle under the cursor
and draws the corresponding outer cage vertices on the layer above using
HSR association data.


**Value:** 8

### HSROuter

Highlights outer cage vertices that HSR associates with visible
render-mesh faces.


**Value:** 9

### HSRInner

Highlights inner cage vertices that Hidden Surface Removal (HSR)
classifies as occluded by the clothing layer above, drawn at the previous
layer's outer-cage positions.


**Value:** 10

### HSRInnerReverse

Highlights inner cage vertices that HSR classifies as visible (not
occluded), the complement of [WrapLayerDebugMode.HSRInner](WrapLayerDebugMode.md).


**Value:** 11

### LayerCageFittedToBase

Renders the layer's outer cage at positions from fitting it to the base
body mesh (rest pose), shown as spheres and wireframe edges.


**Value:** 12

### LayerCageFittedToPrev

Renders the layer's outer cage at positions from fitting it to the
previous layer's deformed shape, shown as spheres and wireframe edges.


**Value:** 13

### PreWrapDeformerOuterCage

Draws each outer cage vertex that moved during deformation as a sphere at
its pre-deformation position connected by a line to its post-deformation
position.


**Value:** 14

### SkinningTransfer

Visualizes per-vertex skinning weight transfer for the layer mesh, drawing
lines from each mesh vertex to its influencing skeleton joints.


**Value:** 15

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
