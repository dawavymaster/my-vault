---
title: "Color Picker"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: interface/controls/templates/color_picker.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/templates/color_picker.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/templates/color_picker.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `ui-color-picker`. ^rst-ad485eb3e51fe333

# Color Picker

Section anchor. ^rst-3aa90f9bc6563055

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_templates_color-picker_circle-hsv.png).
> Figure option: :align: right
Circle HSV color picker.

The *Color Picker* is a pop-up control that allows you to define and adjust color values.
It appears when editing any color property in Blender, such as materials, lights, brushes, or interface themes.

The color picker provides multiple color models and interaction modes to suit different workflows,
and can display or edit colors in both *linear* and *perceptual* (display-referred) color spaces.

## Interface

Section anchor. ^rst-9eda69643558dae5

**Color Picker**
The large color field lets you pick two color components at once, depending on the selected picker type.
The third component (such as value or saturation) is controlled with a slider next to the color field.

The picker's appearance and behavior depend on the type chosen in the Preferences; see [Types](color_picker.md#^rst-b75eb3ea02369fe3) below.

**Value/Lightness**
The vertical slider with a gradient background defines the brightness or lightness of the selected color.
You can scroll the **Wheel** for fine adjustments or click and drag the handle.

Below the color picking widget are a few options, the first affects how the color component's values are computed.

**:Linear:**
Displays color component values in the scene's [linear working](../../../render/color_management/color_spaces.md#^rst-58879dbd6226a9ec)
color space used internally for rendering and compositing.
**:Perceptual:**
Displays color component values in the color picking space (*sRGB* by default),
which matches the visual appearance of the color widgets and is more intuitive for user selection.

The next set of options change the [Color Model](../../../glossary/index.md#^rst-8f08fd3ea27bdb65) that is used.
The available options depend on the [Color Picker Type](../../../editors/preferences/interface.md#^rst-19c7f13da2372cda).

**:RGB:**
Defines a color by directly mixing *Red*, *Green*, and *Blue* components.
**:HSV/HSL:**
Defines a color by adjusting *Hue*, *Saturation*, and *Value* (or Lightness).
Useful for adjusting color tone and intensity independently.

**Component Values**
The numeric fields below the picker show the component values (RGB or HSV/HSL).
Blender expresses these in the range **0.0 to 1.0**.
For color inputs that include an [Alpha Channel](../../../glossary/index.md#^rst-d714d34d3fc1b4f7), an additional slider and field are shown.

**Hex**
Displays or accepts the color's hexadecimal (hex) representation.
Hex shorthand notation can be used (for example, `FC0` for `FFCC00`).

**Note**
Hex values are automatically [Gamma](../../../glossary/index.md#^rst-f5f8ce73d254aa90)-corrected for the [sRGB Color Space](../../../glossary/index.md#^rst-cfa5ec2cb224adbe).
For more information, see [Color Management](../../../render/color_management/index.md).

Reference anchor: `bpy.ops.ui.eyedropper_color`. ^rst-a3b8cf746066ad8a

**[icon omitted: eyedropper] Eyedropper**
Samples a color from anywhere inside the Blender window using the [ui-eyedropper](../buttons/eyedropper.md#^rst-6e0d811aeeb7f6c1).

The sampled colors are read in **linear color space**, so they do not account for display transformations
such as view or exposure adjustments.
Sampling colors from overlays, reference images, or video preview regions may be inaccurate
since those may be drawn after color management transforms.

## Shortcuts

Section anchor. ^rst-5d1aa940d034ff3f

- **Ctrl-LMB** (drag): Snap hue to 30° intervals.
- **Shift-LMB** (drag): Fine-tune color movement for precise adjustments.
- **Wheel**: Adjust value or lightness.
- **Backspace**: Reset the current value to its default.

## Types

Section anchor. ^rst-b75eb3ea02369fe3

The *Color Picker Type* determines how colors are visualized and selected.
Different picker types offer alternative layouts for adjusting hue, saturation, and value components.
The choice is a matter of personal preference and workflow.

You can choose the default picker type in the Preferences under
[Interface Preferences](../../../editors/preferences/interface.md#^rst-19c7f13da2372cda).

**Table: Color Picker Types — structured rows**
Table option: :header-rows: 0
Table option: :widths: 33 33 33
Table option: :class: valign
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_templates_color-picker_circle-hsv.png).
Circle HSV

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_templates_color-picker_circle-hsl.png).
Circle HSL

**Column 3:**
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/templates/color_picker.rst#L108).

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_templates_color-picker_square-sv-h.png).
Square (SV + H)

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_templates_color-picker_square-hs-v.png).
Square (HS + V)

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_templates_color-picker_square-hv-s.png).
Square (HV + S)

## Notes

Section anchor. ^rst-d19ef3ae5f9d4371

- Blender internally works in *linear color space*; conversions from sRGB or other spaces happen automatically.
- The color picker displays the color as it appears in the current view transform, but the stored value remains
linear.
- For consistent results across renders and display devices, see
[Color Management](../../../render/color_management/index.md).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/templates/color_picker.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/interface/controls/templates/color_picker.html)
