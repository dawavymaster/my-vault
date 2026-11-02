---
title: "Using The Compositor"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/usage.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/usage.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/usage.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

# Using The Compositor

Section anchor. ^rst-28cfa01bce4dea01

The Compositor provides a node-based workflow for processing and combining
images. Node groups can perform tasks such as color correction, filtering,
blending, keying, masking, stylization, and other image-processing operations.

In addition to the standard Compositor editor, compositor node groups can be
used directly in the Video Sequencer through compositor strips and compositor
modifiers. This allows node-based effects to be integrated into editing
workflows without leaving the Sequencer.

Reference anchor: `compositor-node-gizmos`. ^rst-96ce3f8e2a0783bc

## Node Gizmos

Section anchor. ^rst-b650010f3e3ca633

Some compositor nodes provide interactive gizmos for adjusting their
properties directly in the image.

Node gizmos are available in both:

- The [Compositor backdrop](sidebar.md#^rst-75220d8ec8f1a9fb)
when [Active Node](../editors/compositor.md#^rst-cb28662db10175cf)
is enabled in the Compositor's gizmo popover.
- The built-in *Viewer Node* image in the
[Image Editor](../editors/image/index.md) when
[Active Node](../editors/image/introduction.md#^rst-fe4a2953fa0da24f)
is enabled.

To use node gizmos:

1. Connect the node to a [Viewer Node](types/output/viewer.md)
    or make it the active viewer.
1. Display either the compositor backdrop or the built-in *Viewer Node* image.
1. Enable the *Active Node* gizmo if it is not already enabled.
1. Drag the displayed gizmos to adjust the node interactively.

Changes made with the gizmos are immediately reflected in the node's
properties and the compositor output.

**Note**
When multiple Compositor editors are open, the Image Editor displays the
gizmos from the node editor that was used most recently.

## Video Sequence Strips & Modifiers

Section anchor. ^rst-624893feb11290ee

Compositor functionality can be used in the Sequencer in two ways:

- [Compositor Strips](../video_editing/edit/montage/strips/compositor.md#^rst-afef1bc576fcd53b) process one or more
strips through a compositor node group and output the result as a strip.
- [Compositor Modifiers](../video_editing/edit/montage/modifiers/compositor.md#^rst-21cc0de912cf2fb1) apply compositor
node groups as modifiers to existing strips.

Both workflows use compositor node groups and support many of the same
compositor nodes and operations available in the regular Compositor editor.

### Compositor Strips

Section anchor. ^rst-4e140853aeb1a5cd

Compositor strips create effects directly in the Sequencer timeline.

They can be used for transitions, stylized effects, color processing,
image manipulation, blurs, distortions, overlays, and custom workflows.

Depending on the strip type, compositor strips can process:

- A single strip.
- Two input strips for transitions and blend effects.
- No inputs for fully procedural effects.

### Compositor Modifiers

Section anchor. ^rst-3f2744a1dd88b08b

Compositor modifiers apply a compositor node group directly to an existing strip.

Unlike compositor strips, modifiers do not create a separate strip in the timeline.
Instead, the effect is evaluated as part of the strip itself.

This is useful for reusable effects such as:

- Color correction.
- Glows and blurs.
- Stylization effects.
- Distortion and warping.
- Overlays and masks.

### Node Groups

Section anchor. ^rst-4967c640e707d329

Both compositor strips and modifiers use compositor node groups.

The available inputs depend on the compositor strip or modifier type.

**Note**
- The first node group output socket must use the `Color` type.
- Some strip types automatically provide image inputs to matching sockets.
- If a compositor strip does not contain a `Float` input socket,
the strip Fade control has no effect.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/usage.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/usage.html)
