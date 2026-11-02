---
title: "Remesh Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/modifiers/generate/remesh.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/remesh.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/remesh.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Modeling Modifiers; Remesh Modifier
Reference anchor: `bpy.types.RemeshModifier`. ^rst-4c330449b05c0f11

# Remesh Modifier

Section anchor. ^rst-864117313f29cdf7

The *Remesh* modifier is a tool for generating new mesh topology.
The output follows the surface curvature of the input, but its topology contains only quads.

## Options

Section anchor. ^rst-616c905428bb9eb8

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_remesh_panel.png).
> Figure option: :align: right
> Figure option: :width: 300px
The Remesh modifier.

**Mode**
There are three basic modes available in the *Remesh* modifier.
The output topology is almost identical between the three modes, what changes is the smoothing.

**Blocks**
There is no smoothing at all.
**Smooth**
Output a smooth surface.
**Sharp**
Similar to *Smooth*, but preserves sharp edges and corners.

**Sharpness**
Higher values produce edges more similar to the input, while lower values filter out noise.
**Voxel**
Uses an OpenVDB to generate a new manifold mesh from the current geometry
while trying to preserve the mesh's original volume.

**Adaptivity**
Reduces the final face count by simplifying geometry where detail is not needed.
This introduces triangulation to faces that do not need as much detail.
**Smooth Shading**
Outputs faces with [Smooth Shading](../../../scene_layout/object/editing/shading.md#^rst-00db34d9826fe1c6) instead of flat shading.

**Octree Depth**
Sets the resolution of the output. Low values will generate larger faces relative to the input,
higher values will generate a denser output.

**Scale**
The result can be tweaked further by this, lower values effectively decrease the output resolution.

**Remove Disconnected**
Filter out small disconnected pieces of the output.

Thin parts of the input mesh can become loose, and generate small isolated bits of mesh.
This option will remove those.

**Threshold**
Use this to control how small a disconnected component must be to be removed.

**Smooth Shading**
Output faces with smooth shading rather than flat shading.
The smooth/flat shading of the input faces is not preserved.

**Note**
The input mesh should have some thickness to it. If the input is completely flat,
add a [Solidify Modifier](solidify.md) above the *Remesh* one.

## Examples

Section anchor. ^rst-6f29f085c21199f2

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_remesh_example-none.png).
> Figure option: :width: 320px
Unmodified mesh.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_remesh_example-blocks-depth-3.png).
> Figure option: :width: 320px
Blocks mode with Octree Depth 3.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_remesh_example-smooth-depth-3.png).
> Figure option: :width: 320px
Smooth mode with Octree Depth 3.

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_remesh_example-sharp-depth-2.png).
> Figure option: :width: 320px
Sharp mode with Octree Depth 2.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_remesh_example-sharp-depth-3.png).
> Figure option: :width: 320px
Sharp mode with Octree Depth 3.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_remesh_example-sharp-depth-4.png).
> Figure option: :width: 320px
Sharp mode with Octree Depth 4.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_remesh_example-text-topology.png).
> Figure option: :width: 520px
The Remesh Modifier applied to a text to improve its topology.

[Animated Example ](https://www.youtube.com/watch?v=Mh-gUnS2c0Y)

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/remesh.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/modifiers/generate/remesh.html)
