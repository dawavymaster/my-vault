---
title: PluginToolbarButton — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/PluginToolbarButton.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginToolbarButton.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PluginToolbarButton

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginToolbarButton.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A button on a [PluginToolbar](PluginToolbar.md) in the Studio ribbon, created by
[PluginToolbar:CreateButton()](PluginToolbar.md), that fires
[Click](PluginToolbarButton.md) when pressed.


A `PluginToolbarButton` object is created through the
[PluginToolbar:CreateButton()](PluginToolbar.md) function. It allows the user to initiate
a single, one-off action in Roblox Studio through the
[Click](PluginToolbarButton.md) event. Toolbar buttons can also be
assigned a keyboard shortcut through Studio's **File**&nbsp;⟩ **Customize
Shortcuts** window.

When pressed, the [Click](PluginToolbarButton.md) event fires. A
button will also remain in the pressed state, which may be set manually using
[SetActive()](PluginToolbarButton.md). Upon plugin activation
([Plugin:Activate()](https://create.roblox.com/docs/reference/engine/classes/Plugin.md%29), buttons in all other
[PluginToolbars](PluginToolbar.md) will be toggled off. If all buttons in a
toolbar are off, the toolbar's plugin is deactivated
([Plugin:Deactivate()](https://create.roblox.com/docs/reference/engine/classes/Plugin.md%29).

When the game viewport is not visible, buttons will be disabled as if their
[Enabled](PluginToolbarButton.md) property were false. Disabled
buttons are desaturated and do not respond to user clicks. By setting
[ClickableWhenViewportHidden](PluginToolbarButton.md)
to true, you can allow plugin buttons to remain clickable, such as during
script editing.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Instances

## Properties

### PluginToolbarButton.ClickableWhenViewportHidden

Determines whether the button can be clicked when the 3D viewport is
hidden, such as when a [Script](Script.md) is being edited in another tab.


This property determines whether a [PluginToolbarButton](PluginToolbarButton.md) may be
clicked while the 3D viewport is hidden, such as when a [Script](Script.md) is
being edited in another tab.

Typically, this property should be enabled if an action triggered by a
plugin button's [Click](PluginToolbarButton.md) event doesn't
occur in the 3D world ([Workspace](https://create.roblox.com/docs/reference/engine/classes/Workspace.md%29). For example, a button that
opens a widget should have this property as `true`, since showing a widget
is visible to the user even if the 3D view isn't visible.


**Type:** boolean

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": false}

### PluginToolbarButton.Enabled

Determines whether the button is clickable in general.


This property determines whether a button is clickable in general. When
`false`, the button will be greyed out and unclickable, preventing the
user from firing the [Click](PluginToolbarButton.md) event.
Buttons are enabled by default.

When re-enabling this property, the plugin button's state won't be
remembered from the previous state in which the user left the button in.
Instead, it will default to the last state set by
[SetActive()](PluginToolbarButton.md) or to the inactive
state if [SetActive()](PluginToolbarButton.md) was never
used.

Plugins should disable their buttons when the button action isn't relevant
in the current context. For example, a plugin button that assigns random
colors to selected should not be enabled when the selection contains no
parts.

See also
[ClickableWhenViewportHidden](PluginToolbarButton.md)
which determines whether a button is clickable when the game view is
hidden (and not just in general).


**Code Samples:** ["brickcolor-randomizer-plugin"]

**Type:** boolean

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": false}

### PluginToolbarButton.Icon

Determines what icon should represent the button.


This property determines which [Content](../datatypes/Content.md) should be shown for the
button's icon in the toolbar. When this property is not set, the button
will instead use the button's text given by
[PluginToolbar:CreateButton()](PluginToolbar.md).


**Type:** ContentId

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": false}

### PluginToolbarButton.IconContent

The content of the image used as the button's icon in the toolbar. Only
supports asset URIs.


This property sets the image content displayed as the button's icon in the
plugin toolbar. When this property is not set, the button instead displays
the text label provided when calling [PluginToolbar:CreateButton()](PluginToolbar.md).
Only asset URIs are supported for this property.


**Type:** Content

**Tags:** ["NotReplicated"]

**Security:** {"read": "PluginSecurity", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": false}

## Methods

### PluginToolbarButton:SetActive

Sets the state of the plugin button.


This method can be used to manually set the active state of the plugin
button.

When the [Enabled](PluginToolbarButton.md) property is toggled
back on, the button will either revert to the last state set by this
method or default to inactive if this method hasn't been used previously.


**Parameters**

- active (`boolean`): Whether to set the button to its active, pressed state (`true`) or its
inactive state (`false`).


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

## Events

### PluginToolbarButton.Click

Fires when the user presses and releases their cursor on the button.


This event fires when the [PluginToolbarButton](PluginToolbarButton.md) is pressed and
released by the user.

See also [SetActive()](PluginToolbarButton.md) to manually
set the state of the button.


**Code Samples:** ["plugintoolbarbutton-click"]

**Security:** PluginSecurity

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#plugintoolbarbutton) — 6 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
