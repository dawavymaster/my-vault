---
title: ParticleEmitter — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ParticleEmitter.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ParticleEmitter.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ParticleEmitter

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ParticleEmitter.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A special object that emits customizable 2D particles into the world.


A **ParticleEmitter** is a special object that emits customizable 2D particles
into the world. To emit and render particles, it must be parented to a
[BasePart](BasePart.md) or an [Attachment](Attachment.md) within such a part. When parented to
a [BasePart](BasePart.md), particles spawn randomly within the part's bounding box or
[shape](../../../effects/particle-emitters.md#shape); when parented to an
[Attachment](Attachment.md), particles spawn from the attachment's position.

Particles emit automatically when the emitter is
[Enabled](ParticleEmitter.md) with a non-zero
[Rate](ParticleEmitter.md), or manually when the
[Emit](ParticleEmitter.md) method is called. With a non-zero
[Speed](ParticleEmitter.md), particles are set in motion outwards
and/or inwards, depending on the [ShapeInOut](ParticleEmitter.md)
property.

By default, particles face the camera, but the
[Orientation](ParticleEmitter.md) can be modified to respect the
particle velocity instead.

During the [Lifetime](ParticleEmitter.md) of the particles, they
can change appearance according to the [Color](ParticleEmitter.md) and
[Size](ParticleEmitter.md). Their motion can change over time according
to the [Drag](ParticleEmitter.md) and
[Acceleration](ParticleEmitter.md) properties, and they can
also move as their parent moves when they are
[LockedToPart](ParticleEmitter.md) or have a non-zero
[VelocityInheritance](ParticleEmitter.md).

To learn more about creating and customizing particle emitters, see
[Particle Emitters](../../../effects/particle-emitters.md).


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

**Code Samples:** ["Creating-A-ParticleEmitter-from-Scratch"]

## Properties

### ParticleEmitter.Acceleration

Determines the global-axis acceleration of all active particles, measured
in studs per second squared.


The **Acceleration** property determines how the
[Speed](ParticleEmitter.md) of particles changes over their
lifetime. It is defined using a [Vector3](../datatypes/Vector3.md) to determine the
acceleration on the global **X**/**Y**/**Z** axes and is measured in studs
per second squared. When changed, this property affects all particles
emitted by the emitter, both current and future.

Acceleration will slow particles down if the vector points in the opposite
[EmissionDirection](ParticleEmitter.md) in which they
are emitted. Otherwise, it will speed them up.


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Motion

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### ParticleEmitter.Brightness

Scales the light emitted from the emitter when
[ParticleEmitter.LightInfluence](ParticleEmitter.md) is 0.


Scales the light emitted from the emitter when
[ParticleEmitter.LightInfluence](ParticleEmitter.md) is 0.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### ParticleEmitter.Color

Determines the color of all active particles over their individual
lifetimes.


The **Color** property determines the color of all active particles over
their individual lifetimes. The color applies to the
[Texture](ParticleEmitter.md) when rendering and it uses the
texture alpha along with the emitter's
[Transparency](ParticleEmitter.md). If an emitter has a
[LightEmission](ParticleEmitter.md) value that's greater
than 0, darker colors make particles appear more transparent.

Changing this property affects all particles emitted by the emitter, both
current and future.

When this property uses a gradient [ColorSequence](../datatypes/ColorSequence.md), a particle's
present color is determined by linearly interpolating on the sequence
using the particle's age and its total lifetime. For example, if a
particle spawned 2 seconds ago and has a 4 second lifetime, the color will
be whatever is 50% of the way through the [ColorSequence](../datatypes/ColorSequence.md).


**Type:** ColorSequence

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### ParticleEmitter.Drag

Determines the rate at which particles will lose half their speed through
exponential decay.


The **Drag** property determines the rate in seconds at which individual
particles will lose half their speed via exponential decay. Drag is
applied by scaling the expected velocity from
[Speed](ParticleEmitter.md) and any velocity inherited from the
parent from
[VelocityInheritance](ParticleEmitter.md). Setting
this property to a negative value will cause particles' velocities to grow
exponentially.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Particles

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### ParticleEmitter.EmissionDirection

Determines the face of the object that particles emit from.


The **EmissionDirection** property determines the face ([NormalId](https://create.roblox.com/docs/reference/engine/enums/NormalId.md%29)
of the parent object that particles emit from. A negative
[Speed](ParticleEmitter.md) means particles emit in the opposite
direction. [SpreadAngle](ParticleEmitter.md) further varies
the emission direction.

If you add a [ParticleEmitter](ParticleEmitter.md) to an [Attachment](Attachment.md), which has a
direction, you can rotate the attachment itself
([Attachment.Orientation](https://create.roblox.com/docs/reference/engine/classes/Attachment.md%29) instead of using this property.


**Type:** NormalId

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Emission

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### ParticleEmitter.Enabled

Determines if particles emit from the emitter.


The **Enabled** property determines if particles emit from the emitter.
Setting this to `false` stops further particles from spawning, but any
existing particles remain active until they expire. This property is
useful when you have a pre-made particle effect that you want to remain
disabled until you need it to emit particles.

If you want to clear all particles from a disabled emitter, call
[Clear()](ParticleEmitter.md). Then, if desired, call
[Emit()](ParticleEmitter.md) on the emitter to emit and render
particles.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Emission

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### ParticleEmitter.FlipbookBlendFrames

Determines whether the flipbook frames are blended between.


The **FlipbookBlendFrames** property determines whether the frames in the
flipbook texture are blended between using a linear crossfade, or swapped
instantly.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Flipbook

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### ParticleEmitter.FlipbookFramerate

Determines how fast the flipbook texture animates in frames per second.


The **FlipbookFramerate** property determines how fast the flipbook
texture animates in frames per second. Like
[Lifetime](ParticleEmitter.md), you can set a minimum and
maximum range to randomize the framerate of the flipbook, with a maximum
of 30 frames per second.


**Type:** NumberRange

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Flipbook

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### ParticleEmitter.FlipbookIncompatible

The error message to display if the
[Texture](ParticleEmitter.md) is incompatible for a flipbook.


The error message to display if the
[Texture](ParticleEmitter.md) is incompatible for a flipbook.
The flipbook texture size must be an exact multiple of the flipbook layout
size.


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Flipbook

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### ParticleEmitter.FlipbookLayout

Determines the layout of the flipbook texture. Must be None, Grid2x2,
Grid4x4, Grid8x8 or Custom.


The **FlipbookLayout** property determines the layout of the texture. It
can be any value of the [ParticleFlipbookLayout](../enums/ParticleFlipbookLayout.md) enum:

- **None** &ndash; Disable flipbook features and use the texture as a
  single static texture over the particle's lifetime.
- **Grid2x2** &ndash; 2&times;2 frames for a 4-frame animation.
- **Grid4x4** &ndash; 4&times;4 frames for a 16-frame animation.
- **Grid8x8** &ndash; 8&times;8 frames for a 64-frame animation.
- **Custom** &ndash; A custom grid size defined by
  [FlipbookSizeX](ParticleEmitter.md) and
  [FlipbookSizeY](ParticleEmitter.md).


**Type:** ParticleFlipbookLayout

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Flipbook

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### ParticleEmitter.FlipbookMode

Determines the type of the flipbook animation. Must be Loop, OneShot,
PingPong, or Random.


The **FlipbookMode** property determines the type of the flipbook
animation. It can be any value of the [ParticleFlipbookMode](../enums/ParticleFlipbookMode.md) enum:

- **Loop** &ndash; Continuously play through all frames, starting back at
  the first frame after playing the last.
- **OneShot** &ndash; Play through the animation only once across the
  particle's lifetime. With this setting, the
  [FlipbookFramerate](ParticleEmitter.md) property
  doesn't apply; instead, the framerate is determined by the particle's
  [Lifetime](ParticleEmitter.md) divided evenly by the number
  of frames in the animation. **OneShot** animations are useful for clear
  non-repeating animations, such as an explosion that creates a puff of
  smoke and then fades out.
- **PingPong** &ndash; Play from the first to the last frame, then in
  reverse from the last to the first, repeating throughout the
  [Lifetime](ParticleEmitter.md) of the particle.
- **Random** &ndash; Play the frames in a random order,
  blending/crossfading from one frame to the next. This can be useful for
  organic particle textures at low framerates, such as stars slowly
  twinkling between subtly different shapes.


**Type:** ParticleFlipbookMode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Flipbook

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### ParticleEmitter.FlipbookSizeX

Defines the number of horizontal frames in a custom flipbook layout.


The **FlipbookSizeX** property defines the number of horizontal frames
(columns) in a custom flipbook layout. This property only applies when
[FlipbookLayout](ParticleEmitter.md) is set to
[Custom](../enums/ParticleFlipbookLayout.md).


**Type:** int

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Flipbook

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### ParticleEmitter.FlipbookSizeY

Defines the number of vertical frames in a custom flipbook layout.


The **FlipbookSizeY** property defines the number of vertical frames
(rows) in a custom flipbook layout. This property only applies when
[FlipbookLayout](ParticleEmitter.md) is set to
[Custom](../enums/ParticleFlipbookLayout.md).


**Type:** int

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Flipbook

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### ParticleEmitter.FlipbookStartRandom

Determines whether the animation starts at a random frame chosen per
particle instead of always starting at frame zero.


The **FlipbookStartRandom** property determines whether each particle
begins at a random frame of the animation instead of always starting at
the first frame. One use case is to enable this property and also set
[FlipbookFramerate](ParticleEmitter.md) to zero,
causing each emitted particle to be a static frame chosen randomly from
the flipbook texture.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Flipbook

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### ParticleEmitter.Lifetime

Defines a random range of ages for newly emitted particles.


The **Lifetime** property defines the maximum and minimum ages for newly
emitted particles. Lifetimes are stored on a per-particle basis, so if
this value is changed, existing particles will stay active until their
randomly chosen lifetime ends. A lifetime of 0 will prevent particles from
emitting at all.


**Type:** NumberRange

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Emission

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### ParticleEmitter.LightEmission

Determines how much particles' colors are blended with the colors behind
them.


The **LightEmission** property determines the blending of the
[Texture](ParticleEmitter.md) colors with the colors behind
them. A value of 0 uses normal blending mode while a value of 1 uses
additive blending. When changed, this property instantly affects all
particles owned by the emitter, both current and future.

This property should not be confused with
[LightInfluence](ParticleEmitter.md) which determines how
particles are affected by environmental light.

This property does **not** cause particles to light the environment around
them. To accomplish that, consider using a [PointLight](PointLight.md).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### ParticleEmitter.LightInfluence

Determines how much particles are influenced by the environmental light.


The **LightInfluence** property determines how much environmental light
affects the color of individual particles when they render. It must be in
the range of 0–1; behavior of values outside of this range are not
defined. At 0, particles are not influenced by light at all (they retain
full brightness); at 1, particles are fully influenced by light (in
complete darkness, particles will be black).

By default, this value is 1 if inserted with Studio tools. If inserted
using [Instance.new()](../datatypes/Instance.md), it is 0.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### ParticleEmitter.LocalTransparencyModifier

Determines a multiplier for [ParticleEmitter.Transparency](ParticleEmitter.md) that is
only visible to the local client.


The `LocalTransparencyModifier` property is a multiplier applied to the
particle emitter's [Transparency](ParticleEmitter.md) that
is only visible to the local client. It does not replicate from client to
server and is useful for when particles should not render for a specific
client.

Uses the same formula as [BasePart.LocalTransparencyModifier](BasePart.md):

`1` - ((`1` - [Transparency](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter.md%29) &times;
(`1` - `LocalTransparencyModifier`))

A value of `0` (default) has no effect on the particle transparency. A
value of `1` makes all particles completely invisible to the local client
regardless of their [Transparency](ParticleEmitter.md)
value.


**Type:** float

**Tags:** ["Hidden", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Basic"]

### ParticleEmitter.LockedToPart

Determines whether the particles rigidly move with the part they're being
emitted from.


The **LockedToPart** property determines if particles "stick" to the
emission source (the [Attachment](Attachment.md) or [BasePart](BasePart.md) to which the
[ParticleEmitter](ParticleEmitter.md) is parented). If `true`, active particles will
move in lock step if the parent object moves.

Alternatively, consider using the
[VelocityInheritance](ParticleEmitter.md) property
with a value of 1 which may be more appropriate for some effects.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Particles

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### ParticleEmitter.Orientation

Specifies how to orient particles.


The **Orientation** property determines which orientation mode to use for
an emitter's particle geometry.

<table>
<thead>
<tr>
  <td>Orientation</td>
  <td>Particle Behavior</td>
</tr>
</thead>
<tbody>
<tr>
  <td><b>FacingCamera</b></td>
  <td>Standard camera-facing billboard quad; default behavior.</td>
</tr>
<tr>
  <td><b>FacingCameraWorldUp</b></td>
  <td>Facing the camera, but rotating only on the vertical upward world <b>Y</b> axis.</td>
</tr>
<tr>
  <td><b>VelocityParallel</b></td>
  <td>Aligned parallel to their direction of movement.</td>
</tr>
<tr>
  <td><b>VelocityPerpendicular</b></td>
  <td>Aligned perpendicular to their direction movement.</td>
</tr>
</tbody>
</table>


**Type:** ParticleOrientation

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### ParticleEmitter.Rate

Determines the number of particles emitted per second.


The **Rate** property determines how many particles are emitted per second
while the emitter is [Enabled](ParticleEmitter.md). It is the
inverse of frequency, meaning that a rate of 5 emits a particle every 0.2
seconds. When changed, this property has no affect on any active
particles.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Emission

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### ParticleEmitter.Rotation

Determines the range of rotations in degrees for newly emitted particles.


The **Rotation** property determines the range of rotations in degrees for
newly emitted particles, measured in degrees. Positive values are in the
clockwise direction. This property is commonly set to `[0, 360]` to
provide a completely random rotation to new particles.
[RotSpeed](ParticleEmitter.md) also influences the rotation of
a particle over its lifetime.

Changes to this value only affect new particles; existing particles
maintain the rotation at which they were originally emitted.


**Type:** NumberRange

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Emission

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### ParticleEmitter.RotSpeed

Determines the range of angular speeds of emitted particles, measured in
degrees per second.


The **RotSpeed** property determines a random range of angular speeds for
newly emitted particles, measured in degrees per second. A random angular
speed is chosen upon emission, so changing this property doesn't affect
active particles. This property, along with
[Rotation](ParticleEmitter.md), affects the angle of the
rendered particle image.

Particles with very high angular speeds can appear to rotate slower or not
at all, since the angle of rotation is synchronized with the software
render speed. For example, if particles rotate at exactly 360 degrees
every frame, there will be no apparent change in rotation.


**Type:** NumberRange

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Emission

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### ParticleEmitter.Shape

Sets the shape of the emitter to either a box, sphere, cylinder, or disc.


The **Shape** property sets the shape of the emitter to either a box,
sphere, cylinder, or disc. After you make a selection, you can adjust the
[ShapeStyle](ParticleEmitter.md),
[ShapeInOut](ParticleEmitter.md), and
[ShapePartial](ParticleEmitter.md) properties to further
customize particle emission. For visual examples, see
[here](../../../effects/particle-emitters.md#shape).


**Type:** ParticleEmitterShape

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** EmitterShape

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### ParticleEmitter.ShapeInOut

Sets whether particles emit outward only, inward only, or in both
directions.


Sets whether particles emit outward only, inward only, or in both
directions. For visual examples, see
[here](../../../effects/particle-emitters.md#shape).


**Type:** ParticleEmitterShapeInOut

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** EmitterShape

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### ParticleEmitter.ShapePartial

Influences particle emission from cylinder, disc, sphere, and box shapes.


Depending on the [Shape](ParticleEmitter.md) value, this property
performs a different action:

- For cylinders, it specifies the top radius proportion. A value of 0
  means the top of the cylinder has zero radius, making it a cone. A value
  of 1 means the cylinder has no deformation.

- For discs, it specifies the inner radius proportion. A value of 0 means
  the disc is fully closed (circle/ellipse), while a value of 1 means
  emission only occurs on the outermost rim of the disc. Values between 0
  and 1 emit from an annulus with a certain thickness.

- For spheres, it specifies the hemispherical angle over which particles
  emit. A value of 1 means particles emit from the entire sphere; a value
  of 0.5 means particles emit from a half-dome; a value of 0 means
  particles only emit from a single point at the north pole.

For visual examples, see
[here](../../../effects/particle-emitters.md#shape).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** EmitterShape

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### ParticleEmitter.ShapeStyle

Sets particle emission to either volumetric or surface-only emission.


Sets particle emission to either volumetric or surface-only emission. For
visual examples, see [here](../../../effects/particle-emitters.md#shape).


**Type:** ParticleEmitterShapeStyle

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** EmitterShape

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### ParticleEmitter.Size

Determines the world size over individual particles' lifetimes.


The **Size** property determines the world size of all active particles
over their individual lifetimes. This property represents the dimensions
of the square [Texture](ParticleEmitter.md) for each particle.
It is a [NumberSequence](../datatypes/NumberSequence.md) that works similarly to
[Transparency](ParticleEmitter.md).

A particle's present size is determined by linearly interpolating on this
sequence using the particle's age and its total lifetime. For example, if
a particle spawned 2 seconds ago and has a 4 second lifetime, the size
will be whatever is 50% of the way through the [NumberSequence](../datatypes/NumberSequence.md).
For any [NumberSequenceKeypoint](../datatypes/NumberSequenceKeypoint.md) with a non-zero envelope value,
a random value in the envelope range is chosen for each keypoint for each
particle when it emits.


**Type:** NumberSequence

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### ParticleEmitter.Speed

Determines a random range of velocities (minimum to maximum) at which new
particles will emit, measured in studs per second.


The **Speed** property determines a random range of velocities (minimum to
maximum) at which new particles will emit, measured in studs per second.
Each particle's velocity is chosen upon emission and it applies in the
[EmissionDirection](ParticleEmitter.md). Negative
values cause particles to travel in reverse.

Note that changing [Speed](ParticleEmitter.md) does not affect
active particles and they retain whatever speed they already have.
However, [Acceleration](ParticleEmitter.md),
[Drag](ParticleEmitter.md), and
[VelocityInheritance](ParticleEmitter.md) can be
used to affect the speed of active particles over their lifetime.


**Type:** NumberRange

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Emission

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### ParticleEmitter.SpreadAngle

Determines the angles at which particles may be randomly emit, measured in
degrees.


The **SpreadAngle** property determines the random angles at which a
particle may be emitted. For example, if the
[EmissionDirection](ParticleEmitter.md) is **Top**
(+**Y**), this [Vector2](../datatypes/Vector2.md) describes the size of the random angle
spread on the **X**/**Z** axes, in degrees.

Setting one axis to 360 will cause particles to emit in all direction in a
**circle**. Setting both to 360 will cause particles to emit in all
directions in a **sphere**.


**Type:** Vector2

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Emission

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### ParticleEmitter.Squash

Allows for non-uniform scaling of particles, curve-controlled over their
lifetime.


Allows for non-uniform scaling of particles, curve-controlled over their
lifetime. Values greater than 0 cause particles to both shrink
horizontally and grow vertically, while values less than 0 cause particles
to both grow horizontally and shrink vertically.


**Type:** NumberSequence

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### ParticleEmitter.Texture

Determines the image rendered on particles.


The **Texture** property determines the image rendered on particles. This
image is influenced by [Color](ParticleEmitter.md),
[Transparency](ParticleEmitter.md),
[LightInfluence](ParticleEmitter.md), and
[LightEmission](ParticleEmitter.md). Textures with
transparent backgrounds work best for particles.


**Type:** ContentId

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### ParticleEmitter.TextureContent

The image rendered on particles. Supports
[asset URIs](../../../projects/assets/index.md#asset-uris).


The image rendered on particles. Supports
[asset URIs](../../../projects/assets/index.md#asset-uris).

This property is the [Content](../datatypes/Content.md) equivalent of
[Texture](ParticleEmitter.md). Assigning `TextureContent`
updates `Texture`. The appearance of the texture is influenced by
[Color](ParticleEmitter.md),
[Transparency](ParticleEmitter.md),
[LightInfluence](ParticleEmitter.md), and
[LightEmission](ParticleEmitter.md).


**Type:** Content

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### ParticleEmitter.TimeScale

Value between 0 and 1 that controls the speed of the particle effect.


A value between 0 and 1 that controls the speed of the particle effect. At
1, it runs at normal speed; at 0.5 it runs at half speed; at 0 it freezes
in time.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Particles

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### ParticleEmitter.Transparency

Determines the transparency of particles over their individual lifetimes.


The **Transparency** property determines the transparency of all active
particles over their individual lifetimes. It works similar to
[Size](ParticleEmitter.md) in how it affects particles over time.
In terms of rendering, a value of 0 is completely visible (opaque) and a
value of 1 is completely invisible (not rendered at all).

A particle's present transparency is determined by linearly interpolating
on this sequence using the particle's age and its total lifetime. For
example, if a particle spawned 2 seconds ago and has a 4 second lifetime,
the transparency will be whatever is 50% of the way through the
[NumberSequence](../datatypes/NumberSequence.md). For any [NumberSequenceKeypoint](../datatypes/NumberSequenceKeypoint.md) with
a non-zero envelope value, a random value in the envelope range is chosen
for each keypoint for each particle when it emits.


**Type:** NumberSequence

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### ParticleEmitter.VelocityInheritance

Determines how much of the parent's velocity is inherited by particles
when emitted.


The **VelocityInheritance** property determines how much of the parent
part's [Velocity](BasePart.md) is inherited by particles when
they are emitted. A value of 0 means that no velocity is inherited, while
a value of 1 means the particle will have the exact same speed as the
parent [BasePart](BasePart.md).

When used in conjunction with [Drag](ParticleEmitter.md), a
particle emitter can appear to "shed" particles from a moving part.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Particles

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### ParticleEmitter.VelocitySpread

Determines how offset a particle can be fired from the local emitter
direction of its parent.


This property determines how offset a particle can be fired from the local
emitter direction of its parent. When a particle is created its offset is
picked randomly between 0 and VelocitySpread. This value is measured in
degrees.


**Type:** float

**Tags:** ["NotReplicated", "Deprecated"]

**Deprecation Message:** This property has been superseded by `Class.ParticleEmitter.SpreadAngle`
which should be used in all new work.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Emission

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Basic"]

### ParticleEmitter.WindAffectsDrag

Whether emitted particles follow the [Workspace.GlobalWind](Workspace.md) vector.


If true, emitted particles follow the [Workspace.GlobalWind](Workspace.md) vector.
Only applies if the [Drag](ParticleEmitter.md) property is greater
than 0.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Particles

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### ParticleEmitter.ZOffset

Determines the forward-backward render position of particles; used to
control what particles render on top/bottom.


The **ZOffset** property determines the forward-backward render position
of particles, in studs, without changing their size on the screen. When
changed, this property affects both current and future particles. Note
that this property accepts fractional values; it is not like
[GuiObject.ZIndex](GuiObject.md) (an integer).

Positive values move particles closer to the camera and negative values
move particles away. Sufficiently negative values can cause particles to
render inside or behind the parent part.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

## Methods

### ParticleEmitter:Clear

Clears all particles that have been emitted.


The **Clear** method instantly clears all existing particles that have
been emitted by the [ParticleEmitter](ParticleEmitter.md) through its natural emission
(non-zero [Rate](ParticleEmitter.md) on an
[Enabled](ParticleEmitter.md) emitter) or via
[Emit()](ParticleEmitter.md).


**Code Samples:** ["ParticleEmitter-Burst"]

**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### ParticleEmitter:Emit

Emits a given number of particles.


The **Emit** method will cause the [ParticleEmitter](ParticleEmitter.md) to instantly
emit the given number of particles.


**Code Samples:** ["Emit-Particles-Over-Distance", "ParticleEmitter-Burst"]

**Parameters**

- particleCount (`int`): The number of particles to emit.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#particleemitter) — 39 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
