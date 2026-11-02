---
title: "Line Art"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: scene_layout/object/properties/line_art.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/properties/line_art.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/properties/line_art.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ObjectLineArt`. ^rst-a60c8490c4b2bdac

# Line Art

Section anchor. ^rst-afa28b0a8406ce95

**UI reference**
:Mode:      Object Mode
:Panel:     **Properties → Object Properties → Line Art**
The *Line Art* panel is used to enable extra display options for customizing
Line Art rendering for a specific object.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/scene-layout_object_properties_line-art_panel.png).
Line Art panel.

Reference anchor: `bpy.types.ObjectLineArt.usage`. ^rst-257180f32ea5f49a

**Usage**
How the object is loaded into Line Art.
This property overrides the parent collection's [scene_layout-collections-line-art](../../collections/collections.md#^rst-ba2c0882bb8690e0) usage.

**:Inherit:**
No special loading strategy for Line Art.
Loading of the object is controlled by parent collection's Line Art settings.
**:Include:**
Force include the object into Line Art calculation
even if its parent collection specifies otherwise.
**:Intersection Only:**
The object will only produce intersection lines in the scene and its own geometry stays invisible.
**:Occlusion Only:**
The object will only cause occlusion to existing feature lines and its geometry stays invisible.
**:Exclude:**
The object will not be loaded into Line Art at all.
**:No Intersection:**
The object will not generate intersection lines on itself or with other objects in scene.
- :Force Intersection: Generate intersection lines even with objects that disabled intersection.

Reference anchor: `bpy.types.ObjectLineArt.use_crease_override`. ^rst-55a52b18fddd2c72

**Override Crease**
Allows the object to have a different crease value than the global one set in the Line Art modifier.

Reference anchor: `bpy.types.ObjectLineArt.crease_threshold`. ^rst-180310d50a1e7de0

**Crease**
Override crease value for the object.

Reference anchor: `bpy.types.ObjectLineArt.use_intersection_priority_override`. ^rst-a456120a07776b10

Reference anchor: `bpy.types.ObjectLineArt.intersection_priority`. ^rst-46bbe937e499ab47

**Intersection Priority**
Assigns an intersection priority value for this object.
The intersection line will be included into the object with the higher intersection priority value.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/properties/line_art.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/scene_layout/object/properties/line_art.html)
