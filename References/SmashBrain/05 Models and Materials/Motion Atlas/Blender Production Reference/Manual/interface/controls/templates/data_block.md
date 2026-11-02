---
title: "Data-Block Menu"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: interface/controls/templates/data_block.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/templates/data_block.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/templates/data_block.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `ui-data-block`. ^rst-00f0f25bd9d2ab5a

# Data-Block Menu

Section anchor. ^rst-52c2961c5031a327

Lets you select a [Data-Block](../../../files/data_blocks.md) (such as a material)
in order to link it to something else (such as an object).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_templates_data-block_menu.png).
> Figure option: :align: right
A data-block menu with a search field.

**Type**
Shows an icon indicating the data-block type. Clicking the image or the down arrow opens the popup menu.
Dragging the image lets you apply the data-block to something else. (For example, you can drag a
material onto an object in the 3D Viewport to [assign](../../../render/materials/assignment.md) it.
Dragging onto [ui-data-id](data_block.md#^rst-eb3d55a97429e6ec) fields is also possible.)

**List**
Lists the data-blocks available in the current blend-file, or provides a
link to select an item from.

The menu may display preview images, a search field, and state icons to
indicate whether a data-block is linked from another blend-file, is a
library override, or is marked as an asset. These icons make it easier to
distinguish data-blocks with the same name. Collection entries may also
display their assigned color tag.

**Note**
Data-blocks with names that begin with `.` are hidden from the list, unless a string
that also starts with `.` is entered into the search field, or the
[Show Hidden Files/Data-Blocks](../../../editors/preferences/save_load.md#^rst-aec1558ad96e8f89)
user preference is enabled.

**Name**
Displays, and allows [editing](../../../files/data_blocks.md#^rst-7deacc69a9fed796) of, the name of the selected
data-block.
**User Count**
Displays the number of [users](../../../glossary/index.md#^rst-5d5dd8ca44624028) of the data (if there's more than one user).
Clicking it will create a single-user copy.

As an example, if three separate objects referenced the same material, the material's user count would be 3.
Changing the material would affect all three objects. If you now selected an object and clicked the user count,
the object would receive its very own copy of the material, which can be modified independently of the original
that's still used by the other two.

**Fake User (shield icon)**
If a data-block has no [real users](../../../glossary/index.md#^rst-98c1153475097ec8), it'll normally be cleaned up
(deleted) when saving the blend-file. To prevent this, you can give it a fake user;
that way, it's guaranteed to "survive." Data-blocks with a fake user have an "F"
prefix in the drop-down list.

The [Outliner](../../../editors/outliner/introduction.md) can show an overview of all data-blocks
without real users in the blend-file. Simply change its Display Mode to Orphan Data.
**New/Add (files icon)**
Creates a new data-block (or duplicates the current one) and selects it.
**Open File (folder icon)**
Opens the [File Browser](../../../editors/file_browser.md), for importing an image for example.
**Unpack File (bin icon)**
[Unpack](../../../files/blend/packed_data.md#^rst-7273a3e12e2cff40) the file packed into the current blend-file to an external one.
**[icon omitted: x] (Unlink Data-block)**
Clears the link. **Shift-LMB** to set the users to zero
allowing the data to be fully deleted from the blend-file.

Sometimes there is a [list](list_view.md#^rst-30b0b2b861105e66) of applied data-blocks
(such as a list of materials used on the object).

**See also**
Data-blocks are discussed further in the [Data System chapter](../../../files/data_blocks.md).

## Preview

Section anchor. ^rst-7b55915bca1cb0df

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_templates_data-block_preview.png).
> Figure option: :align: right
A Data-Block menu with preview.

Some data-block menus have large preview images in their drop-down
instead of just icons and names.

> Source layout/condition: `container lead`. Content below is preserved without Sphinx layout/conditional evaluation.
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/templates/data_block.rst#L89).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/templates/data_block.rst#L92).

Reference anchor: `ui-data-id`. ^rst-eb3d55a97429e6ec

## Data ID

Section anchor. ^rst-842395425abf0912

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_templates_data-block_data-id.png).
> Figure option: :align: right
A Data ID field.

A Data ID field is similar to a Data Block Menu, but is only for selecting
(and not for other features like creating new data or managing users).

It can show the following elements:

**Type**
The icon on the left specifies the accepted data-block type.
**Name**
The text field functions as a search field by matching elements in the list.
Press **Tab** to auto-complete names up to the level where a match is found.
If more than one match exists, you have to continue typing.
If you type an invalid name, the value will remain unchanged.
**List**
Lets you select the data-block directly.

Like the Data-Block Menu, entries may display state icons indicating whether
a data-block is linked, a library override, or an asset.
**Eyedropper**
In some Data IDs there is an [ui-eyedropper](../buttons/eyedropper.md#^rst-6e0d811aeeb7f6c1)
available through the pipette icon on the right side.
**[icon omitted: x] (Clear Button String)**
Click the [icon omitted: x] button on the right to clear the reference.

### ID Sub-Data

Section anchor. ^rst-d1af3e47a9cd8bd0

Related types of ID sub-data may become available to select,
depending on the data-block type and its intended usage.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_templates_data-block_subids.png).
Sub-data Example.

**Vertex Group**
If the selected Object in the *Target* field is a mesh or a lattice,
an additional field may be displayed to select one of its vertex groups.
**Bone**
If the selected Object in the *Target* field is an armature,
an additional field may be displayed to select one of its bones.

**Head/Tail**
Once a bone is selected, a numeric field may become available for specifying a point
along the bone.
A value of **0.0** corresponds to the bone's head, while a value of **1.0** corresponds to its tail.
Any values between these will result in linear interpolation (so a value of **0.5** matches
the bone's center).

**Use B-Bone Shape**
If the bone is a [bendy bone](../../../animation/armatures/bones/properties/bendy_bones.md),
clicking on this button will make the point follow the curvature of the B-spline between head and tail,
rather than simply going in a straight line.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/templates/data_block.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/interface/controls/templates/data_block.html)
