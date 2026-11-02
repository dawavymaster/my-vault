---
title: VRService:GetUserCFrameEnabled — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/VRService/methods/VRService:GetUserCFrameEnabled
owner: VRService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/VRService.yaml
source_sha256: 07629e92ba587e91f84d7d6aa6852bbd6077dc7d819c42ed5fd30ea1c396e948
member_sha256: 62d0737e0c779c67675ff845ca34edcdc0b164c8a191abe10ff699ab123d2836
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VRService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# VRService:GetUserCFrameEnabled — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/VRService.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#vrservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
VRService:GetUserCFrameEnabled(type: UserCFrame) -> boolean
```

Returns true if the specified [UserCFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UserCFrame.md) is available to be
listened to.

This method returns true if the specified [UserCFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UserCFrame.md) virtual
reality device (VR) is available to be listened to. It can be used to
determine whether a specified VR device, such as [UserCFrame.Head](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UserCFrame.md),
is connected to the user's game.

This can also be used alongside the several [UserInputService](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UserInputService.md) VR
methods and events.

This method will only work when used in a [LocalScript](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalScript.md).

### Parameters

**type** — `UserCFrame` — [UserCFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UserCFrame.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The specified type of VR device.

### Returns

**Result 1** — `boolean`

A boolean indicating whether the specified VR device is enabled
(`true`) or disabled (`false`).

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

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "VRService-GetUserCFrameEnabled"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VRService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/VRService#GetUserCFrameEnabled) · [Exact member record](../../../Records/Members/4bde495c26cdf71744fd.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
