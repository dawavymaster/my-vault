---
title: "Import SVG as Curves (.svg)"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: files/import_export/svg_curve.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/import_export/svg_curve.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/import_export/svg_curve.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.ops.import_curve.svg`. ^rst-ef18b39229e4215e

# Import SVG as Curves (.svg)

Section anchor. ^rst-afc77e35b9d61557

**UI reference**
:Category:  Import-Export
:Menu:      **File → Import → SVG as Curves (.svg)**
Imports a SVG (Scalable Vector Graphics) file as one or more curve objects.

SVG files contain vector-based shapes commonly created in illustration programs
such as Inkscape or Adobe Illustrator. When imported into Blender, the paths in
the SVG file are converted into [curve objects](../../modeling/curves/introduction.md).
Each SVG path typically becomes a separate spline within the resulting curve object.

This allows vector artwork to be used for modeling, extrusion, or motion graphics
workflows. For example, imported curves can be extruded to create 3D text or
logos, used as paths for animation, or converted to meshes.

**Note**
Currently the importer only supports SVG path geometry. Other SVG features such as
gradients, fills, strokes, text objects, images, and filters are ignored during import.

**Note**
Imported curves are created in the XY plane and scaled according to the SVG document
units. Additional scaling or orientation adjustments may be required depending on
the source file.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/import_export/svg_curve.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/files/import_export/svg_curve.html)
