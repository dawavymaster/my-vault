---
title: AudioDeviceInput — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/AudioDeviceInput.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioDeviceInput.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AudioDeviceInput

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioDeviceInput.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Produces audio streams from physical devices, such as microphones.


[AudioDeviceInput](AudioDeviceInput.md) produces audio streams from physical devices, such as
microphones. It provides a single **Output** pin which can be connected to
other pins via [Wires](Wire.md). [AudioDeviceInput](AudioDeviceInput.md) has properties for
selecting which [Player](Player.md) is producing the stream, and controlling
whether or not they are muted.


**Inherits:** [Instance](Instance.md)

**Memory Category:** Internal

## Properties

### AudioDeviceInput.AccessType

Determines whether the list of user IDs provided to
[SetUserIdAccessList](AudioDeviceInput.md) is
treated as an allow-list or deny-list.


Determines whether the list of user IDs provided to
[SetUserIdAccessList](AudioDeviceInput.md) is
treated as an allow-list or deny-list.

If [AccessType](AudioDeviceInput.md) is
[AccessModifierType.Allow](../enums/AccessModifierType.md), then **only** the supplied user IDs are
**permitted** to hear this [AudioDeviceInput](AudioDeviceInput.md). If
[AccessType](AudioDeviceInput.md) is
[AccessModifierType.Deny](../enums/AccessModifierType.md), then **only** the supplied user IDs are
**blocked** from hearing this [AudioDeviceInput](AudioDeviceInput.md).

Since player voices are networked, this property should only be assigned
from the server in order to replicate properly.


**Type:** AccessModifierType

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Permissions

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio", "Input"]

### AudioDeviceInput.Active

Controls whether the physical device is actively recording.


Controls whether the physical device is actively recording. This property
is only set by Roblox core scripts, but it may be read by user scripts.
Generally, an [AudioDeviceInput](AudioDeviceInput.md) may only be producing sound if
[Active](AudioDeviceInput.md) is true **and**
[Muted](AudioDeviceInput.md) is false.


**Type:** boolean

**Security:** {"read": "None", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Recording

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio", "Input"]

### AudioDeviceInput.IsReady

Denotes whether this [AudioDeviceInput](AudioDeviceInput.md) is ready to produce sound.


Denotes whether this [AudioDeviceInput](AudioDeviceInput.md) is ready to produce sound,
meaning all network connections have been established.


**Type:** boolean

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Recording

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Audio", "Input"]

### AudioDeviceInput.Muted

Controls whether this [AudioDeviceInput](AudioDeviceInput.md) is muted.


Controls whether this [AudioDeviceInput](AudioDeviceInput.md) is muted. Unlike
[Active](AudioDeviceInput.md), this property is publicly
scriptable.

Generally, an [AudioDeviceInput](AudioDeviceInput.md) may only be heard if
[Active](AudioDeviceInput.md) is true **and**
[Muted](AudioDeviceInput.md) is false.


**Code Samples:** ["audio-wiring---push-to-talk"]

**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Recording

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio", "Input"]

### AudioDeviceInput.Player

Determines whose device is producing sound.


Determines whose device is producing sound. In order to replicate
properly, this should only be assigned from the server. Assigning this
property locally generally does not work, unless
[Player](AudioDeviceInput.md) is [Players.LocalPlayer](Players.md).


**Type:** Player

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Recording

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio", "Input", "Players"]

### AudioDeviceInput.Volume

Volume level which is multiplied onto the output audio stream.


Volume level which is multiplied onto the output audio stream. Ranges from
0 to 3.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio", "Input"]

## Methods

### AudioDeviceInput:GetConnectedWires

Returns an array of [Wires](Wire.md) that are connected to the specified
pin.


Returns an array of [Wires](Wire.md) that are connected to the specified
pin. [AudioDeviceInput](AudioDeviceInput.md) has one "Output" pin.


**Parameters**

- pin (`string`): An input or output pin on this instance


**Returns**

- result (`List<Wire>`): An array of [Wires](Wire.md)


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio", "Input"]

### AudioDeviceInput:GetInputPins

Gets the list of pins that [Wire](Wire.md) can use in [Wire.TargetName](Wire.md)
to connect to this instance via its [Wire.TargetInstance](Wire.md) property.


Gets the list of pins that [Wire](Wire.md) can use in [Wire.TargetName](Wire.md)
to connect to this instance via its [Wire.TargetInstance](Wire.md) property.

For [AudioDeviceInput](AudioDeviceInput.md), there are none.


**Returns**

- result (`Array`): An array of strings representing valid pin names.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio", "Input"]

### AudioDeviceInput:GetOutputPins

Gets the list of pins that [Wire](Wire.md) can use in [Wire.SourceName](Wire.md)
to connect to this instance via its [Wire.SourceInstance](Wire.md) property.


Gets the list of pins that [Wire](Wire.md) can use in [Wire.SourceName](Wire.md)
to connect to this instance via its [Wire.SourceInstance](Wire.md) property.

For [AudioDeviceInput](AudioDeviceInput.md), this is `Output` only.


**Returns**

- result (`Array`): An array of strings representing valid pin names.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio", "Input"]

### AudioDeviceInput:GetUserIdAccessList

Returns a list of user IDs that are either permitted to hear or blocked
from hearing this [AudioDeviceInput](AudioDeviceInput.md).


Returns a list of user IDs that are either permitted to hear or blocked
from hearing this [AudioDeviceInput](AudioDeviceInput.md), depending on the
[AccessType](AudioDeviceInput.md).


**Returns**

- result (`Array`): An array of user IDs that are either in the allow-list or the
deny-list.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio", "Input"]

### AudioDeviceInput:SetUserIdAccessList

Sets a list of user IDs that are either permitted to hear or blocked from
hearing this [AudioDeviceInput](AudioDeviceInput.md).


Sets a list of user IDs that are either permitted to hear or blocked from
hearing this [AudioDeviceInput](AudioDeviceInput.md), depending on the
[AccessType](AudioDeviceInput.md).

Note that this method replicates from server to client; in general, it
should only be called from the server in order to replicate properly.


**Parameters**

- userIds (`Array`): An array of user IDs to apply to this [AudioDeviceInput](AudioDeviceInput.md).


**Returns**

- result (`()`): void


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio", "Input"]

## Events

### AudioDeviceInput.WiringChanged

Fires when another instance is connected to or disconnected from the
[AudioDeviceInput](AudioDeviceInput.md) via a [Wire](Wire.md).


Event that fires after a [Wire](Wire.md) becomes connected or disconnected,
and that [Wire](Wire.md) is now or was previously connected to a pin on the
[AudioDeviceInput](AudioDeviceInput.md) and to some other wirable instance.


**Parameters**

- connected (`boolean`): Whether the instance got connected or disconnected.


- pin (`string`): The pin on the [AudioDeviceInput](AudioDeviceInput.md) that the [Wire](Wire.md) targets.


- wire (`Wire`): The [Wire](Wire.md) between the [AudioDeviceInput](AudioDeviceInput.md) and the other
instance.


- instance (`Instance`): The other instance that is or was connected through the [Wire](Wire.md).


**Security:** None

**Capabilities:** ["Audio", "Input"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#audiodeviceinput) — 12 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
