---
title: Sparkles — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Sparkles.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Sparkles.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Sparkles

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Sparkles.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A particle emitter with the visual aesthetic of sparkles.


Sparkles is one of several particle-emitting classes. Like other particle
emitters of its kind, Sparkles objects emit particles when parented to a
[BasePart](BasePart.md) (such as a [Part](https://create.roblox.com/docs/reference/engine/classes/Part.md%29) or an [Attachment](Attachment.md) within such
a [BasePart](BasePart.md). Compared to the [ParticleEmitter](ParticleEmitter.md) class, Sparkles
lacks many different customization properties and special methods, such as
[ParticleEmitter.Lifetime](ParticleEmitter.md) or [ParticleEmitter:Emit()](ParticleEmitter.md). It is
useful to create a quick special effect in a pinch; for more detailed work it
is preferable to use a [ParticleEmitter](ParticleEmitter.md) instead.

When [Sparkles.Enabled](Sparkles.md) is toggled off, particles emit by this object
will continue to render until their lifetime expires. When a Sparkles object's
[Instance.Parent](Instance.md) is set to `nil` (and/or [Instance:Destroy()](https://create.roblox.com/docs/reference/engine/classes/Instance.md%29ed),
all particles will instantly disappear. If this effect is not desired, try
hiding the parent object at a far away position, then removing the Sparkles
after a few seconds using [Debris](Debris.md) to give the last particles a chance
to expire. This object does not have a [ParticleEmitter:Clear()](ParticleEmitter.md) method,
but it is possible to set the [Instance.Parent](Instance.md) to `nil` and back to the
exact same object for the same effect.

Sparkles particles are only emitted from the center of [BasePart](BasePart.md) to
which they are parented. Parenting a Sparkles object to an [Attachment](Attachment.md)
instead allows customization of the particles' start position.


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

**Code Samples:** ["Give-Sparkles"]

## Properties

### Sparkles.Color

Determines the color of the sparkle particles.


The Color property determines the color of all the particles emit by a
[Sparkles](Sparkles.md) object (both existing and future particles). It behaves
similarly to [ParticleEmitter.Color](ParticleEmitter.md), except that it is only one
color and not a [ColorSequence](../datatypes/ColorSequence.md). Sparkles have a natural color
sequence applied which is most apparent when this property is set to
white; sparkles very faintly animate between a subtle green and red.

It should be noted that sparkles have a partial
[ParticleEmitter.LightEmission](ParticleEmitter.md) effect, so dark colors tend to
render more transparent and white colors look very bright.


**Code Samples:** ["Give-Sparkles"]

**Type:** Color3

**Tags:** ["Hidden", "NotReplicated"]

**Deprecation Message:** This property is deprecated in favor of `Class.Sparkles.SparkleColor`,
which does the exact same thing.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Basic"]

### Sparkles.Enabled

Determines whether sparkles are emit.


The Enabled property, much like [ParticleEmitter.Enabled](ParticleEmitter.md),
determines whether sparkle particles are emit. Any particles already emit
will continue to render until their lifetime expires. This property is
useful for keeping pre-made sparkle effects off until they are needed
later. Since sparkle particles are destroyed when the `Sparkle` object's
[Instance.Parent](Instance.md) is set to `nil`, this property is useful in
allowing existing particles the opportunity to expire before destroying
the Fire object altogether. See the function below.


**Code Samples:** ["Give-Sparkles", "Sparkles-Enabled"]

**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Sparkles.SparkleColor

Determines the color of the sparkle particles.


This property functions identically to [Sparkles.Color](Sparkles.md).

The SparkleColor property determines the color of all the particles emit
by a [Sparkles](Sparkles.md) object (both existing and future particles). It
behaves similarly to [ParticleEmitter.Color](ParticleEmitter.md), except that it is only
one color and not a [ColorSequence](../datatypes/ColorSequence.md). Sparkles have a natural
color sequence applied which is most apparent when this property is set to
white; sparkles very faintly animate between a subtle green and red.

It should be noted that sparkles have a partial
[ParticleEmitter.LightEmission](ParticleEmitter.md) effect, so dark colors tend to
render more transparent and white colors look very bright.


**Code Samples:** ["Give-Sparkles"]

**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Sparkles.TimeScale

Controls the speed of the sparkle effect.


A value from 0 to 1 that controls the speed of the sparkle effect. A value
of 1 runs the effect at normal speed, 0.5 runs it at half speed, and 0
freezes the effect.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#sparkles) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
