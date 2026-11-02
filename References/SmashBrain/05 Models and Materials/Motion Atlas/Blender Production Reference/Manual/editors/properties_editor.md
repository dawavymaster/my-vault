---
title: "Properties Editor"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/properties_editor.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/properties_editor.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/properties_editor.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

**Source index terms:** Editors; Properties
Reference anchor: `bpy.types.SpaceProperties`. ^rst-24db9872decb2f91

# Properties Editor

Section anchor. ^rst-b075d985b537e1a5

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_properties-editor_interface.png).
> Figure option: :align: right
The Properties editor.

The Properties editor displays settings for the active scene, object, material, and other data types.
It provides access to a wide range of context-sensitive properties used throughout Blender.

## Navigation Bar

Section anchor. ^rst-241fa027f03a3fb8

Properties are grouped into tabs, shown as a vertical list of icons in the Navigation Bar region of the editor.

The Navigation Bar can be flipped to the left or right of the editor by **RMB** on the region and selecting
**Navigation Bar → Flip to Left/Right**.

To hide the Navigation Bar, **RMB** on the region and select **Navigation Bar → Hide**.
Use the region toggle icon as described in [bpy.ops.screen.region_blend](../interface/window_system/regions.md#^rst-317952fe2384a911).

Reference anchor: `properties-tool-tab`. ^rst-92e8a511169c6e47

### Active Tool and Workspace Settings

Section anchor. ^rst-4708330efe4e42c4

This first tab contains settings for the active [tool](3dview/toolbar/index.md) (in the 3D Viewport)
and the current [workspace](../interface/window_system/workspaces.md).

### Scene

Section anchor. ^rst-936a5b982b112583

Tabs related to the active scene:

Reference anchor: `properties-render-tab`. ^rst-1d67f109258285d2

- Render: [EEVEE](../render/eevee/index.md),
[Cycles](../render/cycles/render_settings/index.md), or
[Workbench](../render/workbench/index.md) settings.
- [Output](../render/output/index.md)
- [View Layer](../render/layers/index.md)
- [Scene](../scene_layout/scene/properties.md)
- [World](../render/lights/world.md)

### Collection

Section anchor. ^rst-eaa21b12d58eccd3

Settings for the active [Collection](../scene_layout/collections/collections.md#^rst-1be02fbac90ce686).

Reference anchor: `properties-data-tabs`. ^rst-58e54b575b5b5137

### Object

Section anchor. ^rst-d50d76e8f3c4c6fb

Tabs related to the active object. Some are only shown for certain object types.

- [Object](../scene_layout/object/properties/index.md)
- [Modifiers](../modeling/modifiers/index.md) (or [Grease Pencil Modifiers](../grease_pencil/modifiers/index.md))
- [Effects](../grease_pencil/visual_effects/index.md)
- [Particles](../physics/particles/index.md)
- [Physics](../physics/index.md)
- [Object Constraints](../animation/constraints/index.md)

### Object Data

Section anchor. ^rst-60deb36325d9be8b

The *Object Data* tab name remains constant, but its icon changes depending on the object type.

### Geometry Objects
- [Mesh](../modeling/meshes/properties/object_data.md)
- [Curve](../modeling/curves/properties/index.md)
- [Surface](../modeling/surfaces/properties/index.md)
- [Text](../modeling/texts/properties.md)
- [Metaball](../modeling/metas/properties.md)
- [Grease Pencil](../grease_pencil/properties/index.md)

### Rigging and Deformation Objects
- [Armature](../animation/armatures/properties/index.md)

- [Bone](../animation/armatures/bones/properties/index.md)
- [Bone Constraints](../animation/armatures/posing/bone_constraints/index.md)

- [Lattice](../animation/lattice.md)

### Other Object Types
- [Empty](../modeling/empties.md)
- [Speaker](../render/output/audio/speaker.md)
- [Camera](../render/cameras.md)
- [Light](../render/lights/light_object.md)
- [Light Probe](../render/eevee/light_probes/index.md)

### Object Shading

Section anchor. ^rst-575faebccd84fac2

Tabs related to an object's visual appearance. Shown only when relevant.

- [Material](../render/materials/index.md)
- [Texture](../render/materials/legacy_textures/index.md)

### Strips

Section anchor. ^rst-85de33cc48ca60c4

Tabs related to video editing strips. Shown only when relevant.

- [Strip Modifiers](../video_editing/edit/montage/modifiers/index.md)
- [Strip Properties](../video_editing/edit/montage/strips/strip_properties.md)

Reference anchor: `bpy.types.SpaceProperties.show_properties`. ^rst-67c815f0529ebb23

### Visible Tabs

Section anchor. ^rst-55becee006fe845d

Allows hiding specific tabs in the Properties editor.

This is especially useful for tailoring the editor to specific workflows. For example:
- In the *Video Editing* workspace, you may hide object and shading tabs to reduce clutter.
- In the *Modeling* workspace, you may hide strip-related tabs that are not relevant.

Hidden tabs can be restored at any time using this filter list.

## Header

Section anchor. ^rst-44041a879843b2f8

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_properties-editor_top.png).
The header of the Properties editor.

Reference anchor: `bpy.types.SpaceProperties.search_filter`. ^rst-c0aa631424d93408

**Display Filter **Ctrl-F****
Use this to search for properties by name. Matching properties remain visible; others are grayed out.
The editor also highlights the first match and switches to the relevant tab automatically.

Start a search with **Ctrl-F**, and clear it with **Alt-F**.

**Data Context Path**
Displays the name and icon of the current data-block (e.g. Object, Material, Scene), along with its hierarchical
path within the data structure.
Example: *Cube* (Object) --> *Mesh* --> *Material*

Reference anchor: `bpy.ops.buttons.toggle_pin`. ^rst-8873e745c34443c6

**Toggle Pin ID**
Click the pin icon to lock the editor to the current data-block, preventing it from changing when the selection
updates. Click again to unlock and return to context-based display.

### Options

Section anchor. ^rst-0e94778547534d89

These options are accessible from the **Options** popover in the top-right corner of the editor.

Reference anchor: `bpy.types.SpaceProperties.outliner_sync`. ^rst-2158f6c46ffc1143

**Sync with Outliner**
Controls whether clicking icons in the [Outliner](outliner/introduction.md) changes the active tab.

- :Always: Always follow the clicked Outliner icon.
- :Never: Ignore Outliner interaction.
- :Auto: Only follow when the Properties editor shares a border with the Outliner.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/properties_editor.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/properties_editor.html)
