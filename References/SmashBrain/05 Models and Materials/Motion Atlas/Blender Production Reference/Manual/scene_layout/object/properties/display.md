---
title: "Viewport Display"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: scene_layout/object/properties/display.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/properties/display.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/properties/display.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Viewport Display

Section anchor. ^rst-5788e2aea623418d

**UI reference**
:Mode:      Object Mode
:Panel:     **Properties → Object Properties → Viewport Display**
This panel lets you configure display options for the 3D Viewport.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/scene-layout_object_properties_display_panel.png).
Viewport Display panel.

Reference anchor: `bpy.types.Object.show`. ^rst-fa5331ac889f2739

**Show**
**Name**
Displays the object's name in the 3D Viewport.
**Axes**
Displays an object similar to an empty that shows the object's orientation.
**Wireframe**
Displays the object's wireframe on top of the solid display.
**All Edges**
Displays all wireframe edges. This overrides the
[wireframe threshold](../../../editors/3dview/display/overlays.md#^rst-43236b88df51bba2)
that you can set in the 3D Viewport's overlay settings.

Reference anchor: `bpy.types.Object.show_texture_space`. ^rst-8433d77587dea019

**Texture Space**
Displays the object's [Texture Space](../../../glossary/index.md#^rst-432f370f7f1bb769) in the 3D Viewport..
The texture space overlay can be disabled for all objects using the
[Extras Overlay](../../../editors/3dview/display/overlays.md#^rst-50f94059fb805db8).
**Shadow**
Allows the object to cast shadows in the viewport.

Reference anchor: `bpy.types.Object.show_in_front`. ^rst-513218978868626f

**In Front**
Makes the object display in front of others. Unsupported for instanced objects.
Limited support in the *Material Preview* and *Rendered* shading modes
(works for e.g. armatures, but not for meshes).

Reference anchor: `bpy.types.Object.display_type`. ^rst-5ff8baf67d80d510

**Display As**
Lets you display the object with less detail, going from removing the textures to
only showing a bounding box. This can be useful if you have a high-poly object
that is slowing down the viewport.

Reference anchor: `bpy.types.Object.color`. ^rst-d0c6d9585248bf93

**Color**
The object's color in the *Wireframe* and *Solid* viewport shading modes.
Used when the viewport's [(Wire) Color](../../../editors/3dview/display/shading.md#^rst-693838ddbd41beb2)
shading option is set to *Object*.

Reference anchor: `bpy.types.Object.show_bounds`. ^rst-1d1de93554d59462

Reference anchor: `bpy.types.Object.display_bounds_type`. ^rst-16a9692008901fbf

**Bounds**
Displays a bounding shape around an object. You can choose between different
primitive shapes that might be closer to what the original object looks like.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/properties/display.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/scene_layout/object/properties/display.html)
