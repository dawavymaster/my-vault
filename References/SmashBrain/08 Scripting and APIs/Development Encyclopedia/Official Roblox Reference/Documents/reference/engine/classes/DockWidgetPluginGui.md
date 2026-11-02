---
title: DockWidgetPluginGui — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/DockWidgetPluginGui.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DockWidgetPluginGui.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# DockWidgetPluginGui

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DockWidgetPluginGui.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A [PluginGui](PluginGui.md) that displays its contents in a dockable, resizable Roblox
Studio window.


**DockWidgetPluginGui** is a [PluginGui](PluginGui.md) that displays its contents
inside a dockable Roblox Studio window. It is used to create widgets similar
to the built-in **Animation Editor** and **Terrain Tools**.

This GUI can be created using [Plugin:CreateDockWidgetPluginGuiAsync()](Plugin.md).


**Inherits:** [PluginGui](PluginGui.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

## Properties

### DockWidgetPluginGui.HostWidgetWasRestored

Describes whether the previous state of this DockWidgetPluginGui was
restored when it was created.


Describes whether the previous state of this [DockWidgetPluginGui](DockWidgetPluginGui.md)
was restored when it was created.


**Type:** boolean

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20D-F.md#dockwidgetplugingui) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
