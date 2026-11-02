---
title: "Object Info Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/input/object_info.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/object_info.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/object_info.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeObjectInfo`. ^rst-d5e6601403cc3b49

# Object Info Node

Section anchor. ^rst-c613b758273a4a4a

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeObjectInfo.webp).
> Figure option: :align: right
> Figure option: :alt: Object Info Node.
The *Object Info* node gives information about the object instance.
This can be useful to give some variation to a single material assigned to multiple instances,
either manually controlled through the object index, based on the object location,
or randomized for each instance. For example a Noise texture can give random colors or a Color
Ramp can give a range of colors to be randomly picked from.

## Inputs

Section anchor. ^rst-91a080332db7fa43

This node has no inputs.

## Properties

Section anchor. ^rst-709d0741c5c86e1e

This node has no properties.

## Outputs

Section anchor. ^rst-ca25c01d63546b2d

**Location**
Location of the object in world space.
**Color**
Object color, same as *Color* in the **Properties → Object Properties → Viewport Display**.
**Alpha**
The [Alpha Channel](../../../glossary/index.md#^rst-d714d34d3fc1b4f7) component of the object's viewport display color (see the *Color* output for
more details).
**Object Index**
Object pass index, same as *Pass Index*
in the **Properties → Object Properties → Relations**.
**Material Index**
Material pass index, same as *Pass Index*
in the **Properties → Material → Settings**.
**Random**
Random number unique to a single object instance. Output is a Float between 0.0 and 1.0

**Note**
Note that this node only works for material shading nodes;
it does nothing for light and world shading nodes.

## Example

Section anchor. ^rst-170a982af139cb82

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_input_object-info_example.png).
> Figure option: :width: 640px
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_cycles_render-settings_motion-blur_example-cubes.jpg).
> Figure option: :width: 640px
[Example blend-file ](https://archive.blender.org/wiki/2015/uploads/0/03/Blender2.65_motion_blur.blend).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/object_info.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/input/object_info.html)
