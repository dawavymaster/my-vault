---
title: PluginMenu — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/PluginMenu.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginMenu.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PluginMenu

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginMenu.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A context menu that can be shown in Studio. Displays a list of
[PluginActions](PluginAction.md) and supports submenus.


`PluginMenu` represents a context menu which can be shown in Studio to display
a list of [PluginActions](PluginAction.md) and which also supports submenus.
A `PluginMenu` must be created using the [Plugin:CreatePluginMenu()](Plugin.md)
method in order to work as expected.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

**Code Samples:** ["creating-a-pluginaction-and-pluginmenu"]

## Properties

### PluginMenu.Icon

The icon to be displayed when used as a submenu.


This property determines the icon to be displayed when used as a submenu.
It defaults to an empty string `""`.


**Type:** string

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": false}

### PluginMenu.Title

The text to be displayed when used as a submenu.


This property determines the text to be displayed when a
[PluginMenu](PluginMenu.md) is used as a submenu. It defaults to an empty string
`""`.


**Type:** string

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": false}

### PluginMenu.Visible

Determines whether the menu is shown when it is used as a submenu.


This property determines whether a [PluginMenu](PluginMenu.md) is shown when it is
displayed as a submenu of another menu, that is, when it has been added to
a parent menu through [PluginMenu:AddMenu()](PluginMenu.md). It defaults to `true`;
setting it to `false` hides the submenu's entry in its parent menu.


**Type:** boolean

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

## Methods

### PluginMenu:AddAction

Adds the given action to the menu.


Adds the given action to the menu.


**Parameters**

- action (`Instance`): The action to add.


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### PluginMenu:AddMenu

Adds the given menu as a separator.


Adds the given menu as a separator.


**Parameters**

- menu (`Instance`): The menu to add as a submenu. Uses its [Title](PluginMenu.md)
and [Icon](PluginMenu.md) to display.


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### PluginMenu:AddNewAction

Creates a temporary action that is hidden from Studio's customize
shortcuts window.


Creates a temporary action that is hidden from Studio's **File**&nbsp;⟩
**Customize Shortcuts** window.


**Parameters**

- actionId (`string`): Must be a unique string that identifies this [PluginAction](PluginAction.md) from
others.


- text (`string`): The text to be displayed.


- icon (`string`): The icon to be displayed.


**Returns**

- result (`Instance`): The created [PluginAction](PluginAction.md).


**Security:** PluginSecurity

**Thread Safety:** Unsafe

### PluginMenu:AddSeparator

Adds a separator between items in the menu.


Adds a separator between items in the menu.


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### PluginMenu:Clear

Clears the menu.


Clears the menu.


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### PluginMenu:ShowAsync

Shows the menu at the mouse cursor. Yields until either an item is
selected or the menu is closed.


Shows the menu at the mouse cursor. It yields until either an item is
selected or the menu is closed. The selected action fires its
[PluginAction.Triggered](PluginAction.md) event.


**Returns**

- result (`Instance`): The [PluginAction](PluginAction.md) item that was selected or `nil`.


**Tags:** ["Yields"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#pluginmenu) — 5 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
