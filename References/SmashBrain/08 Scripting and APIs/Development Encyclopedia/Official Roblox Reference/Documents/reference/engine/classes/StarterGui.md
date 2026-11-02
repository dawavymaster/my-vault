---
title: StarterGui — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/StarterGui.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StarterGui.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# StarterGui

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StarterGui.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A container for [LayerCollector](LayerCollector.md) objects to be copied into the
[PlayerGui](PlayerGui.md) of [Players](Player.md). Also provides a range of
functions for interacting with the [CoreGui](CoreGui.md).


[StarterGui](StarterGui.md) is a container object designed to hold
[LayerCollector](LayerCollector.md) objects such as [ScreenGuis](ScreenGui.md).

When a [Player.Character](Player.md) spawns, the contents of their
[PlayerGui](PlayerGui.md) (if any) are emptied. Children of the [StarterGui](StarterGui.md) are
then copied along with their descendants into the [PlayerGui](PlayerGui.md). Note,
however, that [LayerCollector](LayerCollector.md) objects such as
[ScreenGuis](ScreenGui.md) with their
[ResetOnSpawn](LayerCollector.md) property set to `false` will
only be placed into each player's [PlayerGui](PlayerGui.md) once and will not be
deleted when the [Player](Player.md) respawns.

[StarterGui](StarterGui.md) also includes a range of functions allowing you to interact
with the [CoreGui](CoreGui.md). For example [StarterGui:SetCoreGuiEnabled()](StarterGui.md)
can be used to disable elements of the [CoreGui](CoreGui.md), and
[StarterGui:SetCore()](StarterGui.md) can perform a range of functions including
creating notifications and system messages.


**Inherits:** [BasePlayerGui](BasePlayerGui.md)

**Tags:** ["NotCreatable", "Service"]

**Memory Category:** Instances

## Properties

### StarterGui.ClipsDescendantsSupportsRotation

Determines whether the [ClipsDescendants](GuiObject.md)
property of a [GuiObject](GuiObject.md) clips **rotated** descendants.


If `true`, the [ClipsDescendants](GuiObject.md)
property of a [GuiObject](GuiObject.md) clips its **rotated** descendants.


**Type:** RolloutState

