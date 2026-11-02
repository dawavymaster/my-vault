---
title: "Text Strip"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: video_editing/edit/montage/strips/text.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/text.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/text.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.types.TextStrip`. ^rst-e6b241b585476089

# Text Strip

Section anchor. ^rst-26be09c807f37283

The Text strip allows you to directly display text in the Sequence editor.
The strip will display the text inserted in its text field on the final sequence.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/video-editing_sequencer_strips_text_example.png).
Text effect.

**Tip**
All Text strips in a video sequence can be [exported](../../../../editors/video_sequencer/preview/header.md#^rst-b009839fb8b91853)
as a [SubRip ](https://en.wikipedia.org/wiki/SubRip) file.
This is useful when using Text strips as subtitles.

Reference anchor: `bpy.ops.sequencer.text_strip_style_preset_add`. ^rst-2978407534be60f7

## Options

Section anchor. ^rst-413baf9edf874905

Text strips support customizable typography, layout, and styling options
for creating subtitles, captions, titles, credits, and other text overlays.

The appearance of the text can be customized with outlines, shadows,
background boxes, alignment controls, and font styling options.

Style presets are available in the header for quickly applying common layouts
and visual styles.

Blender includes several example presets:

- Subtitle -- Traditional subtitle styling.
- Main Title -- Large centered title text.
- Title Corner -- Small title aligned to the lower-left corner.

**Text**
The actual text displayed by the strip.

The text can contain multiple lines and supports standard UTF-8 characters,
including accented characters, symbols, and many non-Latin writing systems.

Text can be edited directly in the text field or interactively in the
[Preview region](text.md#^rst-90d79cf6b1ed5b8c).

**Wrap Width**
Wraps the text by the percentage of the frame width,
setting this to zero disables word wrapping.

### Style

Section anchor. ^rst-5ea6e0173ec01ecf

**Font**
[ui-data-block](../../../../interface/controls/templates/data_block.md#^rst-00f0f25bd9d2ab5a) to choose which font-file is used to render the text.

**[icon omitted: bold] (Bold)**
Use a bold font face with a strong/thick visual appearance.
**[icon omitted: italic] (Italic)**
Use an italicized font face with a slanted visual appearance.
**Size**
Size of the text.
**Line Spacing**
Controls the vertical spacing between lines of text.

By default, the spacing is specified as a factor of the text size.
Press [icon omitted: fixed_size] to switch to an absolute spacing using a pixel value.
**Color**
The text color.

#### Outline

Section anchor. ^rst-47bec54cb596b481

Creates a line enclosing the shape of the text.

**Color**
The color and opacity of the outline.
**Width**
The thickness of the outline.

#### Shadow

Section anchor. ^rst-1f24f80eabe8a952

Creates a shadow under the text.

**Color**
The color and opacity of the shadow.
**Angle**
Defines the position of the shadow as an angle, 0° being to the right and 90° being below.
**Offset**
Amount to shift the shadow compared to the normal text.
**Blur**
Amount to blur the shadow.

#### Box

Section anchor. ^rst-be5a479c1509e9f5

Creates a background for the text to improve the readability and clarity of text in some situations.

**Color**
The color and opacity of the box.
**Margin**
The distance the box boundaries extends from the boundaries of the font glyphs.
The distance is measured as a factor of the image's width.
**Roundness**
Rounds the corners of the box, defined as a factor of box height.

### Layout

Section anchor. ^rst-9581b90fc861a17c

**Location X, Y**
Positions the text on the X, Y axis.
**Alignment X, Y**
Controls the horizontal positioning of text within the text strip.
The text content can be aligned to the left, center, or right.
**Anchor X, Y**
Horizontal (X) or vertical (Y) "origin" of the text relative to the location.

Reference anchor: `bpy.ops.sequencer.text_edit_mode_toggle`. ^rst-90d79cf6b1ed5b8c

## Text Editing in Preview

Section anchor. ^rst-c48d714e3fa31f4d

Text strips can be edited directly in the **Preview** window, providing a more intuitive workflow.

- **Enable Editing**: Press **Tab** to enter edit mode. A boundary box and cursor will appear.
- **Disable Editing**: Press **Tab** again to exit edit mode.

### Editing

Section anchor. ^rst-b444d046e5dea3bb

**UI reference**
- :View Type:   Preview
- :Menu:        **Strip → Text**

**Copy Text **Ctrl-C****
Copy the selected text.
**Paste Text **Ctrl-V****
Uses the system clipboard, allowing text from external applications to be pasted.
**Cut Text **Ctrl-X****
Cut the selected text.
**Delete Character **Backspace****
Delete the character before the cursor.
**Insert Line Break **Return****
Insert a new line.
**Select All **Ctrl-A****
Select all the text.
**Deselect All **Esc****
Deselect the text.

### Navigation

Section anchor. ^rst-1bbc4cdef1fc3481

- **Left** -- Move the cursor one character left.
- **Right** -- Move the cursor one character right.
- **Up** -- Move the cursor one line up**.
- **Down** -- Move the cursor one line down**.
- **Home** -- Move the cursor to the beginning of the current line.
- **End** -- Move the cursor to the end of the current line.
- **Ctrl-Left** -- Move the cursor one word left.
- **Ctrl-Right** -- Move the cursor one word right.
- **PageUp** -- Move the cursor to the start of the text.
- **PageDown** -- Move the cursor to the end of the text.

### Text Selection

Section anchor. ^rst-2c44c610a9cb9676

Holding **Shift** while pressing a navigation key enables text selection.

- **Shift-Left** -- Select the previous character.
- **Shift-Right** -- Select the next character.
- **Shift-Up** -- Select the previous line.
- **Shift-Down** -- Select the next line.
- **Shift-Home** -- Select from the cursor to the beginning of the line.
- **Shift-End** -- Select from the cursor to the end of the line.
- **Shift-Ctrl-Left** -- Select the previous word.
- **Shift-Ctrl-Right** -- Select the next word.
- **Shift-PageUp** -- Select from the cursor to the start of the text.
- **Shift-PageDown** -- Select from the cursor to the end of the text.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/text.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/video_editing/edit/montage/strips/text.html)
