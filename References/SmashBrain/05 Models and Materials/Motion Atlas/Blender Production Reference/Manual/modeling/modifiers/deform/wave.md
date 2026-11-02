---
title: "Wave Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/modifiers/deform/wave.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/deform/wave.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/deform/wave.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Modeling Modifiers; Wave Modifier
Reference anchor: `bpy.types.WaveModifier`. ^rst-f604a1d3568783cb

# Wave Modifier

Section anchor. ^rst-78cee0aa0e9c6bfc

The *Wave* modifier adds a ripple-like motion to an object's geometry.

This modifier is available for meshes, lattices, curves, surfaces and texts.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_wave_example-circular.jpg).
> Figure option: :width: 200px
Circular wave front.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_wave_example-linear.jpg).
> Figure option: :width: 200px
Linear wave front.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_wave_example-normals.jpg).
> Figure option: :width: 200px
Motion enabled for X,
Normals enabled for Y.

## Options

Section anchor. ^rst-af0849c265b22b8f

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_wave_panel.png).
> Figure option: :align: right
> Figure option: :width: 300px
The Wave modifier.

**Motion**
The wave effect deforms vertices/control points in the Z direction,
originating from the given starting point and propagating along the object with circular wave fronts
(if both X and Y are enabled),
or with rectilinear wave fronts (if only one axis is enabled),
then parallel to the axis corresponding to the X or Y button activated.

**Cyclic**
Repeats the waves cyclically, rather than a single pulse.

**Along Normals**
For meshes only. Displaces the mesh along the surface normals (instead of the object's Z axis).

**X/Y/Z**
Restrict displacement along normals to the selected local axes.

**Falloff**
Controls how fast the waves fade out as they travel away from the coordinates above
(or those of the *Start Position Object*).

**Height**
The height or amplitude of the ripple.

**Width**
Half of the width between the tops of two subsequent ripples (if *Cyclic* is enabled).
This has an indirect effect on the ripple amplitude. If the pulses are too near to each other,
the wave may not reach the zero Z position, so in this case Blender actually lowers the whole wave
so that the minimum is zero and, consequently, the maximum is lower than the expected amplitude.
See [Technical Details and Hints](wave.md#^rst-e8114e3563bd6f44) for more information.

**Narrowness**
The actual width of each pulse: the higher the value the narrower the pulse.
The actual width of the area in which the single pulse is apparent is given by [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/deform/wave.rst).
That is, if *Narrowness* is 1 the *pulse* is 4 units wide, and if *Narrowness*
is 4 the *pulse* is 1 unit wide.

**Vertex Group**
The name of a vertex group which is used to control the influence of the modifier.
If left empty, the modifier affects all vertices equally.

**[icon omitted: arrow_leftright] Invert**
Inverts the influence of the selected vertex group, meaning that the group
now represents vertices that will not be deformed by the modifier.

The setting reverses the weight values of the group.

**Important**
All the values described above are in local object space,
i.e. they must be multiplied with the corresponding *Scale* values of
the object to get the real dimensions.

### Start Position

Section anchor. ^rst-a50562e4dddd90a6

**Object**
Use another object as the reference for the starting position of the wave.
Note that you then can animate this object's position, to change the wave's origin across time.

**Start Position X/Y**
Coordinates of the center of the waves, in the object's local space.

### Time

Section anchor. ^rst-55cf7821664c051c

Settings to control the animation.

**Offset**
Time offset in frames. The frame at which the wave begins (if *Speed* is positive),
or ends (if *Speed* is negative). Use a negative frame number to prime and pre-start the waves.
**Life**
Duration of animation in frames. When set to zero, loops the animation forever.
**Damping**
An additional number of frames in which the wave slowly damps from the *Height* value
to zero after *Life* is reached.
The damping occurs for all the ripples and begins in the first frame after the *Life* is over.
Ripples disappear over *Damping* frames.
**Speed**
The speed per frame, of the ripple.

### Texture

Section anchor. ^rst-5e615b7f1321833e

You can finely control which vertices are affected by the wave,
and to what extent, using a texture.

See [common masking options](../common_options.md#^rst-7dc1a4b4303f3498) for a complete reference.

## Technical Details and Hints

Section anchor. ^rst-e8114e3563bd6f44

The relationship of the above values is described here:

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_wave_front-characteristics.png).
> Figure option: :align: center
Wave front characteristics.

To obtain a nice wave effect similar to sea waves and close to a sinusoidal wave,
make the distance between following ripples and the ripple width equal. That is,
the *Narrowness* value must be equal to [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/deform/wave.rst).
E.g. for *Width* to be 1, set *Narrow* to 2.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/deform/wave.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/modifiers/deform/wave.html)
