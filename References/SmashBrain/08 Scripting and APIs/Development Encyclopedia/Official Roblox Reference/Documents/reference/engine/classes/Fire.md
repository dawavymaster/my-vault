---
title: Fire — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Fire.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Fire.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Fire

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Fire.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A preconfigured particle emitter with the visual aesthetic of fire.


[Fire](Fire.md) is one of several preconfigured particle-emitting classes,
alongside [Smoke](Smoke.md), [Sparkles](Sparkles.md), and others. Like the others, it
emits particles when parented to a [BasePart](BasePart.md) or an [Attachment](Attachment.md)
while [Enabled](Fire.md). This object is useful to create a quick
visual effect for fire, but for more detailed work it's recommended that you
use a [ParticleEmitter](ParticleEmitter.md) instead.

Particles emit from the center of the parent in an upward (**+Y**) direction,
but a negative [Heat](Fire.md) value may be used to emit particles
downward (**-Y**). Using an [Attachment](Attachment.md) as the parent instead of a
[BasePart](BasePart.md) allows for the emission position/direction to be modified by
changing the [Attachment.CFrame](Attachment.md) or related properties.

[Fire](Fire.md) objects consist of two emitters, each affected in various ways by
the [Size](Fire.md), [Heat](Fire.md), [Color](Fire.md),
and [SecondaryColor](Fire.md) properties. Particles which
emit from the smaller, secondary emitter have a significantly longer lifetime
(and rise farther) than those emitted by the primary emitter.

When [Enabled](Fire.md) is off, existing particles continue to
render until they expire. However, if the [Fire](Fire.md) object's
[Parent](Instance.md) is set to `nil`, all existing particles
immediately disappear, similar to the behavior of
[ParticleEmitter:Clear()](ParticleEmitter.md).

[Fire](Fire.md) objects emit no light on their own. To help create a cohesive
environment around a burning object, try adding a [PointLight](PointLight.md) with an
orange [Color](Light.md).


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

**Code Samples:** ["Lighting-Torches", "Toggle-Fire-Effect"]

## Properties

### Fire.Color

Determines the color of the primary (outer) flame particles.


This property determines the color of the larger particles emitted by a
[Fire](Fire.md) object. It is essentially the color of the outer portion of
the flame.

In general, the cooler flames are on the outside of a fire. Therefore,
fire looks more realistic if the outer portions are red or orange-yellow.
A fire that is bright all throughout doesn't look very realistic, so avoid
setting this property to yellow or white.


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Fire.Enabled

Determines whether flame particles are emit.


This property, much like [ParticleEmitter.Enabled](ParticleEmitter.md), determines
whether flame particles are emitted. Any particles already emitted will
continue to render until their lifetime expires.

Since all fire particles are destroyed when the [Fire](Fire.md) object's
[Parent](Instance.md) is set to `nil`, this property is useful in
allowing existing particles the opportunity to expire before destroying
the [Fire](Fire.md) object altogether (see the code example below).


**Code Samples:** ["Fire-Enabled"]

**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Fire.Heat

Determines the velocity at which particles are emit.


This property determines how fast particles are emitted from the
[Fire](Fire.md) object. It is limited to the range of `-25` to `25`
inclusive. Positive values are in the top (**+Y**) direction of the parent
[BasePart](BasePart.md) or [Attachment](Attachment.md), while negative values are in the
downward (**-Y**) direction. It also affects the
[ParticleEmitter.Acceleration](ParticleEmitter.md) of the inner particles.


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Basic"]

### Fire.LocalTransparencyModifier

A multiplier for the [Fire](Fire.md) object's transparency that is only
visible to the local client.


This property is a multiplier for the [Fire](Fire.md) object's transparency
that is only visible to the local client. It does not replicate from
client to server and is useful for when the object should appear
differently for a specific client.


**Type:** float

**Tags:** ["Hidden", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Basic"]

### Fire.SecondaryColor

Determines the color of the of the secondary (inner) flame particles.


This property determines the color of the smaller particles emitted by a
[Fire](Fire.md) object. It is essentially the color of the inner portion of
the flame.

Note that the inner particles use a [ParticleEmitter.LightEmission](ParticleEmitter.md)
of `1`, so darker colors will instead cause the particles to appear
transparent, and black will stop rendering inner particles altogether.


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Fire.Size

Determines the size of the flame particles.


This property determines the size of the flame particles. It must be in
the range of `2` to `30`. Unlike [ParticleEmitter.Size](ParticleEmitter.md), the actual
size of the flames will not match 1:1 with the equivalent size in studs;
it is somewhat smaller.

If you add a [PointLight](PointLight.md) as a sibling to the [Fire](Fire.md) object to
generate light, try setting the light's
[Brightness](PointLight.md) and
[Range](PointLight.md) proportional to this property so that
larger flames produce more light.


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Basic"]

### Fire.size

**Type:** float

**Tags:** ["NotReplicated", "Deprecated"]

**Deprecation Message:** This property is a deprecated variant of `Class.Fire.Size` which should be
used instead.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Basic"]

### Fire.TimeScale

Controls the speed of the particle effect.


A value between `0` and `1` than controls the speed of the particle
effect. `1` runs at normal speed, `0.5` runs at half speed, and `0`
freezes time.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20D-F.md#fire) — 7 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
