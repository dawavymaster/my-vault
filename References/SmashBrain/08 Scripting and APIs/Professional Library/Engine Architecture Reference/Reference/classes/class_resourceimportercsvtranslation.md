---
title: "Godot 4.7 - ResourceImporterCSVTranslation"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "data-and-assets"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_resourceimportercsvtranslation.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_resourceimportercsvtranslation.rst) · [Unmodified local source](../../Source%20Files/classes/class_resourceimportercsvtranslation.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# ResourceImporterCSVTranslation


**Inherits:** [ResourceImporter](class_resourceimporter.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Imports comma-separated values as [Translation](class_translation.md)\ s.



## Description


Comma-separated values are a plain text table storage format. The format's simplicity makes it easy to edit in any text editor or spreadsheet software. This makes it a common choice for game localization.

In the CSV file used for translation, the first column contains string identifiers, and the first row serves as the header. The first column's header can be any value. The remaining headers indicate the locale for that column. Columns whose headers begin with an underscore (`_`) will be ignored.

**Example CSV file:**\ 


```text
keys,en,es,ja
GREET,"Hello, friend!","Hola, amigo!",こんにちは
ASK,How are you?,Cómo está?,元気ですか
BYE,Goodbye,Adiós,さようなら
QUOTE,"""Hello"" said the man.","""Hola"" dijo el hombre.",「こんにちは」男は言いました
```

Although keys in the first column typically use uppercase string identifiers, it is not uncommon to directly use strings appearing in the game as keys. To avoid string ambiguity, you can use a special `?context` column to specify the context to use with [Object.tr()](class_object.md).


```text
en,?context,fr,ja,zh
Letter,Alphabet,Lettre,字母,字母
Letter,Message,Courrier,手紙,信件
```

To set the plural form of a string to use with [Object.tr_n()](class_object.md), add a special `?plural` column. After setting the plural form of the source string in this column, you can add additional rows to provide translations for more plural forms. The first column and all special columns in these plural form rows must be empty.

Godot includes built-in plural rules for some languages. You can also customize them using a special `?pluralrule` row. See [GNU gettext](https://www.gnu.org/software/gettext/manual/html_node/Plural-forms.html) for examples and more info.


```text
en,?plural,fr,ru,zh,_Comment
?pluralrule,,nplurals=2; plural=(n >= 2);,,,Customize the plural rule for French
There is %d apple,There are %d apples,Il y a %d pomme,Есть %d яблоко,那里有%d个苹果,
,,Il y a %d pommes,Есть %d яблока,,
,,,Есть %d яблок,,
```



## Tutorials


- [Importing translations](../tutorials/assets_pipeline/importing_translations.md)



## Properties




```text
+-------------------------+---------------------------------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`   | :ref:`compress<class_ResourceImporterCSVTranslation_property_compress>`                           | ``1``     |
+-------------------------+---------------------------------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`   | :ref:`delimiter<class_ResourceImporterCSVTranslation_property_delimiter>`                         | ``0``     |
+-------------------------+---------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>` | :ref:`unescape_keys<class_ResourceImporterCSVTranslation_property_unescape_keys>`                 | ``false`` |
+-------------------------+---------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>` | :ref:`unescape_translations<class_ResourceImporterCSVTranslation_property_unescape_translations>` | ``true``  |
+-------------------------+---------------------------------------------------------------------------------------------------+-----------+
```



----



## Property Descriptions





- **Disabled**: Creates a [Translation](class_translation.md).

- **Auto**: Creates an [OptimizedTranslation](https://docs.godotengine.org/en/4.7/classes/class_optimizedtranslation.html) when possible. This makes the resulting file smaller at the cost of a small CPU overhead. Falls back to [Translation](class_translation.md) for translations with context or plural forms.


----




The delimiter to use in the CSV file. The default value matches the common CSV convention. Tab-separated values are sometimes called TSV files.


----




If `true`, message keys in the CSV file are unescaped using [String.c_unescape()](class_string.md) during the import process.


----




If `true`, message translations in the CSV file are unescaped using [String.c_unescape()](class_string.md) during the import process.

Related: [Data and Assets hub](../../Topic%20Hubs/Data%20and%20Assets.md) · [Library index](../../INDEX.md) · [ResourceImporter](class_resourceimporter.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Translation](class_translation.md) · [int](class_int.md) · [bool](class_bool.md) · [String](class_string.md) · [Importing translations](../tutorials/assets_pipeline/importing_translations.md)
