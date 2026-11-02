---
title: "Options"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/sculpting/tool_settings/options.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/tool_settings/options.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/tool_settings/options.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Options

Section anchor. ^rst-40abafc00f592c5a

**UI reference**
:Mode:      Sculpt Mode
:Tool:      **Toolbar → Options**
Reference anchor: `sculpt-options-transform_only_origin`. ^rst-ac2069e77b6857c6

**Transform Only -- Pivot**
Transforms the sculpt pivot without affecting the shape of the mesh
when using sculpt transform operators.

See [Transforming](../introduction/transforming.md) for more information.

Reference anchor: `bpy.types.Paint.show_low_resolution`. ^rst-68b0b5406ea557bc

**Display -- Fast Navigate**
For multiresolution models, shows low resolution while navigating in the viewport.

Reference anchor: `bpy.types.Paint.use_sculpt_delay_updates`. ^rst-1f8727c16fcd1486

**Display -- Delay Viewport Updated**
Update the geometry when it enters view. This provides for faster navigation.

Reference anchor: `bpy.types.Paint.use_deform_only`. ^rst-58ba62168171587c

**Display -- Use Deform Only**
Limits the activated modifiers on the active object to Deform Modifiers, and Multiresolution.
Constructive modifiers (like Subdivision Surface, Mirror and other) get deactivated,
because they could give inaccurate results.

**See also**
See the [Display](../../brush/cursor.md#^rst-ea8a2cf62482fa2f) options.

## Gravity

Section anchor. ^rst-16f083e6ac6ad1c5

Reference anchor: `bpy.types.Sculpt.gravity`. ^rst-76dd8a514f87feb5

**Factor**
Setting the factor allows you to add gravity to your brush strokes,
giving it a draping effect.

Reference anchor: `bpy.types.Sculpt.gravity_object`. ^rst-c0e18a9747eca670

**Orientation**
Using another object, the gravity can be oriented to the set object's local Z axis,
changing the direction of the gravity.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/tool_settings/options.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/sculpting/tool_settings/options.html)
