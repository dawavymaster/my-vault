---
title: "Contribute"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: contribute/translate_manual/contribute.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/translate_manual/contribute.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/translate_manual/contribute.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

> Source syntax-highlighting declaration retained as metadata: sh
# Contribute

Section anchor. ^rst-a838d1967919b1bc

This guide uses French (`fr`) as an example, but other
[language codes ](https://www.gnu.org/software/gettext/manual/html_node/Usual-Language-Codes.html) can be used.
Replace `/fr` in this guide with the code for your desired language.

The currently available languages can be checked on the
[online translation interface ](https://translate.blender.org/projects/blender-manual/manual/)
or in the [underlying git repository ](https://projects.blender.org/blender/blender-manual-translations).

## Simple Contribution

Section anchor. ^rst-f7bdaaa8038ca0e6

The preferred way to contribute to the translation effort is via the
[web-based interface ](https://translate.blender.org/projects/blender-manual/manual), currently hosted on Weblate.

Suggestions for translations can be contributed without logging in. They will be reviewed by the translation team
before being published.

Weblate also provides tools such as the
[glossary ](https://translate.blender.org/projects/blender-manual/glossary/) to improve translation consistency.

## Advanced Operations

Section anchor. ^rst-121f7d4d1e26c001

If the web-based interface does not suit your needs, PO-files can be downloaded, edited locally, and uploaded back to
the platform.

**Warning**
Conflicts may arise if updates occur while editing locally. Resolving conflicts manually will be required. Direct
commits to the translation repository are no longer permitted.

**Note**
Uploading or integrating PO files can take several minutes. If a server timeout error appears after ten minutes,
refresh the page to confirm whether the upload succeeded.

### Installing

Section anchor. ^rst-bffd86da81a0144e

Before proceeding with translation tasks, ensure the manual builds correctly by following the
[Getting Started](../manual/index.md#^rst-ac61a3084a1ce004) section.

#### Language Files

Section anchor. ^rst-0ffc8bacb8e0261b

Run the following command from the manual's root directory:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/translate_manual/contribute.rst#L57).

You will be prompted to specify the language folder to download. For example, type `fr` for French and press
**Return**. The command creates a [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/translate_manual/contribute.rst) subdirectory after downloading.

Example directory structure:

You should have a directory layout like this:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/translate_manual/contribute.rst#L66).

**Note**
When using Git from the command line, switch to the `locale` directory for updates instead of the
`blender-manual` directory.

Alternatively, download the PO files directly from Weblate by navigating to the `Files` menu on the language's page.

#### PO-File Editor

Section anchor. ^rst-54c96fce304a7d8f

To edit the PO files, install a PO-file editor to modify the translation files. [Poedit ](https://poedit.net/) is
recommended, but other editors are also suitable.

### Building with Translations

Section anchor. ^rst-7888d2e42b8bdea9

To build the manual with translations applied run the following commands in a terminal:

- **Linux/macOS**:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/translate_manual/contribute.rst#L94).

- **Windows**:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/translate_manual/contribute.rst#L98).

### Editing Translation Files

Section anchor. ^rst-03c71bfa57e3cd4e

The PO files in the `LC_MESSAGES` folder include:

- `blender_manual.po`: The main file containing user manual translations.
- `sphinx.po`: A smaller file for translating the website theme.

1. Use the PO editor to open these files. Each entry represents a section of the manual.
1. Translate any untranslated strings using the input field provided by the editor.
1. Save changes and upload the modified `.po` files back to Weblate.

**Tip**
Sort entries in the editor by source or translation status to make navigation easier.

**Important**
Build the manual after translating to check for syntax errors, which will appear as warnings will appear during the
build process.

### Maintenance

Section anchor. ^rst-36aa367e51c69123

Reference anchor: `translations-fuzzy-strings`. ^rst-dc28ea6cc780650a

#### Keeping Track of Fuzzy Strings

Section anchor. ^rst-db20737ba87c8160

When the manual is updated, outdated translations are marked as fuzzy. To track these run:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/translate_manual/contribute.rst#L135).

For a detailed report, run:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/translate_manual/contribute.rst#L139).

This lists files with fuzzy or empty strings. For more options, see:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/translate_manual/contribute.rst#L143).

#### Updating PO Files

Section anchor. ^rst-08bbe45ccc87db02

Administrators regularly update PO files to match the latest English manual (typically weekly). The last update can be
checked on the
[Blender Manual Translations ](https://projects.blender.org/blender/blender-manual-translations) project page.

Translators can update files locally using:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/translate_manual/contribute.rst#L155).

However, uploading these files to Weblate is not permitted.

**See also**
[Adding a Language](add_language.md)

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/translate_manual/contribute.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/contribute/translate_manual/contribute.html)
