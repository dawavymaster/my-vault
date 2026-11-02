---
title: "Spines"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: addons/rigify/rig_types/spines.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/addons/rigify/rig_types/spines.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/addons/rigify/rig_types/spines.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Spines

Section anchor. ^rst-a82ca1f96dc9fc8f

These rigs are used to generate spine structures, including the head and tail.

Reference anchor: `rigify.rigs.spines.super_spine`. ^rst-641d01d044112f31

## spines.super_spine

Section anchor. ^rst-b267410efd884d4e

Will create a complete bendy and stretchy b-bones spine system based on bone numbers of
your bone chain and user defined options.

This is a composite wrapper of [spines.basic_spine](spines.md#^rst-7a177a40b9b38bf9), [spines.super_head](spines.md#^rst-5f159945994e5537) and [spines.basic_tail](spines.md#^rst-0a5dacae7ce973eb).
Note that for the tail, the direction of the bones is reversed compared to the separate rig.

Requirement: A chain of at least three connected bones (base system).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_rigging_rigify_rig-types_spines-required.png).
Spine required bones.

**Pivot Position (integer)**
Defines the pivot position for torso and hips.
**Head (Boolean)**
When checked neck and head systems will be added to your spine rig.

**Neck Position (integer)**
Defines the bone where the neck system starts. The last bone will always be the head system.
If neck position is the last bone of the chain, then only the head system will be created ignoring the neck.
**Tail (Boolean)**
When checked tail system will be added to your spine rig.

**Tail Position (integer)**
Defines the bone where the tail system starts. The next bone will always be the hips system.
**X, Y, Z (Boolean)**
When generating a tail, specifies which local axis rotations should be replicated along the chain.
**Assign Tweak Layers**
If enabled, allows placing the Tweak controls in different bone collections from the IK bones.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_rigging_rigify_rig-types_spines-default.png).
Spine default bones.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_rigging_rigify_rig-types_spines-example.png).
Spine with tail bones.

Reference anchor: `rigify.rigs.spines.basic_spine`. ^rst-dd41acb44f457597

## spines.basic_spine

Section anchor. ^rst-7a177a40b9b38bf9

Defines a bendy and stretchy b-bones spine.

**Pivot Position (integer)**
Defines the pivot position for torso and hips.
**Assign Tweak Layers**
If enabled, allows placing the Tweak controls in different bone collections from the IK bones.
**FK Controls**
Specifies whether to generate an FK control chain.
**Assign FK Layers**
If enabled, allows placing the FK chain in different bone collections from the IK bones.

Reference anchor: `rigify.rigs.spines.basic_tail`. ^rst-0ad6f9e2eb01b0fa

## spines.basic_tail

Section anchor. ^rst-0a5dacae7ce973eb

Defines a bendy and stretchy b-bones tail.

**X, Y, Z (Boolean)**
Specifies which local axis rotations should be replicated along the chain from each control
bone to the following one.
**Assign Tweak Layers**
If enabled, allows placing the Tweak controls in different bone collections from the IK bones.

Reference anchor: `rigify.rigs.spines.super_head`. ^rst-89f55b026c8fe551

## spines.super_head

Section anchor. ^rst-5f159945994e5537

Defines a head rig with follow torso controls.

**Assign Tweak Layers**
If enabled, allows placing the Tweak controls in different bone collections from the IK bones.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/addons/rigify/rig_types/spines.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/addons/rigify/rig_types/spines.html)
