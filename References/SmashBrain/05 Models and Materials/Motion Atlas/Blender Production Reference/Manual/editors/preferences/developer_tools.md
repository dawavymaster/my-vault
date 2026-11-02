---
title: "Developer Tools"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/preferences/developer_tools.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/developer_tools.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/developer_tools.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Developer Tools

Section anchor. ^rst-79a532dbb9d40806

These preferences are reserved for features that aid Blender and add-on development.
This category is hidden by default and is visible after enabling
[Developer Extras](interface.md#^rst-2b58ff2e7ebff4e9).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_preferences_section_developer-tools.webp).
Blender Preferences Developer Tools section.

## Debug

Section anchor. ^rst-fb319370c9f043dd

Reference anchor: `bpy.types.PreferencesExperimental.use_undo_legacy`. ^rst-0fc0dad5e7008f78

**Undo Legacy**
Use legacy undo (slower than the new default one, but may be more stable in some cases).

Reference anchor: `bpy.types.PreferencesExperimental.override_auto_resync`. ^rst-6b158ae8907ce22c

**No Override Auto Resync**
Disables library overrides automatic resync detection and process on file load.
Enable when dealing with older blend-files that need manual Resync (Enforce) handling.

Reference anchor: `bpy.types.PreferencesExperimental.use_cycles_debug`. ^rst-54781e377a2ba0fd

**Cycles Debug**
Show the Cycles rendering debug panel.

Reference anchor: `bpy.types.PreferencesExperimental.show_asset_debug_info`. ^rst-c695ae063ea76715

**Asset Debug Info**
Enable some extra fields in the Asset Browser to aid debugging.

Reference anchor: `bpy.types.PreferencesExperimental.use_asset_indexing`. ^rst-7996d1d3e4465996

**Asset Indexing**
Disabling the asset indexer forces every asset library refresh to completely reread assets from disk.

Reference anchor: `bpy.types.PreferencesExperimental.use_viewport_debug`. ^rst-73873b45e12c0b6a

**Viewport Debug**
Enable viewport debugging options for developers in the overlays pop-over.

Reference anchor: `bpy.types.PreferencesExperimental.use_eevee_debug`. ^rst-d850f090a2794791

**EEVEE Debug**
Enable EEVEE debugging options for developers.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/developer_tools.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/preferences/developer_tools.html)
