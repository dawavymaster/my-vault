---
title: HapticService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/HapticService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HapticService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# HapticService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HapticService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Provides haptic feedback to controllers and devices.


`HapticService` allows scripts to query vibration support and set motor
intensities on gamepad controllers, VR controllers, and mobile devices. Use
[IsVibrationSupported()](HapticService.md) and
[IsMotorSupported()](HapticService.md) to check device
capabilities, then [SetMotor()](HapticService.md) to drive a
specific [VibrationMotor](../enums/VibrationMotor.md) on a given [UserInputType](../enums/UserInputType.md). Motor output
is scaled by the user's haptic intensity preference in their Roblox settings.

As this service is client-side only, it can only be used in a
[LocalScript](LocalScript.md), a [ModuleScript](ModuleScript.md) required by a [LocalScript](LocalScript.md),
or a [Script](Script.md) with [RunContext](BaseScript.md) set to
[RunContext.Client](../enums/RunContext.md).

This service has been superseded by [HapticEffect](HapticEffect.md), which supports
waveform-based effects, looping, spatial attenuation, and preset effect types.
For new work, use [HapticEffect](HapticEffect.md) instead.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Deprecation Message:** This service has been superseded by `Class.HapticEffect`, a newer instance
that supports multiple haptic effect types, looped effects, and customizable
haptics.


**Memory Category:** Instances

## Methods

### HapticService:GetMotor

Returns the current vibration value set to the specified
[UserInputType](InputObject.md) and [VibrationMotor](../enums/VibrationMotor.md).


Returns the current vibration value set to the specified
[UserInputType](InputObject.md) and [VibrationMotor](../enums/VibrationMotor.md).
This will not return anything if
[SetMotor()](HapticService.md) has not been called prior.


**Parameters**

- inputType (`UserInputType`): The specified [UserInputType](../enums/UserInputType.md).


- vibrationMotor (`VibrationMotor`): The specified [VibrationMotor](../enums/VibrationMotor.md).


**Returns**

- result (`Tuple`): The current vibration value set to the specified [UserInputType](../enums/UserInputType.md)
and [VibrationMotor](../enums/VibrationMotor.md) or `nil` if
[SetMotor()](HapticService.md) has not been called prior.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input"]

### HapticService:IsMotorSupported

Returns `true` if the specified motor is available to be used with the
specified [UserInputType](../enums/UserInputType.md).


Returns `true` if the specified motor is available to be used with the
specified [UserInputType](../enums/UserInputType.md).


**Parameters**

- inputType (`UserInputType`): The specific [UserInputType](../enums/UserInputType.md) being checked for
[VibrationMotor](../enums/VibrationMotor.md) support.


- vibrationMotor (`VibrationMotor`): The specified [VibrationMotor](../enums/VibrationMotor.md) checked to see if it supports the
specified [UserInputType](../enums/UserInputType.md).


**Returns**

- result (`boolean`): Boolean of `true` if the specified motor is available to be used with
the specified [UserInputType](../enums/UserInputType.md), `false` if not.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input"]

### HapticService:IsVibrationSupported

Returns `true` if the specified [UserInputType](../enums/UserInputType.md) supports haptic
feedback.


Returns `true` if the specified [UserInputType](../enums/UserInputType.md) supports haptic
feedback.


**Parameters**

- inputType (`UserInputType`): The specified [UserInputType](../enums/UserInputType.md) checked to see if it supports
haptic feedback.


**Returns**

- result (`boolean`): Boolean of `true` if the specified [UserInputType](../enums/UserInputType.md) supports
haptic feedback.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input"]

### HapticService:SetMotor

Sets the vibration intensity of the specified
[UserInputType](InputObject.md) and [VibrationMotor](../enums/VibrationMotor.md).


Sets the vibration intensity of the specified `inputType` and
`vibrationMotor`. Note that almost all usage cases specify
[UserInputType.Gamepad1](../enums/UserInputType.md) for `inputType` which is internally mapped
to the device's respective hardware.


**Code Samples:** ["HapticService-SetMotor1"]

**Parameters**

- inputType (`UserInputType`): The specified [UserInputType](../enums/UserInputType.md).


- vibrationMotor (`VibrationMotor`): The specified [VibrationMotor](../enums/VibrationMotor.md).


- vibrationValues (`Tuple`): How intensely the motor should vibrate. Only uses the first value in
the tuple, which should be a number.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20G-I.md#hapticservice) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
