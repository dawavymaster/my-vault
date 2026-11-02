---
title: InitialDockState — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/InitialDockState.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/InitialDockState.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# InitialDockState

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/InitialDockState.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the initial docking state of a [DockWidgetPluginGui](../classes/DockWidgetPluginGui.md).


Specifies where a [DockWidgetPluginGui](../classes/DockWidgetPluginGui.md) is initially positioned in
Roblox Studio when it is created for the first time. The value is supplied as
the `initialDockState` field of [DockWidgetPluginGuiInfo](../datatypes/DockWidgetPluginGuiInfo.md), which is
passed to [Plugin:CreateDockWidgetPluginGuiAsync()](../classes/Plugin.md). If Roblox Studio
has a saved layout entry for the plugin widget, that saved layout takes
precedence and this value is ignored;
[DockWidgetPluginGui.HostWidgetWasRestored](../classes/DockWidgetPluginGui.md) is `true` in that case.


## Items

### Top

The widget will appear docked above the game screen.


**Value:** 0

### Bottom

The widget will appear docked below the game screen.


**Value:** 1

### Left

The widget will appear docked to the left of the game screen.


**Value:** 2

### Right

The widget will appear docked to the right of the game screen.


**Value:** 3

### Float

The widget will not be docked to any side of the game screen, and instead
can be freely dragged around.


**Value:** 4

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
