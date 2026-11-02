---
title: "Templates"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: contribute/manual/guides/templates.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/templates.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/templates.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

> Source syntax-highlighting declaration retained as metadata: rst
# Templates

Section anchor. ^rst-5668f2cf0aac3429

The following guide provides patterns for interface elements and directories.

## Operator Menus

Section anchor. ^rst-89563d9e5c7f0a18

Each operator should receive its own heading or page based on the length of the content. At the start should be a
reference admonition documenting the context of the operator:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/templates.rst#L15).

## Panels

Section anchor. ^rst-52f747827632ad15

Panels should be documented by their own heading, nested panels should use decreasing heading levels. Each panel could
have its own page based on the length of documentation and/or the amount of panels. Expanded menus that toggle what
properties are presented to the user should be treated like subpanels:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/templates.rst#L29).

## Properties

Section anchor. ^rst-532d9d798f62bf99

Properties should be documented using definition lists. Properties that are hidden based on other properties should
used nested definitions:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/templates.rst#L42).

Select menus should be documented using the following syntax:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/templates.rst#L50).

## Nodes

Section anchor. ^rst-3e0101bc86d836ab

Nodes should always have three headings inputs, properties and outputs with a note of absence if the node has none. At
the end of the page can be an optional example(s) section:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/templates.rst#L64).

## Directory Layout

Section anchor. ^rst-d849f26652bfe78d

Sections should be generally structured as follows:

- `directory_name/`

- `index.rst` (contains links to internal files)
- `introduction.rst`
- `section_1.rst`
- `section_2.rst`

For example:

- `rendering/`

- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/templates.rst)
- `cycles/`

  - [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/templates.rst)
  - [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/templates.rst)
  - `materials/`

    - `index.rst`
    - `introduction.rst`
    - `volumes.rst`

The idea is to enclose all the content of a section inside of a folder. Ideally every section should have an
`index.rst` (containing the TOC for that section) and an `introduction.rst` (introducing) to the contents of the
section.

### Table of Contents

Section anchor. ^rst-0234b43cfe6ac5ff

By default, a table of contents should show two levels of depth:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/templates.rst#L135).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/templates.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/contribute/manual/guides/templates.html)
