---
title: "Volume Displace Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/modifiers/deform/volume_displace.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/deform/volume_displace.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/deform/volume_displace.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Modeling Modifiers; Volume Displace
Reference anchor: `bpy.types.VolumeDisplaceModifier`. ^rst-af5674197778dd2b

# Volume Displace Modifier

Section anchor. ^rst-8f6a1034424d42fa

**UI reference**
This modifier is only available for [Volume Objects](../../volumes/index.md).

The *Volume Displace* modifier displaces existing volume grids based on a 3D texture.
It uses the RGB color channels of the texture to displace the volume into the X, Y and Z direction.

## Options

Section anchor. ^rst-aa9d41cc8179030d

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_volume-displace_panel.png).
> Figure option: :align: right
> Figure option: :width: 300px
The Volume Displace modifier.

**Texture**
The texture that is evaluated at every voxel to determine how far and in what direction to displace.

**Note**
Grayscale textures lead to stretching along one axis.
It's best to use a color texture.

**Strength**
Controls how far voxels are displaced.

**Sample Radius**
Smaller values result in better performance, but might cut off the volume outside.

**Mid Level**
This should be modified if the texture offsets the entire volume in one direction and you want to center it again.
For performance reasons, the displaced volume should stay close to its original position.

## Example

Section anchor. ^rst-a37ba6ac016c5cef

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_volume-displace_example.png).
> Figure option: :width: 500px
A volume displaced with various strengths.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/deform/volume_displace.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/modifiers/deform/volume_displace.html)
