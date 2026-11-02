---
title: "UVs & Texture Space"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/uv/uv_texture_spaces.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/uv/uv_texture_spaces.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/uv/uv_texture_spaces.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# UVs & Texture Space

Section anchor. ^rst-bf90bec675a534e2

Reference anchor: `uv-maps-panel`. ^rst-0192a80ca8874779

## UV Maps

Section anchor. ^rst-a04dd46b46f2b058

**UI reference**
:Mode:      All Modes
:Panel:     **Properties → Data → UV Maps**
If you have a mesh object selected, you'll find its UV maps in the Data tab of the
[Properties editor](../../../editors/properties_editor.md). After selecting a map,
you can view and edit it in the [UV editor](../../../editors/uv/introduction.md).

One mesh can have multiple UV maps (e.g. one map per texture), although it's
also possible to reuse a UV map for multiple textures.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_uv_uv-texture-spaces_uv-maps.png).
The UV Maps panel in the Data tab.

Reference anchor: `bpy.types.MeshUVLoopLayer.active_render`. ^rst-8ee1c0372bfd36da

**[icon omitted: restrict_render_off]/[icon omitted: restrict_render_on] Active Render**
Marks the UV map as the default one for rendering. The *Active Render* UV map is used for:

  - The [UV Pass](../../../render/layers/passes.md#^rst-96c95654bd25fe5c) for compositing
  - The [Texture Coordinate Node](../../../render/shader_nodes/input/texture_coordinate.md) for material shading.
  - The [UV Map Node](../../../render/shader_nodes/input/uv_map.md) for material shading when no UV map is specified.

**[icon omitted: add] Add UV Map**
Duplicates the selected UV map, or creates a new one if the list is empty.

**[icon omitted: remove] Remove UV Map**
Removes the selected UV map.

Reference anchor: `properties-texture-space`. ^rst-33edc8427b63cd90

## Texture Space

Section anchor. ^rst-61ce68409905555c

**UI reference**
:Mode:      All Modes
:Panel:     **Properties → Data → Texture Space**
This panel lets you configure the object's [Texture Space](../../../glossary/index.md#^rst-432f370f7f1bb769), which is a 3D box
used for generating texture coordinates without the use of a UV map.
You can visualize the texture space using the option in the
[Viewport Display](../../../scene_layout/object/properties/display.md) panel.

Reference anchor: `bpy.types.Mesh.texture_mesh`. ^rst-3e2e3f735de6abbc

**Texture Mesh **Mesh objects****
Use another mesh for texture indices. The vertices of the two objects must be perfectly aligned
or the UV map will be distorted.

Reference anchor: `bpy.types.Mesh.use_auto_texspace`. ^rst-5bb0e0d625e90b7b

**Auto Texture Space**
Calculates the texture space automatically.

Reference anchor: `bpy.types.Mesh.texspace_location`. ^rst-11f7163920b37809

Reference anchor: `bpy.types.Mesh.texspace_size`. ^rst-22d489fe77465e59

**Location X, Y, Z, Size X, Y, Z**
Lets you define the texture space manually, relative to the object.
Note that you can also edit it in the 3D Viewport -- see [Editing](uv_texture_spaces.md#^rst-c36ef7d97723a950) below.

Reference anchor: `bpy.ops.curve.match_texture_space`. ^rst-1939ed26b821d5df

**Match Texture Space **Curve objects****
Modifies the *Location* and *Size* to match the object's bounding box.
This disables Auto Texture Space.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/uv/uv_texture_spaces.rst#L82).

Reference anchor: `properties-texture-space-editing`. ^rst-df3916a319137f0b

### Editing

Section anchor. ^rst-c36ef7d97723a950

**UI reference**
:Mode:      Object Mode
:Menu:      **Object → Transform → Move/Scale Texture Space**
Click one of these menu items, then move the mouse to adjust the texture space
and press **LMB** to confirm. While transforming, you can use keyboard shortcuts to lock
certain axes; see the status bar.

### Accessing

Section anchor. ^rst-791e07c11d251a5f

When setting up a material shader, you can use the *Generated* output of the
[Texture Coordinate Node](../../../render/shader_nodes/input/texture_coordinate.md) to read the 3D coordinate
inside the object's texture space. You can then pass this coordinate to a texture
node.

**Tip**
Texture spaces do not have rotation support. You can use a
[Mapping Node](../../../render/shader_nodes/utilities/vector/mapping.md) to manually rotate the coordinate
in the material shader instead.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/uv/uv_texture_spaces.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/uv/uv_texture_spaces.html)
