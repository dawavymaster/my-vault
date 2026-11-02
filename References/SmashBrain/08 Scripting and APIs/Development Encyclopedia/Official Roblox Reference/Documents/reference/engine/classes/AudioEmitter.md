---
title: AudioEmitter — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/AudioEmitter.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioEmitter.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AudioEmitter

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioEmitter.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Emits audio streams into the world.


[AudioEmitter](AudioEmitter.md) emits audio streams into the world. It provides a single
**Input** pin that can be connected to by one or more [Wires](Wire.md). Any
streams wired to an [AudioEmitter](AudioEmitter.md) get broadcasted into the world from
the emitter's parent's position. If the parent is an [Attachment](Attachment.md),
[Camera](Camera.md), or [PVInstance](PVInstance.md), the parent's world-position will be
used. If the parent is not one of these classes, the [AudioEmitter](AudioEmitter.md) is
effectively silent.

[AudioEmitters](AudioEmitter.md) are heard by
[AudioListeners](AudioListener.md) in order to implement 3D spatialization.


**Inherits:** [Instance](Instance.md)

**Memory Category:** Internal

**Code Samples:** ["audio-wiring---multi-emission"]

## Properties

### AudioEmitter.AcousticSimulationEnabled

Determines whether acoustic simulation should be used for this
[AudioEmitter](AudioEmitter.md).


Determines whether sound from this [AudioEmitter](AudioEmitter.md) shoud
automatically implement features of acoustic simulation, such as occlusion
(being muffled through walls), diffraction (bending around corners), and
reverberation (echoing off of walls), when being heard by an
[AudioListener](AudioListener.md). Note that the [AudioListener](AudioListener.md)
also needs its
[AcousticSimulationEnabled](AudioListener.md)
property set to `true` for the effects to occur.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Simulation

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioEmitter.AngleAttenuation

Represents how the perceived volume of the emitted sound changes based on
the angle between a [AudioListener](AudioListener.md) and the
[LookVector](../datatypes/CFrame.md) associated with the
[AudioEmitter](AudioEmitter.md).


Represents a volume-over-angle curve that affects how loudly a
[AudioListener](AudioListener.md) will hear the [AudioEmitter](AudioEmitter.md), based on the
angle between them and the [LookVector](../datatypes/CFrame.md)
associated with the [AudioEmitter](AudioEmitter.md).

This property is internal and can't be accessed by scripts; it exists to
support replication. See
[SetAngleAttenuation()](AudioEmitter.md) for usage
details.


**Type:** BinaryString

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Emission

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioEmitter.AudioInteractionGroup

Controls which [AudioListeners](AudioListener.md) are capable of hearing
this [AudioEmitter](AudioEmitter.md).


If an [AudioEmitter](AudioEmitter.md) and an [AudioListener](AudioListener.md) share an
interaction group, then the listener is capable of hearing the emitter.


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Interactions

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioEmitter.DistanceAttenuation

Represents how the perceived volume of the emitted sound changes as the
distance between a [AudioListener](AudioListener.md) and the [AudioEmitter](AudioEmitter.md)
increases.


Represents a volume-over-distance curve that affects how loudly a
[AudioListener](AudioListener.md) will hear the [AudioEmitter](AudioEmitter.md), based on the
distance between them.

This property is internal and can't be accessed by scripts; it exists to
support replication. See
[SetDistanceAttenuation()](AudioEmitter.md) for
usage details.


**Type:** BinaryString

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Emission

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioEmitter.DistanceAttenuationBounds

The minimum and maximum distance range used by the selected
[DistanceAttenuationMode](AudioEmitter.md)
preset.


Specifies the [NumberRange](../datatypes/NumberRange.md) that defines the minimum and maximum
distances for the distance attenuation preset selected by
[DistanceAttenuationMode](AudioEmitter.md). The
emitter is at full volume when a [AudioListener](AudioListener.md) is within the
minimum distance and fully attenuated at or beyond the maximum distance.
The attenuation curve between these bounds is determined by the chosen
[DistanceAttenuationMode](../enums/DistanceAttenuationMode.md).

Defaults to a [NumberRange](../datatypes/NumberRange.md) of `[4, 10000]`. This property is
only used when
[DistanceAttenuationMode](AudioEmitter.md) is
set to a preset other than [DistanceAttenuationMode.Custom](../enums/DistanceAttenuationMode.md).


**Type:** NumberRange

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Emission

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioEmitter.DistanceAttenuationMode

Determines how the volume of this [AudioEmitter](AudioEmitter.md) attenuates over
distance.


Determines which formula is used to roll off the perceived volume of this
[AudioEmitter](AudioEmitter.md) as the distance from a [AudioListener](AudioListener.md)
increases, via [DistanceAttenuationMode](../enums/DistanceAttenuationMode.md).

When set to any value other than [DistanceAttenuationMode.Custom](../enums/DistanceAttenuationMode.md),
[DistanceAttenuationBounds](AudioEmitter.md)
defines the minimum and maximum distances for the rolloff, and the custom
curve set by
[SetDistanceAttenuation()](AudioEmitter.md) is
ignored. Defaults to [DistanceAttenuationMode.Custom](../enums/DistanceAttenuationMode.md).


