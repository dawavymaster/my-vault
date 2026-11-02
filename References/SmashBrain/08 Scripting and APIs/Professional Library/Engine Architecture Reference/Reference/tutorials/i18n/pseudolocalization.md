---
title: "Godot 4.7 - Pseudolocalization"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "i18n"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/i18n/pseudolocalization.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/i18n/pseudolocalization.rst) · [Unmodified local source](../../../Source%20Files/tutorials/i18n/pseudolocalization.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Pseudolocalization



## Introduction


When creating a game, the process of localization usually starts when development
has finished. This means that translations aren't available during development
for testing whether the project is internationalized properly.

Godot offers pseudolocalization as a way to test how robust the project is
when it comes to locale changes. Pseudolocalization simulates changes that
might take place during localization. This way, any issues regarding
internationalization can be recognized early on during development.


**Seealso:** 


    You can see how pseudolocalization works in action using the
    [Pseudolocalizaton demo project](https://github.com/godotengine/godot-demo-projects/tree/master/gui/pseudolocalization).


## Enabling and configuring pseudolocalization


Enabling pseudolocalization and the configurations related to it is as simple as
toggling a checkbox in the project settings. These settings can be found in
after enabling the `Advanced` toggle in the project settings dialog:


[Source image: pseudolocalization_settings.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/i18n/img/pseudolocalization_settings.webp)


Pseudolocalization can also be `toggled at runtime from a script`.


## Pseudolocalization configurations


Pseudolocalization in Godot can be set up according to the specific use case of the
project. Here are the pseudolocalization properties that can be configured through
project settings:

- `replace_with_accents`: Replaces all characters in the string with their accented
  variants. *"The quick brown fox jumped over the lazy dog"* will be converted to
  *"Ŧh̀é q́üíćḱ ḅŕôŵή f́ôx́ ǰüm̀ṕéd́ ôṽéŕ ŧh̀é łáźý d́ôǵ"* when this setting is enabled.
  This can be used to spot untranslated strings that won't have accents,
  but is also useful to check for missing glyphs in the font(s) used by the project.
- `double_vowels`: Doubles all the vowels in the string. It is a good approximation
  to simulate expansion of text during localization.
  This can be used to check for text that would overflow its container
  (such as buttons).
- `fake_bidi`: Fake bidirectional text (simulates right-to-left text). This is useful to
  simulate right-to-left writing systems to check for potential layout issues that would occur in languages using right-to-left scripts.
- `override`: Replaces all the characters in the string with an asterisk (`*`). This is useful for
  quickly finding text that isn't being localized.
- `expansion_ratio`: Can be used in cases where doubling the vowels isn't a sufficient
  approximation. This setting pads the string with underscores (`_`) and expands it by the given ratio.
  An expansion ratio of `0.3` is sufficient for most practical cases; it will increase
  the length of the string by 30%.
- `prefix` and `suffix`: These properties can be used to specify a prefix and suffix to wrap
  the text in.
- `skip_placeholders`: Skips placeholders for string formatting like `%s` and `%f`.
  This is useful to identify places where more arguments are required for the formatted
  string to display correctly.

All of these properties can be toggled as needed according to the project's use case.



## Configuring pseudolocalization at runtime


Pseudolocalization can be toggled at runtime using the
in TranslationServer.
However, if runtime configuration of pseudolocalization properties is required,
they can be directly configured using
and then calling
which reparses the pseudolocalization properties and reloads the pseudolocalization.
The following code snippet shall turn on `replace_with_accents` and `double_vowels` properties
and then call `reload_pseudolocalization()` for the changes to get reflected:


```text
ProjectSettings.set_setting("internationalization/pseudolocalization/replace_with_accents", true)
ProjectSettings.set_setting("internationalization/pseudolocalization/double_vowels", true)
TranslationServer.reload_pseudolocalization()
```

Related: [I18N hub](../../../Topic%20Hubs/I18N.md) · [Library index](../../../INDEX.md) · [TranslationServer](../../classes/class_translationserver.md) · [ProjectSettings](../../classes/class_projectsettings.md)
