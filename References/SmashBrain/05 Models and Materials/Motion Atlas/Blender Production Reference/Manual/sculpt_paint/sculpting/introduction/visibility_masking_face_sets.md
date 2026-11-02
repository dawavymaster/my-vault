---
title: "Visibility, Masking & Face Sets"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/sculpting/introduction/visibility_masking_face_sets.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/introduction/visibility_masking_face_sets.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/introduction/visibility_masking_face_sets.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Visibility, Masking & Face Sets

Section anchor. ^rst-81ef8535d2e4f08e

## Visibility Control

Section anchor. ^rst-24f16c5c6c78e5f2

Parts of the mesh can be hidden in Sculpt Mode.
Because hidden faces cannot be sculpted, hiding makes it easier to isolate what you want to work on.
Hiding geometry also improves the viewport performance.

Hiding is shared between all modes, except Object Mode
(i.e. hiding/showing of faces in one mode will hide the same faces in other modes too).

Unlike [Selection Masking](../../selection_visibility.md) in other painting modes,
Sculpt Mode primarily uses Masks and Face Sets to easily control the mesh visibility
and which faces can currently be edited.
The exception is the [Clipping Region](../../selection_visibility.md#^rst-290599a5ada8e645), which can be used in any mode.

The most common shortcuts are **H** to hide the face set under the cursor
and **Shift-H** to isolate the face set under the cursor (or show everything).

[Inverting the visibility](../editing/sculpt.md#^rst-be9c39fca6c8267e)
and [showing all](../editing/sculpt.md#^rst-a94120b856e84cb4) is also available in the **Alt-W** pie menu.

Modifying visibility can also be done via the [Hide Gesture Tools](../tools/hide_tools.md).

**See also**
More information for controlling the visibility at [Show & Hide](../editing/sculpt.md).

Reference anchor: `sculpt-masks`. ^rst-9ec2eac94502c687

## Masks

Section anchor. ^rst-da92c04443e61442

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpting_editing_mask_example.jpg).
A mask is used to control which vertices of the mesh are influenced by sculpting and painting.
The mask can for example be created/edited via the [Mask Gesture Tools](../tools/mask_tools.md)
and [Mask by Color](../tools/mask_by_color.md) tool.

Internally, masks are stored using the `sculpt_mask` [Attributes](../../../modeling/geometry_nodes/attributes_reference.md).

### Clear & Invert

Section anchor. ^rst-ffcd94006449b571

Creating masks follows a slightly different mental model than selecting in other modes.
For example **Shift-LMB** is used for smoothing instead of adding to a mask.

Masking is also conceptually inverted to selection
(i.e. You **cannot** edit masked vertices. But you **can** edit selected vertices).

Instead a mask is typically always added to the current mask with **LMB** and subtracted with **Ctrl-LMB**.
So if you wish to edit the masked surfaces, you'll need to use the [Invert](../editing/mask.md#^rst-a097af5d2ad70313) operator,
In the case of masking everything that is visible,
the best workflow is to first [Clear](../editing/mask.md#^rst-2225b55bf828ce3d) and then [Invert](../editing/mask.md#^rst-a097af5d2ad70313) the mask.

Both these operators can be quickly accessed in the **A** pie menu.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpting_editing_mask_pie.png).
**See also**
More information about editing and using masks at the [Mask Menu](../editing/mask.md)

Reference anchor: `face_sets`. ^rst-d683156ac3ce4984

## Face Sets

Section anchor. ^rst-5f044d8c0e9af228

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpting_editing_face_set_example.png).
Face sets are used to group your mesh into differently colored faces,
which can then be quickly hidden or shown like mentioned above.
They can also be used for fast mask creation via the [Mask Expand](../editing/expand.md#^rst-f15e772ad955a391).
[Face Set Expand](../editing/expand.md#^rst-9eab899ad7e6f437) is also useful for creating, editing and joining face sets.

More options can be found in the **Alt-W** pie menu.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpting_editing_face_set_pie.png).
Otherwise Face Sets can be created/edited with the
[Draw Face Sets](../brushes/draw_facesets.md) brush,
[Mask Gesture Tools](../tools/mask_tools.md).
They can also be edited with the
[Edit Face Set](../tools/edit_face_set.md) tool.

**See also**
More information about editing and using face sets at the
[Face Sets Menu](../editing/face_sets.md)

Internally, face sets are stored using the `sculpt_face_set` [Attributes](../../../modeling/geometry_nodes/attributes_reference.md).

## Auto-Masking

Section anchor. ^rst-f74ea18174f976a8

[Auto-Masking](../controls.md) is also a fast way of only editing specific geometry
without having to manually create a new mask or hide geometry.
This feature is especially useful in combination with face sets.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpting_automasking_panel.png).
## Display Settings

Section anchor. ^rst-bde8f70f1b53559f

The mask and face sets display can be toggled and adjusted in the [Mask Display Settings](../editing/mask.md#^rst-02a2f3055411495c).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpting_viewport_overlays.png).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/introduction/visibility_masking_face_sets.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/sculpting/introduction/visibility_masking_face_sets.html)
