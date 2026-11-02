---
title: PluginManager — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/PluginManager.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginManager.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PluginManager

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginManager.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A deprecated singleton that was previously required to create plugins.


`PluginManager` is a deprecated singleton that was previously required to
create plugins. It still has some applicable uses, such as if you need to
create a [Plugin](Plugin.md) object from Studio's
[Command Bar](../../../studio/ui-overview.md#command-bar).


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Instances

## Methods

### PluginManager:CreatePlugin

Creates a new [Plugin](Plugin.md) object and returns it.


Creates a new [Plugin](Plugin.md) object and returns it.

Creating plugins this way is deprecated; see [Plugin](Plugin.md) for the
current process. `CreatePlugin` still has limited uses, such as creating a
[Plugin](Plugin.md) from Studio's
[Command Bar](../../../studio/ui-overview.md#command-bar).


**Returns**

- result (`Instance`): The newly created [Plugin](Plugin.md).


**Tags:** ["Deprecated", "CustomLuaState"]

**Deprecation Message:** The steps to create a plugin have changed. To learn more, see
`Class.Plugin`.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

### PluginManager:ExportPlace

Exports the place to an `.obj` file that is saved to the path chosen by
the user in a file save dialogue.


This method exports all geometry in the place to an `.obj` file. The file
is saved to the path chosen by the user in a file save dialogue (the
`filePath` argument is ignored).


**Parameters**

- filePath (`string`): Ignored. A file save dialogue determines the export path.


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### PluginManager:ExportSelection

Exports the current [Selection](Selection.md) to an `.obj` file that is saved to
the path chosen by the user in a file save dialogue.


This method exports all geometry in the current [Selection](Selection.md) to an
`.obj` file. The file is saved to the path chosen by the user in a file
save dialogue (the `filePath` argument is ignored).


**Parameters**

- filePath (`string`): Ignored. A file save dialogue determines the export path.


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#pluginmanager) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
