---
title: AudioListener — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/AudioListener.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioListener.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AudioListener

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioListener.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Records an audio stream from its surrounding
[AudioEmitters](AudioEmitter.md) in the 3D world.


[AudioListener](AudioListener.md) records an audio stream from its surrounding
[AudioEmitters](AudioEmitter.md) in the 3D world. It provides a single
**Output** pin which can be connected to other pins via [Wires](Wire.md). If
the parent is an [Attachment](Attachment.md), [Camera](Camera.md), or [PVInstance](PVInstance.md),
the parent's world [CFrame](../datatypes/CFrame.md) will be used for listening. If the parent
is not one of these classes, the [AudioListener](AudioListener.md) effectively hears
nothing.


**Inherits:** [Instance](Instance.md)

**Memory Category:** Internal

**Code Samples:** ["audio-wiring---camera-listener"]

## Properties

### AudioListener.AcousticSimulationEnabled

Determines whether acoustic simulation should be used for this
[AudioListener](AudioListener.md).


Determines whether sound being heard by this [AudioListener](AudioListener.md) shoud
automatically implement features of acoustic simulation, such as occlusion
(being muffled through walls), diffraction (bending around corners), and
reverberation (echoing off of walls), when being sourced from an
[AudioEmitter](AudioEmitter.md). Note that the [AudioEmitter](AudioEmitter.md) also
needs its
[AcousticSimulationEnabled](AudioEmitter.md)
property set to `true` for the effects to occur.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Simulation

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioListener.AngleAttenuation

Represents how the perceived volume of the emitted sound changes based on
the angle between a [AudioEmitter](AudioEmitter.md) and the
[LookVector](../datatypes/CFrame.md) associated with the
[AudioListener](AudioListener.md).


Represents a volume-over-angle curve that affects how loudly a
[AudioListener](AudioListener.md) will hear the [AudioEmitter](AudioEmitter.md), based on the
angle between them and the [LookVector](../datatypes/CFrame.md)
associated with the [AudioListener](AudioListener.md).

This property is internal and can't be accessed by scripts; it exists to
support replication. See
[SetAngleAttenuation()](AudioListener.md) for
usage details.


**Type:** BinaryString

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Listening

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioListener.AudioInteractionGroup

Controls which [AudioEmitters](AudioEmitter.md) are audible to this
[AudioListener](AudioListener.md).


Controls which [AudioEmitters](AudioEmitter.md) are audible to this
[AudioListener](AudioListener.md). Emitters that share an interaction group can be
heard by this Listener.


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Interactions

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioListener.DistanceAttenuation

Represents how the perceived volume of emitted sounds change as the
distance between [AudioEmitters](AudioEmitter.md) and the
[AudioListener](AudioListener.md) increases.


Represents a volume-over-distance curve that affects how loudly the
[AudioListener](AudioListener.md) hears any [AudioEmitters](AudioEmitter.md), based
on the distance between them.

This property is internal and can't be accessed by scripts; it exists to
support replication. See
[SetDistanceAttenuation()](AudioListener.md)
for usage details.


**Type:** BinaryString

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Listening

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioListener.PositionInstance

The [Instance](Instance.md) whose position and orientation is used as the
listener's position if [PositionType](AudioListener.md) is
set to [ListenerPositionType.Instance](../enums/ListenerPositionType.md).


This property is only functional when
[PositionType](AudioListener.md) is set to
[ListenerPositionType.Instance](../enums/ListenerPositionType.md). In that scenario, this property
determines which [Instance](Instance.md) will be used to determine the position
of the [AudioListener](AudioListener.md) when hearing spatial audio from
[AudioEmitters](AudioEmitter.md).

If set to an instance without a position or `nil`, the
[AudioListener](AudioListener.md) will not hear anything.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Listening

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioListener.PositionType

Determines how the [AudioListener](AudioListener.md) determines its 3D location.


The method by which the [AudioListener](AudioListener.md) determines its 3D location
(the point from which any nearby [AudioEmitters](AudioEmitter.md) can be
heard). Defaults to [ListenerPositionType.Parent](../enums/ListenerPositionType.md).


**Type:** ListenerPositionType

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Listening

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioListener.SimulationFidelity

Controls how detailed the audio simulation should be for this
[AudioListener](AudioListener.md).


