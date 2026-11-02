---
title: "File Paths"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: files/file_paths.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/file_paths.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/file_paths.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

# File Paths

Section anchor. ^rst-12bf4114517b8085

Reference anchor: `files-path_templates`. ^rst-5b508fbce6135e7e

## Path Templates

Section anchor. ^rst-c42e83ec7e28c7d1

Path templates substitute *template expressions* (written [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/file_paths.rst), where
"abcd" is a *variable* name) in a filepath when the path is used.

For example, if the currently open blend file is [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/file_paths.rst) and the render
output path is set to this:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/file_paths.rst#L17).

Then when rendering, Blender will treat the path as:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/file_paths.rst#L23).

With [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/file_paths.rst) getting replaced by the `dance` from `dance.blend`.

This substitution happens internally at time of use (e.g. while rendering), so
the template syntax will remain as-is in the path field.

**Note**
Currently path templates are only supported for the **render output path** in
Scene properties and the output paths in the compositor's **File Output
node**. More filepaths will support templates in future releases.

### Available Variables

Section anchor. ^rst-9653127890f0a8e1

The following variables are currently available in template expressions.

Available in all paths that support template expressions:

:`blend_name`: The currently open blend file's name (without the .blend).
:`blend_dir`: Path up to (but not including) the currently open blend file.
**:`blend_name_lib`: Like `blend_name`, except that for path properties on**
library-linked data-blocks it will be the name of the library blend file
that the data-block comes from.
**:`blend_dir_lib`: Like `blend_dir`, except that for path properties on**
library-linked data-blocks it will be the path to the library blend file
that the data-block comes from.

Available only in render output paths (including in the compositor File Output node):

:`fps`: The frames per second of the current scene.
**:[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/file_paths.rst): The x and y resolution of the rendered image.**
This factors in the resolution scale as well, so if the scene resolution is
1000x600 and the scale is 50%, then `resolution_x` and `resolution_y`
will be 500 and 300, respectively.
:`scene_name`: Name of the current scene.
:`camera_name`: Name of the current render camera.

Available only in path properties on a node:

:`node_name`: The name of the node that the path property is on.

### Syntax

Section anchor. ^rst-7b6739a381e2afc1

A basic template expression simply wraps a variable name with curly braces:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/file_paths.rst#L75).

Reference anchor: `files-path_templates-specifiers`. ^rst-b18a7829b2c73377

#### Format Specifiers

Section anchor. ^rst-6b2637415080537a

Template expressions can also include a format specifier.
Format specifiers instruct Blender how to format the substituted value.
They are written after a separating colon, like this:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/file_paths.rst#L89).

Format specifiers currently can only be used with variables that represent
numerical values, not string values. The available format specifiers are:

- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/file_paths.rst): format as an integer with at least 3 digits.
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/file_paths.rst): format as a floating point number with exactly 3
digits after the decimal point.
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/file_paths.rst): format as a floating point number with at least 3
digits for the integer part and exactly 2 digits for the fractional part.

In all cases, the number of hash symbols (`#`) indicates the desired number of
digits.

For example, if the fps is 29.97, then:

- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/file_paths.rst) -> `dance_030.png`
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/file_paths.rst) -> `dance_29.970.png`
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/file_paths.rst) ->  -> `dance_029.97.png`

Note that the values are properly rounded for the given number of digits.

If no format specification is given, default formatting for the named variable
is used (e.g. floating point for fps, integer for resolution).

### Escape Sequences

Section anchor. ^rst-826ab43c9acb1354

Because [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/file_paths.rst) and [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/file_paths.rst) are used for template expressions in paths that support
them, when a literal [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/file_paths.rst) or [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/file_paths.rst) is desired in such a path they must be
escaped by writing them double:

- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/file_paths.rst) translates to a single [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/file_paths.rst) in the final path.
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/file_paths.rst) translates to a single [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/file_paths.rst) in the final path.

For example:

- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/file_paths.rst) -> [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/file_paths.rst)
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/file_paths.rst) -> [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/file_paths.rst)
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/file_paths.rst) -> [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/file_paths.rst)

### Errors

Section anchor. ^rst-f325bc3038958c31

Paths that support templates can have template errors, which prevent the
path from being processed.

For example, in the following path:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/file_paths.rst#L142).

The expression [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/file_paths.rst) isn't properly closed, which will result in an
error.

When there are template errors in a path, the path field will be highlighted red
in the UI:

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/files_file_paths-invalid_path_template.png).
Hovering over the path field will pop up a tooltip that contains a list of the
template errors encountered in that path:

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/files_file_paths-invalid_path_template_tooltip.png).
**Note**
Depending on the path, template errors may prevent certain actions. For
example, if there are errors in the render output path, then rendering an
animation will fail with an error message indicating the path errors.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/file_paths.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/files/file_paths.html)
