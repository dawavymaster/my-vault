---
title: StarterGui:SetCore — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/StarterGui/methods/StarterGui:SetCore
owner: StarterGui
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/StarterGui.yaml
source_sha256: 21082254a4f72f72e1265f076fe662177ed7b4823f7c4e2fc63878e913972a11
member_sha256: b0478f77630c87de81df9ac55abfbf9bf74f45871ec579726e3e92cdfb32d60b
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StarterGui.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# StarterGui:SetCore — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StarterGui.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#startergui) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [BasePlayerGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePlayerGui.md).

### Declaration

```text
StarterGui:SetCore(parameterName: string, value: Variant) -> ()
```

Allows you to perform certain interactions with Roblox's core scripts.

This method (not to be confused with
[SetCoreGuiEnabled()](SetCoreGuiEnabled%20-%20method.md)) exposes a
variety of functionality defined by Roblox's core scripts, such as sending
notifications, toggling notifications for badges/points, defining a
callback for the reset button, or toggling the topbar.

The first parameter is a string that selects the functionality with which
the call will interact. It may be necessary to call this method multiple
times using [LuaGlobals.pcall()](../../globals/Luau%20globals/pcall%20-%20function.md) in case the respective core script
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
[BindableEvent](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BindableEvent.md) to be fired when a player requests to reset.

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
experience's [TextChatService.ChatVersion](../TextChatService/ChatVersion%20-%20property.md) to be set to
[LegacyChatService](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ChatVersion.md), although legacy chat is
**deprecated** and usage is discouraged. For experiences using the current
[TextChatService](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextChatService.md), refer to
[TextChannel:DisplaySystemMessage()](../TextChannel/DisplaySystemMessage%20-%20method.md).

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
disable all [CoreGuis](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CoreGui.md) such as the chat, inventory, and
player list (for example, those set with
[SetCoreGuiEnabled](SetCoreGuiEnabled%20-%20method.md)).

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
[Developer Console](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/studio/developer-console.md) is visible.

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
[Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md).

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

Prompts the current player to remove a given [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) from their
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

Prompts the current player to block the given [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md).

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

Prompts the current player to unblock the given [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md).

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
[Avatar Context Menu](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/players/avatar-context-menu.md) is enabled.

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
[Avatar Context Menu](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/players/avatar-context-menu.md).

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
[Avatar Context Menu](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/players/avatar-context-menu.md).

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
[Avatar Context Menu](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/players/avatar-context-menu.md). The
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
[Avatar Context Menu](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/players/avatar-context-menu.md) which is an
opt-in feature that allows easy player-to-player social interaction via
custom actions, such as initiating trades, battles, and more. For more
info on how to customize its theme, see the
[Avatar Context Menu](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/players/avatar-context-menu.md) article.

##### CoreGuiChatConnections

Sets up a bindable gateway connection between the [CoreGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CoreGui.md) topbar's
chat button and the legacy chat system. The second parameter must be a
table of [BindableEvents](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BindableEvent.md) and
[BindableFunctions](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BindableFunction.md).

### Parameters

**parameterName** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Selects the functionality with which the call will interact.

**value** — `Variant`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A table of [BindableEvents](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BindableEvent.md) and
[BindableFunctions](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BindableFunction.md).

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "UI"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "StarterGui-SetCore1"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StarterGui.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/StarterGui#SetCore) · [Exact member record](../../../Records/Members/6a9e7d9b582259a050d6.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
