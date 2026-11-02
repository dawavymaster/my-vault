---
title: "Text Properties"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/texts/properties.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/texts/properties.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/texts/properties.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Text Properties

Section anchor. ^rst-cb9f195c09f9d5e9

## Shape

Section anchor. ^rst-1877c35ba2840d88

**UI reference**
:Mode:      All Modes
:Panel:     **Properties → Data → Shape**
Most of the settings in the *Shape* panel are shared with those of
[Curves](../curves/properties/shape.md)
data-blocks, please refer to those for details.

Reference anchor: `bpy.types.TextCurve.fill_solver`. ^rst-ee82e9e1d46de3f7

**Fill Solver**
Triangulation solver used when filling 2D curves.

**:Sweep Line:**
Fast triangulation method intended for well-behaved outlines.
Does not support self-intersecting curves.
**:Delaunay:**
Uses Constrained Delaunay Triangulation (CDT).
More robust and supports self-intersecting curves, at the cost of being slower.

**Important**
Most font files contain self-intersecting curves.
For this reason, it is recommended to always use *Delaunay*
when working with text objects.

Reference anchor: `bpy.types.TextCurve.fill_rule`. ^rst-ab778cea4e97f070

**Fill Rule**
Fill rule used by the *Delaunay* *Fill Solver* to determine which regions are considered inside.

**:Even-Odd:**
Alternates inside/outside based on the number of boundary crossings.
Overlapping regions may cancel out depending on the crossing count.
**:Non-Zero:**
Determines inside/outside based on winding direction.
Overlapping curves with the same winding direction are filled as a union,
while opposite winding directions can create holes.

Reference anchor: `bpy.types.TextCurve.use_fast_edit`. ^rst-57ea5fb3bec6d344

**Fast Editing**
Does not fill the letters in Edit Mode, only show their outline.

## Texture Space

Section anchor. ^rst-ecd1b10c4e503c85

Each Object can have an automatically generated UV map, these maps can be adjusted here.

