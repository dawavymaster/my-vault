---
title: PluginToolbar — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/PluginToolbar.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginToolbar.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PluginToolbar

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginToolbar.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A toolbar created by [Plugin:CreateToolbar()](Plugin.md) that groups
[PluginToolbarButtons](PluginToolbarButton.md) in the Studio ribbon.


A `PluginToolbar` object is created by calling the
[Plugin:CreateToolbar()](Plugin.md) method and is used to contain
[PluginToolbarButtons](PluginToolbarButton.md).


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Instances

## Methods

### PluginToolbar:CreateButton

Creates a [PluginToolbarButton](PluginToolbarButton.md) that allows the user to initiate a
single, one-off action in Studio.


Creates a [PluginToolbarButton](PluginToolbarButton.md) that allows the user to initiate a
single, one-off action in Studio through its
[Click](PluginToolbarButton.md) event.


**Code Samples:** ["adding-a-plugin-toolbar-button"]

**Parameters**

- buttonId (`string`): A unique button ID.


- tooltip (`string`): The text displayed in the tooltip shown when a user hovers over the
button.


- iconname (`string`): The asset ID of the icon displayed in the button.


- text (`string`): Optional text displayed under the button icon.


**Returns**

- result (`PluginToolbarButton`): The created [PluginToolbarButton](PluginToolbarButton.md) instance.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#plugintoolbar) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