**Type:** DistanceAttenuationMode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Emission

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioEmitter.PositionInstance

The [Instance](Instance.md) whose position and orientation is used as the
emitter's position if [PositionType](AudioEmitter.md) is
set to [EmitterPositionType.Instance](../enums/EmitterPositionType.md).


This property is only functional when
[PositionType](AudioEmitter.md) is set to
[EmitterPositionType.Instance](../enums/EmitterPositionType.md). In that scenario, this property
determines which [Instance](Instance.md) will be used to determine the position
of spatial audio emitted by the [AudioEmitter](AudioEmitter.md) to be heard by
[AudioListeners](AudioListener.md).

If set to an instance without a position or `nil`, the
[AudioEmitter](AudioEmitter.md) will not be heard.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Emission

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioEmitter.PositionType

Determines how the [AudioEmitter](AudioEmitter.md) determines its 3D location.


The method by which the [AudioEmitter](AudioEmitter.md) determines its 3D location
(the point from which audio can be heard by any nearby
[AudioListeners](https://create.roblox.com/docs/reference/engine/classes/AudioListener.md%29). Defaults to
[EmitterPositionType.Parent](../enums/EmitterPositionType.md).


**Type:** EmitterPositionType

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Emission

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioEmitter.SimulationFidelity

Controls how detailed the audio simulation should be for this
[AudioEmitter](AudioEmitter.md).


Controls how detailed the audio simulation should be for this
[AudioEmitter](AudioEmitter.md), similar to [MeshPart.CollisionFidelity](MeshPart.md) or
[MeshPart.RenderFidelity](MeshPart.md).

[AudioEmitters](AudioEmitter.md) and
[AudioListeners](AudioListener.md) which disagree on the necessary level
of detail will use the less-detailed option.


**Type:** AudioSimulationFidelity

**Tags:** ["Deprecated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Simulation

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

## Methods

### AudioEmitter:GetAngleAttenuation

Gets the angle attenuation curve that the [AudioEmitter](AudioEmitter.md) is using,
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

### AudioEmitter:GetAudibilityFor

Calculates how audible this emitter is for a particular
[AudioListener](AudioListener.md).


Calculates how audible this emitter is for a particular
[AudioListener](AudioListener.md). The resulting volume, ranging from `0` to `1`,
accounts for distance and angle attenuation on both the emitter and
listener.


**Parameters**

- listener (`AudioListener`): The [AudioListener](AudioListener.md) to calculate audibility for.


**Returns**

- result (`float`): A number between `0` and `1` representing the combined volume after
distance and angle attenuation.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioEmitter:GetConnectedWires

Returns an array of [Wires](Wire.md) that are connected to the specified
pin.


Returns an array of [Wires](Wire.md) that are connected to the specified
pin. [AudioEmitter](AudioEmitter.md) has one "Input" pin.


**Parameters**

- pin (`string`): An input or output pin on this instance


**Returns**

- result (`List<Wire>`): An array of [Wires](Wire.md)


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioEmitter:GetDistanceAttenuation

Gets the distance attenuation curve that the [AudioEmitter](AudioEmitter.md) is
using, or an empty table if it's using the default curve.


Returns a table mapping distance to volume. Keys are numbers greater than
or equal to 0, while values are numbers between 0 and 1 (inclusive)
describing how volume attenuates over distance. This method returns an
empty table if the default distance attenuation curve is being used.

Note that this method always returns the custom curve set by
[SetDistanceAttenuation()](AudioEmitter.md),
regardless of the current
[DistanceAttenuationMode](AudioEmitter.md)
setting. When a preset mode is active, the custom curve is not used for
attenuation and this return value may not reflect the active rolloff
behavior.


**Returns**

- result (`Dictionary`): A table mapping distance to volume, as described above.


**Tags:** ["CustomLuaState"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioEmitter:GetInputPins

Gets the list of pins that [Wire](Wire.md) can use in [Wire.TargetName](Wire.md)
to connect to this instance via its [Wire.TargetInstance](Wire.md) property.


Gets the list of pins that [Wire](Wire.md) can use in [Wire.TargetName](Wire.md)
to connect to this instance via its [Wire.TargetInstance](Wire.md) property.

For [AudioEmitter](AudioEmitter.md), this is `Input` only.


**Returns**

- result (`Array`): An array of strings representing valid pin names.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioEmitter:GetInteractingListeners

Lists all [AudioListeners](AudioListener.md) that are capable of hearing
this emitter.


Returns an array of [AudioListeners](AudioListener.md) that share an
[AudioInteractionGroup](AudioEmitter.md) with the
emitter.


**Returns**

- result (`List<AudioListener>`): An array of [AudioListeners](AudioListener.md).


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioEmitter:GetOutputPins

Gets the list of pins that [Wire](Wire.md) can use in [Wire.SourceName](Wire.md)
to connect to this instance via its [Wire.SourceInstance](Wire.md) property.


Gets the list of pins that [Wire](Wire.md) can use in [Wire.SourceName](Wire.md)
to connect to this instance via its [Wire.SourceInstance](Wire.md) property.

For [AudioEmitter](AudioEmitter.md), there are none.


**Returns**

- result (`Array`): An array of strings representing valid pin names.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioEmitter:SetAngleAttenuation

Sets the angle attenuation curve that the [AudioEmitter](AudioEmitter.md) should use,
or uses a constant curve of volume `1` if none is provided.


Sets a volume-over-angle curve that affects how loudly a
[AudioListener](AudioListener.md) will hear the [AudioEmitter](AudioEmitter.md), based on the
angle between them and the [LookVector](../datatypes/CFrame.md)
associated with the [AudioEmitter](AudioEmitter.md). Use this to model directional
audio sources — for example, making an avatar's voice project more
strongly in front of them, or having a monster's growl serve as a gameplay
cue that it is facing the player.

The curve is represented by a table mapping angle keys to volume values.
Keys are expected to be unique numbers between `0` and `180` (inclusive),
while values are expected to be numbers between `0` and `1` (inclusive).
Tables containing up to 400 key-value pairs are supported.

The volume of the [AudioEmitter](AudioEmitter.md) from the perspective of a
[AudioListener](AudioListener.md) at an angle `a` is determined by linearly
interpolating between the volume levels for the points on the curve whose
angle values are directly above and below `a`. If there is either no point
below `a` or no point above `a`, the volume level of the other point is
chosen. Essentially, the curve is a sequence of points connected by
straight lines, and beyond its left and right endpoints the curve extends
outward at their respective volume levels.

This volume will be multiplied with the volumes from all other attenuation
curves (including the ones on the receiving [AudioListener](https://create.roblox.com/docs/reference/engine/classes/AudioListener.md%29) to
obtain the final audibility.

If the table is empty or `nil`, the [AudioEmitter](AudioEmitter.md) defaults to using
an angle attenuation curve with the constant volume value of `1`.


**Parameters**

- curve (`Dictionary`): A table mapping angle to volume. Keys are numbers between `0` and
`180`, values are numbers between `0` and `1`.


**Returns**

- result (`()`): 

**Tags:** ["CustomLuaState"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioEmitter:SetDistanceAttenuation

Sets the distance attenuation curve that the [AudioEmitter](AudioEmitter.md) should
use, or uses an inverse rolloff curve if none is provided.


Sets a volume-over-distance curve that affects how loudly a
[AudioListener](AudioListener.md) will hear the [AudioEmitter](AudioEmitter.md), based on the
distance between them. This curve is only used for attenuation when
[DistanceAttenuationMode](AudioEmitter.md) is
set to [DistanceAttenuationMode.Custom](../enums/DistanceAttenuationMode.md).

The curve is represented by a table mapping distance keys to volume
values. Keys are expected to be unique numbers greater than or equal to 0,
while values are expected to be numbers between 0 and 1 (inclusive).
Tables containing up to 400 key-value pairs are supported.

The volume of the [AudioEmitter](AudioEmitter.md) from the perspective of a
[AudioListener](AudioListener.md) at a distance `d` is determined by linearly
interpolating between the volume levels for the points on the curve whose
distance values are directly above and below `d`. If there is either no
point below `d` or no point above `d`, the volume level of the other point
is chosen. Essentially, the curve is a sequence of points connected by
straight lines, and beyond its left and right endpoints the curve extends
outward infinitely at their respective volume levels.

This volume will be multiplied with the volumes from all other attenuation
curves (including the ones on the receiving [AudioListener](https://create.roblox.com/docs/reference/engine/classes/AudioListener.md%29) to
obtain the final audibility.

If the table is empty or `nil`, the [AudioEmitter](AudioEmitter.md) defaults to using
a distance attenuation curve determined by the inverse-square law.


**Code Samples:** ["audio-wiring---custom-distance-attenuation"]

**Parameters**

- curve (`Dictionary`): A table mapping distance to volume. Keys are numbers greater than or
equal to `0`, values are numbers between `0` and `1`.


**Returns**

- result (`()`): 

**Tags:** ["CustomLuaState"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

## Events

### AudioEmitter.WiringChanged

Fires when another instance is connected to or disconnected from the
[AudioEmitter](AudioEmitter.md) via a [Wire](Wire.md).


Event that fires after a [Wire](Wire.md) becomes connected or disconnected,
and that [Wire](Wire.md) is now or was previously connected to a pin on the
[AudioEmitter](AudioEmitter.md) and to some other wirable instance.


**Parameters**

- connected (`boolean`): Whether the instance got connected or disconnected.


- pin (`string`): The pin on the [AudioEmitter](AudioEmitter.md) that the [Wire](Wire.md) targets.


- wire (`Wire`): The [Wire](Wire.md) between the [AudioEmitter](AudioEmitter.md) and the other
instance.


- instance (`Instance`): The other instance that is or was connected through the [Wire](Wire.md).


**Security:** None

**Capabilities:** ["Audio"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#audioemitter) — 19 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
