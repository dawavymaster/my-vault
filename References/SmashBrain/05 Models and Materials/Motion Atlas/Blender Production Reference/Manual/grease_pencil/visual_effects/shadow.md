---
title: "Shadow Visual Effect"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/visual_effects/shadow.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/visual_effects/shadow.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/visual_effects/shadow.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

**Source index terms:** Grease Pencil Visual Effects; Shadow Visual Effect
Reference anchor: `bpy.types.ShaderFxShadow`. ^rst-9a9abfff05d2bd4c

# Shadow Visual Effect

Section anchor. ^rst-37ecc423582768f7

The *Shadow* Visual Effect shows a simulated shadow casting by the object.

For simulating the shadow a color silhouette of the object is displaced in
horizontal and/or vertical direction on the back of the object.

## Options

Section anchor. ^rst-3704ad8064961456

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_visual-effects_shadow_panel.png).
> Figure option: :align: right
Shadow Visual Effect.

**Shadow Color**
Defines the shadow color.

**Offset X, Y**
Control the shadow displacement in pixels on the X and Y axis.

**Scale X, Y**
Control the size of the shadow on the X and Y axis.

**Rotation**
Sets the shadow rotation around the Grease Pencil object center
or another object when *Use Object As Pivot* is enabled.

**Object Pivot**
When enabled, an *Object* is used by the shadow as the center of rotation.

### Blur

Section anchor. ^rst-b72f9ab4dde6600c

**Blur X, Z**
Control the blur scale in pixels on the X and Z axis.

**Samples**
Number of blur samples (0 disabled the blur effect).

### Wave Effect

Section anchor. ^rst-862600266981ee17

When enabled, apply a wave distortion to the shadow.

**Orientation**
Sets horizontal or vertical direction for the waves.

**Amplitude**
Controls the strength and the depth of the wave.

**Period**
Controls the wave period. The time it takes to complete one cycle.

**Phase**
Shifts the wave pattern over the shadow.

## Example

Section anchor. ^rst-d7d98434cb34a3bc

**Table: Shadow Effect samples. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_visual-effects_shadow_simple.png).
> Figure option: :width: 200px
Simple Shadow.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_visual-effects_shadow_blur.png).
> Figure option: :width: 200px
Blurred Shadow.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_visual-effects_shadow_stretch.png).
> Figure option: :width: 200px
Stretched shadow with an empty as center of rotation.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/visual_effects/shadow.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/visual_effects/shadow.html)
