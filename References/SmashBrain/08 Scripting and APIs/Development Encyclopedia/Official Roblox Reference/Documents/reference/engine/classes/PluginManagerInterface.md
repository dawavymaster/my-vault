---
title: PluginManagerInterface — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/PluginManagerInterface.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginManagerInterface.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PluginManagerInterface

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginManagerInterface.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The singleton object returned by the global `PluginManager()` function,
exposing a small set of legacy Studio plugin utilities.


`PluginManagerInterface` is the singleton object returned by the global
`PluginManager()` function, which can be called from a plugin or from Studio's
[Command Bar](../../../studio/ui-overview.md#command-bar). It provides a small
set of legacy Studio utilities for exporting geometry —
[PluginManagerInterface:ExportPlace()](PluginManagerInterface.md) and
[PluginManagerInterface:ExportSelection()](PluginManagerInterface.md) — along with the deprecated
[PluginManagerInterface:CreatePlugin()](PluginManagerInterface.md) method. Calling the
`PluginManager()` global requires plugin security.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

## Methods

### PluginManagerInterface:CreatePlugin

Deprecated. Creates and returns a new [Plugin](Plugin.md); use [Plugin](Plugin.md)
instead.


Creates and returns a new [Plugin](Plugin.md) object, attached to the current
place's data model. The returned plugin is associated with the plugin that
called this method, so it unloads together with its creator.

This method is deprecated. The steps to create a plugin have changed, and
new work should use [Plugin](Plugin.md) directly rather than constructing one
through `PluginManager()`. Calling this method requires plugin security.


**Returns**

- result (`Instance`): The newly created [Plugin](Plugin.md).


**Tags:** ["Deprecated", "CustomLuaState"]

**Deprecation Message:** The steps to create a plugin have changed. To learn more, see
`Class.Plugin`.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

### PluginManagerInterface:ExportPlace

Exports the entire place to an `.obj` file saved to a path chosen by the
user in a file save dialog.


Exports all geometry in the place to an `.obj` file. The file is saved to
the path chosen by the user in a file save dialog; the `filePath` argument
is ignored.


**Parameters**

- filePath (`string`): Ignored. A file save dialog determines the export path.


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### PluginManagerInterface:ExportSelection

Exports the current [Selection](Selection.md) to an `.obj` file saved to a path
chosen by the user in a file save dialog.


Exports all geometry in the current [Selection](Selection.md) to an `.obj` file.
The file is saved to the path chosen by the user in a file save dialog;
the `filePath` argument is ignored.


**Parameters**

- filePath (`string`): Ignored. A file save dialog determines the export path.


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#pluginmanagerinterface) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
