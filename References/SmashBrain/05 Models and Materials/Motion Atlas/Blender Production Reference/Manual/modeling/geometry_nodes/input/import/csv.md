---
title: "Import CSV Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/input/import/csv.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/input/import/csv.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/input/import/csv.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Import CSV
Reference anchor: `bpy.types.GeometryNodeImportCSV`. ^rst-621fd8b1d009905b

# Import CSV Node

Section anchor. ^rst-301d64ca17c89667

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeImportCSV.webp).
> Figure option: :align: right
> Figure option: :alt: Import CSV node.
The *Import CSV* node reads data from a CSV (Comma-Separated Values) file and generates a point cloud.
The first row (header) must contain unique names for each column. After the first line each row in the
file becomes a point, with numeric columns imported as attributes.

Attribute names are taken from the header row, and types are inferred from the first value in each
column:

- Integer values create integer attributes.
- Float values create float attributes.

**Note**
Only integer and float columns are supported. Other types, such as strings, are ignored.

This node is useful for visualizing external datasets in Geometry Nodes,
such as for scientific visualization or procedural generation based on tabular data.

## Inputs

Section anchor. ^rst-84f809ce266185ae

**Path**
The path to the CSV file. The file must be structured with one row per point and values separated by a delimiter.

**Delimiter**
The character used to separate values within each row of the CSV file,
such as a comma (`,`), semicolon (`;`), or tab character.

**Tip**
Tab characters can be inserted using the [Special Characters Node](../../utilities/text/special_characters.md).

## Outputs

Section anchor. ^rst-6d41f437e423d226

**Point Cloud**
A point cloud geometry where each row of the CSV file corresponds to a point.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/input/import/csv.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/input/import/csv.html)
