---
title: Smoke — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Smoke.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Smoke.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Smoke

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Smoke.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A particle emitter with the visual aesthetic of smoke.


Smoke is one of several particle-emitting classes. Like other particle
emitters of its kind, Smoke objects emit particles when parented to a
[BasePart](BasePart.md) (such as a [Part](https://create.roblox.com/docs/reference/engine/classes/Part.md%29) or an [Attachment](Attachment.md) within such
a [BasePart](BasePart.md). Compared to the [ParticleEmitter](ParticleEmitter.md) class, Smoke lacks
many different customization properties and special methods, such as
[ParticleEmitter.Lifetime](ParticleEmitter.md) or [ParticleEmitter:Emit()](ParticleEmitter.md). It is
useful to create a quick special effect in a pinch; for more detailed work it
is preferable to use a [ParticleEmitter](ParticleEmitter.md) instead.

When [Smoke.Enabled](Smoke.md) is toggled off, particles emit by this object will
continue to render until their lifetime expires. When a Smoke object's
[Instance.Parent](Instance.md) is set to `nil` (and/or [Instance:Destroy()](https://create.roblox.com/docs/reference/engine/classes/Instance.md%29ed),
all particles will instantly disappear. If this effect is not desired, try
hiding the parent object at a far away position, then removing the Smoke after
a few seconds using [Debris](Debris.md) to give the last particles a chance to
expire. This object does not have a [ParticleEmitter:Clear()](ParticleEmitter.md) method,
but it is possible to set the [Instance.Parent](Instance.md) to `nil` and back to the
exact same object for the same effect.

Smoke particles are only emitted from the center of [BasePart](BasePart.md) to which
they are parented. Parenting a Smoke object to an [Attachment](Attachment.md) instead
allows customization of the particles' start position.


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

**Code Samples:** ["Add-Smoke-to-Fire"]

## Properties

### Smoke.Color

Determines the color of the smoke particles.


The Color property determines the color of all the particles emit by a
[Smoke](Smoke.md) object (both existing and future particles). It behaves
similarly to [ParticleEmitter.Color](ParticleEmitter.md), except that it is only one
color and not a [ColorSequence](../datatypes/ColorSequence.md). A color of white with some
[Smoke.Opacity](Smoke.md) makes for a nice fog effect, and a very opaque black
color can compliment a [Fire](Fire.md) object nicely.


**Code Samples:** ["Add-Smoke-to-Fire"]

**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Smoke.Enabled

Determines whether smoke particles emit.


The Enabled property, much like [ParticleEmitter.Enabled](ParticleEmitter.md),
determines whether smoke particles are emitted. Any particles already emit
will continue to render until their lifetime expires. This property is
useful for keeping pre-made smoke effects off until they are needed later.
Since smoke particles are destroyed when the [Smoke](Smoke.md) object's
[Instance.Parent](Instance.md) is set to `nil`, this property is useful in
allowing existing particles the opportunity to expire before destroying
the Fire object altogether. See the function below.


**Code Samples:** ["Add-Smoke-to-Fire", "Smoke-Enabled"]

**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Smoke.Opacity

Determines how opaque smoke particles render.


Opacity determines the opaqueness of the smoke particles. It must be in
the range [0, 1]. This property works **inversely** in comparison to a
part's [BasePart.Transparency](BasePart.md) or ParticleEmitter's
[ParticleEmitter.Transparency](ParticleEmitter.md): a value of 0 is completely
invisible, 1 is completely visible.

The texture that Roblox uses for [Smoke](Smoke.md) particles is partially
transparent, so setting this property to 1 still yields transparency in
rendered smoke.


**Code Samples:** ["Add-Smoke-to-Fire"]

**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Basic"]

### Smoke.RiseVelocity

Determines the velocity of the smoke particles.


RiseVelocity behaves similarly to [ParticleEmitter.Speed](ParticleEmitter.md) and
[Fire.Heat](Fire.md): it determines how fast the smoke particles move during
their lifetime. It must be in the range [-25, 25]. Negative values will
cause particles to emit in the bottom (-Y) direction of the parent
[BasePart](BasePart.md).

When using a [Smoke](Smoke.md) effect to create fog, set this property to 0.
For large smoke effects, make the rise subtle (2 to 8). For chimneys and
smokestacks, higher values are appropriate.


**Code Samples:** ["Add-Smoke-to-Fire"]

**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Basic"]

### Smoke.Size

Determines the size of newly emit smoke particles.


The Size property of [Smoke](Smoke.md) determines the size of the newly emit
smoke particles. Unlike [Smoke.Color](Smoke.md), this property will not change
the size of existing particles. It must be in the range [0.1, 100]. Unlike
[ParticleEmitter.Size](ParticleEmitter.md), this property is only a number (not a
[NumberSequence](https://create.roblox.com/docs/reference/engine/datatypes/NumberSequence.md%29). Also note also that the size of the particles
is not 1-to-1 with studs; in fact, the size of the smoke particle is more
than twice as large. At the largest size, smoke particles can render
larger than 200 studs wide!


**Code Samples:** ["Add-Smoke-to-Fire"]

**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Basic"]

### Smoke.TimeScale

Value between 0-1 that controls the speed of the particle effect.


A value between 0-1 than controls the speed of the particle effect. At 1
it runs at normal speed, at 0.5 it runs at half speed, and at 0 it freezes
time.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#smoke) — 6 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
