---
title: DockWidgetPluginGuiInfo — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-datatype
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/datatypes/DockWidgetPluginGuiInfo.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/DockWidgetPluginGuiInfo.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# DockWidgetPluginGuiInfo

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/DockWidgetPluginGuiInfo.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes details for a [DockWidgetPluginGui](../classes/DockWidgetPluginGui.md).


The [DockWidgetPluginGuiInfo](DockWidgetPluginGuiInfo.md) data type describes details for a
[DockWidgetPluginGui](../classes/DockWidgetPluginGui.md). This data type is used when constructing a
[PluginGui](../classes/PluginGui.md) via the plugin's
[Plugin:CreateDockWidgetPluginGuiAsync()](../classes/Plugin.md) method.


## Constructors

### DockWidgetPluginGuiInfo.new

Returns a new DockWidgetPluginGuiInfo object.


The main constructor function for the [DockWidgetPluginGuiInfo](DockWidgetPluginGuiInfo.md).


**Parameters**

- InitialDockState (`InitialDockState`): 

- InitialEnabled (`bool`): 

- InitialEnabledShouldOverrideRestore (`bool`): 

- FloatingXSize (`number`): 

- FloatingYSize (`number`): 

- MinWidth (`number`): 

- MinHeight (`number`): 

## Properties

### DockWidgetPluginGuiInfo.InitialEnabled

The enabled state of the [PluginGui](../classes/PluginGui.md) if it does not have a saved
state from a previous session.


The initial enabled state of a [PluginGui](../classes/PluginGui.md) created using this
[DockWidgetPluginGuiInfo](DockWidgetPluginGuiInfo.md). If a [PluginGui](../classes/PluginGui.md) with the same
''pluginGuiId'' has previously been created in an earlier session of
Roblox Studio, then it will reload that saved enabled state (unless
`InitialEnabledShouldOverrideRestore` is true).


**Type:** bool

### DockWidgetPluginGuiInfo.InitialEnabledShouldOverrideRestore

If true, will override any saved enabled state with the `InitialEnabled`
value.


If true, the value of `InitialEnabled` will override the previously saved
enabled state of a [PluginGui](../classes/PluginGui.md) being created with this
[DockWidgetPluginGuiInfo](DockWidgetPluginGuiInfo.md). The previously saved enabled state is
loaded based on the `pluginGuiId` argument of
[Plugin:CreateDockWidgetPluginGuiAsync()](../classes/Plugin.md).


**Type:** bool

### DockWidgetPluginGuiInfo.FloatingXSize

The initial pixel width of the PluginGui when floating.


The initial pixel width of a [PluginGui](../classes/PluginGui.md) created using this
[DockWidgetPluginGuiInfo](DockWidgetPluginGuiInfo.md), when the [InitialDockState](../enums/InitialDockState.md) is
set to `Float`.


**Type:** number

### DockWidgetPluginGuiInfo.FloatingYSize

The initial pixel height of the PluginGui when floating.


The initial pixel height of a [PluginGui](../classes/PluginGui.md) created using this
[DockWidgetPluginGuiInfo](DockWidgetPluginGuiInfo.md), when the [InitialDockState](../enums/InitialDockState.md) is
set to `Float`.


**Type:** number

### DockWidgetPluginGuiInfo.MinWidth

The minimum pixel width of the PluginGui.


The minimum width of a [PluginGui](../classes/PluginGui.md) created using this
[DockWidgetPluginGuiInfo](DockWidgetPluginGuiInfo.md), in pixels.

Each platform has its own absolute minimum that Roblox will enforce. These
variations exist to account for the contents of the title bar (which
varies by platform) when the widget is floating. For example, on a Mac,
the width can never be less than ~80 pixels to accommodate the
close/minimize/maximize buttons.


**Type:** number

### DockWidgetPluginGuiInfo.MinHeight

The minimum pixel height of the PluginGui.


The minimum height of a [PluginGui](../classes/PluginGui.md) created using this
[DockWidgetPluginGuiInfo](DockWidgetPluginGuiInfo.md), in pixels.


**Type:** number

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20datatypes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Datatypes.md#dockwidgetpluginguiinfo) — 6 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
