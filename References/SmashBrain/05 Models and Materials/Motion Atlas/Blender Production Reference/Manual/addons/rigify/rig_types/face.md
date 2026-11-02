---
title: "Face"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: addons/rigify/rig_types/face.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/addons/rigify/rig_types/face.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/addons/rigify/rig_types/face.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Face

Section anchor. ^rst-0f84ed50402e44db

These rig types implement components of a modular face.

Reference anchor: `rigify.rigs.face.basic_tongue`. ^rst-0c75b41395e36ae2

## face.basic_tongue

Section anchor. ^rst-9f1c7592c21a4ac1

Generates a simple tongue, extracted from the original PitchiPoy [super_face](faces.md#^rst-f4675f7b527776c9) rig.

**B-Bone Segments (integer)**
Defines the number of b-bone segments each tweak control will be split into.
**Primary Control Layers**
Optionally specifies bone collections for the main control.

Reference anchor: `rigify.rigs.face.skin_eye`. ^rst-69f9a5bb7d393349

## face.skin_eye

Section anchor. ^rst-d2e8aecd6ff23d45

Implements a skin system [parent controller](skin.md#^rst-b9aab0de754125cb) that manages
two skin chains for the top and bottom eyelids in addition to generating the eye rotation mechanism.

The rig must have two child skin chains with names tagged with `.T` and `.B` symmetry
to mark the top and bottom eyelid, which are connected at their ends forming eye corners.
The chains are rigged to follow the surface of the eye and twist to its normal.

In addition, it creates target controls for aiming the eye, including a master control shared by
all eyes under the same parent rig. The eyelids are rigged to follow the movement of the eyeball
with adjustable influence.

**Eyeball and Iris Deforms**
Generates deform bones for the eyeball and the iris, the latter copying XZ scale from
the eye target control. The iris is located at the tail of the ORG bone.
**Eyelid Detach Option**
Generates a slider to disable the mechanism that keeps eyelid controls stuck to the surface of the eye.
**Split Eyelid Follow Slider**
Generates two separate sliders for controlling the influence of the eye rotation on X and Z eyelid motion.
**Eyelids Follow Default**
Depending on *Split Eyelid Follow Slider*, specifies the default values for the split follow sliders,
or fixed factors to be multiplied with the single common follow influence slider value.

Reference anchor: `rigify.rigs.face.skin_jaw`. ^rst-2c6483da999f6d2f

## face.skin_jaw

Section anchor. ^rst-a000c8ad04b9fc0b

Implements a skin system [parent controller](skin.md#^rst-b9aab0de754125cb) that manages
one or more loops of mouth skin chains in response to the movement of jaw and mouth controls.

The rig must have one or more child chain loops, each formed by four skin chains tagged
with `.T`/`.B` and `.L`/`.R` symmetrical names.

The lip loops are sorted into layers based on the distance from corners to the common
center and rigged with blended influence of the jaw and the master mouth control.
Other child rigs become children of the jaw.

**Bottom Lip Influence**
Specifies the influence of the jaw on the inner bottom lip with mouth lock disabled.
**Locked Influence**
Specifies the influence of the jaw on both lips of locked mouth.
**Secondary Influence Falloff**
Specifies the factor by which influence fades away with each successive lip loop
(for bottom lip loops the blend moves away from inner bottom lip to full jaw influence).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/addons/rigify/rig_types/face.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/addons/rigify/rig_types/face.html)
