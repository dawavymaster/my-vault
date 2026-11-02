---
title: "Shader Editor"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/shader_editor.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/shader_editor.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/shader_editor.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

**Source index terms:** Editors; Shader Editor
# Shader Editor

Section anchor. ^rst-36a0c89fcffee146

The Shader Editor is used to edit materials which are used for [rendering](../render/index.md).
Materials used by Cycles and EEVEE are defined using a node tree.
Therefore, the main window of the Shader editor is a [node editor](../interface/controls/nodes/index.md).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_shader-editor_main.png).
Shader Editor with the default material node tree.

A list of all [shader nodes](../render/shader_nodes/index.md) is available in the rendering section.

## Header

Section anchor. ^rst-71774594b8dd99dd

Reference anchor: `bpy.types.SpaceNodeEditor.shader_type`. ^rst-adb900ea6dee8a77

**Shader Type**
The type of data whose shader nodes are being edited:

**:Object:**
Edit shader nodes for the active object's [Material](../render/materials/index.md).
**:World:**
Edit shader nodes for the [World background](../render/lights/world.md).
**:Line Style:**
Edit shader nodes for Freestyle [Line Styles](../render/freestyle/view_layer/line_style/index.md)

**Use Nodes **Line Style****
Use shader nodes to define the texture for the freestyle line style.

**Slot**
The *Slot* menu can be used to select
the active [material slot](../render/materials/assignment.md#^rst-4e7d3faf2c55032c) on the active object.
The material selector to the right of it can change the material that is in the selected slot.
**[icon omitted: unpinned] / [icon omitted: pinned] Pinned**
Keeps the current material selection visible in the Shader editor
even when another object or material is selected elsewhere.

## Sidebar

Section anchor. ^rst-49aa2891f70f7932

### Options

Section anchor. ^rst-ed58d13783a661b2

The Options panel in the Sidebar region contains the same [settings](../render/materials/settings.md)
that are also available in the Material tab in the Properties.
They differ depending on the selected render engine.
The settings are duplicated to make it possible to edit the entire material from the Shader editor.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/shader_editor.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/shader_editor.html)
