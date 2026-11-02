---
title: "UV Project Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/modifiers/modify/uv_project.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/modify/uv_project.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/modify/uv_project.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Modeling Modifiers; UV Project Modifier
Reference anchor: `bpy.types.UVProjectModifier`. ^rst-182a12398b6ee0ef

# UV Project Modifier

Section anchor. ^rst-a4c55c95c727afb9

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_modify_uv-project_example.jpg).
> Figure option: :align: center
> Figure option: :width: 350px
Projecting the Blender logo onto Suzanne.

The *UV Project* modifier acts like a slide projector.
It emits a UV map from the negative Z axis of a controller object
(such as an [empty object](../../empties.md)),
and applies it to the object as the "light" hits it.

[Download an example ](https://archive.blender.org/wiki/2015/index.php/File:Uvproject.blend).

## Options

Section anchor. ^rst-f32aef9289545e41

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_modify_uv-project_panel.png).
> Figure option: :align: right
> Figure option: :width: 300px
The UV Project modifier.

**UV Map**
Which UV map to modify. Defaults to the active rendering layer.

**Aspect X/Y**
Changes the image's aspect ratio. Only applies when a camera is used as projector object.
**Scale X/Y**
Scales the image. Only applies when a camera is used as projector object.

**Projectors**
Up to ten projector objects are supported.
Each face will choose the closest and aligned projector with its surface normal.
Projections emit from the negative Z axis (i.e. straight down a camera or light).
If the projector is a camera, the projection will adhere to its perspective/orthographic setting.

**Object**
Specify the projector object(s).

## Usage

Section anchor. ^rst-34ba8a5d3249e198

### General

Section anchor. ^rst-4b5c9790f58dba59

*UV Project* is great for making spotlights more diverse, and also for creating decals to break up repetition.

Usually, an [Image Texture node](../../../render/shader_nodes/textures/image.md) mapped to the UV map
that the modifier targets is added to the object's material.

## Known Limitations

Section anchor. ^rst-ff22738648f30fd6

### Perspective Projection on Low Poly Meshes

Section anchor. ^rst-fa249a97c4c77bfe

Perspective UV projections onto low poly geometry (such as a plane) may cause noticeable artifacts.
This is an inherent limitation since UV interpolation doesn't account for perspective projection.

The issue can be reduced by subdividing the geometry.

### Vertices Behind the Camera

Section anchor. ^rst-4ce3155fc47b05d6

When projecting geometry in a perspective view, vertices behind the camera are not properly mapped.
You can workaround this by subdividing geometry so that faces in front of the camera have correctly mapped UVs.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/modify/uv_project.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/modifiers/modify/uv_project.html)
