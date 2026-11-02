---
title: "Get Nested Bundle Paths Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: interface/controls/nodes/types/utilities/bundles/get_nested_bundle_paths.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/bundles/get_nested_bundle_paths.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/bundles/get_nested_bundle_paths.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../../README.md) and [full license](../../../../../../../LICENSE.txt).

**Source index terms:** Nodes; Get Nested Bundle Paths Node
Reference anchor: `bpy.types.NodeGetNestedBundlePaths`. ^rst-a533f2abbe8ccb0a

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/bundles/get_nested_bundle_paths.rst#L3).

# Get Nested Bundle Paths Node

Section anchor. ^rst-c7e30776f3f86715

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_NodeGetNestedBundlePaths.webp).
> Figure option: :align: right
> Figure option: :alt: Get Nested Bundle Paths node.
The *Get Nested Bundle Paths* node searches a bundle and any nested bundles,
returning the paths to items that match the specified filter.

This is useful for locating typed bundles or values without requiring them
to exist at a fixed location within the bundle hierarchy.

**Tip**
This node searches recursively through nested bundles, making it useful
for locating typed bundles regardless of where they are stored in the
bundle hierarchy.

## Inputs

Section anchor. ^rst-3c913407e636edd1

**Bundle**
Bundle to search.

**Mode**
Determines which bundle items are matched.

- :All: Return the paths to all items.
- :Bundle Type: Return the paths to typed bundles matching the specified type.
- :Data Type: Return the paths to values with the specified data type.

**Pattern Mode **Bundle Type****
How bundle types are matched.

**:Exact:**
Match bundles whose type exactly matches the specified type.
**:Wildcard:**
Match bundles whose type matches the specified pattern.

The pattern may contain a single wildcard character (`*`).

**Bundle Type **Bundle Type****
Bundle type or pattern to search for.

**Data Type **Data Type****
Data type of bundle values to search for.

## Outputs

Section anchor. ^rst-e6899a0e2436ac9b

**Paths**
List of paths to the matching bundle items.

---

[Reference library index](../../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/bundles/get_nested_bundle_paths.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/interface/controls/nodes/types/utilities/bundles/get_nested_bundle_paths.html)
