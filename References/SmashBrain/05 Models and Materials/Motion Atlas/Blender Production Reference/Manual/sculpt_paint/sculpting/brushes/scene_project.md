---
title: "Scene Project"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/sculpting/brushes/scene_project.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/scene_project.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/scene_project.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Scene Project

Section anchor. ^rst-66531e91d6677ecc

**UI reference**
:Mode:      Sculpt Mode
:Brush:     **Sidebar → Tool → Brush Settings → Advanced → Brush Type**
Projects vertices of the active object onto other visible meshes in the scene.

This provides more flexible and localized control than the
[Shrinkwrap modifier](../../../modeling/modifiers/deform/shrinkwrap.md),
making it useful for manually conforming geometry to a target surface.

The brush projects geometry during the stroke, allowing surfaces to be
adjusted interactively while sculpting.

## Brush Settings

Section anchor. ^rst-8b6b446c228632c5

### General

Section anchor. ^rst-c2b9176e4dba2a3b

**Note**
More info at [sculpt-tool-settings-brush-settings-general](../../brush/brush_settings.md#^rst-f0f8d6600579aa33) brush settings
and on [sculpt-tool-settings-brush-settings-advanced](../../brush/brush_settings.md#^rst-31bebe4473bf7f9f) brush settings.

### Unique

Section anchor. ^rst-f5a999a66f9777f9

Reference anchor: `bpy.types.Brush.project_ray_direction_type`. ^rst-a5ef4f0bca2599bd

**Ray Direction **Ctrl****
Direction used when projecting vertices onto scene geometry.

- :View Normal: Projects vertices along the view direction.
- :Plane Normal: Projects vertices along the brush plane normal.

Reference anchor: `bpy.types.Brush.minimum_distance`. ^rst-901195b7a0d6961c

**Minimum Distance**
Minimum distance maintained between the sculpted surface and the
target geometry after projection.

Reference anchor: `bpy.types.Brush.use_bidirectional`. ^rst-cf669a02a66c059d

**Bidirectional**
Projects vertices both along the projection direction and its inverse,
using the closest valid intersection.

This can help when sculpting around thin or double-sided geometry.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/scene_project.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/sculpting/brushes/scene_project.html)
