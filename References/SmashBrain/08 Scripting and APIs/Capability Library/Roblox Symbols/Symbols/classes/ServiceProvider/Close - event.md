---
title: ServiceProvider.Close — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ServiceProvider/events/ServiceProvider.Close
owner: ServiceProvider
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ServiceProvider.yaml
source_sha256: 9d69cf395ce1a1921d0983b3a856d084a5280d675fd8de146cfb0b72bf25e6b6
member_sha256: 4b65291099bd64f6c77179c1c6354c5e85134846d0fe06b23a1825736501722b
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ServiceProvider.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ServiceProvider.Close — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ServiceProvider.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#serviceprovider) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotBrowsable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ServiceProvider.Close()
```

Fires when the current place is exited.

Fires when the game instance is shutting down, immediately before services
and instances are torn down. On the server this occurs when the last
player leaves or the server is closed; on the client it fires when the
player leaves the experience.

Connect to this event to perform final cleanup such as saving player data
with [DataStoreService](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataStoreService.md). Handlers run synchronously — the engine
waits for all connected callbacks to return before proceeding with
shutdown.

### Parameters

The upstream declaration lists no parameters.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "capabilities": []
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "ServiceProvider-Close1"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ServiceProvider.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ServiceProvider#Close) · [Exact member record](../../../Records/Members/06149152bc8c3eb9bd53.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
