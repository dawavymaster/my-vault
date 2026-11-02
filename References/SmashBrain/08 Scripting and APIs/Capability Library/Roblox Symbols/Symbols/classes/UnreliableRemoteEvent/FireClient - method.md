---
title: UnreliableRemoteEvent:FireClient — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/UnreliableRemoteEvent/methods/UnreliableRemoteEvent:FireClient
owner: UnreliableRemoteEvent
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/UnreliableRemoteEvent.yaml
source_sha256: 45d932ee9f438465c954b35efcf6861d948a6370a9afda82fb1283a98ff5001f
member_sha256: 262c475d78ec602b6a30992df22e11162830a4c76add795ff3728b78df74e7df
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UnreliableRemoteEvent.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# UnreliableRemoteEvent:FireClient — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UnreliableRemoteEvent.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#unreliableremoteevent) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [BaseRemoteEvent](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BaseRemoteEvent.md).

### Declaration

```text
UnreliableRemoteEvent:FireClient(player: Player, arguments: Tuple) -> ()
```

Fires the [OnClientEvent](OnClientEvent%20-%20event.md) event
for a specific client. Has a 1000 byte limit to the payload of the event.
Events with larger payloads are dropped.

Fires the [OnClientEvent](OnClientEvent%20-%20event.md) event
for the specific client in the required [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) argument. Since
this method is used to communicate from the server to a client, it only
works when used in a [Script](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Script.md).

### Parameters

**player** — `Player` — [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The client of the [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) to fire the event to.

**arguments** — `Tuple`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Values to pass to
[OnClientEvent](OnClientEvent%20-%20event.md) events
connected to the same [UnreliableRemoteEvent](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UnreliableRemoteEvent.md).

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
    "RemoteEvent"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UnreliableRemoteEvent.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/UnreliableRemoteEvent#FireClient) · [Exact member record](../../../Records/Members/9ef4ceb13184daa2fbb7.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
