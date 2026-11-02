---
title: "Godot 4.7 - Importing translations"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "assets-pipeline"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/assets_pipeline/importing_translations.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/assets_pipeline/importing_translations.rst) · [Unmodified local source](../../../Source%20Files/tutorials/assets_pipeline/importing_translations.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Importing translations



## Games and internationalization


The gaming community isn't monolingual or monocultural. It's made up of
many different languages and cultures - just like the Godot community!
If you want to allow players to experience your game in their language,
one of things you'll need to provide is text translations, which Godot
supports via internationalized text.

In regular desktop or mobile applications, internationalized text is
usually located in resource files (or .po files for GNU stuff). Games,
however, can use several orders of magnitude more text than
applications, so they must support efficient methods for dealing with
loads of multilingual text.

There are two approaches to generate multilingual language games and
applications. Both are based on a key:value system. The first is to use
one of the languages as the key (usually English), the second is to use a
specific identifier. The first approach is probably easier for
development if a game is released first in English, later in other
languages, but a complete nightmare if working with many languages at
the same time.

In general, games use the second approach and a unique ID is used for
each string. This allows you to revise the text while it is being
translated to other languages. The unique ID can be a number, a string,
or a string with a number (it's just a unique string anyway).


## Supported formats


To complete the picture and allow efficient support for translations,
Godot has a special importer that can read CSV files. Most spreadsheet
editors can export to this format, so the only requirement is that the
files have a special arrangement. See
formatting and importing CSVs.

If you need a more powerful file format, Godot also supports loading
translations written in the gettext `.po` format. See

Related: [Assets Pipeline hub](../../../Topic%20Hubs/Assets%20Pipeline.md) · [Library index](../../../INDEX.md) · [Localization using spreadsheets](../i18n/localization_using_spreadsheets.md) · [Localization using gettext (PO files)](../i18n/localization_using_gettext.md)
