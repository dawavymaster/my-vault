---
title: "Normal Edit Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/modifiers/normals/normal_edit.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/normals/normal_edit.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/normals/normal_edit.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Modeling Modifiers; Normal Edit Modifier
Reference anchor: `bpy.types.NormalEditModifier`. ^rst-c875c41cc9149c55

# Normal Edit Modifier

Section anchor. ^rst-8a2219028fe8754e

The *Normal Edit* modifier affects (or generates) custom normals. It uses a few simple parametric methods
to compute them (quite useful in game development and architecture areas), and mixes back those generated normals
with existing ones.

## Options

Section anchor. ^rst-55abe5d995302860

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_modify_normal-edit_panel.png).
> Figure option: :align: right
> Figure option: :width: 300px
Normal Edit Modifier.

**Radial**
Aligns normals with the [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/normals/normal_edit.rst) vector, in other words all normals seems to radiate
from the given center point, as if they were emitted from an ellipsoid surface.
**Directional**
Makes all normals point (converge) towards a given target object.

**Target**
Uses this object's origin as reference point when generating normals.

Optional in *Radial* mode, mandatory in *Directional* one.

**Parallel Normals**
Makes all normals parallel to the line between both objects' origins,
instead of converging towards target's origin.

Only relevant in *Directional* mode.

### Mix

Section anchor. ^rst-4496ed94c69aae87

**Mix Mode**
How to affect existing normals with newly generated ones.

Note that the *Multiply* option is **not** a cross product, but a faster component-by-component multiplication.

**Mix Factor**
How much of the generated normals get mixed into existing ones.

**Vertex Group**
Allows per-item fine control of the mix factor. The vertex group influence can be inverted by using
the arrow button to the right.

**Max Angle**
Forbids new generated normals to have an angle to the original normal above that given threshold.
This is useful to prevent extreme changes, that can even lead to inverting the front/back sides of a face,
and consequently to shading artifacts.

**[icon omitted: unlock] / [icon omitted: locked] Lock Polygon Normals**
Prevents flipping (reversing front/back sides) of polygons which normal does not match anymore
the side to which point its corners' custom normals. Can also help to avoid shading issues.

### Offset

Section anchor. ^rst-11f9fc885ac4dac9

Gives modified object's origin an offset before using it to generate normals.

Only relevant in *Radial* mode if no *Target Object* is set,
and in *Directional* mode when *Parallel Normals* is set.

## Usage

Section anchor. ^rst-41b41953371fde14

This modifier can be used to quickly generate radial normals for low-poly tree foliage or
"fix" shading of toon-like rendering by partially bending default normals...

**Tip**
More complex normal manipulations can be achieved by copying normals from one mesh to another,
see the [Data Transfer Modifier](../modify/data_transfer.md).
Some shading effects can also make use of
the [Weighted Normals modifier](weighted_normal.md).

## Example

Section anchor. ^rst-1d0bfd2bdce78362

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_modify_normal-edit_example.jpg).
> Figure option: :width: 680px
Editing custom normals to point towards a given direction
([blend-file ](https://download.blender.org/ftp/mont29/persistent_data/sapling_CN.blend)).

The left tree mesh has unmodified normals, while on the right one a *Normal Edit* modifier is used to bend them
towards the camera. This shading trick is often used in games to fake scattering in trees and other vegetation.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/normals/normal_edit.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/modifiers/normals/normal_edit.html)
