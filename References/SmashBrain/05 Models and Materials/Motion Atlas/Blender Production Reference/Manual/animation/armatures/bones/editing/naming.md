---
title: "Naming"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/armatures/bones/editing/naming.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/editing/naming.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/editing/naming.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `armature-editing-naming-bones`. ^rst-747a684673c293ca

# Naming

Section anchor. ^rst-852c4fb50df79a47

**UI reference**
:Mode:      All Modes
:Panel:     **Properties → Bone Properties**
You can rename your bones, either using the *Name* field in the *Bones Properties*.
It is also possible to rename by double-clicking bones in the Outliner.

Blender also provides you some tools that take advantage of bones named in a left/right
symmetry fashion, and others that automatically name the bones of an armature.

Reference anchor: `armature-editing-naming-conventions`. ^rst-42b7e2b2dcd06d0c

## Naming Conventions

Section anchor. ^rst-b376cdc2e2e9ca09

Naming conventions in Blender are not only useful for you in finding the right bone,
but also to tell Blender when any two of them are counterparts.

In case your armature can be mirrored in half (i.e. it is bilaterally symmetrical),
it is worthwhile to stick to a left/right naming convention.
This will enable you to use some tools that will probably save you time and effort
(like the *X-Axis Mirror* editing tool).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_editing_naming_example.png).
An example of left/right bone naming in a simple rig.

1. First you should give your bones meaningful base-names,
    like "leg", "arm", "finger", "back", "foot", etc.
1. If you have a bone that has a copy on the other side (a pair),
    like an arm, give it one of the following separators:

    - Left/right separators can be either the second position
    "L\ **_**\ calf_bone" or last-but-one "calf_bone\ **.**\R".
    - If there is a lower or upper case "L", "R", "left" or "right", Blender handles the counterpart correctly.
    See below for a list of valid separators.
    Pick one and stick to it as close as possible when rigging; it will pay off.

    Examples of valid separators:

    - (nothing): handLeft --> handRight
    - "_" (underscore): hand\ **_**\L --> hand\ **_**\R
    - "." (dot): hand\ **.**\l --> hand\ **.**\r
    - "-" (dash): hand\ **-**\l --> hand\ **-**\r
    - " " (space): hand LEFT --> hand RIGHT

    **Note**
    Note that all examples above are also valid with the left/right part placed before the name.
    You can only use the short "L"/ "R" code if you use a separator (e.g. "handL"/ "handR" will not work!).

1. Before Blender handles an armature for mirroring or flipping,
    it first removes the number extension, e.g. ".001".
1. You can copy a bone named "blah.L" and flip it over using [bpy.ops.armature.flip_names](naming.md#^rst-94d3382a03244c2f).
    Blender will name the copy "blah.L.001" and flipping the name will give you "blah.R".

Reference anchor: `bpy.ops.armature.autoside_names`. ^rst-e58e0fc3a93df666

## Auto-Name

Section anchor. ^rst-938c995a44a617de

**UI reference**
:Mode:      Edit Mode
:Menu:      **Armature → Names → Auto-Name Left/Right, Front/Back, Top/Bottom**
The three *AutoName* entries of the **Armature → Names** menu allow you to
automatically add a suffix to all selected bones, based on the position of their root
relative to the armature's origin and its local coordinates:

**AutoName Left/Right**
Will add the ".L" suffix to all bones with a *positive* X coordinate root,
and the ".R" suffix to all bones with a *negative* X coordinate root.
If the root is exactly at 0.0 on the X axis, the X coordinate of the tip is used.
If both joints are at 0.0 on the X axis, the bone will just get a period suffix, with no "L"/ "R"
(as Blender cannot decide whether it is a left or right bone...).
**AutoName Front/Back**
Will add the ".Bk" suffix to all bones with a *positive* Y coordinate root,
and the ".Fr" suffix to all bones with a *negative* Y coordinate root.
The same as with *AutoName Left-Right* goes for 0.0 Y coordinate bones...
**AutoName Top/Bottom**
Will add the ".Top" suffix to all bones with a *positive* Z coordinate root,
and the ".Bot" suffix to all bones with a *negative* Z coordinate root.
The same as with *AutoName Left-Right* goes for 0.0 Z coordinate bones...

Reference anchor: `bpy.ops.armature.flip_names`. ^rst-94d3382a03244c2f

## Flip Names

Section anchor. ^rst-788fdeb0a5e695b2

**UI reference**
:Mode:      Edit Mode
:Menu:      **Armature → Names → Flip Names**
You can flip left/right markers (see above) in selected bone names.
This can be useful if you have constructed half of a symmetrical rig
(marked for a left or right side) and duplicated and mirrored it,
and want to update the names for the new side.
Blender will swap text in bone names according to the above naming conventions,
and remove number extensions if possible.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/editing/naming.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/armatures/bones/editing/naming.html)
