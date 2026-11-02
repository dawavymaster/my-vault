---
title: UnreliableRemoteEvent:FireServer — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/UnreliableRemoteEvent/methods/UnreliableRemoteEvent:FireServer
owner: UnreliableRemoteEvent
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/UnreliableRemoteEvent.yaml
source_sha256: 45d932ee9f438465c954b35efcf6861d948a6370a9afda82fb1283a98ff5001f
member_sha256: 83e9fda42b3f95e33663b75b6b388af5a74fd1c47436a66b3c3fbe90edb82c59
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UnreliableRemoteEvent.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# UnreliableRemoteEvent:FireServer — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UnreliableRemoteEvent.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#unreliableremoteevent) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [BaseRemoteEvent](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BaseRemoteEvent.md).

### Declaration

```text
UnreliableRemoteEvent:FireServer(arguments: Tuple) -> ()
```

Fires the [OnServerEvent](OnServerEvent%20-%20event.md) event
on the server from one connected client. Has a 1000 byte limit to the
payload of the event. Events with larger payloads are dropped.

Fires the [OnServerEvent](OnServerEvent%20-%20event.md) event
on the server from one connected client. Connected events receive the
[Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) argument of the firing client. Since this method is used to
communicate from a client to the server, it only works when used in a
client script.

### Parameters

**arguments** — `Tuple`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Values to pass to
[OnServerEvent](OnServerEvent%20-%20event.md) events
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UnreliableRemoteEvent.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/UnreliableRemoteEvent#FireServer) · [Exact member record](../../../Records/Members/55cabb2515dc7918fe73.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
