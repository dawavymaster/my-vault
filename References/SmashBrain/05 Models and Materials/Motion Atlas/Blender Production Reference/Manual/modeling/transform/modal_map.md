---
title: "Transform Modal Map"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/transform/modal_map.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/transform/modal_map.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/transform/modal_map.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Transform Modal Map

Section anchor. ^rst-65b53bb22f23994d

During a transformation, some hotkeys can change the behavior of the operation.

You can check editing the keys of these modal modifiers in
**Blender Preferences → Keymap → Transform Modal Map**
(at the bottom of the keymap).

## Constraints

Section anchor. ^rst-bad05ffcbf0e5a6c

When moving, rotating or scaling, if you only want certain axes to be affected,
you can restrict the transformation to those axes.

By default the constraint keys are **X**, **Y** and **Z**.
This constraint can be restricted to a plane if **Shift**
is pressed or automatically detected if **MMB** is pressed.

It is worth noting that if you press the same constraint hotkey a second time,
you change the orientation from Local to Global or vice versa. Pressing a third time disables the constraint.

## Snapping

Section anchor. ^rst-5178940ccf0b6a11

Transform operations use the [snapping settings](../../editors/3dview/controls/snapping.md) set in the scene.
However, some options can be changed during the transformation.

### Snap Invert

Section anchor. ^rst-b6dc92868b1d1bc3

Even if the magnetic icon is disabled, you can still enable snapping during a transformation.
The default hotkey in this case is **Ctrl**.

### Set Snap Base

Section anchor. ^rst-13aedf796775259f

The Snap Base is automatically determined based on the [Snap Base](../../editors/3dview/controls/snapping.md#^rst-d62cb7e3a6db2d7a) options.
However, this automatic snap detection point of origin may not always align with the user's intentions.
Therefore, transform operations include a utility to set a new snap origin point during the transformation.
The new Snap Base will correspond to the snap point whose target is defined by the
[Snap Target](../../editors/3dview/controls/snapping.md#^rst-ea926413c6eb1f8f).

By default the hotkey is **B**.

**Note**
If only Snap to Increment is enabled as [Snap Target](../../editors/3dview/controls/snapping.md#^rst-ea926413c6eb1f8f),
the targets **Vertex**, **Edge**, **Face** and **Edge Center** will be used instead.

### Add Snap Point

Section anchor. ^rst-f70e0961e17b673c

While you're transforming a selection with snapping enabled,
you can press **A** whenever there's a highlighted snap target to
mark it. With multiple such targets marked, the selection will
then be snapped to their average location.

Marking a target more than once will give it more weight.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_controls_snapping_target-multiple.png).
Multiple snapping targets.

## Navigating

Section anchor. ^rst-7aece23ffc32db77

While performing a transformation, you can perform navigation actions such as zooming,
panning, or rotating by holding **Alt** then perform the desired action.

This behavior can be changed through the *Transform Navigation with Alt* setting
in the [Keymap](../../editors/preferences/keymap.md) Preferences.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/transform/modal_map.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/transform/modal_map.html)
