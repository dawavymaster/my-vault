---
title: "Color Ramp Widget"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: interface/controls/templates/color_ramp.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/templates/color_ramp.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/templates/color_ramp.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `ui-color-ramp-widget`. ^rst-7c2fd7f7cca8870d

Reference anchor: `bpy.types.ColorRamp`. ^rst-baa9036c42691123

# Color Ramp Widget

Section anchor. ^rst-53fa31996b18029b

*Color Ramps* specify a color gradient based on color stops. Each stop has a position and a color.
The gradient is then calculated as the interpolation between these stops using the chosen
interpolation method.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_templates_color-ramp_ui.png).
Color ramp.

## Controls

Section anchor. ^rst-fb4ac88817358894

**[icon omitted: add]**
Adds a new stop between the selected stop and the one before it.

**[icon omitted: remove]**
Deletes the selected color stop.

**[icon omitted: downarrow_hlt] Tools**
Contains more operators for the color ramp.

**Flip Color Ramp**
Flips the gradient, mirroring the positions of the stops.
**Distribute Stops from Left**
Distribute the stops so that every step has the same space to the right.
This is mostly useful when used with Constant interpolation mode.
**Distribute Stops Evenly**
Distribute the stops so that all neighbors have the same space between them.
**Eyedropper **E****
An [ui-eyedropper](../buttons/eyedropper.md#^rst-6e0d811aeeb7f6c1) to sample a color or gradient from the interface to be used in the color ramp.
**Reset Color Ramp**
Resets the color ramp to its default state.

Reference anchor: `bpy.types.ColorRamp.color_mode`. ^rst-8b627318dcfddf00

**Color Mode**
Selection of the [Color Model](../../../glossary/index.md#^rst-8f08fd3ea27bdb65) used for interpolation.

**:RGB:**
Blends color by mixing each color channel and combining.
**:HSV/HSL:**
Blends colors by first converting to HSV or HSL, mixing, then combining again.
This has the advantage of maintaining saturation between different hues,
where RGB would de-saturate. This allows for a richer gradient.

Reference anchor: `bpy.types.ColorRamp.hue_interpolation`. ^rst-8bd9f0367534fbdd

Reference anchor: `bpy.types.ColorRamp.interpolation`. ^rst-8f70d5160b22f53c

**Color Interpolation**
The interpolation method to use across the ramp.

**RGB**
- :B-Spline: Uses a B-spline interpolation for the color stops.
- :Cardinal: Uses a cardinal interpolation for the color stops.
- :Linear: Uses a linear interpolation for the color stops.
- :Ease: Uses an ease interpolation for the color stops.
- :Constant: Uses a constant interpolation for the color stops.

**HSV/HSL**
- :Clockwise: Clockwise interpolation around the HSV/HSL wheel.
- :Counter-Clockwise: Counterclockwise around the HSV/HSL wheel.
- :Near: Nearest route around the wheel.
- :Far: Furthest route around the wheel.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_templates_color-ramp_interpolation.png).
> Figure option: :width: 600px
HSV and HSL interpolation options.

**Active Color Stop**
Index of the active color stop (shown as a dashed line).
Offers an alternative way of selecting a stop in case it's so close to others
that it's hard to select it directly.

Reference anchor: `bpy.types.ColorRampElement.position`. ^rst-4ac54a8784ddd17e

**Position**
This slider controls the position of the selected color stop in the range.

Reference anchor: `bpy.types.ColorRampElement.color`. ^rst-2cfb299ee5cc07cb

**Color**
A [color field](../buttons/fields.md) where you can
specify the color and alpha of the selected stop.

### Shortcuts

Section anchor. ^rst-4ea3702568343adf

- **LMB** (drag) moves color stops.
- **Ctrl-LMB** (click) adds a new color stop.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/templates/color_ramp.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/interface/controls/templates/color_ramp.html)
