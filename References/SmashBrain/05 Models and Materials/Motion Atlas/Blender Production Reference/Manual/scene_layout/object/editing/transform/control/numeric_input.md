---
title: "Numeric Input"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: scene_layout/object/editing/transform/control/numeric_input.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/transform/control/numeric_input.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/transform/control/numeric_input.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../README.md) and [full license](../../../../../../LICENSE.txt).

Reference anchor: `transform-numeric-input`. ^rst-b87fd93143fd104b

# Numeric Input

Section anchor. ^rst-7856b8afb37f24e4

Using the mouse for transformations is convenient, but if you require more precise control,
you can also enter numeric values. After pressing the shortcut type a number
to indicate the magnitude of the transformation. Then confirm or cancel.
E.g. pressing **S 2**, **Return** will double the scale of an object.

**Move **G****
By default and with no other key presses, the translation will occur along the X axis.
**Rotation **R****
The rotation is in clockwise direction for positive values.
**Scale **S****
Scaling works in almost identical fashion to translation.
The primary difference is that by default, scaling applies equally to all three axes.

You can see the numbers you enter in the 3D Viewport footer.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/scene-layout_object_editing_transform_control_numeric-input_footer.png).
> Figure option: :align: center
Numeric input displayed in the footer.

**Tip**
Numeric input can also be inputted in
the [Properties](../../../properties/transforms.md) region.

Reference anchor: `transform-numeric-input-simple`. ^rst-b28bd00cd2db0a98

## Simple Mode

Section anchor. ^rst-8bdf25551c27a90a

Blender has two "modes" a simple and an advanced one. Simple mode only accepts simple numbers.

**Decimals **Period****
Decimals can be entered by pressing **Period**.
**Negate **Minus****
Negate the whole value by pressing **Minus**.
**Inverse **Slash****
Hitting **Slash** during number entry switches the number being entered to
its reciprocal, e.g. [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/transform/control/numeric_input.rst) results in 0.5 (1/2); [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/transform/control/numeric_input.rst) results in 0.05 (1/20).
**Reset **Backspace****
Hitting **Backspace** after having deleted all leading chars
will first reset the edited value to initial state, and on second press,
the whole number editing will be canceled, going back to usual transform with mouse.
**Next/Previous Component **Tab**, **Ctrl-Tab****
To enter numeric values for multiple axes, use **Tab** or **Ctrl-Tab**.
E.g. To move an object, one unit on all three axes press: **G 1**
and **Tab 1** and **Tab 1**.

**Non-number Inputs**
You can also combine numeric input with
[Axis Locking](axis_locking.md)
to limit movement to a particular axis or tool specific shortcuts.

Reference anchor: `transform-numeric-input-advanced`. ^rst-cfd512f949b33c3a

## Advanced Mode

Section anchor. ^rst-4708903ee479b35f

In advanced mode you can additionally enter expressions and units.

Use **=** or **NumpadAsterisk** to enable advanced mode,
and **Ctrl-=** or **Ctrl-NumpadAsterisk** to switch back to simple mode.

It features:

- Units (`cm`, `"`, `deg`, etc.).
See [unit system](../../../../scene/properties.md#^rst-03bd01ab13ee4458).
- Basic operations from Python (`+`, `*`, `/`, `**`, etc.).
- Math constants and functions (`pi`, `sin`, `sqrt`, etc.).
See Python's [math ](https://docs.python.org/3.8/library/math.html) module.

You can still use the negate and inverse shortcuts (**Minus**, **Slash**),
as well as non-number inputs, but you have to hold **Ctrl** to activate them.

---

[Reference library index](../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/transform/control/numeric_input.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/scene_layout/object/editing/transform/control/numeric_input.html)
