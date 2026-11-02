---
title: "File Output Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/output/file_output.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/output/file_output.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/output/file_output.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; File Output
Reference anchor: `bpy.types.CompositorNodeOutputFile`. ^rst-dbb0ebffbf8f662a

# File Output Node

Section anchor. ^rst-633c91b4a84c39f4

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeOutputFile.webp).
> Figure option: :align: right
> Figure option: :width: 220px
> Figure option: :alt: File Output Node.
The *File Output* node writes one or more images to disk during rendering or compositing.
Each connected input is saved to the specified directory and filename,
with the frame number appended to create a sequence.
For example: [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/output/file_output.rst).

This node can be used to:

- Automatically save the final image after a render.
- Save intermediate results from anywhere in the node tree.
- Export multiple render passes or processed outputs directly to files.

**Tip**
- Use the *File Output* node to save raw passes or intermediate steps without overwriting the main render result.
- Combine with the [Cryptomatte Node](../mask/cryptomatte.md)
or other utility passes to export custom data for compositing pipelines.
- Particularly useful in production pipelines where multiple outputs are needed per render.
- Both the `File Name` and the `Image` names (when saving multiple images) can contain `####` to force the
frame number to appear in a specific place in the filename. This also has the effect that a single render will
have the frame number embedded. The frame number will be padded with zeros to fill the number of `#`
characters.

## Inputs

Section anchor. ^rst-3abad8c0b7141b5b

By default, the node has no input sockets.
Inputs can be added by dragging an output from another node onto the blank socket area,
or by adding new inputs in the *Images/Layers* panel.

Each input corresponds to an image that will be written to disk.

When the *Media Type* is set to *Image*, input names are also used to construct
subdirectories:

- If an input name contains a slash character (`/` or `\`),
the path is interpreted as a directory hierarchy.
- Any missing directories are created automatically during output.

This allows organizing outputs into folders directly from the node setup,
for example: [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/output/file_output.rst) or [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/output/file_output.rst).

## Properties

Section anchor. ^rst-b8ce69734b19ef35

**Directory**
The base output directory.

**File Name**
The base name of the file.
The final filename may also include frame numbers or layer names depending on the settings.

**Media Type**
Determines how multiple inputs are stored:

**:Image:**
Saves each input as a separate image file.
Each input can use its own image format settings.
**:Multi-Layer EXR:**
Saves all inputs together in a single multi-layer OpenEXR file.

### Node Format

Section anchor. ^rst-d7d000ca1f95410f

**UI reference**
:Panel:     **Sidebar → Node → Properties → Node Format**
This panel controls file format and encoding options, depending on the *Media Type*:

- **Image**: Controls the default format and encoding for all outputs.
To override settings for an individual output, enable *Override Node Format* in the *Images/Layers* panel.
See [bpy.types.ImageFormatSettings](../../../files/media/image_formats.md#^rst-12daaae9eacef16c) for details on supported formats and options.
- **Multi-Layer EXR**: See [files-images-openexr](../../../files/media/image_formats.md#^rst-50069bb45b96c66d) for EXR-specific settings.

Reference anchor: `bpy.ops.node.file_output_item`. ^rst-8b4c1ac4eb94e1ad

### Images/Layers

Section anchor. ^rst-8ba27b0f827ba4c8

**UI reference**
:Panel:     **Sidebar → Node → Properties → Images/Layers**
Lists all input sockets of the node.
The name of each input socket is used to construct the final file name.

When saving individual images, each output can be renamed and will be written to disk
using either the global *Node Format* settings or its own overridden settings.
When using *Multi-Layer EXR*, each input is stored as a separate layer within the file.

Reference anchor: `bpy.types.NodeCompositorFileOutputItem.override_node_format`. ^rst-129f8dd685b8e9e0

**Override Node Format**
Allows the selected output to use a custom format instead of the global *Node Format*.

#### Item Format

Section anchor. ^rst-366b68c6f85b3db6

When *Override Node Format* is enabled, this panel controls the format and encoding options
for the selected output image.
See [bpy.types.ImageFormatSettings](../../../files/media/image_formats.md#^rst-12daaae9eacef16c) for details.

### Output Paths

Section anchor. ^rst-fcbbf84e7e234b19

**UI reference**
:Panel:     **Sidebar → Node → Properties → Output Paths**
Displays the final file path and extension for each input/layer, based on current settings.
This helps verify that outputs are named and organized correctly.

Reference anchor: `bpy.types.CompositorNodeOutputFile.use_file_extension`. ^rst-1aa4883c9e3e90ce

**File Extensions**
Add the file format extensions to the saved file name (eg: filename + .jpg).

## Outputs

Section anchor. ^rst-1762f6e498a20a60

This node has no output sockets.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/output/file_output.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/output/file_output.html)
