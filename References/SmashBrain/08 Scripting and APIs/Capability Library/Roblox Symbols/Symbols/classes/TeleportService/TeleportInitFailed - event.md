---
title: TeleportService.TeleportInitFailed — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TeleportService/events/TeleportService.TeleportInitFailed
owner: TeleportService
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TeleportService.yaml
source_sha256: fdacac99effcc96d2b524aa9a7773827b4bdc64caa3255dcfd380d004f44eb97
member_sha256: a735f451bec676e004318bd9a1f5c8317fe9f7e1110a6b2da86a0b007cc0d33b
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TeleportService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TeleportService.TeleportInitFailed — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TeleportService.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#teleportservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
TeleportService.TeleportInitFailed(player: Instance, teleportResult: TeleportResult, errorMessage: string, placeId: int64, teleportOptions: Instance)
```

Fires when a teleport fails to start, leaving the player in their current
server.

This event fires on both the client and the server when a request to
teleport from a function such as [TeleportService:TeleportAsync()](TeleportAsync%20-%20method.md)
fails and the player does not leave the current server. It provides a
reason for the failure, as well as all of the information necessary to
retry the teleport. If a group teleport fails, the event will fire once
per player.

#### TeleportOptions

The [TeleportOptions](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TeleportOptions.md) object provided by this event is not identical
to the one passed to the original [TeleportService:TeleportAsync()](TeleportAsync%20-%20method.md)
call. It is a new object populated with the necessary parameters to retry
the teleport and send the player to the exact same destination. This is
especially important for facilitating group teleports when they fail.

<table>
    <thead>
        <tr>
            <th>Original Teleport Type</th>
	          <th>Teleport Data</th>
	          <th>ReservedServerAccessCode</th>
	          <th>ServerInstanceId</th>
	          <th>ShouldReserveServer</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>Individual player to place</td>
            <td>Original value</td>
            <td>None</td>
            <td>None</td>
            <td>false</td>
        </tr>
        <tr>
            <td>Player(s) to reserved server</td>
            <td>Original value</td>
            <td>Original value, or the code generated if ShouldReserveServer was originally true</td>
            <td>None</td>
            <td>false</td>
        </tr>
        <tr>
            <td>Player(s) to specific server</td>
            <td>Original value</td>
            <td>None</td>
            <td>Original value</td>
            <td>false</td>
        </tr>
        <tr>
            <td>Players to place</td>
            <td>Original value</td>
            <td>None</td>
            <td>Same destination ID as the other players in the original teleport</td>
            <td>false</td>
        </tr>
    </tbody>
</table>

For more information on how to teleport players between servers, see
[Teleport between places](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/projects/teleport.md).

### Parameters

**player** — `Instance`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) instance that failed to teleport.

**teleportResult** — `TeleportResult` — [TeleportResult](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/TeleportResult.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The reason for the teleport failure.

**errorMessage** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The message provided to the player explaining the teleport failure.

**placeId** — `int64`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The original target place ID of the teleport.

**teleportOptions** — `Instance`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A [TeleportOptions](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TeleportOptions.md) object that can be passed back to
[TeleportService:TeleportAsync()](TeleportAsync%20-%20method.md) to retry the failed teleport.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "capabilities": [
    "Teleport"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TeleportService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TeleportService#TeleportInitFailed) · [Exact member record](../../../Records/Members/69a0cc82c9d976e8f354.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
