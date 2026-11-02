---
title: UnreliableRemoteEvent.OnClientEvent — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/UnreliableRemoteEvent/events/UnreliableRemoteEvent.OnClientEvent
owner: UnreliableRemoteEvent
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/UnreliableRemoteEvent.yaml
source_sha256: 45d932ee9f438465c954b35efcf6861d948a6370a9afda82fb1283a98ff5001f
member_sha256: 530e5ba37414b6e15e6248b8cf7117a0e38218df4514a5d2118f33c62c756cc7
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UnreliableRemoteEvent.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# UnreliableRemoteEvent.OnClientEvent — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UnreliableRemoteEvent.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#unreliableremoteevent) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [BaseRemoteEvent](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BaseRemoteEvent.md).

### Declaration

```text
UnreliableRemoteEvent.OnClientEvent(arguments: Tuple)
```

Fires from a [LocalScript](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalScript.md) when either
[FireClient()](FireClient%20-%20method.md) or
[FireAllClients()](FireAllClients%20-%20method.md) is called
on the same [UnreliableRemoteEvent](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UnreliableRemoteEvent.md) instance from a [Script](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Script.md),
although this firing is not guaranteed even if one of the above methods
are called. This can occur due to packet loss or to maintain optimal
engine performance.

Fires from a [LocalScript](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalScript.md) when either
[FireClient()](FireClient%20-%20method.md) or
[FireAllClients()](FireAllClients%20-%20method.md) is called
on the same [UnreliableRemoteEvent](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UnreliableRemoteEvent.md) instance from a [Script](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Script.md),
although this firing is not guaranteed even if one of the above methods
are called. This can occur due to packet loss or to maintain optimal
engine performance.

Also note that it is not guaranteed that the order of events will match
the order of [FireClient()](FireClient%20-%20method.md) or
[FireAllClients()](FireAllClients%20-%20method.md) calls.

### Parameters

**arguments** — `Tuple`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The parameters sent through
[FireClient()](FireClient%20-%20method.md) or
[FireAllClients()](FireAllClients%20-%20method.md).

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "capabilities": [
    "RemoteEvent"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UnreliableRemoteEvent.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/UnreliableRemoteEvent#OnClientEvent) · [Exact member record](../../../Records/Members/119fcc3ad1a379764066.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
