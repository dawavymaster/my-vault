---
title: "Godot 4.7 - SyntaxHighlighter"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_syntaxhighlighter.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_syntaxhighlighter.rst) · [Unmodified local source](../../Source%20Files/classes/class_syntaxhighlighter.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# SyntaxHighlighter


**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

**Inherited By:** [CodeHighlighter](class_codehighlighter.md), [EditorSyntaxHighlighter](https://docs.godotengine.org/en/4.7/classes/class_editorsyntaxhighlighter.html)

Base class for syntax highlighters. Provides syntax highlighting data to a [TextEdit](class_textedit.md).



## Description


Base class for syntax highlighters. Provides syntax highlighting data to a [TextEdit](class_textedit.md). The associated [TextEdit](class_textedit.md) will call into the **SyntaxHighlighter** on an as-needed basis.

**Note:** A **SyntaxHighlighter** instance should not be used across multiple [TextEdit](class_textedit.md) nodes.



## Methods




```text
+-------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                              | :ref:`_clear_highlighting_cache<class_SyntaxHighlighter_private_method__clear_highlighting_cache>`\ (\ ) |virtual|                                               |
+-------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Dictionary<class_Dictionary>` | :ref:`_get_line_syntax_highlighting<class_SyntaxHighlighter_private_method__get_line_syntax_highlighting>`\ (\ line\: :ref:`int<class_int>`\ ) |virtual| |const| |
+-------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                              | :ref:`_update_cache<class_SyntaxHighlighter_private_method__update_cache>`\ (\ ) |virtual|                                                                       |
+-------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                              | :ref:`clear_highlighting_cache<class_SyntaxHighlighter_method_clear_highlighting_cache>`\ (\ )                                                                   |
+-------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Dictionary<class_Dictionary>` | :ref:`get_line_syntax_highlighting<class_SyntaxHighlighter_method_get_line_syntax_highlighting>`\ (\ line\: :ref:`int<class_int>`\ )                             |
+-------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`TextEdit<class_TextEdit>`     | :ref:`get_text_edit<class_SyntaxHighlighter_method_get_text_edit>`\ (\ ) |const|                                                                                 |
+-------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                              | :ref:`update_cache<class_SyntaxHighlighter_method_update_cache>`\ (\ )                                                                                           |
+-------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Method Descriptions




|void| **_clear_highlighting_cache**\ (\ ) |virtual| `🔗`

Virtual method which can be overridden to clear any local caches.


----




Virtual method which can be overridden to return syntax highlighting data.

See `get_line_syntax_highlighting()` for more details.


----



|void| **_update_cache**\ (\ ) |virtual| `🔗`

Virtual method which can be overridden to update any local caches.


----



|void| **clear_highlighting_cache**\ (\ ) `🔗`

Clears all cached syntax highlighting data.

Then calls overridable method `_clear_highlighting_cache()`.


----




Returns the syntax highlighting data for the line at index `line`. If the line is not cached, calls `_get_line_syntax_highlighting()` first to calculate the data.

Each entry is a column number containing a nested [Dictionary](class_dictionary.md). The column number denotes the start of a region, the region will end if another region is found, or at the end of the line. The nested [Dictionary](class_dictionary.md) contains the data for that region. Currently only the key `"color"` is supported.

**Example:** Possible return value. This means columns `0` to `4` should be red, and columns `5` to the end of the line should be green:


```text
{
    0: {
        "color": Color(1, 0, 0)
    },
    5: {
        "color": Color(0, 1, 0)
    }
}
```


----




Returns the associated [TextEdit](class_textedit.md) node.


----



|void| **update_cache**\ (\ ) `🔗`

Clears then updates the **SyntaxHighlighter** caches. Override `_update_cache()` for a callback.

**Note:** This is called automatically when the associated [TextEdit](class_textedit.md) node, updates its own cache.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [CodeHighlighter](class_codehighlighter.md) · [TextEdit](class_textedit.md) · [Dictionary](class_dictionary.md) · [int](class_int.md)
