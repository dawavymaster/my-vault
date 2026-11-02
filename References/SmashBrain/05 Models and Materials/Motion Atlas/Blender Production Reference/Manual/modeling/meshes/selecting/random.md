---
title: "Select Random"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/selecting/random.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/selecting/random.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/selecting/random.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.ops.mesh.select_random`. ^rst-6731193bcfc5674b

# Select Random

Section anchor. ^rst-66bae79ecddbb21a

**UI reference**
:Mode:      Object Mode and Edit Mode
:Menu:      **Select → Select Random**
Adds random items to the selection.

## Options

Section anchor. ^rst-3704ad8064961456

**Ratio**
The ratio of items that should end up selected, e.g. 0.5 to select half of all items
(that are not [hidden](../../../scene_layout/object/editing/show_hide.md)).

Note that the existing selection is ignored: if half of the items are already selected,
setting *Ratio* to 0.1 won't deselect anything, nor will it select 10% of the unselected
items. Instead, it always picks 10% of *all* visible items and adds them to the selection.
**Random Seed**
A number that influences which specific items get picked.
**Action**
- :Select: Add random items to the selection.
- :Deselect: Remove random items from the selection.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/selecting/random.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/selecting/random.html)
