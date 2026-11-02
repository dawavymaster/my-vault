---
title: TeleportOptions:GetTeleportData — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TeleportOptions/methods/TeleportOptions:GetTeleportData
owner: TeleportOptions
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TeleportOptions.yaml
source_sha256: c90542ec624b997314b1cbae6a3a0e77780acbb596028e012b59f0241adc5d79
member_sha256: 46f69b39d9bf565f1065967d7af2ccf19228366807a4e40f41e8ee9f3265bc9a
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TeleportOptions.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TeleportOptions:GetTeleportData — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TeleportOptions.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#teleportoptions) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
TeleportOptions:GetTeleportData() -> Variant
```

Returns the teleport data stored in the [TeleportOptions](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TeleportOptions.md) instance
by [TeleportOptions:SetTeleportData()](SetTeleportData%20-%20method.md).

This function returns the teleport data stored in the
[TeleportOptions](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TeleportOptions.md) instance by
[TeleportOptions:SetTeleportData()](SetTeleportData%20-%20method.md).

Once a player has teleported, teleport data can be retrieved using the
[Player:GetJoinData()](../Player/GetJoinData%20-%20method.md) and
[TeleportService:GetLocalPlayerTeleportData()](../TeleportService/GetLocalPlayerTeleportData%20-%20method.md) functions.

For more information on how to teleport players between servers, see
[Teleporting Between Places](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/projects/teleport.md).

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `Variant`

The teleport data previously stored by
[TeleportOptions:SetTeleportData()](SetTeleportData%20-%20method.md), or nil if no data was set.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Teleport"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TeleportOptions.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TeleportOptions#GetTeleportData) · [Exact member record](../../../Records/Members/50d7ba2c923d8221e4ac.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
