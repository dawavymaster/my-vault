---
title: "Adding a Language"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: contribute/translate_manual/add_language.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/translate_manual/add_language.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/translate_manual/add_language.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

> Source syntax-highlighting declaration retained as metadata: sh
# Adding a Language

Section anchor. ^rst-5210c789bc6b87bf

## Preparations

Section anchor. ^rst-c7a810f8f4e9245f

If the language you want to translate has not been started by someone else already and you wish to create a set of new
files for the desired language, say 'fr' (French), then you must first use the environment you have created, as guided
in [Getting Started](../manual/index.md#^rst-ac61a3084a1ce004), in particular
[Installing Dependencies](../manual/getting_started/local_editing/install/index.md) and
[Building the Manual](../manual/getting_started/local_editing/build.md) sections.

This will give you a foundation environment for:

- Creating a new set of translation language from English source.
- Perform `make` command to turn translated texts in po files into html files for testing locally.
- Update changes in English texts which have been added by other contributors.

Below examples show the process to create a new set of files for French, language code `fr`, on Linux platform.
Other platforms might vary slightly but should be mainly the same.

1. [Create a Blender ID ](https://id.blender.org/register/) if you have not done so already.
1. Log into [projects.blender.org ](https://projects.blender.org/) and
    [Create an Issue ](https://projects.blender.org/blender/documentation/issues/new)
    requesting for commit access in order to transfer changes to the central repository of the translation team.
1. Open an instance of a console application.
1. Change the current working directory to the directory of `blender-manual`, where the instance of `Makefile`
    resides.

## Trying the Make Process to Create HTML Files in English

Section anchor. ^rst-a4297de1b9307893

1. Ensure the previous instance of `build` directory is removed, if any exists:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/translate_manual/add_language.rst#L39).

1. Convert all the `rst` files into `pot` translation files:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/translate_manual/add_language.rst#L43).

1. Create `html` files:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/translate_manual/add_language.rst#L47).

1. After this, you can actually view the created html files locally
    by opening the [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/translate_manual/add_language.rst) file.

## Creating the Language Entry in the HTML Menu

Section anchor. ^rst-465758c4e68d90d5

1. Create an entry for the language in the html menu by opening file [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/translate_manual/add_language.rst)
    (assuming you are at the `blender-manual` subdirectory).
1. Find the table for the languages in [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/translate_manual/add_language.rst).
1. Add the entry: [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/translate_manual/add_language.rst), (`"fr": "Français"`). (Notice the Unicode characters.)
1. Commit the updated file:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/translate_manual/add_language.rst#L62).

1. Push your changes to the upstream repository:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/translate_manual/add_language.rst#L67).

## Generating the Set of Files for the Target Language

Section anchor. ^rst-4c193080e48bfed7

1. Check out the current translation repository using the command:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/translate_manual/add_language.rst#L75).

1. From the `blender-manual` directory to generate a set of files for `fr` language:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/translate_manual/add_language.rst#L83).

1. Submit new set of files to the central repository:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/translate_manual/add_language.rst#L89).

**Tip**
- It is recommended you make two environment variables for these directories, in the `.bashrc` to make it more
  convenient for changing or scripting batch/shell commands for the process of translation and reviewing results:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/translate_manual/add_language.rst#L98).

- Newly generated files will contain some placeholders for authors and revision dates etc. If you find the job of
replacing them repetitive, make use of the script `change_placeholders.sh` in the subdirectory
[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/translate_manual/add_language.rst), make a copy of that to your local `bin` directory and replace all
values that were mentioned in the file with your specific details, then after each change to a file, you would do
following commands to update the file with your personal details, revision date and time, plus generating the
  html files for your language, which you can view using your internet browser:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/translate_manual/add_language.rst#L108).

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/translate_manual/add_language.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/contribute/translate_manual/add_language.html)
