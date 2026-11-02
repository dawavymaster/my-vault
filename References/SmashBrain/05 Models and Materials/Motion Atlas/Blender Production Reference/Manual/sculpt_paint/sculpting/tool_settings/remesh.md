---
title: "Remesh"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/sculpting/tool_settings/remesh.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/tool_settings/remesh.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/tool_settings/remesh.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Remesh

Section anchor. ^rst-02639231bf1e4ff4

**UI reference**
:Mode:      Sculpt Mode
:Header:    **Tool Settings → Remesh**
:Panel:     **Sidebar → Tool → Remesh**
:Shortcut:  **Ctrl-R**
For a general explanation to remeshing, visit the [Introduction](../introduction/adaptive.md).

**Voxel Size **R****
The resolution or the amount of detail the remeshed mesh will have.
The value is used to define the size, in object space, of the [Voxel](../../../glossary/index.md#^rst-da3e71d13a500f68).
These voxels are assembled around the mesh and are used to determine the new geometry.
For example a value of 0.5m will create topological patches that are about 0.5m
(assuming *Preserve Volume* is enabled).
Lower values preserve finer details but will result in a mesh with a much more dense topology.

The voxel size also be adjusted from the 3D Viewport using **R**.
Using the shortcut displays an interactive grid overlay showing the resulting voxel size.
Moving the mouse closer to center of the grid decreases the voxel size
while moving away from the center increase the voxel size.
Holding **Shift** increases the precision; adjusting the voxel size in small increments.

**Sample Voxel Size**
Used to adjust the *Voxel Size* by picking an area of the mesh
to match the denseness of polygons after the remesh operation.

**Adaptivity**
Reduces the final face count by simplifying geometry where detail is not needed.
This introduce triangulation to faces that do not need as much detail.
Note, an *Adaptivity* value greater than zero disables *Fix Poles*.

**Fix Poles**
Tries to produce less [poles](../../../glossary/index.md#^rst-bcc0477a2d5fcc46) at the cost of some performance to produce a better topological flow.

**Preserve**
**Volume**
Tells the algorithm to try to preserve the original volume of the mesh.
Enabling this could make the operator slower depending on the complexity of the mesh.
**Paint Mask**
Reprojects the [paint mask](../editing/mask.md#^rst-5bb4aa651638113b) onto the new mesh.
**Face Sets**
Reprojects [Face Sets](../editing/face_sets.md#^rst-576df2af6857dab4) onto the new mesh.
**Color Attributes**
Reprojects the [Color Attributes](../../../modeling/meshes/properties/object_data.md#^rst-904ff75ba84da61f) onto the
new mesh.

**Voxel Remesh**
Performs the remeshing operation to create a new manifold mesh based on the volume of the current mesh.
Performing this will lose all mesh object data layers associated with the original mesh.

**See also**
[Remesh modifier](../../../modeling/modifiers/generate/remesh.md)
## Known Limitations

Section anchor. ^rst-b5a6d7045e22f026

- Remeshing only works on the original mesh data and
ignores generated geometry from modifiers, shape keys, rigging, etc.
- Remeshing will not work with the [Multiresolution Modifier](../../../modeling/modifiers/generate/multiresolution.md).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/tool_settings/remesh.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/sculpting/tool_settings/remesh.html)
