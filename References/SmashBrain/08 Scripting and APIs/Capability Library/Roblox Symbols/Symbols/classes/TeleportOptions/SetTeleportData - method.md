---
title: TeleportOptions:SetTeleportData — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TeleportOptions/methods/TeleportOptions:SetTeleportData
owner: TeleportOptions
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TeleportOptions.yaml
source_sha256: c90542ec624b997314b1cbae6a3a0e77780acbb596028e012b59f0241adc5d79
member_sha256: 83f71068134f9624468e7fae7bf4f51a45d328beaa517af9ff228b1915b08bf7
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TeleportOptions.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TeleportOptions:SetTeleportData — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TeleportOptions.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#teleportoptions) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
TeleportOptions:SetTeleportData(teleportData: Variant) -> ()
```

Setter function for data to be passed to the destination place.

This is a setter function for data to be passed to the destination place.
On the destination place, this data can be retrieved using
[Player:GetJoinData()](../Player/GetJoinData%20-%20method.md) or
[TeleportService:GetLocalPlayerTeleportData()](../TeleportService/GetLocalPlayerTeleportData%20-%20method.md).

For example, the following snippet would send the
[DataModel.PlaceId](../DataModel/PlaceId%20-%20property.md) and [DataModel.JobId](../DataModel/JobId%20-%20property.md) in a dictionary
passing the teleport data in a [TeleportOptions](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TeleportOptions.md) instance using
[TeleportOptions:SetTeleportData()](SetTeleportData%20-%20method.md):

```lua
-- Server
local teleportOptions = Instance.new("TeleportOptions")
local teleportData = {
    placeId = game.PlaceId,
    jobId = game.JobId
}
teleportOptions:SetTeleportData(teleportData)
TeleportService:TeleportAsync(game.PlaceId, {player}, teleportOptions)
```

This data could then be retrieved upon arrival using the
GetLocalPlayerTeleportData() function as follows:

```lua
-- Client
local TeleportService = game:GetService("TeleportService")

local teleportData = TeleportService:GetLocalPlayerTeleportData()
if teleportData then
    local placeId = teleportData.placeId
    local jobId = teleportData.JobId
end
```

If no `teleportData` was set in the teleportation function this
GetLocalPlayerTeleportData() will return `nil`.

#### Allowed data types

Teleport data may only contain value types. It cannot contain
[Instances](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md) or other types that reference engine state, as
these cannot safely cross the boundary between servers.

Allowed:

- Primitives: `bool`, `number`, and `string`
- Value types such as [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md), [CFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md),
  [Color3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Color3.md), [UDim2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/UDim2.md), [NumberSequence](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/NumberSequence.md),
  [ColorSequence](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/ColorSequence.md), `Enum` items, and similar
- Tables and arrays (without mixed keys) containing only the allowed types
  above, nested up to a reasonable depth and size

Not allowed (these will be removed from the data before the teleport
completes):

- [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md) and instance references
- [Connections](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RBXScriptConnection.md), [RBXScriptSignal](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RBXScriptSignal.md),
  and functions
- `SharedTable`
- Types that reference engine or [DataModel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataModel.md) state, such as
  [InputObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/InputObject.md), [RaycastParams](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RaycastParams.md), and
  [RaycastResult](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RaycastResult.md)

If teleport data contains a disallowed type, that value is removed and an
error is written to the developer console. Convert instance references to
plain values (for example, a numeric ID or a string path).

For more information on how to send and receive user data along with
teleports, see, see
[Teleporting Between Places](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/projects/teleport.md).

### Parameters

**teleportData** — `Variant`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Data to be passed to the destination place.

### Returns

**Result 1** — `()`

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TeleportOptions.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TeleportOptions#SetTeleportData) · [Exact member record](../../../Records/Members/9ce0841b07a651bb0d26.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
