---
title: "Godot 4.7 - Internationalizing plugins"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "plugins"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/plugins/editor/internationalizing_plugins.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/plugins/editor/internationalizing_plugins.rst) · [Unmodified local source](../../../../Source%20Files/tutorials/plugins/editor/internationalizing_plugins.rst) · [CC-BY-3.0 license](../../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Internationalizing plugins


In the same way [doc_internationalizing_games](../../i18n/internationalizing_games.md) works, you can create translations
for editor plugins. Everything that applies to games also applies to plugins,
but the process of enabling translations for plugins is slightly different.

After generating your CSV or POT file and creating translations, you cannot simply
load the translations in the project settings; instead, you must go through
the [class_TranslationServer](../../../classes/class_translationserver.md) to add a new [class_TranslationDomain](../../../classes/class_translationdomain.md).


```text
func _enter_tree():
    var domain = TranslationServer.get_or_add_domain("addons/my_plugin")
    var dir = "res://addons/my_plugin/locale"
    for file in DirAccess.get_files_at(dir):
        var translation = ResourceLoader.load(dir.path_join(file)) as Translation
        if translation:
            domain.add_translation(translation)

    # Existing plugin initialization...
```

The above code will load all available translations for your plugin, assuming the translations
are located in the `addons/my_plugin/locale` directory. You should also choose a unique
translation domain name to avoid collisions with other domains; using your plugin's path
as the domain name ensures this.

If we consider the dock from [doc_making_plugins_custom_dock](making_plugins.md), you now need to tell the dock
to use this translation domain:


```text
dock.set_translation_domain("addons/my_plugin")
```

The last thing you need to do is remove the translation domain when the plugin is disabled:


```text
func _exit_tree():
    # Existing plugin cleanup...
    TranslationServer.remove_domain("addons/my_plugin")
```

With all of this done, you can change the editor's language to check your translations.


**Note:** 


    You will need to disable and re-enable your plugin once, as it needs to call

Related: [Plugins hub](../../../../Topic%20Hubs/Plugins.md) · [Library index](../../../../INDEX.md) · [Internationalizing games](../../i18n/internationalizing_games.md) · [TranslationServer](../../../classes/class_translationserver.md) · [TranslationDomain](../../../classes/class_translationdomain.md) · [Making plugins](making_plugins.md) · [Node](../../../classes/class_node.md)
