---
title: "Godot 4.7 - CodeHighlighter"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_codehighlighter.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_codehighlighter.rst) · [Unmodified local source](../../Source%20Files/classes/class_codehighlighter.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# CodeHighlighter


**Inherits:** [SyntaxHighlighter](class_syntaxhighlighter.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A syntax highlighter intended for code.



## Description


By adjusting various properties of this resource, you can change the colors of strings, comments, numbers, and other text patterns inside a [TextEdit](class_textedit.md) control.



## Properties




```text
+-------------------------------------+------------------------------------------------------------------------------------+-----------------------+
| :ref:`Dictionary<class_Dictionary>` | :ref:`color_regions<class_CodeHighlighter_property_color_regions>`                 | ``{}``                |
+-------------------------------------+------------------------------------------------------------------------------------+-----------------------+
| :ref:`Color<class_Color>`           | :ref:`function_color<class_CodeHighlighter_property_function_color>`               | ``Color(0, 0, 0, 1)`` |
+-------------------------------------+------------------------------------------------------------------------------------+-----------------------+
| :ref:`Dictionary<class_Dictionary>` | :ref:`keyword_colors<class_CodeHighlighter_property_keyword_colors>`               | ``{}``                |
+-------------------------------------+------------------------------------------------------------------------------------+-----------------------+
| :ref:`Dictionary<class_Dictionary>` | :ref:`member_keyword_colors<class_CodeHighlighter_property_member_keyword_colors>` | ``{}``                |
+-------------------------------------+------------------------------------------------------------------------------------+-----------------------+
| :ref:`Color<class_Color>`           | :ref:`member_variable_color<class_CodeHighlighter_property_member_variable_color>` | ``Color(0, 0, 0, 1)`` |
+-------------------------------------+------------------------------------------------------------------------------------+-----------------------+
| :ref:`Color<class_Color>`           | :ref:`number_color<class_CodeHighlighter_property_number_color>`                   | ``Color(0, 0, 0, 1)`` |
+-------------------------------------+------------------------------------------------------------------------------------+-----------------------+
| :ref:`Color<class_Color>`           | :ref:`symbol_color<class_CodeHighlighter_property_symbol_color>`                   | ``Color(0, 0, 0, 1)`` |
+-------------------------------------+------------------------------------------------------------------------------------+-----------------------+
```




## Methods




```text
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`add_color_region<class_CodeHighlighter_method_add_color_region>`\ (\ start_key\: :ref:`String<class_String>`, end_key\: :ref:`String<class_String>`, color\: :ref:`Color<class_Color>`, line_only\: :ref:`bool<class_bool>` = false\ ) |
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`add_keyword_color<class_CodeHighlighter_method_add_keyword_color>`\ (\ keyword\: :ref:`String<class_String>`, color\: :ref:`Color<class_Color>`\ )                                                                                     |
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`add_member_keyword_color<class_CodeHighlighter_method_add_member_keyword_color>`\ (\ member_keyword\: :ref:`String<class_String>`, color\: :ref:`Color<class_Color>`\ )                                                                |
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`clear_color_regions<class_CodeHighlighter_method_clear_color_regions>`\ (\ )                                                                                                                                                           |
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`clear_keyword_colors<class_CodeHighlighter_method_clear_keyword_colors>`\ (\ )                                                                                                                                                         |
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`clear_member_keyword_colors<class_CodeHighlighter_method_clear_member_keyword_colors>`\ (\ )                                                                                                                                           |
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Color<class_Color>` | :ref:`get_keyword_color<class_CodeHighlighter_method_get_keyword_color>`\ (\ keyword\: :ref:`String<class_String>`\ ) |const|                                                                                                                |
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Color<class_Color>` | :ref:`get_member_keyword_color<class_CodeHighlighter_method_get_member_keyword_color>`\ (\ member_keyword\: :ref:`String<class_String>`\ ) |const|                                                                                           |
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`   | :ref:`has_color_region<class_CodeHighlighter_method_has_color_region>`\ (\ start_key\: :ref:`String<class_String>`\ ) |const|                                                                                                                |
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`   | :ref:`has_keyword_color<class_CodeHighlighter_method_has_keyword_color>`\ (\ keyword\: :ref:`String<class_String>`\ ) |const|                                                                                                                |
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`   | :ref:`has_member_keyword_color<class_CodeHighlighter_method_has_member_keyword_color>`\ (\ member_keyword\: :ref:`String<class_String>`\ ) |const|                                                                                           |
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`remove_color_region<class_CodeHighlighter_method_remove_color_region>`\ (\ start_key\: :ref:`String<class_String>`\ )                                                                                                                  |
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`remove_keyword_color<class_CodeHighlighter_method_remove_keyword_color>`\ (\ keyword\: :ref:`String<class_String>`\ )                                                                                                                  |
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`remove_member_keyword_color<class_CodeHighlighter_method_remove_member_keyword_color>`\ (\ member_keyword\: :ref:`String<class_String>`\ )                                                                                             |
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_color_regions**\ (\ value\: [Dictionary](class_dictionary.md)\ )
- [Dictionary](class_dictionary.md) **get_color_regions**\ (\ )

Sets the color regions. All existing regions will be removed. The [Dictionary](class_dictionary.md) key is the region start and end key, separated by a space. The value is the region color.


----





- |void| **set_function_color**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_function_color**\ (\ )

Sets color for functions. A function is a non-keyword string followed by a '('.


----





- |void| **set_keyword_colors**\ (\ value\: [Dictionary](class_dictionary.md)\ )
- [Dictionary](class_dictionary.md) **get_keyword_colors**\ (\ )

Sets the keyword colors. All existing keywords will be removed. The [Dictionary](class_dictionary.md) key is the keyword. The value is the keyword color.


----





- |void| **set_member_keyword_colors**\ (\ value\: [Dictionary](class_dictionary.md)\ )
- [Dictionary](class_dictionary.md) **get_member_keyword_colors**\ (\ )

Sets the member keyword colors. All existing member keyword will be removed. The [Dictionary](class_dictionary.md) key is the member keyword. The value is the member keyword color.


----





- |void| **set_member_variable_color**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_member_variable_color**\ (\ )

Sets color for member variables. A member variable is non-keyword, non-function string proceeded with a '.'.


----





- |void| **set_number_color**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_number_color**\ (\ )

Sets the color for numbers.


----





- |void| **set_symbol_color**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_symbol_color**\ (\ )

Sets the color for symbols.


----



## Method Descriptions




|void| **add_color_region**\ (\ start_key\: [String](class_string.md), end_key\: [String](class_string.md), color\: [Color](class_color.md), line_only\: [bool](class_bool.md) = false\ ) `🔗`

Adds a color region (such as for comments or strings) from `start_key` to `end_key`. Both keys should be symbols, and `start_key` must not be shared with other delimiters.

If `line_only` is `true` or `end_key` is an empty [String](class_string.md), the region does not carry over to the next line.


----



|void| **add_keyword_color**\ (\ keyword\: [String](class_string.md), color\: [Color](class_color.md)\ ) `🔗`

Sets the color for a keyword.

The keyword cannot contain any symbols except '\_'.


----



|void| **add_member_keyword_color**\ (\ member_keyword\: [String](class_string.md), color\: [Color](class_color.md)\ ) `🔗`

Sets the color for a member keyword.

The member keyword cannot contain any symbols except '\_'.

It will not be highlighted if preceded by a '.'.


----



|void| **clear_color_regions**\ (\ ) `🔗`

Removes all color regions.


----



|void| **clear_keyword_colors**\ (\ ) `🔗`

Removes all keywords.


----



|void| **clear_member_keyword_colors**\ (\ ) `🔗`

Removes all member keywords.


----




Returns the color for a keyword.


----




Returns the color for a member keyword.


----




Returns `true` if the start key exists, else `false`.


----




Returns `true` if the keyword exists, else `false`.


----




Returns `true` if the member keyword exists, else `false`.


----



|void| **remove_color_region**\ (\ start_key\: [String](class_string.md)\ ) `🔗`

Removes the color region that uses that start key.


----



|void| **remove_keyword_color**\ (\ keyword\: [String](class_string.md)\ ) `🔗`

Removes the keyword.


----



|void| **remove_member_keyword_color**\ (\ member_keyword\: [String](class_string.md)\ ) `🔗`

Removes the member keyword.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [SyntaxHighlighter](class_syntaxhighlighter.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [TextEdit](class_textedit.md) · [Dictionary](class_dictionary.md) · [Color](class_color.md) · [String](class_string.md) · [bool](class_bool.md)
