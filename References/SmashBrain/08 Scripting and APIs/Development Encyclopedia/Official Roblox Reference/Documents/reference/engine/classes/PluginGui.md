---
title: PluginGui — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/PluginGui.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginGui.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PluginGui

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginGui.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An abstract base class for GUIs that display [GuiObjects](GuiObject.md) in
Roblox Studio widgets.


PluginGui is an abstract class for GUIs that allow the display of
[GuiObjects](GuiObject.md) in various Roblox Studio widgets. As of right
now, the only available PluginGui type is [DockWidgetPluginGui](DockWidgetPluginGui.md), but
there may be more in the future!


**Inherits:** [LayerCollector](LayerCollector.md)

**Descendants:** [DockWidgetPluginGui](DockWidgetPluginGui.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

## Properties

### PluginGui.Title

The title that is displayed above the contents of the [PluginGui](PluginGui.md).


The title that is displayed above the contents of the [PluginGui](PluginGui.md).
Defaults to empty string.


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

## Methods

### PluginGui:BindToClose

Binds a function that runs when the user closes the [PluginGui](PluginGui.md).


This method binds a function that runs when the user clicks the close
button of the [PluginGui](PluginGui.md). The widget closes and its
[Enabled](LayerCollector.md) property becomes `false` even when
a function is bound, so the function can't prevent or delay closing. Use
it to perform tasks such as saving work when the widget closes.

For example, the following code saves work when the user closes the
widget:

```lua
local function saveWork()
	-- Save the user's work here.
end

pluginGui:BindToClose(function()
	saveWork()
end)
```

Call `BindToClose()` without an argument to unbind the current function:

```lua
pluginGui:BindToClose()
```

See also:

- [Plugin:CreateDockWidgetPluginGuiAsync()](Plugin.md) to create a
  [PluginGui](PluginGui.md)
- [DataModel:BindToClose()](DataModel.md), which can be used to bind a function to
  the game ending and should not be confused with this function


**Parameters**

- function (`Function`): The function to bind the close button to. If no function is specified
then any previously specified function will be unbound.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

### PluginGui:GetRelativeMousePosition

Returns the position of the mouse relative to the PluginGui.


GetRelativeMousePosition returns the position of the mouse relative to the
top-left corner of the [PluginGui](PluginGui.md). The returned value changes only
if a mouse input began on the PluginGui, or if the mouse is presently
hovering over the window.


**Code Samples:** ["plugingui-getrelativemouseposition"]

**Returns**

- result (`Vector2`): The screen position of the mouse relative to the PluginGui in pixels.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

## Events

### PluginGui.PluginDragDropped

Fires when the user releases their mouse when hovering over a PluginGui
during a drag operation started by [Plugin:StartDrag()](Plugin.md).


**PluginDragDropped** fires when the user releases their mouse over a
[PluginGui](PluginGui.md) during a drag operation started by
[Plugin:StartDrag()](Plugin.md).

See also:

- [PluginGui.PluginDragEntered](PluginGui.md)
- [PluginGui.PluginDragLeft](PluginGui.md)
- [PluginGui.PluginDragMoved](PluginGui.md)


**Code Samples:** ["plugin-drag-and-drop"]

**Parameters**

- dragData (`Dictionary`): A copy of the data originally passed to [Plugin:StartDrag()](Plugin.md).


**Security:** PluginSecurity

**Capabilities:** ["UI"]

### PluginGui.PluginDragEntered

Fires when the user's mouse enters a PluginGui during a drag operation
started by [Plugin:StartDrag()](Plugin.md).


**PluginDragEntered** fires when the user's mouse enters the
[PluginGui](PluginGui.md) during a drag operation started by
[Plugin:StartDrag()](Plugin.md).

This event is useful for displaying a "Drop Here" UI on PluginGuis where a
drag operation can be dropped. Such a UI should be hidden when either
[PluginDragLeft](PluginGui.md) or
[PluginDragDropped](PluginGui.md) fire.

See also:

- [PluginGui.PluginDragLeft](PluginGui.md)
- [PluginGui.PluginDragMoved](PluginGui.md)
- [PluginGui.PluginDragDropped](PluginGui.md)


**Code Samples:** ["plugin-drag-and-drop"]

**Parameters**

- dragData (`Dictionary`): A copy of the data originally passed to [Plugin:StartDrag()](Plugin.md).


**Security:** PluginSecurity

**Capabilities:** ["UI"]

### PluginGui.PluginDragLeft

Fires when the user's mouse leaves a PluginGui during a drag operation
started by [Plugin:StartDrag()](Plugin.md).


**PluginDragLeft** fires when the user's mouse leaves a [PluginGui](PluginGui.md)
during a drag operation started by [Plugin:StartDrag()](Plugin.md).

This event and [PluginDragDropped](PluginGui.md) are
useful for hiding a "Drop Here" UI on PluginGuis where a drag operation
can be dropped. Such a UI should be shown when either
[PluginDragEntered](PluginGui.md) fires.

See also:

- [PluginGui.PluginDragEntered](PluginGui.md)
- [PluginGui.PluginDragMoved](PluginGui.md)
- [PluginGui.PluginDragDropped](PluginGui.md)


**Code Samples:** ["plugin-drag-and-drop"]

**Parameters**

- dragData (`Dictionary`): A copy of the data originally passed to [Plugin:StartDrag()](Plugin.md).


**Security:** PluginSecurity

**Capabilities:** ["UI"]

### PluginGui.PluginDragMoved

Fires when the user's mouse moves within a PluginGui during a drag
operation started by [Plugin:StartDrag()](Plugin.md).


**PluginDragMoved** fires when the user's mouse moves within a
[PluginGui](PluginGui.md) during a drag operation started by
[Plugin:StartDrag()](Plugin.md).

See also:

- [PluginGui.PluginDragEntered](PluginGui.md)
- [PluginGui.PluginDragLeft](PluginGui.md)
- [PluginGui.PluginDragDropped](PluginGui.md)


**Parameters**

- dragData (`Dictionary`): A copy of the data originally passed to [Plugin:StartDrag()](Plugin.md).


**Security:** PluginSecurity

**Capabilities:** ["UI"]

### PluginGui.WindowFocused

Fires when the user begins interacting with the window of the PluginGui.


**WindowFocused** fires immediately when the user starts interacting with
the PluginGui's window, usually by clicking on it. This functions works
similarly to the similarly-named [UserInputService.WindowFocused](UserInputService.md)
event. It fires before any [GuiObject.InputBegan](GuiObject.md) events related to
mouse buttons.

If another [PluginGui](PluginGui.md) is in focus and the user focuses this
PluginGui, then this event fires after the other's
[WindowFocusReleased](PluginGui.md) event. However,
if the main game window was in focus, this event fires **after**
[UserInputService.WindowFocusReleased](UserInputService.md).


**Code Samples:** ["plugingui-focus"]

**Security:** PluginSecurity

**Capabilities:** ["UI"]

### PluginGui.WindowFocusReleased

Fires when the user stops interacting with the window of the PluginGui.


**WindowFocusReleased** fires immediately when the user stops interacting
with the PluginGui's window, usually by clicking on something not in the
window. This functions works similarly to the similarly-named
[UserInputService.WindowFocusReleased](UserInputService.md) event.

If focus is moving to another [PluginGui](PluginGui.md) while the user had this
PluginGui in focus, then this event fires before the other's
[WindowFocused](PluginGui.md) event. However, if the main
game window is being put in focus, this event fires **after**
[UserInputService.WindowFocused](UserInputService.md).


**Code Samples:** ["plugingui-focus"]

**Security:** PluginSecurity

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#plugingui) — 8 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
