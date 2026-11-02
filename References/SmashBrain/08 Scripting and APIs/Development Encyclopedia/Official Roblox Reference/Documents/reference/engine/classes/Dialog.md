---
title: Dialog — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Dialog.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Dialog.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Dialog

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Dialog.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Creates NPC billboard-style dialog bubbles.


The Dialog object allows users to create non-player characters (NPCs) that
players can talk to using a list of choices. The Dialog object can be inserted
into a part such as a Humanoid's head, and then a player will see a speech
bubble above the part that they can click on to start a conversation. The
creator of a place can choose what choices the player can say by inserting
[DialogChoice](DialogChoice.md) objects into the dialog.


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

## Properties

### Dialog.BehaviorType

Sets whether the Dialog can be used by multiple players at once.


The BehaviorType of a Dialog determines whether multiple players can
interact with a dialog at once. The default value for this property is
SinglePlayer.

#### SinglePlayer

When a Dialog is configured to SinglePlayer, only one player can interact
with it at a time. As soon as a player engages with a dialog, other
players will not be able to initiate the dialog until the first player is
finished.

While a player is engaged with a dialog, the other players will see the
dialog choices of the player who started the dialog, along with the
responses.

#### MultiplePlayers

When a Dialog is set to MultiplePlayers, any player can initiate a dialog
at any time, even if another player has already initiated the dialog.
Unlike SinglePlayer however, Dialogs set to MultiplePlayers will not show
the dialog choices and responses to anyone but the player in the
conversation.


**Code Samples:** ["Dialog-BehaviorType"]

**Type:** DialogBehaviorType

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### Dialog.ConversationDistance

The furthest distance that a player can be from the Dialog's parent to
start a conversation.


The maximum distance in studs between the player's character and the
Dialog's parent [BasePart](BasePart.md) at which the player can click on the
speech bubble to begin or continue a conversation. If the player moves
further than this distance from the parent part, they cannot initiate the
dialog. The engine uses this value to select the nearest available Dialog
when multiple are in range.

Default is 25.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### Dialog.GoodbyeChoiceActive

Toggles whether the goodbye option will be displayed.


Toggles whether the goodbye option will be displayed. If true, the dialog
will display the content of [Dialog.GoodbyeDialog](Dialog.md) as the last
option after other dialog choices. Clicking on the goodbye option will
exit the dialog.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### Dialog.GoodbyeDialog

Sets the sentence that the dialog will show to the player when the chat
ends.


The text displayed as the goodbye option at the bottom of the dialog
choices list. When [Dialog.GoodbyeChoiceActive](Dialog.md) is true, this string
appears as the final selectable choice; clicking it ends the conversation.
When [Dialog.GoodbyeChoiceActive](Dialog.md) is false, this property has no
visible effect.

Default is an empty string.


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### Dialog.InitialPrompt

Sets the first sentence that the dialog will show to the player, once a
chat is commenced.


The text that the NPC displays inside the speech bubble when a player
first begins the conversation. This is the opening line that appears
before the player selects from [DialogChoice](DialogChoice.md) options nested under
this Dialog.

Default is an empty string.


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### Dialog.InUse

If true, this dialog is being used by at least one player.


A read-only runtime indicator that is true whenever at least one player is
currently engaged in this dialog conversation. The engine sets this to
true when a player begins talking and resets it to false when all
participants leave. This property is not serialized and always starts as
false when the place loads. Scripts can read this property but cannot set
it directly.

Default is false.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["UI"]

### Dialog.Purpose

Sets the icon that the initial dialog displays.


Controls which icon appears on the dialog's speech bubble indicator.
Accepts a value from the [DialogPurpose](../enums/DialogPurpose.md) enum:

- **Quest** -- displays an exclamation mark (!)
- **Help** -- displays a question mark (?)
- **Shop** -- displays a dollar sign ($)

Default is Help.


**Type:** DialogPurpose

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### Dialog.Tone

Sets the color of the NPC's speech bubble.


Controls the color accent on the dialog's speech bubble. Accepts a value
from the [DialogTone](../enums/DialogTone.md) enum:

- **Neutral** -- blue accent bar
- **Friendly** -- green accent bar
- **Enemy** -- red accent bar

Default is Neutral.


**Type:** DialogTone

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### Dialog.TriggerDistance

Sets the maximum distance that a dialog can be triggered from.


The maximum distance in studs from the Dialog's parent [BasePart](BasePart.md) at
which the dialog's trigger indicator becomes visible to a player. When a
player's character is within this distance, the speech bubble icon appears
over the parent part, inviting interaction. The value is clamped between 0
and 400.

Default is 0, which effectively disables the distance-based trigger
indicator; the player must be within [Dialog.ConversationDistance](Dialog.md)
to see and interact with the dialog.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### Dialog.TriggerOffset

Sets the offset of the dialog relative to the dialog's parent.


A [Vector3](../datatypes/Vector3.md) offset in studs that shifts the position of the
dialog's speech bubble indicator relative to the Dialog's parent
[BasePart](BasePart.md). Use this to position the indicator above or beside the
NPC rather than at the part's center. This property participates in model
scaling.

Default is (0, 0, 0).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

## Methods

### Dialog:GetCurrentPlayers

Returns a list of players currently using the Dialog.


The GetCurrentPlayers function of a Dialog will return a list of
[Player](Player.md) currently using the Dialog. If there are no players using
the dialog then the returned list will be empty.


**Code Samples:** ["Dialog-GetCurrentPlayers1"]

**Returns**

- result (`Instances`): A list of [Player](Player.md) objects currently engaged in the Dialog.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

## Events

### Dialog.DialogChoiceSelected

Fired when a player chooses something to say, through a [Dialog](Dialog.md)
instance.


Fired when a player chooses something to say, through a [Dialog](Dialog.md)
instance.

This event is client-side only and will not fire on the server. It should
be connected to in either a [LocalScript](LocalScript.md) or a [ModuleScript](ModuleScript.md)
required by a [LocalScript](LocalScript.md).


**Parameters**

- player (`Instance`): The [Player](Player.md) who made the selection.


- dialogChoice (`Instance`): The [DialogChoice](DialogChoice.md) that was selected by the player.


**Security:** None

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20D-F.md#dialog) — 12 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
