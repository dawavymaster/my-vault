---
title: NetworkReplicator:GetPlayer — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/NetworkReplicator/methods/NetworkReplicator:GetPlayer
owner: NetworkReplicator
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/NetworkReplicator.yaml
source_sha256: 358210953d45f03c9f9979285d9056d675815af0a490f9b8c90a9a005f0278b6
member_sha256: b72dd152b058d1bda67609bdee3b53cd5b7a19700ceea467e05a2f9ead55a462
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/NetworkReplicator.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# NetworkReplicator:GetPlayer — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/NetworkReplicator.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#networkreplicator) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
NetworkReplicator:GetPlayer() -> Instance
```

Returns the player that is connected to the NetworkReplicator.

Returns the [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) associated with the connection that this
`NetworkReplicator` serves. On a [ServerReplicator](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ServerReplicator.md), this is the
remote client's player; on a [ClientReplicator](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ClientReplicator.md) it is the local
player. Returns `nil` if the replicator has no target player, such as
before the connection has been assigned a player or after it has been torn
down.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `Instance`

The [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) associated with this `NetworkReplicator`
connection, or `nil` if the replicator has no target player.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Network",
    "Players"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/NetworkReplicator.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/NetworkReplicator#GetPlayer) · [Exact member record](../../../Records/Members/ba8a70a8623bd1d5f374.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
