---
title: "Markup Style Guide"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: contribute/manual/guides/markup_guide.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/markup_guide.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/markup_guide.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

> Source syntax-highlighting declaration retained as metadata: rst
# Markup Style Guide

Section anchor. ^rst-01b9f72852582202

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/markup_guide.rst#L7).

This page covers conventions for writing Blender's documentation using reStructuredText (RST) markup syntax.
Following these conventions ensures clarity, consistency, and ease of maintenance.

## General Conventions

Section anchor. ^rst-6ad543a552f4c7a0

- Use a three-space indentation.
- Limit line length to 120 characters.
- Use italics for button and menu names.
- Avoid using Unicode characters unless strictly necessary.
- Prefer simple sentence structures for clarity.
- Avoid heavily wrapped text (shorter paragraphs and clear sentences are recommended).

## Headings

Section anchor. ^rst-cacd9562b9d4a7c2

Use the following hierarchy for headings:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/markup_guide.rst#L42).

**Note**
- Each `.rst` file should only have one chapter heading (`*`).
- *Parts* should only be used on contents or index pages.

## Basic Text Styling

Section anchor. ^rst-4304009e462430dd

Common text styles used throughout the documentation:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/markup_guide.rst#L75).

## Interface Elements

Section anchor. ^rst-51faedffc5cb7588

Standard markup for interface elements:

- `:kbd:`LMB`` -- keyboard and mouse shortcuts.
- `*Mirror*` -- interface labels (buttons, panels, etc.).
- `:menuselection:`3D Viewport --> Add --> Mesh --> Monkey`` -- navigation paths through menus.

## Lists

Section anchor. ^rst-823462d7a0f26ee2

Lists are used to clearly present sequential or grouped items:

Bullet List

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/markup_guide.rst#L99).

Numbered List:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/markup_guide.rst#L107).

Definition List:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/markup_guide.rst#L115).

## Useful Constructs

Section anchor. ^rst-4065303898412ea5

- `development snapshot`:
Inserts the current Blender version number automatically. e.g. "4.5".
- `development snapshot`:
Inserts the current Blender version label automatically. e.g. "4.5 LTS".
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/markup_guide.rst)`:
Abbreviation displays the full text on hover.
- `:term:`Manifold``:
Links to the corresponding entry in the [Glossary](../../../glossary/index.md).
- `:bl-icon:`icon_name``:
Include Blender icons as inline text, see the full list at [Icons](icons.md).

## Cross References and Links

Section anchor. ^rst-4803850ffb207add

Internal document links:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/markup_guide.rst#L141).

Link to a specific section using explicit labels:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/markup_guide.rst#L147).

Implicit references within the same document:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/markup_guide.rst#L158).

External website links:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/markup_guide.rst#L167).

### Context-Sensitive Manual Access

Section anchor. ^rst-78ddc70c4fe74c85

To link Blender UI properties and operators directly to manual entries:

1. Right-click the property/operator in Blender and select *Online Python Reference*
    to get the RNA tag (shown in the OS console).
1. In the documentation, use an external reference matching Blender's RNA tag:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/markup_guide.rst#L181).

For operators:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/markup_guide.rst#L190).

Blender uses these tags to link UI elements directly to documentation entries via the "Online Manual" option.

## Admonitions

Section anchor. ^rst-5a5ac608b36c3adc

Admonitions are special blocks used to highlight important notes, warnings,
or additional information in the documentation.

Common admonition types include:

- `note`
- `tip`
- `important`
- `warning`
- `caution`
- `seealso`

Admonitions are created using the following markup:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/markup_guide.rst#L218).

Other types can be rendered by replacing `note` with the desired type from the list above.

## Images

Section anchor. ^rst-9b92173006cf97d1

Use the figure directive for embedding images with captions:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/markup_guide.rst#L232).

### Screenshots Guidelines

Section anchor. ^rst-18967b9ba3430350

To ensure consistency across screenshots:

1. Use Blender's default theme and settings.
1. Zoom to the maximum level (**Ctrl-MMB** or **NumpadPlus**).
1. Zoom out exactly eight steps (**NumpadMinus**, pressed eight times).
1. Leave around a 30-pixel margin around the content, if applicable.

### File Naming

Section anchor. ^rst-241dd91b3edc9469

Follow these guidelines for naming image files:

- Use lowercase letters, no spaces, underscores between sections, and dashes within multi-word sections.
- Place images only in the [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/markup_guide.rst) directory (no subfolders).

Examples:

- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/markup_guide.rst)
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/markup_guide.rst)

### Image Formats

Section anchor. ^rst-d71dddd5679ad3e9

- `.png`: For interface screenshots or solid-color images.
- `.jpg`: For photographic images or renders with high color variation.
- Avoid `.gif`; use embedded videos for animations instead.

## Videos

Section anchor. ^rst-aafb77887fef7ee7

Embed videos hosted on Blender's PeerTube at [video.blender.org ](https://video.blender.org/).

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/markup_guide.rst#L275).

The `ID` is extracted from the video URL, e.g.:

[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/markup_guide.rst)
The ID is: `47448bc1-0cc0-4bd1-b6c8-9115d8f7e08c`.

### Guidelines for Videos

Section anchor. ^rst-77bdb10576217cf7

- Prefer videos without spoken or textual explanations for easier translation.
- Do not rely solely on videos to explain features. The manual text itself should clearly document the process.

## Code Samples

Section anchor. ^rst-a38895c9bd6970f7

Code snippets should use syntax highlighting and optional line numbering:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/markup_guide.rst#L297).

## Placeholders & Editor Notes

Section anchor. ^rst-b23720cc5db87fbc

For content that needs future updates or completion:

Visible to readers:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/markup_guide.rst#L315).

Internal notes (not visible to readers):

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/markup_guide.rst#L321).

## Further Reading

Section anchor. ^rst-751c74fba8c43b72

- [Sphinx RST Primer ](https://www.sphinx-doc.org/en/master/usage/restructuredtext/basics.html):
Introduction to RST syntax.
- [Docutils reStructuredText Reference ](https://docutils.sourceforge.io/rst.html):
Comprehensive documentation on RST markup.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/markup_guide.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/contribute/manual/guides/markup_guide.html)
