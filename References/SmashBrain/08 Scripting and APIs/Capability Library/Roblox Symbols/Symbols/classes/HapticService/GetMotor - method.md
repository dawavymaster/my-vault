---
title: HapticService:GetMotor — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/HapticService/methods/HapticService:GetMotor
owner: HapticService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/HapticService.yaml
source_sha256: b4b09c7269552ecfb77cbfed82c049ef057ac398eb375a04a1edbc58e0bf26e6
member_sha256: 1820992a957fdef4244a777e070f1dcdc507223aed0ce32905d5ec4ae9a0444b
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HapticService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# HapticService:GetMotor — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HapticService.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#hapticservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

**Owner deprecation notice:**

This service has been superseded by [HapticEffect](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HapticEffect.md), a newer instance
that supports multiple haptic effect types, looped effects, and customizable
haptics.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
HapticService:GetMotor(inputType: UserInputType, vibrationMotor: VibrationMotor) -> Tuple
```

Returns the current vibration value set to the specified
[UserInputType](../InputObject/UserInputType%20-%20property.md) and [VibrationMotor](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/VibrationMotor.md).

Returns the current vibration value set to the specified
[UserInputType](../InputObject/UserInputType%20-%20property.md) and [VibrationMotor](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/VibrationMotor.md).
This will not return anything if
[SetMotor()](SetMotor%20-%20method.md) has not been called prior.

### Parameters

**inputType** — `UserInputType` — [UserInputType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UserInputType.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The specified [UserInputType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UserInputType.md).

**vibrationMotor** — `VibrationMotor` — [VibrationMotor](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/VibrationMotor.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The specified [VibrationMotor](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/VibrationMotor.md).

### Returns

**Result 1** — `Tuple`

The current vibration value set to the specified [UserInputType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UserInputType.md)
and [VibrationMotor](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/VibrationMotor.md) or `nil` if
[SetMotor()](SetMotor%20-%20method.md) has not been called prior.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Input"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HapticService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/HapticService#GetMotor) · [Exact member record](../../../Records/Members/787926f23725874818b1.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
