---
title: "Strip Modifiers"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: video_editing/edit/montage/modifiers/index.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/modifiers/index.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/modifiers/index.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Modifiers; Video Sequencer Modifiers
**Source index terms:** Video Sequencer Modifiers
Reference anchor: `bpy.types.StripModifier`. ^rst-48cf6bf2445d51c2

# Strip Modifiers

Section anchor. ^rst-c796f6d6cf0834e5

**UI reference**
:Panel:     **Properties Editor → Strip Modifiers**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/video-editing_sequencer_strip_modifiers_panel.webp).
> Figure option: :align: right
> Figure option: :scale: 75%
Modifiers are used to make adjustments to the image, like contrast,
brightness, saturation, color balance and applying masks.

You can add these modifiers directly to a media strip,
or you can use them within an [Adjustment Layer](../strips/adjustment.md)
strip, making them apply to several media strips in one go.

Reference anchor: `bpy.ops.sequencer.add_strip_modifier_menu`. ^rst-adbd208fb53bf397

## Adding Modifiers

Section anchor. ^rst-9823b2918d5de2f5

To add a modifier, select a strip in the Sequencer and open the
**Properties Editor → Strip Modifiers** panel.
Click **Add** or press **Shift-A** and choose a modifier from the menu.

The available modifiers depend on the type of the selected strip.
Image strips provide image-processing modifiers, while sound strips provide
audio modifiers.

Multiple modifiers can be added to the same strip. They are evaluated from
top to bottom in the modifier stack, so the order of modifiers can affect the final result.

## Modifier Assets

Section anchor. ^rst-c204b6ef35ce20cf

Compositor node groups marked as [Assets](../../../../editors/asset_browser.md)
can be used as strip modifiers.

Asset modifiers appear in the **Add** menu alongside Blender's
built-in modifiers. Assets assigned to [Catalogs](../../../../files/asset_libraries/catalogs.md) are organized into matching submenus.

This makes it possible to build reusable modifier libraries and share custom
effects across multiple projects.

**Tip**
To make a compositor node group available as a strip modifier,
mark it as an asset by right-clicking its data-block selector and choosing
**Mark as Asset**.

After saving the file, the asset will appear in the modifier
**Add** menu. Existing assets created in older Blender versions
may need to be re-saved before they become available.

## Common Options

Section anchor. ^rst-f16f5ffd898f356e

Each modifier provides several controls in its header:

**[icon omitted: restrict_view_on] / [icon omitted: restrict_view_off] Viewport**
Toggles the modifier effect in the Preview region.
**[icon omitted: restrict_render_on] / [icon omitted: restrict_render_off] Render**
Enables or disables the modifier during rendering and final output.
This can be useful for comparing the strip with and without the modifier applied.

Reference anchor: `bpy.ops.sequencer.strip_modifier_duplicate`. ^rst-e9dbdcf682a32f14

**Extras**
**Duplicate **Shift-D****
Creates a duplicate of the modifier just below current one in the stack.

Reference anchor: `bpy.ops.sequencer.strip_modifier_copy`. ^rst-6aaa14c69e70bbc2

**Copy to Selected**
Copies the modifier from the [Active](../../../../glossary/index.md#^rst-ba5d4c21c3e5957a) strip to all selected strips.

Reference anchor: `bpy.ops.sequencer.strip_modifier_move_to_index`. ^rst-f8c4f27de95a5c4e

**Move to First/Last**
Moves the modifier to the first or last position in the modifier stack.

Reference anchor: `bpy.types.SequencerCompositorModifierData.show_group_selector`. ^rst-71b086f4b32d1bb7

**Show Node Group**
For [Compositor Modifiers](compositor.md#^rst-21cc0de912cf2fb1),
shows or hides the node group selector.

**[icon omitted: x] Remove Strip Modifier**
Removes the modifier from the modifier stack.
**[icon omitted: grip] Move Strip Modifier**
Drag to reorder modifiers in the stack.

Modifiers are evaluated from top to bottom, so changing their order affects the final result.

## Types

Section anchor. ^rst-4ac091cfef6c0e6c

Strip modifiers include built-in image and sound modifiers as well as custom
compositor modifier assets.

### Image Modifiers

Section anchor. ^rst-f5151e80272870b1

**Contents**
> Contents option: :maxdepth: 1
> Contents option: :class: toc-list
- [Brightness/Contrast Modifier](brightness_contrast.md)
- [Color Balance Modifier](color_balance.md)
- [Compositor Modifier](compositor.md)
- [Curves Modifier](curves.md)
- [Hue Correct Modifier](hue_correct.md)
- [Mask Modifier](mask.md)
- [Tone Map Modifier](tone_map.md)
- [White Balance Modifier](white_balance.md)
-----

**Contents**
> Contents option: :maxdepth: 2
> Contents option: :class: toc-list
- [Camera & Lens Effects Modifiers](camera_lens_effects/index.md)
- [Creative Modifiers](creative/index.md)
### Sound Modifiers

Section anchor. ^rst-d4fb1af63b264270

**Contents**
> Contents option: :maxdepth: 1
> Contents option: :class: toc-list
- [Echo Modifier](echo.md)
- [Pitch Modifier](pitch.md)
- [Sound Equalizer Modifier](sound_equalizer.md)

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/modifiers/index.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/video_editing/edit/montage/modifiers/index.html)
