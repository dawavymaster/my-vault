---
title: "Checker Texture Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/textures/checker.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/checker.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/checker.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeTexChecker`. ^rst-2625e8f333f08660

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/checker.rst#L2).

# Checker Texture Node

Section anchor. ^rst-0b56ee0f5bc3b5a5

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeTexChecker.webp).
> Figure option: :align: right
> Figure option: :alt: Checker Texture Node.
The *Checker Texture* is used to add a checkerboard texture.

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Vector**
Texture coordinate to sample texture at;
defaults to Generated texture coordinates if the socket is left unconnected.

**Warning**
This node can have precision issues with some vector inputs.
See the notes for the [White Noise Texture](white_noise.md)
for ways to mitigate this issue.

**Color1, Color 2**
Color of the checkers.
**Scale**
Overall texture scale. The scale is a factor of the bounding box of the face divided by the scale.
For example, a scale of 15 will result in 15 alternate patterns over the overall UV bounding box.
Different patterns could be achieved using other nodes to give different input patterns to this socket.
For example, using the Math Node.

## Properties

Section anchor. ^rst-532d9d798f62bf99

This node has no properties.

## Outputs

Section anchor. ^rst-e4268064b94d3d13

**Color**
Texture color output.
**Factor**
Checker 1 mask (1 = Checker 1).

## Examples

Section anchor. ^rst-6cf94d1ed8266834

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_checker_example.jpg).
> Figure option: :width: 200px
Default Checker texture.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/checker.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/textures/checker.html)