See [Generated UV Properties](../meshes/uv/uv_texture_spaces.md#^rst-33edc8427b63cd90) for more information.

## Geometry

Section anchor. ^rst-68ac7b14777bdb25

**UI reference**
:Mode:      All Modes
:Panel:     **Properties → Data → Geometry**
**Offset**
Offset the control points of the curves defining the letters, which will make them thinner or thicker.
Use with care, it can quickly lead to artifacts...

### Extrusion, Taper & Bevel

Section anchor. ^rst-a8fd6d2929a42b9d

The remaining settings of that panel, which are used to give volume to the letters,
are also shared with the [Curves](../curves/properties/geometry.md) data-blocks,
please refer to those for details.

**Note**
How the Taper object effect works depends on how the curves defining the letters are built.
The results can often look quite random...

**Note**
[Bevel](../curves/properties/geometry.md#^rst-c76894fe851be752) is applied to the curves defining the letters,
which means that usually it will follow their outlines
(there will be two parallel beveled curves, and not a single one, as one might expect).

Reference anchor: `modeling-text-character`. ^rst-9fb0e8a087171939

## Font

Section anchor. ^rst-a1554e68696e81f6

**UI reference**
:Mode:      All Modes
:Panel:     **Properties → Data → Font**
Blender comes with a *built-in* font by default that is displayed in
each of the four font style data-block menus.
The *built-in* font is always present and shows in this list as "Bfont".
The data-block menu contains a list displaying the currently loaded fonts.
Select one for each font style.

To load a different *Font*, click one of the *Load* buttons
in the *Font* panel and navigate to a font file.
The [File Browser](../../editors/file_browser.md) will give all valid fonts a capital "F" icon.

If you select a font that is unsupported by Blender, you will get the error `Not a valid font`.

**Note: Location of Fonts on Unix**
Fonts are typically located under [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/texts/properties.rst), or some variant like [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/texts/properties.rst),
but not always. They may be in other locations as well,
such as [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/texts/properties.rst) or [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/texts/properties.rst), and possibly related sub-trees.

Remember that the same font will be applied to all chars with same style in a text,
but that a separate font is required for each style.
For example, you will need to load an *Italics* font in order to make characters or words italic.
Once the font is loaded you can apply that font "Style" to the selected characters or the whole object.
In all, you would need to load a minimum of four different types of fonts to represent each style
(Normal, Italics, Bold, Bold & Italics).

It is important to understand, that Blender does not care what font
you load for "normal", "bold", etc., styles.
This is how you can have up to four different fonts in use in the same text,
but you have to choose between different styles of a same font, or different fonts.
Blender has a number of typographic controls for changing the style and layout of text,
found in the *Font* panel.

Reference anchor: `bpy.types.TextCharacterFormat.use_bold`. ^rst-3a4bb98070fadeb1

**Bold**
With no text selected, toggles new text to be **bold**.
With text selected, toggles the selected text to be **bold**.

Bold can also be toggled in the 3D Viewport using [Toggle Bold](editing.md#^rst-a942b66635cff7df).

Reference anchor: `bpy.types.TextCharacterFormat.use_italic`. ^rst-1be6ba9bde2d57e7

**Italic**
With no text selected, toggles new text to be *italic*.
With text selected, toggles the selected text to be *italic*.

Italic can also be toggled in the 3D Viewport using [Toggle Italic](editing.md#^rst-a942b66635cff7df).

Reference anchor: `bpy.types.TextCharacterFormat.use_underline`. ^rst-e8888ff4e70e4363

**Underline**
With no text selected, toggles new text to be underline.
With text selected, toggles the selected text to be underline.

Underline can also be toggled in the 3D Viewport using [Toggle Underline](editing.md#^rst-a942b66635cff7df).

See also [underline settings](properties.md#^rst-dc31199b6c3fd962) below.

Reference anchor: `bpy.types.TextCharacterFormat.use_small_caps`. ^rst-9e5a43458ff878f0

**Small Caps**
With no text selected, toggles new text to be small capitals.
With text selected, toggles the selected text to be small capitals.

Small Caps can also be toggled in the 3D Viewport using [Toggle Small Caps](editing.md#^rst-a942b66635cff7df).

Text can also be set to small caps by selecting it then using [Toggle Small Caps](editing.md#^rst-a942b66635cff7df).

The size of the *Small Caps* can be changed with [Small Caps Scale](properties.md#^rst-dc31199b6c3fd962).

### Transform

Section anchor. ^rst-31c3286121f06512

Reference anchor: `bpy.types.TextCurve.size`. ^rst-6327178a5efebcc2

**Size**
Controls the size of the whole text (no way to control each char size independently).
Note however, that chars with different fonts (different styles, see below) might have different visible sizes.

Reference anchor: `bpy.types.TextCurve.shear`. ^rst-0bdee88bdbf7c934

**Shear**
Controls the inclination of the whole text.
As similar as it may seem, this is not the same thing as italics style.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_texts_properties_shear-example.png).
> Figure option: :width: 340px
Shear example.

Reference anchor: `bpy.types.TextCurve.family`. ^rst-ce78a2c01209c62d

**Object Font**
Allows individual objects to be used to render fonts, you can create/model your own complex font inside Blender!
This field is used to select the objects prefix name (object "family") to be used
to locate the individual characters used for typing.
This is quite a complex process, so here are detailed steps to follow:

1. Create the font characters, each character can be any object type (mesh, curve, etc.).
    They must all have a name following the naming schema:
    "common prefix" followed by the "character name" (e.g. "ft.a", "ft.b", etc.).
1. For the text object, enable
    [Instancing Vertices](../../scene_layout/object/properties/instancing/verts.md).
1. In the *Font* tab, fill the *Object Font* field with the "common prefix" of your "font" objects.
    Now, each time a character in your text matches the *suffix part* of a "font" object's name,
    this object is duplicated on this character.

**Note**
The objects are duplicated so that their center is positioned at
the *lower right corner* of the corresponding characters.

Reference anchor: `bpy.types.TextCurve.follow_curve`. ^rst-52fa7d7f7228ba91

**Text on Curve**
Select a curve object for the text object to follow.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_texts_properties_curved-lowres-example.png).
> Figure option: :width: 360px
Text on curve.

**Tip**
You should rather use the [Curve modifier](../modifiers/deform/curve.md),
which offers more control, and is the standard way to achieve such effects in modern Blender.

Reference anchor: `modeling-text-character-underline`. ^rst-dc31199b6c3fd962

Reference anchor: `bpy.types.TextCurve.underline_position`. ^rst-b43fa7e5750f04c6

**Underline Position**
This allows you to shift vertically the position of the underline.

Reference anchor: `py.types.TextCurve.underline_height`. ^rst-1554f422eb2fce88

**Underline Thickness**
This controls the thickness of the underline.

Reference anchor: `bpy.types.TextCurve.small_caps_scale`. ^rst-fb7e15311a9b0ddc

**Small Caps Scale**
The size reduction applied to uppercase letters when using small caps.

## Paragraph

Section anchor. ^rst-b003cb5ab802e976

**UI reference**
:Mode:      All
:Panel:     **Properties → Data → Paragraph**
The *Paragraph* Panel has settings for the alignment and spacing of text.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_texts_properties_paragraph-settings.png).
The Paragraph panel.

### Alignment

Section anchor. ^rst-70011c6995f540eb

Reference anchor: `bpy.types.TextCurve.align_x`. ^rst-602dc6d61b2c339f

**Horizontal**
**:Left:**
Aligns text to the left of the frames when using them,
else uses the origin of the text object as the starting point of the text (which grows to the right).
**:Center:**
Centers text in the frames when using them,
else uses the origin of the text object as the mid-point of the text
(which grows equally to the left and right).
**:Right:**
Aligns text to the right of the frames when using them,
else uses the origin of the text object as the ending point of the text (which grows to the left).
**:Justify:**
Only flushes a line when it is terminated by a word wrap (**not** by a newline),
and uses *whitespace* instead of *character spacing* (kerning) to fill lines.
**:Flush:**
Always flushes the line, even when it is still being typed-in.
It uses character spacing (kerning) to fill lines.

**Note: Both *Justify* and *Flush* only work within frames.**
Reference anchor: `bpy.types.TextCurve.align_y`. ^rst-d42ff43422a98a6a

**Vertical**
**:Top:**
    - With text boxes, aligns the top of the text to the top of the frames.
    - With no text box, aligns the top of the text to the origin of the object, and grows to the bottom.
**:Top Baseline:**
    - With text boxes, aligns the 'top' baseline of the text to the top of the frames.
    - With no text box, aligns the actual baseline of the text to the origin of the object,
and grows to the bottom.

**Note**
That difference of reference point in the first line
depending on usage of boxes or not is indeed confusing.

**:Middle:**
    - With text boxes, centers the text in the frames.
    - With no text box, centers the text on the origin of the object,
and grows in both top and bottom directions equally.
**:Bottom Baseline:**
    - With text boxes, aligns the baseline of the text to the bottom of the frames.
    - With no text box, aligns the baseline of the text to the origin of the object, and grows to the top.
**:Bottom:**
    - With text boxes, align the bottom of the text to the bottom of the frames.
    - With no text box, align the bottom of the text to the origin of the object, and grows to the top.

### Spacing

Section anchor. ^rst-60601dd1b05f1f42

Reference anchor: `bpy.types.TextCurve.space_character`. ^rst-e9b5362edcd2e82e

**Character Spacing**
A factor by which space between each character (kerning) is scaled in width.

In Edit Mode in the 3D Viewport, you can also control individual kerning
at text cursor position by pressing **Alt-Left** / **Alt-Right** to decrease/increase it.

Reference anchor: `bpy.types.TextCurve.space_word`. ^rst-978eec35c66e053c

**Word Spacing**
A factor by which whitespace between words is scaled in width.

Reference anchor: `bpy.types.TextCurve.space_line`. ^rst-3b0445c9d29f9292

**Line Spacing**
A factor by which the vertical space between lines is scaled.

Reference anchor: `bpy.types.TextCurve.offset_x`. ^rst-fe984b486d5ed06f

Reference anchor: `bpy.types.TextCurve.offset_y`. ^rst-f667607a0b7a0273

**Offset X, Y**
These settings control the X and Y offset of the text position within the object.
This applies relatively to the object's origin, either to the whole text or, when using text boxes, to each frame.

Reference anchor: `bpy.types.TextBox`. ^rst-7fd9b7f30d14cfe3

## Text Boxes

Section anchor. ^rst-e5655fd7fde19ec4

**UI reference**
:Mode:      All
:Panel:     **Properties → Data → Text Boxes**
Text boxes (or frames) allow you to distribute the text among rectangular areas within a single text object.
An arbitrary number of freely movable and re-sizable text frames are allowed per text object.

The text flows continuously from the lowest-numbered frame to the highest-numbered frame with text
inside each frame word-wrapped.
It flows between frames when a lower-numbered frame cannot fit any more text.
If the last frame is reached, text overflows out of it (by default, see options below).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_texts_properties_frame-upperpanel-area.png).
Text Boxes panel.

Reference anchor: `bpy.ops.font.textbox_add`. ^rst-e0b62ba2de00b5e4

**Add Textbox**
Inserts a new frame, just after the current one (in text flow order).
The new frame will have the same size and position as the selected one.

Reference anchor: `bpy.ops.font.textbox_remove`. ^rst-1abc17796616f524

**[icon omitted: x] (Remove Text Block)**
Delete the current frame.

Reference anchor: `bpy.types.TextCurve.overflow`. ^rst-a7e33b9630a4aea6

**Overflow**
How to handle text overflowing available space in the defined boxes.

**:Overflow:**
Just keep text running out of the last box.
**:Scale to Fit:**
Scale text to fit into the available space.
**:Truncate:**
Hide the end of the text that does not fit into the available space.

**Note**
It will only truncate in *Object Mode*,
in *Edit Mode* the whole text remains visible (and overflows as needed).

Reference anchor: `bpy.types.TextBox.width`. ^rst-76c9ce826f404cd6

**Size X, Y**
Specifies the width and height of the text box, if set to **zero** no word wrapping happens
(it is ignored, and the whole text box system is disabled if all are set to a null size).

Reference anchor: `bpy.types.TextBox.x`. ^rst-411c2873084e0729

Reference anchor: `bpy.types.TextBox.y`. ^rst-afb4b1a154675eb7

**Offset X, Y**
Controls the *X* and *Y* offset of the frame, i.e. its position.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_texts_properties_frame-example4.png).
Multiple columns, text flowing between boxes.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/texts/properties.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/texts/properties.html)
