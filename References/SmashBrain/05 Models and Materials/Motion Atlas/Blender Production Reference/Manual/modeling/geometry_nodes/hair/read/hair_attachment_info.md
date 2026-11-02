---
title: "Attachment Info"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/hair/read/hair_attachment_info.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/read/hair_attachment_info.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/read/hair_attachment_info.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Attachment Info
# Attachment Info

Section anchor. ^rst-ff7b03ed62874cd0

The *Attachment Info* node retrieves information about how hair curves are
attached to a surface mesh.

This includes the surface geometry, the stored attachment coordinates, and the
surface normal at each attachment point. The node can also be used to determine
whether the attachment data is valid.

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Hair Curves**
Hair curves with stored surface attachment information.

## Outputs

Section anchor. ^rst-90d4a89488536b1c

**Surface Geometry**
Surface geometry the curves are attached to.

**Surface Exists**
Whether the attached surface geometry exists.

**Attachment UV**
UV coordinates of each curve's attachment point on the surface.

**Attachment is Valid**
Whether each curve has valid attachment data.

This output can be used to detect missing or invalid attachments, for
example after removing or replacing the surface geometry.

**Surface Normal**
Surface normal evaluated at each curve's attachment point.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/read/hair_attachment_info.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/hair/read/hair_attachment_info.html)
