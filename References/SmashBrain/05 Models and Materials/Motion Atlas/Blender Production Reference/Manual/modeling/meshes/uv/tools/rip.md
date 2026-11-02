---
title: "Rip Region"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/uv/tools/rip.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/uv/tools/rip.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/uv/tools/rip.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.uv.rip`. ^rst-9e8326718759d93d

# Rip Region

Section anchor. ^rst-b5764c64a6ad7162

**UI reference**
:Tool:      **Toolbar → Rip Region**
The *Rip Region* tool interactively separates selected UV elements
(vertices, edges, or faces) from connected components, creating a "rip" in the UV map.
After the separation, the selection can be moved in the direction of the mouse
pointer, allowing the detached elements to be repositioned interactively.

This is useful for isolating UV islands or unwrapping overlapping elements
without affecting surrounding geometry.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_uv_tools_rip_before.png).
Before.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_uv_tools_rip_after.png).
After.

**Note**
The *Rip Region* tool is not compatible with
[Sync Selection](../../../../editors/uv/selecting.md#^rst-6bbc1ecc6e73a915).
To use this tool, make sure Sync Selection is disabled in the UV Editor.

**See also**
- [Rip Move UV Operator](../editing.md#^rst-46dd0e71ae6e9aaa) -- operator version of the rip operator.
- Mesh editing [Rip](../../editing/vertex/rip_vertices.md#^rst-882e364f15e72514) -- Similar functionality for mesh editing in the 3D Viewport.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/uv/tools/rip.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/uv/tools/rip.html)