Controls how detailed the audio simulation should be for this
[AudioListener](AudioListener.md), similar to [MeshPart.CollisionFidelity](MeshPart.md) or
[MeshPart.RenderFidelity](MeshPart.md).

[AudioListeners](AudioListener.md) and
[AudioEmitters](AudioEmitter.md) which disagree on the necessary level
of detail will use the less-detailed option.


**Type:** AudioSimulationFidelity

**Tags:** ["Deprecated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Simulation

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

## Methods

### AudioListener:GetAngleAttenuation

Gets the angle attenuation curve that the [AudioListener](AudioListener.md) is using,
or an empty table if it's using the default curve.


Returns a table mapping angle to volume. Keys are numbers between `0` and
`180` (inclusive), while values are numbers between `0` and `1`
(inclusive) describing how volume attenuates depending on direction. This
method returns an empty table if the default angle attenuation curve is
being used.


**Returns**

- result (`Dictionary`): Table mapping angle to volume, as described above.


**Tags:** ["CustomLuaState"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioListener:GetAudibilityFor

Calculates how audible an [AudioEmitter](AudioEmitter.md) is for this listener


Calculates how audible an [AudioEmitter](AudioEmitter.md) is for this listener. The
resulting volume, ranging from `0` to `1`, accounts for distance and angle
attenuation on both the emitter and listener. Use this to drive game logic
that depends on perceived loudness, such as proximity UI indicators or
mechanics that scale with how clearly a sound source is heard.


**Parameters**

- emitter (`AudioEmitter`): The [AudioEmitter](AudioEmitter.md) whose audibility should be calculated
relative to this listener.


**Returns**

- result (`float`): A number between 0 and 1 representing the combined volume after
distance and angle attenuation from both the emitter and listener.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioListener:GetConnectedWires

Returns an array of [Wires](Wire.md) that are connected to the specified
pin.


Returns an array of [Wires](Wire.md) that are connected to the specified
pin. [AudioListener](AudioListener.md) has one "Output" pin.


**Parameters**

- pin (`string`): An input or output pin on this instance


**Returns**

- result (`List<Wire>`): An array of [Wires](Wire.md)


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioListener:GetDistanceAttenuation

Gets the distance attenuation curve that the [AudioListener](AudioListener.md) is
using, or an empty table if it's using the default curve.


Returns a table mapping distance to volume. Keys are numbers greater than
or equal to 0, while values are numbers between 0 and 1 (inclusive)
describing how volume attenuates over distance. This method returns an
empty table if the default distance attenuation curve is being used.


**Returns**

- result (`Dictionary`): A table mapping distance keys to volume values, or an empty table if
the default curve is being used.


**Tags:** ["CustomLuaState"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioListener:GetInputPins

Gets the list of pins that [Wire](Wire.md) can use in [Wire.TargetName](Wire.md)
to connect to this instance via its [Wire.TargetInstance](Wire.md) property.


Gets the list of pins that [Wire](Wire.md) can use in [Wire.TargetName](Wire.md)
to connect to this instance via its [Wire.TargetInstance](Wire.md) property.

For [AudioListener](AudioListener.md), there are none.


**Returns**

- result (`Array`): An array of strings representing valid pin names.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioListener:GetInteractingEmitters

Lists all [AudioEmitters](AudioEmitter.md) that this listener is capable
of hearing.


Returns an array of [AudioEmitters](AudioEmitter.md) that share an
[AudioInteractionGroup](AudioListener.md) with the
listener.


**Returns**

- result (`List<AudioEmitter>`): An array of [AudioEmitters](AudioEmitter.md) that share an
[AudioInteractionGroup](AudioListener.md) with
this listener.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioListener:GetOutputPins

Gets the list of pins that [Wire](Wire.md) can use in [Wire.SourceName](Wire.md)
to connect to this instance via its [Wire.SourceInstance](Wire.md) property.


Gets the list of pins that [Wire](Wire.md) can use in [Wire.SourceName](Wire.md)
to connect to this instance via its [Wire.SourceInstance](Wire.md) property.

For [AudioListener](AudioListener.md), this is `Output` only.


**Returns**

- result (`Array`): An array of strings representing valid pin names.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioListener:SetAngleAttenuation

Sets the angle attenuation curve that the [AudioListener](AudioListener.md) should
use, or uses a constant curve of volume `1` if none is provided.


Sets a volume-over-angle curve that affects how loudly a
[AudioListener](AudioListener.md) will hear the [AudioEmitter](AudioEmitter.md), based on the
angle between them and the [LookVector](../datatypes/CFrame.md)
associated with the [AudioListener](AudioListener.md).

The curve is represented by a table mapping angle keys to volume values.
Keys are expected to be unique numbers between `0` and `180` (inclusive),
while values are expected to be numbers between `0` and `1` (inclusive).
Tables containing up to 400 key-value pairs are supported.

The volume of a [AudioEmitter](AudioEmitter.md) from the perspective of the
[AudioListener](AudioListener.md) at an angle `a` is determined by linearly
interpolating between the volume levels for the points on the curve whose
angle values are directly above and below `a`. If there is either no point
below `a` or no point above `a`, the volume level of the other point is
chosen. Essentially, the curve is a sequence of points connected by
straight lines, and beyond its left and right endpoints the curve extends
outward at their respective volume levels.

This volume will be multiplied with the volumes from all other attenuation
curves (including the ones on the sending [AudioEmitter](https://create.roblox.com/docs/reference/engine/classes/AudioEmitter.md%29) to obtain
the final audibility.

If the table is empty or `nil`, the [AudioListener](AudioListener.md) defaults to
using an angle attenuation curve with the constant volume value of `1`.


**Code Samples:** ["audio-wiring---directional-listener"]

**Parameters**

- curve (`Dictionary`): A table mapping angle keys (0 to 180) to volume values (0 to 1), or an
empty/nil table to use the default constant volume of 1.


**Returns**

- result (`()`): 

**Tags:** ["CustomLuaState"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioListener:SetDistanceAttenuation

Sets the distance attenuation curve that the [AudioListener](AudioListener.md) should
use, or uses an inverse rolloff curve if none is provided.


Sets a volume-over-distance curve that affects how loudly the
[AudioListener](AudioListener.md) will hear any [AudioEmitters](AudioEmitter.md),
based on the distance between them. This is useful when you want a
particular listener to have an extended or shortened hearing range — for
example, a character with enhanced hearing — without modifying the
emitting [AudioEmitter](AudioEmitter.md) or separating emitters and listeners into
different interaction groups.

The curve is represented by a table mapping distance keys to volume
values. Keys are expected to be unique numbers greater than or equal to 0,
while values are expected to be numbers between 0 and 1 (inclusive).
Tables containing up to 400 key-value pairs are supported.

The volume of a [AudioEmitter](AudioEmitter.md) from the perspective of the
[AudioListener](AudioListener.md) at a distance `d` is determined by linearly
interpolating between the volume levels for the points on the curve whose
distance values are directly above and below `d`. If there is either no
point below `d` or no point above `d`, the volume level of the other point
is chosen. Essentially, the curve is a sequence of points connected by
straight lines, and beyond its left and right endpoints the curve extends
outward infinitely at their respective volume levels.

This volume will be multiplied with the volumes from all other attenuation
curves (including the ones on the sending [AudioEmitter](https://create.roblox.com/docs/reference/engine/classes/AudioEmitter.md%29) to obtain
the final audibility.

If the table is empty or `nil`, the [AudioListener](AudioListener.md) defaults to
applying a constant volume of 1 everywhere.


**Parameters**

- curve (`Dictionary`): A table mapping distance keys (greater than or equal to 0) to volume
values (0 to 1), or an empty/nil table to use the default constant
volume of 1 everywhere.


**Returns**

- result (`()`): 

**Tags:** ["CustomLuaState"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

## Events

### AudioListener.WiringChanged

Fires when another instance is connected to or disconnected from the
[AudioListener](AudioListener.md) via a [Wire](Wire.md).


Event that fires after a [Wire](Wire.md) becomes connected or disconnected,
and that [Wire](Wire.md) is now or was previously connected to a pin on the
[AudioListener](AudioListener.md) and to some other wirable instance.


**Parameters**

- connected (`boolean`): Whether the instance got connected or disconnected.


- pin (`string`): The pin on the [AudioListener](AudioListener.md) that the [Wire](Wire.md) targets.


- wire (`Wire`): The [Wire](Wire.md) between the [AudioListener](AudioListener.md) and the other
instance.


- instance (`Instance`): The other instance that is or was connected through the [Wire](Wire.md).


**Security:** None

**Capabilities:** ["Audio"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#audiolistener) — 17 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
