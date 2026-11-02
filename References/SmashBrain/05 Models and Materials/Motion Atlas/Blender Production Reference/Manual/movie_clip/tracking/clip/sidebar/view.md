---
title: "View"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: movie_clip/tracking/clip/sidebar/view.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/tracking/clip/sidebar/view.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/tracking/clip/sidebar/view.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# View

Section anchor. ^rst-f3e8c72dff812c7e

## Annotations

Section anchor. ^rst-605cb05b4a455367

Annotation tool strokes can be enabled/disabled with the checkbox in the panel header.
It is a standard annotations panel where annotation layers and frames can be controlled.
There is one difference in the behavior of the annotation tools from other areas --
when a new layer is created "on-demand" (when making a stroke without adding a layer before this)
the default color for the layer is set to pink. This heightens the color contrast to make
the stroke more noticeable on all kinds of movies.

Reference anchor: `bpy.types.SpaceClipEditor.annotation_source`. ^rst-a6ad4f696c7a59dc

**Data Source**
Determines the data-block type the current annotation layer is stored.

- :Clip: Store the current annotation layer with the active *Movie Clip* data-block.
- :Track: Store the current annotation layer with the active *Track* data-block.

**See also**
[tool-annotate](../../../../interface/annotate_tool.md#^rst-e2ad740a3ed4f064) for more information on general annotation layers.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/tracking/clip/sidebar/view.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/movie_clip/tracking/clip/sidebar/view.html)
