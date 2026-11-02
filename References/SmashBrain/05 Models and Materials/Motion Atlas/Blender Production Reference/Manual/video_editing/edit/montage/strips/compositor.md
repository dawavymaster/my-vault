---
title: "Compositor Strip"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: video_editing/edit/montage/strips/compositor.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/compositor.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/compositor.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.types.CompositorStrip`. ^rst-afef1bc576fcd53b

# Compositor Strip

Section anchor. ^rst-8310bebf13fbd066

The *Compositor* strip applies a [Compositor](../../../../compositing/index.md) node group
directly inside the Video Sequence Editor.

Unlike built-in effect strips with fixed behavior, compositor strips allow creating
custom effects, transitions, and procedural visuals using compositor nodes.
The effect behavior depends entirely on the assigned node group.

Compositor strips can operate as:

- A transition between two strips.
- A single-input effect applied to one strip.
- A procedural effect with no strip inputs.

The type is determined automatically from the selected strips when the strip is created.

## Add

Section anchor. ^rst-d39a1f0f4fa91c41

**UI reference**
:Mode:      Sequencer
:Menu:      **Add → Compositor**
The type of compositor strip created depends on the current strip selection.

The selected strips become the inputs of the compositor effect and can later be
reassigned using the same workflow as other VSE effect strips.
For two-input compositor strips, the inputs can also be swapped.

- **No Strips Selected** -- Creates a compositor strip without inputs.
- **One Strip Selected** -- Creates a single-input compositor effect.
- **Two Strips Selected** -- Creates a two-input compositor effect or transition.

## Properties

Section anchor. ^rst-2dfeacc64da3dc7f

**Node Group**
The compositing node group to use.

**Node Group Inputs**
Inputs exposed by the selected node group are displayed here.
The available properties and their behavior depend on the node group's interface.

**Input 1**
The first strip used as an input for the compositor effect.

**Input 2**
The second strip used as an input for the compositor effect.

Only available for two-input compositor strips.

**Default Fade**
Automatically drives the *Effect Fader* compositor input from `0.0` to `1.0` across the strip duration.

When disabled, the *Effect Fader* value becomes manually editable,
allowing custom animation using keyframes or drivers.

**Effect Fader**
Controls the blend amount of the effect.

Typically, a value of `0.0` represents the start or disabled state of the effect,
while `1.0` represents the fully applied state.

This property is only available when *Default Fade* is disabled.

## Node Group

Section anchor. ^rst-9989180b33630bb6

The compositor strip uses a compositor node group to define its behavior.

The node group selector is available in the strip properties.

### Group Inputs

Section anchor. ^rst-73ab0d6f653101ec

The available node group inputs depend on the compositor strip type.

**Note**
- The first node group output socket must be a `Color` type.
- If the node group does not contain a `Float` input socket,
the strip Fade control has no effect.

#### Zero-Input Effects

Section anchor. ^rst-19c4b1fe1befccb3

Used for procedural effects such as gradients, textures, or generated visuals.

The node group contains:

**Effect Fader**
A float value automatically animated from `0` to `1` over the strip duration.

#### Single-Input Effects

Section anchor. ^rst-5e2f0fff2f5a86e2

Used for screen-space processing effects such as blur, glow, or stylization.

The node group contains:

**Input**
The image from the input strip.

**Effect Fader**
A float value automatically animated from `0` to `1` over the strip duration.

#### Two-Input Effects

Section anchor. ^rst-a22746ee4d0e0cb8

Used for transitions and combining two strips together.

The node group contains:

**Input 1**
The first strip input.

**Input 2**
The second strip input.

**Effect Fader**
A float value automatically animated from `0` to `1` over the strip duration.

## Usage

Section anchor. ^rst-764eda92b2fadba8

Compositor strips support all compositor nodes that operate on image data,
allowing custom effects directly in the timeline.

Typical use cases include:

- Custom transitions.
- Stylized screen-space effects.
- Color processing pipelines.
- Procedural overlays and gradients.
- Glows, blurs, and distortion effects.
- Multi-layer image compositing.

**Note**
Compositor strips process images in screen space after strip transformations
are applied.

This differs from strip modifiers, which process strips in their local image space
before transformations.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/compositor.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/video_editing/edit/montage/strips/compositor.html)
