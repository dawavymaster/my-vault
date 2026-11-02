---
title: "Retime Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/utilities/retime.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/utilities/retime.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/utilities/retime.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Retime
# Retime Node

Section anchor. ^rst-653a4b9c1fe4fe15

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeRetime.webp).
> Figure option: :align: right
> Figure option: :alt: Retime Node.
The *Retime* node controls the timing of input sequences, animations, or time-based effects
by offsetting, skipping, or repeating frames.
It can be used to create time remapping effects such as slow motion, fast-forward, looping,
or rhythmic stutter effects within a compositing setup.

## Inputs

Section anchor. ^rst-b5966dcc54711a53

**Offset**
Adds or subtracts a constant frame offset from the input sequence.
Positive values delay the input, while negative values advance it.

**Step**
Skips frames by the specified step size.
For example, a value of 2 plays every other frame, effectively doubling playback speed.

**Speed**
Scales time globally, controlling how fast or slow the sequence progresses.
A value of 1.0 plays the sequence at normal speed, 0.5 at half speed, and 2.0 at double speed.

**Cyclic**
When enabled, the input sequence loops continuously when the retimed output exceeds
its original frame range.

**Cycle Length**
Defines the number of frames in one loop cycle when *Cyclic* is enabled.

## Outputs

Section anchor. ^rst-e1c65d5e7fad5950

**Frame**
The remapped frame output based on the specified timing parameters.
This output can be connected to nodes that take frame-based inputs to drive
animated or sequential effects.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/utilities/retime.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/utilities/retime.html)
