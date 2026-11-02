---
title: "Texture"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/forces/force_fields/types/texture.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/forces/force_fields/types/texture.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/forces/force_fields/types/texture.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Force Fields; Texture
# Texture

Section anchor. ^rst-7f262881e4b1a7d3

**UI reference**
:Panel:     **Physics → Force Fields**
:Type:      Texture
You can use a *Texture* force field to create an arbitrarily complicated force field,
which force in the three directions is color coded. Red is coding for the X axis,
green for the Y axis and blue for the Z axis
(like the color of the coordinate axes in the 3D Viewport). A value of 0.5 means no force,
a value larger than 0.5 acceleration in negative axis direction (like -Z),
a value smaller than 0.5 acceleration in positive axis direction (like +Z).

## Options

Section anchor. ^rst-44d340da7e05782a

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_forces_force-fields_types_texture_panel.png).
UI for a Texture force field.

**Texture Mode**
This sets the way a force vector is derived from the texture.

**:Curl:**
Calculates the force vector from the curl of the 3D-RGB texture (rotation of RGB vectors).
This also works only with a color texture. It can be used for example to create a nice looking
turbulence force with a color clouds texture with Perlin noise.
**:Gradient:**
Calculates the force vector as the 3D gradient of the intensity (grayscale) of the texture.
The gradient vector always points to the direction of increasing brightness.
**:RGB:**
Uses the color components directly as the force vector components in the color encoded directions.
You need an RGB texture for this, e.g. an image or a color ramp.
So a *Blend* texture without a color ramp would not suffice.

**Nabla**
It is the offset used to calculate the partial derivatives needed
for *Gradient* and *Curl* texture modes.

**Use Coordinates**
Uses the emitter object coordinates (and rotation & scale) as the texture space the particles use.
Allows for moving force fields, that have their coordinates bound to the location coordinates of an object.

**Root Texture Coordinates**
This is useful for hair as it uses the texture force calculated for
the particle root position for all parts of the hair strand.

2D
Disregards the particles Z coordinate and only uses particles X & Y as the texture coordinates.

Remember that only procedural texture are truly 3D.

## Examples

Section anchor. ^rst-1e8b49383141e733

- A single colored texture (0.5, 0.0, 0.5) creates a force in the direction of the positive Y axis,
e.g. hair is orientated to the Y axis.
- A blend texture with color ramp can be used to created a force "plane". E.g. on the left side (0.5, 0.5, 0.5),
on the right side (1.0, 0.5, 0.5) you have a force plane perpendicular to XY (i.e. parallel to Z).
If you use an object for the coordinates, you can use the object to push particles around.
- An animated wood texture can be used to create a wave like motion.

[External video (not downloaded or viewed)](https://video.blender.org/w/5e17a045-6f20-4fef-b63d-37ab9f79547b)

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/forces/force_fields/types/texture.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/forces/force_fields/types/texture.html)
