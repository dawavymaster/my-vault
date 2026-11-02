---
title: "Subdivision Surface Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/modifiers/generate/subdivision_surface.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/subdivision_surface.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/subdivision_surface.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Modeling Modifiers; Subdivision Surface Modifier
Reference anchor: `bpy.types.SubsurfModifier`. ^rst-40b0f18ae8d5b9f4

# Subdivision Surface Modifier

Section anchor. ^rst-0287f2e07cf40d73

The *Subdivision Surface* modifier (often shortened as slang to "Subdiv" or "Subsurf")
is used to split the faces of a mesh into smaller faces, giving it a smooth appearance.
It enables you to create complex smooth surfaces while modeling simple, low-vertex meshes.
It avoids the need to save and maintain huge amounts of data,
and gives a smooth "organic" look to the object.

As with any modifier, order of execution (position in the [modifier stack](../introduction.md#^rst-24542c819fd65d05))
has an important bearing on the results.

Keep in mind that this is a different operation than its companion,
[Smooth Shading](../../meshes/editing/mesh/shading.md#^rst-74b892870cd61c22).
You can see the difference between the two in the grid image below.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_subdivision-surface_grid.png).
Subdivision levels 0 to 3, without and with Smooth Shading.

**Tip**
The *Subdivision Surface* modifier does not allow you to edit the new subdivided geometry without applying it,
but the [Multiresolution](multiresolution.md) modifier does (in Sculpt Mode).

**Note**
This modifier uses
the [OpenSubdiv library ](https://opensubdiv.org/docs/intro.html) as a backend.

## Options

Section anchor. ^rst-574fa9b6f10f5212

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_subdivision-surface_panel.png).
> Figure option: :align: right
> Figure option: :width: 300px
The Subdivision Surface modifier.

**Catmull-Clark**
Subdivides and smooths the surfaces to create a more pleasant looking mesh.
According to its [Wikipedia page ](https://en.wikipedia.org/wiki/Catmull%E2%80%93Clark_subdivision_surface),
the "arbitrary-looking formula was chosen by Catmull and Clark based on the aesthetic appearance of
the resulting surfaces rather than on a mathematical derivation."
**Simple**
Only subdivides the surfaces, this often does not provide any smoothing
unless the surface is [non-coplanar](../../../glossary/index.md#^rst-23600a4d2229562e)
(the same as the [Subdivide](../../meshes/editing/edge/subdivide.md#^rst-50d09b97eab16b74) operator, in Edit Mode).
To work around this behavior for non-coplanar geometry,
[triangulate](triangulate.md) to ensure all geometry is coplanar.

Simple mode can be used, for example, to increase the base mesh resolution when using displacement maps.

**Levels Viewport, Render**
The number of subdivision levels shown in the 3D Viewport or the final render.

**Warning**
Higher levels of subdivisions results in more vertices, which means higher memory consumption
(both system RAM, and video memory for display).
This can cause Blender to hang or crash if not enough memory is available.

**Tip**
The right combination of these settings will allow you to keep a fast and lightweight approximation of
your model when interacting with it in the 3D Viewport, but use a higher quality version when rendering.

Be careful not to set the *Viewport* subdivisions higher than the *Render* subdivisions,
this would mean that the quality in the 3D Viewport will be higher than the rendered.

**Optimal Display**
When rendering the wireframe of this object, the wires of the new subdivided edges will be skipped
(only displays the edges of the original geometry).

### Advanced

Section anchor. ^rst-f5fbb379325f4a87

**Use Limit Surface**
Places vertices at the surface that would be produced with infinite
levels of subdivision (smoothest possible shape).

**Quality**
When *Use Limit Surface* is enabled this property controls
how precisely vertices are positioned on the limit surface
(relatively to their theoretical position of an infinitely subdivided mesh).
It can be lowered to get a better performance.

Using higher values does not necessarily mean real improvement in quality,
ideal results might be reached well before the maximum *Quality* value.

**Note**
This value can affect the accuracy of [Edge Creases](subdivision_surface.md#^rst-ebe3ea9d3affa54c);
using a higher *Quality* value will allow for a wider range of crease values to work accurately.

**UV Smooth**
Controls how subdivision smoothing is applied to UVs.

- :None: UVs remain unchanged.
- :Keep Corners: UV islands are smoothed, but their boundary remain unchanged.
**:Keep Corners, Junctions:**
UVs are smoothed, corners on discontinuous boundary and junctions of three or more regions are kept sharp.
**:Keep Corners, Junctions, Concave:**
UVs are smoothed, corners on discontinuous boundary,
junctions of three or more regions and darts and concave corners are kept sharp.
- :Keep Boundaries: UVs are smoothed, boundaries are kept sharp.
- :All: UVs and their boundaries are smoothed.

**Boundary Smooth**
Controls how open boundaries (and corners) are smoothed.

- :All: Smooth boundaries, including corners.
- :Keep Corners: Smooth boundaries, but corners are kept sharp.

**Use Creases**
Use the [modifiers-generate-subsurf-creases](subdivision_surface.md#^rst-ebe3ea9d3affa54c) values stored in edges to control how smooth they are made.

**Use Custom Normals**
Interpolates existing [modeling_meshes_normals_custom](../../meshes/structure.md#^rst-16b24155fe7ed35b) of the resulting mesh.
Otherwise, new faces will have the overall normal orientation of that original face.

Reference anchor: `modifiers-generate-subsurf-adaptive-subdivision`. ^rst-475464a8abd7ccbf

## Adaptive Subdivision

Section anchor. ^rst-782ff902c2326c43

**Cycles Only**

**Adaptive Subdivision**
Subdivide objects based on their distance to the camera, automatically adding more or less
detail. Particularly useful for fine displacement detail.

**Adaptive Space**
**:Pixel:**
Subdivide polygons to reach a specified pixel size on screen.
**:Object:**
Subdivide to reach a specified edge length in object space. This is required to use
adaptive subdivision for instanced meshes.

**Pixel Size**
Target polygon pixel size for adaptive subdivision.

**Edge Length**
Target object space edge length.

### Limitations

Section anchor. ^rst-6f8e9629f3e9b197

- Multi-view renders can have some inconsistencies between views.
- Instancing does not work well with Pixel space subdivision. Subdivision will be
based on the original object position relative to the camera, and it is recommended
to use Object space instead.

## Keyboard Shortcuts

Section anchor. ^rst-cbaa92d457799a5e

To quickly add a *Subdivision Surface* modifier to one or more objects, select the object(s) and press **Ctrl-1**.
That will add a Subdivision Surface modifier with *Viewport* subdivisions set to 1.
You can use other numbers too, such as **Ctrl-2**, **Ctrl-3**, etc,
to add a modifier with that number of subdivisions.
Adding a *Subdivision Surface* modifier in this fashion will not modify the *Render* subdivisions.

If an object already has a *Subdivision Surface* modifier,
doing this will simply change its subdivision level instead of adding another modifier.

## Control

Section anchor. ^rst-f3b5fede89893b89

Catmull-Clark subdivision rounds off edges, and often this is not what you want.
There are several solutions that allow you to control the subdivision.

Reference anchor: `modifiers-generate-subsurf-creases`. ^rst-ebe3ea9d3affa54c

### Weighted Edge Creases

Section anchor. ^rst-cd6bd1337cf6906f

Weighted edge creases for subdivision surfaces allows you to change the way
the *Subdivision Surface* modifier subdivides the geometry to give the edges a smooth or sharp appearance.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_subdivision-surface_withcrease.png).
A subdivided cube with creased edges.

The crease weight of selected edges can be changed in the *Transform* panel, Sidebar of the 3D Viewport.
The scale-like dedicated tool **Shift-E** can also be used to adjust the crease weight.
A higher value makes the edge "stronger" and more resistant to the smoothing effect of subdivision surfaces.

### Edge Loops

Section anchor. ^rst-ead180051263a0be

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_subdivision-surface_cube-with-edge-loops.png).
Subdivision Level 2 cube, the same with an extra Edge Loop, and the same with six extra Edge Loops.

The *Subdivision Surface* modifier demonstrates why good, clean topology is so important.
As you can see in the figure, it has a drastic effect on a default cube.
Until you add in additional loops (with e.g. [Loop Cut and Slide](../../meshes/editing/edge/loopcut_slide.md#^rst-fe891f15c05b147a)),
the shape is almost unrecognizable as a cube.

A mesh with deliberate topology has good placement of edge loops, which allow the placement of more loops
(or their removal) to control the sharpness/smoothness of the resultant mesh.

## Known Limitations

Section anchor. ^rst-72b61867d7427dfc

### Non-Contiguous Normals

Section anchor. ^rst-4232e144246ed2ae

Abrupt normal changes will prevent portions of the mesh from producing a smooth subdivision.
Instead, these portions with non-contiguous normals will be subdivided using the "Simple" subdivision method.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_subdivision-surface_normal-orientation-1.png).
> Figure option: :width: 320px
Comparison of good normals and bad normals.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_subdivision-surface_normal-orientation-2.png).
> Figure option: :width: 320px
Side view of image on the left.

A quick way to fix this is to [Recalculate Normals](../../meshes/editing/mesh/normals.md).
If this does not work you may have to [manually flip the normals](../../meshes/editing/mesh/normals.md).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/subdivision_surface.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/modifiers/generate/subdivision_surface.html)
