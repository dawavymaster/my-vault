---
title: "String to Curves Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/utilities/text/string_to_curves.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/string_to_curves.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/string_to_curves.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; String to Curves
Reference anchor: `bpy.types.GeometryNodeStringToCurves`. ^rst-efad1c80824300d1

# String to Curves Node

Section anchor. ^rst-746ea1ce2e0bf6b9

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeStringToCurves.webp).
> Figure option: :align: right
> Figure option: :alt: String to Curves node.
The *String to Curves* node converts a string to curve instances. Each unique character used in the string
is converted to a curve once, and further uses of that character are instances of the same geometry.
The name of each instance geometry is the character it represents.

This makes processing the output geometry very efficient, because each unique character
only has to be processed once. However, it means that the result will be the same
for every instance of the same character. To process each character individually,
the [Realize Instances Node](../../instances/realize_instances.md) can be used.

**Tip**
[Socket inspection](../../inspection.md) can be used to see the value
of the string input used when the node was evaluated, by holding the mouse over the socket.

## Inputs

Section anchor. ^rst-fdc0005dfe786d91

**String**
Standard string input.

**Size**
The size of each character. The values of the other inputs are scaled by this value.

**Font**
Font glyph used to generate the curve.

### Alignment

Section anchor. ^rst-792ee0f803ff05a1

**Align X**
Controls horizontal alignment of text on each line.

- :Left: Aligns the text to the left.
- :Center: Aligns the text to the center.
- :Right: Aligns the text to the right.
- :Justify: Aligns the text to the left and right.
- :Flush: Aligns the text to the left and right with equal character spacing.

**Align Y**
Controls vertical alignment of the block of text.

- :Top: Aligns the text to the top.
- :Top Baseline: Aligns the text to the top baseline.
- :Middle: Aligns the text to the middle.
- :Bottom Baseline: Aligns the text to the bottom baseline.
- :Bottom: Aligns the text to the bottom.

**Pivot Point**
Controls where on each character the output *Pivot Point* is placed.

- :Midpoint: Place the pivot points at the center of each character's bounds.
- :Top Left: Place the pivot points at the top left of each character's bounds.
- :Top Center: Place the pivot points at the middle of the top of each character's bounds.
- :Top Right: Place the pivot points at the top right of each character's bounds.
- :Bottom Left: Place the pivot points at the bottom left of each character's bounds.
- :Bottom Center: Place the pivot points at the middle of bottom of each character's bounds.
- :Bottom Right: Place the pivot points at the bottom right of each character's bounds.

### Spacing

Section anchor. ^rst-a56fa9480f144d05

**Character Spacing**
A factor by which the space between each character (kerning) is scaled on the X axis.

**Word Spacing**
A factor by which whitespace between words is scaled on the X axis.

**Line Spacing**
The distance between separate lines in the output. Scaled by the *Size* input.

### Text Box

Section anchor. ^rst-246952766c06b4c2

**Overflow**
Controls how the text fits inside the text box.

**:Overflow:**
Wraps the text at the *Text Box Width*.
**:Scale To Fit:**
Scales the text size to fit the *Text Box Width* and *Text Box Height*.
**:Truncate:**
Only outputs text characters that fit within the width and height, based on the *Size* input.
Any part of the string that did not fit is moved to the *Remainder* output.

**Text Box Width**
The maximum width of each line, though individual words will not be wrapped.

**Text Box Height**
The maximum height for all the lines of the text.

## Outputs

Section anchor. ^rst-c54705e0c0698f8f

**Curve Instances**
Geometry output containing one instance per character.

**Remainder**
The part of the text that did not fit in the box described by the *Text Box Height* and
*Text Box Width* inputs. Only used in the *Truncate* overflow mode.

**Line**
An attribute field containing the line index of each character
(on the [instance domain](../../attributes_reference.md#^rst-61216617675fb2cb)).

**Word**
An attribute field containing the word index of each character
(on the [instance domain](../../attributes_reference.md#^rst-61216617675fb2cb)).

**Pivot Point**
Outputs the position described by the *Pivot Point* drop-down in the local space of each instance.

## Examples

Section anchor. ^rst-596da2c97eb25af0

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_text_string-to-curves_example.png).
> Figure option: :align: center
The node can be used to make overflowing text boxes. Here, the text that does not fit into
the first node's fixed-size text box is passed to a separate *String to Curves* node,
then scaled with a *Scale to Fit* node.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/string_to_curves.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/utilities/text/string_to_curves.html)
