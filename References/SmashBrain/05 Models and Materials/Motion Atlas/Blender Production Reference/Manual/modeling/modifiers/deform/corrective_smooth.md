---
title: "Smooth Corrective Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/modifiers/deform/corrective_smooth.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/deform/corrective_smooth.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/deform/corrective_smooth.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Modeling Modifiers; Smooth Corrective Modifier
Reference anchor: `bpy.types.CorrectiveSmoothModifier`. ^rst-86c2cf4f4bbbfcfe

# Smooth Corrective Modifier

Section anchor. ^rst-d65906bdaf51855c

The *Smooth Corrective* modifier is used to reduce highly distorted areas of a mesh by smoothing the deformations.

This is typically useful *after* an [Armature modifier](armature.md),
where distortion around joints may be hard to avoid, even with careful weight painting.

To use this modifier effectively, it is important to understand the basics of how it works.

**Rest State**
Used as a reference to detect highly distorted areas.
The original vertex locations are used by default.
**Smoothing**
Many options for this modifier relate to smoothing which is used internally
to correct the distorted regions.

## Options

Section anchor. ^rst-413baf9edf874905

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_corrective-smooth_panel.png).
> Figure option: :align: right
> Figure option: :width: 300px
The Smooth Corrective modifier.

**Factor**
The factor to control the smoothing amount.
Higher values will increase the effect.

Values outside expected range (above 1.0 or below 0.0) will distort the mesh.

**Repeat**
The number of smoothing iterations,
equivalent to executing the *Smooth* tool multiple times.

**Scale**
Additional scaling factor to increase the size of the mesh.
This is useful because sometimes the Smooth Corrective modifier
will introduce volume loss, especially when used with a rig.

**Smooth Type**
Select the smoothing method used.

**Simple**
This simply relaxes vertices to their connected edges.
**Length Weight**
Uses a method of relaxing that weights by the distance of surrounding vertices.
This option can give higher quality smoothing in some cases,
by better preserving the shape of the original form.

**Vertex Group**
If set, restrict the effect to only the vertices in that vertex group.
This allows for selective, real-time smoothing, by painting vertex weights.

**Only Smooth**
This option is included to preview the smoothing used, before correction is applied.

**Pin Boundaries**
Prevent boundary vertices from smoothing.

**Rest Source**
Select the source for reference vertex positions that defines the non-deformed state.

**Original Coordinates**
Use the original input vertex positions.
This relies on the original mesh having the same number of vertices as the input, modified mesh.
**Bind Coordinates**
Optionally you may bind the modifier to a specific state.
This is required when there are constructive modifiers such as *Subdivision Surface* or *Mirror*
in the stack before this modifier.

## Example

Section anchor. ^rst-8edf0062af3df916

**Table: An example of a rig using bone envelopes and not weight painting. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_corrective-smooth_example-pose-before.png).
> Figure option: :width: 350px
Armature only.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_corrective-smooth_example-pose-after.png).
> Figure option: :width: 350px
Armature and Corrective Smooth.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/deform/corrective_smooth.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/modifiers/deform/corrective_smooth.html)
