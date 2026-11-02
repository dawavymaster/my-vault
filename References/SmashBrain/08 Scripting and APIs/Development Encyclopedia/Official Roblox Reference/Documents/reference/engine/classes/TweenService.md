---
title: TweenService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/TweenService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TweenService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TweenService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TweenService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Used to create [Tweens](Tween.md) which interpolate, or tween, the
properties of instances.


[TweenService](TweenService.md) is used to create [Tweens](Tween.md) which interpolate,
or tween, the properties of instances. [Tweens](Tween.md) can be used on any
object with compatible property types, including:

- [number](../../../luau/numbers.md)
- [boolean](../../../luau/booleans.md)
- [CFrame](../datatypes/CFrame.md)
- [Rect](../datatypes/Rect.md)
- [Color3](../datatypes/Color3.md)
- [UDim](../datatypes/UDim.md)
- [UDim2](../datatypes/UDim2.md)
- [Vector2](../datatypes/Vector2.md)
- [Vector2int16](../datatypes/Vector2int16.md)
- [Vector3](../datatypes/Vector3.md)
- [EnumItem](../datatypes/EnumItem.md)

[TweenService:Create()](TweenService.md), the primary constructor function, takes
[TweenInfo](../datatypes/TweenInfo.md) specifications about the tween and generates the
[Tween](Tween.md) object which can then be used to play the tween.

Note that [Tweens](Tween.md) can interpolate multiple properties at the same
time, but they must not be interpolating the same property. If two tweens
attempt to modify the same property, the initial tween will be cancelled and
overwritten by the most recent tween.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service"]

**Memory Category:** Instances

**Code Samples:** ["Tween-Creation", "Looped-Tween", "Tween-Pausing"]

## Methods

### TweenService:Create

Creates a new [Tween](Tween.md) given the object whose properties are to be
tweened, a [TweenInfo](../datatypes/TweenInfo.md), and a dictionary of goal property values.


This constructor creates a new [Tween](Tween.md) from three arguments: the
object to tween, the [TweenInfo](../datatypes/TweenInfo.md) specifications, and a table
containing the properties to tween and values to tween to.

The `propertyTable` parameter needs to be a dictionary where the keys are
the string names of the property (for example `Position`, `Transparency`,
or `Color`), and the values are the property targets at the end of the
tween.

The [Tween](Tween.md) created using this function is unique to the object
given as the `instance` parameter. To apply the same tween to another
object, call this function again with the new object.


**Code Samples:** ["Tween-Creation", "Looped-Tween"]

**Parameters**

- instance (`Instance`): The [Instance](Instance.md) whose properties are to be tweened.


- tweenInfo (`TweenInfo`): The [TweenInfo](../datatypes/TweenInfo.md) to be used.


- propertyTable (`Dictionary`): A dictionary of properties, and their target values, to be tweened.


**Returns**

- result (`Tween`): The newly created [Tween](Tween.md) configured to interpolate the given
properties toward their target values. Call [TweenBase:Play()](TweenBase.md)
on the returned object to start the tween.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### TweenService:GetValue

Calculates a new alpha given an [EasingStyle](../enums/EasingStyle.md) and
[EasingDirection](../enums/EasingDirection.md).


Returns a new alpha value for interpolating using the given alpha value,
[EasingStyle](../enums/EasingStyle.md), and [EasingDirection](../enums/EasingDirection.md). The provided `alpha` value
will be clamped between `0` and `1`.


**Parameters**

- alpha (`float`): An interpolation value between `0` and `1`.


- easingStyle (`EasingStyle`): The easing style to use.


- easingDirection (`EasingDirection`): The easing direction to use.


**Returns**

- result (`float`): A new alpha value generated from the given easing style and direction.


**Security:** None

**Thread Safety:** Safe

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### TweenService:SmoothDamp

Smoothly interpolates a value towards a target, simulating a critically
damped spring.


Smoothly interpolates a value towards a target, simulating a critically
damped spring. Returns a tuple with `(newValue, newVelocity`).
`newVelocity` needs to be fed to the next call of SmoothDamp to ensure
smooth results. Supports `number`, [Vector2](../datatypes/Vector2.md),
[Vector3](../datatypes/Vector3.md), and [CFrame](../datatypes/CFrame.md).


**Parameters**

- current (`Variant`): The current value to smooth.


- target (`Variant`): The target value to reach.


- velocity (`Variant`): The current velocity with which the current value should approach the
target value. You shouldn't modify this value between calls yourself,
it's used to store the stateful velocity. In most cases, initialize
this with `0`, `Vector2.zero`, `Vector3.zero`, or `CFrame.identity`
depending on the type, or if needed, with your initial velocity.


- smoothTime (`float`): The duration over which the total smoothing operation should take
place. Note that since this is a damped spring, there's no guarantee
`current` will be exactly `target` after this time, but it will be
close. Smaller values result in quicker smoothing.


- maxSpeed (`float?`): The maximum speed at which the current value should approach the
target value. Leaving this nil defaults to `math.huge`, meaning the
velocity isn't clamped.


- dt (`float?`): The rate at which the smoothing operation should be applied. If left
nil, the current engine delta time will be used.


**Returns**

- result (`Tuple`): The new value and new velocity calculated from the smoothing
operation.


**Security:** None

**Thread Safety:** Safe

**Capabilities:** ["Basic"]

**Simulationaccess:** true

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#tweenservice) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
