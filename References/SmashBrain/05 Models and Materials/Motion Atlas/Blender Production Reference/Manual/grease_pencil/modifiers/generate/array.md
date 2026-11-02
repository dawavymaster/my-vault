---
title: "Array Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modifiers/generate/array.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/generate/array.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/generate/array.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Grease Pencil Modifiers; Array Modifier
Reference anchor: `bpy.types.GreasePencilArrayModifier`. ^rst-882f381488a86936

# Array Modifier

Section anchor. ^rst-2c98f3650f3d74dd

The *Array* modifier creates an array of copies of the base object, with each copy being offset from
the previous one in any of a number of possible ways.

Useful for creating complex repetitive drawings.

Multiple Array modifiers may be active for an object at the same time
(e.g. to create complex three-dimensional constructs).

**See also**
This documentation refers to the Array Modifier specific to the Grease Pencil object.
For uses with other object types refer to the general [Array Modifier](../../../modeling/modifiers/generate/array.md).

## Options

Section anchor. ^rst-f32aef9289545e41

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_generate_array_panel.png).
> Figure option: :align: right
The Array modifier.

**Count**
Total number of copies.

**Material Override**
Index of the material to use on duplicated strokes (0 use strokes original materials).

### Relative Offset

Section anchor. ^rst-f6047048568c0887

**Factor X, Y, Z**
Adds a translation equal to the object's bounding box size along each axis,
multiplied by a scaling factor, to the offset. X, Y and Z scaling factors can be specified.

### Constant Offset

Section anchor. ^rst-ed4b60bca1aae5bb

**Factor X, Y, Z**
Adds a constant translation component to the duplicate object's offset.
X, Y and Z constant components can be specified.

### Object Offset

Section anchor. ^rst-1f8bc646031aabab

**Distance X, Y, Z**
Adds a transformation taken from an object (relative to the current object) to the offset.
It is good practice to use an empty object centered or near to the initial object.

### Randomize

Section anchor. ^rst-aa5e60b1d38a2d8f

**Offset X, Y, Z**
Add random offset values to the copies.

**Rotation X, Y, Z**
Add random rotation values to the copies.

**Scale X, Y, Z**
Add random scale values to the copies.

**Uniform Scale**
Use the same random *Seed* for each scale axis in the copies for a uniform scale.

**Seed**
[Seed](../../../glossary/index.md#^rst-02891a3c4b9eeaf5) used by the pseudo-random number generator.

**Note**
The *Depth Order* used in the Grease Pencil object has an influence on
the visualization of the strokes when using the Array modifier.
See [Depth Order](../../properties/strokes.md) for more information.

### Influence

Section anchor. ^rst-96d10ada3aac8730

See [grease-pencil-modifier-influence-filters](../introduction.md#^rst-97a8e21366dc8e0b).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/generate/array.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modifiers/generate/array.html)
