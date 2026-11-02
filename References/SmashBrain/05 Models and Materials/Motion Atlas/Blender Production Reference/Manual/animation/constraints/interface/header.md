---
title: "Header"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/constraints/interface/header.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/interface/header.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/interface/header.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.Constraint.mute`. ^rst-d90bd583db0ae045

# Header

Section anchor. ^rst-32d8e68b7030784a

Every constraint has a header at the top:

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_interface_header_example.png).
Constraint header

**[icon omitted: rightarrow] / [icon omitted: downarrow_hlt] Expand/Collapse**
Show or hide the settings of the constraint. Collapsed constraints remain active.

**Icon**
Icon representing the constraint's type. If this icon is red, one or more settings are not
correctly filled in and the constraint has no effect.

Reference anchor: `bpy.types.Constraint.name`. ^rst-65dea5330ebafbbb

**Name**
Initially this is simply the constraint type, but it can be customized to something
more specific.

Reference anchor: `bpy.types.Constraint.enabled`. ^rst-e01dbaf185fc0165

**[icon omitted: hide_off] Enabled**
Enable or disable the constraint. Disabling a constraint turns off its effects while keeping
its settings around for the future.

Another way of disabling a constraint is to set its [Influence](common.md#^rst-e330c41721f9e171)
to zero. Unlike the *Enabled* setting, this can be animated.

**[icon omitted: downarrow_hlt] Extras**
Reference anchor: `bpy.ops.constraint.apply`. ^rst-a03cd68e22fe276c

**Apply **Ctrl-A****
Applies the constraint's result to the object's/bone's own transformation,
then deletes the constraint.

**Warning**
Applying a constraint that is not first in the stack will ignore the constraints before it,
which may produce undesired results.

**See also**
[Apply Visual Transform](../../../scene_layout/object/editing/apply.md#^rst-d685e675c4204bd2) to apply the combined
result of all constraints without deleting them.

Reference anchor: `bpy.ops.constraint.copy`. ^rst-a51890ea9ddb5f1d

**Duplicate **Shift-D****
Creates a copy of the constraint just below current one.

Reference anchor: `bpy.ops.constraint.copy_to_selected`. ^rst-eb0ae1a5de20b325

**Copy to Selected**
Copies the constraint from the [Active](../../../glossary/index.md#^rst-ba5d4c21c3e5957a) object to all selected objects.

Reference anchor: `bpy.ops.constraint.move_to_index`. ^rst-ca0157dce70baff4

**Move to First/Last**
Moves the constraint to the first or last position in the stack.

Reference anchor: `bpy.ops.constraint.delete`. ^rst-7e658940ee5ec0bd

**[icon omitted: x] Delete **X**, **Delete****
Delete the constraint from the stack.
Its settings will be lost and it will no longer affect the object/bone.

**[icon omitted: grip] Move**
Drag to move the constraint up or down in the [stack](stack.md).
Since the stack is evaluated from top to bottom,
moving a constraint can significantly affect the final outcome.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/interface/header.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/constraints/interface/header.html)
