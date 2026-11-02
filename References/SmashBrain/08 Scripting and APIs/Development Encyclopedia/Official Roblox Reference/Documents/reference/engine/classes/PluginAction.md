---
title: PluginAction — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/PluginAction.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginAction.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PluginAction

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginAction.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Represents a generic performable action in Roblox Studio that can optionally
be bound to a keyboard shortcut.


`PluginAction` represents a generic performable action in Studio with no
directly‑associated [PluginToolbarButton](PluginToolbarButton.md). If
[AllowBinding](PluginAction.md) is `true`, the action can be
assigned a keyboard shortcut through Studio's **File**&nbsp;⟩ **Customize
Shortcuts** window.

A `PluginAction` must be created using the [Plugin:CreatePluginAction()](Plugin.md)
method in order to work as expected.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotReplicated"]

**Memory Category:** Instances

## Properties

### PluginAction.ActionId

A string that uniquely identifies this action.


A string that uniquely identifies this action. This string is the key used
when saving and loading the action's state in Roblox Studio.


**Type:** string

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

### PluginAction.AllowBinding

Determines whether the action can be assigned a keyboard shortcut in
Studio.


This property determines whether the action can be assigned a keyboard
shortcut through Studio's **File**&nbsp;⟩ **Customize Shortcuts** window.
Default is `true`.


**Type:** boolean

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

### PluginAction.StatusTip

The description of the action when viewing it from the keyboard shortcuts
window in Roblox Studio.


The description of the action when viewing it from the keyboard shortcuts
window in Roblox Studio.


**Type:** string

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

### PluginAction.Text

The text that is displayed when viewing this action in Roblox Studio.


The text that is displayed when viewing this action in Roblox Studio.


**Type:** string

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": false}

## Events

### PluginAction.Triggered

Fires when the action is triggered.


Fires when the action is triggered, typically through the keyboard
shortcut that it was bound to.


**Security:** PluginSecurity

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#pluginaction) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