**Tags:** ["NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### StarterGui.ProcessUserInput

Allows this service to process input like [PlayerGui](PlayerGui.md) and
[CoreGui](CoreGui.md) do.


Allows [StarterGui](StarterGui.md) to process input like [PlayerGui](PlayerGui.md) and
[CoreGui](CoreGui.md) do. The default value is `false`.


**Type:** boolean

**Tags:** ["Hidden", "NotReplicated"]

**Security:** {"read": "PluginSecurity", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["UI"]

### StarterGui.ResetPlayerGuiOnSpawn

Determines whether each child parented to the StarterGui will be cloned
into a player's PlayerGui when that player's character is respawned.


If set to true, each child parented to the [StarterGui](StarterGui.md) will be
cloned into a player's [PlayerGui](PlayerGui.md) when that player's character is
respawned.

If one of the children is a PlayerGui and it has its PlayerGui property
set to false, it will not be cloned.


**Type:** boolean

**Tags:** ["Deprecated"]

**Deprecation Message:** This property is deprecated. Use `Class.LayerCollector.ResetOnSpawn` to
control the resetting behavior for individual `Class.LayerCollector`
objects.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### StarterGui.RtlTextSupport

Controls whether right-to-left (RTL) text layout is enabled for text in
[GuiObjects](GuiObject.md) throughout the experience.


This property determines whether right-to-left (RTL) text layout is
applied to the text of [GuiObjects](GuiObject.md) in the experience,
which is needed to correctly display languages written right-to-left, such
as Arabic and Hebrew.

The default value is [RtlTextSupport.Default](../enums/RtlTextSupport.md). Both
[RtlTextSupport.Default](../enums/RtlTextSupport.md) and [RtlTextSupport.Enabled](../enums/RtlTextSupport.md) turn RTL
text layout support on, while [RtlTextSupport.Disabled](../enums/RtlTextSupport.md) turns it off.


**Type:** RtlTextSupport

**Tags:** ["NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### StarterGui.ScreenOrientation

Sets the default screen orientation mode for users with mobile devices.


This property sets the preferred screen orientation mode for users with
mobile devices. For the different modes available, see
[ScreenOrientation](../enums/ScreenOrientation.md).

By default, this property is set to
[Sensor](../enums/ScreenOrientation.md), meaning the experience is
displayed depending on the best match to the device's current orientation,
either landscape (left/right) or portrait.

When a [Player](Player.md) joins the experience on a mobile device, this
property determines the device's starting orientation and sets that
player's [PlayerGui.ScreenOrientation](PlayerGui.md) accordingly. You can also get
the player's current screen orientation through
[PlayerGui.CurrentScreenOrientation](PlayerGui.md), useful when using one of the
"sensor" [ScreenOrientation](../enums/ScreenOrientation.md) settings.

Note that changing this property will not change the screen orientation
for [Players](Player.md) already in the experience. To change the
orientation for an existing player, use their
[PlayerGui.ScreenOrientation](PlayerGui.md) property.


**Type:** ScreenOrientation

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### StarterGui.ShowDevelopmentGui

Determines whether the contents of [StarterGui](StarterGui.md) is visible in
Studio.


This property determines whether the contents of [StarterGui](StarterGui.md) is
visible in Studio.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### StarterGui.VirtualCursorMode

Controls whether the gamepad virtual cursor is enabled for navigating
[GuiObjects](GuiObject.md) with a controller.


This property determines whether the gamepad virtual cursor, which lets
players move a pointer across on-screen [GuiObjects](GuiObject.md) using
a controller, is enabled.

The default value is [VirtualCursorMode.Default](../enums/VirtualCursorMode.md). Setting it to
[VirtualCursorMode.Enabled](../enums/VirtualCursorMode.md) turns the virtual cursor on and
[VirtualCursorMode.Disabled](../enums/VirtualCursorMode.md) turns it off. When a player is in VR,
the virtual cursor is always active regardless of this property's value.


**Type:** VirtualCursorMode

**Tags:** ["NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

## Methods

### StarterGui:GetCore

Returns a variable that has been specified by a Roblox core script.


This method returns data set or made available by Roblox's core scripts.
The first and only parameter is a string that selects the information to
be fetched. The following sections describe the strings and the data they
return by this function.

Calling this method may yield. Many of these also register an equivalent
[SetCore()](StarterGui.md) function (these are marked with an
asterisk).

##### PointsNotificationsActive \*

Returns `true` if player point notifications are enabled.

##### BadgesNotificationsActive \*

Returns `true` if badge notifications are enabled.

##### AvatarContextMenuEnabled \*

Returns `true` if the
[Avatar Context Menu](../../../players/avatar-context-menu.md) is enabled.

##### ChatActive \*

Returns whether the chat is active or not. This is indicated by the
selection state of the top bar's chat icon.

##### ChatWindowSize \*

Returns the size of the chat window as a [UDim2](../datatypes/UDim2.md).

##### ChatWindowPosition \*

Returns the size of the chat window as a [UDim2](../datatypes/UDim2.md).

##### ChatBarDisabled \*

Returns `true` if the chat bar is disabled.

##### GetBlockedUserIds

Returns a list of [UserIds](Player.md) associated with users that
have been blocked by the local player.

##### PlayerBlockedEvent

Returns a [BindableEvent](BindableEvent.md) that is fired whenever a player is blocked
by the local player.

##### PlayerUnblockedEvent

Returns a [BindableEvent](BindableEvent.md) that is fired whenever a player is
unblocked by the local player.

##### PlayerMutedEvent

Returns a [BindableEvent](BindableEvent.md) that is fired whenever a player is muted
by the local player.

##### PlayerUnmutedEvent

Returns a [BindableEvent](BindableEvent.md) that is fired whenever a player is unmuted
by the local player.

##### PlayerFriendedEvent

Returns a [BindableEvent](BindableEvent.md) that is fired whenever a player is
connected by the local player.

##### PlayerUnfriendedEvent

Returns a [BindableEvent](BindableEvent.md) that is fired whenever a player is
unconnected by the local player.

##### DevConsoleVisible \*

Returns `true` if the
[Developer Console](../../../studio/developer-console.md) is visible.

##### VRRotationIntensity

Returns a string describing the camera rotation sensitivity in VR: `Low`,
`High` and `Smooth`. This will not be available unless
[VRService.VREnabled](VRService.md) is `true`.


**Parameters**

- parameterName (`string`): The name of the core parameter to retrieve, such as
`"PointsNotificationsActive"` or `"ChatActive"`.


**Returns**

- result (`Variant`): The value associated with the specified core parameter name, whose
type depends on the parameter queried.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

### StarterGui:GetCoreGuiEnabled

Returns whether the given [CoreGuiType](../enums/CoreGuiType.md)is enabled, or if it has been
disabled using [StarterGui:SetCoreGuiEnabled()](StarterGui.md).


This function returns whether the given [CoreGuiType](../enums/CoreGuiType.md)is enabled, or
if it has been disabled using [StarterGui:SetCoreGuiEnabled()](StarterGui.md). This
function should be called on the client.

Note that setting `"TopbarEnabled"` to `false` using
[SetCore()](StarterGui.md) hides all
[CoreGuiTypes](../enums/CoreGuiType.md) but does not affect the result of this
function.


**Code Samples:** ["StarterGui-GetCoreGuiEnabled1"]

**Parameters**

- coreGuiType (`CoreGuiType`): The given [CoreGuiType](../enums/CoreGuiType.md).


**Returns**

- result (`boolean`): Whether the given [CoreGuiType](../enums/CoreGuiType.md) is enabled.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

### StarterGui:SetCore

Allows you to perform certain interactions with Roblox's core scripts.


This method (not to be confused with
[SetCoreGuiEnabled()](https://create.roblox.com/docs/reference/engine/classes/StarterGui.md%29) exposes a
variety of functionality defined by Roblox's core scripts, such as sending
notifications, toggling notifications for badges/points, defining a
callback for the reset button, or toggling the topbar.

The first parameter is a string that selects the functionality with which
the call will interact. It may be necessary to call this method multiple
times using `LuaGlobals.pcall()` in case the respective core script
has not yet loaded (or if it has been disabled entirely).

The following table describes the strings that may be accepted as the
first parameter. The parameters that should follow are dependent on the
functionality that will be used and are described in sub-tables.

##### ChatActive

Controls whether the chat is active.

<table size="small">
	<thead>
		<tr>
			<th>Name</th>
			<th>Type</th>
			<th>Default</th>
			<th>Description</th>	
    </tr>
	</thead>
  <tbody>
	<tr>
    <td><code>active</code></td>
    <td>boolean</td>
    <td>(required)</td>
    <td>Determines whether the chat should be made active.</td>
  </tr>
  </tbody>
</table>

##### PointsNotificationsActive

Controls whether notifications for earned player points will appear.

<table size="small">
	<thead>
		<tr>
			<th>Name</th>
			<th>Type</th>
			<th>Default</th>
			<th>Description</th>
    </tr>
	</thead>
  <tbody>
	<tr>
    <td><code>active</code></td>
    <td>boolean</td>
    <td>(required)</td>
    <td>Determines whether notifications for earned player points will appear.</td>
  </tr>
  </tbody>
</table>

##### BadgesNotificationsActive

Controls whether notifications for earned badges will appear.

<table size="small">
	<thead>
		<tr>
			<th>Name</th>
			<th>Type</th>
			<th>Default</th>
			<th>Description</th>
      </tr>
	</thead>
  <tbody>
	<tr>
    <td><code>active</code></td>
    <td>boolean</td>
    <td>(required)</td>
    <td>Determines whether notifications for earned badges
will appear.</td>
  </tr>
  </tbody>
</table>

##### ResetButtonCallback

Determines the behavior, if any, of the reset button given a boolean or a
[BindableEvent](BindableEvent.md) to be fired when a player requests to reset.

<table size="small">
	<thead>
		<tr>
			<th>Name</th>
			<th>Type</th>
			<th>Default</th>
			<th>Description</th>
    </tr>
		</thead>
    <tbody>
	<tr>
    <td><code>enabled</code></td>
    <td>boolean</td>
    <td>(required)</td>
    <td>Determines whether the reset button retains its default behavior.</td>
  </tr>
	<tr>
    <td colspan="4"><b>OR</b></td>
  </tr>
	<tr>
    <td><code>callback</code></td>
    <td><code>Class.BindableEvent</code></td>
    <td>(required)</td>
    <td>A <code>Class.BindableEvent</code> to be fired when the player confirms they want to reset.</td>
  </tr>
  </tbody>
</table>

##### ChatMakeSystemMessage

Display a formatted message in the chat. Using this method requires the
experience's [TextChatService.ChatVersion](TextChatService.md) to be set to
[LegacyChatService](../enums/ChatVersion.md), although legacy chat is
**deprecated** and usage is discouraged. For experiences using the current
[TextChatService](TextChatService.md), refer to
[TextChannel:DisplaySystemMessage()](TextChannel.md).

<table size="small">
	<thead>
		<tr>
			<th>Name</th>
			<th>Type</th>
			<th>Default</th>
			<th>Description</th>
      </tr>
	</thead>
  <tbody>
	<tr>
    <td><code>configTable</code></td>
    <td>dictionary</td>
    <td>(required)</td>
    <td>A dictionary of information describing the message (see below).</td>
  </tr>
  </tbody>
</table>

<table size="small">
	<thead>
		<tr>
			<th>Name</th>
			<th>Type</th>
			<th>Default</th>
			<th>Description</th>
    </tr>
</thead>
<tbody>
	<tr>
    <td><code>Text</code></td>
    <td>string</td>
    <td>(required)</td>
    <td>The message to display.</td>
  </tr>
	<tr>
    <td><code>Color</code></td>
    <td><code>Datatype.Color3</code></td>
    <td><code>Datatype.Color3.fromRGB(255, 255, 243)</code></td>
    <td>Text color of the message.</td>
  </tr>
	<tr>
    <td><code>Font</code></td>
    <td><code>Enum.Font</code></td>
    <td><code>SourceSansBold</code></td>
    <td>Font of the message.</td>
  </tr>
	<tr>
    <td><code>TextSize</code></td>
    <td>integer</td>
    <td><code>18</code></td>
    <td>Text size of the message.</td>
  </tr>
  </tbody>
</table>

##### SendNotification

Causes a non-intrusive notification to appear at the bottom right of the
screen. The notification may have up to two buttons.

<table size="small">
	<thead>
		<tr>
			<th>Name</th>
			<th>Type</th>
			<th>Default</th>
			<th>Description</th>
    </tr>
</thead>
  <tbody>
	<tr>
    <td><code>configTable</code></td>
    <td>dictionary</td>
    <td>(required)</td>
    <td>A dictionary of information describing the notification (see below).</td>
  </tr>
  </tbody>
</table>

<table size="small">
	<thead>
		<tr>
			<th>Name</th>
			<th>Type</th>
			<th>Default</th>
			<th>Description</th>
    </tr>
</thead>
<tbody>
	<tr>
    <td><code>Title</code></td>
    <td>string</td>
    <td>(required)</td>
    <td>The title of the notification.</td>
  </tr>
	<tr>
    <td><code>Text</code></td>
    <td>string</td>
    <td>(required)</td>
    <td>The main text of the notification.</td>
  </tr>
	<tr>
    <td><code>Icon</code></td>
    <td>string</td>
    <td></td>
    <td>The image to display with the notification.</td>
  </tr>
	<tr>
    <td><code>Duration</code></td>
    <td>number</td>
    <td><code>5</code></td>
    <td>Duration (in seconds) the notification should stay visible.</td>
  </tr>
	<tr>
    <td><code>Callback</code></td>
    <td><code>Class.BindableFunction</code></td>
    <td></td>
    <td>A <code>Class.BindableFunction</code> that should be invoked with the text of the button pressed by the player.</td>
  </tr>
	<tr>
    <td><code>Button1</code></td>
    <td>string</td>
    <td></td>
    <td>The text to display on the first button.</td>
  </tr>
	<tr>
    <td><code>Button2</code></td>
    <td>string</td>
    <td></td>
    <td>The text to display on the second button.</td>
  </tr>
  </tbody>
</table>

##### TopbarEnabled

Determines whether the topbar is displayed. Disabling the topbar will also
disable all [CoreGuis](CoreGui.md) such as the chat, inventory, and
player list (for example, those set with
[SetCoreGuiEnabled](https://create.roblox.com/docs/reference/engine/classes/StarterGui.md%29).

When disabled, the region the topbar once occupied will still capture
mouse events; however, buttons placed there will not respond to clicks.
The origin of GUI space will still be offset 36 pixels from the top of the
screen.

<table size="small">
	<thead>
		<tr>
			<th>Name</th>
			<th>Type</th>
			<th>Default</th>
			<th>Description</th>
    </tr>
</thead>
<tbody>
	<tr>
    <td><code>enabled</code></td>
    <td>boolean</td>
    <td>(required)</td>
    <td>Determines whether the topbar should be visible.</td>
  </tr>
</tbody>
</table>

##### DevConsoleVisible

Determines whether the
[Developer Console](../../../studio/developer-console.md) is visible.

<table size="small">
	<thead>
		<tr>
			<th>Name</th>
			<th>Type</th>
			<th>Default</th>
			<th>Description</th>
    </tr>
</thead>
<tbody>
	<tr>
    <td><code>visibility</code></td>
    <td>boolean</td>
    <td>(required)</td>
    <td>Determines whether the console is visible.</td>
  </tr>
</tbody>
</table>

##### PromptSendFriendRequest

Prompts the current player to send a friend request to the given
[Player](Player.md).

<table size="small">
	<thead>
		<tr>
			<th>Name</th>
			<th>Type</th>
			<th>Default</th>
			<th>Description</th>
    </tr>
</thead>
<tbody>
	<tr>
    <td><code>player</code></td>
    <td><code>Class.Player</code></td>
    <td>(required)</td>
    <td>The player to which the friend request should be sent.</td>
  </tr>
</tbody>
</table>

##### PromptUnfriend

Prompts the current player to remove a given [Player](Player.md) from their
friends list.

<table size="small">
	<thead>
		<tr>
			<th>Name</th>
			<th>Type</th>
			<th>Default</th>
			<th>Description</th>
    </tr>
</thead>
<tbody>
	<tr>
    <td><code>player</code></td>
    <td><code>Class.Player</code></td>
    <td>(required)</td>
    <td>The player who should be unconnected.</td>
  </tr>
</tbody>
</table>

##### PromptBlockPlayer

Prompts the current player to block the given [Player](Player.md).

<table size="small">
	<thead>
		<tr>
			<th>Name</th>
			<th>Type</th>
			<th>Default</th>
			<th>Description</th>
    </tr>
</thead>
<tbody>
	<tr>
    <td><code>player</code></td>
    <td><code>Class.Player</code></td>
    <td>(required)</td>
    <td>The player who should be blocked.</td>
  </tr>
  </tbody>
</table>

##### PromptUnblockPlayer

Prompts the current player to unblock the given [Player](Player.md).

<table size="small">
	<thead>
		<tr>
			<th>Name</th>
			<th>Type</th>
			<th>Default</th>
			<th>Description</th>
    </tr>
 </thead>
 <tbody>
	<tr>
    <td><code>player</code></td>
    <td><code>Class.Player</code></td>
    <td>(required)</td>
    <td>The player who should be unblocked.</td>
  </tr>
  </tbody>
</table>

##### AvatarContextMenuEnabled

Determines whether the
[Avatar Context Menu](../../../players/avatar-context-menu.md) is enabled.

<table size="small">
	<thead>
		<tr>
			<th>Name</th>
			<th>Type</th>
			<th>Default</th>
			<th>Description</th>
    </tr>
</thead>
<tbody>
	<tr>
    <td><code>enabled</code></td>
    <td>boolean</td>
    <td>(required)</td>
    <td>Determines whether the context menu is enabled.</td>
  </tr>
</tbody>
</table>

##### AvatarContextMenuTarget

Forcibly opens the
[Avatar Context Menu](../../../players/avatar-context-menu.md).

<table size="small">
	<thead>
		<tr>
			<th>Name</th>
			<th>Type</th>
			<th>Default</th>
			<th>Description</th>
    </tr>
</thead>
<tbody>
	<tr>
    <td><code>player</code></td>
    <td><code>Class.Player</code></td>
    <td>(required)</td>
    <td>The player on whom the context menu will be opened.</td>
  </tr>
</tbody>
</table>

##### AddAvatarContextMenuOption

Adds an option to the
[Avatar Context Menu](../../../players/avatar-context-menu.md).

<table size="small">
	<thead>
		<tr>
			<th>Name</th>
			<th>Type</th>
			<th>Default</th>
			<th>Description</th>
    </tr>
</thead>
<tbody>
	<tr>
    <td><code>option</code></td>
    <td><code>Enum.AvatarContextMenuOption</code></td>
    <td>(required)</td>
    <td>Option to add.</td>
  </tr>
	<tr>
    <td colspan="4"><b>OR</b></td>
  </tr>
	<tr>
    <td><code>option</code></td>
    <td>table</td>
    <td>(required)</td>
    <td>A two-element table, where the first is the name of the custom action, and the second is a <code>Class.BindableEvent</code> which will be fired with a player was selected when the option was activated.</td>
  </tr>
</tbody>
</table>

##### RemoveAvatarContextMenuOption

Removes an option to the
[Avatar Context Menu](../../../players/avatar-context-menu.md). The
`option` argument must be the same as what was used with
`"AddAvatarContextMenuOption"` (see above).

<table size="small">
	<thead>
		<tr>
			<th>Name</th>
			<th>Type</th>
			<th>Default</th>
			<th>Description</th>
    </tr>
</thead>
<tbody>
	<tr>
    <td><code>option</code></td>
    <td>Variant</td>
    <td>(required)</td>
    <td>The same value provided to <b>AddAvatarContextMenuOption</b>.</td>
  </tr>
  </tbody>
</table>

##### AvatarContextMenuTheme

Configures the customizable
[Avatar Context Menu](../../../players/avatar-context-menu.md) which is an
opt-in feature that allows easy player-to-player social interaction via
custom actions, such as initiating trades, battles, and more. For more
info on how to customize its theme, see the
[Avatar Context Menu](../../../players/avatar-context-menu.md) article.

##### CoreGuiChatConnections

Sets up a bindable gateway connection between the [CoreGui](CoreGui.md) topbar's
chat button and the legacy chat system. The second parameter must be a
table of [BindableEvents](BindableEvent.md) and
[BindableFunctions](BindableFunction.md).


**Code Samples:** ["StarterGui-SetCore1"]

**Parameters**

- parameterName (`string`): Selects the functionality with which the call will interact.


- value (`Variant`): A table of [BindableEvents](BindableEvent.md) and
[BindableFunctions](BindableFunction.md).


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

### StarterGui:SetCoreGuiEnabled

Sets whether the [CoreGui](CoreGui.md) element associated with the given
[CoreGuiType](../enums/CoreGuiType.md) is enabled or disabled.


This function sets whether the [CoreGui](CoreGui.md) element associated with the
given [CoreGuiType](../enums/CoreGuiType.md) is enabled or disabled.

The top bar cannot be disabled using this function. To disable it, set
`"TopbarEnabled"` to `false` using [StarterGui:SetCore()](StarterGui.md).


**Parameters**

- coreGuiType (`CoreGuiType`): The given [CoreGuiType](../enums/CoreGuiType.md).


- enabled (`boolean`): Whether to enable or disable the given [CoreGuiType](../enums/CoreGuiType.md).


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#startergui) — 11 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
