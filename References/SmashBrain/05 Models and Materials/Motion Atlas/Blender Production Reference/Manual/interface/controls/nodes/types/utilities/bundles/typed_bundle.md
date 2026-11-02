---
title: "Add Typed Bundle"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: interface/controls/nodes/types/utilities/bundles/typed_bundle.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/bundles/typed_bundle.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/bundles/typed_bundle.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../../README.md) and [full license](../../../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.node.add_typed_bundle`. ^rst-e62b7c2b773b4a53

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/bundles/typed_bundle.rst#L2).

# Add Typed Bundle

Section anchor. ^rst-084a129b2dd141f2

**UI reference**
:Editor:    Geometry Node Editor
:Menu:      **Add → Utilities → Bundle → Typed Bundle**
Adds a [Combine Bundle](combine_bundle.md) node configured as a typed bundle.

The operator creates a *Combine Bundle* node containing the required
`Type` string item and initializes it with the chosen bundle type.
Additional bundle items can then be added as needed.

## Inputs

Section anchor. ^rst-5a5f0c955a473853

**Type**
String identifying the type of the bundle.

**Important**
Typed bundles reserve the string item named `Type` to identify the
bundle type.

Renaming or removing this item, or using the name `Type` for another
string item, will prevent the bundle from being recognized as a typed
bundle.

**See also**
See [Typed Bundles](index.md#^rst-3cc4f87cd5dbf790) for more information about typed bundles.

---

[Reference library index](../../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/bundles/typed_bundle.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/interface/controls/nodes/types/utilities/bundles/typed_bundle.html)
