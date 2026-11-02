---
title: "Metadata"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/output/properties/metadata.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/output/properties/metadata.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/output/properties/metadata.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Metadata

Section anchor. ^rst-5a4fe1cd9c2e8011

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_output_properties_metadata_panel.png).
Metadata panel.

The *Metadata* panel includes options for writing metadata into render output.

**Note**
Only some image formats support metadata:
See [image formats](../../../files/media/image_formats.md).

**Metadata Input**
Where to grab metadata from.

- :Scene: Use metadata from the current scene.
- :Sequencer Strips: Use metadata from the strips in the Sequencer.

**Include**
**Date**
Includes the current date and time.
**Time**
Includes the current scene time and render frame at `HH:MM:SS.FF`.
**Render Time**
Includes the render time.
**Frame**
Includes the frame number.
**Frame Range**
Includes the start and end frame numbers.
**Memory**
Includes the peak memory usage.
**Hostname**
Includes the rendering machine's [hostname ](https://en.wikipedia.org/wiki/Hostname).
**Camera**
Includes the name of the active camera.
**Lens**
Includes the name of the active camera's lens value.
**Scene**
Includes the name of the active scene.
**Marker**
Includes the name of the last marker.
**Filename**
Includes the filename of the blend-file.
**Strip Name**
Includes the name of the foreground sequence strip.

## Note

Section anchor. ^rst-b080b40ba4e3aa7e

Includes a custom note.

**Hint**
It can be useful to use the *Note* field if you are setting up a render farm.
Since you can script any information you like into it,
such as an identifier for the render node or the job number.
For details on stamping arbitrary values,
see: [this page ](https://blender.stackexchange.com/questions/26643).

## Burn into Image

Section anchor. ^rst-5fedd1af69b5a88d

Add metadata as text to the render.

**Font Size**
Set the size of the text.
**Text Color**
Set the color and alpha of the stamp text.
**Background**
Set the color and alpha of the color behind the text.
**Include Labels**
Displays the labels before the metadata text. For example,
"Camera" in front of the camera name, etc.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/output/properties/metadata.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/output/properties/metadata.html)
