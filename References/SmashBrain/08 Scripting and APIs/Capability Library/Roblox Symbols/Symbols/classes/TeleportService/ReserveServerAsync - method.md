---
title: TeleportService:ReserveServerAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TeleportService/methods/TeleportService:ReserveServerAsync
owner: TeleportService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TeleportService.yaml
source_sha256: fdacac99effcc96d2b524aa9a7773827b4bdc64caa3255dcfd380d004f44eb97
member_sha256: e4ca8aace11ea2d7a66a27fc7f2a1c6a9ce3e9b1674804d465446d0d94dbffee
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TeleportService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TeleportService:ReserveServerAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TeleportService.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#teleportservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
TeleportService:ReserveServerAsync(placeId: int64) -> Tuple
```

Returns an access code that can be used to teleport players to a reserved
server, along with the [DataModel.PrivateServerId](../DataModel/PrivateServerId%20-%20property.md) for it.

This function returns an access code that can be used to teleport players
to a reserved server, along with the server's
[DataModel.PrivateServerId](../DataModel/PrivateServerId%20-%20property.md). It can only be called on the server.

#### Reserved Servers

You can access reserved servers using:

- [TeleportService:TeleportAsync()](TeleportAsync%20-%20method.md) with the
  [TeleportOptions.ReservedServerAccessCode](../TeleportOptions/ReservedServerAccessCode%20-%20property.md) parameter.
- [TeleportService:TeleportToPrivateServer()](TeleportToPrivateServer%20-%20method.md), with the access code
  `ReserveServerAsync` returns.
  - A server is started when the access code is first used.
  - Access codes remain valid indefinitely, meaning reserved servers can
    still be joined if no game server is running (in this case a new
    server will be started).

You can see if the current server is a reserved server by using the
following code:

```lua
local isReserved = game.PrivateServerId ~= "" and game.PrivateServerOwnerId == 0
```

The [DataModel.PrivateServerId](../DataModel/PrivateServerId%20-%20property.md) is constant across all server
instances associated with the server access code, the
[DataModel.JobId](../DataModel/JobId%20-%20property.md) is not.

#### Studio Limitation

Note that this service does not work during playtesting in Roblox Studio;
to test aspects of your experience using it, you must publish the
experience and play it in the Roblox application.

#### Cross-Platform Play

Players on Xbox and PlayStation with cross‑play disabled will arrive in a
different server than players with cross‑play enabled. This can cause
multiple game servers with the same
[PrivateServerId](../DataModel/PrivateServerId%20-%20property.md) to exist. You can use
[DataModel.MatchmakingType](../DataModel/MatchmakingType%20-%20property.md) to differentiate these game servers.

### Parameters

**placeId** — `int64`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [DataModel.PlaceId](../DataModel/PlaceId%20-%20property.md) of the place the reserved server is
being created for.

### Returns

**Result 1** — `Tuple`

The server access code required by
[TeleportService:TeleportToPrivateServer()](TeleportToPrivateServer%20-%20method.md) and the
[DataModel.PrivateServerId](../DataModel/PrivateServerId%20-%20property.md) for the reserved server.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Teleport"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "TeleportService-ReserveServer1",
  "teleportservice-teleport-to-a-reserved-server-via-chat"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TeleportService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TeleportService#ReserveServerAsync) · [Exact member record](../../../Records/Members/80cb0db39720eddc884f.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
