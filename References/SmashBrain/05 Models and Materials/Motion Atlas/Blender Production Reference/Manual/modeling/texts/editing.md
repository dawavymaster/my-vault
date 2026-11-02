---
title: "Editing Text Objects"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/texts/editing.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/texts/editing.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/texts/editing.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/texts/editing.rst#L5).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/texts/editing.rst#L6).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/texts/editing.rst#L7).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/texts/editing.rst#L8).

# Editing Text Objects

Section anchor. ^rst-96ea5239b709ff32

Editing text is quite different from other object types in Blender, and happens mainly in two areas.
First, the 3D Viewport, where you type your text, and have a few shortcuts, e.g. for applying
styles (see [modeling-text-character](properties.md#^rst-9fb0e8a087171939)) -- note however, that most Blender shortcuts you know
in Edit Mode do not exist for texts. The second place is the Properties, especially the *Font* tab.

Editing text objects is similar to using a standard text editor but is not as
full-featured and has some differences.
The menu of the 3D Viewport header offers few options. You have no transform nor mirror tools, and so on.
To leave Edit Mode use **Tab** as it does not insert a tab character in the text,
but rather enters and exits Edit Mode, as with other object types.

Reference anchor: `bpy.ops.font.text_cut`. ^rst-b0c0a3ff308b2213

## Cut

Section anchor. ^rst-d1683e9937b6da45

**UI reference**
:Editor:    3D Viewport
:Mode:      Edit Mode
:Menu:      **Header → Text → Cut**
:Shortcut:  **Ctrl-X**
To cut and copy text to the buffer, use the shortcut or the matching entry in the *Edit* menu.

Reference anchor: `bpy.ops.font.text_copy`. ^rst-696144a15c393965

## Copy

Section anchor. ^rst-456b8c421f63c71f

**UI reference**
:Editor:    3D Viewport
:Mode:      Edit Mode
:Menu:      **Header → Text → Copy**
:Shortcut:  **Ctrl-C**
To copy text to the buffer, use the shortcut or the matching entry in the *Edit* menu.

Reference anchor: `bpy.ops.font.text_paste`. ^rst-f17aef84216d09ac

## Paste

Section anchor. ^rst-1bab4ca44b5a7e2c

**UI reference**
:Editor:    3D Viewport
:Mode:      Edit Mode
:Menu:      **Header → Text → Paste**
:Shortcut:  **Ctrl-V**
To paste text from the buffer, use the shortcut or the matching entry in the *Edit* menu.

Reference anchor: `bpy.ops.font.text_paste_from_file`. ^rst-e461df4c6cb84cc6

## Paste File

Section anchor. ^rst-09057391a7c0ec74

**UI reference**
:Editor:    3D Viewport
:Mode:      Edit Mode
:Menu:      **Header → Text → Paste File**
Inserts text from an external text file.
This will bring up a [File Browser](../../editors/file_browser.md) for navigating to a valid UTF-8 file.
As usual, be careful that the file does not have too many characters,
as interactive response will slow down.

Reference anchor: `bpy.ops.font.case_set`. ^rst-32963d51dc981628

## To Uppercase

Section anchor. ^rst-077712f57cedfb87

**UI reference**
:Editor:    3D Viewport
:Mode:      Edit Mode
:Menu:      **Header → Text → To Uppercase**
Changes the case of the selected text to uppercase.

## To Lowercase

Section anchor. ^rst-04baff01af58c940

**UI reference**
:Editor:    3D Viewport
:Mode:      Edit Mode
:Menu:      **Header → Text → To Lowercase**
Changes the case of the selected text to lowercase.

Reference anchor: `bpy.ops.font.text_insert_unicode`. ^rst-95eef0f787bc3443

## Insert Unicode

Section anchor. ^rst-13f6ac2b4967ced2

**UI reference**
:Editor:    3D Viewport
:Mode:      Edit Mode
:Menu:      **Header → Text → Insert Unicode**
Opens a dialog box to input the entry of any Unicode character by entering its hexadecimal code point value.

See Wikipedia for a [List of Unicode characters ](https://en.wikipedia.org/wiki/List_of_Unicode_characters)
which list there respective hexadecimal code point values.

Reference anchor: `bpy.ops.font.text_insert`. ^rst-2ab3a1e33cbf5118

## Special Characters

Section anchor. ^rst-5893d7cb54b1cfb6

**UI reference**
:Editor:    3D Viewport
:Mode:      Edit Mode
:Menu:      **Header → Text → Special Characters**
This is a limited character map to insert characters which aren't available from the keyboard.
Many other special characters can be "composed", see [Accent Characters](editing.md#^rst-d1f5b99d555cd3d4).
If you need others, you will have to copy-paste them from an external editor or character map program.

**Note**
The text buffer is in sync with the desktop clipboard.
But if it is used within Blender the text formatting will be copied as well.
For other ways of inserting a text, see [Inserting Text](editing.md#^rst-70e70412092f142d).

Reference anchor: `bpy.ops.font.style_toggle`. ^rst-a942b66635cff7df

## Toggle Bold, Italics, Underline, Small Caps

Section anchor. ^rst-8d49b301d9fccc2e

**UI reference**
:Editor:    3D Viewport
:Mode:      Edit Mode
:Menu:      **Header → Text → Toggle Bold/Italics/Underline/Small Caps**
To apply the *Bold*, *Italics*, *Underline* or *Small Caps* attribute to a set of characters,
you either turn on the related setting prior to typing characters,
or select existing text, and then toggle desired style from the menu.

**Warning**
Blender's *Bold* and *Italic* buttons do not work the same way as in other applications,
as they also serve as placeholders for you to load up other fonts manually.

Reference anchor: `bpy.ops.font.change_spacing`. ^rst-4c2ca9cf5c486d17

## Kerning

Section anchor. ^rst-ff8a20bdf5740630

**UI reference**
:Editor:    3D Viewport
:Mode:      Edit Mode
:Menu:      **Header → Text → Kerning**
Font kerning is the space between individual characters.

**Decrease Kerning **Alt-Left****
Decreases the spacing between the characters on either side of the cursor.
**Increase Kerning **Alt-Right****
Increase the spacing between the characters on either side of the cursor.
**Reset Kerning**
Sets the spacing between the characters on either side of the cursor to their initial value.

Reference anchor: `bpy.ops.font.delete`. ^rst-48af501edb4c5058

## Delete

Section anchor. ^rst-520acf594492bd37

**UI reference**
:Editor:    3D Viewport
:Mode:      Edit Mode
:Menu:      **Header → Text → Delete**
**Previous/Next Character**
Deletes the character before or after the cursor.
**Previous/Next Word**
Deletes the word before or after the cursor.

## Inserting Text

Section anchor. ^rst-70e70412092f142d

You can insert text in two ways: from the internal text buffer or from a text file.

Using an existing text data-block, you can convert it to an object from the Text editor's header,
select **Edit → Text to 3D Object**,
*One Object* or *One Object per Line* depending on your needs.

It is also possible to paste from the clipboard or a file, while editing 3D text.

### Accent Characters

Section anchor. ^rst-d1f5b99d555cd3d4

Many special characters (such as accented chars, which are not directly available on your keyboard)
can be "composed" using a combination of two other characters. To do so,
type the main char, press **Alt-Backspace**,
and then press the desired "modifier" to produce the special character.
Some examples are given below:

> Source layout/condition: `hlist`. Content below is preserved without Sphinx layout/conditional evaluation.
- ã: `A`, **Alt-Backspace**, `~`
- á: `A`, **Alt-Backspace**, `'`
- à: `A`, **Alt-Backspace**, `\`
- â: `A`, **Alt-Backspace**, `^`
- [unresolved substitution: aring; see source]: `A`, **Alt-Backspace**, `O`
- [unresolved substitution: ash; see source]: `A`, **Alt-Backspace**, `E`
- [unresolved substitution: aordinal; see source]: `A`, **Alt-Backspace**, `-`
- [unresolved substitution: euml; see source]: `E`, **Alt-Backspace**, `"`
- ç: `C`, **Alt-Backspace**, `,`
- ¢: `C`, **Alt-Backspace**, `|`
- ø: `O`, **Alt-Backspace**, `/`

- §: `S`, **Alt-Backspace**, `S`
- †: `|`, **Alt-Backspace**, `-`
- ‡: `|`, **Alt-Backspace**, [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/texts/editing.rst)
- ©: `O`, **Alt-Backspace**, `C`
- ®: `O`, **Alt-Backspace**, `R`
- ™: `T`, **Alt-Backspace**, `M`

- ½: `1`, **Alt-Backspace**, `2`
- ÷: `-`, **Alt-Backspace**, `:`
- ±: `-`, **Alt-Backspace**, `+`

## Converting to a Mesh or Curve

Section anchor. ^rst-5c57cade60770077

In Object Mode, it is possible to convert a text object to a mesh or curve one, see [object-convert-to](../../scene_layout/object/editing/convert.md#^rst-c6dd79acbfcca6d8).

**Tip**
The topology of the result is usually a bit messy,
so it may be useful to use a *Limited Dissolve* deletion,
or apply a [Remesh modifier](../modifiers/generate/remesh.md)
at a low threshold, to clean up your mesh.

## Assigning Materials

Section anchor. ^rst-290553b28975a573

**UI reference**
:Mode:      Edit
:Panel:     **Properties → Materials**
Each character can have a different *Material index* in order to have different materials
on different characters.

You can assign indices either as you type, or after by selecting blocks of text and
clicking on the *Assign* button in the *Materials* panel.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_texts_editing_material-index-example.png).
Red Green Blue text example.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/texts/editing.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/texts/editing.html)
