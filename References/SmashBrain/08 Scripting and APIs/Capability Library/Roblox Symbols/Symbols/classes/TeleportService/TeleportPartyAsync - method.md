---
title: TeleportService:TeleportPartyAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TeleportService/methods/TeleportService:TeleportPartyAsync
owner: TeleportService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TeleportService.yaml
source_sha256: fdacac99effcc96d2b524aa9a7773827b4bdc64caa3255dcfd380d004f44eb97
member_sha256: 42ef3b59c2497fb1de7bd998393282da11275bba0f2a08937d431483bfd52c6d
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TeleportService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TeleportService:TeleportPartyAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TeleportService.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#teleportservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
TeleportService:TeleportPartyAsync(placeId: int64, players: Instances, teleportData: Variant, customLoadingScreen: Instance = nil) -> string
```

Teleports a group of [Players](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) to the same server of the
place with the given [PlaceId](../DataModel/PlaceId%20-%20property.md), returning the
[JobId](../DataModel/JobId%20-%20property.md) of the server instance they were teleported
to.

This method should not be used for new work; the numerous teleport
functions have been combined into a single method,
[TeleportAsync()](TeleportAsync%20-%20method.md), which should be
used instead.

### Deprecation notice

Use [TeleportAsync()](TeleportAsync%20-%20method.md) instead. For a
migration guide, see
[Teleport between places](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/projects/teleport.md).

### Parameters

**placeId** — `int64`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The ID of the place to teleport to.

**players** — `Instances`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

An array containing the [Players](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) to teleport.

**teleportData** — `Variant`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Optional data to be passed to the destination place. Can be retrieved
using [TeleportService:GetLocalPlayerTeleportData()](GetLocalPlayerTeleportData%20-%20method.md).

**customLoadingScreen** — `Instance`

Default field: `"nil"`.

Optional custom loading screen to be placed in the [CoreGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CoreGui.md) at
the destination place. Can be retrieved using
[TeleportService:GetArrivingTeleportGui()](GetArrivingTeleportGui%20-%20method.md).

### Returns

**Result 1** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

The [DataModel.JobId](../DataModel/JobId%20-%20property.md) of the server instance the
[Players](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) were teleported to.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields",
    "Deprecated"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "UI",
    "Teleport"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "teleport-all-players-in-the-server"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TeleportService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TeleportService#TeleportPartyAsync) · [Exact member record](../../../Records/Members/952c3c32742ac7db3599.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
