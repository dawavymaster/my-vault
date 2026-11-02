---
title: "Tag Filter Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/utilities/text/tag_filter.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/tag_filter.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/tag_filter.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Tag Filter
Reference anchor: `bpy.types.GeometryNodeTagFilter`. ^rst-390d86ed80f4bfde

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/tag_filter.rst#L3).

# Tag Filter Node

Section anchor. ^rst-de022a123ce7e6ff

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeTagFilter.webp).
> Figure option: :align: center
> Figure option: :alt: Tag Filter node.
The *Tag Filter* node checks whether a list of tags matches a tag filter.

A tag filter consists of one or more tag names separated by commas. The node
returns true when any tag in the filter exists in the input tag list.

## Inputs

Section anchor. ^rst-eaf6780b0f39b54f

**Tag Filter**
Comma-separated list of tag names to match.

Whitespace around tag names is ignored. An empty filter matches all tag lists.

**Tags**
List of tags to evaluate.

## Outputs

Section anchor. ^rst-e06a9937a4631baf

**Match**
True when any tag in the *Tag Filter* exists in the input *Tags* list, otherwise false.

## Examples

Section anchor. ^rst-37ba67977337db6e

- `"metal"` matches tag lists containing `metal`.
- `"metal, painted"` matches tag lists containing either `metal` or `painted`.
- `""` (an empty filter) always matches.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/text/tag_filter.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/utilities/text/tag_filter.html)
