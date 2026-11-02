---
title: "Input Fields"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: interface/controls/buttons/fields.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/buttons/fields.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/buttons/fields.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Input Fields

Section anchor. ^rst-f56e0d1a7b58c0f0

Reference anchor: `bpy.ops.buttons.start_filter`. ^rst-531f363d125b725e

Reference anchor: `bpy.ops.buttons.clear_filter`. ^rst-4966b8a23ed57619

## Text & Search Fields

Section anchor. ^rst-61fb6d5140b78444

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_buttons_fields_text-search.png).
> Figure option: :align: center
A text and a search field.

Text fields show a rounded rectangular border, and optionally an icon and/or text inside the border.
Text fields store text strings, and provide the means to edit text by standard text editing shortcuts:

**Table — structured rows**
Table option: :align: left
Table option: :width: 95%
Table option: :widths: 20 80
**Row 1**
**Column 1:**
**Home**
**Column 2:**
Go to the start of the line.
**Row 2**
**Column 1:**
**End**
**Column 2:**
Go to the end of the line.
**Row 3**
**Column 1:**
**Left**, **Right**
**Column 2:**
Move the cursor a single character.
**Row 4**
**Column 1:**
**Ctrl-Left**, **Ctrl-Right**
**Column 2:**
Move the cursor an entire word.
**Row 5**
**Column 1:**
**Backspace**, **Delete**
**Column 2:**
Delete characters.
**Row 6**
**Column 1:**
**Ctrl-Backspace**, **Ctrl-Delete**
**Column 2:**
Delete words.
**Row 7**
**Column 1:**
**Shift**
**Column 2:**
Select while holding the key and moving the cursor.
**Row 8**
**Column 1:**
**Ctrl-A**
**Column 2:**
Select all text.
**Row 9**
**Column 1:**
**Ctrl-C**
**Column 2:**
Copy the selected text.
**Row 10**
**Column 1:**
**Ctrl-X**
**Column 2:**
Cut the selected text.
**Row 11**
**Column 1:**
**Ctrl-V**
**Column 2:**
Paste text at the cursor position.

For text fields with an icon and pop-ups, see [ui-data-id](../templates/data_block.md#^rst-eb3d55a97429e6ec).

### Text Boxes

Section anchor. ^rst-fad3325e6410b53e

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_buttons_fields_text-box.png).
> Figure option: :align: center
A text and a search field.

Text boxes allow the input of multi-line text.
Unlike single-line text fields, they support line breaks and paragraph-style editing.

Text boxes can be resized by dragging the handle in the bottom-right corner of the field.
This allows more text to be visible without scrolling.

Text boxes use the same editing shortcuts as regular text fields, with additional shortcuts
for navigating and editing across multiple lines.

**Table — structured rows**
Table option: :width: 100%
Table option: :widths: 20 80
**Row 1**
**Column 1:**
**Shift-Return**
**Column 2:**
Insert a new line.
**Row 2**
**Column 1:**
**Up**, **Down**
**Column 2:**
Move the cursor between lines.

Text boxes are commonly used for descriptions, notes, scripts,
and other longer text content throughout Blender's interface.

## Number Fields

Section anchor. ^rst-e14499fc09d0c03c

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_buttons_fields_number-button.png).
> Figure option: :align: right
Number fields.

Number fields store values and units.

The first type of number field shows triangles pointing left (<) and right (>)
on the sides of the field when mouse pointer is over the field.

Sliders, a second type of number field, have a colored bar in the background
to display values over a range, e.g. percentage values.

The value can be edited in several ways:

**Incremental Steps**
To change the value in unit steps, click **LMB** on the small triangles (not available for sliders).
You can also use **Ctrl-Wheel** while hovering over the field to edit the value.
**Dragging**
To change the value with the mouse, hold down **LMB** and drag to left or right.
**Keyboard Input**
Press **LMB** or **Return** to enter value by typing it with keyboard.

When entering values by keyboard, number fields work like text fields:

  - Hold **Ctrl** to snap to the discrete steps.
  - Hold **Shift** for precision input.
  - Press **Return** or **LMB** outside the field to apply the change.
  - Press **Esc** or **RMB** to cancel.
  - Press **Tab** to jump to the next field or **Shift-Tab** to go to the previous field.
  - Press **Minus** while hovering over a number field to negate the value.

### Multi-Value Editing

Section anchor. ^rst-847ef2ca63fdd371

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_buttons_fields_multi-value-edit.png).
> Figure option: :align: right
Multi-value editing.

You can edit multiple number fields at once by pressing down
**LMB** on the first field, and then dragging vertically over
the fields you want to edit. Finally you can either drag left or right to
adjust value with the mouse, or release the **LMB** and type in a value.

### Value Limits

Section anchor. ^rst-3807d839e4126588

Most numerical values are restricted by "soft limit" and "hard limit" value ranges.
Changing values by dragging with the mouse is restricted to the "soft limit" value range.
Input via keyboard will allow the use of wider value ranges, but never wider than the "hard limit".

### Expressions

Section anchor. ^rst-92e1cdf738c33c7f

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/buttons/fields.rst#L142).

You can enter mathematical expressions into any number field.
For example, enter [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/buttons/fields.rst) or [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/buttons/fields.rst) instead of `6`.
Even constants like `pi` (3.142) or functions like [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/buttons/fields.rst) (square root of 2)
may be used.

**See also**
These expressions are evaluated by Python; for all available math expressions see:
[Math module reference ](https://docs.python.org/3/library/math.html).

#### Expressions as Drivers

Section anchor. ^rst-5e56bd543dbc042e

You may want your expression to be re-evaluated after it is entered.
Blender supports this using [Drivers](../../../animation/drivers/index.md) (a feature of the animation system).

Expressions beginning with `#` have a special use.
Instead of evaluating the value and discarding the expression,
a driver is added to the property with the expression entered.

The expression `#frame` is a quick way to map a value to the current frame,
but more complex expressions like [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/buttons/fields.rst) are also supported.

This is simply a convenient shortcut to add drivers which can also be added via the **RMB** menu.

### Units

Section anchor. ^rst-6f0f66f6e2b29525

As well as expressions, you can specify numbers and units.
If no unit is given, then a default unit is applied.
The unit system can be changed in [scene settings](../../../scene_layout/scene/properties.md#^rst-03bd01ab13ee4458).

You can use either the unit abbreviation or the full name after the value.

Examples of valid usage of length units include:

> Source layout/condition: `hlist`. Content below is preserved without Sphinx layout/conditional evaluation.
- `1cm`
- `1m 3mm`
- `1m, 3mm`
- `2ft`
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/buttons/fields.rst)
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/buttons/fields.rst)

**Note: Using Units**
- Decimal separator is optional.
- You can mix units, e.g. metric and imperial even though you can only show one at a time.
- Plurals of the names are recognized too, so `meter` and `meters` can both be used.

## Color Fields

Section anchor. ^rst-324a3997ea1abc23

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_buttons_fields_color.png).
> Figure option: :align: right
> Figure option: :figwidth: 129px
Color fields. With and without alpha.

The color field stores a color value.
Clicking on it with **LMB** opens the [Color Picker](../templates/color_picker.md).

Color fields with an alpha channel are divided in half: on the left, the color is shown without an alpha channel,
and on the right, it's shown with an alpha channel over a checker pattern.

Colors can be copied to other color fields by dragging and dropping.

Hovering over a color property will display a large swatch preview of the color
and the color's hexadecimal, RGBA, and HSVA values.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/buttons/fields.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/interface/controls/buttons/fields.html)
