---
title: "Compositor Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: video_editing/edit/montage/modifiers/compositor.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/modifiers/compositor.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/modifiers/compositor.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Video Sequencer Modifiers; Compositor Modifier
Reference anchor: `bpy.types.SequencerCompositorModifierData`. ^rst-21cc0de912cf2fb1

# Compositor Modifier

Section anchor. ^rst-ad134cd3e1a870bf

Compositor modifier is powerful tool to create arbitrary effects. To use it, you need to open compositor editor
and change node subtree to sequencer. Then you can add new node tree and use it for any strip. These node trees
can be marked as [asset](../../../../files/asset_libraries/index.md) and reused across multiple .blend files.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/vse_compositor_modifier_example.png).
> Figure option: :alt: Compositor modifier setup
To learn more about how to use compositor, see [Compositing](../../../../compositing/index.md)

**Node Group**
The compositor node group used by the modifier.

The selector can be hidden by toggling
[bpy.types.SequencerCompositorModifierData.show_group_selector](index.md#^rst-71b086f4b32d1bb7).

Compatible node group inputs are automatically exposed as modifier properties,
allowing effects to be adjusted directly from the Sequencer without opening
the node editor.

> **Included source material:** [_common/masking.rst.frag — pinned source fragment](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/modifiers/_common/masking.rst.frag). Content remains in that linked source-shaped page; inclusion boundaries/options below are retained.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/modifiers/compositor.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/video_editing/edit/montage/modifiers/compositor.html)
