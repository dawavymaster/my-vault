---
title: "Tool Settings"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: scene_layout/object/tools/tool_settings.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/tools/tool_settings.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/tools/tool_settings.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Tool Settings

Section anchor. ^rst-0232aef2240cd447

## Options

Section anchor. ^rst-3ed6151c8292a2e9

**UI reference**
:Mode:      Object Mode and Pose Mode
:Header:    **Sidebar → Tool → Options**
### Transform

Section anchor. ^rst-26c3bafd7155f974

Reference anchor: `bpy.types.ToolSettings.use_transform_data_origin`. ^rst-8ecfcea962d49085

Reference anchor: `bpy.types.ToolSettings.use_transform_pivot_point_align`. ^rst-0b22d1736cfbfab3

**Affect Only**
**Origins **Ctrl-Period****
Directly transforms the object's [origin](../origin.md).
This only works for objects with data which can be transformed;
i.e. it will not work on object lights.

When enabled, the object axes are displayed.

Take care using this option since it transforms the object-data which may cause linked
duplicates to be moved unintentionally.

**Hint**
Changing the object location and the object-data may impact
modifiers, constraints and keyframe animation.

If you are only temporarily setting the pivot point,
use the [3D cursor](../../../editors/3dview/3d_cursor.md#^rst-e589de44ed7fb782) instead.

**Locations**
Changes the position of the object's origin relative to another point during transformation.
In other words, the pivot point and the origin cannot share the same location.
This will not affect the object local transforms, just its position in world space.

In the examples below, a comparison of the scaling and rotation of objects,
when *Location* is enabled (middle) and disabled (right).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/scene-layout_object_tools_tool-settings_rotate.png).
Rotation example.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/scene-layout_object_tools_tool-settings_scale.png).
Scaling example.

**Parents**
Transforms [Parent Objects](../editing/parent.md)
while leaving their children objects unaffected.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/tools/tool_settings.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/scene_layout/object/tools/tool_settings.html)
