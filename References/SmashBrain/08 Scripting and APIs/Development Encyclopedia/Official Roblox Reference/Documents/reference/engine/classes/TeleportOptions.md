---
title: TeleportOptions — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/TeleportOptions.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TeleportOptions.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TeleportOptions

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TeleportOptions.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Optional input arguments to the [TeleportService:TeleportAsync()](TeleportService.md)
function.


This class is an optional parameter to the
[TeleportService:TeleportAsync()](TeleportService.md) function that allows developers to
provide arguments for the teleport call.

Certain arguments in this class are not compatible with each other and cause
an error when passed to [TeleportService:TeleportAsync()](TeleportService.md):

- ReservedServerAccessCode + ServerInstanceId
- ShouldReserveServer + ServerInstanceId
- ShouldReserveServer + ReservedServerAccessCode

For more information on how to teleport players between servers, see
[Teleporting Between Places](../../../projects/teleport.md).


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

## Properties

### TeleportOptions.ReservedServerAccessCode

The reserved server access code that indicates the reserved server that
the teleport should be to.


This property indicates the reserved server access code for the reserved
server that the user(s) should be teleported to.

The access code is obtained either from
[TeleportService:ReserveServerAsync()](TeleportService.md) or from
[TeleportAsyncResult.ReservedServerAccessCode](TeleportAsyncResult.md).

For more information on how to teleport players between servers, see
[Teleporting Between Places](../../../projects/teleport.md).


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Teleport"]

### TeleportOptions.ServerInstanceId

The [DataModel.JobId](DataModel.md) of the server instance to teleport to.


This property indicates the [DataModel.JobId](DataModel.md) of the server instance
the user(s) should be teleported to.

For more information on how to teleport players between servers, see
[Teleporting Between Places](../../../projects/teleport.md).


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Teleport"]

### TeleportOptions.ShouldReserveServer

A flag to indicate if a reserved server should be allocated and the
players should then be teleported to this allocation.


This property indicates whether the teleport call should create a new
reserved server. When set to true, a reserved server will be created and
the player(s) will be teleported to the new server.

If set to false, the player(s) will be teleported to the public server
with the specified [TeleportOptions.ServerInstanceId](TeleportOptions.md) if provided.
When [TeleportOptions.ServerInstanceId](TeleportOptions.md) is blank or no matching
server is found, a new public server will be created to teleport the
player(s) to.

For more information on how to teleport players between servers, see
[Teleporting Between Places](../../../projects/teleport.md).


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Teleport"]

## Methods

### TeleportOptions:GetTeleportData

Returns the teleport data stored in the [TeleportOptions](TeleportOptions.md) instance
by [TeleportOptions:SetTeleportData()](TeleportOptions.md).


This function returns the teleport data stored in the
[TeleportOptions](TeleportOptions.md) instance by
[TeleportOptions:SetTeleportData()](TeleportOptions.md).

Once a player has teleported, teleport data can be retrieved using the
[Player:GetJoinData()](Player.md) and
[TeleportService:GetLocalPlayerTeleportData()](TeleportService.md) functions.

For more information on how to teleport players between servers, see
[Teleporting Between Places](../../../projects/teleport.md).


**Returns**

- result (`Variant`): The teleport data previously stored by
[TeleportOptions:SetTeleportData()](TeleportOptions.md), or nil if no data was set.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Teleport"]

### TeleportOptions:SetTeleportData

Setter function for data to be passed to the destination place.


This is a setter function for data to be passed to the destination place.
On the destination place, this data can be retrieved using
[Player:GetJoinData()](Player.md) or
[TeleportService:GetLocalPlayerTeleportData()](TeleportService.md).

For example, the following snippet would send the
[DataModel.PlaceId](DataModel.md) and [DataModel.JobId](DataModel.md) in a dictionary
passing the teleport data in a [TeleportOptions](TeleportOptions.md) instance using
[TeleportOptions:SetTeleportData()](TeleportOptions.md):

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
[Instances](Instance.md) or other types that reference engine state, as
these cannot safely cross the boundary between servers.

Allowed:

- Primitives: `bool`, `number`, and `string`
- Value types such as [Vector3](../datatypes/Vector3.md), [CFrame](../datatypes/CFrame.md),
  [Color3](../datatypes/Color3.md), [UDim2](../datatypes/UDim2.md), [NumberSequence](../datatypes/NumberSequence.md),
  [ColorSequence](../datatypes/ColorSequence.md), `Enum` items, and similar
- Tables and arrays (without mixed keys) containing only the allowed types
  above, nested up to a reasonable depth and size

Not allowed (these will be removed from the data before the teleport
completes):

- [Instance](Instance.md) and instance references
- [Connections](../datatypes/RBXScriptConnection.md), [RBXScriptSignal](../datatypes/RBXScriptSignal.md),
  and functions
- `SharedTable`
- Types that reference engine or [DataModel](DataModel.md) state, such as
  [InputObject](InputObject.md), [RaycastParams](../datatypes/RaycastParams.md), and
  [RaycastResult](../datatypes/RaycastResult.md)

If teleport data contains a disallowed type, that value is removed and an
error is written to the developer console. Convert instance references to
plain values (for example, a numeric ID or a string path).

For more information on how to send and receive user data along with
teleports, see, see
[Teleporting Between Places](../../../projects/teleport.md#sending-user-data-along-with-teleports).


**Parameters**

- teleportData (`Variant`): Data to be passed to the destination place.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Teleport"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#teleportoptions) — 5 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
